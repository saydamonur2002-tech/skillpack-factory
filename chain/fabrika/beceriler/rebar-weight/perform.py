from fractions import Fraction as _rw_Kesir

_RW_ALANLAR = ("table", "diameter", "length", "count", "density", "decimals")
_RW_KAYNAKLAR = ("diameter", "length", "count", "density")
_RW_CIKTI = "weight_kg"
_RW_PI = _rw_Kesir("3.14159265358979323846264338327950288419716939937510")
_RW_BOLEN = 4000000


def _rw_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_RW_ALANLAR):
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


def _rw_aralik(alan, deger):
    """Satır başına aralık: d, L, ρ > 0; n tam sayı değerli ve ≥ 1."""
    if alan == "count":
        if deger < 1 or deger.denominator != 1:
            raise ValueError("adet tam sayi ve >= 1 olmali")
    elif deger <= 0:
        raise ValueError("deger pozitif olmali")
    return deger


def _rw_kaynak(sutunlar, alan, kaynak):
    """(sütun yeri, None) ya da (None, sabit Fraction); kaynak nesnesi tam olarak bir anahtar taşır."""
    if not isinstance(kaynak, dict) or len(kaynak) != 1:
        raise ValueError("kaynak tek anahtarli nesne olmali")
    if "column" in kaynak:
        ad = kaynak["column"]
        if not isinstance(ad, str) or not ad:
            raise ValueError("sutun adi")
        return sutun_yeri(sutunlar, ad), None
    if "constant" in kaynak:
        return None, _rw_aralik(alan, _rw_Kesir(ondalik(kaynak["constant"])))
    raise ValueError("bilinmeyen kaynak anahtari")


def _rw_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _rw_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _rw_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    yeni_sutun(sutunlar, _RW_CIKTI)
    kaynaklar = [(alan,) + _rw_kaynak(sutunlar, alan, request[alan]) for alan in _RW_KAYNAKLAR]

    yeni = []
    for satir in satirlar:
        d, boy, adet, yogunluk = (
            sabit if yer is None else _rw_aralik(alan, _rw_Kesir(ondalik(satir[yer])))
            for alan, yer, sabit in kaynaklar)
        agirlik = _RW_PI * d * d * boy * adet * yogunluk / _RW_BOLEN  # kesin; ara değer yuvarlanmaz
        yeni.append(satir + [_rw_yaz(agirlik, basamak)])
    return {"table": {"columns": sutunlar + [_RW_CIKTI], "rows": yeni}}
