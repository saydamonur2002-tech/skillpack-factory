from fractions import Fraction as _EvKesir

_EV_ALANLAR = ("table", "pv_column", "ev_column", "ac_column", "bac", "amount_decimals", "index_decimals")
_EV_CIKIS_ADLARI = ("cv", "sv", "cpi", "spi", "eac", "vac")


def _ev_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_EV_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ev_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ev_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz basamak")
    return deger


def _ev_negatifsiz(metin):
    """Ondalık metin → kesin kesir; negatifse ValueError (`-0` sıfırdır)."""
    deger = _EvKesir(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def _ev_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up), tek yuvarlama;
    her zaman tam o kadar kesir basamağı, -0 yazılmaz, 32 tam basamağı aşan sonuç ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _EvKesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}" + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ev_istek_denetle(request)
    tutar_b = _ev_basamak(request["amount_decimals"])
    indeks_b = _ev_basamak(request["index_decimals"])
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _EV_CIKIS_ADLARI:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    adlar = [_ev_ad(request["pv_column"]), _ev_ad(request["ev_column"]), _ev_ad(request["ac_column"])]

    kaynak = request["bac"]
    bac_yer, bac_sabit = None, None
    if not isinstance(kaynak, dict):
        raise ValueError("bac nesne degil")
    if set(kaynak) == {"column"}:
        adlar.append(_ev_ad(kaynak["column"]))
        bac_yer = sutun_yeri(sutunlar, kaynak["column"])
    elif set(kaynak) == {"constant"}:
        bac_sabit = _EvKesir(ondalik(kaynak["constant"]))
        if bac_sabit <= 0:
            raise ValueError("bac pozitif degil")
    else:
        raise ValueError("bac tam olarak bir alan icermeli")
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok alanda")
    pv_yer, ev_yer, ac_yer = (sutun_yeri(sutunlar, ad) for ad in adlar[:3])

    yeni = []
    for satir in satirlar:
        pv = _ev_negatifsiz(satir[pv_yer])
        ev = _ev_negatifsiz(satir[ev_yer])
        ac = _ev_negatifsiz(satir[ac_yer])
        if bac_yer is not None:
            bac = _EvKesir(ondalik(satir[bac_yer]))
            if bac <= 0:
                raise ValueError("bac pozitif degil")
        else:
            bac = bac_sabit
        cv = _ev_yaz(ev - ac, tutar_b)
        sv = _ev_yaz(ev - pv, tutar_b)
        cpi = _ev_yaz(ev / ac, indeks_b) if ac != 0 else ""
        spi = _ev_yaz(ev / pv, indeks_b) if pv != 0 else ""
        if ac != 0 and ev != 0:
            eac_kesin = bac * ac / ev  # = BAC / CPI, CPI yuvarlanmamış
            eac = _ev_yaz(eac_kesin, tutar_b)
            vac = _ev_yaz(bac - eac_kesin, tutar_b)
        else:
            eac, vac = "", ""
        yeni.append(satir + [cv, sv, cpi, spi, eac, vac])
    return {"table": {"columns": sutunlar + list(_EV_CIKIS_ADLARI), "rows": yeni}}
