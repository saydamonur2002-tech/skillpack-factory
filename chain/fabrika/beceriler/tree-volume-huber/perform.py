_TVH_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                      traps=[InvalidOperation, DivisionByZero, Overflow])
_TVH_PI = Decimal("3.1415926535897932384626433832795028841971693993751")
_TVH_YUZ = Decimal(100)
_TVH_DORT = Decimal(4)
_TVH_ALANLAR = ("table", "diameter_column", "length_column", "decimals")
_TVH_CIKTI = "volume_m3"


def _tvh_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TVH_ALANLAR):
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


def _tvh_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tvh_pozitif(metin):
    deger = ondalik(metin)
    if not deger > 0:
        raise ValueError("pozitif degil")
    return deger


def _tvh_hacim(d, boy, basamak):
    """Sözleşmedeki adım sırasıyla K'de V50, sonra prec=100 bağlamında half_up yuvarlama ve yazım."""
    k = _TVH_BAGLAM
    try:
        a1 = k.divide(d, _TVH_YUZ)
        a2 = k.multiply(a1, a1)
        a3 = k.multiply(_TVH_PI, a2)
        a4 = k.divide(a3, _TVH_DORT)
        v50 = k.multiply(a4, boy)
        yuvarlak = yuvarla(v50, basamak, "half_up")
    except (InvalidOperation, DivisionByZero, Overflow):
        raise ValueError("aritmetik sinir") from None
    return ondalik_yaz(yuvarlak)


def perform(request):
    _tvh_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    cap_adi, boy_adi = _tvh_ad(request["diameter_column"]), _tvh_ad(request["length_column"])
    if cap_adi == boy_adi:
        raise ValueError("girdi sutunlari ayni")
    cap_yer, boy_yer = sutun_yeri(sutunlar, cap_adi), sutun_yeri(sutunlar, boy_adi)
    yeni_sutun(sutunlar, _TVH_CIKTI)
    yeni = []
    for satir in satirlar:
        d = _tvh_pozitif(satir[cap_yer])
        boy = _tvh_pozitif(satir[boy_yer])
        yeni.append(satir + [_tvh_hacim(d, boy, basamak)])
    return {"table": {"columns": sutunlar + [_TVH_CIKTI], "rows": yeni}}
