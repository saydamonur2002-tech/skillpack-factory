from fractions import Fraction

_CL_ZORUNLU = ("table", "flow_column", "flow_unit", "dose_column", "decimals")
_CL_URUN = ("product_percent", "product_density")
_CL_GUNLUK_CARPAN = {"m3/h": Fraction(24), "m3/d": Fraction(1)}


def _cl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_CL_ZORUNLU) <= set(request) <= set(_CL_ZORUNLU) | set(_CL_URUN):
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
    birim = request["flow_unit"]
    if not isinstance(birim, str) or birim not in _CL_GUNLUK_CARPAN:
        raise ValueError("flow_unit")


def _cl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cl_negatif_degil(metin):
    deger = Fraction(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def _cl_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cl_istek_denetle(request)
    basamak = request["decimals"]
    carpan = _CL_GUNLUK_CARPAN[request["flow_unit"]]
    verilen = [alan for alan in _CL_URUN if alan in request]
    if len(verilen) == 1:
        raise ValueError("urun alanlari birlikte verilmeli")
    urun_var = len(verilen) == 2
    if urun_var:
        oran = Fraction(ondalik(request["product_percent"]))
        if not 0 < oran <= 100:
            raise ValueError("product_percent")
        yogunluk = Fraction(ondalik(request["product_density"]))
        if yogunluk <= 0:
            raise ValueError("product_density")
    sutunlar, satirlar = tablo_ac(request["table"])
    debi_adi, doz_adi = _cl_ad(request["flow_column"]), _cl_ad(request["dose_column"])
    if debi_adi == doz_adi:
        raise ValueError("ayni sutun iki kez")
    q_yer = sutun_yeri(sutunlar, debi_adi)
    d_yer = sutun_yeri(sutunlar, doz_adi)
    yeni_adlar = ["chlorine_kg_per_day"] + (["product_l_per_h"] if urun_var else [])
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        debi = _cl_negatif_degil(satir[q_yer])
        doz = _cl_negatif_degil(satir[d_yer])
        kg_gun = debi * carpan * doz / 1000
        sonuclar = [kg_gun]
        if urun_var:
            sonuclar.append(kg_gun / (oran / 100) / yogunluk / 24)
        yeni.append(satir + [_cl_yaz(deger, basamak) for deger in sonuclar])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
