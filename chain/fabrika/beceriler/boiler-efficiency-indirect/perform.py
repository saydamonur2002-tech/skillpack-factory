from fractions import Fraction as _BE_Kesir

_BE_CIKIS_ADLARI = ("flue_gas_loss", "efficiency")
_BE_ZORUNLU = ("table", "flue_temp_column", "air_temp_column", "o2_column", "a1", "b", "decimals")
_BE_SECIMLI = ("other_losses",)


def _be_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_BE_ZORUNLU) <= anahtarlar <= set(_BE_ZORUNLU) | set(_BE_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _be_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _be_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz basamak")
    return deger


def _be_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _BE_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}" + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _be_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    basamak = _be_basamak(request["decimals"])
    a1 = _BE_Kesir(ondalik(request["a1"]))
    if a1 <= 0:
        raise ValueError("a1 pozitif degil")
    b = _BE_Kesir(ondalik(request["b"]))
    if b < 0:
        raise ValueError("b eksi")
    for ad in _BE_CIKIS_ADLARI:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)

    adlar = [_be_ad(request["flue_temp_column"]), _be_ad(request["air_temp_column"]), _be_ad(request["o2_column"])]
    q_yer, q_sabit = None, _BE_Kesir(0)
    if "other_losses" in request:
        diger = request["other_losses"]
        if not isinstance(diger, dict):
            raise ValueError("other_losses nesne degil")
        if set(diger) == {"column"}:
            adlar.append(_be_ad(diger["column"]))
        elif set(diger) == {"constant"}:
            q_sabit = _BE_Kesir(ondalik(diger["constant"]))
            if q_sabit < 0:
                raise ValueError("diger kayiplar eksi")
        else:
            raise ValueError("other_losses tam olarak bir alan icermeli")
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    ta_yer, tl_yer, o2_yer = yerler[:3]
    if len(yerler) == 4:
        q_yer = yerler[3]

    yeni = []
    for satir in satirlar:
        ta = _BE_Kesir(ondalik(satir[ta_yer]))
        tl = _BE_Kesir(ondalik(satir[tl_yer]))
        o2 = _BE_Kesir(ondalik(satir[o2_yer]))
        q = _BE_Kesir(ondalik(satir[q_yer])) if q_yer is not None else q_sabit
        if ta < tl:
            raise ValueError("baca gazi sicakligi hava sicakligindan dusuk")
        if not 0 <= o2 < 21:
            raise ValueError("o2 aralik disi")
        if q < 0:
            raise ValueError("diger kayiplar eksi")
        kayip = (ta - tl) * (a1 / (21 - o2) + b)
        verim = 100 - kayip - q
        if verim < 0:
            raise ValueError("verim eksi")
        yeni.append(satir + [_be_yaz(kayip, basamak), _be_yaz(verim, basamak)])
    return {"table": {"columns": sutunlar + list(_BE_CIKIS_ADLARI), "rows": yeni}}
