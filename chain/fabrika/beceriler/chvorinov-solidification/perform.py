from decimal import ROUND_HALF_EVEN as _CHV_HALF_EVEN, ROUND_HALF_UP as _CHV_HALF_UP
from decimal import Context as _ChvBaglam, Decimal as _ChvOndalik, DecimalException as _ChvOndalikHatasi
from decimal import DivisionByZero as _ChvSifiraBolme, InvalidOperation as _ChvGecersizIslem
from decimal import Overflow as _ChvTasma
from fractions import Fraction as _ChvKesir

# Sözleşmedeki K bağlamı (durum 2'nin bütün adımları) ve son half_up quantize için geniş bağlam.
_CHV_K = _ChvBaglam(prec=50, rounding=_CHV_HALF_EVEN, Emin=-999999, Emax=999999,
                    traps=[_ChvGecersizIslem, _ChvSifiraBolme, _ChvTasma])
_CHV_YUVARLAMA = _ChvBaglam(prec=100, rounding=_CHV_HALF_UP, Emin=-999999, Emax=999999,
                            traps=[_ChvGecersizIslem, _ChvSifiraBolme, _ChvTasma])


def _chv_istek_denetle(request, zorunlu, secimli=()):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _chv_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _chv_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Decimal); başka biçim ValueError."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _chv_ad(deger["column"])
    if "constant" in deger:
        return "constant", ondalik(deger["constant"])
    raise ValueError("bilinmeyen kaynak alani")


def _chv_pozitif(deger):
    if deger <= 0:
        raise ValueError("pozitif olmali")
    return deger


def _chv_kesin_yaz(deger, basamak):
    """Durum 1: kesin kesir (> 0) → `basamak` kesir basamağına half_up; her zaman tam o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _ChvKesir(1, 2)).__floor__()
    if basamak:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    else:
        metin = str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _chv_baglam_yaz(hacim, alan, us, sabit, basamak):
    """Durum 2: sözleşmedeki sırayla K bağlamında T50, ardından T50'ye half_up quantize."""
    try:
        m = _CHV_K.divide(hacim, alan)
        ln_m = _CHV_K.ln(m)
        x = _CHV_K.multiply(us, ln_m)
        e = _CHV_K.exp(x)
        t50 = _CHV_K.multiply(sabit, e)
        sonuc = t50.quantize(_ChvOndalik(1).scaleb(-basamak), rounding=_CHV_HALF_UP, context=_CHV_YUVARLAMA)
    except _ChvOndalikHatasi as hata:
        raise ValueError("ondalik islem hatasi") from hata
    if sonuc.is_zero():
        sonuc = sonuc.copy_abs()
    metin = format(sonuc, "f")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _chv_istek_denetle(request, ("table", "volume_column", "area_column", "mold_constant", "output_column",
                                 "decimals"), ("exponent",))
    sutunlar, satirlar = tablo_ac(request["table"])

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    us = ondalik(request["exponent"]) if "exponent" in request else _ChvOndalik(2)
    if not 0 < us <= 10:
        raise ValueError("us 0 < n <= 10 olmali")
    us_kesir = _ChvKesir(us)
    tam_us = us_kesir.numerator if us_kesir.denominator == 1 else None  # durum 1 ise k (1..10)

    hacim_adi = _chv_ad(request["volume_column"])
    alan_adi = _chv_ad(request["area_column"])
    cikti_adi = _chv_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    tur, b_deger = _chv_kaynak(request["mold_constant"])
    adlar = [hacim_adi, alan_adi] + ([b_deger] if tur == "column" else [])
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")
    v_yer = sutun_yeri(sutunlar, hacim_adi)
    a_yer = sutun_yeri(sutunlar, alan_adi)
    if tur == "column":
        b_yer, b_sabit = sutun_yeri(sutunlar, b_deger), None
    else:
        b_yer, b_sabit = None, _chv_pozitif(b_deger)

    yeni = []
    for satir in satirlar:
        hacim = _chv_pozitif(ondalik(satir[v_yer]))
        alan = _chv_pozitif(ondalik(satir[a_yer]))
        sabit = b_sabit if b_yer is None else _chv_pozitif(ondalik(satir[b_yer]))
        if tam_us is not None:
            t = _ChvKesir(sabit) * (_ChvKesir(hacim) / _ChvKesir(alan)) ** tam_us
            yeni.append(satir + [_chv_kesin_yaz(t, basamak)])
        else:
            yeni.append(satir + [_chv_baglam_yaz(hacim, alan, us, sabit, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
