from decimal import Context as _CU_Context, Decimal as _CU_Decimal, DivisionByZero as _CU_DivisionByZero, \
    InvalidOperation as _CU_InvalidOperation, Overflow as _CU_Overflow, ROUND_HALF_EVEN as _CU_ROUND_HALF_EVEN
from fractions import Fraction as _CU_Fraction

_CU_BAGLAM = _CU_Context(prec=50, rounding=_CU_ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                         traps=[_CU_InvalidOperation, _CU_DivisionByZero, _CU_Overflow])
_CU_ZORUNLU = ("table", "value_column", "decimals")
_CU_SECIMLI = ("group_column",)
_CU_SABIT_ADLAR = ("n", "mean", "stdev", "reference_value", "av", "result")
_CU_K = {10: _CU_Decimal("2.4"), 30: _CU_Decimal("2.0")}
_CU_M_ALT, _CU_M_UST = _CU_Fraction(985, 10), _CU_Fraction(1015, 10)


def _cu_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_CU_ZORUNLU) <= set(request) <= set(_CU_ZORUNLU) | set(_CU_SECIMLI):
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
        raise ValueError("decimals")


def _cu_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cu_yaz(deger, basamak):
    """Kesin Fraction → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _CU_Fraction(1, 2)) // 1
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if deger < 0 and birim != 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _cu_bol(kesir):
    return _CU_BAGLAM.divide(_CU_Decimal(kesir.numerator), _CU_Decimal(kesir.denominator))


def _cu_parti(degerler):
    """(n, X̄, s, M, AV, karar); X̄ ve M kesin Fraction, s ve AV 50 basamaklı Decimal."""
    n = len(degerler)
    if n not in _CU_K:
        raise ValueError("birim sayisi 10 ya da 30 degil")
    ortalama = sum(degerler, _CU_Fraction(0)) / n
    referans = min(max(ortalama, _CU_M_ALT), _CU_M_UST)
    varyans = sum(((x - ortalama) ** 2 for x in degerler), _CU_Fraction(0)) / (n - 1)
    c = _CU_BAGLAM
    v = _cu_bol(varyans)
    s = c.sqrt(v)
    ks = c.multiply(_CU_K[n], s)
    d = _cu_bol(abs(referans - ortalama))
    av = c.add(d, ks)
    gecer = av <= 15
    if n == 30:
        alt, ust = referans * _CU_Fraction(3, 4), referans * _CU_Fraction(5, 4)
        gecer = gecer and all(alt <= x <= ust for x in degerler)
    return n, ortalama, s, referans, av, "pass" if gecer else "fail"


def perform(request):
    _cu_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    deger_adi = _cu_ad(request["value_column"])
    grup_adi = _cu_ad(request["group_column"]) if "group_column" in request else None
    if grup_adi is not None:
        if grup_adi in _CU_SABIT_ADLAR:
            raise ValueError("grup sutunu sabit adla ayni")
        if grup_adi == deger_adi:
            raise ValueError("sutun adlari ayni")
    d_yer = sutun_yeri(sutunlar, deger_adi)
    g_yer = sutun_yeri(sutunlar, grup_adi) if grup_adi is not None else None

    partiler = {}  # parti → [x, ...] (kesin Fraction)
    for satir in satirlar:
        deger = ondalik(satir[d_yer])
        if deger < 0:
            raise ValueError("negatif deger")
        anahtar = satir[g_yer] if g_yer is not None else None
        partiler.setdefault(anahtar, []).append(_CU_Fraction(deger))

    yeni = []
    for anahtar, degerler in partiler.items():
        n, ortalama, s, referans, av, karar = _cu_parti(degerler)
        satir = [str(n), _cu_yaz(ortalama, basamak), _cu_yaz(_CU_Fraction(s), basamak),
                 _cu_yaz(referans, basamak), _cu_yaz(_CU_Fraction(av), basamak), karar]
        yeni.append([anahtar] + satir if grup_adi is not None else satir)
    basliklar = ([grup_adi] if grup_adi is not None else []) + list(_CU_SABIT_ADLAR)
    return {"table": {"columns": basliklar, "rows": yeni}}
