from fractions import Fraction as _EBL_Kesir

_EBL_ZORUNLU = ("table", "length_column", "width_column", "quantity", "length_edges", "width_edges",
                "output_column", "decimals")
_EBL_SECIMLI = ("allowance_mm",)


def _ebl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_EBL_ZORUNLU) <= set(request) <= set(_EBL_ZORUNLU + _EBL_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ebl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ebl_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Fraction)."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _ebl_ad(deger["column"])
    if "constant" in deger:
        return "constant", _EBL_Kesir(ondalik(deger["constant"]))
    raise ValueError("bilinmeyen kaynak alani")


def _ebl_olcu(deger):
    if deger <= 0:
        raise ValueError("olcu pozitif degil")
    return deger


def _ebl_adet(deger):
    if deger.denominator != 1 or deger < 1:
        raise ValueError("adet tam sayi >= 1 degil")
    return deger


def _ebl_kenar(deger):
    if deger not in (0, 1, 2):
        raise ValueError("kenar sayisi 0, 1 ya da 2 degil")
    return deger


def _ebl_pay(deger):
    if deger < 0:
        raise ValueError("negatif ek pay")
    return deger


def _ebl_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; basamak 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _EBL_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _ebl_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    boy_adi, en_adi = _ebl_ad(request["length_column"]), _ebl_ad(request["width_column"])
    cikis_adi = _ebl_ad(request["output_column"])
    yeni_sutun(sutunlar, cikis_adi)

    adlar = [boy_adi, en_adi]
    kaynaklar = []  # (sütun adı ya da None, sabit ya da None, değer denetimi)
    alanlar = [("quantity", _ebl_adet), ("length_edges", _ebl_kenar), ("width_edges", _ebl_kenar)]
    if "allowance_mm" in request:
        alanlar.append(("allowance_mm", _ebl_pay))
    for alan, denetim in alanlar:
        tur, deger = _ebl_kaynak(request[alan])
        if tur == "column":
            adlar.append(deger)
            kaynaklar.append((deger, None, denetim))
        else:
            kaynaklar.append((None, denetim(deger), denetim))
    if "allowance_mm" not in request:
        kaynaklar.append((None, _EBL_Kesir(0), _ebl_pay))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    b_yer, e_yer = sutun_yeri(sutunlar, boy_adi), sutun_yeri(sutunlar, en_adi)
    kaynaklar = [(None if ad is None else sutun_yeri(sutunlar, ad), sabit, denetim)
                 for ad, sabit, denetim in kaynaklar]

    yeni = []
    for satir in satirlar:
        boy = _ebl_olcu(_EBL_Kesir(ondalik(satir[b_yer])))
        en = _ebl_olcu(_EBL_Kesir(ondalik(satir[e_yer])))
        adet, boy_kenar, en_kenar, pay = [denetim(_EBL_Kesir(ondalik(satir[yer]))) if yer is not None else sabit
                                          for yer, sabit, denetim in kaynaklar]
        parca = boy_kenar * (boy + pay) + en_kenar * (en + pay)
        yeni.append(satir + [_ebl_yaz(adet * parca / 1000, basamak)])
    return {"table": {"columns": sutunlar + [cikis_adi], "rows": yeni}}
