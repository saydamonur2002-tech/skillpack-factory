_RS_CIKTI_ADLARI = ("shadow_length", "row_gap", "row_pitch")
_RS_ZORUNLU = ("table", "length_column", "tilt_column", "sun_elevation_column", "decimals")
_RS_SECIMLI = ("azimuth_offset_column",)
# 150 anlamlı basamak: geçerli girdide değerler < 1e42, mutlak hata 1e-40 sınırının çok altında kalır.
_RS_BAGLAM = Context(prec=150, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])
_RS_ESIK = Decimal("1e-170")


def _rs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_RS_ZORUNLU) <= set(request) <= set(_RS_ZORUNLU) | set(_RS_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _rs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rs_atan_ters(n, olcek):
    """atan(1/n) · olcek, tam sayı sabit noktalı (Machin serisi için)."""
    terim = olcek // n
    toplam, k, isaret, n2 = terim, 1, 1, n * n
    while terim:
        terim //= n2
        k += 2
        isaret = -isaret
        toplam += isaret * (terim // k)
    return toplam


def _rs_pi():
    """π, Machin formülüyle 180 basamak (20 koruma basamağı atılarak) → 160 kesir basamaklı Decimal."""
    olcek = 10 ** 180
    pi = 16 * _rs_atan_ters(5, olcek) - 4 * _rs_atan_ters(239, olcek)
    return Decimal(pi // 10 ** 20).scaleb(-160, context=_RS_BAGLAM)


def _rs_sin_cos(x):
    """|x| ≤ π/2 için (sin x, cos x), Taylor serisi, _RS_BAGLAM ile."""
    c = _RS_BAGLAM
    x2 = c.multiply(x, x)
    sin_t, cos_t = Decimal(0), Decimal(0)
    terim, n = x, 1  # sin terimi x^n/n!
    while abs(terim) > _RS_ESIK:
        sin_t = c.add(sin_t, terim)
        terim = c.divide(c.minus(c.multiply(terim, x2)), Decimal((n + 1) * (n + 2)))
        n += 2
    terim, n = Decimal(1), 0  # cos terimi x^n/n!
    while abs(terim) > _RS_ESIK:
        cos_t = c.add(cos_t, terim)
        terim = c.divide(c.minus(c.multiply(terim, x2)), Decimal((n + 1) * (n + 2)))
        n += 2
    return sin_t, cos_t


def _rs_yaz(deger, basamak):
    """Önce 30 kesir basamağına half_even (ara değer), sonra `basamak`a half_up; -0 yazılmaz, desen dışı → ValueError."""
    ara = yuvarla(deger, 30, "half_even")
    return ondalik_yaz(yuvarla(ara, basamak, "half_up"))


def perform(request):
    _rs_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_rs_ad(request["length_column"]), _rs_ad(request["tilt_column"]),
             _rs_ad(request["sun_elevation_column"])]
    azimut_var = "azimuth_offset_column" in request
    if azimut_var:
        adlar.append(_rs_ad(request["azimuth_offset_column"]))
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun adi")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    for ad in _RS_CIKTI_ADLARI:
        yeni_sutun(sutunlar, ad)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    c = _RS_BAGLAM
    derece = c.divide(_rs_pi(), Decimal(180)) if satirlar else None
    yeni = []
    for satir in satirlar:
        boy = ondalik(satir[yerler[0]])
        egim = ondalik(satir[yerler[1]])
        gunes = ondalik(satir[yerler[2]])
        sapma = ondalik(satir[yerler[3]]) if azimut_var else Decimal(0)
        if not boy > 0:
            raise ValueError("L > 0 degil")
        if not 0 <= egim <= 90:
            raise ValueError("egim araligi")
        if not 0 < gunes < 90:
            raise ValueError("gunes yuksekligi araligi")
        if not -90 < sapma < 90:
            raise ValueError("azimut sapmasi araligi")
        sin_b, cos_b = _rs_sin_cos(c.multiply(egim, derece))
        sin_h, cos_h = _rs_sin_cos(c.multiply(gunes, derece))
        _, cos_g = _rs_sin_cos(c.multiply(sapma.copy_abs(), derece))
        yukseklik = c.multiply(boy, sin_b)  # Δh
        golge = c.divide(c.multiply(yukseklik, cos_h), sin_h)  # Δh / tan h
        bosluk = c.multiply(golge, cos_g)  # Δh · cos γ / tan h
        adim = c.add(c.multiply(boy, cos_b), bosluk)  # yuvarlanmamış değerlerle
        yeni.append(satir + [_rs_yaz(golge, basamak), _rs_yaz(bosluk, basamak), _rs_yaz(adim, basamak)])
    return {"table": {"columns": sutunlar + list(_RS_CIKTI_ADLARI), "rows": yeni}}
