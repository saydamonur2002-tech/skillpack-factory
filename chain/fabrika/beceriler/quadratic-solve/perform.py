from fractions import Fraction as _QS_Fraction
from math import isqrt as _qs_isqrt

_QS_ALANLAR = ("table", "a_column", "b_column", "c_column", "decimals", "rounding")
_QS_YENI = ("kind", "root1_re", "root1_im", "root2_re", "root2_im")
_QS_ANLAMLI = 100


def _qs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_QS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _qs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _qs_yuvarla(deger, basamak, kural):
    """Kesin kesirden tek yuvarlama; tam `basamak` kesir basamağı, -0 yok, tam kısım ≤ 32 basamak."""
    olcekli = abs(deger) * 10 ** basamak
    tam, kalan = divmod(olcekli.numerator, olcekli.denominator)
    iki_kalan = 2 * kalan
    if iki_kalan > olcekli.denominator or (iki_kalan == olcekli.denominator and
                                           (kural == "half_up" or tam % 2 == 1)):
        tam += 1
    rakamlar = str(tam).rjust(basamak + 1, "0")
    tam_kisim = rakamlar[:len(rakamlar) - basamak]
    if len(tam_kisim) > 32:
        raise ValueError("32 tam basamak asildi")
    metin = tam_kisim + ("." + rakamlar[len(rakamlar) - basamak:] if basamak else "")
    return ("-" + metin) if deger < 0 and tam != 0 else metin


def _qs_anlamli(deger):
    """Kesin kesri 100 anlamlı basamağa en yakına (tam yarıda çift) yuvarlar; sonuç yine kesin kesir."""
    if deger == 0:
        return deger
    m = abs(deger)
    # 10^us ≤ m < 10^(us+1)
    us = len(str(m.numerator)) - len(str(m.denominator))
    if m < _QS_Fraction(10) ** us:
        us -= 1
    elif m >= _QS_Fraction(10) ** (us + 1):
        us += 1
    olcek = _QS_Fraction(10) ** (_QS_ANLAMLI - 1 - us)
    olcekli = m * olcek
    tam, kalan = divmod(olcekli.numerator, olcekli.denominator)
    iki_kalan = 2 * kalan
    if iki_kalan > olcekli.denominator or (iki_kalan == olcekli.denominator and tam % 2 == 1):
        tam += 1
    sonuc = tam / olcek
    return -sonuc if deger < 0 else sonuc


def _qs_kok_yaklasik(n_tam):
    """√n_tam (n_tam tam kare değil) 100 anlamlı basamağa en yakına yuvarlanmış, kesin kesir olarak.

    r = ⌊√n · 10^K⌋; gerçek değer [r, r+1) içinde ve irrasyonel olduğundan atılan basamaklardan
    yapılan en yakına yuvarlama kesindir (tam yarı olamaz)."""
    k = _QS_ANLAMLI + 10
    r = _qs_isqrt(n_tam * 10 ** (2 * k))
    atilan = len(str(r)) - _QS_ANLAMLI
    bolen = 10 ** atilan
    m, kalan = divmod(r, bolen)
    if 2 * kalan >= bolen:
        m += 1
    return _QS_Fraction(m) * _QS_Fraction(10) ** (atilan - k)


def _qs_satir(a, b, c, basamak, kural):
    A, B, C = (int(_QS_Fraction(x) * 10 ** 8) for x in (a, b, c))  # 8 kesir basamağı → tam sayı
    delta16 = B * B - 4 * A * C  # Δ · 10^16
    gercek = _QS_Fraction(-B, 2 * A)
    sifir = _qs_yuvarla(_QS_Fraction(0), basamak, kural)
    if delta16 == 0:
        x = _qs_yuvarla(gercek, basamak, kural)
        return ["double", x, sifir, x, sifir]
    n = abs(delta16)
    s = _qs_isqrt(n)
    kesin = s * s == n
    if delta16 > 0:
        if kesin:
            k1, k2 = _QS_Fraction(-B - s, 2 * A), _QS_Fraction(-B + s, 2 * A)
        else:
            kok = _qs_kok_yaklasik(n) / 10 ** 8  # √|Δ|, 100 anlamlı basamak
            af, bf = _QS_Fraction(A, 10 ** 8), _QS_Fraction(B, 10 ** 8)
            k1, k2 = _qs_anlamli((-bf - kok) / (2 * af)), _qs_anlamli((-bf + kok) / (2 * af))
        if A < 0:  # kesin sıra: a > 0 iken (−b − √Δ)/2a küçüktür, a < 0 iken tersi
            k1, k2 = k2, k1
        return ["two_real", _qs_yuvarla(k1, basamak, kural), sifir, _qs_yuvarla(k2, basamak, kural), sifir]
    if kesin:
        sanal = _QS_Fraction(s, 2 * abs(A))
    else:
        kok = _qs_kok_yaklasik(n) / 10 ** 8
        sanal = _qs_anlamli(kok / (2 * abs(_QS_Fraction(A, 10 ** 8))))
    x = _qs_yuvarla(gercek, basamak, kural)
    return ["complex", x, _qs_yuvarla(-sanal, basamak, kural), x, _qs_yuvarla(sanal, basamak, kural)]


def perform(request):
    _qs_istek_denetle(request)
    basamak, kural = request["decimals"], request["rounding"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    if not isinstance(kural, str) or kural not in KURALLAR:
        raise ValueError("gecersiz rounding")
    sutunlar, satirlar = tablo_ac(request["table"])
    a_yer, b_yer, c_yer = (sutun_yeri(sutunlar, _qs_ad(request[alan])) for alan in ("a_column", "b_column", "c_column"))
    for ad in _QS_YENI:
        yeni_sutun(sutunlar, ad)
    yeni = []
    for satir in satirlar:
        a, b, c = ondalik(satir[a_yer]), ondalik(satir[b_yer]), ondalik(satir[c_yer])
        if a.is_zero():
            raise ValueError("a sifir")
        yeni.append(satir + _qs_satir(a, b, c, basamak, kural))
    return {"table": {"columns": sutunlar + list(_QS_YENI), "rows": yeni}}
