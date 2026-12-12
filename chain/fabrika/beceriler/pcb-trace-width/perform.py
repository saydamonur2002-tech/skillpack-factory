_TW_ALANLAR = ("table", "current", "temp_rise", "copper_thickness_um", "layer", "decimals")
_TW_CIKTI_ADLARI = ("width_mil", "width_mm")
_TW_K = {"external": Decimal("0.048"), "internal": Decimal("0.024")}
_TW_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])
_TW_SAYISAL = ("current", "temp_rise", "copper_thickness_um")


def _tw_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TW_ALANLAR):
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


def _tw_parametre(deger):
    """P ya da L nesnesi → ("column", ad) | ("constant", metin); tam olarak bir alan."""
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


def _tw_sayi(ad, metin):
    """Desen + tek değer aralığı (sınırlar dahil); ln/exp çalıştırılmaz."""
    deger = ondalik(metin)
    if ad == "current":
        gecerli = Decimal(0) < deger <= Decimal(35)
    elif ad == "temp_rise":
        gecerli = Decimal(10) <= deger <= Decimal(100)
    else:
        gecerli = Decimal("17.5") <= deger <= Decimal(105)
    if not gecerli:
        raise ValueError(ad + " aralik disi")
    return deger


def _tw_katman(metin):
    if not isinstance(metin, str) or metin not in _TW_K:
        raise ValueError("layer")
    return _TW_K[metin]


def _tw_genislik(akim, artis, kalinlik, k):
    """Sözleşmenin hesap yolu adım 1–11 (prec=50, ROUND_HALF_EVEN); W50 > 400 ValueError."""
    K = _TW_BAGLAM
    l_i = K.ln(akim)
    l_k = K.ln(k)
    l_t = K.ln(artis)
    u = K.multiply(Decimal("0.44"), l_t)
    v = K.subtract(l_i, l_k)
    w = K.subtract(v, u)
    x = K.divide(w, Decimal("0.725"))
    alan = K.exp(x)
    m = K.multiply(alan, Decimal("25.4"))
    w50 = K.divide(m, kalinlik)
    if w50 > Decimal(400):
        raise ValueError("genislik 400 mil ustu")
    m50 = K.multiply(w50, Decimal("0.0254"))
    return w50, m50


def perform(request):
    _tw_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _TW_CIKTI_ADLARI:  # çıkış adları tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    basamak = request["decimals"]

    # her parametre: (sütun yeri, None) ya da (None, kesin sabit)
    kaynak = {}
    adlar = []
    for alan in _TW_SAYISAL + ("layer",):
        tur, icerik = _tw_parametre(request[alan])
        if tur == "column":
            adlar.append(icerik)
            kaynak[alan] = (sutun_yeri(sutunlar, icerik), None)
        elif alan == "layer":
            kaynak[alan] = (None, _tw_katman(icerik))
        else:
            kaynak[alan] = (None, _tw_sayi(alan, icerik))
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok parametrede")

    def _deger(satir, alan):
        yer, sabit = kaynak[alan]
        if yer is None:
            return sabit
        if alan == "layer":
            return _tw_katman(satir[yer])
        return _tw_sayi(alan, satir[yer])

    def _yaz(deger):
        return ondalik_yaz(yuvarla(deger, basamak, "half_up"))

    if all(kaynak[alan][0] is None for alan in kaynak):  # dördü de sabit: sınır satır olmasa da denetlenir
        w50, m50 = _tw_genislik(*(kaynak[alan][1] for alan in _TW_SAYISAL + ("layer",)))
        _yaz(w50), _yaz(m50)

    # önce bütün satırların desen ve aralık denetimi, sonra hesap
    girdiler = [tuple(_deger(satir, alan) for alan in _TW_SAYISAL + ("layer",)) for satir in satirlar]
    yeni = []
    for satir, girdi in zip(satirlar, girdiler):
        w50, m50 = _tw_genislik(*girdi)
        yeni.append(satir + [_yaz(w50), _yaz(m50)])
    return {"table": {"columns": sutunlar + list(_TW_CIKTI_ADLARI), "rows": yeni}}
