from fractions import Fraction as _YcKesir

_YC_ALANLAR = ("table", "value_column", "from_unit", "to_units", "decimals")
_YC_BIRIMLER = ("Ne", "Nm", "tex", "denier")
# K = 1000 × 453.59237 / (840 × 0.9144): 1 lb = 0.45359237 kg, 1 yd = 0.9144 m (NIST SP 811 Ek B, kesin)
_YC_K = _YcKesir(1000) * _YcKesir("453.59237") / (840 * _YcKesir("0.9144"))


def _yc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_YC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _yc_birim(deger):
    if not isinstance(deger, str) or deger not in _YC_BIRIMLER:
        raise ValueError("bilinmeyen birim")
    return deger


def _yc_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; 0 basamakta nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _YcKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def _yc_texe(deger, birim):
    if birim == "tex":
        return deger
    if birim == "denier":
        return deger / 9
    if birim == "Nm":
        return 1000 / deger
    return _YC_K / deger  # Ne


def _yc_texten(tex, birim):
    if birim == "tex":
        return tex
    if birim == "denier":
        return 9 * tex
    if birim == "Nm":
        return 1000 / tex
    return _YC_K / tex  # Ne


def perform(request):
    _yc_istek_denetle(request)
    kaynak = _yc_birim(request["from_unit"])
    hedefler = request["to_units"]
    if not isinstance(hedefler, list) or not hedefler:
        raise ValueError("to_units bos ya da liste degil")
    hedefler = [_yc_birim(h) for h in hedefler]
    if len(set(hedefler)) != len(hedefler) or kaynak in hedefler:
        raise ValueError("to_units tekrar ya da kaynak birim")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    deger_adi = request["value_column"]
    if not isinstance(deger_adi, str) or not deger_adi:
        raise ValueError("sutun adi")
    yer = sutun_yeri(sutunlar, deger_adi)
    for hedef in hedefler:
        yeni_sutun(sutunlar, hedef)

    yeni = []
    for satir in satirlar:
        d = ondalik(satir[yer])
        if not d > 0:
            raise ValueError("deger > 0 degil")
        tex = _yc_texe(_YcKesir(d), kaynak)
        yeni.append(satir + [_yc_yaz(_yc_texten(tex, h), basamak) for h in hedefler])
    return {"table": {"columns": sutunlar + hedefler, "rows": yeni}}
