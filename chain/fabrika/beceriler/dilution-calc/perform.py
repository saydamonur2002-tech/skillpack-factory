from fractions import Fraction as _DC_Kesir


def _dc_istek_denetle(request, alanlar):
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


def _dc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


_DC_OLCEK = 10 ** 8


def _dc_yuvarla(deger):
    """Kesin değer (≥ 0) → 8 kesir basamağına tam yarıda sıfırdan uzağa; sonuç yine kesin Fraction."""
    return _DC_Kesir((deger * _DC_OLCEK + _DC_Kesir(1, 2)).__floor__(), _DC_OLCEK)


def _dc_kisa_yaz(deger):
    """En çok 8 kesir basamaklı kesin değer (≥ 0) → en kısa biçim; desene uymazsa ValueError."""
    birim = deger * _DC_OLCEK
    if birim.denominator != 1 or birim < 0:
        raise ValueError("aralik disi")
    tam, kesir = divmod(birim.numerator, _DC_OLCEK)
    metin = str(tam)
    kesir_metni = f"{kesir:08d}".rstrip("0")
    if kesir_metni:
        metin += "." + kesir_metni
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _dc_istek_denetle(request, ("table", "stock_concentration_column", "target_concentration_column",
                                "final_volume_column", "stock_volume_column", "diluent_volume_column"))
    girdi_adlari = [_dc_ad(request[alan]) for alan in ("stock_concentration_column", "target_concentration_column",
                                                       "final_volume_column")]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("ayni girdi sutunu")
    stok_adi, seyreltici_adi = _dc_ad(request["stock_volume_column"]), _dc_ad(request["diluent_volume_column"])
    if stok_adi == seyreltici_adi:
        raise ValueError("cikti adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    c1_yer, c2_yer, v2_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    yeni_sutun(sutunlar, stok_adi)
    yeni_sutun(sutunlar, seyreltici_adi)
    yeni = []
    for satir in satirlar:
        c1 = _DC_Kesir(ondalik(satir[c1_yer]))
        c2 = _DC_Kesir(ondalik(satir[c2_yer]))
        v2 = _DC_Kesir(ondalik(satir[v2_yer]))
        if c1 <= 0 or c2 <= 0 or v2 <= 0 or c2 > c1:
            raise ValueError("deger araligi")
        v1 = _dc_yuvarla(c2 * v2 / c1)
        yeni.append(satir + [_dc_kisa_yaz(v1), _dc_kisa_yaz(v2 - v1)])
    return {"table": {"columns": sutunlar + [stok_adi, seyreltici_adi], "rows": yeni}}
