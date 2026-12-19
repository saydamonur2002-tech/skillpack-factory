import re as _re_ewc

_EWC_SABIT_ADLAR = ("ewc_code", "ewc_chapter", "ewc_hazardous", "ewc_status")
_EWC_DESENLER = (_re_ewc.compile(r"([0-9]{2}) ([0-9]{2}) ([0-9]{2})(\*?)"),
                 _re_ewc.compile(r"([0-9]{2})([0-9]{2})([0-9]{2})(\*?)"))


def _ewc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not {"table", "code_column"} <= set(request) <= {
            "table", "code_column", "allowed_codes"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ewc_normal(metin):
    """Geçerli koddan (biçim + bölüm 01–20) normalleştirilmiş biçim; geçersizse None. Kırpma yok."""
    if not isinstance(metin, str):
        return None
    for desen in _EWC_DESENLER:
        eslesme = desen.fullmatch(metin)
        if eslesme:
            bolum, alt, giris, yildiz = eslesme.groups()
            if not 1 <= int(bolum) <= 20:
                return None
            return f"{bolum} {alt} {giris}{yildiz}"
    return None


def perform(request):
    _ewc_istek_denetle(request)
    izinli = None
    if "allowed_codes" in request:
        liste = request["allowed_codes"]
        if not isinstance(liste, list) or not liste:
            raise ValueError("allowed_codes")
        izinli = set()
        for oge in liste:
            normal = _ewc_normal(oge)
            if normal is None:
                raise ValueError("gecersiz izinli kod")
            izinli.add(normal)
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _EWC_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    kod_adi = request["code_column"]
    if not isinstance(kod_adi, str) or not kod_adi:
        raise ValueError("sutun adi")
    k_yer = sutun_yeri(sutunlar, kod_adi)

    yeni = []
    for satir in satirlar:
        normal = _ewc_normal(satir[k_yer])
        if normal is None or (izinli is not None and normal not in izinli):
            yeni.append(satir + ["", "", "", "invalid"])
        else:
            yeni.append(satir + [normal, normal[:2], "yes" if normal.endswith("*") else "no", "ok"])
    return {"table": {"columns": sutunlar + list(_EWC_SABIT_ADLAR), "rows": yeni}}
