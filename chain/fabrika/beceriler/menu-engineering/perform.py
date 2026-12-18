from fractions import Fraction as _Fraction_me

_ME_ALANLAR = ("table", "quantity_column", "contribution_column", "popularity_factor", "decimals", "labels",
               "share_column", "total_contribution_column", "class_column")
_ME_ETIKETLER = ("star", "plowhorse", "puzzle", "dog")


def _me_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ME_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _me_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _me_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up); -0 yazılmaz."""
    olcek = 10 ** basamak
    mutlak = abs(deger) * olcek
    birim = (mutlak + _Fraction_me(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}" + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):  # 32 tam basamağı aşan değer
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _me_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    adet_adi, katki_adi = _me_ad(request["quantity_column"]), _me_ad(request["contribution_column"])
    if adet_adi == katki_adi:
        raise ValueError("ayni sutun")
    a_yer = sutun_yeri(sutunlar, adet_adi)
    k_yer = sutun_yeri(sutunlar, katki_adi)

    yeni_adlar = (_me_ad(request["share_column"]), _me_ad(request["total_contribution_column"]),
                  _me_ad(request["class_column"]))
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != 3:
        raise ValueError("yeni adlar ayni")

    k = _Fraction_me(ondalik(request["popularity_factor"]))
    if not 0 < k <= 1:
        raise ValueError("popularity_factor aralik disi")

    basamak = request["decimals"]
    if type(basamak) is not int or not 0 <= basamak <= 8:
        raise ValueError("decimals")

    etiketler = request["labels"]
    if not isinstance(etiketler, dict) or set(etiketler) != set(_ME_ETIKETLER):
        raise ValueError("labels alanlari")
    etiket = [etiketler[ad] for ad in _ME_ETIKETLER]
    if not all(isinstance(e, str) and e for e in etiket) or len(set(etiket)) != 4:
        raise ValueError("etiketler")
    yildiz, at, bulmaca, kopek = etiket

    degerler = []
    for satir in satirlar:
        adet = _Fraction_me(ondalik(satir[a_yer]))
        if adet.denominator != 1 or adet < 0:
            raise ValueError("adet")
        degerler.append((adet, _Fraction_me(ondalik(satir[k_yer]))))

    n = len(degerler)
    toplam_adet = sum((a for a, _ in degerler), _Fraction_me(0))
    toplam_katki = sum((a * c for a, c in degerler), _Fraction_me(0))
    if n and toplam_adet == 0:
        raise ValueError("toplam adet sifir")

    yeni = []
    for satir, (adet, katki) in zip(satirlar, degerler):
        populer = adet * n >= k * toplam_adet
        karli = katki * toplam_adet >= toplam_katki
        sinif = (yildiz if karli else at) if populer else (bulmaca if karli else kopek)
        yeni.append(list(satir) + [_me_yaz(100 * adet / toplam_adet, basamak), _me_yaz(adet * katki, basamak),
                                   sinif])
    return {"table": {"columns": list(sutunlar) + list(yeni_adlar), "rows": yeni}}
