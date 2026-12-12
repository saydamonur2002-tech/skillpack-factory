from fractions import Fraction as _TT_Kesir

_TT_ALANLAR = ("table", "available_time_column", "demand_column", "output_column", "decimals")


def _tt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TT_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tt_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tt_yaz(deger, basamak):
    """Kesin değer (> 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up)."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _TT_Kesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _tt_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    sure_adi, talep_adi = _tt_ad(request["available_time_column"]), _tt_ad(request["demand_column"])
    if sure_adi == talep_adi:
        raise ValueError("girdi sutunlari ayni")
    s_yer = sutun_yeri(sutunlar, sure_adi)
    t_yer = sutun_yeri(sutunlar, talep_adi)
    cikis_adi = _tt_ad(request["output_column"])
    yeni_sutun(sutunlar, cikis_adi)

    yeni = []
    for satir in satirlar:
        sure = _TT_Kesir(ondalik(satir[s_yer]))
        talep = _TT_Kesir(ondalik(satir[t_yer]))
        if sure <= 0:
            raise ValueError("net sure pozitif degil")
        if talep <= 0 or talep.denominator != 1:
            raise ValueError("talep pozitif tam sayi degil")
        yeni.append(satir + [_tt_yaz(sure / talep, basamak)])
    return {"table": {"columns": sutunlar + [cikis_adi], "rows": yeni}}
