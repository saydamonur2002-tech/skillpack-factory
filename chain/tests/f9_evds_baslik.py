"""F9: kimlik başlığının (`baslik`/`onek`) gerçek EVDS'te sınanması. Yaklaşık 4–5 istek.

Bu ortamdaki yerel vekil evds3 isteklerindeki `key` başlığının üzerine kendi kayıtlı anahtarını yazar: vekil
üzerinden runner'ın gönderdiği başlık hiç sınanmaz (yanlış anahtar da 200 alır). Bu yüzden burada adaptör
vekilsiz, çözülen genel IP'ye sabitlenmiş doğrudan HTTPS ile çağrılır ve EVDS'in kendi yanıtları karşılaştırılır:

* `key` başlığında öneksiz, bilerek yanlış anahtar → EVDS anahtarı tanır ve reddeder: 401 "Invalid API Key".
* Anahtarsız → 403 "Required request header 'key' is not present".
* Eski varsayılan `Authorization: Bearer` → EVDS gövdesiz 200 döner (seri yanlış olsa bile); json uçta
  `YANIT_BOZUK`. Yani Bearer ile anahtar EVDS'e hiç ulaşmaz.
* `EVDS_API_KEY` süreçte varsa: aynı uç gerçek anahtarla, yine vekilsiz → 200 ve gerçek seri. Yoksa bu satır
  `atlandi` olarak yazılır (anahtar uydurulmaz).

Yanlış anahtar sabit ve gizli değildir; yine de kayda yazılmaz. Gövde yalnız 401/403 metni için sınıflanır.

    python tests/f9_evds_baslik.py runs
"""

import json
import os
import shutil
import ssl
import sys
import tempfile
import urllib.request
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))

from skillchain import redact  # noqa: E402
from skillchain.servis import ServisBaglantisi, ServisHatasi, dogrula_yapilandirma  # noqa: E402

CFG = CHAIN / "servis" / "servisler.evds.json"
SERVIS, UC = "evds", "usd-gunluk"
YANLIS = "skillchain-yanlis-anahtar-0000000000"
TUT = ("uc", "deneme", "gonderildi", "vekil", "http", "kod", "yanit_bayti", "yanit_sha256")


def cfg_vekilsiz(defter, kimlik):
    cfg = json.loads(CFG.read_text(encoding="utf-8"))
    s = cfg["servisler"][SERVIS]
    s.pop("vekil")                      # doğrudan bağlantı: vekil başlığa dokunamaz
    s["defter"], s["kimlik"] = str(defter), kimlik
    s["yeniden_deneme"] = {"en_fazla_deneme": 1, "bekleme_ms": 0, "retry_after_tavani_ms": 0}
    assert dogrula_yapilandirma(cfg) == [], dogrula_yapilandirma(cfg)
    return cfg


def dene(cfg, environ):
    b = ServisBaglantisi(cfg, environ=environ)
    try:
        deger, kayit = b.getir(SERVIS, UC)
        kod = "TAMAM"
    except ServisHatasi as e:
        deger, kayit, kod = None, e.kayitlar, e.kod
    return deger, {"kod": kod, "denemeler": [{k: r[k] for k in TUT if k in r} for r in kayit]}, b.sirlar


def evds_mesaji(headers):
    """Aynı isteği vekilsiz yineleyip EVDS'in 4xx gövdesini sınıflar (adaptör gövdeyi kayda almaz)."""
    cfg = json.loads(CFG.read_text(encoding="utf-8"))["servisler"][SERVIS]
    req = urllib.request.Request(cfg["taban"] + cfg["uclar"][UC]["yol"], headers=headers)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}),
                                         urllib.request.HTTPSHandler(context=ssl.create_default_context()))
    try:
        with opener.open(req, timeout=10) as r:
            return {"http": r.status, "govde_bayti": len(r.read())}
    except urllib.error.HTTPError as e:
        metin = e.read(400).decode("utf-8", "replace")
        sinif = ("gecersiz_anahtar" if "Invalid API Key" in metin
                 else "key_basligi_yok" if "'key' is not present" in metin else "diger")
        return {"http": e.code, "evds_mesaji": sinif}


def main(argv):
    runs = Path(argv[0] if argv else "runs").resolve()
    out = runs / "f9-evds-baslik"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    tmp = Path(tempfile.mkdtemp(prefix="f9-evds-b-"))
    key_spec = {"kaynak": "env", "ad": "EVDS_API_KEY", "baslik": "key"}
    sonuc, sirlar = {"baglanti": "vekilsiz, IP sabitli HTTPS"}, []

    _, r, s = dene(cfg_vekilsiz(tmp / "1.json", key_spec), {"EVDS_API_KEY": YANLIS})
    r["evds"] = evds_mesaji({"key": YANLIS})
    sonuc["key_basligi_yanlis_anahtar"] = r

    _, r, _ = dene(cfg_vekilsiz(tmp / "2.json", None), {})
    r["evds"] = evds_mesaji({})
    sonuc["anahtarsiz"] = r

    _, r, _ = dene(cfg_vekilsiz(tmp / "3.json", {"kaynak": "env", "ad": "EVDS_API_KEY"}), {"EVDS_API_KEY": YANLIS})
    sonuc["eski_bearer"] = r

    gercek = os.environ.get("EVDS_API_KEY")
    if gercek:
        deger, r, s = dene(cfg_vekilsiz(tmp / "4.json", key_spec), {"EVDS_API_KEY": gercek})
        sirlar += s
        items = (deger or {}).get("items", [])
        r["veri"] = {"toplam": (deger or {}).get("totalCount"), "son": items[-1] if items else None}
        sonuc["key_basligi_gercek_anahtar"] = r
    else:
        sonuc["key_basligi_gercek_anahtar"] = {"kod": "atlandi",
                                               "neden": "EVDS_API_KEY bu süreçte yok; anahtar uydurulmadı"}

    metin = json.dumps(sonuc, ensure_ascii=False, indent=2)
    sonuc["sizinti_taramasi"] = {"bulunan": redact.find_leaks(metin, sirlar + [YANLIS])
                                 + [i for i in ("Authorization", "Bearer ") if i in metin]}
    (out / "evds-baslik.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
