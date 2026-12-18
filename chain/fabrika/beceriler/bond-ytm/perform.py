import re as _re_by
from fractions import Fraction as _Fraction_by

_BY_ALANLAR = ("table", "id_column", "price_column", "face_column", "coupon_rate_column", "periods_column",
               "frequency", "lower_rate", "upper_rate", "output_column", "decimals")
_BY_SIKLIKLAR = (1, 2, 4, 12)
_BY_DONEM_DESENI = _re_by.compile(r"[1-9][0-9]{0,3}")
_BY_EN_COK_DONEM = 1200
_BY_OLCEK = 10 ** 8  # ondalık metin en çok 8 kesir basamağı: değer·10^8 tam sayıdır


def _by_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_BY_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _by_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _by_tam(deger, izinli):
    if isinstance(deger, bool) or not isinstance(deger, int) or deger not in izinli:
        raise ValueError("gecersiz tam sayi")
    return deger


def _by_tamsayi_olcekli(metin):
    """Ondalık metin → değer·10^8 (tam sayı, kesin)."""
    deger = _Fraction_by(ondalik(metin)) * _BY_OLCEK
    if deger.denominator != 1:
        raise ValueError("olcek")
    return deger.numerator


def _by_isaret(x):
    return (x > 0) - (x < 0)


def _by_g_isaret(tahvil, siklik, pay, payda):
    """q = pay/payda (payda > 0, q > −f) için g(q) = P(q) − fiyat işareti.

    A = f·payda + pay > 0, B = f·payda > 0, v = B/A. P·A^n = C·Σ_{k=1..n} B^k·A^(n−k) + F·B^n.
    c, F, fiyat 10^8 ölçekli tam sayılar (ci, Fi, pi); C = c·F/f. Pozitif f·10^16·A^n ile çarpılınca
    işaret(g) = işaret(ci·Fi·S + f·10^8·(Fi·B^n − pi·A^n)), S = Σ B^k·A^(n−k).
    """
    ci, fi, pi, n = tahvil
    a = siklik * payda + pay
    b = siklik * payda
    if a <= 0:
        raise ValueError("oran -f ya da alti")
    a_n, b_n = a ** n, b ** n
    if a == b:
        toplam = n * b_n
    else:
        toplam = b * (a_n - b_n) // (a - b)  # kesin bölünür: A^n − B^n = (A − B)·Σ A^(n−1−j)·B^j
    return _by_isaret(ci * fi * toplam + siklik * _BY_OLCEK * (fi * b_n - pi * a_n))


def _by_g_kesir(tahvil, siklik, q):
    return _by_g_isaret(tahvil, siklik, q.numerator, q.denominator)


def _by_birim_yaz(birim, basamak):
    """m · 10^(−basamak) → metin; -0 yazılmaz; desen dışı → ValueError."""
    mutlak = abs(birim)
    metin = f"{mutlak // 10 ** basamak}.{mutlak % 10 ** basamak:0{basamak}d}"
    if birim < 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _by_kok(tahvil, siklik, alt, ust, basamak):
    """Sözleşmedeki ızgara yarım noktası + ikiye bölme; m döner (sonuç = m·10^(−basamak))."""
    if _by_g_kesir(tahvil, siklik, alt) < 0 or _by_g_kesir(tahvil, siklik, ust) > 0:
        raise ValueError("kok aralik disi")
    olcek2 = 2 * 10 ** basamak
    if _by_g_isaret(tahvil, siklik, 0, 1) >= 0:  # y* ≥ 0
        u = ust * 10 ** basamak
        lo, hi = 0, -((-u) // 1) + 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if _by_g_isaret(tahvil, siklik, 2 * mid - 1, olcek2) >= 0:  # (mid − ½)·s ≤ y*
                lo = mid
            else:
                hi = mid
        return lo
    l_ = alt * 10 ** basamak  # y* < 0
    lo, hi = (l_ // 1) - 1, 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if _by_g_isaret(tahvil, siklik, 2 * mid + 1, olcek2) <= 0:  # y* ≤ (mid + ½)·s
            hi = mid
        else:
            lo = mid
    return hi


def perform(request):
    _by_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_by_ad(request[alan]) for alan in
             ("id_column", "price_column", "face_column", "coupon_rate_column", "periods_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("girdi sutunlari ayni")
    k_yer, f_yer, n_yer, c_yer, d_yer = [sutun_yeri(sutunlar, ad) for ad in adlar]
    cikti_adi = _by_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    siklik = _by_tam(request["frequency"], _BY_SIKLIKLAR)
    basamak = _by_tam(request["decimals"], range(1, 9))
    alt = _Fraction_by(ondalik(request["lower_rate"]))
    ust = _Fraction_by(ondalik(request["upper_rate"]))
    if not (-siklik < alt < ust <= 100):
        raise ValueError("arama araligi")

    tahviller, gorulen = [], set()
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "" or kimlik in gorulen:
            raise ValueError("kimlik bos ya da yinelenen")
        gorulen.add(kimlik)
        fiyat = _by_tamsayi_olcekli(satir[f_yer])
        nominal = _by_tamsayi_olcekli(satir[n_yer])
        kupon = _by_tamsayi_olcekli(satir[c_yer])
        if fiyat <= 0 or nominal <= 0 or not 0 <= kupon <= _BY_OLCEK:
            raise ValueError("fiyat, nominal ya da kupon disi")
        donem_metni = satir[d_yer]
        if not _BY_DONEM_DESENI.fullmatch(donem_metni) or int(donem_metni) > _BY_EN_COK_DONEM:
            raise ValueError("donem disi")
        tahviller.append((kupon, nominal, fiyat, int(donem_metni)))

    yeni = []
    for satir, tahvil in zip(satirlar, tahviller):
        m = _by_kok(tahvil, siklik, alt, ust, basamak)
        yeni.append(satir + [_by_birim_yaz(m, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
