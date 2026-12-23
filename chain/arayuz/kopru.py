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
from egitim import araclar as arac_kaydi      # noqa: E402
from leibniz import zincir as kok_zinciri     # noqa: E402
from mlm import zincir as model_zinciri       # noqa: E402

AYAR = BURASI / "ayar.json"
_BELLEK = {}
ARSIV = BURASI.parent / "egitim" / "arsiv" / "arsiv.json"   # eğitim adımlarından kurulan arşiv (egitim/arsivle.py)


class IletiCokBuyuk(Exception):
    """İleti bayt sınırını aşıyor. İleti kesilmez; tur hiç başlamaz."""


def yuvalar(mesaj, data=None, arsiv=None, araclar=None, ayar=None):
    """Bir tur. Dönüş: {"metin": ileti, "sozler": [söz kaydı], "kararli": [söz kaydı], "butun": bütün | None,
    "model": MLM turu | None}. data: {ad: metin} (model yuvası için; arayüz datayı kendisi çekmez).
    arsiv verilmezse eğitim adımlarından kurulan arşiv kullanılır (egitim/arsiv/arsiv.json; usta onaylı değildir)."""
    ayar = ayar or json.loads(AYAR.read_text(encoding="utf-8"))
    if not isinstance(mesaj, str) or not mesaj.strip():
        raise ValueError("mesaj")
    if len(mesaj.encode("utf-8")) > ayar["ileti_sinir_bayt"]:
        raise IletiCokBuyuk()
    ayir, kokses = kok_zinciri.beceri("leibniz-ayir").perform, kok_zinciri.beceri("kokses-ayir").perform
    sozler, kararli = [], []
    for n, soz in enumerate(adim.sozler(mesaj)):
        ayrisimlar = adim.ayristir(ayir, soz, n == 0)   # tümcenin ilk sözü küçük harfle okunur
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
    if arsiv is None:
        if "arsiv" not in _BELLEK:
            _BELLEK["arsiv"] = json.loads(ARSIV.read_text(encoding="utf-8"))
        arsiv = _BELLEK["arsiv"]
    if araclar is None:   # eklenmiş beceriler (egitim/araclar.py); işçi ortamı yoksa boş kalır
        if "araclar" not in _BELLEK:
            _BELLEK["araclar"] = arac_kaydi.araclar() if arac_kaydi.KAYIT.is_file() else {}
        araclar = _BELLEK["araclar"]
    try:   # komut modele eğitimdeki söz sınırıyla verilir (noktalama atılmış sözler)
        model = model_zinciri.tur(" ".join(adim.sozler(mesaj)), data or {}, arsiv, araclar)
    except ValueError:
        model = None
    return {"metin": mesaj, "sozler": sozler, "kararli": kararli, "butun": butun, "model": model}


def model_durumu(model):
    """MLM turundan: {"anladi", "tanimladi", "uyguladi", "eksik_arac", "eksik_data", "neden"}.
    anladi: komut parçalandı ve bir anlama bağlandı; tanimladi: o anlam için yöntem bulundu;
    uyguladi: gereklilik tam karşılandı ve çıktı sınamayı geçti."""
    d = {"anladi": False, "tanimladi": False, "uyguladi": False, "eksik_arac": [], "eksik_data": [], "neden": None}
    if not model:
        return d
    iz = {i["beceri"]: i["sonuc"] for i in model["iz"]}
    d["neden"] = model["neden"]
    d["anladi"] = iz.get("mlm-iliskilendir", {}).get("durum") == "tamam"
    esle = iz.get("mlm-esle", {})
    d["tanimladi"] = d["anladi"] and (esle.get("durum") == "tamam" or esle.get("neden") != "yontem-yok")
    d["uyguladi"] = model["durum"] == "gecti"
    if esle.get("neden") == "gereklilik-karsilanmadi":
        for y in iz["mlm-gereklilik"]["yontemler"]:
            if y["ad"] in esle["yontemler"]:
                d["eksik_arac"] += [a for a in y["eksik_arac"] if a not in d["eksik_arac"]]
                d["eksik_data"] += [a for a in y["eksik_data"] if a not in d["eksik_data"]]
    return d


def bilge(model):
    """Bilge satırı. Dayanak ustanın metni (dil_adim/bilge.SKILL.md, olduğu gibi):
      "Bilge eşittir görevi anlamak tanımlamak ve dogru ise uygulamaktır."
      "Dogruluk eşit değildir.yanlıs komutu uygulamak."
      "Dogruluk bildiğin işi yapmak ve ögrenmektir."
    Okuma (Claude'un; eski arayüzdeki satırın yeni modele karşılığı): anlamak = komut bir anlama bağlandı;
    tanımlamak = o anlam için arşivde yöntem var; doğru ise uygulamak = gereklilik tam karşılandıysa model çıktıyı
    verir, karşılanmadıysa uygulamaz. Bilge işi kendisi yapmaz ve arşive yazmaz; satır modelin durumunun yazısıdır."""
    d = model_durumu(model)
    son = ("bildiği iş, uygular" if d["uyguladi"] else
           "bildiği iş, gereklilik karşılanmadı, uygulamaz" if d["tanimladi"] else "bilmediği iş, uygulamaz")
    return ("görevi anladı" if d["anladi"] else "görevi anlamadı") + "; " + (
        "tanımladı" if d["tanimladi"] else "tanımlayamadı") + "; " + son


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
                d = model_durumu(model)
                eksik = (["araç yok: " + ", ".join(d["eksik_arac"])] if d["eksik_arac"] else []) + (
                    ["data yok: " + ", ".join(d["eksik_data"])] if d["eksik_data"] else [])
                deger = "bilmiyorum (" + ("; ".join(eksik) if eksik else model["neden"]) + ")"
            metinler.append(y["ad"] + ": " + (deger if deger is not None else "bilmiyorum"))
        metinler.append("bilge: " + bilge(model))
    else:
        metinler.append("bilmiyorum")
    satirlar, sinir = [], ayar["satir_sinir"]
    for metin in metinler:
        satirlar += [metin[i:i + sinir] for i in range(0, len(metin), sinir)]
    return {"baslik": ayar["baslik"], "metin": tur["metin"], "satirlar": satirlar, "tumce": tumce,
            "bilge": bilge(model) if degerler else None,
            "yuvalar": {y["etiket"]: {"durum": "gecti" if y["ad"] in degerler else "bilmiyorum",
                                      "deger": degerler.get(y["ad"])} for y in ayar["yuvalar"]}}


if __name__ == "__main__":
    data = dict(a.split("=", 1) for a in sys.argv[2:])
    for satir in goster(yuvalar(sys.argv[1], data))["satirlar"]:
        print(satir)
