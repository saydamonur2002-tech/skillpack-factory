from fractions import Fraction as _MRP_Kesir

_MRP_ALANLAR = ("table", "power_column", "load_column", "hours_column", "old_efficiency_column",
                "new_efficiency_column", "price", "investment_column", "energy_output", "money_output",
                "payback_output")


def _mrp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MRP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _mrp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mrp_cikis(nesne):
    """{"column": ad, "decimals": 0–8} → (ad, basamak)."""
    if not isinstance(nesne, dict) or set(nesne) != {"column", "decimals"}:
        raise ValueError("cikis alanlari")
    basamak = nesne["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    return _mrp_ad(nesne["column"]), basamak


def _mrp_sayi(metin):
    """Ondalık metin → kesin kesir."""
    return _MRP_Kesir(ondalik(metin))


def _mrp_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; tam kısım ≤ 32 basamak."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _MRP_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if len(str(tam)) > 32:
        raise ValueError("aralik disi")
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    return "-" + metin if deger < 0 and birim != 0 else metin


def perform(request):
    _mrp_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_mrp_ad(request[alan]) for alan in ("power_column", "load_column", "hours_column",
                                                        "old_efficiency_column", "new_efficiency_column",
                                                        "investment_column")]
    fiyat = request["price"]
    if not isinstance(fiyat, dict) or len(fiyat) != 1:
        raise ValueError("fiyat tam olarak bir alan icermeli")
    if set(fiyat) == {"column"}:
        girdi_adlari.append(_mrp_ad(fiyat["column"]))
        sabit = None
    elif set(fiyat) == {"constant"}:
        sabit = _mrp_sayi(fiyat["constant"])
        if sabit < 0:
            raise ValueError("negatif fiyat")
    else:
        raise ValueError("fiyat alani")
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    cikislar = [_mrp_cikis(request[alan]) for alan in ("energy_output", "money_output", "payback_output")]
    cikis_adlari = [ad for ad, _ in cikislar]
    if len(set(cikis_adlari)) != len(cikis_adlari):
        raise ValueError("cikis sutunlari ayni")
    for ad in cikis_adlari:
        yeni_sutun(sutunlar, ad)
    (_, e_basamak), (_, p_basamak), (_, g_basamak) = cikislar

    yuz = _MRP_Kesir(100)
    yeni = []
    for satir in satirlar:
        guc, yuk, saat, eski, yeni_verim, yatirim = (_mrp_sayi(satir[yer]) for yer in yerler[:6])
        birim_fiyat = _mrp_sayi(satir[yerler[6]]) if sabit is None else sabit
        if not guc > 0:
            raise ValueError("guc")
        if not 0 <= yuk <= 100:
            raise ValueError("yuk")
        if not 0 <= saat <= 8784:
            raise ValueError("saat")
        if not 0 < eski <= 100 or not 0 < yeni_verim <= 100:
            raise ValueError("verim")
        if birim_fiyat < 0:
            raise ValueError("fiyat")
        if yatirim < 0:
            raise ValueError("yatirim")
        enerji = guc * yuk / yuz * saat * (yuz / eski - yuz / yeni_verim)
        para = enerji * birim_fiyat
        geri_odeme = _mrp_yaz(yatirim / para, g_basamak) if para > 0 else ""
        yeni.append(satir + [_mrp_yaz(enerji, e_basamak), _mrp_yaz(para, p_basamak), geri_odeme])
    return {"table": {"columns": sutunlar + cikis_adlari, "rows": yeni}}
