from fractions import Fraction as _CrKesir

_CR_ALANLAR = ("table", "rate_a_column", "rate_b_column", "cross_rate_column", "decimals")


def _cr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cr_ad(deger):
    """Boş olmayan metin; kırpılmaz, harf duyarlı."""
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cr_kur(metin):
    """Ondalık metin ve > 0; kesin kesir."""
    deger = _CrKesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("kur pozitif degil")
    return deger


def _cr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım en çok 32 basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CrKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if len(str(tam)) > 32:
        raise ValueError("aralik disi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def perform(request):
    _cr_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    a_adi, b_adi = _cr_ad(request["rate_a_column"]), _cr_ad(request["rate_b_column"])
    capraz_adi = _cr_ad(request["cross_rate_column"])
    if a_adi == b_adi:
        raise ValueError("ayni sutun")
    a_yer = sutun_yeri(sutunlar, a_adi)
    b_yer = sutun_yeri(sutunlar, b_adi)
    yeni_sutun(sutunlar, capraz_adi)

    yeni = []
    for satir in satirlar:
        oran = _cr_kur(satir[a_yer]) / _cr_kur(satir[b_yer])
        yeni.append(satir + [_cr_yaz(oran, basamak)])
    return {"table": {"columns": sutunlar + [capraz_adi], "rows": yeni}}
