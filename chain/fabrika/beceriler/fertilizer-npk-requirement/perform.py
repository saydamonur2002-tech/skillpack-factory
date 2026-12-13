from fractions import Fraction as _NpkKesir

_NPK_ALANLAR = ("table", "nutrient_column", "content_column", "output_column", "decimals")


def _npk_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_NPK_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _npk_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _npk_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _NpkKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("32 tam basamak asildi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def perform(request):
    _npk_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    hedef_adi, oran_adi = _npk_ad(request["nutrient_column"]), _npk_ad(request["content_column"])
    if hedef_adi == oran_adi:
        raise ValueError("hedef ve oran sutunu ayni")
    h_yer, r_yer = sutun_yeri(sutunlar, hedef_adi), sutun_yeri(sutunlar, oran_adi)
    cikti_adi = _npk_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        hedef = _NpkKesir(ondalik(satir[h_yer]))
        oran = _NpkKesir(ondalik(satir[r_yer]))
        if hedef < 0:
            raise ValueError("negatif hedef")
        if not 0 < oran <= 1:
            raise ValueError("oran 0 < r <= 1 disi")
        yeni.append(satir + [_npk_yaz(hedef / oran, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
