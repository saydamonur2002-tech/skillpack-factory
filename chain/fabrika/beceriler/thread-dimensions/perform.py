from fractions import Fraction

_THR_ALANLAR = ("table", "diameter_column", "pitch_column", "decimals")
_THR_CIKTI = ("H", "d2", "d1", "tap_drill")
# √3 katları, 30 kesir basamağına half_up (sözleşmedeki sabit metinler; başka basamak kullanılmaz)
_THR_KH = Fraction("0.866025403784438646763723170753")
_THR_K2 = Fraction("0.649519052838328985072792378065")
_THR_K1 = Fraction("1.082531754730548308454653963441")


def _thr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_THR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _thr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _thr_yaz(deger, basamak):
    """Kesin pozitif değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up)."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _thr_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    cap_adi, hatve_adi = _thr_ad(request["diameter_column"]), _thr_ad(request["pitch_column"])
    if cap_adi == hatve_adi:
        raise ValueError("ayni sutun")
    d_yer = sutun_yeri(sutunlar, cap_adi)
    p_yer = sutun_yeri(sutunlar, hatve_adi)
    for ad in _THR_CIKTI:  # satır olmasa da
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        d, p = Fraction(ondalik(satir[d_yer])), Fraction(ondalik(satir[p_yer]))
        if d <= 0 or p <= 0:
            raise ValueError("pozitif degil")
        d1 = d - _THR_K1 * p
        if d1 <= 0:  # kesin değer, yuvarlamadan önce
            raise ValueError("d1 pozitif degil")
        olculer = (_THR_KH * p, d - _THR_K2 * p, d1, d - p)
        yeni.append(satir + [_thr_yaz(deger, basamak) for deger in olculer])
    return {"table": {"columns": sutunlar + list(_THR_CIKTI), "rows": yeni}}
