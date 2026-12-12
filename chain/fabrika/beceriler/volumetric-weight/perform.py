from fractions import Fraction as _VW_Kesir

_VW_ZORUNLU = ("table", "length_column", "width_column", "height_column", "quantity", "divisor", "decimals")
_VW_SECIMLI = ("actual_weight_column",)
_VW_HACIMSEL, _VW_FATURALANAN = "volumetric_kg", "chargeable_kg"


def _vw_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_VW_ZORUNLU) <= set(request) <= set(_VW_ZORUNLU + _VW_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _vw_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _vw_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Fraction)."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _vw_ad(deger["column"])
    if "constant" in deger:
        return "constant", _VW_Kesir(ondalik(deger["constant"]))
    raise ValueError("bilinmeyen kaynak alani")


def _vw_pozitif(deger):
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _vw_adet(deger):
    if deger.denominator != 1 or deger < 1:
        raise ValueError("adet tam sayi >= 1 degil")
    return deger


def _vw_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; basamak 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _VW_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _vw_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    gercek_var = "actual_weight_column" in request
    cikislar = [_VW_HACIMSEL, _VW_FATURALANAN] if gercek_var else [_VW_HACIMSEL]
    for ad in cikislar:
        yeni_sutun(sutunlar, ad)

    olcu_adlari = [_vw_ad(request[alan]) for alan in ("length_column", "width_column", "height_column")]
    adlar = list(olcu_adlari)
    gercek_adi = _vw_ad(request["actual_weight_column"]) if gercek_var else None
    if gercek_var:
        adlar.append(gercek_adi)
    kaynaklar = []  # (sütun adı ya da None, sabit ya da None, değer denetimi)
    for alan, denetim in (("quantity", _vw_adet), ("divisor", _vw_pozitif)):
        tur, deger = _vw_kaynak(request[alan])
        if tur == "column":
            adlar.append(deger)
            kaynaklar.append((deger, None, denetim))
        else:
            kaynaklar.append((None, denetim(deger), denetim))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    olcu_yerleri = [sutun_yeri(sutunlar, ad) for ad in olcu_adlari]
    g_yer = sutun_yeri(sutunlar, gercek_adi) if gercek_var else None
    kaynaklar = [(None if ad is None else sutun_yeri(sutunlar, ad), sabit, denetim)
                 for ad, sabit, denetim in kaynaklar]

    yeni = []
    for satir in satirlar:
        boy, en, yuk = [_vw_pozitif(_VW_Kesir(ondalik(satir[yer]))) for yer in olcu_yerleri]
        adet, bolen = [denetim(_VW_Kesir(ondalik(satir[yer]))) if yer is not None else sabit
                       for yer, sabit, denetim in kaynaklar]
        hacimsel = adet * boy * en * yuk / bolen
        ek = [_vw_yaz(hacimsel, basamak)]
        if gercek_var:
            gercek = adet * _vw_pozitif(_VW_Kesir(ondalik(satir[g_yer])))
            ek.append(_vw_yaz(max(hacimsel, gercek), basamak))
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + cikislar, "rows": yeni}}
