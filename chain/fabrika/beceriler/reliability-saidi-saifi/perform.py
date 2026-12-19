from fractions import Fraction as _RsKesir

_RS_ALANLAR = ("table", "customers_column", "duration_column", "total_customers", "decimals")
_RS_CIKIS_SUTUNLARI = ["saidi", "saifi", "caidi"]


def _rs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_RS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _rs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rs_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("decimals")
    return deger


def _rs_tam(metin):
    """Ondalık metin, tam sayı değerli (200.0 = 200) → int."""
    deger = _RsKesir(ondalik(metin))
    if deger.denominator != 1:
        raise ValueError("tam sayi degil")
    return deger.numerator


def _rs_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım < 10^32."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _RsKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("32 tam basamak asildi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _rs_istek_denetle(request)
    basamak = _rs_basamak(request["decimals"])
    nt = _rs_tam(request["total_customers"])
    if nt < 1:
        raise ValueError("total_customers < 1")
    sutunlar, satirlar = tablo_ac(request["table"])
    abone_adi, sure_adi = _rs_ad(request["customers_column"]), _rs_ad(request["duration_column"])
    if abone_adi == sure_adi:
        raise ValueError("ayni sutun")
    n_yer, r_yer = sutun_yeri(sutunlar, abone_adi), sutun_yeri(sutunlar, sure_adi)
    s_top, c_top = _RsKesir(0), 0
    for satir in satirlar:
        ni = _rs_tam(satir[n_yer])
        if not 1 <= ni <= nt:
            raise ValueError("abone sayisi aralik disi")
        ri = _RsKesir(ondalik(satir[r_yer]))
        if ri <= 0:
            raise ValueError("sure > 0 degil")
        s_top += ni * ri
        c_top += ni
    saidi = _rs_yaz(s_top / nt, basamak)
    saifi = _rs_yaz(_RsKesir(c_top, nt), basamak)
    caidi = _rs_yaz(s_top / c_top, basamak) if c_top else ""
    return {"table": {"columns": list(_RS_CIKIS_SUTUNLARI), "rows": [[saidi, saifi, caidi]]}}
