from fractions import Fraction

_HV_ALANLAR = ("table", "return_column", "confidence_levels", "portfolio_value", "confidence_column",
               "var_return_column", "var_amount_column", "cvar_return_column", "cvar_amount_column",
               "observations_column", "decimals")
_HV_YENI_ALANLAR = ("confidence_column", "var_return_column", "var_amount_column", "cvar_return_column",
                    "cvar_amount_column", "observations_column")
_HV_C_ALT, _HV_C_UST = Fraction(1, 2), Fraction(9999, 10000)


def _hv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_HV_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _hv_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _hv_tavan(deger):
    return -((-deger).__floor__())


def _hv_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yok; 32 tam basamağı aşan ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + str(birim // olcek)
    if basamak:
        metin += f".{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _hv_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")

    duzeyler = request["confidence_levels"]
    if not isinstance(duzeyler, list) or not 1 <= len(duzeyler) <= 5:
        raise ValueError("confidence_levels")
    c_degerleri = []
    for metin in duzeyler:
        c = Fraction(ondalik(metin))
        if not _HV_C_ALT <= c <= _HV_C_UST:
            raise ValueError("guven duzeyi aralik disi")
        if c in c_degerleri:
            raise ValueError("yinelenen guven duzeyi")
        c_degerleri.append(c)

    portfoy = Fraction(ondalik(request["portfolio_value"]))
    if portfoy <= 0:
        raise ValueError("portfolio_value")

    yeni_adlar = [_hv_ad(request[alan]) for alan in _HV_YENI_ALANLAR]
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutun adlari ayni")

    sutunlar, satirlar = tablo_ac(request["table"])
    g_yer = sutun_yeri(sutunlar, _hv_ad(request["return_column"]))
    if not satirlar:
        raise ValueError("satirsiz tablo")
    getiriler = sorted(Fraction(ondalik(satir[g_yer])) for satir in satirlar)
    n = len(getiriler)

    yeni = []
    for metin, c in zip(duzeyler, c_degerleri):
        k = _hv_tavan(n * (1 - c))
        if not 1 <= k <= n:
            raise ValueError("sira disi")  # c aralığı gereği olmaz; savunma
        var_getiri = -getiriler[k - 1]
        cvar_getiri = -sum(getiriler[:k], Fraction(0)) / k
        yeni.append([metin, _hv_yaz(var_getiri, basamak), _hv_yaz(var_getiri * portfoy, basamak),
                     _hv_yaz(cvar_getiri, basamak), _hv_yaz(cvar_getiri * portfoy, basamak), str(n)])
    return {"table": {"columns": yeni_adlar, "rows": yeni}}
