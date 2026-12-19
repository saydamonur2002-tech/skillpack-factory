from fractions import Fraction as _TslKesir

_TSL_ALANLAR = ("table", "level_column", "calibration", "output_column", "decimals")


def _tsl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TSL_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tsl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tsl_negatif_olmayan(metin):
    """Ondalık metin → kesin kesir (≥ 0); desen dışı ya da negatif değer ValueError."""
    deger = _TslKesir(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def _tsl_cetvel(cetvel):
    """[[seviye, hacim], ...] → [(L, V), ...]; 2–2000 nokta, seviye kesin artan, hacim azalmayan, hepsi ≥ 0."""
    if not isinstance(cetvel, list) or not 2 <= len(cetvel) <= 2000:
        raise ValueError("cetvel boyu")
    noktalar = []
    for oge in cetvel:
        if not isinstance(oge, list) or len(oge) != 2:
            raise ValueError("cetvel ogesi")
        seviye, hacim = _tsl_negatif_olmayan(oge[0]), _tsl_negatif_olmayan(oge[1])
        if noktalar and (seviye <= noktalar[-1][0] or hacim < noktalar[-1][1]):
            raise ValueError("cetvel sirasi")
        noktalar.append((seviye, hacim))
    return noktalar


def _tsl_hacim(noktalar, seviye):
    """Parçalı doğrusal aradeğerleme, kesin; cetvel aralığı dışı ValueError (dışdeğerleme yok)."""
    if seviye < noktalar[0][0] or seviye > noktalar[-1][0]:
        raise ValueError("cetvel araligi disi")
    alt, ust = 0, len(noktalar) - 1  # ikili arama: noktalar[alt].L <= seviye <= noktalar[ust].L
    while ust - alt > 1:
        orta = (alt + ust) // 2
        if noktalar[orta][0] <= seviye:
            alt = orta
        else:
            ust = orta
    (l1, v1), (l2, v2) = noktalar[alt], noktalar[ust]
    if seviye == l1:
        return v1
    if seviye == l2:
        return v2
    return v1 + (seviye - l1) * (v2 - v1) / (l2 - l1)


def _tsl_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _TslKesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _tsl_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    noktalar = _tsl_cetvel(request["calibration"])
    sutunlar, satirlar = tablo_ac(request["table"])
    s_yer = sutun_yeri(sutunlar, _tsl_ad(request["level_column"]))
    cikti_adi = _tsl_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        hacim = _tsl_hacim(noktalar, _tsl_negatif_olmayan(satir[s_yer]))
        yeni.append(satir + [_tsl_yaz(hacim, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
