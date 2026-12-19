from fractions import Fraction as _DD_Kesir

_DD_ZORUNLU = ("table", "temperature", "heating_base", "decimals")
_DD_SECIMLI = ("cooling_base",)


def _dd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_DD_ZORUNLU) <= set(request) <= set(_DD_ZORUNLU + _DD_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _dd_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("eksi sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _DD_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if len(str(tam)) > 32 or not ONDALIK_DESENI.fullmatch(metin):  # tam kısım ≥ 10^32 → geçersiz
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _dd_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    sicaklik = request["temperature"]
    if not isinstance(sicaklik, dict):
        raise ValueError("temperature nesne degil")
    if set(sicaklik) == {"mean_column"}:
        ort_yer = sutun_yeri(sutunlar, _dd_ad(sicaklik["mean_column"]))
        min_yer = max_yer = None
    elif set(sicaklik) == {"min_column", "max_column"}:
        min_adi, max_adi = _dd_ad(sicaklik["min_column"]), _dd_ad(sicaklik["max_column"])
        if min_adi == max_adi:
            raise ValueError("ayni sutun iki parametrede")
        ort_yer = None
        min_yer, max_yer = sutun_yeri(sutunlar, min_adi), sutun_yeri(sutunlar, max_adi)
    else:
        raise ValueError("temperature bicimi")

    isitma = _DD_Kesir(ondalik(request["heating_base"]))
    sogutma = _DD_Kesir(ondalik(request["cooling_base"])) if "cooling_base" in request else None

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    yeni_adlar = ["hdd"] if sogutma is None else ["hdd", "cdd"]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        if ort_yer is not None:
            ort = _DD_Kesir(ondalik(satir[ort_yer]))
        else:
            en_dusuk, en_yuksek = _DD_Kesir(ondalik(satir[min_yer])), _DD_Kesir(ondalik(satir[max_yer]))
            if en_dusuk > en_yuksek:
                raise ValueError("t_min t_max'tan buyuk")
            ort = (en_dusuk + en_yuksek) / 2
        ekler = [_dd_yaz(max(_DD_Kesir(0), isitma - ort), basamak)]
        if sogutma is not None:
            ekler.append(_dd_yaz(max(_DD_Kesir(0), ort - sogutma), basamak))
        yeni.append(satir + ekler)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
