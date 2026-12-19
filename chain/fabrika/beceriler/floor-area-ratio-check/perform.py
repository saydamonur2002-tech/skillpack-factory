from fractions import Fraction as _FarKesir

_FAR_ALANLAR = ("table", "parcel_area_column", "footprint_area_column", "gross_floor_area_column",
                "taks_limit_column", "kaks_limit_column")
_FAR_CIKTI = ("taks", "kaks", "taks_ok", "kaks_ok")


def _far_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_FAR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _far_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _far_yaz(deger):
    """Kesin oran (≥ 0) → 4 kesir basamağı, half_up (tam yarıda sıfırdan uzağa); her zaman 4 basamak."""
    birim = (deger * 10000 + _FarKesir(1, 2)).__floor__()
    metin = f"{birim // 10000}.{birim % 10000:04d}"
    if not ONDALIK_DESENI.fullmatch(metin):  # 32 tam basamak sınırı
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _far_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_far_ad(request[alan]) for alan in _FAR_ALANLAR[1:]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun adi")
    for ad in _FAR_CIKTI:  # satır olmasa da
        yeni_sutun(sutunlar, ad)
    p_yer, t_yer, i_yer, ts_yer, ks_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    yeni = []
    for satir in satirlar:
        parsel = _FarKesir(ondalik(satir[p_yer]))
        taban = _FarKesir(ondalik(satir[t_yer]))
        insaat = _FarKesir(ondalik(satir[i_yer]))
        taks_sinir = _FarKesir(ondalik(satir[ts_yer]))
        kaks_sinir = _FarKesir(ondalik(satir[ks_yer]))
        if parsel <= 0:
            raise ValueError("parsel alani pozitif degil")
        if taban < 0 or insaat < 0 or taks_sinir < 0 or kaks_sinir < 0:
            raise ValueError("negatif deger")
        taks, kaks = taban / parsel, insaat / parsel
        yeni.append(satir + [_far_yaz(taks), _far_yaz(kaks),
                             "true" if taks <= taks_sinir else "false",
                             "true" if kaks <= kaks_sinir else "false"])
    return {"table": {"columns": sutunlar + list(_FAR_CIKTI), "rows": yeni}}
