from fractions import Fraction as _kpr_Kesir

_KPR_GIRDI_ALANLARI = ("rpm_column", "feeders_column", "needles_column", "stitch_length_column", "count_column",
                       "efficiency_column")


def _kpr_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _kpr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _kpr_pozitif(metin):
    deger = _kpr_Kesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _kpr_pozitif_tam(metin):
    deger = _kpr_pozitif(metin)
    if deger.denominator != 1:
        raise ValueError("tam sayi degil")
    return deger


def _kpr_tex(sayi, birim):
    """İplik numarası → tex (g/1000 m), kesin kesir."""
    if birim == "tex":
        return sayi
    if birim == "Nm":
        return 1000 / sayi
    if birim == "den":
        return sayi / 9
    return _kpr_Kesir(453592370) / (768096 * sayi)  # Ne: 1000 × 453.59237 g / (840 × 0.9144 m × Ne)


def _kpr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _kpr_Kesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _kpr_istek_denetle(request, ("table",) + _KPR_GIRDI_ALANLARI + ("count_unit", "output_column", "decimals"))
    birim, basamak = request["count_unit"], request["decimals"]
    if not isinstance(birim, str) or birim not in ("tex", "Nm", "Ne", "den"):
        raise ValueError("bilinmeyen birim")
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_kpr_ad(request[alan]) for alan in _KPR_GIRDI_ALANLARI]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    r_yer, f_yer, n_yer, l_yer, c_yer, e_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    cikti_adi = _kpr_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        devir = _kpr_pozitif(satir[r_yer])
        sistem = _kpr_pozitif_tam(satir[f_yer])
        igne = _kpr_pozitif_tam(satir[n_yer])
        ilmek = _kpr_pozitif(satir[l_yer])
        tex = _kpr_tex(_kpr_pozitif(satir[c_yer]), birim)
        verim = _kpr_pozitif(satir[e_yer])
        if verim > 100:
            raise ValueError("verim 100'u asiyor")
        uretim = devir * 60 * sistem * igne * ilmek * (verim / 100) * tex / 10 ** 9  # kg/saat
        yeni.append(satir + [_kpr_yaz(uretim, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
