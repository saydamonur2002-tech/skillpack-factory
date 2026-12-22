"""Dil arayüzü: tek işi eşleştirmek. Dört yuvanın etiketini eşleştiriciye sorar, geçen değerleri karta aktarır."""
import json
import os
import re
import tempfile
import threading
import time
from pathlib import Path

from . import yurutucu

SECIM = ["esle", "a", ["adaylar"], ["al", ["ad", "a"], "sira"]]
YONERGE = ["degil", ["esit", ["deger"], None]]
KATALOG = Path(__file__).resolve().parent.parent / "dil" / "katalog"


def _kayit(k):
    """Yürütücünün örnek kaydından arayüzün kaydı: durum, çalışan son paket, geçen değer, paketin çıktısı."""
    denemeler = k.get("denemeler") or []
    adimlar = denemeler[-1]["adimlar"] if denemeler else []
    yanit = k.get("son_paket_yaniti") or {}
    return {"cikis": 0 if k["durum"] == "gecti" else 1, "durum": k["durum"] if denemeler or k["durum"] == "gecti"
            else "hata" if k.get("neden") else "bilmiyorum",
            "paket": adimlar[-1]["paket"] if adimlar else None,
            "deger": k.get("deger") if k["durum"] == "gecti" else None,
            "paket_ciktisi": yanit.get("result") if isinstance(yanit.get("result"), dict) else None,
            "neden": k.get("neden"), "kosu": k}


AKTARMA = Path(__file__).resolve().parent.parent / "sunucu" / "dil-aktarma.json"


def yuvalar(katalog, mesaj, python, dil="tr", kural=None, hafiza=None):
    """Arayüz eşleştiriciye dört yuvanın vektör etiketini sorar (usta 20 Ara 13:24: "4 beceriye 4 vektör ver ...
    eşleştirici eşleştirsin"). Etiketler ve sorgu dil-aktarma.json'daki "eslestirme"dedir; her etiket için yürütücü
    S1-S9'u işletir: eşleştirici aday zincirleri verir, doğrulayıcı sıraya koyar, adımlar beceri çalıştırıcısından
    geçer, doğrulayıcı sonucu sınar; geçen ilk zincirin değeri o yuvanın vektörüdür. bagla.sh ve jq kullanılmaz.
    katalog: arşivlerin ve dizin.json'un klasörü; python: işçi yorumlayıcısı; hafiza: küme hafızalarının klasörü
    (verilmezse tur boyunca geçici klasör). Dört yuva aynı anda başlar ve aynı hafızayı kullanır.
    Dönüş: etiket -> kayıt (basladi_ms, bitti_ms: turun başından itibaren)."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    e = kural.get("eslestirme")
    if not e:
        return {}
    girdi = {alan: (dil if kaynak == "dil" else mesaj) for alan, kaynak in e["girdi"].items()}
    with tempfile.TemporaryDirectory(prefix="dil-hafiza-") as gecici:
        y = yurutucu.Yurutucu(katalog or KATALOG, hafiza or gecici, python)
        sonuc, isler, t0 = {}, [], time.monotonic()

        def kos(yv):
            # Usta: "her yuvaya bir işlev tanımla, eş zamanlı işlet, hafıza aynı". Her yuva kendi kolunda koşar;
            # kollar aynı hafıza klasörünü kullanır.
            kol = y.kol(y.hafiza_klasoru)
            ornek = {"kume": e["kume"], "sorgu": dict(e["sorgu"], cikti=yv["cikti"]),
                     "ornek": {"girdi": girdi, "vektor": {"secim": SECIM, "yonerge": YONERGE}}}
            basla = time.monotonic()
            try:
                k = _kayit(kol.ornek_kos("yuva-" + yv["cikti"], ornek))
            except Exception as hata:   # bir yuvanın hatası ötekileri durdurmaz
                k = {"cikis": 1, "durum": "hata", "paket": None, "deger": None, "paket_ciktisi": None,
                     "neden": type(hata).__name__, "kosu": {"cagrilar": [], "denemeler": []}}
            k["basladi_ms"], k["bitti_ms"] = round((basla - t0) * 1000), round((time.monotonic() - t0) * 1000)
            sonuc[yv["cikti"]] = k
        try:
            for yv in e["yuvalar"]:
                isler.append(threading.Thread(target=kos, args=(yv,)))
            for i in isler:
                i.start()
            for i in isler:
                i.join()
            return {yv["cikti"]: sonuc[yv["cikti"]] for yv in e["yuvalar"]}
        finally:
            y.kapat()
            for dosya in Path(gecici).glob("*"):
                os.chmod(dosya, 0o600)


def _jcs(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def goster(mesaj, esles, kural=None):
    """Dil arayüzünün gösterdiği sonuç: dört yuvanın bulduğu, dil-aktarma.json'daki paragraf şablonuna yerleştirilir.
    Ayrı bir kart paketi yoktur. Geçmeyen yuvanın yeri "bilmiyorum"dur; uzun satır sınırda bölünür, kısaltılmaz.
    Dönüş: {"baslik", "satirlar", "guven", "yuvalar": etiket -> durum, paket, değer}."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    gecen = [k for k in esles.values() if k.get("durum") == "gecti"]
    durum = "gecti" if esles and len(gecen) == len(esles) else "bilmiyorum"
    metinler = _paragraf(kural["paragraf_sablonu"], {"genel": {"text": mesaj}}, esles)
    satirlar, sinir = [], kural["satir_sinir"]
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)] or [""]
    return {"baslik": kural["baslik"]["bilmiyorum"], "satirlar": satirlar, "guven": kural["guven"][durum],
            "yuvalar": {y["etiket"]: {a: (esles.get(y["cikti"]) or {}).get(a) for a in ("durum", "paket", "deger")}
                        for y in kural["eslestirme"]["yuvalar"]}}


def _paragraf(sablon, vektor, esles):
    """Paragraf şablonunun yerlerini eşleştiricinin geçen değerleriyle doldurur; değer yoksa bilmiyorum.
    Dönüş: tümceler (her biri karta bir satır)."""
    def deger(y):
        if y.get("kaynak") == "metin":
            return (vektor.get("genel") or {}).get("text") or "bilmiyorum"
        k = esles.get(y["cikti"]) or {}
        if k.get("durum") != "gecti":
            return "bilmiyorum"
        v = k["deger"]
        if isinstance(v, list):
            v = [x for x in v if isinstance(x, dict) and ("islev_icerir" not in y or y["islev_icerir"] in x.get("islev", ""))
                 and ("islev_biter" not in y or x.get("islev", "").endswith(y["islev_biter"]))]
            v = [x.get(y["yol"]) for x in v] if "yol" in y else v
        elif "yol" in y:
            v = v.get(y["yol"]) if isinstance(v, dict) else None
        if isinstance(v, list):
            v = ", ".join(str(x) for x in v if x is not None)
        return str(v) if v not in (None, "") else "bilmiyorum"
    metin = sablon["metin"]
    for ad, y in sablon["yerler"].items():
        metin = metin.replace("{" + ad + "}", deger(y))
    return [t for t in re.split(r"(?<=[.?!])\s+", metin) if t]
