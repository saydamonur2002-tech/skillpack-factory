from fractions import Fraction as _TCC_Kesir

_TCC_PARAMETRELER = ("placement_rate_column", "truck_capacity_column", "distance_column", "speed_column",
                     "loading_time_column", "unloading_time_column", "waiting_time_column")
_TCC_ALANLAR = ("table",) + _TCC_PARAMETRELER + ("decimals",)
_TCC_CIKIS_ADLARI = ("cycle_time", "truck_count")


def _tcc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TCC_ALANLAR):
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
    for alan in _TCC_PARAMETRELER:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")


def _tcc_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _TCC_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım ≥ 10^32
        raise ValueError("aralik disi")
    return metin


def _tcc_deger(metin, sifir_olur):
    deger = _TCC_Kesir(ondalik(metin))
    if deger < 0 or (deger == 0 and not sifir_olur):
        raise ValueError("aralik disi deger")
    return deger


def perform(request):
    _tcc_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [request[alan] for alan in _TCC_PARAMETRELER]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki parametrede")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    for ad in _TCC_CIKIS_ADLARI:
        yeni_sutun(sutunlar, ad)
    q_yer, k_yer, d_yer, v_yer, ty_yer, tb_yer, tk_yer = yerler

    yeni = []
    for satir in satirlar:
        hiz_dokum = _tcc_deger(satir[q_yer], False)
        kapasite = _tcc_deger(satir[k_yer], False)
        mesafe = _tcc_deger(satir[d_yer], True)
        hiz = _tcc_deger(satir[v_yer], False)
        yukleme = _tcc_deger(satir[ty_yer], True)
        bosaltma = _tcc_deger(satir[tb_yer], True)
        bekleme = _tcc_deger(satir[tk_yer], True)
        cevrim = yukleme + bosaltma + bekleme + 2 * mesafe / hiz
        if cevrim <= 0:
            raise ValueError("cevrim suresi sifir")
        arac = -((-(hiz_dokum * cevrim / kapasite)).__floor__())  # tavan
        arac_metni = str(arac)
        if not ONDALIK_DESENI.fullmatch(arac_metni):
            raise ValueError("aralik disi")
        yeni.append(satir + [_tcc_yaz(cevrim, basamak), arac_metni])
    return {"table": {"columns": sutunlar + list(_TCC_CIKIS_ADLARI), "rows": yeni}}
