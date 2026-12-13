from fractions import Fraction as _LrbKesir

_LRB_SABIT_ADLAR = ("y_hat", "residual", "slope", "intercept", "r_squared")


def _lrb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    zorunlu = {"table", "x_column", "y_column", "decimals"}
    if not isinstance(request, dict) or not zorunlu <= set(request) <= zorunlu | {"group_column"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _lrb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _lrb_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yok; tam kısım en çok 32 basamak."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _LrbKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    isaret = "-" if deger < 0 and birim != 0 else ""
    if basamak == 0:
        return f"{isaret}{tam}"
    return f"{isaret}{tam}.{kesir:0{basamak}d}"


def perform(request):
    _lrb_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _LRB_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    x_adi, y_adi = _lrb_ad(request["x_column"]), _lrb_ad(request["y_column"])
    x_yer, y_yer = sutun_yeri(sutunlar, x_adi), sutun_yeri(sutunlar, y_adi)
    if x_adi == y_adi:
        raise ValueError("x ve y ayni sutun")
    if "group_column" in request:
        g_adi = _lrb_ad(request["group_column"])  # null ya da metin olmayan değer burada reddedilir
        g_yer = sutun_yeri(sutunlar, g_adi)
        if g_adi in (x_adi, y_adi):
            raise ValueError("grup sutunu x ya da y ile ayni")
    else:
        g_yer = None

    gozlemler = []  # satır sırasıyla (grup anahtarı, x, y)
    gruplar = {}  # grup anahtarı → [(x, y), ...]
    for satir in satirlar:
        x = _LrbKesir(ondalik(satir[x_yer]))
        y = _LrbKesir(ondalik(satir[y_yer]))
        anahtar = satir[g_yer] if g_yer is not None else None
        gozlemler.append((anahtar, x, y))
        gruplar.setdefault(anahtar, []).append((x, y))

    dogrular = {}  # grup anahtarı → (a, b, R² ya da None)
    for anahtar, noktalar in gruplar.items():
        n = len(noktalar)
        if n < 2:
            raise ValueError("grupta en az iki gozlem gerekir")
        x_ort = sum(x for x, _ in noktalar) / n
        y_ort = sum(y for _, y in noktalar) / n
        sxx = sum((x - x_ort) ** 2 for x, _ in noktalar)
        sxy = sum((x - x_ort) * (y - y_ort) for x, y in noktalar)
        syy = sum((y - y_ort) ** 2 for _, y in noktalar)
        if sxx == 0:
            raise ValueError("butun x degerleri esit")
        b = sxy / sxx
        a = y_ort - b * x_ort
        r_kare = sxy * sxy / (sxx * syy) if syy > 0 else None
        dogrular[anahtar] = (a, b, r_kare)

    yeni = []
    for satir, (anahtar, x, y) in zip(satirlar, gozlemler):
        a, b, r_kare = dogrular[anahtar]
        y_sapka = a + b * x
        yeni.append(satir + [
            _lrb_yaz(y_sapka, basamak),
            _lrb_yaz(y - y_sapka, basamak),
            _lrb_yaz(b, basamak),
            _lrb_yaz(a, basamak),
            "" if r_kare is None else _lrb_yaz(r_kare, basamak),
        ])
    return {"table": {"columns": sutunlar + list(_LRB_SABIT_ADLAR), "rows": yeni}}
