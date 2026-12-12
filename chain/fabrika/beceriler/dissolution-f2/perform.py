from decimal import Context as _F2_Context, Decimal as _F2_Decimal, DivisionByZero as _F2_DivisionByZero, \
    InvalidOperation as _F2_InvalidOperation, Overflow as _F2_Overflow, ROUND_HALF_EVEN as _F2_ROUND_HALF_EVEN
from fractions import Fraction as _F2_Fraction

_F2_BAGLAM = _F2_Context(prec=50, rounding=_F2_ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                         traps=[_F2_InvalidOperation, _F2_DivisionByZero, _F2_Overflow])
_F2_ZORUNLU = ("table", "time_column", "reference_column", "test_column", "decimals")
_F2_SECIMLI = ("group_column",)
_F2_SABIT_ADLAR = ("n", "f1", "f2", "result")


def _f2_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_F2_ZORUNLU) <= set(request) <= set(_F2_ZORUNLU) | set(_F2_SECIMLI):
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


def _f2_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _f2_yaz(deger, basamak):
    """Kesin Fraction → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _F2_Fraction(1, 2)) // 1
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if deger < 0 and birim != 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _f2_benzerlik(n, kare_toplam):
    """f2, 50 basamaklı Decimal; sözleşmedeki işlem sırası aynen."""
    c = _F2_BAGLAM
    a_kesir = 1 + _F2_Fraction(kare_toplam) / n
    a = c.divide(_F2_Decimal(a_kesir.numerator), _F2_Decimal(a_kesir.denominator))
    s = c.sqrt(a)
    q = c.divide(_F2_Decimal(100), s)
    log = c.log10(q)
    return c.multiply(_F2_Decimal(50), log)


def perform(request):
    _f2_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_f2_ad(request[a]) for a in ("time_column", "reference_column", "test_column")]
    grup_adi = _f2_ad(request["group_column"]) if "group_column" in request else None
    if grup_adi is not None:
        if grup_adi in _F2_SABIT_ADLAR:
            raise ValueError("grup sutunu sabit adla ayni")
        adlar.append(grup_adi)
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    z_yer, r_yer, t_yer = (sutun_yeri(sutunlar, ad) for ad in adlar[:3])
    g_yer = sutun_yeri(sutunlar, grup_adi) if grup_adi is not None else None

    profiller = {}  # profil → [zaman kümesi, n, Σ|d|, ΣR, Σd²]
    for satir in satirlar:
        zaman, ref, test = ondalik(satir[z_yer]), ondalik(satir[r_yer]), ondalik(satir[t_yer])
        if zaman < 0 or ref < 0 or test < 0:
            raise ValueError("negatif deger")
        anahtar = satir[g_yer] if g_yer is not None else None
        profil = profiller.setdefault(anahtar, [set(), 0, _F2_Fraction(0), _F2_Fraction(0), _F2_Fraction(0)])
        zaman_k = _F2_Fraction(zaman)
        if zaman_k in profil[0]:
            raise ValueError("yinelenen zaman")
        profil[0].add(zaman_k)
        fark = _F2_Fraction(ref) - _F2_Fraction(test)
        profil[1] += 1
        profil[2] += abs(fark)
        profil[3] += _F2_Fraction(ref)
        profil[4] += fark * fark

    yeni = []
    for anahtar, (_, n, mutlak, ref_toplam, kare) in profiller.items():
        if ref_toplam <= 0:
            raise ValueError("referans toplami sifir")
        f1 = 100 * mutlak / ref_toplam
        f2 = _f2_benzerlik(n, kare)
        karar = "similar" if f1 <= 15 and f2 >= 50 else "not_similar"
        satir = [str(n), _f2_yaz(f1, basamak), _f2_yaz(_F2_Fraction(f2), basamak), karar]
        yeni.append([anahtar] + satir if grup_adi is not None else satir)
    basliklar = ([grup_adi] if grup_adi is not None else []) + list(_F2_SABIT_ADLAR)
    return {"table": {"columns": basliklar, "rows": yeni}}
