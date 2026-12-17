from fractions import Fraction as _ErlKesir

_ERL_ALANLAR = ("table", "calls_column", "aht_column", "interval_seconds", "target_service_level",
                "target_answer_seconds", "traffic_column", "agents_column", "service_level_column", "max_agents",
                "decimals")


def _erl_baglam():
    """Sözleşmenin K bağlamı; bayraklar çağrılar arasında taşınmasın diye her çağrıda yeni."""
    return Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                   traps=[InvalidOperation, DivisionByZero, Overflow])


def _erl_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != set(_ERL_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _erl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _erl_tam(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi alani")
    return deger


def _erl_kesir(metin):
    """Ondalık metin → kesin kesir (-0 → 0)."""
    return _ErlKesir(ondalik(metin))


def _erl_yarim_yukari(p, q, d):
    """p/q ≥ 0 değerini d kesir basamağına half_up ile yuvarlayıp tam d basamakla yazar."""
    olcek = 10 ** d
    m = (2 * olcek * p + q) // (2 * q)
    if d == 0:
        return str(m)
    return "%d.%0*d" % (m // olcek, d, m % olcek)


def _erl_bol(a, b):
    """a/b (a, b > 0 tam sayı) için K.divide(Decimal(a), Decimal(b)) ile aynı Decimal: 50 anlamlı basamağa
    ROUND_HALF_EVEN, kesinse ideal üs 0'a doğru sondaki sıfırlar atılır. On binlerce basamaklı tam sayıyı
    Decimal'e çevirmenin maliyetinden kaçınmak için yalnız tam sayı bölmesiyle bulunur."""
    tahmin = (a.bit_length() - b.bit_length()) * 30103 // 100000  # log10(a/b), birkaç basamak hatayla
    kaydir = 56 - tahmin
    if kaydir >= 0:
        bolum, kalan = divmod(a * 10 ** kaydir, b)
        payda = b
    else:
        payda = b * 10 ** (-kaydir)
        bolum, kalan = divmod(a, payda)
    fazla = len(str(bolum)) - 50
    if fazla < 1:
        raise ValueError("bolme tahmini")  # olmaz; güvenlik
    olcek = 10 ** fazla
    katsayi, alt = divmod(bolum, olcek)
    us = fazla - kaydir
    iki_kat = 2 * (alt * payda + kalan)
    sinir = olcek * payda
    if iki_kat > sinir or (iki_kat == sinir and katsayi % 2 == 1):
        katsayi += 1
        if katsayi == 10 ** 50:
            katsayi, us = 10 ** 49, us + 1
    elif alt == 0 and kalan == 0:
        while us < 0 and katsayi % 10 == 0:
            katsayi, us = katsayi // 10, us + 1
    return Decimal("%dE%d" % (katsayi, us))


def _erl_satir(a_kesir, aht, t, hedef, ust_sinir, baglam):
    """Bir satır için (N, SL50); N bulunamazsa ValueError."""
    if a_kesir == 0:
        return 0, Decimal(1)
    p, q = a_kesir.numerator, a_kesir.denominator
    n0 = p // q + 1
    if n0 > ust_sinir:
        raise ValueError("A max_agents'a ulasiyor")
    # S_N = pay / (q^(N-1)·(N-1)!) ; pay_{N+1} = pay_N·q·N + p^N ; Pw(N) = p^N / (pay_N·(N·q − p) + p^N)
    pay, p_us, n = 1, 1, 1  # N = 1: S = 1, p^0 = 1
    while True:
        if n >= n0:
            a = p_us * p  # p^N
            b = pay * (n * q - p) + a
            x = (n - a_kesir) * t / aht
            if x == 0:
                mx = Decimal(0)
            else:
                mx = baglam.divide(Decimal(-x.numerator), Decimal(x.denominator))
            f = baglam.exp(mx)
            pw50 = _erl_bol(a, b)  # = baglam.divide(Decimal(a), Decimal(b))
            prod = baglam.multiply(pw50, f)
            sl50 = baglam.subtract(Decimal(1), prod)
            if sl50 >= hedef:
                return n, sl50
            if n + 1 > ust_sinir:
                raise ValueError("max_agents icinde hedef saglanmadi")
        p_us = p_us * p  # p^N
        pay = pay * q * n + p_us
        n += 1


def perform(request):
    _erl_istek_denetle(request)
    sure_araligi = _erl_tam(request["interval_seconds"], 1, 86400)
    ust_sinir = _erl_tam(request["max_agents"], 1, 1000)
    basamak = _erl_tam(request["decimals"], 0, 8)
    hedef = ondalik(request["target_service_level"])
    if not Decimal(0) < hedef < Decimal(1):
        raise ValueError("hedef hizmet duzeyi")
    t = _erl_kesir(request["target_answer_seconds"])
    if t < 0:
        raise ValueError("hedef bekleme suresi")

    sutunlar, satirlar = tablo_ac(request["table"])
    c_yer = sutun_yeri(sutunlar, _erl_ad(request["calls_column"]))
    s_yer = sutun_yeri(sutunlar, _erl_ad(request["aht_column"]))
    if c_yer == s_yer:
        raise ValueError("calls ve aht ayni sutun")
    yeni_adlar = [_erl_ad(request["traffic_column"]), _erl_ad(request["agents_column"]),
                  _erl_ad(request["service_level_column"])]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != 3:
        raise ValueError("yeni sutun adlari ayni")

    girdiler = []
    for satir in satirlar:
        cagri = _erl_kesir(satir[c_yer])
        aht = _erl_kesir(satir[s_yer])
        if cagri < 0 or aht <= 0:
            raise ValueError("calls ya da aht araligi")
        girdiler.append((cagri, aht))

    baglam = _erl_baglam()
    yeni = []
    for satir, (cagri, aht) in zip(satirlar, girdiler):
        a_kesir = cagri * aht / sure_araligi
        n, sl50 = _erl_satir(a_kesir, aht, t, hedef, ust_sinir, baglam)
        yeni.append(satir + [_erl_yarim_yukari(a_kesir.numerator, a_kesir.denominator, basamak), str(n),
                             ondalik_yaz(yuvarla(sl50, basamak, "half_up"))])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
