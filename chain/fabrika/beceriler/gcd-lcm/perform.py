import math as _gcdl_math
import re as _gcdl_re

_GCDL_DESEN = _gcdl_re.compile(r"[0-9]{1,32}")
_GCDL_SINIR = 10 ** 32  # EKOK en çok 32 basamak


def _gcdl_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _gcdl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("gecersiz sutun adi")
    return deger


def _gcdl_sayi(metin):
    if not _GCDL_DESEN.fullmatch(metin):
        raise ValueError("negatif olmayan tam sayi degil")
    return int(metin)


def perform(request):
    _gcdl_istek_denetle(request, ("table", "a_column", "b_column", "gcd_column", "lcm_column"))
    a_adi, b_adi = _gcdl_ad(request["a_column"]), _gcdl_ad(request["b_column"])
    ebob_adi, ekok_adi = _gcdl_ad(request["gcd_column"]), _gcdl_ad(request["lcm_column"])
    if ebob_adi == ekok_adi:
        raise ValueError("yeni sutun adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    a_yer, b_yer = sutun_yeri(sutunlar, a_adi), sutun_yeri(sutunlar, b_adi)
    yeni_sutun(sutunlar, ebob_adi)
    yeni_sutun(sutunlar, ekok_adi)
    yeni = []
    for satir in satirlar:
        a, b = _gcdl_sayi(satir[a_yer]), _gcdl_sayi(satir[b_yer])
        ebob = _gcdl_math.gcd(a, b)
        ekok = 0 if a == 0 or b == 0 else a // ebob * b
        if ekok >= _GCDL_SINIR:
            raise ValueError("ekok 32 basamagi asiyor")
        yeni.append(satir + [str(ebob), str(ekok)])
    return {"table": {"columns": sutunlar + [ebob_adi, ekok_adi], "rows": yeni}}
