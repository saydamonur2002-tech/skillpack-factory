from fractions import Fraction

_GL_ALANLAR = ("table", "gi_column", "carb_column", "load_column", "class_column", "decimals")
_GL_ON = Fraction(10)
_GL_YIRMI = Fraction(20)
_GL_YUZ = Fraction(100)


def _gl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_GL_ALANLAR):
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
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 4:
        raise ValueError("decimals")


def _gl_ad(deger):
    """İstekteki ad: dizgi, boş değil, yalnız boşluk karakterlerinden oluşmuyor; kırpma yok."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _gl_sayi(metin):
    """Ondalık metin → kesin Fraction (desen tablo.py'deki ondalik ile denetlenir; -0 sıfırdır)."""
    return Fraction(ondalik(metin))


def _gl_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if len(str(tam)) > 32 or not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _gl_sinif(yuk):
    if yuk <= _GL_ON:
        return "low"
    if yuk < _GL_YIRMI:
        return "medium"
    return "high"


def perform(request):
    _gl_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    gi_adi, kh_adi = _gl_ad(request["gi_column"]), _gl_ad(request["carb_column"])
    yuk_adi, sinif_adi = _gl_ad(request["load_column"]), _gl_ad(request["class_column"])
    if gi_adi == kh_adi:
        raise ValueError("girdi sutunlari ayni")
    gi_yer, kh_yer = sutun_yeri(sutunlar, gi_adi), sutun_yeri(sutunlar, kh_adi)
    yeni_sutun(sutunlar, yuk_adi)
    yeni_sutun(sutunlar, sinif_adi)
    if yuk_adi == sinif_adi:
        raise ValueError("cikti adlari ayni")
    basamak = request["decimals"]
    yeni = []
    for satir in satirlar:
        gi = _gl_sayi(satir[gi_yer])
        if not 0 <= gi <= _GL_YUZ:
            raise ValueError("GI aralik disi")
        kh = _gl_sayi(satir[kh_yer])
        if kh < 0:
            raise ValueError("karbonhidrat negatif")
        yuk = gi * kh / _GL_YUZ
        yeni.append(satir + [_gl_yaz(yuk, basamak), _gl_sinif(yuk)])
    return {"table": {"columns": sutunlar + [yuk_adi, sinif_adi], "rows": yeni}}
