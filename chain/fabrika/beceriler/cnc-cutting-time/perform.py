from fractions import Fraction

_CNC_ZORUNLU = ("table", "length_column", "output_column", "decimals")
_CNC_SECIMLI = ("feed_per_rev_column", "spindle_speed_column", "feed_rate_column")


def _cnc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_CNC_ZORUNLU) <= set(request) <= set(_CNC_ZORUNLU + _CNC_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cnc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cnc_pozitif(metin):
    deger = Fraction(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _cnc_yaz(deger, basamak):
    """Kesin pozitif değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up)."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # ≥ 10^32
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cnc_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    f_var, n_var = "feed_per_rev_column" in request, "spindle_speed_column" in request
    vf_var = "feed_rate_column" in request
    if f_var != n_var:
        raise ValueError("f ve n birlikte verilmeli")
    if not f_var and not vf_var:
        raise ValueError("ilerleme yolu yok")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_cnc_ad(request["length_column"])]
    if f_var:
        adlar += [_cnc_ad(request["feed_per_rev_column"]), _cnc_ad(request["spindle_speed_column"])]
    if vf_var:
        adlar.append(_cnc_ad(request["feed_rate_column"]))
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    cikti_adi = _cnc_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    l_yer = yerler[0]
    f_yer, n_yer = (yerler[1], yerler[2]) if f_var else (None, None)
    vf_yer = yerler[-1] if vf_var else None

    yeni = []
    for satir in satirlar:
        uzunluk = _cnc_pozitif(satir[l_yer])
        if f_var and vf_var:
            f_bos, n_bos, vf_bos = satir[f_yer] == "", satir[n_yer] == "", satir[vf_yer] == ""
            if not f_bos and not n_bos and vf_bos:
                yol = "fn"
            elif f_bos and n_bos and not vf_bos:
                yol = "vf"
            else:
                raise ValueError("karisik satir")
        else:
            yol = "fn" if f_var else "vf"
        if yol == "fn":
            payda = _cnc_pozitif(satir[f_yer]) * _cnc_pozitif(satir[n_yer])
        else:
            payda = _cnc_pozitif(satir[vf_yer])
        yeni.append(satir + [_cnc_yaz(uzunluk / payda, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
