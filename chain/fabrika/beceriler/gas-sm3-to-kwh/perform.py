from fractions import Fraction as _GK_Kesir

_GK_ALANLAR = ("table", "volume_column", "calorific_value", "calorific_unit", "decimals")
_GK_SONUC_ADI = "energy_kwh"
_GK_CARPANLAR = {"kWh/Sm3": _GK_Kesir(1), "kcal/Sm3": _GK_Kesir(41868, 10000) / 3600}  # = 1163/1000000 tam


def _gk_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_GK_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _gk_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _gk_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("eksi sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _GK_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if len(str(tam)) > 32 or not ONDALIK_DESENI.fullmatch(metin):  # tam kısım ≥ 10^32 → geçersiz
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _gk_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    yeni_sutun(sutunlar, _GK_SONUC_ADI)
    hacim_yer = sutun_yeri(sutunlar, _gk_ad(request["volume_column"]))

    isil = request["calorific_value"]
    if not isinstance(isil, dict):
        raise ValueError("isil deger nesne degil")
    if set(isil) == {"column"}:
        isil_adi = _gk_ad(isil["column"])
        if isil_adi == request["volume_column"]:
            raise ValueError("ayni sutun iki parametrede")
        isil_yer, isil_sabit = sutun_yeri(sutunlar, isil_adi), None
    elif set(isil) == {"constant"}:
        isil_yer, isil_sabit = None, _GK_Kesir(ondalik(isil["constant"]))
        if isil_sabit <= 0:
            raise ValueError("isil deger pozitif degil")
    else:
        raise ValueError("isil deger tam olarak bir alan icermeli")

    birim = request["calorific_unit"]
    if not isinstance(birim, str) or birim not in _GK_CARPANLAR:
        raise ValueError("isil deger birimi")
    carpan = _GK_CARPANLAR[birim]

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    yeni = []
    for satir in satirlar:
        hacim = _GK_Kesir(ondalik(satir[hacim_yer]))
        if hacim < 0:
            raise ValueError("eksi hacim")
        if isil_yer is None:
            h = isil_sabit
        else:
            h = _GK_Kesir(ondalik(satir[isil_yer]))
            if h <= 0:
                raise ValueError("isil deger pozitif degil")
        yeni.append(satir + [_gk_yaz(hacim * h * carpan, basamak)])
    return {"table": {"columns": sutunlar + [_GK_SONUC_ADI], "rows": yeni}}
