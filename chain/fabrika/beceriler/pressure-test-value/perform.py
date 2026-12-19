from fractions import Fraction as _PtKesir

_PT_ALANLAR = ("table", "design_pressure_column", "test_stress_column", "design_stress_column", "k1", "k2",
               "decimals")
_PT_YENI_ADLAR = ("test_pressure", "governing")


def _pt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PT_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pt_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pt_katsayi(metin):
    """Ondalık metin, ≥ 0 (`-0` sıfırdır); JSON sayısı ondalik() içinde reddedilir."""
    deger = _PtKesir(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif katsayi")
    return deger


def _pt_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, half_up; tam kısım 32 basamağı aşarsa ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _PtKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _pt_istek_denetle(request)
    k1, k2 = _pt_katsayi(request["k1"]), _pt_katsayi(request["k2"])
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _PT_YENI_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    adlar = [_pt_ad(request[alan]) for alan in ("design_pressure_column", "test_stress_column",
                                                "design_stress_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun birden cok rolde")
    pd_yer, st_yer, sd_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    yeni = []
    for satir in satirlar:
        pd = _PtKesir(ondalik(satir[pd_yer]))
        st = _PtKesir(ondalik(satir[st_yer]))
        sd = _PtKesir(ondalik(satir[sd_yer]))
        if pd < 0:
            raise ValueError("negatif tasarim basinci")
        if st <= 0 or sd <= 0:
            raise ValueError("gerilme pozitif degil")
        oran = k1 * pd * st / sd
        taban = k2 * pd
        if oran > taban:
            yeni.append(satir + [_pt_yaz(oran, basamak), "oran"])
        else:
            yeni.append(satir + [_pt_yaz(taban, basamak), "taban"])
    return {"table": {"columns": sutunlar + list(_PT_YENI_ADLAR), "rows": yeni}}
