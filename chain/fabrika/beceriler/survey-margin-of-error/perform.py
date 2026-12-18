from fractions import Fraction
from math import isqrt as _moe_isqrt

_MOE_ZORUNLU = ("table", "count_column", "z", "decimals", "proportion_column", "margin_column")
_MOE_SECIMLI = ("population",)


def _moe_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_MOE_ZORUNLU) <= set(request) <= set(_MOE_ZORUNLU + _MOE_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _moe_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _moe_tam_sayi(deger, alt, ust):
    """JSON tam sayısı (bool değil) ve alt ≤ değer ≤ ust."""
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _moe_yaz(birim, basamak):
    """10^−basamak cinsinden negatif olmayan tam sayı → tam `basamak` kesir basamaklı metin."""
    if basamak == 0:
        metin = str(birim)
    else:
        olcek = 10 ** basamak
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _moe_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    s_yer = sutun_yeri(sutunlar, _moe_ad(request["count_column"]))
    oran_adi, pay_adi = _moe_ad(request["proportion_column"]), _moe_ad(request["margin_column"])
    if oran_adi == pay_adi:
        raise ValueError("cikti adlari ayni")
    yeni_sutun(sutunlar, oran_adi)
    yeni_sutun(sutunlar, pay_adi)
    z = Fraction(ondalik(request["z"]))
    if z <= 0:
        raise ValueError("z pozitif degil")
    evren = _moe_tam_sayi(request["population"], 2, 10 ** 32 - 1) if "population" in request else None
    basamak = _moe_tam_sayi(request["decimals"], 0, 8)

    sayilar = []
    for satir in satirlar:
        sayi = Fraction(ondalik(satir[s_yer]))
        if sayi < 0 or sayi.denominator != 1:
            raise ValueError("sayi negatif ya da tam degil")
        sayilar.append(sayi.numerator)
    n = sum(sayilar)
    if n == 0:
        raise ValueError("toplam sifir")
    if evren is not None and n > evren:
        raise ValueError("orneklem evrenden buyuk")
    duzeltme = Fraction(evren - n, evren - 1) if evren is not None else Fraction(1)
    olcek = 10 ** basamak

    yeni = []
    for satir, sayi in zip(satirlar, sayilar):
        p = Fraction(sayi, n)
        oran_birim = (100 * p * olcek + Fraction(1, 2)).__floor__()  # half_up, değer ≥ 0
        q = 10000 * z * z * p * (1 - p) / n * duzeltme  # M², kesin
        t = 4 * olcek * olcek * q
        k = (_moe_isqrt(t.__floor__()) + 1) // 2  # (2k − 1)² ≤ T < (2k + 1)²; T = 0 → 0
        yeni.append(satir + [_moe_yaz(oran_birim, basamak), _moe_yaz(k, basamak)])
    return {"table": {"columns": sutunlar + [oran_adi, pay_adi], "rows": yeni}}
