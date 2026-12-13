from fractions import Fraction as _XR_Kesir

# NIST/SEMATECH e-Handbook §6.3.2.1; sözleşmedeki bağlayıcı tablo, kesin ondalık (binde) olarak: n → (A2, D3, D4)
_XR_SABITLER = {
    2: (_XR_Kesir(1880, 1000), _XR_Kesir(0), _XR_Kesir(3267, 1000)),
    3: (_XR_Kesir(1023, 1000), _XR_Kesir(0), _XR_Kesir(2574, 1000)),
    4: (_XR_Kesir(729, 1000), _XR_Kesir(0), _XR_Kesir(2282, 1000)),
    5: (_XR_Kesir(577, 1000), _XR_Kesir(0), _XR_Kesir(2114, 1000)),
    6: (_XR_Kesir(483, 1000), _XR_Kesir(0), _XR_Kesir(2004, 1000)),
    7: (_XR_Kesir(419, 1000), _XR_Kesir(76, 1000), _XR_Kesir(1924, 1000)),
    8: (_XR_Kesir(373, 1000), _XR_Kesir(136, 1000), _XR_Kesir(1864, 1000)),
    9: (_XR_Kesir(337, 1000), _XR_Kesir(184, 1000), _XR_Kesir(1816, 1000)),
    10: (_XR_Kesir(308, 1000), _XR_Kesir(223, 1000), _XR_Kesir(1777, 1000)),
}
_XR_SABIT_ADLAR = ("xbar", "range", "xbar_cl", "xbar_ucl", "xbar_lcl", "r_cl", "r_ucl", "r_lcl", "xbar_out",
                   "r_out")


def _xr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"table", "measurement_columns", "decimals"}:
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
    adlar = request["measurement_columns"]
    if not isinstance(adlar, list) or not 2 <= len(adlar) <= 10:
        raise ValueError("measurement_columns")
    if not all(isinstance(ad, str) and ad for ad in adlar) or len(set(adlar)) != len(adlar):
        raise ValueError("measurement_columns ogeleri")


def _xr_yaz(deger, basamak):
    """Kesin kesir → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yok; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _XR_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}" if basamak == 0 else f"{isaret}{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _xr_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _XR_SABIT_ADLAR:
        yeni_sutun(sutunlar, sabit)
    yerler = [sutun_yeri(sutunlar, ad) for ad in request["measurement_columns"]]
    n, k = len(yerler), len(satirlar)
    if k < 2:
        raise ValueError("en az iki alt grup")
    a2, d3, d4 = _XR_SABITLER[n]

    ortalamalar, acikliklar = [], []
    for satir in satirlar:
        olcumler = [_XR_Kesir(ondalik(satir[yer])) for yer in yerler]
        ortalamalar.append(sum(olcumler, _XR_Kesir(0)) / n)
        acikliklar.append(max(olcumler) - min(olcumler))
    xcift = sum(ortalamalar, _XR_Kesir(0)) / k
    rort = sum(acikliklar, _XR_Kesir(0)) / k
    x_ucl, x_lcl = xcift + a2 * rort, xcift - a2 * rort
    r_ucl, r_lcl = d4 * rort, d3 * rort

    limitler = [_xr_yaz(deger, basamak) for deger in (xcift, x_ucl, x_lcl, rort, r_ucl, r_lcl)]
    yeni = []
    for satir, xbar, aciklik in zip(satirlar, ortalamalar, acikliklar):
        x_out = "1" if xbar > x_ucl or xbar < x_lcl else "0"
        r_out = "1" if aciklik > r_ucl or aciklik < r_lcl else "0"
        yeni.append(satir + [_xr_yaz(xbar, basamak), _xr_yaz(aciklik, basamak)] + limitler + [x_out, r_out])
    return {"table": {"columns": sutunlar + list(_XR_SABIT_ADLAR), "rows": yeni}}
