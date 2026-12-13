from fractions import Fraction as _PCE_Kesir

_PCE_ZORUNLU = ("table", "speed_column", "curve", "decimals")
_PCE_SECIMLI = ("hours",)


def _pce_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_PCE_ZORUNLU) <= set(request) <= set(_PCE_ZORUNLU + _PCE_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pce_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pce_kesir(metin):
    return _PCE_Kesir(ondalik(metin))  # desen denetimi ondalik'te; -0 → 0


def _pce_egri(egri):
    """[(hız, güç), ...] kesin kesir; en az 2 nokta, hız ≥ 0 ve kesin artan, güç ≥ 0."""
    if not isinstance(egri, list) or len(egri) < 2:
        raise ValueError("egri en az iki nokta")
    noktalar = []
    for nokta in egri:
        if not isinstance(nokta, dict) or set(nokta) != {"speed", "power"}:
            raise ValueError("egri noktasi alanlari")
        hiz, guc = _pce_kesir(nokta["speed"]), _pce_kesir(nokta["power"])
        if hiz < 0 or guc < 0:
            raise ValueError("egri noktasi negatif")
        if noktalar and hiz <= noktalar[-1][0]:
            raise ValueError("egri hizlari kesin artan degil")
        noktalar.append((hiz, guc))
    return noktalar


def _pce_guc(noktalar, hiz):
    """Parçalı doğrusal aradeğerleme; eğri dışında (v < v1 ya da v > vk) 0, uç noktalar dahil."""
    if hiz < noktalar[0][0] or hiz > noktalar[-1][0]:
        return _PCE_Kesir(0)
    for (v1, p1), (v2, p2) in zip(noktalar, noktalar[1:]):
        if v1 <= hiz <= v2:
            return p1 + (p2 - p1) * (hiz - v1) / (v2 - v1)
    raise ValueError("bolut bulunamadi")  # erişilmez


def _pce_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, half_up; tam kısım 32 basamağı aşarsa ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _PCE_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if birim < 0 or tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def perform(request):
    _pce_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    noktalar = _pce_egri(request["curve"])
    sure = request.get("hours")
    sure_adi, sabit = None, None
    if "hours" in request:
        if not isinstance(sure, dict):
            raise ValueError("hours nesne degil")
        if set(sure) == {"column"}:
            sure_adi = _pce_ad(sure["column"])
        elif set(sure) == {"constant"}:
            sabit = _pce_kesir(sure["constant"])
            if sabit <= 0:
                raise ValueError("sure pozitif degil")
        else:
            raise ValueError("hours tam olarak bir alan icermeli")
    sutunlar, satirlar = tablo_ac(request["table"])
    hiz_adi = _pce_ad(request["speed_column"])
    if hiz_adi == sure_adi:
        raise ValueError("ayni sutun")
    h_yer = sutun_yeri(sutunlar, hiz_adi)
    s_yer = sutun_yeri(sutunlar, sure_adi) if sure_adi is not None else None
    yeni_adlar = ["power_kw"] + (["energy_kwh"] if "hours" in request else [])
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        hiz = _pce_kesir(satir[h_yer])
        if hiz < 0:
            raise ValueError("negatif hiz")
        guc = _pce_guc(noktalar, hiz)
        ek = [_pce_yaz(guc, basamak)]
        if "hours" in request:
            saat = _pce_kesir(satir[s_yer]) if s_yer is not None else sabit
            if saat <= 0:
                raise ValueError("sure pozitif degil")
            ek.append(_pce_yaz(guc * saat, basamak))
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
