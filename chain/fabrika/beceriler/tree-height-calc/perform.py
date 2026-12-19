_TH_K = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                traps=[InvalidOperation, DivisionByZero, Overflow])
_TH_PI = Decimal("3.1415926535897932384626433832795028841971693993751")
_TH_E = Decimal("1E-60")
_TH_180 = Decimal(180)
_TH_BIR = Decimal(1)
_TH_SINIR = Decimal(80)
_TH_ALANLAR = ("table", "distance_column", "top_angle_column", "base_angle_column", "decimals")
_TH_SONUC_ADI = "height_m"


def _th_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TH_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _th_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _th_sin(x):
    """Maclaurin: t = x; her adımda t = −(t·x²)/((2k)(2k+1)); |t| < E olan terim eklenmez."""
    x2 = _TH_K.multiply(x, x)
    t, toplam, k = x, x, 1
    while True:
        q = _TH_K.multiply(t, x2)
        t = _TH_K.minus(_TH_K.divide(q, Decimal((2 * k) * (2 * k + 1))))
        if t.copy_abs() < _TH_E:
            return toplam
        toplam = _TH_K.add(toplam, t)
        k += 1


def _th_cos(x):
    """Maclaurin: t = 1; her adımda t = −(t·x²)/((2k−1)(2k)); |t| < E olan terim eklenmez."""
    x2 = _TH_K.multiply(x, x)
    t, toplam, k = _TH_BIR, _TH_BIR, 1
    while True:
        q = _TH_K.multiply(t, x2)
        t = _TH_K.minus(_TH_K.divide(q, Decimal((2 * k - 1) * (2 * k))))
        if t.copy_abs() < _TH_E:
            return toplam
        toplam = _TH_K.add(toplam, t)
        k += 1


def _th_tan(aci):
    x = _TH_K.divide(_TH_K.multiply(aci, _TH_PI), _TH_180)
    return _TH_K.divide(_th_sin(x), _th_cos(x))


def _th_aci(metin):
    aci = ondalik(metin)
    if not -_TH_SINIR <= aci <= _TH_SINIR:
        raise ValueError("aci aralik disi")
    return aci


def perform(request):
    _th_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_th_ad(request[alan]) for alan in _TH_ALANLAR[1:4]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun")
    d_yer, ust_yer, alt_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    yeni_sutun(sutunlar, _TH_SONUC_ADI)

    yeni = []
    for satir in satirlar:
        mesafe = ondalik(satir[d_yer])
        if mesafe <= 0:
            raise ValueError("mesafe pozitif degil")
        ust, alt = _th_aci(satir[ust_yer]), _th_aci(satir[alt_yer])
        if not ust > alt:
            raise ValueError("tepe acisi dip acisindan buyuk degil")
        try:
            fark = _TH_K.subtract(_th_tan(ust), _th_tan(alt))
            boy = _TH_K.multiply(mesafe, fark)
            metin = ondalik_yaz(yuvarla(boy, basamak, "half_up"))  # 32 tam basamağı aşan → ValueError
        except (InvalidOperation, Overflow, DivisionByZero):
            raise ValueError("aritmetik sinir") from None
        yeni.append(satir + [metin])
    return {"table": {"columns": sutunlar + [_TH_SONUC_ADI], "rows": yeni}}
