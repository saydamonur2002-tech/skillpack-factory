import math as _frrd_math
import re as _frrd_re

_FRRD_DESEN = _frrd_re.compile(r"(-?[0-9]{1,32})/(-?[0-9]{1,32})")


def _frrd_istek_denetle(request, alanlar):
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


def _frrd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("gecersiz sutun adi")
    return deger


def _frrd_sadelestir(metin):
    eslesme = _FRRD_DESEN.fullmatch(metin)
    if not eslesme:
        raise ValueError("kesir degil")
    pay, payda = int(eslesme.group(1)), int(eslesme.group(2))
    if payda == 0:
        raise ValueError("payda sifir")
    if payda < 0:
        pay, payda = -pay, -payda
    bolen = _frrd_math.gcd(pay, payda)
    return f"{pay // bolen}/{payda // bolen}"


def perform(request):
    _frrd_istek_denetle(request, ("table", "fraction_column", "result_column"))
    kesir_adi, sonuc_adi = _frrd_ad(request["fraction_column"]), _frrd_ad(request["result_column"])
    sutunlar, satirlar = tablo_ac(request["table"])
    yer = sutun_yeri(sutunlar, kesir_adi)
    yeni_sutun(sutunlar, sonuc_adi)
    yeni = [satir + [_frrd_sadelestir(satir[yer])] for satir in satirlar]
    return {"table": {"columns": sutunlar + [sonuc_adi], "rows": yeni}}
