from fractions import Fraction

_CLV_ALANLAR = ("table", "order_value_column", "frequency_column", "margin_column", "retention_column",
                "discount_rate", "output_column", "decimals")
_CLV_GIRDI_SUTUNLARI = ("order_value_column", "frequency_column", "margin_column", "retention_column")


def _clv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CLV_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _CLV_GIRDI_SUTUNLARI + ("output_column",):
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")


def _clv_kesir(metin):
    return Fraction(ondalik(metin))


def _clv_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _clv_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [request[alan] for alan in _CLV_GIRDI_SUTUNLARI]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    o_yer, f_yer, g_yer, r_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    cikis = request["output_column"]
    yeni_sutun(sutunlar, cikis)
    d = _clv_kesir(request["discount_rate"])
    if d < 0:
        raise ValueError("negatif iskonto")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    yeni = []
    for satir in satirlar:
        o, f, g, r = (_clv_kesir(satir[yer]) for yer in (o_yer, f_yer, g_yer, r_yer))
        if o < 0 or f < 0 or not 0 <= g <= 1 or not 0 <= r < 1:
            raise ValueError("hucre aralik disi")
        marj = o * f * g
        clv = marj * r / (1 + d - r)
        yeni.append(satir + [_clv_yaz(clv, basamak)])
    return {"table": {"columns": sutunlar + [cikis], "rows": yeni}}
