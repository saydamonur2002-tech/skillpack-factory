from fractions import Fraction as _LisKesir

_LIS_ALANLAR = ("table", "principal_column", "days_column", "annual_rate", "day_basis", "decimals")
_LIS_SABIT_ADLAR = ("interest", "total")
_LIS_JSON_TAM_SINIR = 2 ** 53 - 1


def _lis_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_LIS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _lis_tam(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi disi")
    return deger


def _lis_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _lis_yaz(birim, basamak):
    """Tam sayı birim (değer × 10^basamak, ≥ 0) → tam `basamak` kesir basamaklı metin; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    tam, kesir = divmod(birim, olcek)
    if birim < 0 or tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _lis_istek_denetle(request)
    oran = ondalik(request["annual_rate"])
    if oran < 0:
        raise ValueError("negatif oran")
    taban = _lis_tam(request["day_basis"], 1, _LIS_JSON_TAM_SINIR)
    basamak = _lis_tam(request["decimals"], 0, 8)
    sutunlar, satirlar = tablo_ac(request["table"])
    p_adi, n_adi = _lis_ad(request["principal_column"]), _lis_ad(request["days_column"])
    if p_adi == n_adi:
        raise ValueError("ayni sutun")
    p_yer, n_yer = sutun_yeri(sutunlar, p_adi), sutun_yeri(sutunlar, n_adi)
    for ad in _LIS_SABIT_ADLAR:
        yeni_sutun(sutunlar, ad)

    r = _LisKesir(oran)
    olcek = 10 ** basamak
    yeni = []
    for satir in satirlar:
        anapara = _LisKesir(ondalik(satir[p_yer]))
        gun = _LisKesir(ondalik(satir[n_yer]))
        if anapara < 0:
            raise ValueError("negatif anapara")
        if gun < 0 or gun.denominator != 1:
            raise ValueError("gun negatif ya da tam degil")
        p_birim = anapara * olcek
        if p_birim.denominator != 1:
            raise ValueError("anapara basamak fazla")
        faiz = anapara * r * gun / taban
        i_birim = (faiz * olcek + _LisKesir(1, 2)).__floor__()  # half_up (faiz ≥ 0)
        yeni.append(satir + [_lis_yaz(i_birim, basamak), _lis_yaz(p_birim.numerator + i_birim, basamak)])
    return {"table": {"columns": sutunlar + list(_LIS_SABIT_ADLAR), "rows": yeni}}
