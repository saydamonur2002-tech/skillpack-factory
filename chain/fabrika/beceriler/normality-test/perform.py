from fractions import Fraction as _NT_Kesir

_NT_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])
_NT_ZORUNLU = ("table", "value_column", "decimals")
_NT_SECIMLI = ("group_column", "alpha")
_NT_SABIT_ADLAR = ("n", "mean", "stdev", "a2", "a2_star", "p_value", "normal")
_NT_SQRTPI = Decimal("1.7724538509055160272981674833411451827975494561224")
# (alt sınır, b0, b1, b2, 1 − exp mi); a ≥ 10 ayrıca p = 0
_NT_P_KOLLARI = (
    (Decimal("0.6"), Decimal("1.2937"), Decimal("-5.709"), Decimal("0.0186"), False),
    (Decimal("0.34"), Decimal("0.9177"), Decimal("-4.279"), Decimal("-1.38"), False),
    (Decimal("0.2"), Decimal("-8.318"), Decimal("42.796"), Decimal("-59.938"), True),
    (None, Decimal("-13.436"), Decimal("101.14"), Decimal("-223.73"), True),
)


def _nt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_NT_ZORUNLU) <= set(request) <= set(_NT_ZORUNLU) | set(_NT_SECIMLI):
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


def _nt_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _nt_kesir_ondalik(kesir):
    """Kesin kesir → 50 basamaklı Decimal (pay/payda bağlam bölmesi)."""
    return _NT_BAGLAM.divide(Decimal(kesir.numerator), Decimal(kesir.denominator))


def _nt_erfc(w):
    """erfc(w), w ≥ 0; w < 3 pozitif terimli seri, w ≥ 3 sabit 500 terimli sürekli kesir (sözleşme adım 4)."""
    c = _NT_BAGLAM
    if w < 3:
        q = c.multiply(Decimal(2), c.multiply(w, w))
        t = w
        toplam = w
        k = 1
        while True:
            t = c.divide(c.multiply(t, q), Decimal(2 * k + 1))
            yeni = c.add(toplam, t)
            if yeni == toplam:
                break
            toplam = yeni
            k += 1
        g = c.exp(c.minus(c.multiply(w, w)))
        erf = c.multiply(c.divide(c.multiply(Decimal(2), g), _NT_SQRTPI), toplam)
        return c.subtract(Decimal(1), erf)
    t = w
    for j in range(500, 0, -1):
        t = c.add(w, c.divide(Decimal(5 * j).scaleb(-1, context=c), t))
    return c.divide(c.exp(c.minus(c.multiply(w, w))), c.multiply(_NT_SQRTPI, t))


def _nt_ln_phi(t, kok2):
    """ln Φ(t) (sözleşme adım 5); 1 − Φ çıkarmayla değil Φ(−|t|)'den alınır."""
    c = _NT_BAGLAM
    w = c.divide(t.copy_abs(), kok2)
    h = c.divide(_nt_erfc(w), Decimal(2))
    if t <= 0:
        return c.ln(h)
    return c.ln(c.subtract(Decimal(1), h))


def _nt_grup(degerler):
    """Bir grubun (n, μ kesin, s, A², A*², p) değerleri; değerler kesin Fraction listesi."""
    c = _NT_BAGLAM
    n = len(degerler)
    if not 8 <= n <= 5000:
        raise ValueError("n aralik disi")
    x = sorted(degerler)
    mu = sum(x, _NT_Kesir(0)) / n
    varyans = sum(((d - mu) * (d - mu) for d in x), _NT_Kesir(0)) / (n - 1)
    if varyans == 0:
        raise ValueError("butun degerler esit")
    s = c.sqrt(_nt_kesir_ondalik(varyans))
    z = [c.divide(_nt_kesir_ondalik(d - mu), s) for d in x]
    kok2 = c.sqrt(Decimal(2))
    onbellek = {}  # ln Φ yalnız sayısal değere bağlıdır; aynı z için yeniden hesaplanmaz

    def lphi(t):
        if t not in onbellek:
            onbellek[t] = _nt_ln_phi(t, kok2)
        return onbellek[t]

    toplam = Decimal(0)
    for i in range(1, n + 1):
        terim = c.add(lphi(z[i - 1]), lphi(c.minus(z[n - i])))
        toplam = c.add(toplam, c.multiply(Decimal(2 * i - 1), terim))
    a2 = c.subtract(c.minus(Decimal(n)), c.divide(toplam, Decimal(n)))
    a2y = c.divide(c.multiply(a2, Decimal(4 * n * n + 3 * n + 9)), Decimal(4 * n * n))
    if a2y >= 10:
        p = Decimal(0)
    else:
        aa = c.multiply(a2y, a2y)
        for alt, b0, b1, b2, tumleyen in _NT_P_KOLLARI:
            if alt is None or a2y >= alt:
                e = c.add(c.add(b0, c.multiply(b1, a2y)), c.multiply(b2, aa))
                p = c.subtract(Decimal(1), c.exp(e)) if tumleyen else c.exp(e)
                break
    return n, mu, s, a2, a2y, p


def _nt_yaz(deger, basamak):
    """50 basamaklı Decimal → `basamak` kesir basamağı half_up (100 basamaklı bağlamda); 32 tam basamak sınırı."""
    if not deger.is_zero() and deger.adjusted() > 40:
        raise ValueError("aralik disi")
    return ondalik_yaz(yuvarla(deger, basamak, "half_up"))


def _nt_yaz_kesir(kesir, basamak):
    """Kesin kesir → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz."""
    birim = (abs(kesir) * 10 ** basamak + _NT_Kesir(1, 2)).__floor__()
    if kesir < 0:
        birim = -birim
    return ondalik_yaz(Decimal(birim).scaleb(-basamak, context=BAGLAM))


def perform(request):
    _nt_istek_denetle(request)
    basamak = request["decimals"]
    alpha = None
    if "alpha" in request:
        alpha = ondalik(request["alpha"])
        if not Decimal(0) < alpha < Decimal(1):
            raise ValueError("alpha aralik disi")
    sutunlar, satirlar = tablo_ac(request["table"])
    deger_adi = _nt_ad(request["value_column"])
    grup_adi = None
    if "group_column" in request:
        grup_adi = _nt_ad(request["group_column"])
        if grup_adi in _NT_SABIT_ADLAR:
            raise ValueError("grup sutunu sabit adla ayni")
        if grup_adi == deger_adi:
            raise ValueError("sutun adlari ayni")
    d_yer = sutun_yeri(sutunlar, deger_adi)
    g_yer = sutun_yeri(sutunlar, grup_adi) if grup_adi is not None else None

    gruplar = {}  # grup → kesin değerler; ekleme sırası = ilk görülme sırası
    for satir in satirlar:
        deger = _NT_Kesir(ondalik(satir[d_yer]))
        gruplar.setdefault(satir[g_yer] if g_yer is not None else None, []).append(deger)

    yeni = []
    try:
        hesaplar = [(anahtar, _nt_grup(degerler)) for anahtar, degerler in gruplar.items()]
        for anahtar, (n, mu, s, a2, a2y, p) in hesaplar:
            satir = [str(n), _nt_yaz_kesir(mu, basamak), _nt_yaz(s, basamak), _nt_yaz(a2, basamak),
                     _nt_yaz(a2y, basamak), _nt_yaz(p, basamak)]
            if alpha is not None:
                satir.append("yes" if p > alpha else "no")
            yeni.append([anahtar] + satir if grup_adi is not None else satir)
    except ArithmeticError:  # bağlam tuzakları (InvalidOperation, DivisionByZero, Overflow)
        raise ValueError("baglam tuzagi")
    basliklar = ([grup_adi] if grup_adi is not None else []) + list(_NT_SABIT_ADLAR[:6])
    if alpha is not None:
        basliklar.append("normal")
    return {"table": {"columns": basliklar, "rows": yeni}}
