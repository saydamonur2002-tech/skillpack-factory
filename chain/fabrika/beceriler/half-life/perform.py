from decimal import Context as _HL_Context, Decimal as _HL_Decimal, DivisionByZero as _HL_DivisionByZero, \
    InvalidOperation as _HL_InvalidOperation, Overflow as _HL_Overflow, ROUND_HALF_EVEN as _HL_ROUND_HALF_EVEN
from fractions import Fraction as _HL_Fraction

_HL_BAGLAM = _HL_Context(prec=50, rounding=_HL_ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                         traps=[_HL_InvalidOperation, _HL_DivisionByZero, _HL_Overflow])
_HL_ZORUNLU = ("table", "initial_column", "half_life_column", "time_column", "output_column", "decimals")
_HL_SECIMLI = ("percent_column",)


def _hl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_HL_ZORUNLU) <= set(request) <= set(_HL_ZORUNLU) | set(_HL_SECIMLI):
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


def _hl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _hl_yaz(deger, basamak):
    """Kesin Fraction → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _HL_Fraction(1, 2)) // 1
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if deger < 0 and birim != 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _hl_hesap(n0, yari, sure):
    """(N, yüzde) kesin Fraction olarak; durum 3'te 50 basamaklı Decimal değerin kesin kesri."""
    r = _HL_Fraction(sure) / _HL_Fraction(yari)
    if r >= 200:
        return _HL_Fraction(0), _HL_Fraction(0)
    if r.denominator == 1:
        iki_k = 2 ** r.numerator
        return _HL_Fraction(n0) / iki_k, _HL_Fraction(100) / iki_k
    c = _HL_BAGLAM
    rd = c.divide(sure, yari)
    ln2 = c.ln(_HL_Decimal(2))
    x = c.multiply(rd, ln2)
    f = c.exp(c.minus(x))
    n = c.multiply(n0, f)
    yuzde = c.multiply(_HL_Decimal(100), f)
    return _HL_Fraction(n), _HL_Fraction(yuzde)


def perform(request):
    _hl_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_hl_ad(request[a]) for a in ("initial_column", "half_life_column", "time_column")]
    if len(set(adlar)) != 3:
        raise ValueError("girdi sutunlari ayni")
    n0_yer, t12_yer, t_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    yeni_adlar = [_hl_ad(request["output_column"])]
    if "percent_column" in request:
        yeni_adlar.append(_hl_ad(request["percent_column"]))
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("cikti adlari ayni")

    yeni = []
    for satir in satirlar:
        n0, yari, sure = ondalik(satir[n0_yer]), ondalik(satir[t12_yer]), ondalik(satir[t_yer])
        if not n0 > 0 or not yari > 0 or not sure >= 0:
            raise ValueError("deger araligi")
        kalan, yuzde = _hl_hesap(n0, yari, sure)
        ek = [_hl_yaz(kalan, basamak)]
        if len(yeni_adlar) == 2:
            ek.append(_hl_yaz(yuzde, basamak))
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
