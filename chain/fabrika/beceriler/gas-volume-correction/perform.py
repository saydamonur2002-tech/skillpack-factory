from fractions import Fraction

_GVC_ZORUNLU = ("table", "volume_column", "pressure_column", "temperature_column", "pressure_unit",
                "standard_temperature", "volume_decimals", "factor_decimals")
_GVC_SECIMLI = ("compressibility_column", "atmospheric_pressure_mbar")
_GVC_CIKTI_ADLARI = ("corrected_volume", "correction_factor")
_GVC_PN = Fraction(101325, 100000)  # standart basınç, bar (kesin)
_GVC_KELVIN = Fraction(27315, 100)  # 0 °C = 273.15 K (kesin)
_GVC_TN = {0: _GVC_KELVIN, 15: _GVC_KELVIN + 15}


def _gvc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_GVC_ZORUNLU) <= set(request) <= set(_GVC_ZORUNLU + _GVC_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in ("volume_decimals", "factor_decimals"):
        basamak = request[alan]
        if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
            raise ValueError(alan)
    sicaklik = request["standard_temperature"]
    if isinstance(sicaklik, bool) or not isinstance(sicaklik, int) or sicaklik not in _GVC_TN:
        raise ValueError("standard_temperature")
    birim = request["pressure_unit"]
    if not isinstance(birim, str) or birim not in ("mbar_gauge", "bar_abs"):
        raise ValueError("pressure_unit")
    if (birim == "mbar_gauge") != ("atmospheric_pressure_mbar" in request):
        raise ValueError("atmospheric_pressure_mbar birimle uyumsuz")


def _gvc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _gvc_kesir(metin):
    return Fraction(ondalik(metin))


def _gvc_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; basamak 0 ise nokta yok."""
    if deger < 0:
        raise ValueError("eksi deger")
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _gvc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _GVC_CIKTI_ADLARI:  # çıkış adları tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    alanlar = ["volume_column", "pressure_column", "temperature_column"]
    if "compressibility_column" in request:
        alanlar.append("compressibility_column")  # null ya da metin olmayan değer _gvc_ad'da reddedilir
    adlar = [_gvc_ad(request[alan]) for alan in alanlar]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]

    mutlak = request["pressure_unit"] == "bar_abs"
    p_atm = None
    if not mutlak:
        p_atm = _gvc_kesir(request["atmospheric_pressure_mbar"])
        if p_atm <= 0:
            raise ValueError("atmosfer basinci")
    tn = _GVC_TN[request["standard_temperature"]]
    v_basamak, c_basamak = request["volume_decimals"], request["factor_decimals"]

    # önce bütün satırların desen ve aralık denetimi, sonra hesap
    girdiler = []
    for satir in satirlar:
        hacim = _gvc_kesir(satir[yerler[0]])
        basinc = _gvc_kesir(satir[yerler[1]])
        sicaklik = _gvc_kesir(satir[yerler[2]])
        oran = _gvc_kesir(satir[yerler[3]]) if len(yerler) == 4 else Fraction(1)
        if hacim < 0:
            raise ValueError("eksi hacim")
        mutlak_basinc = basinc if mutlak else (basinc + p_atm) / 1000
        if mutlak_basinc <= 0:
            raise ValueError("mutlak basinc pozitif degil")
        kelvin = sicaklik + _GVC_KELVIN
        if kelvin <= 0:
            raise ValueError("mutlak sicaklik pozitif degil")
        if oran <= 0:
            raise ValueError("sikistirilabilirlik orani")
        girdiler.append((hacim, mutlak_basinc, kelvin, oran))

    yeni = []
    for satir, (hacim, mutlak_basinc, kelvin, oran) in zip(satirlar, girdiler):
        katsayi = (mutlak_basinc / _GVC_PN) * (tn / kelvin) / oran
        yeni.append(satir + [_gvc_yaz(hacim * katsayi, v_basamak), _gvc_yaz(katsayi, c_basamak)])
    return {"table": {"columns": sutunlar + list(_GVC_CIKTI_ADLARI), "rows": yeni}}
