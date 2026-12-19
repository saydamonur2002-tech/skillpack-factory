from fractions import Fraction as _CiiKesir

_CII_ALANLAR = ("table", "ship_column", "fuel_columns", "capacity_column", "distance_column", "a", "c", "z",
                "d1", "d2", "d3", "d4", "attained_column", "required_column", "ratio_column", "rating_column",
                "decimals")
_CII_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                      traps=[InvalidOperation, DivisionByZero, Overflow])


def _cii_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CII_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cii_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cii_kesin_yaz(deger, basamak):
    """Kesin Fraction (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CiiKesir(1, 2)).__floor__()
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _cii_ondalik_yaz(deger, basamak):
    """50 basamaklı Decimal (≥ 0) → `basamak` kesir basamağı half_up; 32 tam basamağı aşan değer ValueError."""
    if not deger.is_zero() and deger.adjusted() >= 32:
        raise ValueError("aralik disi")
    return ondalik_yaz(yuvarla(deger, basamak, "half_up"))


def _cii_derece(oran, sinirlar):
    for harf, sinir in zip("ABCD", sinirlar):
        if oran < sinir:
            return harf
    return "E"


def perform(request):
    _cii_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")

    a = ondalik(request["a"])
    c = ondalik(request["c"])
    z = ondalik(request["z"])
    sinirlar = [ondalik(request[ad]) for ad in ("d1", "d2", "d3", "d4")]
    if not a > 0:
        raise ValueError("a")
    if not 0 <= c <= 2:
        raise ValueError("c")
    if not 0 <= z < 100:
        raise ValueError("z")
    if not all(sinir > 0 for sinir in sinirlar) or not all(
            sinirlar[i] < sinirlar[i + 1] for i in range(3)):
        raise ValueError("d sinirlari")

    yakitlar = request["fuel_columns"]
    if not isinstance(yakitlar, list) or not 1 <= len(yakitlar) <= 6:
        raise ValueError("fuel_columns")
    yakit_adlari, katsayilar = [], []
    for oge in yakitlar:
        if not isinstance(oge, dict) or set(oge) != {"column", "cf"}:
            raise ValueError("fuel_columns ogesi")
        yakit_adlari.append(_cii_ad(oge["column"]))
        cf = ondalik(oge["cf"])
        if not cf > 0:
            raise ValueError("cf")
        katsayilar.append(_CiiKesir(cf))

    sutunlar, satirlar = tablo_ac(request["table"])
    gemi_adi = _cii_ad(request["ship_column"])
    kap_adi = _cii_ad(request["capacity_column"])
    mesafe_adi = _cii_ad(request["distance_column"])
    girdi_adlari = [gemi_adi] + yakit_adlari + [kap_adi, mesafe_adi]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    g_yer = sutun_yeri(sutunlar, gemi_adi)
    y_yerler = [sutun_yeri(sutunlar, ad) for ad in yakit_adlari]
    k_yer = sutun_yeri(sutunlar, kap_adi)
    m_yer = sutun_yeri(sutunlar, mesafe_adi)
    yeni_adlar = [_cii_ad(request[ad]) for ad in ("attained_column", "required_column", "ratio_column",
                                                  "rating_column")]
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutunlar ayni")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    # K = (100 − z) × a / 100 kesin; pay/payda bağlam bölmesiyle 50 basamağa.
    k_kesir = (100 - _CiiKesir(z)) * _CiiKesir(a) / 100
    k_50 = _CII_BAGLAM.divide(Decimal(k_kesir.numerator), Decimal(k_kesir.denominator))
    milyon = _CiiKesir(10 ** 6)

    yeni = []
    for satir in satirlar:
        if not isinstance(satir[g_yer], str) or satir[g_yer] == "":
            raise ValueError("bos gemi kimligi")
        co2 = _CiiKesir(0)
        for yer, cf in zip(y_yerler, katsayilar):
            ton = ondalik(satir[yer])
            if ton < 0:
                raise ValueError("negatif yakit")
            co2 += _CiiKesir(ton) * cf
        kapasite = ondalik(satir[k_yer])
        mesafe = ondalik(satir[m_yer])
        if not kapasite > 0 or not mesafe > 0:
            raise ValueError("kapasite ya da mesafe")

        elde = co2 * milyon / (_CiiKesir(kapasite) * _CiiKesir(mesafe))
        p_50 = Decimal(1) if c.is_zero() else _CII_BAGLAM.power(kapasite, c.copy_negate())
        gerekli = _CII_BAGLAM.multiply(k_50, p_50)
        elde_50 = _CII_BAGLAM.divide(Decimal(elde.numerator), Decimal(elde.denominator))
        oran = _CII_BAGLAM.divide(elde_50, gerekli)

        yeni.append(satir + [_cii_kesin_yaz(elde, basamak), _cii_ondalik_yaz(gerekli, basamak),
                             _cii_ondalik_yaz(oran, basamak), _cii_derece(oran, sinirlar)])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
