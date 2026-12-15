from fractions import Fraction

_FM_SABIT_ADLAR = ("fertilizer", "target_ppm", "nutrient_pct", "tank")
_FM_SONUC_ADI = "stock_kg"
_FM_TANKLAR = ("A", "B")


def _fm_istek_denetle(request, alanlar):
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


def _fm_tam_sayi(deger, alt, ust):
    """JSON tam sayısı (bool ve float değil), alt ≤ deger ≤ ust."""
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _fm_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım en çok 32 basamak
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _fm_istek_denetle(request, ("table", "stock_ratio", "tank_volume_l", "decimals"))
    oran = Fraction(_fm_tam_sayi(request["stock_ratio"], 1, 1000000))
    hacim = Fraction(ondalik(request["tank_volume_l"]))
    if hacim <= 0:
        raise ValueError("tank hacmi pozitif degil")
    basamak = _fm_tam_sayi(request["decimals"], 0, 8)
    sutunlar, satirlar = tablo_ac(request["table"])
    ad_yer, hedef_yer, yuzde_yer, tank_yer = (sutun_yeri(sutunlar, ad) for ad in _FM_SABIT_ADLAR)
    yeni_sutun(sutunlar, _FM_SONUC_ADI)

    carpan = oran * hacim / 10000  # stock_kg = target_ppm × R × V / (nutrient_pct × 10000)
    yeni = []
    for satir in satirlar:
        ad = satir[ad_yer]
        if ad == "" or ad.isspace():
            raise ValueError("gubre adi bos")
        hedef = Fraction(ondalik(satir[hedef_yer]))
        if hedef < 0:
            raise ValueError("hedef negatif")
        yuzde = Fraction(ondalik(satir[yuzde_yer]))
        if not 0 < yuzde <= 100:
            raise ValueError("besin yuzdesi aralik disi")
        if satir[tank_yer] not in _FM_TANKLAR:
            raise ValueError("tank A ya da B degil")
        yeni.append(list(satir) + [_fm_yaz(hedef * carpan / yuzde, basamak)])
    return {"table": {"columns": sutunlar + [_FM_SONUC_ADI], "rows": yeni}}
