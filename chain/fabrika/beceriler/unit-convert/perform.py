from fractions import Fraction as _Fraction_uc

_UC_ALANLAR = ("table", "value_column", "source_unit", "target_unit", "units", "output_column", "decimals")


def _uc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_UC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _uc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _uc_birim(birimler, ad):
    """Birim adı → çarpan; birebir, harf duyarlı, kırpmasız eşleşme."""
    if not isinstance(ad, str) or ad not in birimler:
        raise ValueError("bilinmeyen birim")
    return birimler[ad]


def _uc_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; sıfıra yuvarlanan negatif işaretsiz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _Fraction_uc(1, 2)).__floor__()
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if deger < 0 and birim != 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _uc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    birim_nesnesi = request["units"]
    if not isinstance(birim_nesnesi, dict) or not birim_nesnesi:
        raise ValueError("birim tablosu")
    birimler = {}
    for ad, carpan in birim_nesnesi.items():
        if not isinstance(ad, str) or not ad or ad.isspace():
            raise ValueError("birim adi")
        deger = _Fraction_uc(ondalik(carpan))
        if deger <= 0:
            raise ValueError("carpan > 0 degil")
        birimler[ad] = deger
    hedef = _uc_birim(birimler, request["target_unit"])

    deger_adi = _uc_ad(request["value_column"])
    d_yer = sutun_yeri(sutunlar, deger_adi)
    kaynak = request["source_unit"]
    if not isinstance(kaynak, dict):
        raise ValueError("kaynak birim")
    if set(kaynak) == {"column"}:
        kaynak_adi = _uc_ad(kaynak["column"])
        if kaynak_adi == deger_adi:
            raise ValueError("ayni sutun")
        k_yer, sabit = sutun_yeri(sutunlar, kaynak_adi), None
    elif set(kaynak) == {"constant"}:
        k_yer, sabit = None, _uc_birim(birimler, kaynak["constant"])
    else:
        raise ValueError("kaynak birim tam olarak bir alan icermeli")

    cikti_adi = _uc_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    yeni = []
    for satir in satirlar:
        deger = _Fraction_uc(ondalik(satir[d_yer]))
        carpan = _uc_birim(birimler, satir[k_yer]) if k_yer is not None else sabit
        yeni.append(satir + [_uc_yaz(deger * carpan / hedef, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
