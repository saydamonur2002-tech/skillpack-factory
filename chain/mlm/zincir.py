"""Mantıksal model (MLM) zinciri: Komut -> Mimari işlem -> Çıktı.

Zincir karar vermez; yedi becerinin çıktısını sırayla birbirine taşır ve ilk "bilmiyorum"da durur.
x (mlm-parcala) -> y (mlm-iliskilendir) komuta bakar; z (mlm-gereklilik) yalnız başlangıç durumuna (data, araç)
bakar, komuttan bağımsızdır; c (mlm-esle) ikisini birleştirir. Sonra seçilen yöntemin adımları yazıldığı sırayla
yürür, mlm-topla birleştirir, mlm-sina çıktıyı sınar.

Arşiv (sabit harita; model onu değiştirmez):
  {"dil": {söz: sembol},
   "bagintilar": [{"semboller": [...], "anlam": ad}],
   "yontemler": [{"ad": ad, "anlam": ad, "kalip": metin, "adimlar": [adım, ...]}]}
Adım:
  {"is": "aktar", "data": data adı, "yer": yer adı}                      data olduğu gibi yere aktarılır
  {"is": "arac", "arac": araç adı, "girdi": {alan: kaynak}, "yer": yer adı}   kaynak: {"data": ad} | {"yer": ad}
Yöntemin gerekliliği adımlarından okunur: adı geçen her data ve her araç. Bir adım yalnız datayı ve kendinden
önceki adımların yerini kullanabilir (neden -> sonuç sırası).

Araç bir Skillpack'tir; model araç kodu taşımaz. Çağıran `araclar` ile ad -> işlev(girdi) verir; işlev metin
döndürür, yapamazsa ValueError atar. Model ağa, saate, dosyaya bakmaz: data çağıranın verdiği {ad: metin}'dir.
"""
import importlib.util
from pathlib import Path

_BECERILER = Path(__file__).resolve().parent / "beceriler"
_YUKLU = {}


def beceri(ad):
    """beceriler/<ad>/perform.py içindeki perform işlevi."""
    if ad not in _YUKLU:
        spec = importlib.util.spec_from_file_location(ad.replace("-", "_"), _BECERILER / ad / "perform.py")
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        _YUKLU[ad] = modul.perform
    return _YUKLU[ad]


def yontem_denetle(y):
    """Yöntem kaydının biçimi; (gereken data adları, gereken araç adları) döner. Bozuk kayıt ValueError."""
    if not isinstance(y, dict) or set(y) != {"ad", "anlam", "kalip", "adimlar"} \
            or not isinstance(y["adimlar"], list) or not y["adimlar"]:
        raise ValueError("yontem")
    data, araclar, yerler = [], [], []
    for a in y["adimlar"]:
        if not isinstance(a, dict) or a.get("is") not in ("aktar", "arac") or not isinstance(a.get("yer"), str) \
                or not a["yer"] or a["yer"] in yerler:
            raise ValueError("adim")
        if a["is"] == "aktar":
            if set(a) != {"is", "data", "yer"} or not isinstance(a["data"], str):
                raise ValueError("aktar adimi")
            kaynaklar = [{"data": a["data"]}]
        else:
            if set(a) != {"is", "arac", "girdi", "yer"} or not isinstance(a["arac"], str) or not a["arac"] \
                    or not isinstance(a["girdi"], dict):
                raise ValueError("arac adimi")
            if a["arac"] not in araclar:
                araclar.append(a["arac"])
            kaynaklar = list(a["girdi"].values())
        for k in kaynaklar:
            if not isinstance(k, dict) or len(k) != 1 or next(iter(k)) not in ("data", "yer") \
                    or not isinstance(next(iter(k.values())), str) or not next(iter(k.values())):
                raise ValueError("kaynak")
            if "yer" in k and k["yer"] not in yerler:
                raise ValueError("sonraki yere basvuru")
            if "data" in k and k["data"] not in data:
                data.append(k["data"])
        yerler.append(a["yer"])
    return data, araclar


def tur(komut, data, arsiv, araclar=None):
    """Bir komut. Dönüş: {"durum": "gecti" | "kaldi" | "bilmiyorum", "metin": metin | None, "neden": ad | None,
    "iz": [{"beceri": ad, "sonuc": becerinin sonucu}]}. iz turun hafızasıdır: hangi adım ne dedi."""
    araclar = araclar or {}
    if not isinstance(data, dict) or not all(isinstance(a, str) and a and isinstance(v, str) for a, v in data.items()):
        raise ValueError("data")
    iz = []

    def cagir(ad, girdi):
        sonuc = beceri(ad)(girdi)
        iz.append({"beceri": ad, "sonuc": sonuc})
        return sonuc

    def bitir(durum, metin=None, neden=None):
        return {"durum": durum, "metin": metin, "neden": neden, "iz": iz}

    gerekenler = {m["ad"]: yontem_denetle(m) for m in arsiv["yontemler"]}
    if len(gerekenler) != len(arsiv["yontemler"]):
        raise ValueError("yinelenen yontem adi")
    x = cagir("mlm-parcala", {"komut": komut, "dil": arsiv["dil"]})
    if x["durum"] != "tamam":
        return bitir("bilmiyorum", neden=x["neden"])
    y = cagir("mlm-iliskilendir", {"semboller": [p["sembol"] for p in x["parcalar"]],
                                   "bagintilar": arsiv["bagintilar"]})
    if y["durum"] != "tamam":
        return bitir("bilmiyorum", neden=y["neden"])
    z = cagir("mlm-gereklilik", {
        "yontemler": [{"ad": ad, "data": g[0], "araclar": g[1]} for ad, g in gerekenler.items()],
        "data": sorted(data), "araclar": sorted(araclar)})
    karsilandi = {k["ad"]: k["karsilandi"] for k in z["yontemler"]}
    c = cagir("mlm-esle", {"anlam": y["anlam"], "yontemler": [
        {"ad": m["ad"], "anlam": m["anlam"], "karsilandi": karsilandi[m["ad"]], "adim_sayisi": len(m["adimlar"])}
        for m in arsiv["yontemler"]]})
    if c["durum"] != "tamam":
        return bitir("bilmiyorum", neden=c["neden"])
    yontem = next(m for m in arsiv["yontemler"] if m["ad"] == c["yontem"])
    yerler = {}
    for a in yontem["adimlar"]:
        if a["is"] == "aktar":
            yerler[a["yer"]] = {"deger": data[a["data"]], "kaynak": "data"}
            continue
        girdi = {alan: data[k["data"]] if "data" in k else yerler[k["yer"]]["deger"] for alan, k in a["girdi"].items()}
        try:
            deger = araclar[a["arac"]](girdi)
            if not isinstance(deger, str):
                raise ValueError("arac metin vermedi")
        except ValueError:
            iz.append({"beceri": "arac:" + a["arac"], "sonuc": {"durum": "hata"}})
            return bitir("kaldi", neden="arac-hatasi")
        iz.append({"beceri": "arac:" + a["arac"], "sonuc": {"durum": "tamam", "deger": deger}})
        yerler[a["yer"]] = {"deger": deger, "kaynak": "arac"}
    metin = cagir("mlm-topla", {"kalip": yontem["kalip"], "yerler": {ad: v["deger"] for ad, v in yerler.items()}})["metin"]
    s = cagir("mlm-sina", {"kalip": yontem["kalip"], "adim_yerleri": [a["yer"] for a in yontem["adimlar"]],
                           "yerler": yerler, "metin": metin})
    if s["durum"] != "gecti":
        return bitir("kaldi", neden=s["neden"])
    return bitir("gecti", metin=metin)
