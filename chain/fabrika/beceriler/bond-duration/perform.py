import re as _bd_re
from fractions import Fraction as _BdKesir

_BD_ALANLAR = ("table", "id_column", "face_column", "coupon_rate_column", "yield_column", "periods_column",
               "frequency", "price_column", "macaulay_column", "modified_column", "decimals", "factor_decimals")
_BD_DONEM_DESENI = _bd_re.compile(r"[1-9][0-9]{0,3}")
_BD_SIKLIKLAR = (1, 2, 4, 12)


def _bd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_BD_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _bd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _bd_tamsayi(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi alani")
    return deger


def _bd_kesir(metin):
    return _BdKesir(ondalik(metin))


def _bd_yaz(pay, payda, basamak):
    """pay/payda (ikisi de > 0 tam sayı) → `basamak` kesir basamağı, half_up; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (2 * pay * olcek + payda) // (2 * payda)  # taban(pay/payda × olcek + 1/2)
    if birim >= 10 ** 32 * olcek:
        raise ValueError("32 tam basamak asildi")
    if basamak == 0:
        return str(birim)
    return f"{birim // olcek}.{birim % olcek:0{basamak}d}"


def _bd_hesap(nominal, kupon, getiri, donem, siklik, basamak, s_basamak):
    """Bir satırın (fiyat, Macaulay, düzeltilmiş) metinleri; kesin tam sayı/kesir aritmetiği."""
    oran = 1 + getiri / siklik  # 1 + y/f = a/b > 0
    a, b = oran.numerator, oran.denominator
    donem_kuponu = kupon * nominal / siklik
    cn, cd = donem_kuponu.numerator, donem_kuponu.denominator
    fn, fd = nominal.numerator, nominal.denominator
    # v^k = b^k / a^k. Ortak payda a^n: S0 = Σ b^k a^(n-k), S1 = Σ k b^k a^(n-k) (k = 1 … n), Horner ile.
    s0 = s1 = 0
    b_us = 1
    for k in range(1, donem + 1):
        b_us *= b
        s0 = s0 * a + b_us
        s1 = s1 * a + k * b_us
    # P = X / (cd·fd·a^n), X = cn·fd·S0 + fn·cd·b^n
    x = cn * fd * s0 + fn * cd * b_us
    a_us = a ** donem
    fiyat = _bd_yaz(x, cd * fd * a_us, basamak)
    # D_mac = Σ (k/f)·CF_k·v^k / P = M / (f·X), M = cn·fd·S1 + n·fn·cd·b^n
    m = cn * fd * s1 + donem * fn * cd * b_us
    macaulay = _bd_yaz(m, siklik * x, s_basamak)
    # D_mod = D_mac / (a/b), kesin D_mac'tan
    duzeltilmis = _bd_yaz(m * b, siklik * x * a, s_basamak)
    return [fiyat, macaulay, duzeltilmis]


def perform(request):
    _bd_istek_denetle(request)
    siklik = request["frequency"]
    if isinstance(siklik, bool) or not isinstance(siklik, int) or siklik not in _BD_SIKLIKLAR:
        raise ValueError("frequency")
    basamak = _bd_tamsayi(request["decimals"], 0, 8)
    s_basamak = _bd_tamsayi(request["factor_decimals"], 1, 8)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_bd_ad(request[alan]) for alan in
                    ("id_column", "face_column", "coupon_rate_column", "yield_column", "periods_column")]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    k_yer, n_yer, c_yer, y_yer, d_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    yeni_adlar = [_bd_ad(request[alan]) for alan in ("price_column", "macaulay_column", "modified_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutunlar ayni")

    kimlikler = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[k_yer]
        if not kimlik or kimlik in kimlikler:
            raise ValueError("kimlik bos ya da yinelenen")
        kimlikler.add(kimlik)
        nominal = _bd_kesir(satir[n_yer])
        if nominal <= 0:
            raise ValueError("nominal")
        kupon = _bd_kesir(satir[c_yer])
        if not 0 <= kupon <= 1:
            raise ValueError("kupon orani")
        getiri = _bd_kesir(satir[y_yer])
        if not getiri > -siklik:
            raise ValueError("getiri")
        donem_metni = satir[d_yer]
        if not _BD_DONEM_DESENI.fullmatch(donem_metni) or int(donem_metni) > 1200:
            raise ValueError("donem")
        yeni.append(satir + _bd_hesap(nominal, kupon, getiri, int(donem_metni), siklik, basamak, s_basamak))
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
