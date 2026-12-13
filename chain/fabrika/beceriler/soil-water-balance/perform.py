from fractions import Fraction as _swb_Kesir

_SWB_ALANLAR = ("table", "etc_column", "rain_column", "irrigation_column", "taw", "depletion_fraction",
                "initial_depletion", "decimals")
_SWB_YENI = ("depletion", "deep_percolation", "irrigate", "suggested_irrigation")


def _swb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SWB_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _swb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _swb_kesir(metin):
    """Ondalık metin (desen denetimli) → kesin kesir; JSON sayısı ya da başka tür ValueError."""
    if not isinstance(metin, str):
        raise ValueError("ondalik metin degil")
    ondalik(metin)
    return _swb_Kesir(metin)


def _swb_yaz(deger, basamak):
    """Negatif olmayan kesin kesir → half_up ile tam `basamak` kesir basamaklı metin; tam kısım ≤ 32 basamak."""
    if deger < 0:
        raise ValueError("negatif cikti")
    olcek = 10 ** basamak
    kaydir = deger * olcek + _swb_Kesir(1, 2)  # deger ≥ 0: tam yarıda sıfırdan uzağa
    tam = kaydir.numerator // kaydir.denominator
    if tam >= 10 ** 32 * olcek:
        raise ValueError("32 tam basamak asildi")
    if basamak == 0:
        return str(tam)
    bas, kalan = divmod(tam, olcek)
    return str(bas) + "." + str(kalan).rjust(basamak, "0")


def perform(request):
    _swb_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_swb_ad(request[a]) for a in ("etc_column", "rain_column", "irrigation_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun iki parametrede")
    e_yer, r_yer, i_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    for ad in _SWB_YENI:
        yeni_sutun(sutunlar, ad)

    taw = _swb_kesir(request["taw"])
    p = _swb_kesir(request["depletion_fraction"])
    dr0 = _swb_kesir(request["initial_depletion"])
    if not taw > 0:
        raise ValueError("taw sifir ya da negatif")
    if not 0 < p <= 1:
        raise ValueError("p aralik disi")
    if not 0 <= dr0 <= taw:
        raise ValueError("baslangic tukenmesi aralik disi")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    raw = p * taw

    # Önce bütün hücreler doğrulanır: kurala uymayan tek hücre bütün girdiyi geçersiz kılar.
    degerler = []
    for satir in satirlar:
        uclu = tuple(_swb_kesir(satir[yer]) for yer in (e_yer, r_yer, i_yer))
        if any(d < 0 for d in uclu):
            raise ValueError("negatif girdi")
        degerler.append(uclu)

    onceki = dr0
    yeni = []
    for satir, (etc, yagis, sulama) in zip(satirlar, degerler):
        w = onceki - yagis - sulama + etc
        if w <= 0:
            tukenme = _swb_Kesir(0)
        elif w <= taw:
            tukenme = w
        else:
            tukenme = taw
        sizma = -w if w < 0 else _swb_Kesir(0)
        sula = tukenme >= raw
        oneri = tukenme if sula else _swb_Kesir(0)
        yeni.append(satir + [_swb_yaz(tukenme, basamak), _swb_yaz(sizma, basamak),
                             "evet" if sula else "hayir", _swb_yaz(oneri, basamak)])
        onceki = tukenme
    return {"table": {"columns": sutunlar + list(_SWB_YENI), "rows": yeni}}
