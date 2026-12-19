_DOS_K = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])
_DOS_ALANLAR = ("table", "temperature_column", "salinity_column", "pressure_column", "do_column", "decimals")
_DOS_CIKTI = ("do_saturation_mgl", "saturation_pct")
_DOS = {ad: Decimal(ad) for ad in (
    "273.15", "-139.34411", "157570.1", "66423080", "12438000000", "862194900000", "0.017674", "10.754",
    "2140.7", "11.8571", "3840.70", "216961", "0.000975", "0.00001426", "0.00000006436", "1", "100",
    "0", "40", "0.5", "1.1")}


def _dos_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DOS_ALANLAR):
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
    adlar = [request[alan] for alan in _DOS_ALANLAR[1:5]]
    if not all(isinstance(ad, str) and ad for ad in adlar) or len(set(adlar)) != 4:
        raise ValueError("sutun adlari")
    return adlar, basamak


def _dos_aralik(metin, alt, ust):
    deger = ondalik(metin)
    if deger < alt or (ust is not None and deger > ust):
        raise ValueError("aralik disi")
    return deger


def _dos_hesap(t, s, p, do):
    """Sözleşmenin 1–15. adımları, yazılan sırayla ve K bağlamında; (Cp50, pct50)."""
    K, c = _DOS_K, _DOS
    T = K.add(t, c["273.15"])
    T2 = K.multiply(T, T)
    T3 = K.multiply(T2, T)
    T4 = K.multiply(T3, T)
    a1 = K.divide(c["157570.1"], T)
    a2 = K.divide(c["66423080"], T2)
    a3 = K.divide(c["12438000000"], T3)
    a4 = K.divide(c["862194900000"], T4)
    l1 = K.add(c["-139.34411"], a1)
    l2 = K.subtract(l1, a2)
    l3 = K.add(l2, a3)
    ln_c0 = K.subtract(l3, a4)
    b1 = K.divide(c["10.754"], T)
    b2 = K.divide(c["2140.7"], T2)
    f1 = K.subtract(c["0.017674"], b1)
    f = K.add(f1, b2)
    g = K.multiply(s, f)
    ln_cs = K.subtract(ln_c0, g)
    cs = K.exp(ln_cs)
    c1 = K.divide(c["3840.70"], T)
    c2 = K.divide(c["216961"], T2)
    c3 = K.subtract(c["11.8571"], c1)
    ln_pwv = K.subtract(c3, c2)
    pwv = K.exp(ln_pwv)
    h1 = K.multiply(c["0.00001426"], t)
    h2 = K.multiply(t, t)
    h3 = K.multiply(c["0.00000006436"], h2)
    h4 = K.subtract(c["0.000975"], h1)
    teta = K.add(h4, h3)
    u1 = K.divide(pwv, p)
    u2 = K.subtract(c["1"], u1)
    u3 = K.multiply(teta, p)
    u4 = K.subtract(c["1"], u3)
    u5 = K.multiply(u2, u4)
    v1 = K.subtract(c["1"], pwv)
    v2 = K.subtract(c["1"], teta)
    v3 = K.multiply(v1, v2)
    w1 = K.divide(u5, v3)
    w2 = K.multiply(p, w1)
    cp50 = K.multiply(cs, w2)
    p1 = K.multiply(do, c["100"])
    pct50 = K.divide(p1, cp50)
    return cp50, pct50


def perform(request):
    (t_ad, s_ad, p_ad, do_ad), basamak = _dos_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    t_yer, s_yer = sutun_yeri(sutunlar, t_ad), sutun_yeri(sutunlar, s_ad)
    p_yer, do_yer = sutun_yeri(sutunlar, p_ad), sutun_yeri(sutunlar, do_ad)
    for ad in _DOS_CIKTI:
        yeni_sutun(sutunlar, ad)
    c = _DOS
    yeni = []
    for satir in satirlar:
        t = _dos_aralik(satir[t_yer], c["0"], c["40"])
        s = _dos_aralik(satir[s_yer], c["0"], c["40"])
        p = _dos_aralik(satir[p_yer], c["0.5"], c["1.1"])
        do = _dos_aralik(satir[do_yer], c["0"], None)
        try:
            cp50, pct50 = _dos_hesap(t, s, p, do)
            hucreler = [ondalik_yaz(yuvarla(deger, basamak, "half_up")) for deger in (cp50, pct50)]
        except (InvalidOperation, Overflow, DivisionByZero):
            raise ValueError("hesap tuzagi") from None
        yeni.append(satir + hucreler)
    return {"table": {"columns": sutunlar + list(_DOS_CIKTI), "rows": yeni}}
