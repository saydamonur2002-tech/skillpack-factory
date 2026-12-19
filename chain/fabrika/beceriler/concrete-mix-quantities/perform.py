from fractions import Fraction as _CMQ_Kesir

_CMQ_PARAMETRELER = ("water_column", "wc_ratio_column", "air_content_column", "cement_sg_column",
                     "fine_sg_column", "coarse_sg_column", "coarse_mass_column")
_CMQ_ALANLAR = ("table",) + _CMQ_PARAMETRELER + ("water_density", "decimals")
_CMQ_CIKIS_ADLARI = ("cement_kg", "water_kg", "fine_aggregate_kg", "coarse_aggregate_kg")


def _cmq_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CMQ_ALANLAR):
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
    for alan in _CMQ_PARAMETRELER:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")


def _cmq_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _CMQ_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım ≥ 10^32
        raise ValueError("aralik disi")
    return metin


def _cmq_pozitif(metin):
    deger = _CMQ_Kesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def perform(request):
    _cmq_istek_denetle(request)
    basamak = request["decimals"]
    ro = _cmq_pozitif(request["water_density"])
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [request[alan] for alan in _CMQ_PARAMETRELER]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki parametrede")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    for ad in _CMQ_CIKIS_ADLARI:
        yeni_sutun(sutunlar, ad)
    w_yer, r_yer, a_yer, gc_yer, gi_yer, gir_yer, mir_yer = yerler

    yeni = []
    for satir in satirlar:
        su = _cmq_pozitif(satir[w_yer])
        oran = _cmq_pozitif(satir[r_yer])
        hava = _CMQ_Kesir(ondalik(satir[a_yer]))
        if hava < 0:
            raise ValueError("negatif hava")
        g_cimento = _cmq_pozitif(satir[gc_yer])
        g_ince = _cmq_pozitif(satir[gi_yer])
        g_iri = _cmq_pozitif(satir[gir_yer])
        m_iri = _cmq_pozitif(satir[mir_yer])
        m_cimento = su / oran
        v_ince = (1 - m_cimento / (g_cimento * ro) - su / ro - hava / 100 - m_iri / (g_iri * ro))
        if v_ince <= 0:
            raise ValueError("ince agrega hacmi sifir ya da negatif")
        m_ince = v_ince * g_ince * ro
        yeni.append(satir + [_cmq_yaz(m_cimento, basamak), _cmq_yaz(su, basamak), _cmq_yaz(m_ince, basamak),
                             _cmq_yaz(m_iri, basamak)])
    return {"table": {"columns": sutunlar + list(_CMQ_CIKIS_ADLARI), "rows": yeni}}
