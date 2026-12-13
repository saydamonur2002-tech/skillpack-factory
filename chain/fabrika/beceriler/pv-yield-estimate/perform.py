from fractions import Fraction as _PvyKesir

_PVY_ALANLAR = ("table", "power_column", "irradiation_column", "pr_column", "output_column", "decimals")


def _pvy_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PVY_ALANLAR):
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


def _pvy_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pvy_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _PvyKesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pvy_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_pvy_ad(request[alan]) for alan in ("power_column", "irradiation_column", "pr_column")]
    if len(set(adlar)) != 3:
        raise ValueError("girdi sutunlari ayni")
    p_yer, h_yer, pr_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    cikti_adi = _pvy_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        guc = _PvyKesir(ondalik(satir[p_yer]))
        isinim = _PvyKesir(ondalik(satir[h_yer]))
        oran = _PvyKesir(ondalik(satir[pr_yer]))
        if guc <= 0:
            raise ValueError("kWp > 0 degil")
        if isinim < 0:
            raise ValueError("H negatif")
        if not 0 < oran <= 1:
            raise ValueError("PR (0, 1] disi")
        yeni.append(satir + [_pvy_yaz(guc * isinim * oran, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
