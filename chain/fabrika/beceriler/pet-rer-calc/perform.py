from fractions import Fraction
from math import isqrt as _prc_isqrt

_PRC_ALANLAR = ("table", "weight_column", "factor_column", "rer_column", "energy_column", "decimals")
_PRC_BOSLUK = " \t\n\r"


def _prc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PRC_ALANLAR):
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
        raise ValueError("decimals")


def _prc_ad(deger):
    """Boş olmayan, yalnız U+0020/U+0009/U+000A/U+000D'den oluşmayan dizgi; kırpma yok."""
    if not isinstance(deger, str) or not deger.strip(_PRC_BOSLUK):
        raise ValueError("sutun adi")
    return deger


def _prc_sayi(metin, ust):
    deger = Fraction(ondalik(metin))
    if not 0 < deger <= ust:
        raise ValueError("aralik disi")
    return deger


def _prc_kok_yuvarla(olcek, agirlik):
    """N = olcek × agirlik^(3/4) değerinin half_up tam sayıya yuvarlanmışı; yalnız tam sayı aritmetiği."""
    x = olcek ** 4 * agirlik ** 3  # Y^4, kesin kesir
    a, b = x.numerator, x.denominator
    k = _prc_isqrt(_prc_isqrt(a // b))  # k^4 ≤ X < (k+1)^4
    if not (k ** 4 * b <= a < (k + 1) ** 4 * b):
        raise ValueError("kok hesabi")
    return k + 1 if (2 * k + 1) ** 4 * b <= 16 * a else k


def _prc_yaz(birim, basamak):
    olcek = 10 ** basamak
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _prc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    kilo_adi = _prc_ad(request["weight_column"])
    katsayi_adi = _prc_ad(request["factor_column"])
    rer_adi = _prc_ad(request["rer_column"])
    enerji_adi = _prc_ad(request["energy_column"])
    if kilo_adi == katsayi_adi or rer_adi == enerji_adi:
        raise ValueError("cakisan sutun adi")
    kilo_yer = sutun_yeri(sutunlar, kilo_adi)
    katsayi_yer = sutun_yeri(sutunlar, katsayi_adi)
    yeni_sutun(sutunlar, rer_adi)
    yeni_sutun(sutunlar, enerji_adi)
    basamak = request["decimals"]
    taban = 70 * 10 ** basamak

    yeni = []
    for satir in satirlar:
        kilo = _prc_sayi(satir[kilo_yer], 1000)
        katsayi = _prc_sayi(satir[katsayi_yer], 10)
        rer = _prc_kok_yuvarla(Fraction(taban), kilo)
        enerji = _prc_kok_yuvarla(taban * katsayi, kilo)
        yeni.append(satir + [_prc_yaz(rer, basamak), _prc_yaz(enerji, basamak)])
    return {"table": {"columns": sutunlar + [rer_adi, enerji_adi], "rows": yeni}}
