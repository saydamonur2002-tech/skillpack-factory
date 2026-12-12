from fractions import Fraction as _aql_Kesir

_AQL_SABIT_ADLAR = ("code_letter", "plan_code_letter", "sample_size", "accept", "reject", "inspect_all")
_AQL_SEVIYELER = ("S-1", "S-2", "S-3", "S-4", "I", "II", "III")
_AQL_DEGERLER = ("0.010", "0.015", "0.025", "0.040", "0.065", "0.10", "0.15", "0.25", "0.40", "0.65", "1.0",
                 "1.5", "2.5", "4.0", "6.5", "10", "15", "25", "40", "65", "100", "150", "250", "400", "650",
                 "1000")

# MIL-STD-105E Tablo I: (parti üst ucu dahil, S-1 S-2 S-3 S-4 I II III kod harfleri); None = üst sınır yok.
_AQL_TABLO_I = (
    (8, "AAAAAAB"), (15, "AAAAABC"), (25, "AABBBCD"), (50, "ABBCCDE"), (90, "BBCCCEF"), (150, "BBCDDFG"),
    (280, "BCDEEGH"), (500, "BCDEFHJ"), (1200, "CCEFGJK"), (3200, "CDEGHKL"), (10000, "CDFGJLM"),
    (35000, "CDFHKMN"), (150000, "DEGJLNP"), (500000, "DEGJMPQ"), (None, "DEHKNQR"),
)

# MIL-STD-105E Tablo II-A (normal muayene, tek örnekleme): kod harfi, n, 26 AQL sütunu (v = ↓, ^ = ↑, Ac/Re).
_AQL_TABLO_II_A = (
    ("A", 2, "v v v v v v v v v v v v v v 0/1 v v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 30/31"),
    ("B", 3, "v v v v v v v v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 30/31 44/45"),
    ("C", 5, "v v v v v v v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 30/31 44/45 ^"),
    ("D", 8, "v v v v v v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 30/31 44/45 ^ ^"),
    ("E", 13, "v v v v v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 30/31 44/45 ^ ^ ^"),
    ("F", 20, "v v v v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^"),
    ("G", 32, "v v v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^"),
    ("H", 50, "v v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^"),
    ("J", 80, "v v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^"),
    ("K", 125, "v v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^ ^"),
    ("L", 200, "v v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^"),
    ("M", 315, "v v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^"),
    ("N", 500, "v v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^"),
    ("P", 800, "v 0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^"),
    ("Q", 1250, "0/1 ^ v 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^"),
    ("R", 2000, "^ ^ 1/2 2/3 3/4 5/6 7/8 10/11 14/15 21/22 ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^"),
)
_AQL_HARF_SIRA = {harf: sira for sira, (harf, _, _) in enumerate(_AQL_TABLO_II_A)}


def _aql_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _aql_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _aql_kaynak(nesne):
    """{"column": ad} ya da {"constant": değer} → (tür, değer); tam olarak bir alan."""
    if not isinstance(nesne, dict) or len(nesne) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in nesne:
        return "column", _aql_ad(nesne["column"])
    if "constant" in nesne:
        return "constant", nesne["constant"]
    raise ValueError("bilinmeyen kaynak alani")


def _aql_seviye(metin):
    if not isinstance(metin, str) or metin not in _AQL_SEVIYELER:
        raise ValueError("muayene seviyesi")
    return _AQL_SEVIYELER.index(metin)


def _aql_sira(metin):
    deger = ondalik(metin)
    for sira, aday in enumerate(_AQL_DEGERLER):
        if deger == ondalik(aday):  # sayısal eşitlik: 1 = 1.0 = 1.00
            return sira
    raise ValueError("AQL listede yok")


def _aql_parti(metin):
    deger = _aql_Kesir(ondalik(metin))
    if deger.denominator != 1 or deger < 2:
        raise ValueError("parti buyuklugu")
    return deger.numerator


def _aql_kod_harfi(parti, seviye):
    for ust, harfler in _AQL_TABLO_I:
        if ust is None or parti <= ust:
            return harfler[seviye]
    raise ValueError("tablo I")  # erişilmez: son satırın üst sınırı yok


def _aql_plan(harf, sutun):
    """Tablo II-A hücresi; ok varsa aynı sütunda o yöndeki ilk plan hücresine gidilir (oklar zincirlenir)."""
    sira = _AQL_HARF_SIRA[harf]
    adim = 0
    while 0 <= sira < len(_AQL_TABLO_II_A):
        plan_harf, n, hucreler = _AQL_TABLO_II_A[sira]
        hucre = hucreler.split(" ")[sutun]
        if hucre == "v":
            adim = 1
        elif hucre == "^":
            adim = -1
        else:
            kabul, ret = hucre.split("/")
            return plan_harf, n, int(kabul), int(ret)
        sira += adim
    raise ValueError("plan bulunamadi")  # erişilmez: her sütunda okun gösterdiği yönde plan vardır


def perform(request):
    _aql_istek_denetle(request, ("table", "lot_size_column", "level", "aql"))
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _AQL_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    parti_adi = _aql_ad(request["lot_size_column"])
    seviye_turu, seviye_deger = _aql_kaynak(request["level"])
    aql_turu, aql_deger = _aql_kaynak(request["aql"])
    adlar = [parti_adi] + [d for t, d in ((seviye_turu, seviye_deger), (aql_turu, aql_deger)) if t == "column"]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    p_yer = sutun_yeri(sutunlar, parti_adi)
    if seviye_turu == "column":
        s_yer, s_sabit = sutun_yeri(sutunlar, seviye_deger), None
    else:
        s_yer, s_sabit = None, _aql_seviye(seviye_deger)  # satır olmasa da doğrulanır
    if aql_turu == "column":
        a_yer, a_sabit = sutun_yeri(sutunlar, aql_deger), None
    else:
        a_yer, a_sabit = None, _aql_sira(aql_deger)

    yeni = []
    for satir in satirlar:
        parti = _aql_parti(satir[p_yer])
        seviye = _aql_seviye(satir[s_yer]) if s_yer is not None else s_sabit
        sutun = _aql_sira(satir[a_yer]) if a_yer is not None else a_sabit
        harf = _aql_kod_harfi(parti, seviye)
        plan_harf, n, kabul, ret = _aql_plan(harf, sutun)
        yeni.append(satir + [harf, plan_harf, str(n), str(kabul), str(ret), "yes" if n >= parti else "no"])
    return {"table": {"columns": sutunlar + list(_AQL_SABIT_ADLAR), "rows": yeni}}
