from fractions import Fraction


def _bs_istek_denetle(request, zorunlu, secimli=()):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _bs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _bs_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz decimals")
    return deger


def _bs_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + (f"{birim // olcek}.{birim % olcek:0{basamak}d}" if basamak else str(birim))
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _bs_tam_yaz(deger):
    metin = str(deger)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _bs_istek_denetle(request, ("table", "energy_column", "days_column", "dod_column", "voltage_column",
                                "decimals"), ("efficiency_column", "unit_capacity_column"))
    basamak = _bs_basamak(request["decimals"])
    sutunlar, satirlar = tablo_ac(request["table"])
    alanlar = ["energy_column", "days_column", "dod_column", "voltage_column"]
    for secimli in ("efficiency_column", "unit_capacity_column"):
        if secimli in request:
            alanlar.append(secimli)
    adlar = {alan: _bs_ad(request[alan]) for alan in alanlar}
    if len(set(adlar.values())) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = {alan: sutun_yeri(sutunlar, ad) for alan, ad in adlar.items()}
    yeni_adlar = ["capacity_ah", "usable_wh"]
    if "unit_capacity_column" in yerler:
        yeni_adlar.append("battery_count")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        deger = {alan: Fraction(ondalik(satir[yer])) for alan, yer in yerler.items()}
        e, gun, dod, v = (deger["energy_column"], deger["days_column"], deger["dod_column"],
                          deger["voltage_column"])
        eta = deger.get("efficiency_column", Fraction(1))
        if not (e > 0 and gun > 0 and 0 < dod <= 1 and v > 0 and 0 < eta <= 1):
            raise ValueError("deger kosulu")
        kapasite = e * gun / (dod * eta * v)
        hucreler = [_bs_yaz(kapasite, basamak), _bs_yaz(kapasite * v * dod, basamak)]
        if "unit_capacity_column" in deger:
            birim = deger["unit_capacity_column"]
            if not birim > 0:
                raise ValueError("tek aku kapasitesi")
            hucreler.append(_bs_tam_yaz(-((-kapasite / birim).__floor__())))
        yeni.append(satir + hucreler)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
