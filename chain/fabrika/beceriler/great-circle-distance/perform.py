import decimal as _gcd_decimal

_GCD_ALANLAR = ("table", "lat1_column", "lon1_column", "lat2_column", "lon2_column", "radius", "output_column",
                "decimals")
_GCD_PREC = 160  # çalışma kesinliği; d ≤ π·10⁶ iken mutlak hata 1e-40'ın çok altında kalır
_GCD_BAGLAM = _gcd_decimal.Context(prec=_GCD_PREC, rounding=_gcd_decimal.ROUND_HALF_EVEN, Emin=-999999,
                                   Emax=999999, traps=[_gcd_decimal.InvalidOperation,
                                                       _gcd_decimal.DivisionByZero, _gcd_decimal.Overflow])
_GCD_ESIK = Decimal(1).scaleb(-(_GCD_PREC + 10))
_GCD_OTUZ_KESIR = Decimal(1).scaleb(-30)
_GCD_PI = []  # tek seferlik hesaplanan π (Machin), önbellek


def _gcd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_GCD_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _gcd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _gcd_atan_ters(n):
    """arctan(1/n), n ≥ 2 tam sayı; yerel bağlamda."""
    x = Decimal(1) / n
    kare = Decimal(n * n)
    toplam, terim, k = x, x, 1
    while True:
        terim = -terim / kare
        ek = terim / (2 * k + 1)
        if abs(ek) < _GCD_ESIK:
            return toplam
        toplam += ek
        k += 1


def _gcd_pi():
    if not _GCD_PI:
        with _gcd_decimal.localcontext(_GCD_BAGLAM):
            _GCD_PI.append(16 * _gcd_atan_ters(5) - 4 * _gcd_atan_ters(239))
    return _GCD_PI[0]


def _gcd_sin_derece(x):
    """sin(x°), 0 ≤ x ≤ 90 (kesin Decimal derece); 0 ve 90 kesin, ötekiler Taylor serisi."""
    if x.is_zero():
        return Decimal(0)
    if x == 90:
        return Decimal(1)
    r = x * _gcd_pi() / 180
    kare = r * r
    toplam, terim, k = r, r, 1
    while True:
        terim = -terim * kare / ((2 * k) * (2 * k + 1))
        if abs(terim) < _GCD_ESIK:
            return toplam
        toplam += terim
        k += 1


def _gcd_atan(t):
    """arctan(t), 0 ≤ t ≤ 1; üç yarılama (t → t/(1+√(1+t²))) ve Taylor serisi."""
    yarilama = 3
    for _ in range(yarilama):
        t = t / (1 + (1 + t * t).sqrt())
    kare = t * t
    toplam, terim, k = t, t, 1
    while True:
        terim = -terim * kare
        ek = terim / (2 * k + 1)
        if abs(ek) < _GCD_ESIK:
            return toplam * (2 ** yarilama)
        toplam += ek
        k += 1


def _gcd_atan2(y, x):
    """atan2(y, x), y ≥ 0, x ≥ 0, ikisi birden sıfır değil."""
    if x.is_zero():
        return _gcd_pi() / 2
    if y <= x:
        return _gcd_atan(y / x)
    return _gcd_pi() / 2 - _gcd_atan(x / y)


def _gcd_konum(satir, yer, sinir):
    deger = ondalik(satir[yer])
    if not -sinir <= deger <= sinir:
        raise ValueError("aci araligi disi")
    return deger


def _gcd_uzaklik(f1, l1, f2, l2, yaricap):
    """Derece cinsinden kesin girdilerden haversine uzaklığı (Decimal, yüksek kesinlik)."""
    with _gcd_decimal.localcontext(_GCD_BAGLAM):
        yarim_df = abs(f2 - f1) / 2  # 0..90; sin² çift fonksiyon
        dl = abs(l2 - l1)  # 0..360
        if dl > 180:
            dl = 360 - dl  # sin²(Δλ/2) = sin²((360−Δλ)/2); kesin indirgeme
        yarim_dl = dl / 2  # 0..90
        s1 = _gcd_sin_derece(yarim_df)
        s2 = _gcd_sin_derece(yarim_dl)
        c1 = _gcd_sin_derece(90 - abs(f1))  # cos φ1; ±90'da kesin 0
        c2 = _gcd_sin_derece(90 - abs(f2))
        a = s1 * s1 + c1 * c2 * s2 * s2
        if a < 0:
            a = Decimal(0)
        if a > 1:
            a = Decimal(1)
        if a.is_zero():
            return Decimal(0)
        merkez = 2 * _gcd_atan2(a.sqrt(), (1 - a).sqrt())
        return yaricap * merkez


def perform(request):
    _gcd_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_gcd_ad(request[alan]) for alan in ("lat1_column", "lon1_column", "lat2_column", "lon2_column")]
    if len(set(adlar)) != 4:
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    cikti = _gcd_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti)
    yaricap = ondalik(request["radius"])
    if not 0 < yaricap <= 1000000:
        raise ValueError("yaricap araligi disi")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    noktalar = []
    for satir in satirlar:  # önce bütün hücreler denetlenir; kısmi sonuç yok
        noktalar.append((_gcd_konum(satir, yerler[0], 90), _gcd_konum(satir, yerler[1], 180),
                         _gcd_konum(satir, yerler[2], 90), _gcd_konum(satir, yerler[3], 180)))
    yeni = []
    for satir, (f1, l1, f2, l2) in zip(satirlar, noktalar):
        d = _gcd_uzaklik(f1, l1, f2, l2, yaricap)
        ara = d.quantize(_GCD_OTUZ_KESIR, rounding=_gcd_decimal.ROUND_HALF_EVEN, context=BAGLAM)
        yeni.append(satir + [ondalik_yaz(yuvarla(ara, basamak, "half_up"))])
    return {"table": {"columns": sutunlar + [cikti], "rows": yeni}}
