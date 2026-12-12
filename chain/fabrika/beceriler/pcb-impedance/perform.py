from fractions import Fraction as _ZI_Fraction

_ZI_ALANLAR = ("table", "width", "height", "thickness", "er", "output_column", "decimals")
_ZI_PARAMETRELER = ("width", "height", "thickness", "er")
_ZI_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])


def _zi_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ZI_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    if not isinstance(request["output_column"], str) or not request["output_column"]:
        raise ValueError("output_column")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")


def _zi_parametre(deger):
    """P nesnesi → ("column", ad) | ("constant", metin); tam olarak bir alan."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("parametre tam olarak bir alan icermeli")
    tur, icerik = next(iter(deger.items()))
    if tur == "column":
        if not isinstance(icerik, str) or not icerik:
            raise ValueError("sutun adi")
    elif tur == "constant":
        if not isinstance(icerik, str):
            raise ValueError("sabit metin degil")
    else:
        raise ValueError("bilinmeyen parametre alani")
    return tur, icerik


def _zi_sayi(ad, metin):
    """Desen + tek değer koşulu: w, h, t > 0; 1 ≤ εr ≤ 15 (sınırlar dahil)."""
    deger = ondalik(metin)
    if ad == "er":
        gecerli = Decimal(1) <= deger <= Decimal(15)
    else:
        gecerli = deger > 0
    if not gecerli:
        raise ValueError(ad + " aralik disi")
    return deger


def _zi_oran(w, h):
    """0.1·h ≤ w ≤ 2·h, kesin (bölme yok)."""
    w, h = _ZI_Fraction(w), _ZI_Fraction(h)
    if not _ZI_Fraction(1, 10) * h <= w <= 2 * h:
        raise ValueError("w/h aralik disi")


def _zi_ln_ici(w, h, t):
    """q > 1, yani 5.98·h > 0.8·w + t, kesin; q = 1 de geçersiz."""
    if not _ZI_Fraction(598, 100) * _ZI_Fraction(h) > _ZI_Fraction(8, 10) * _ZI_Fraction(w) + _ZI_Fraction(t):
        raise ValueError("q <= 1")


def _zi_empedans(w, h, t, er):
    """Sözleşmenin hesap yolu adım 1–9 (prec=50, ROUND_HALF_EVEN) → Z50."""
    K = _ZI_BAGLAM
    a = K.add(er, Decimal("1.41"))
    r = K.sqrt(a)
    c = K.divide(Decimal(87), r)
    n = K.multiply(Decimal("5.98"), h)
    m1 = K.multiply(Decimal("0.8"), w)
    m = K.add(m1, t)
    q = K.divide(n, m)
    ln_q = K.ln(q)
    return K.multiply(c, ln_q)


def perform(request):
    _zi_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    cikti_adi = request["output_column"]
    yeni_sutun(sutunlar, cikti_adi)  # satır olmasa da
    basamak = request["decimals"]

    kaynak = {}  # parametre → (sütun yeri, None) | (None, kesin sabit)
    adlar = []
    for alan in _ZI_PARAMETRELER:
        tur, icerik = _zi_parametre(request[alan])
        if tur == "column":
            adlar.append(icerik)
            kaynak[alan] = (sutun_yeri(sutunlar, icerik), None)
        else:
            kaynak[alan] = (None, _zi_sayi(alan, icerik))
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok parametrede")

    def _sabit_mi(alan):
        return kaynak[alan][0] is None

    # sabitler arası ilişkiler satır olmasa da denetlenir
    if _sabit_mi("width") and _sabit_mi("height"):
        _zi_oran(kaynak["width"][1], kaynak["height"][1])
        if _sabit_mi("thickness"):
            _zi_ln_ici(kaynak["width"][1], kaynak["height"][1], kaynak["thickness"][1])

    def _deger(satir, alan):
        yer, sabit = kaynak[alan]
        return sabit if yer is None else _zi_sayi(alan, satir[yer])

    # denetim sırası: desen ve tek değer koşulları, w/h, q > 1; hepsi hesaptan önce
    girdiler = []
    for satir in satirlar:
        w, h, t, er = (_deger(satir, alan) for alan in _ZI_PARAMETRELER)
        _zi_oran(w, h)
        _zi_ln_ici(w, h, t)
        girdiler.append((w, h, t, er))
    yeni = []
    for satir, (w, h, t, er) in zip(satirlar, girdiler):
        z50 = _zi_empedans(w, h, t, er)
        yeni.append(satir + [ondalik_yaz(yuvarla(z50, basamak, "half_up"))])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
