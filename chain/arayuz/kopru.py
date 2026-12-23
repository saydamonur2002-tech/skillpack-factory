"""Dil arayüzü, yeni modele aktarılmış hali (23 Aralık 2026; usta: "modele aktar").

Eski arayüzün (claude/adoring-babbage-t5q5z7 dalı, chain/skillchain/dil_kopru.py) sözleşmesi korunur:
  yuvalar(mesaj, ...) -> tur        ileti dört yuvaya verilir
  goster(tur)         -> {"baslik", "metin", "satirlar", "tumce", "yuvalar": etiket -> {durum, deger}}
Başlık, ileti bayt sınırı ve satır sınırı eski arayüzün değerleridir (ayar.json). Gösterim kuralları da aynıdır:
ilk satır iletidir; her yuva bir satırdır ("<yuva adı>: <değer>"); boş kalan yere "bilmiyorum" yazılır; hiçbir yuva
bir şey vermediyse iletiden sonra yalnız "bilmiyorum" yazılır; uzun satır sınırda bölünür, kısaltılmaz; sabit tümce
yoktur. Sınırı aşan ileti kesilmez, tur başlamaz (IletiCokBuyuk).

Değişen, yuvaların kendisidir. Eski dört yuva (oyun, anlam, nesne, öznel; yürütücü ve paket kataloğuyla) yerine yeni
modelin dört adımı durur; hepsi bu depodaki becerilerdir, yürütücü ve katalog kullanılmaz:
  kök ve ek     her söz leibniz-ayir ile ayrılır; ustanın ölçüsüyle (en az ekli; eşitlikte seçim yok) seçilir
  kararlı kök   seçilen köklerin kararlı kökü (kokses-ayir); tümcenin kararlı kök dizisi
  bütün         dizi RAR ile bütünlenir (rar-butunle): her parça 1, bağ artı, bütün 1
  model         ileti komut olarak MLM zincirine verilir (arşiv ve data ile): yöntem seçilirse çıktı metni
Arayüz karar vermez ve işi yapmaz; becerilerin sonucunu taşır ve yazar.
"""
import json
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI.parent))
from egitim import adim, adim2, adim3, adim4  # noqa: E402
from leibniz import zincir as kok_zinciri     # noqa: E402
from mlm import zincir as model_zinciri       # noqa: E402

AYAR = BURASI / "ayar.json"
ORNEK_ARSIV = BURASI.parent / "mlm" / "ornek" / "arsiv.json"


class IletiCokBuyuk(Exception):
    """İleti bayt sınırını aşıyor. İleti kesilmez; tur hiç başlamaz."""


def yuvalar(mesaj, data=None, arsiv=None, araclar=None, ayar=None):
    """Bir tur. Dönüş: {"metin": ileti, "sozler": [söz kaydı], "kararli": [söz kaydı], "butun": bütün | None,
    "model": MLM turu | None}. data: {ad: metin} (model yuvası için; arayüz datayı kendisi çekmez).
    arsiv verilmezse MLM'in örnek arşivi kullanılır (usta onaylı kayıt değildir)."""
    ayar = ayar or json.loads(AYAR.read_text(encoding="utf-8"))
    if not isinstance(mesaj, str) or not mesaj.strip():
        raise ValueError("mesaj")
    if len(mesaj.encode("utf-8")) > ayar["ileti_sinir_bayt"]:
        raise IletiCokBuyuk()
    ayir, kokses = kok_zinciri.beceri("leibniz-ayir").perform, kok_zinciri.beceri("kokses-ayir").perform
    sozler, kararli = [], []
    for soz in adim.sozler(mesaj):
        try:
            ayrisimlar = ayir({"soz": soz}).get("ayrisimlar", [])
        except (ValueError, OverflowError):
            ayrisimlar = []
        en_az = min((len(a["ekler"]) for a in ayrisimlar), default=None)
        secim = adim2.sec(ayrisimlar)
        sozler.append(dict(secim, soz=soz, parcalar=next(
            (a["parcalar"] for a in ayrisimlar if secim["durum"] == "tek" and len(a["ekler"]) == en_az), None),
            adaylar=sorted({a["kok"] for a in ayrisimlar if len(a["ekler"]) == en_az})))
        kararli.append(adim3.soz_adimi(soz, ayrisimlar, kokses))
    butun = None
    if kararli and all(k["durum"] == "tek" for k in kararli):
        butunle = adim4.butunle_becerisi()
        butun = dict(butunle({"parcalar": [k["kararli_kok"] for k in kararli]}),
                     degil=butunle({"parcalar": [s["soz"] for s in sozler]})["degil"])
    arsiv = arsiv or json.loads(ORNEK_ARSIV.read_text(encoding="utf-8"))
    try:
        model = model_zinciri.tur(mesaj, data or {}, arsiv, araclar)
    except ValueError:
        model = None
    return {"metin": mesaj, "sozler": sozler, "kararli": kararli, "butun": butun, "model": model}


def _soz_yazisi(s):
    if s["durum"] == "tek":
        return s["soz"] + " = " + " + ".join(s["parcalar"]) + " (" + s["kok"] + (
            "; " + ", ".join(s["ekler"]) if s["ekler"] else "") + ")"
    if s["durum"] == "kok-belli":
        return s["soz"] + " = " + s["kok"] + " (ek belirsiz)"
    if s["durum"] == "kok-belirsiz":
        return s["soz"] + " = bilmiyorum (" + " | ".join(s["adaylar"]) + ")"
    return s["soz"] + " = bilmiyorum"


def goster(tur, ayar=None):
    """Arayüzün gösterdiği cevap: {"baslik", "metin", "satirlar", "tumce", "yuvalar": etiket -> {"durum", "deger"}}.
    tumce: modelin çıktı metni ya da None."""
    ayar = ayar or json.loads(AYAR.read_text(encoding="utf-8"))
    degerler = {}
    if any(s["durum"] != "bilmiyorum" for s in tur["sozler"]):
        degerler["kök ve ek"] = "; ".join(_soz_yazisi(s) for s in tur["sozler"])
    if any(k["durum"] == "tek" for k in tur["kararli"]):
        degerler["kararlı kök"] = " + ".join(
            k["kararli_kok"] if k["durum"] == "tek" else "bilmiyorum" for k in tur["kararli"])
    if tur["butun"]:
        degerler["bütün"] = str(tur["butun"]["deger"]) + " (" + str(tur["butun"]["parca_sayisi"]) + " parça" + (
            "; değil" if tur["butun"]["degil"] else "") + ")"
    model = tur["model"]
    tumce = model["metin"] if model and model["durum"] == "gecti" else None
    if tumce:
        degerler["model"] = tumce
    metinler = [tur["metin"]]
    if degerler:
        for y in ayar["yuvalar"]:
            deger = degerler.get(y["ad"])
            if deger is None and y["ad"] == "model" and model and model["neden"]:
                deger = "bilmiyorum (" + model["neden"] + ")"
            metinler.append(y["ad"] + ": " + (deger if deger is not None else "bilmiyorum"))
    else:
        metinler.append("bilmiyorum")
    satirlar, sinir = [], ayar["satir_sinir"]
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)]
    return {"baslik": ayar["baslik"], "metin": tur["metin"], "satirlar": satirlar, "tumce": tumce,
            "yuvalar": {y["etiket"]: {"durum": "gecti" if y["ad"] in degerler else "bilmiyorum",
                                      "deger": degerler.get(y["ad"])} for y in ayar["yuvalar"]}}


if __name__ == "__main__":
    data = dict(a.split("=", 1) for a in sys.argv[2:])
    for satir in goster(yuvalar(sys.argv[1], data))["satirlar"]:
        print(satir)
