from fractions import Fraction

_NP_ALANLAR = ("table", "period_column", "cash_flow_column", "rate", "decimals")
_NP_CIKTI_ADLARI = ("npv", "irr", "payback_period")
_NP_EN_COK_SATIR = 500
_NP_OLCEK = 10 ** 8  # ondalık metin en çok 8 kesir basamağı: CF·10^8 tam sayıdır


def _np_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_NP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _np_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _np_isaret(x):
    return (x > 0) - (x < 0)


def _np_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz; desen dışı → ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    return _np_birim_yaz(birim if deger >= 0 else -birim, basamak)


def _np_birim_yaz(birim, basamak):
    """m · 10^(−basamak) → metin; -0 yazılmaz; desen dışı → ValueError."""
    mutlak = abs(birim)
    if basamak:
        metin = f"{mutlak // 10 ** basamak}.{mutlak % 10 ** basamak:0{basamak}d}"
    else:
        metin = str(mutlak)
    if birim < 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _np_isaret_f(akislar, pay, payda):
    """q = pay/payda (payda > 0, q > −1) için f(q)'nun işareti.

    A = pay + payda > 0, B = payda > 0: f(q)·A^(n−1)·10^8 = Σ c_t·A^(n−1−t)·B^t ve çarpan pozitif olduğundan
    işaret(f(q)) = işaret(Σ c_t·A^(n−1−t)·B^t).
    Baştan Horner: s_0 = c_0, s_t = s_{t−1}·A + c_t·B^t.
    """
    a, b = pay + payda, payda
    toplam, b_us = 0, 1
    for c in akislar:
        toplam = toplam * a + c * b_us
        b_us *= b
    return _np_isaret(toplam)


def _np_irr(akislar, basamak):
    """Kesin ikiye bölme; m döner (İVO = m·10^(−basamak)), işaret değişimi tam 1 değilse None."""
    sifirsiz = [c for c in akislar if c != 0]
    degisim = sum(1 for x, y in zip(sifirsiz, sifirsiz[1:]) if (x > 0) != (y > 0))
    if degisim != 1:
        return None
    sigma = _np_isaret(sifirsiz[-1])
    olcek2 = 2 * 10 ** basamak

    def k_sina(pay, payda):  # q ≤ ρ
        isaret = _np_isaret_f(akislar, pay, payda)
        return isaret == 0 or isaret == sigma

    def l_sina(pay, payda):  # q < ρ
        return _np_isaret_f(akislar, pay, payda) == sigma

    if k_sina(0, 1):
        ust = 10 ** (32 + basamak)
        if k_sina(2 * ust - 1, olcek2):
            raise ValueError("irr aralik disi")
        lo, hi = 0, ust
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if k_sina(2 * mid - 1, olcek2):
                lo = mid
            else:
                hi = mid
        return lo
    lo, hi = -10 ** basamak - 1, 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if not l_sina(2 * mid + 1, olcek2):  # G(mid): ρ ≤ (mid + ½)s
            hi = mid
        else:
            lo = mid
    return hi


def perform(request):
    _np_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    donem_adi, akis_adi = _np_ad(request["period_column"]), _np_ad(request["cash_flow_column"])
    if donem_adi == akis_adi:
        raise ValueError("ayni sutun")
    d_yer = sutun_yeri(sutunlar, donem_adi)
    a_yer = sutun_yeri(sutunlar, akis_adi)
    oran = Fraction(ondalik(request["rate"]))
    if not oran > -1:
        raise ValueError("oran -1 ya da alti")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    if not 1 <= len(satirlar) <= _NP_EN_COK_SATIR:
        raise ValueError("satir sayisi")

    akislar = []  # c_t = CF_t·10^8, tam sayı
    for beklenen, satir in enumerate(satirlar):
        donem = Fraction(ondalik(satir[d_yer]))
        if donem != beklenen:  # tam sayı değil, sırasız, eksik, yinelenen ya da 0'dan başlamayan
            raise ValueError("donem sirasi")
        akislar.append(int(Fraction(ondalik(satir[a_yer])) * _NP_OLCEK))

    # NBD = Σ CF_t/(1+r)^t = Σ c_t·q^t·p^(n−1−t) / (10^8·p^(n−1)), 1+r = p/q
    p, q = (1 + oran).numerator, (1 + oran).denominator
    toplam, q_us = 0, 1
    for c in akislar:
        toplam = toplam * p + c * q_us
        q_us *= q
    nbd = Fraction(toplam, _NP_OLCEK * p ** (len(akislar) - 1))
    npv = _np_yaz(nbd, basamak)

    m = _np_irr(akislar, basamak)
    irr = "" if m is None else _np_birim_yaz(m, basamak)

    geri_odeme, kumulatif = "", 0
    for k, c in enumerate(akislar):
        onceki, kumulatif = kumulatif, kumulatif + c
        if k >= 1 and onceki < 0 <= kumulatif:
            geri_odeme = _np_yaz(Fraction(k - 1) + Fraction(-onceki, c), basamak)
            break
    return {"table": {"columns": list(_NP_CIKTI_ADLARI), "rows": [[npv, irr, geri_odeme]]}}
