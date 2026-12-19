import re as _re_apr
from decimal import ROUND_HALF_EVEN as _APR_HALF_EVEN, Context as _APR_Context, Decimal as _APR_Decimal
from fractions import Fraction as _APR_Fraction

_APR_ALANLAR = ("table", "id_column", "principal_column", "fee_column", "payment_column", "count_column",
                "periods_per_year", "period_rate_column", "nominal_column", "effective_column", "decimals")
_APR_GIRDI_ADLARI = ("id_column", "principal_column", "fee_column", "payment_column", "count_column")
_APR_CIKTI_ADLARI = ("period_rate_column", "nominal_column", "effective_column")
_APR_ADET_DESENI = _re_apr.compile(r"[1-9][0-9]{0,2}")
_APR_C = _APR_Context(prec=50, rounding=_APR_HALF_EVEN)
_APR_ESIK = _APR_Fraction(1, 10 ** 20)
_APR_UST_SINIR = 10 ** 20


def _apr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_APR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _APR_GIRDI_ADLARI + _APR_CIKTI_ADLARI:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")
    for alan, en_az, en_cok in (("periods_per_year", 1, 365), ("decimals", 0, 8)):
        deger = request[alan]
        if isinstance(deger, bool) or not isinstance(deger, int) or not en_az <= deger <= en_cok:
            raise ValueError("gecersiz tam sayi")


def _apr_kesir(metin):
    return _APR_Fraction(ondalik(metin))


def _apr_yaz(deger, basamak):
    """Kesin Fraction (≥ 0) → `basamak` kesir basamağı, half_up; basamak 0 ise nokta yok; desen dışı → ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _APR_Fraction(1, 2)).__floor__()
    metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}" if basamak else str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _apr_isaret(m, sabitler):
    """m > 0 için f(m) = P·Σ(1+m)^−k − N işareti, kesin.

    m = a/b, A = a + b: Σ_{k=1..n}(1+m)^−k = b·(A^n − b^n) / (a·A^n); P = p1/p2, N = n1/n2.
    işaret(f) = işaret(p1·n2·b·(A^n − b^n) − n1·p2·a·A^n); sabitler = (n, p1·n2, n1·p2).
    """
    n, p1n2, n1p2 = sabitler
    a, b = m.as_integer_ratio()
    buyuk_a = pow(a + b, n)
    fark = p1n2 * b * (buyuk_a - pow(b, n)) - n1p2 * a * buyuk_a
    return (fark > 0) - (fark < 0)


def _apr_kok(n, taksit, net):
    """n·P > N iken sözleşmedeki ikiye bölmenin r̂ değeri (Decimal)."""
    tavan = -((-taksit / net).__floor__())
    if tavan > _APR_UST_SINIR:
        raise ValueError("arama araligi siniri")
    sabitler = (n, taksit.numerator * net.denominator, net.numerator * taksit.denominator)
    lo, hi = _APR_Decimal(0), _APR_Decimal(tavan)
    while _APR_Fraction(hi) - _APR_Fraction(lo) >= _APR_ESIK:
        m = _APR_C.divide(_APR_C.add(lo, hi), 2)
        isaret = _apr_isaret(m, sabitler)
        if isaret > 0:
            lo = m
        elif isaret < 0:
            hi = m
        else:
            return m
    return hi


def perform(request):
    _apr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [request[alan] for alan in _APR_GIRDI_ADLARI]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    kimlik_yer, tutar_yer, masraf_yer, taksit_yer, adet_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    cikti_adlari = [request[alan] for alan in _APR_CIKTI_ADLARI]
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)
    if len(set(cikti_adlari)) != len(cikti_adlari):
        raise ValueError("cikti sutunlari ayni")
    donem_sayisi, basamak = request["periods_per_year"], request["decimals"]

    kimlikler = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[kimlik_yer]
        if kimlik == "" or kimlik in kimlikler:
            raise ValueError("kimlik bos ya da yinelenen")
        kimlikler.add(kimlik)
        tutar, masraf, taksit = _apr_kesir(satir[tutar_yer]), _apr_kesir(satir[masraf_yer]), _apr_kesir(
            satir[taksit_yer])
        if not tutar > 0 or not 0 <= masraf < tutar or not taksit > 0:
            raise ValueError("tutar, masraf ya da taksit aralik disi")
        adet_metin = satir[adet_yer]
        if not _APR_ADET_DESENI.fullmatch(adet_metin) or int(adet_metin) > 600:
            raise ValueError("taksit sayisi")
        adet = int(adet_metin)
        net = tutar - masraf
        toplam = adet * taksit
        if toplam < net:
            raise ValueError("negatif donem orani")
        oran = _APR_Fraction(0) if toplam == net else _APR_Fraction(_apr_kok(adet, taksit, net))
        degerler = (oran, oran * donem_sayisi, (1 + oran) ** donem_sayisi - 1)
        yeni.append(satir + [_apr_yaz(deger, basamak) for deger in degerler])
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
