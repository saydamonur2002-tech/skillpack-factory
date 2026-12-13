from fractions import Fraction

_PP_G = Fraction(980665, 100000)  # standart yerçekimi ivmesi g_n, m/s², kesin (3. CGPM, 1901)
_PP_ZORUNLU = ("table", "flow_column", "head_column", "pump_efficiency_column", "density", "decimals")
_PP_SECIMLI = ("motor_efficiency_column", "hours_column")


def _pp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_PP_ZORUNLU) <= set(request) <= set(_PP_ZORUNLU) | set(_PP_SECIMLI):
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


def _pp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pp_sayi(metin):
    return Fraction(ondalik(metin))


def _pp_oran(metin):
    """Verim: 0 < η ≤ 1 (-0 sıfırdır, geçersiz)."""
    deger = _pp_sayi(metin)
    if not 0 < deger <= 1:
        raise ValueError("verim aralik disi")
    return deger


def _pp_negatif_degil(metin):
    deger = _pp_sayi(metin)
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def _pp_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pp_istek_denetle(request)
    basamak = request["decimals"]
    yogunluk = _pp_sayi(request["density"])
    if yogunluk <= 0:
        raise ValueError("yogunluk")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_pp_ad(request["flow_column"]), _pp_ad(request["head_column"]),
             _pp_ad(request["pump_efficiency_column"])]
    motor_var, sure_var = "motor_efficiency_column" in request, "hours_column" in request
    if motor_var:
        adlar.append(_pp_ad(request["motor_efficiency_column"]))
    if sure_var:
        adlar.append(_pp_ad(request["hours_column"]))
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki kez")
    q_yer = sutun_yeri(sutunlar, request["flow_column"])
    h_yer = sutun_yeri(sutunlar, request["head_column"])
    p_yer = sutun_yeri(sutunlar, request["pump_efficiency_column"])
    m_yer = sutun_yeri(sutunlar, request["motor_efficiency_column"]) if motor_var else None
    t_yer = sutun_yeri(sutunlar, request["hours_column"]) if sure_var else None
    yeni_adlar = ["hydraulic_kw", "shaft_kw", "input_kw"] + (["energy_kwh"] if sure_var else [])
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    katsayi = yogunluk * _PP_G / 3600000  # ρ · g / 3600 / 1000
    yeni = []
    for satir in satirlar:
        debi = _pp_negatif_degil(satir[q_yer])
        basma = _pp_negatif_degil(satir[h_yer])
        eta_p = _pp_oran(satir[p_yer])
        eta_m = _pp_oran(satir[m_yer]) if motor_var else Fraction(1)
        sure = _pp_negatif_degil(satir[t_yer]) if sure_var else None
        hidrolik = katsayi * debi * basma
        mil = hidrolik / eta_p
        cekilen = hidrolik / (eta_p * eta_m)
        sonuclar = [hidrolik, mil, cekilen] + ([cekilen * sure] if sure_var else [])
        yeni.append(satir + [_pp_yaz(deger, basamak) for deger in sonuclar])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
