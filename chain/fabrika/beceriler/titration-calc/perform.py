from fractions import Fraction as _TIT_Kesir

_TIT_ALANLAR = ("table", "titrant_volume_column", "titrant_concentration", "sample_volume",
                "analyte_coefficient", "titrant_coefficient", "output_column", "decimals")
# rol → değer kuralı: "sifir_veya_pozitif" V ≥ 0, "pozitif" > 0, "tam_katsayi" tam sayı değerli ve ≥ 1
_TIT_ROLLER = (("titrant_concentration", "pozitif"), ("sample_volume", "pozitif"),
               ("analyte_coefficient", "tam_katsayi"), ("titrant_coefficient", "tam_katsayi"))


def _tit_istek_denetle(request, alanlar):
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


def _tit_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tit_deger(metin, kural):
    """Ondalık metin → kesin Fraction; rolün değer kuralı burada denetlenir."""
    deger = _TIT_Kesir(ondalik(metin))
    if kural == "sifir_veya_pozitif":
        gecerli = deger >= 0
    elif kural == "pozitif":
        gecerli = deger > 0
    else:
        gecerli = deger.denominator == 1 and deger >= 1
    if not gecerli:
        raise ValueError("deger kurali")
    return deger


def _tit_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _TIT_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _tit_istek_denetle(request, _TIT_ALANLAR)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    vt_adi = _tit_ad(request["titrant_volume_column"])
    kaynaklar = [(sutun_yeri(sutunlar, vt_adi), None, "sifir_veya_pozitif")]  # (sütun yeri | None, sabit, kural)
    adlar = [vt_adi]
    for rol, kural in _TIT_ROLLER:
        secim = request[rol]
        if not isinstance(secim, dict) or len(secim) != 1:
            raise ValueError("tam olarak bir alan")
        if set(secim) == {"column"}:
            ad = _tit_ad(secim["column"])
            adlar.append(ad)
            kaynaklar.append((sutun_yeri(sutunlar, ad), None, kural))
        elif set(secim) == {"constant"}:
            kaynaklar.append((None, _tit_deger(secim["constant"], kural), kural))
        else:
            raise ValueError("column ya da constant")
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki rolde")
    cikti_adi = _tit_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        vt, ct, vs, a, b = (_tit_deger(satir[yer], kural) if yer is not None else sabit
                            for yer, sabit, kural in kaynaklar)
        c_analit = ct * vt * a / (b * vs)
        yeni.append(satir + [_tit_yaz(c_analit, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
