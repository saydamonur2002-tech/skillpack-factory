from fractions import Fraction as _SrKesir

_SR_ALANLAR = ("table", "target_column", "tkw_column", "germination_column", "purity_column",
               "emergence_column", "decimals")
_SR_CIKTI_ADLARI = ("pure_live_seed_pct", "seed_kg_da")


def _sr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sr_hucre(metin, yuzde):
    """Ondalık hücre → kesin değer; > 0, yüzde ise ≤ 100 olmalı."""
    deger = _SrKesir(ondalik(metin))
    if deger <= 0 or (yuzde and deger > 100):
        raise ValueError("hucre aralik disi")
    return deger


def _sr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _SrKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _sr_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    adlar = [_sr_ad(request[alan]) for alan in _SR_ALANLAR[1:6]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _SR_CIKTI_ADLARI:
        yeni_sutun(sutunlar, ad)
    n_yer, t_yer, g_yer, p_yer, e_yer = [sutun_yeri(sutunlar, ad) for ad in adlar]

    yeni = []
    for satir in satirlar:
        n = _sr_hucre(satir[n_yer], False)
        tkw = _sr_hucre(satir[t_yer], False)
        g = _sr_hucre(satir[g_yer], True)
        p = _sr_hucre(satir[p_yer], True)
        e = _sr_hucre(satir[e_yer], True)
        pls = g * p / 100
        tohum = n * tkw * 1000 / (g * p * e)
        yeni.append(satir + [_sr_yaz(pls, basamak), _sr_yaz(tohum, basamak)])
    return {"table": {"columns": sutunlar + list(_SR_CIKTI_ADLARI), "rows": yeni}}
