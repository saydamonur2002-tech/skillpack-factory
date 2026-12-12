from decimal import DecimalException as _TAY_DecimalException

_TAY_ALANLAR = ("table", "speed_column", "taylor_n", "taylor_c", "output_column", "decimals")
# Sözleşmenin bağlayıcı hesap bağlamı K (prec 50); alt taşma tuzak değildir.
_TAY_K = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])
_TAY_UST_US = Decimal(75)  # a > 75 → T > e^75 > 10^32


def _tay_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TAY_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tay_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tay_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Decimal)."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("tam olarak bir alan")
    if set(deger) == {"column"}:
        return "column", _tay_ad(deger["column"])
    if set(deger) == {"constant"}:
        return "constant", ondalik(deger["constant"])
    raise ValueError("bilinmeyen alan")


def _tay_n_denetle(n):
    if not 0 < n <= 1:
        raise ValueError("n aralik disi")
    return n


def _tay_c_denetle(c):
    if not c > 0:
        raise ValueError("C pozitif degil")
    return c


def _tay_omur(v, n, c, basamak):
    try:
        r = _TAY_K.divide(c, v)
        l = _TAY_K.ln(r)
        a = _TAY_K.divide(l, n)
        if a > _TAY_UST_US:
            raise ValueError("T >= 10^32")
        t50 = _TAY_K.exp(a)
        return ondalik_yaz(yuvarla(t50, basamak, "half_up"))
    except _TAY_DecimalException as hata:  # Overflow vb. → girdi geçersiz
        raise ValueError("hesap tasmasi") from hata


def perform(request):
    _tay_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    n_tur, n_deger = _tay_kaynak(request["taylor_n"])
    c_tur, c_deger = _tay_kaynak(request["taylor_c"])
    if n_tur == "constant":
        _tay_n_denetle(n_deger)
    if c_tur == "constant":
        _tay_c_denetle(c_deger)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_tay_ad(request["speed_column"])]
    if n_tur == "column":
        adlar.append(n_deger)
    if c_tur == "column":
        adlar.append(c_deger)
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun")
    v_yer = sutun_yeri(sutunlar, adlar[0])
    n_yer = sutun_yeri(sutunlar, n_deger) if n_tur == "column" else None
    c_yer = sutun_yeri(sutunlar, c_deger) if c_tur == "column" else None
    cikti_adi = _tay_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        v = ondalik(satir[v_yer])
        if not v > 0:
            raise ValueError("V pozitif degil")
        n = _tay_n_denetle(ondalik(satir[n_yer])) if n_yer is not None else n_deger
        c = _tay_c_denetle(ondalik(satir[c_yer])) if c_yer is not None else c_deger
        yeni.append(satir + [_tay_omur(v, n, c, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
