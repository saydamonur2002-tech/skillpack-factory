from fractions import Fraction as _MR_Kesir

_MR_ALANLAR = ("table", "feed_grade", "concentrate_grade", "tailing_grade", "decimals")
_MR_CIKTI = ("concentrate_yield_pct", "recovery_pct")


def _mr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    return basamak


def _mr_kaynak(kaynak, sutunlar):
    """("sutun", yer) ya da ("sabit", Fraction); nesnede tam olarak column ya da constant bulunur."""
    if not isinstance(kaynak, dict) or len(kaynak) != 1:
        raise ValueError("kaynak tek alanli nesne degil")
    if "column" in kaynak:
        ad = kaynak["column"]
        if not isinstance(ad, str) or not ad:
            raise ValueError("sutun adi")
        return ("sutun", sutun_yeri(sutunlar, ad))
    if "constant" in kaynak:
        return ("sabit", _MR_Kesir(ondalik(kaynak["constant"])))
    raise ValueError("bilinmeyen kaynak anahtari")


def _mr_deger(kaynak, satir):
    tur, deger = kaynak
    return _MR_Kesir(ondalik(satir[deger])) if tur == "sutun" else deger


def _mr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _MR_Kesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    basamak = _mr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _MR_CIKTI:
        yeni_sutun(sutunlar, ad)
    f_k = _mr_kaynak(request["feed_grade"], sutunlar)
    c_k = _mr_kaynak(request["concentrate_grade"], sutunlar)
    t_k = _mr_kaynak(request["tailing_grade"], sutunlar)
    # Sabitler satır olmasa da kendi aralıklarıyla denetlenir: f > 0, c > 0, t ≥ 0.
    for (tur, deger), pozitif in ((f_k, True), (c_k, True), (t_k, False)):
        if tur == "sabit" and (deger <= 0 if pozitif else deger < 0):
            raise ValueError("sabit aralik disi")

    yeni = []
    for satir in satirlar:
        f, c, t = _mr_deger(f_k, satir), _mr_deger(c_k, satir), _mr_deger(t_k, satir)
        if not 0 <= t < f < c:
            raise ValueError("tenorler 0 <= t < f < c kosulunu saglamiyor")
        verim = (f - t) / (c - t) * 100
        kazanim = c * (f - t) / (f * (c - t)) * 100
        yeni.append(satir + [_mr_yaz(verim, basamak), _mr_yaz(kazanim, basamak)])
    return {"table": {"columns": sutunlar + list(_MR_CIKTI), "rows": yeni}}
