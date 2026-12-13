import re as _re_sp
from datetime import date as _sp_date
from decimal import localcontext as _sp_localcontext

_SP_ZAMAN_DESENI = _re_sp.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2}) ([0-9]{2}):([0-9]{2})(?::([0-9]{2}))?")
_SP_ALANLAR = ("table", "datetime_column", "latitude_column", "longitude_column", "decimals")
_SP_YENI = ("elevation", "azimuth")
# Ara hesap bağlamı: 120 anlamlı basamak; açılar |·| ≤ ~2200 olduğundan mutlak hata ≪ 1e-40.
_SP_BAGLAM = Context(prec=120, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])


def _sp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sp_atan_ters(n):
    """arctan(1/n), n tam sayı > 1; Taylor serisi (bağlam etkin olmalı)."""
    n2 = n * n
    terim = Decimal(1) / n
    toplam, k, isaret = terim, 1, -1
    esik = Decimal(10) ** -(_SP_BAGLAM.prec + 5)
    while True:
        terim = terim / n2
        parca = terim / (2 * k + 1)
        if parca < esik:
            return toplam
        toplam += isaret * parca
        isaret, k = -isaret, k + 1


with _sp_localcontext(_SP_BAGLAM):
    _SP_PI = 16 * _sp_atan_ters(5) - 4 * _sp_atan_ters(239)  # Machin
    _SP_IKI_PI = 2 * _SP_PI
    _SP_YARIM_PI = _SP_PI / 2
    _SP_DERECE = _SP_PI / 180


def _sp_sin_cos(x):
    """(sin x, cos x); x önce [−π, π] aralığına indirgenir, sonra Taylor."""
    x = x - _SP_IKI_PI * (x / _SP_IKI_PI).to_integral_value(rounding=ROUND_HALF_EVEN)
    esik = Decimal(10) ** -(_SP_BAGLAM.prec + 5)
    kare = x * x
    s_terim, c_terim = x, Decimal(1)
    s_top, c_top = s_terim, c_terim
    n = 1
    while abs(s_terim) >= esik or abs(c_terim) >= esik:
        c_terim = -c_terim * kare / ((2 * n - 1) * (2 * n))
        s_terim = -s_terim * kare / ((2 * n) * (2 * n + 1))
        c_top += c_terim
        s_top += s_terim
        n += 1
    return s_top, c_top


def _sp_atan(x):
    """arctan x, her gerçel x; |x| > 1 için π/2 − atan(1/x), sonra yarım açı indirgemesi ve Taylor."""
    if x.is_zero():
        return Decimal(0)
    if x < 0:
        return -_sp_atan(-x)
    if x > 1:
        return _SP_YARIM_PI - _sp_atan(1 / x)
    kat = 1
    while x > Decimal("0.05"):
        x = x / (1 + (1 + x * x).sqrt())
        kat *= 2
    esik = Decimal(10) ** -(_SP_BAGLAM.prec + 5)
    kare = x * x
    terim, toplam, k = x, x, 1
    while True:
        terim = -terim * kare
        parca = terim / (2 * k + 1)
        if abs(parca) < esik:
            return kat * toplam
        toplam += parca
        k += 1


def _sp_atan2(y, x):
    if x > 0:
        return _sp_atan(y / x)
    if x < 0:
        return _sp_atan(y / x) + (_SP_PI if y >= 0 else -_SP_PI)
    if y > 0:
        return _SP_YARIM_PI
    if y < 0:
        return -_SP_YARIM_PI
    raise ValueError("atan2(0, 0)")


def _sp_zaman(metin):
    """(yılın günü, yıldaki gün sayısı, saat, dakika, saniye); biçim ya da takvim dışıysa ValueError."""
    eslesme = _SP_ZAMAN_DESENI.fullmatch(metin) if isinstance(metin, str) else None
    if eslesme is None:
        raise ValueError("zaman degil")
    yil, ay, gun, saat, dakika = (int(eslesme.group(i)) for i in range(1, 6))
    saniye = int(eslesme.group(6)) if eslesme.group(6) is not None else 0
    tarih = _sp_date(yil, ay, gun)  # yıl 0 ya da olmayan gün → ValueError
    if saat > 23 or dakika > 59 or saniye > 59:
        raise ValueError("saat disi")
    artik = yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)
    doy = tarih.toordinal() - _sp_date(yil, 1, 1).toordinal() + 1
    return doy, 366 if artik else 365, saat, dakika, saniye


def _sp_hesap(doy, gun_sayisi, saat, dakika, saniye, enlem, boylam):
    """(yükseklik°, azimut° ya da None); _SP_BAGLAM etkin olmalı."""
    hr = saat + Decimal(dakika) / 60 + Decimal(saniye) / 3600
    g = _SP_IKI_PI / gun_sayisi * (doy - 1 + (hr - 12) / 24)
    s1, c1 = _sp_sin_cos(g)
    s2, c2 = _sp_sin_cos(2 * g)
    s3, c3 = _sp_sin_cos(3 * g)
    eqtime = Decimal("229.18") * (Decimal("0.000075") + Decimal("0.001868") * c1 - Decimal("0.032077") * s1
                                  - Decimal("0.014615") * c2 - Decimal("0.040849") * s2)
    delta = (Decimal("0.006918") - Decimal("0.399912") * c1 + Decimal("0.070257") * s1
             - Decimal("0.006758") * c2 + Decimal("0.000907") * s2
             - Decimal("0.002697") * c3 + Decimal("0.00148") * s3)
    tst = saat * 60 + dakika + Decimal(saniye) / 60 + eqtime + 4 * boylam
    ha = tst / 4 - 180
    sin_h, cos_h = _sp_sin_cos(ha * _SP_DERECE)
    sin_d, cos_d = _sp_sin_cos(delta)
    if abs(enlem) == 90:  # cos φ = 0, sin φ = ±1 tam olarak
        sin_f, cos_f = Decimal(1 if enlem > 0 else -1), Decimal(0)
    else:
        sin_f, cos_f = _sp_sin_cos(enlem * _SP_DERECE)
    s = sin_f * sin_d + cos_f * cos_d * cos_h
    x = -sin_h * cos_d
    y = sin_d * cos_f - cos_d * sin_f * cos_h
    yatay = (x * x + y * y).sqrt()
    yukseklik = _sp_atan2(s, yatay) / _SP_DERECE if not yatay.is_zero() else Decimal(90 if s > 0 else -90)
    if yuvarla(yukseklik, 30, "half_even").copy_abs() == 90:
        return yukseklik, None
    azimut = _sp_atan2(x, y) / _SP_DERECE
    if azimut < 0:
        azimut += 360
    return yukseklik, azimut


def _sp_yaz(deger, basamak):
    """30 kesir basamağına half_even (ara değer), sonra `basamak` basamağına half_up; -0 yazılmaz."""
    return ondalik_yaz(yuvarla(yuvarla(deger, 30, "half_even"), basamak, "half_up"))


def perform(request):
    _sp_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _SP_YENI:  # satır olmasa da denetlenir
        yeni_sutun(sutunlar, ad)
    adlar = [_sp_ad(request[alan]) for alan in _SP_ALANLAR[1:4]]
    if len(set(adlar)) != 3:
        raise ValueError("sutun adlari ayni")
    z_yer, f_yer, l_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    yeni = []
    for satir in satirlar:
        zaman = _sp_zaman(satir[z_yer])
        enlem, boylam = ondalik(satir[f_yer]), ondalik(satir[l_yer])
        if not -90 <= enlem <= 90 or not -180 <= boylam <= 180:
            raise ValueError("konum aralik disi")
        if boylam == -180:  # aynı meridyen; birebir aynı sonuç için
            boylam = Decimal(180)
        with _sp_localcontext(_SP_BAGLAM):
            yukseklik, azimut = _sp_hesap(*zaman, enlem, boylam)
        if azimut is None:
            azimut_metni = ""
        else:
            azimut_metni = _sp_yaz(azimut, basamak)
            if Decimal(azimut_metni) == 360:
                azimut_metni = _sp_yaz(Decimal(0), basamak)
        yeni.append(satir + [_sp_yaz(yukseklik, basamak), azimut_metni])
    return {"table": {"columns": sutunlar + list(_SP_YENI), "rows": yeni}}
