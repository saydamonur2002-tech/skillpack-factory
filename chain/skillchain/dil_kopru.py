"""Dil arayüzü: tek işi eşleştirmek. Dört yuvanın etiketini eşleştiriciye sorar, geçen değerleri karta aktarır."""
import json
import os
import re
import tempfile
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


def divkit_girdileri(kayit):
    """Dil katmanının cevabını divkit-cevap işinin girdisine koyar: geçen en çok Z, geçmeyen B."""
    if kayit["durum"] == "gecti" and isinstance(kayit["deger"], str):
        return {"sablon": "kart", "baslik": kayit["paket"], "metin": kayit["deger"], "satirlar": None, "guven": "Z"}
    return {"sablon": "kart", "baslik": kayit["paket"] or "dil katmanı", "metin": "Bilmiyorum", "satirlar": None,
            "guven": "B"}


AKTARMA = Path(__file__).resolve().parent.parent / "sunucu" / "dil-aktarma.json"


def yuvalar(katalog, mesaj, python, dil="tr", kural=None, hafiza=None):
    """Arayüz eşleştiriciye dört yuvanın vektör etiketini sorar (usta 20 Ara 13:24: "4 beceriye 4 vektör ver ...
    eşleştirici eşleştirsin"). Etiketler ve sorgu dil-aktarma.json'daki "eslestirme"dedir; her etiket için yürütücü
    S1-S9'u işletir: eşleştirici aday zincirleri verir, doğrulayıcı sıraya koyar, adımlar beceri çalıştırıcısından
    geçer, doğrulayıcı sonucu sınar; geçen ilk zincirin değeri o yuvanın vektörüdür. bagla.sh ve jq kullanılmaz.
    katalog: arşivlerin ve dizin.json'un klasörü; python: işçi yorumlayıcısı; hafiza: küme hafızalarının klasörü
    (verilmezse tur boyunca geçici klasör). Yuvalar sırayla koşar. Dönüş: etiket -> kayıt."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    e = kural.get("eslestirme")
    if not e:
        return {}
    girdi = {alan: (dil if kaynak == "dil" else mesaj) for alan, kaynak in e["girdi"].items()}
    with tempfile.TemporaryDirectory(prefix="dil-hafiza-") as gecici:
        y = yurutucu.Yurutucu(katalog or KATALOG, hafiza or gecici, python)
        try:
            sonuc = {}
            for yv in e["yuvalar"]:
                ornek = {"kume": e["kume"], "sorgu": dict(e["sorgu"], cikti=yv["cikti"]),
                         "ornek": {"girdi": girdi, "vektor": {"secim": SECIM, "yonerge": YONERGE}}}
                sonuc[yv["cikti"]] = _kayit(y.ornek_kos("yuva-" + yv["cikti"], ornek))
            return sonuc
        finally:
            y.kapat()
            for dosya in Path(gecici).glob("*"):
                os.chmod(dosya, 0o600)


def _jcs(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def aktar(kayit, vektor, kural=None, esles=None):
    """Dil arayüzü metni aktarır (usta 20 Ara 13:01: "arayüz metni taşıyacak ... metni taşı", "hatta aktar").

    Genel LLM katmanının metni ve dört yuvanın parçaları dil-aktarma.json'daki sırayla, değiştirilmeden tablo kartına
    satır satır taşınır. esles verilirse yuva parçaları eşleştiricinin dört vektör sonucundan gelir (eşleştiricinin
    bulduğu paket ve geçen değer); verilmezse dil-katmani vektöründen. Uzun parça satır sınırında bölünür, kısaltılmaz.
    Başlık ve güven etiketi arayüzün kararından (kayit) gelir; bu modül karar vermez."""
    kural = kural or json.loads(AKTARMA.read_text(encoding="utf-8"))
    durum = "gecti" if kayit["durum"] == "gecti" and isinstance(kayit["deger"], str) else "bilmiyorum"
    baslik = kural["baslik"][durum].format(deger=kayit["deger"], paket=kayit["paket"])
    metinler = []
    for s in kural["satirlar"]:
        if esles is not None and "adim" in s and s["adim"] != "genel":
            continue
        parca = vektor.get(s["adim"])
        if parca is None:
            continue
        deger = parca[s["alan"]] if "alan" in s else _jcs(parca)
        metinler.append(s["etiket"] + ": " + deger)
    for y in (kural.get("eslestirme") or {}).get("yuvalar", []) if esles is not None else []:
        k = esles.get(y["cikti"]) or {}
        if k.get("durum") == "gecti":
            metinler.append(y["etiket"] + " [eşleştirici: " + k["paket"] + "]: " + _jcs(k["deger"]))
        else:
            neden = (k.get("paket_ciktisi") or {}).get("neden") if isinstance(k.get("paket_ciktisi"), dict) else None
            metinler.append(y["etiket"] + " [eşleştirici]: bilmiyorum" + (" (" + neden + ")" if neden else
                                                                          ("" if k.get("paket") else " (aday yok)")))
    if esles is not None and "paragraf_sablonu" in kural:
        metinler = _paragraf(kural["paragraf_sablonu"], vektor, esles)
    satirlar, sinir = [], kural["satir_sinir"]
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)] or [""]
    return {"sablon": kural["sablon"], "baslik": baslik, "metin": None, "satirlar": satirlar,
            "guven": kural["guven"][durum]}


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
