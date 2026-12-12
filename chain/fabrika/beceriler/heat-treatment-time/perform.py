from fractions import Fraction as _HT_Kesir


def _ht_tablo_denetle(tablo):
    """Ortak tablo biçimi (şemanın da denetlediği koşullar); perform doğrudan çağrıldığında da ValueError versin."""
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    return tablo_ac(tablo)


def _ht_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ht_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("basamak")
    return deger


def _ht_sayi(metin):
    return _HT_Kesir(ondalik(metin))


def _ht_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım en çok 32 basamak."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _HT_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if len(str(tam)) > 32:
        raise ValueError("aralik disi")
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    return "-" + metin if deger < 0 and birim != 0 else metin


def perform(request):
    zorunlu = {"table", "thickness_column", "rate", "base", "minimum", "minutes_column", "decimals"}
    if not isinstance(request, dict) or not zorunlu <= set(request) <= zorunlu | {"hours"}:
        raise ValueError("istek alanlari")
    sutunlar, satirlar = _ht_tablo_denetle(request["table"])
    t_yer = sutun_yeri(sutunlar, _ht_ad(request["thickness_column"]))
    oran, taban, en_az = (_ht_sayi(request[alan]) for alan in ("rate", "base", "minimum"))
    if oran <= 0 or taban < 0 or en_az < 0:
        raise ValueError("parametre araligi")
    dk_adi = _ht_ad(request["minutes_column"])
    yeni_sutun(sutunlar, dk_adi)
    dk_basamak = _ht_basamak(request["decimals"])
    yeni_adlar = [dk_adi]
    saat_basamak = None
    if "hours" in request:
        saat = request["hours"]
        if not isinstance(saat, dict) or set(saat) != {"column", "decimals"}:
            raise ValueError("hours alanlari")
        saat_adi = _ht_ad(saat["column"])
        yeni_sutun(sutunlar, saat_adi)
        if saat_adi == dk_adi:
            raise ValueError("cikti adlari ayni")
        saat_basamak = _ht_basamak(saat["decimals"])
        yeni_adlar.append(saat_adi)

    yeni = []
    for satir in satirlar:
        t = _ht_sayi(satir[t_yer])
        if t <= 0:
            raise ValueError("kalinlik pozitif degil")
        sure = max(en_az, taban + oran * t)
        hucreler = [_ht_yaz(sure, dk_basamak)]
        if saat_basamak is not None:
            hucreler.append(_ht_yaz(sure / 60, saat_basamak))
        yeni.append(satir + hucreler)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
