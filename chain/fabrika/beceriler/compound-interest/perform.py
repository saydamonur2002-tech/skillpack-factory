import re as _re_ci
from fractions import Fraction as _Fraction_ci

_CI_ZORUNLU = ("table", "id_column", "principal_column", "rate_column", "years_column", "future_value_column",
               "interest_column", "effective_column", "decimals", "rate_decimals")
_CI_SECIMLI = ("compounding", "compounding_column", "contribution_column")
_CI_YIL_DESENI = _re_ci.compile(r"0|[1-9][0-9]{0,2}")
_CI_SIKLIK_DESENI = _re_ci.compile(r"[1-9][0-9]{0,2}")
_CI_SINIR = 10 ** 32


def _ci_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_CI_ZORUNLU) <= set(request) <= set(_CI_ZORUNLU) | set(_CI_SECIMLI):
        raise ValueError("istek alanlari")
    if ("compounding" in request) == ("compounding_column" in request):
        raise ValueError("siklik alanlarindan tam olarak biri")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ci_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ci_tam(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi alan")
    return deger


def _ci_kesir(metin):
    """Ondalık metin → kesin Fraction (desen tablo.py'deki ONDALIK_DESENI)."""
    if not isinstance(metin, str) or not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("ondalik degil")
    return _Fraction_ci(metin)


def _ci_yaz(pay, payda, basamak):
    """pay/payda (payda > 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yok, |sonuç| < 10^32."""
    olcek = 10 ** basamak
    mutlak = abs(pay)
    if 2 * mutlak * olcek + payda >= 2 * payda * _CI_SINIR * olcek:  # yuvarlanmış tam kısım 32 basamağı aşar
        raise ValueError("aralik disi")
    birim = (2 * mutlak * olcek + payda) // (2 * payda)
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) + ("." + str(kesir).rjust(basamak, "0") if basamak else "")
    return "-" + metin if pay < 0 and birim else metin


def _ci_satir(p, r, y, m, c, basamak, oran_basamak):
    """(FV, I, E) metinleri. Kesin kesir: 1 + i = A/B tam sayılarla, üsler tam sayı olduğundan kesin."""
    if r <= -m:
        raise ValueError("donem orani -1'den buyuk degil")
    b = r.denominator * m
    a = b + r.numerator  # 1 + i = a / b, a > 0
    n = m * y
    pn, pd, cn, cd = p.numerator, p.denominator, c.numerator, c.denominator
    if n == 0:
        fv_pay, fv_payda = pn * cd, pd * cd
    elif r == 0:
        fv_pay, fv_payda = pn * cd + cn * n * pd, pd * cd
    else:
        an, bn = a ** n, b ** n
        # FV = P·a^n/b^n + C·(a^n − b^n)/b^n · b/r_pay  (i = r_pay / b)
        fv_pay = pn * an * cd * r.numerator + cn * (an - bn) * b * pd
        fv_payda = pd * cd * bn * r.numerator
        if fv_payda < 0:
            fv_pay, fv_payda = -fv_pay, -fv_payda
    # I = FV − P − C·n, kesin FV'den; ortak payda fv_payda (pd·cd'nin katı)
    i_pay = fv_pay - pn * (fv_payda // pd) - cn * n * (fv_payda // cd)
    am, bm = a ** m, b ** m
    return (_ci_yaz(fv_pay, fv_payda, basamak), _ci_yaz(i_pay, fv_payda, basamak),
            _ci_yaz(am - bm, bm, oran_basamak))


def perform(request):
    _ci_istek_denetle(request)
    basamak = _ci_tam(request["decimals"], 0, 8)
    oran_basamak = _ci_tam(request["rate_decimals"], 0, 8)
    sabit_siklik = _ci_tam(request["compounding"], 1, 365) if "compounding" in request else None
    sutunlar, satirlar = tablo_ac(request["table"])

    girdi_adlari = [_ci_ad(request[alan]) for alan in ("id_column", "principal_column", "rate_column", "years_column")]
    for alan in ("compounding_column", "contribution_column"):
        if alan in request:
            girdi_adlari.append(_ci_ad(request[alan]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    k_yer, p_yer, r_yer, y_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari[:4])
    m_yer = sutun_yeri(sutunlar, request["compounding_column"]) if sabit_siklik is None else None
    c_yer = sutun_yeri(sutunlar, request["contribution_column"]) if "contribution_column" in request else None

    yeni_adlar = [_ci_ad(request[alan]) for alan in ("future_value_column", "interest_column", "effective_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("cikti adlari ayni")

    kimlikler = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "" or kimlik in kimlikler:
            raise ValueError("bos ya da yinelenen kimlik")
        kimlikler.add(kimlik)
        p = _ci_kesir(satir[p_yer])
        if p < 0:
            raise ValueError("negatif anapara")
        r = _ci_kesir(satir[r_yer])
        yil = satir[y_yer]
        if not _CI_YIL_DESENI.fullmatch(yil) or int(yil) > 100:
            raise ValueError("gecersiz yil")
        if m_yer is None:
            m = sabit_siklik
        else:
            siklik = satir[m_yer]
            if not _CI_SIKLIK_DESENI.fullmatch(siklik) or int(siklik) > 365:
                raise ValueError("gecersiz siklik")
            m = int(siklik)
        c = _Fraction_ci(0)
        if c_yer is not None:
            c = _ci_kesir(satir[c_yer])
            if c < 0:
                raise ValueError("negatif katki")
        yeni.append(satir + list(_ci_satir(p, r, int(yil), m, c, basamak, oran_basamak)))
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
