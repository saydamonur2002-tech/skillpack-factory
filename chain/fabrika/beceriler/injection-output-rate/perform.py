from fractions import Fraction as _IOR_Fraction

_IOR_ALANLAR = ("table", "time_columns", "cavities", "cycle_column", "rate_column", "decimals")
_IOR_SINIR = _IOR_Fraction(10) ** 32


def _ior_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_IOR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ior_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ior_goz(metin):
    """Göz sayısı: ondalık metin, tam sayı değerli, > 0."""
    deger = _IOR_Fraction(ondalik(metin))
    if deger.denominator != 1 or deger <= 0:
        raise ValueError("gecersiz goz sayisi")
    return deger


def _ior_kisa_yaz(deger):
    """Kesin pozitif değer (en çok 8 kesir basamaklı) → sondaki kesir sıfırları atılmış metin."""
    if deger >= _IOR_SINIR:
        raise ValueError("aralik disi")
    metin = ondalik_yaz(BAGLAM.divide(Decimal(deger.numerator), Decimal(deger.denominator)))
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    return metin


def _ior_yuvarla_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _IOR_Fraction(1, 2)).__floor__()
    if birim >= _IOR_SINIR * olcek:
        raise ValueError("aralik disi")
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ior_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    fazlar = request["time_columns"]
    if not isinstance(fazlar, list) or not fazlar:
        raise ValueError("time_columns bos")
    faz_adlari = [_ior_ad(ad) for ad in fazlar]
    if len(set(faz_adlari)) != len(faz_adlari):
        raise ValueError("time_columns yinelenen")
    faz_yerleri = [sutun_yeri(sutunlar, ad) for ad in faz_adlari]

    goz = request["cavities"]
    if not isinstance(goz, dict):
        raise ValueError("cavities nesne degil")
    if set(goz) == {"column"}:
        goz_adi = _ior_ad(goz["column"])
        if goz_adi in faz_adlari:
            raise ValueError("goz sutunu faz listesinde")
        goz_yer, goz_sabit = sutun_yeri(sutunlar, goz_adi), None
    elif set(goz) == {"constant"}:
        goz_yer, goz_sabit = None, _ior_goz(goz["constant"])
    else:
        raise ValueError("cavities tam olarak bir alan icermeli")

    cevrim_adi, hiz_adi = _ior_ad(request["cycle_column"]), _ior_ad(request["rate_column"])
    yeni_sutun(sutunlar, cevrim_adi)
    yeni_sutun(sutunlar, hiz_adi)
    if cevrim_adi == hiz_adi:
        raise ValueError("cikti adlari ayni")

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    yeni = []
    for satir in satirlar:
        cevrim = _IOR_Fraction(0)
        for yer in faz_yerleri:
            faz = _IOR_Fraction(ondalik(satir[yer]))
            if faz < 0:
                raise ValueError("negatif faz suresi")
            cevrim += faz
        if cevrim <= 0:
            raise ValueError("cevrim suresi sifir")
        goz_sayisi = _ior_goz(satir[goz_yer]) if goz_yer is not None else goz_sabit
        hiz = 3600 * goz_sayisi / cevrim
        yeni.append(satir + [_ior_kisa_yaz(cevrim), _ior_yuvarla_yaz(hiz, basamak)])
    return {"table": {"columns": sutunlar + [cevrim_adi, hiz_adi], "rows": yeni}}
