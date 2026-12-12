from fractions import Fraction as _CBS_Kesir

_CBS_ZORUNLU = ("table", "length_column", "width_column", "height_column", "glue_flap", "length_allowance",
                "width_allowance", "height_allowance", "decimals")
_CBS_SECIMLI = ("quantity_column",)
_CBS_CIKISLAR = ("blank_length", "blank_width", "area_m2")
_CBS_KESIR_OLCEGI = 10 ** 8


def _cbs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_CBS_ZORUNLU) <= set(request) <= set(_CBS_ZORUNLU + _CBS_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cbs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cbs_pozitif(deger):
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _cbs_kisa_yaz(deger):
    """Kesin değer (≥ 0, en çok 8 kesir basamağı) → en kısa ondalık metin; 32 tam basamağı aşarsa ValueError."""
    birim = deger * _CBS_KESIR_OLCEGI
    if birim.denominator != 1 or deger < 0:
        raise ValueError("kesir basamagi")
    tam, kesir = divmod(int(birim), _CBS_KESIR_OLCEGI)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    if kesir == 0:
        return str(tam)
    return f"{tam}.{kesir:08d}".rstrip("0")


def _cbs_yuvarla_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; basamak 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CBS_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _cbs_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    G, aL, aW, aH = [_CBS_Kesir(ondalik(request[alan]))
                     for alan in ("glue_flap", "length_allowance", "width_allowance", "height_allowance")]
    if min(G, aL, aW, aH) < 0:
        raise ValueError("negatif sabit")
    for ad in _CBS_CIKISLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    adet_var = "quantity_column" in request
    adlar = [_cbs_ad(request[alan]) for alan in ("length_column", "width_column", "height_column")]
    if adet_var:
        adlar.append(_cbs_ad(request["quantity_column"]))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]

    yeni = []
    for satir in satirlar:
        L, W, H = [_cbs_pozitif(_CBS_Kesir(ondalik(satir[yer]))) for yer in yerler[:3]]
        if W > L:
            raise ValueError("genislik uzunluktan buyuk")
        if adet_var:
            Q = _CBS_Kesir(ondalik(satir[yerler[3]]))
            if Q.denominator != 1 or Q < 1:
                raise ValueError("adet tam sayi >= 1 degil")
        else:
            Q = _CBS_Kesir(1)
        uzunluk = 2 * (L + aL) + 2 * (W + aW) + G
        genislik = (H + aH) + 2 * ((W + aW) / 2)
        alan = uzunluk * genislik * Q / 10 ** 6
        yeni.append(satir + [_cbs_kisa_yaz(uzunluk), _cbs_kisa_yaz(genislik), _cbs_yuvarla_yaz(alan, basamak)])
    return {"table": {"columns": sutunlar + list(_CBS_CIKISLAR), "rows": yeni}}
