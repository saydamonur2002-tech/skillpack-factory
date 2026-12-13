from fractions import Fraction

_BDC_PI = Fraction("3.14159265358979323846264338327950288419716939937510")
_BDC_CIKTI = ("linear_charge_kg_m", "hole_charge_kg", "specific_charge_kg_m3")
_BDC_ALANLAR = ("diameter", "hole_length", "stemming", "density", "burden", "spacing", "bench_height")
_BDC_SIFIR_OLUR = ("stemming",)  # T ≥ 0; ötekiler > 0


def _bdc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(("table", "decimals") + _BDC_ALANLAR):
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
        raise ValueError("gecersiz decimals")


def _bdc_aralik(alan, deger):
    if deger < 0 or (deger == 0 and alan not in _BDC_SIFIR_OLUR):
        raise ValueError("aralik disi: " + alan)
    return deger


def _bdc_kaynak(sutunlar, alan, kaynak):
    """(sütun yeri, None) ya da (None, sabit Fraction); kaynak tam olarak bir anahtar içerir."""
    if not isinstance(kaynak, dict) or len(kaynak) != 1:
        raise ValueError("kaynak tek anahtarli olmali")
    if "column" in kaynak:
        ad = kaynak["column"]
        if not isinstance(ad, str) or not ad:
            raise ValueError("sutun adi")
        return sutun_yeri(sutunlar, ad), None
    if "constant" in kaynak:
        return None, _bdc_aralik(alan, Fraction(ondalik(kaynak["constant"])))
    raise ValueError("bilinmeyen kaynak anahtari")


def _bdc_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim else ""
    tam, kesir = divmod(birim, olcek)
    metin = isaret + str(tam) + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _bdc_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _BDC_CIKTI:  # satır olmasa da denetlenir
        yeni_sutun(sutunlar, ad)
    kaynaklar = {alan: _bdc_kaynak(sutunlar, alan, request[alan]) for alan in _BDC_ALANLAR}

    yeni = []
    for satir in satirlar:
        d = {}
        for alan in _BDC_ALANLAR:
            yer, sabit = kaynaklar[alan]
            d[alan] = sabit if yer is None else _bdc_aralik(alan, Fraction(ondalik(satir[yer])))
        if d["stemming"] >= d["hole_length"]:
            raise ValueError("sikilama delik boyundan kisa olmali")
        dogrusal = _BDC_PI * d["diameter"] ** 2 * d["density"] / 4000
        delik = dogrusal * (d["hole_length"] - d["stemming"])
        ozgul = delik / (d["burden"] * d["spacing"] * d["bench_height"])
        yeni.append(satir + [_bdc_yaz(dogrusal, basamak), _bdc_yaz(delik, basamak), _bdc_yaz(ozgul, basamak)])
    return {"table": {"columns": sutunlar + list(_BDC_CIKTI), "rows": yeni}}
