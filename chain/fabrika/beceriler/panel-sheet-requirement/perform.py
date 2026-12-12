from fractions import Fraction as _PSR_Kesir

_PSR_ALANLAR = ("table", "area_column", "area_unit", "sheet_length_mm", "sheet_width_mm", "waste_percent",
                "output_column")
_PSR_KATSAYI = {"m2": 1000000, "mm2": 1}


def _psr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PSR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _psr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _psr_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Fraction)."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _psr_ad(deger["column"])
    if "constant" in deger:
        return "constant", _PSR_Kesir(ondalik(deger["constant"]))
    raise ValueError("bilinmeyen kaynak alani")


def _psr_alan(deger):
    if deger < 0:
        raise ValueError("negatif alan")
    return deger


def _psr_olcu(deger):
    if deger <= 0:
        raise ValueError("levha olcusu pozitif degil")
    return deger


def _psr_fire(deger):
    if not 0 <= deger <= 100:
        raise ValueError("fire 0-100 disi")
    return deger


def perform(request):
    _psr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    birim = request["area_unit"]
    if not isinstance(birim, str) or birim not in _PSR_KATSAYI:
        raise ValueError("bilinmeyen alan birimi")
    k = _PSR_KATSAYI[birim]
    alan_adi = _psr_ad(request["area_column"])
    cikis_adi = _psr_ad(request["output_column"])
    yeni_sutun(sutunlar, cikis_adi)

    adlar = [alan_adi]
    kaynaklar = []  # (sütun yeri ya da None, sabit ya da None, değer denetimi)
    for alan, denetim in (("sheet_length_mm", _psr_olcu), ("sheet_width_mm", _psr_olcu),
                          ("waste_percent", _psr_fire)):
        tur, deger = _psr_kaynak(request[alan])
        if tur == "column":
            adlar.append(deger)
            kaynaklar.append((deger, None, denetim))
        else:
            kaynaklar.append((None, denetim(deger), denetim))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    a_yer = sutun_yeri(sutunlar, alan_adi)
    kaynaklar = [(None if ad is None else sutun_yeri(sutunlar, ad), sabit, denetim)
                 for ad, sabit, denetim in kaynaklar]

    yeni = []
    for satir in satirlar:
        alan = _psr_alan(_PSR_Kesir(ondalik(satir[a_yer])))
        boy, en, fire = [denetim(_PSR_Kesir(ondalik(satir[yer]))) if yer is not None else sabit
                         for yer, sabit, denetim in kaynaklar]
        x = alan * k * (100 + fire) / (100 * boy * en)
        levha = -((-x).__floor__())  # tavan
        if levha >= 10 ** 32:
            raise ValueError("aralik disi")
        yeni.append(satir + [str(levha)])
    return {"table": {"columns": sutunlar + [cikis_adi], "rows": yeni}}
