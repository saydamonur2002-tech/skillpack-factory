_BA_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])
_BA_PI = Decimal("3.1415926535897932384626433832795028841971693993751")
_BA_KIRK_BIN = Decimal(40000)
_BA_ALANLAR = ("table", "diameter_column", "plot_area_column", "decimals")
_BA_CIKTI = "basal_area_m2_ha"


def _ba_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_BA_ALANLAR):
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


def _ba_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ba_pozitif(metin):
    deger = ondalik(metin)
    if not deger > 0:
        raise ValueError("pozitif degil")
    return deger


def _ba_katki(d, alan, basamak):
    """Sözleşmedeki adım sırasıyla K'de B50, sonra prec=100 bağlamında half_up yuvarlama ve yazım."""
    k = _BA_BAGLAM
    try:
        a1 = k.multiply(d, d)
        a2 = k.multiply(_BA_PI, a1)
        g = k.divide(a2, _BA_KIRK_BIN)
        b50 = k.divide(g, alan)
        yuvarlak = yuvarla(b50, basamak, "half_up")
    except (InvalidOperation, DivisionByZero, Overflow):
        raise ValueError("aritmetik sinir") from None
    return ondalik_yaz(yuvarlak)


def perform(request):
    _ba_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    cap_adi, alan_adi = _ba_ad(request["diameter_column"]), _ba_ad(request["plot_area_column"])
    if cap_adi == alan_adi:
        raise ValueError("girdi sutunlari ayni")
    cap_yer, alan_yer = sutun_yeri(sutunlar, cap_adi), sutun_yeri(sutunlar, alan_adi)
    yeni_sutun(sutunlar, _BA_CIKTI)
    yeni = []
    for satir in satirlar:
        d = _ba_pozitif(satir[cap_yer])
        alan = _ba_pozitif(satir[alan_yer])
        yeni.append(satir + [_ba_katki(d, alan, basamak)])
    return {"table": {"columns": sutunlar + [_BA_CIKTI], "rows": yeni}}
