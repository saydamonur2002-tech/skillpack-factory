from fractions import Fraction

_NM_ENERJI_ADLARI = ("self_consumption", "grid_export", "grid_import", "net_consumption")


def _nm_istek_denetle(request, zorunlu, secimli=()):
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


def _nm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _nm_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz decimals")
    return deger


def _nm_fiyat(request, alan):
    """Verilmişse ondalık metin ve ≥ 0; verilmemişse None."""
    if alan not in request:
        return None
    fiyat = Fraction(ondalik(request[alan]))
    if fiyat < 0:
        raise ValueError("negatif fiyat")
    return fiyat


def _nm_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + (f"{birim // olcek}.{birim % olcek:0{basamak}d}" if basamak else str(birim))
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _nm_istek_denetle(request, ("table", "production_column", "consumption_column", "decimals"),
                      ("import_price", "export_price"))
    basamak = _nm_basamak(request["decimals"])
    alis = _nm_fiyat(request, "import_price")
    satis = _nm_fiyat(request, "export_price")
    sutunlar, satirlar = tablo_ac(request["table"])
    uretim_adi, tuketim_adi = _nm_ad(request["production_column"]), _nm_ad(request["consumption_column"])
    if uretim_adi == tuketim_adi:
        raise ValueError("sutun adlari ayni")
    p_yer = sutun_yeri(sutunlar, uretim_adi)
    c_yer = sutun_yeri(sutunlar, tuketim_adi)
    yeni_adlar = list(_NM_ENERJI_ADLARI)
    if alis is not None:
        yeni_adlar.append("import_cost")
    if satis is not None:
        yeni_adlar.append("export_credit")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        p = Fraction(ondalik(satir[p_yer]))
        c = Fraction(ondalik(satir[c_yer]))
        if p < 0 or c < 0:
            raise ValueError("negatif enerji")
        verilen = max(Fraction(0), p - c)
        alinan = max(Fraction(0), c - p)
        degerler = [min(p, c), verilen, alinan, c - p]
        if alis is not None:
            degerler.append(alinan * alis)
        if satis is not None:
            degerler.append(verilen * satis)
        yeni.append(satir + [_nm_yaz(d, basamak) for d in degerler])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
