_TVT_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                      traps=[InvalidOperation, DivisionByZero, Overflow])
_TVT_ALANLAR = ("table", "diameter_column", "height_column", "a", "b", "c", "decimals")
_TVT_CIKTI = "volume_m3"


def _tvt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TVT_ALANLAR):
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


def _tvt_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tvt_pozitif(metin):
    deger = ondalik(metin)
    if not deger > 0:
        raise ValueError("pozitif degil")
    return deger


def _tvt_hacim(ka, kb, kc, d, h, basamak):
    """Sözleşmedeki ln/exp adım sırasıyla K'de V50, sonra prec=100 bağlamında half_up yuvarlama ve yazım."""
    k = _TVT_BAGLAM
    try:
        la = k.ln(ka)
        ld = k.ln(d)
        lh = k.ln(h)
        x1 = k.multiply(kb, ld)
        x2 = k.multiply(kc, lh)
        s1 = k.add(la, x1)
        s2 = k.add(s1, x2)
        v50 = k.exp(s2)
        yuvarlak = yuvarla(v50, basamak, "half_up")
    except (InvalidOperation, DivisionByZero, Overflow):
        raise ValueError("aritmetik sinir") from None
    return ondalik_yaz(yuvarlak)


def perform(request):
    _tvt_istek_denetle(request)
    basamak = request["decimals"]
    ka = _tvt_pozitif(request["a"])
    kb, kc = ondalik(request["b"]), ondalik(request["c"])
    sutunlar, satirlar = tablo_ac(request["table"])
    cap_adi, boy_adi = _tvt_ad(request["diameter_column"]), _tvt_ad(request["height_column"])
    if cap_adi == boy_adi:
        raise ValueError("girdi sutunlari ayni")
    cap_yer, boy_yer = sutun_yeri(sutunlar, cap_adi), sutun_yeri(sutunlar, boy_adi)
    yeni_sutun(sutunlar, _TVT_CIKTI)
    yeni = []
    for satir in satirlar:
        d = _tvt_pozitif(satir[cap_yer])
        h = _tvt_pozitif(satir[boy_yer])
        yeni.append(satir + [_tvt_hacim(ka, kb, kc, d, h, basamak)])
    return {"table": {"columns": sutunlar + [_TVT_CIKTI], "rows": yeni}}
