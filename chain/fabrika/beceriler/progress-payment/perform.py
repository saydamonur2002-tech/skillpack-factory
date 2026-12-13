from fractions import Fraction as _pp_Kesir

_PP_ALANLAR = ("table", "contract_quantity_column", "unit_price_column", "cumulative_quantity_column",
               "previous_amount_column", "decimals")
_PP_CIKTI = ("cumulative_amount", "period_amount")


def _pp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")


def _pp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def perform(request):
    _pp_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _PP_CIKTI:  # yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    adlar = [_pp_ad(request[alan]) for alan in _PP_ALANLAR[1:5]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok alanda")
    q_yer, p_yer, k_yer, a_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    olcek = 10 ** basamak

    yeni = []
    for satir in satirlar:
        sozlesme, fiyat = ondalik(satir[q_yer]), ondalik(satir[p_yer])
        kumulatif, onceki = ondalik(satir[k_yer]), ondalik(satir[a_yer])
        if not (sozlesme > 0 and fiyat > 0 and kumulatif >= 0 and onceki >= 0):
            raise ValueError("aralik disi")
        if kumulatif > sozlesme:
            raise ValueError("gerceklesen sozlesme miktarini asiyor")
        if (_pp_Kesir(onceki) * olcek).denominator != 1:
            raise ValueError("onceki tutar decimals basamagina yuvarlanmamis")
        tutar = yuvarla(BAGLAM.multiply(kumulatif, fiyat), basamak, "half_up")  # kesin çarpım, bir kez yuvarlama
        donem = yuvarla(BAGLAM.subtract(tutar, onceki), basamak, "half_up")  # kural 3 gereği kesin, yalnız basamak
        yeni.append(satir + [ondalik_yaz(tutar), ondalik_yaz(donem)])
    return {"table": {"columns": sutunlar + list(_PP_CIKTI), "rows": yeni}}
