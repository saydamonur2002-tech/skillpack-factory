_WB_ZORUNLU = ("table", "time_column", "decimals")
_WB_SECIMLI = ("group_column", "include_r_squared")
_WB_SABIT_ADLAR = ("n", "beta", "eta", "r_squared")
# Sözleşmenin hesap bağlamı C: 50 anlamlı basamak, ROUND_HALF_EVEN; tuzaklar girdiyi geçersiz yapar.
_WB_C = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                traps=[InvalidOperation, DivisionByZero, Overflow])


def _wb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_WB_ZORUNLU) <= set(request) <= set(_WB_ZORUNLU + _WB_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _wb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _wb_uydur(sureler, r2_iste):
    """Sözleşmenin 1–10. adımları, sırası ve işlenenleriyle; (beta, eta, r2 ya da None) 50 basamaklı."""
    C = _WB_C
    sirali = sorted(sureler)
    n = len(sirali)
    payda = Decimal(10 * n + 4)
    xs, ys = [], []
    for i, t in enumerate(sirali, start=1):
        xs.append(C.ln(t))
        q = C.divide(Decimal(10 * n - 10 * i + 7), payda)
        L = C.ln(q)
        ys.append(C.ln(C.minus(L)))
    Sx = Decimal(0)
    Sy = Decimal(0)
    for x, y in zip(xs, ys):
        Sx = C.add(Sx, x)
        Sy = C.add(Sy, y)
    xbar = C.divide(Sx, Decimal(n))
    ybar = C.divide(Sy, Decimal(n))
    Sxx = Decimal(0)
    Sxy = Decimal(0)
    Syy = Decimal(0)
    for x, y in zip(xs, ys):
        dx = C.subtract(x, xbar)
        dy = C.subtract(y, ybar)
        Sxx = C.add(Sxx, C.multiply(dx, dx))
        Sxy = C.add(Sxy, C.multiply(dx, dy))
        Syy = C.add(Syy, C.multiply(dy, dy))
    beta = C.divide(Sxy, Sxx)
    a = C.subtract(ybar, C.multiply(beta, xbar))
    k = C.divide(C.minus(a), beta)
    eta = C.exp(k)
    r2 = C.divide(C.multiply(Sxy, Sxy), C.multiply(Sxx, Syy)) if r2_iste else None
    return beta, eta, r2


def _wb_yaz(deger, basamak):
    """Tek adımda half_up (100 basamaklı bağlamda quantize); 32 tam basamağı aşan ValueError."""
    try:
        return ondalik_yaz(yuvarla(deger, basamak, "half_up"))
    except (InvalidOperation, DivisionByZero, Overflow):
        raise ValueError("yazim aralik disi") from None


def perform(request):
    _wb_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    r2_iste = request.get("include_r_squared", False)
    if not isinstance(r2_iste, bool):
        raise ValueError("include_r_squared boolean degil")
    sutunlar, satirlar = tablo_ac(request["table"])
    sure_adi = _wb_ad(request["time_column"])
    t_yer = sutun_yeri(sutunlar, sure_adi)
    if "group_column" in request:
        grup_adi = _wb_ad(request["group_column"])
        if grup_adi in _WB_SABIT_ADLAR:
            raise ValueError("grup sutunu sabit adla ayni")
        if grup_adi == sure_adi:
            raise ValueError("ayni sutun")
        g_yer = sutun_yeri(sutunlar, grup_adi)
        basliklar = [grup_adi]
    else:
        g_yer, basliklar = None, []
    basliklar += ["n", "beta", "eta"] + (["r_squared"] if r2_iste else [])

    gruplar = {}  # grup anahtarı → süreler (dict ekleme sırası = ilk görülme sırası)
    for satir in satirlar:
        sure = ondalik(satir[t_yer])
        if not sure > 0:
            raise ValueError("sure pozitif degil")
        gruplar.setdefault(satir[g_yer] if g_yer is not None else None, []).append(sure)

    yeni = []
    for anahtar, sureler in gruplar.items():
        if len(sureler) < 2 or min(sureler) == max(sureler):
            raise ValueError("grupta en az iki farkli sure yok")
        try:
            beta, eta, r2 = _wb_uydur(sureler, r2_iste)
        except (InvalidOperation, DivisionByZero, Overflow):
            raise ValueError("baglam tuzagi") from None
        satir = ([anahtar] if g_yer is not None else []) + [str(len(sureler)), _wb_yaz(beta, basamak),
                                                             _wb_yaz(eta, basamak)]
        if r2_iste:
            satir.append(_wb_yaz(r2, basamak))
        yeni.append(satir)
    return {"table": {"columns": basliklar, "rows": yeni}}
