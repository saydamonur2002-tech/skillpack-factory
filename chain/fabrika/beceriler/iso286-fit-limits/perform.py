import re as _iso_re
from fractions import Fraction

_ISO_ALANLAR = ("table", "size_column", "class_column")
_ISO_CIKTI = ("lower_deviation_um", "upper_deviation_um", "lower_limit_mm", "upper_limit_mm")
_ISO_SINIF = _iso_re.compile(r"(H|h|g|f|k)(5|6|7|8|9|10|11)")
_ISO_DERECELER = (5, 6, 7, 8, 9, 10, 11)
# Sözleşmenin normatif sabit tablosu (µm): (alt, üst, IT5..IT11, g es, f es, k ei IT5–IT7)
_ISO_TABLO = (
    (3, 6, (5, 7, 12, 18, 29, 47, 73), -4, -10, 1),
    (6, 10, (6, 9, 14, 22, 36, 57, 90), -5, -13, 1),
    (10, 18, (8, 11, 17, 27, 43, 69, 108), -6, -16, 1),
    (18, 30, (9, 13, 21, 33, 52, 84, 131), -7, -20, 2),
    (30, 50, (11, 16, 25, 39, 62, 100, 156), -9, -25, 2),
    (50, 80, (13, 19, 30, 46, 74, 119, 186), -10, -30, 2),
    (80, 120, (15, 22, 35, 54, 87, 139, 217), -12, -36, 3),
    (120, 180, (18, 25, 40, 63, 101, 161, 252), -14, -43, 3),
    (180, 250, (20, 29, 46, 72, 116, 185, 290), -15, -49, 4),
    (250, 315, (23, 32, 52, 81, 129, 207, 323), -17, -55, 4),
    (315, 400, (25, 35, 57, 89, 142, 227, 354), -18, -61, 4),
    (400, 500, (27, 39, 62, 97, 156, 249, 389), -20, -67, 5),
)


def _iso_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ISO_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _iso_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _iso_sapmalar(olcu, sinif):
    """(alt sapma, üst sapma) tam sayı µm; aralık alt < N ≤ üst."""
    eslesme = _ISO_SINIF.fullmatch(sinif)
    if not eslesme:
        raise ValueError("gecersiz sinif")
    harf, derece = eslesme.group(1), int(eslesme.group(2))
    for alt, ust, itler, g_es, f_es, k_ei in _ISO_TABLO:
        if alt < olcu <= ust:
            break
    else:
        raise ValueError("olcu kapsam disi")
    it = itler[_ISO_DERECELER.index(derece)]
    if harf == "H":
        return 0, it
    if harf == "h":
        return -it, 0
    if harf == "g":
        return g_es - it, g_es
    if harf == "f":
        return f_es - it, f_es
    ei = k_ei if derece in (5, 6, 7) else 0
    return ei, ei + it


def _iso_sinir(olcu, sapma, basamak):
    """N + sapma/1000, tam `basamak` kesir basamağıyla kesin (yuvarlama gerekmez)."""
    deger = olcu + Fraction(sapma, 1000)
    olcek = 10 ** basamak
    birim = deger * olcek
    if birim.denominator != 1 or birim <= 0:
        raise ValueError("kesin yazilamadi")
    tam, kesir = divmod(birim.numerator, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _iso_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    olcu_adi, sinif_adi = _iso_ad(request["size_column"]), _iso_ad(request["class_column"])
    if olcu_adi == sinif_adi:
        raise ValueError("ayni sutun")
    o_yer = sutun_yeri(sutunlar, olcu_adi)
    s_yer = sutun_yeri(sutunlar, sinif_adi)
    for ad in _ISO_CIKTI:  # satır olmasa da
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        metin = satir[o_yer]
        olcu = Fraction(ondalik(metin))
        alt_sapma, ust_sapma = _iso_sapmalar(olcu, satir[s_yer])
        basamak = max(3, len(metin.partition(".")[2]))
        yeni.append(satir + [str(alt_sapma), str(ust_sapma),
                             _iso_sinir(olcu, alt_sapma, basamak), _iso_sinir(olcu, ust_sapma, basamak)])
    return {"table": {"columns": sutunlar + list(_ISO_CIKTI), "rows": yeni}}
