_SGR_ALANLAR = ("table", "initial_weight_column", "final_weight_column", "days_column", "decimals")
_SGR_SUTUN = "sgr"
_SGR_YUZ = Decimal(100)
_SGR_K = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])


def _sgr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SGR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sgr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sgr_pozitif(metin):
    deger = ondalik(metin)
    if deger <= 0:
        raise ValueError("agirlik pozitif degil")
    return deger


def _sgr_gun(metin):
    deger = ondalik(metin)
    if deger != deger.to_integral_value(context=BAGLAM) or deger < 1:
        raise ValueError("gun sayisi gecersiz")
    return deger


def perform(request):
    _sgr_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_sgr_ad(request[alan]) for alan in ("initial_weight_column", "final_weight_column", "days_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun iki parametrede")
    i_yer, f_yer, t_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    yeni_sutun(sutunlar, _SGR_SUTUN)

    yeni = []
    for satir in satirlar:
        wi = _sgr_pozitif(satir[i_yer])
        wf = _sgr_pozitif(satir[f_yer])
        gun = _sgr_gun(satir[t_yer])
        try:
            l1 = _SGR_K.ln(wf)
            l2 = _SGR_K.ln(wi)
            fark = _SGR_K.subtract(l1, l2)
            carpim = _SGR_K.multiply(_SGR_YUZ, fark)
            s50 = _SGR_K.divide(carpim, gun)
            sonuc = yuvarla(s50, basamak, "half_up")  # prec=100 bağlamında ROUND_HALF_UP
        except (InvalidOperation, DivisionByZero, Overflow):
            raise ValueError("hesap tasmasi")
        yeni.append(satir + [ondalik_yaz(sonuc)])  # 32 tam basamak aşımı → ValueError
    return {"table": {"columns": sutunlar + [_SGR_SUTUN], "rows": yeni}}
