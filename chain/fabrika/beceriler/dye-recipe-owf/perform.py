from fractions import Fraction as _DrKesir

_DR_ALANLAR = ("table", "fabric_kg", "liquor_ratio", "dose_column", "unit_column", "output_column", "decimals")
_DR_BIRIMLER = ("%", "g/L")


def _dr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _dr_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Decimal); başka biçim ValueError."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _dr_ad(deger["column"])
    if "constant" in deger:
        return "constant", ondalik(deger["constant"])
    raise ValueError("bilinmeyen kaynak alani")


def _dr_pozitif(d):
    if not d > 0:
        raise ValueError("> 0 degil")
    return _DrKesir(d)


def _dr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; 0 basamakta nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _DrKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def perform(request):
    _dr_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    cikis_adi = _dr_ad(request["output_column"])
    yeni_sutun(sutunlar, cikis_adi)
    doz_adi, birim_adi = _dr_ad(request["dose_column"]), _dr_ad(request["unit_column"])
    adlar = [doz_adi, birim_adi]
    doz_yer, birim_yer = sutun_yeri(sutunlar, doz_adi), sutun_yeri(sutunlar, birim_adi)
    kaynaklar = []  # (sütun yeri ya da None, sabit kesir ya da None)
    for alan in ("fabric_kg", "liquor_ratio"):
        tur, deger = _dr_kaynak(request[alan])
        if tur == "column":
            adlar.append(deger)
            kaynaklar.append((sutun_yeri(sutunlar, deger), None))
        else:
            kaynaklar.append((None, _dr_pozitif(deger)))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari farkli degil")

    yeni = []
    for satir in satirlar:
        agirlik, flotte = (_dr_pozitif(ondalik(satir[yer])) if yer is not None else sabit
                           for yer, sabit in kaynaklar)
        birim = satir[birim_yer]
        if birim not in _DR_BIRIMLER:
            raise ValueError("bilinmeyen birim")
        doz = _DrKesir(ondalik(satir[doz_yer]))
        if doz < 0 or (birim == "%" and doz > 100):
            raise ValueError("doz aralik disi")
        gram = agirlik * doz * 10 if birim == "%" else doz * agirlik * flotte
        yeni.append(satir + [_dr_yaz(gram, basamak)])
    return {"table": {"columns": sutunlar + [cikis_adi], "rows": yeni}}
