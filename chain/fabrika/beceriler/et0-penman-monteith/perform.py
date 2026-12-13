from decimal import Context as _Et0Context, Decimal as _Et0Decimal, ROUND_HALF_EVEN as _ET0_HALF_EVEN, \
    ROUND_HALF_UP as _ET0_HALF_UP, DivisionByZero as _Et0DivisionByZero, InvalidOperation as _Et0InvalidOperation, \
    Overflow as _Et0Overflow

# Sözleşmedeki hesap bağlamı K (prec=50) ve son yuvarlama bağlamı (prec=100, half_up).
_ET0_K = _Et0Context(prec=50, rounding=_ET0_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[_Et0InvalidOperation, _Et0DivisionByZero, _Et0Overflow])
_ET0_Q = _Et0Context(prec=100, rounding=_ET0_HALF_UP, Emin=-999999, Emax=999999,
                     traps=[_Et0InvalidOperation, _Et0DivisionByZero, _Et0Overflow])
_ET0_ALANLAR = ("table", "tmax_column", "tmin_column", "rh_mean_column", "wind_speed_column",
                "net_radiation_column", "altitude", "output_column", "decimals")
_ET0_SUTUN_ALANLARI = ("tmax_column", "tmin_column", "rh_mean_column", "wind_speed_column", "net_radiation_column")
_ET0_C = {ad: _Et0Decimal(ad) for ad in ("0.0065", "293", "5.26", "101.3", "0.000665", "0.6108", "17.27", "237.3",
                                          "4098", "0.408", "900", "273", "0.34", "2", "100", "1")}
_ET0_SICAKLIK_ALT, _ET0_SICAKLIK_UST = _Et0Decimal("-60"), _Et0Decimal("60")
_ET0_RAKIM_ALT, _ET0_RAKIM_UST = _Et0Decimal("-500"), _Et0Decimal("9000")


def _et0_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ET0_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _et0_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _et0_rakim(metin):
    z = ondalik(metin)
    if not _ET0_RAKIM_ALT <= z <= _ET0_RAKIM_UST:
        raise ValueError("rakim araligi")
    return z


def _et0_doygun(t):
    """e°(T) = 0.6108 · exp(17.27·T / (T + 237.3)), FAO-56 Eş. 11; adım sırası sözleşmedeki gibi."""
    c, k = _ET0_C, _ET0_K
    b1 = k.multiply(c["17.27"], t)
    b2 = k.add(t, c["237.3"])
    b3 = k.divide(b1, b2)
    b4 = k.exp(b3)
    return k.multiply(c["0.6108"], b4)


def _et0_gun(tmax, tmin, rh, u2, rn, z):
    """Sözleşmenin 1–20. adımları; kırpılmış E (Decimal) döner."""
    c, k = _ET0_C, _ET0_K
    a1 = k.multiply(c["0.0065"], z)
    a2 = k.subtract(c["293"], a1)
    a3 = k.divide(a2, c["293"])
    a4 = k.ln(a3)
    a5 = k.multiply(c["5.26"], a4)
    a6 = k.exp(a5)
    p = k.multiply(c["101.3"], a6)
    gamma = k.multiply(c["0.000665"], p)

    tmean = k.divide(k.add(tmax, tmin), c["2"])
    ex = _et0_doygun(tmax)
    en = _et0_doygun(tmin)
    em = _et0_doygun(tmean)
    es = k.divide(k.add(ex, en), c["2"])
    c1 = k.divide(rh, c["100"])
    ea = k.multiply(c1, es)
    d1 = k.multiply(c["4098"], em)
    d2 = k.add(tmean, c["237.3"])
    d3 = k.multiply(d2, d2)
    delta = k.divide(d1, d3)

    n1 = k.multiply(c["0.408"], delta)
    n2 = k.multiply(n1, rn)
    n3 = k.add(tmean, c["273"])
    n4 = k.divide(c["900"], n3)
    n5 = k.multiply(gamma, n4)
    n6 = k.multiply(n5, u2)
    n7 = k.subtract(es, ea)
    n8 = k.multiply(n6, n7)
    n = k.add(n2, n8)
    m1 = k.multiply(c["0.34"], u2)
    m2 = k.add(c["1"], m1)
    m3 = k.multiply(gamma, m2)
    dn = k.add(delta, m3)
    e50 = k.divide(n, dn)
    return _Et0Decimal(0) if e50 < 0 else e50


def perform(request):
    _et0_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_et0_ad(request[alan]) for alan in _ET0_SUTUN_ALANLARI]

    rakim = request["altitude"]
    if not isinstance(rakim, dict):
        raise ValueError("altitude nesne degil")
    if set(rakim) == {"column"}:
        z_ad, z_sabit = _et0_ad(rakim["column"]), None
        adlar.append(z_ad)
    elif set(rakim) == {"constant"}:
        z_ad, z_sabit = None, _et0_rakim(rakim["constant"])
    else:
        raise ValueError("altitude tam olarak bir alan icermeli")
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki parametrede")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]

    cikti = _et0_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    nicem = _Et0Decimal(1).scaleb(-basamak)

    yeni = []
    for satir in satirlar:
        tmax, tmin, rh, u2, rn = (ondalik(satir[yer]) for yer in yerler[:5])
        z = _et0_rakim(satir[yerler[5]]) if z_ad is not None else z_sabit
        if not _ET0_SICAKLIK_ALT <= tmin <= tmax <= _ET0_SICAKLIK_UST:
            raise ValueError("sicaklik araligi")
        if not 0 <= rh <= 100:
            raise ValueError("bagil nem araligi")
        if u2 < 0:
            raise ValueError("ruzgar negatif")
        try:
            e = _et0_gun(tmax, tmin, rh, u2, rn, z)
            yuvarlak = e.quantize(nicem, rounding=_ET0_HALF_UP, context=_ET0_Q)
        except (_Et0InvalidOperation, _Et0Overflow, _Et0DivisionByZero) as hata:
            raise ValueError("hesap tasmasi") from hata
        yeni.append(satir + [ondalik_yaz(yuvarlak)])
    return {"table": {"columns": sutunlar + [cikti], "rows": yeni}}
