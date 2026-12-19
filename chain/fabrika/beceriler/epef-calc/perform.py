from fractions import Fraction as _EpefKesir

_EPEF_ALANLAR = ("table", "placed_column", "alive_column", "weight_column", "age_column", "feed_column",
                 "decimals")
_EPEF_SUTUN_ALANLARI = ("placed_column", "alive_column", "weight_column", "age_column", "feed_column")
_EPEF_SABIT_ADLAR = ("livability", "fcr", "epef")
_EPEF_SINIR = 10 ** 32


def _epef_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_EPEF_ALANLAR):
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
        raise ValueError("gecersiz decimals")
    for alan in _EPEF_SUTUN_ALANLARI:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")
    if len({request[alan] for alan in _EPEF_SUTUN_ALANLARI}) != len(_EPEF_SUTUN_ALANLARI):
        raise ValueError("ayni sutun iki parametrede")


def _epef_kesir(metin):
    """Ondalık metin → kesin kesir (yuvarlamasız)."""
    return _EpefKesir(ondalik(metin))


def _epef_tam(metin):
    deger = _epef_kesir(metin)
    if deger.denominator != 1:
        raise ValueError("tam sayi degil")
    return deger


def _epef_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım < 10^32."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _EpefKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= _EPEF_SINIR:
        raise ValueError("32 tam basamak asildi")
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _epef_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _EPEF_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    p_yer, c_yer, w_yer, g_yer, y_yer = (sutun_yeri(sutunlar, request[alan]) for alan in _EPEF_SUTUN_ALANLARI)

    yeni = []
    for satir in satirlar:
        konulan = _epef_tam(satir[p_yer])
        canli = _epef_tam(satir[c_yer])
        agirlik = _epef_kesir(satir[w_yer])
        yas = _epef_tam(satir[g_yer])
        yem = _epef_kesir(satir[y_yer])
        if konulan < 1 or canli < 1 or canli > konulan:
            raise ValueError("konulan ya da canli aralik disi")
        if agirlik <= 0 or yem <= 0:
            raise ValueError("agirlik ya da yem pozitif degil")
        if yas < 1:
            raise ValueError("yas aralik disi")
        yasama = canli / konulan * 100
        fcr = yem / (canli * agirlik)
        epef = yasama * agirlik * 100 / (yas * fcr)
        yeni.append(satir + [_epef_yaz(yasama, basamak), _epef_yaz(fcr, basamak), _epef_yaz(epef, basamak)])
    return {"table": {"columns": sutunlar + list(_EPEF_SABIT_ADLAR), "rows": yeni}}
