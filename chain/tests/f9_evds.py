"""F9 gerçek servis kanıtı: TCMB EVDS (evds3.tcmb.gov.tr), yalnız GET ve HTTPS, yaklaşık 7 istek.

EVDS parametreleri yolun içinde (`/series=X&startDate=...`, '?' yok) ve anahtarı önek olmadan `key`
başlığında ister. Anahtar iki yoldan gelebilir:

* `EVDS_API_KEY` ortam değişkeni varsa adaptör onu `key` başlığına koyar (`kimlik_yolu: "env"`).
* Yoksa adaptör anahtar taşımaz (`kimlik: null`) ve ortamın yerel vekili, ağ sırrı olarak kayıtlı
  anahtarı evds3 isteklerine kendisi ekler (`kimlik_yolu: "ortam-vekili"`). Bu durumda anahtar bu
  süreçte hiç bulunmaz.

    python tests/f9_evds.py runs
"""

import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))

from skillchain import redact  # noqa: E402
from skillchain.servis import ServisBaglantisi, ServisHatasi, dogrula_yapilandirma  # noqa: E402

CFG = CHAIN / "servis" / "servisler.evds.json"
SERVIS = "evds"
TUT = ("uc", "deneme", "gonderildi", "vekil", "http", "kod", "sure_ms", "yanit_bayti", "yanit_sha256")


def yapilandirma(defter, **degisen):
    cfg = json.loads(CFG.read_text(encoding="utf-8"))
    s = cfg["servisler"][SERVIS]
    s["defter"] = str(defter)
    if not os.environ.get(s["kimlik"]["ad"]):
        s["kimlik"] = None
    s.update(degisen)
    assert dogrula_yapilandirma(cfg) == [], dogrula_yapilandirma(cfg)
    return cfg


def dene(cfg, uc):
    b = ServisBaglantisi(cfg)
    try:
        deger, kayit = b.getir(SERVIS, uc)
        kod = "TAMAM"
    except ServisHatasi as e:
        deger, kayit, kod = None, e.kayitlar, e.kod
    return deger, {"kod": kod, "denemeler": [{k: r[k] for k in TUT if k in r} for r in kayit]}, b.sirlar


def main(argv):
    runs = Path(argv[0] if argv else "runs").resolve()
    out = runs / "f9-evds"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    tmp = Path(tempfile.mkdtemp(prefix="f9-evds-"))
    cfg = yapilandirma(tmp / "defter.json")
    sonuc = {"kimlik_yolu": "env" if cfg["servisler"][SERVIS]["kimlik"] else "ortam-vekili"}
    sirlar = []

    deger, r, s = dene(cfg, "usd-gunluk")
    sirlar += s
    items = (deger or {}).get("items", [])
    r["veri"] = {"toplam": (deger or {}).get("totalCount"),
                 "ilk": items[0] if items else None, "son": items[-1] if items else None,
                 "bos_gun": sum(1 for i in items if i.get("TP_DK_USD_A_YTL") is None)}
    sonuc["usd_gunluk"] = r

    deger, r, s = dene(cfg, "usd-eur-gunluk")
    sirlar += s
    r["veri"] = (deger or {}).get("items", [])[-1:] if deger else None
    sonuc["usd_eur_gunluk"] = r

    deger, r, s = dene(cfg, "usd-aylik-ortalama")
    sirlar += s
    r["veri"] = [{"ay": i["Tarih"], "ortalama": i["TP_DK_USD_A_YTL"]} for i in (deger or {}).get("items", [])]
    sonuc["usd_aylik_ortalama"] = r

    deger, r, s = dene(cfg, "usd-csv")
    sirlar += s
    r["ilk_satir"] = deger.splitlines()[0] if deger else None
    sonuc["usd_csv"] = r

    sonuc["olmayan_seri"] = dene(cfg, "olmayan-seri")[1]
    sonuc["zaman_asimi"] = dene(yapilandirma(tmp / "d2.json", zaman_asimi_ms=1, yeniden_deneme={
        "en_fazla_deneme": 1, "bekleme_ms": 0, "retry_after_tavani_ms": 0}), "usd-gunluk")[1]
    kcfg = yapilandirma(tmp / "d3.json", kota={"cagri": 1, "pencere_s": 3600})
    yerel = [dene(kcfg, "usd-csv")[1] for _ in range(2)]
    sonuc["yerel_kota"] = {"kodlar": [y["kod"] for y in yerel],
                           "gonderilen": sum(d["gonderildi"] for y in yerel for d in y["denemeler"])}

    metin = json.dumps(sonuc, ensure_ascii=False, indent=2)
    sonuc["sizinti_taramasi"] = {"bulunan": redact.find_leaks(metin, sirlar)
                                 + [i for i in ("Authorization", "Bearer ", '"key"') if i in metin]}
    (out / "evds.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
