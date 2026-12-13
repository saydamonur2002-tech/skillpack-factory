from fractions import Fraction as _SdKesir

_SD_ALANLAR = ("table", "height_column", "riser_count_column", "tread_column", "blondel_min", "blondel_max")
_SD_YENI_ADLAR = ("riser_height", "blondel_value", "blondel_ok")


def _sd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SD_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sd_pozitif(metin):
    deger = _SdKesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _sd_yaz(deger):
    """Kesin değer (> 0) → 2 kesir basamağı, tam yarıda sıfırdan uzağa (half_up); her zaman 2 basamak."""
    birim = (deger * 100 + _SdKesir(1, 2)).__floor__()
    metin = f"{birim // 100}.{birim % 100:02d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")  # 32 tam basamak sınırı
    return metin


def perform(request):
    _sd_istek_denetle(request)
    alt = _sd_pozitif(request["blondel_min"])
    ust = _sd_pozitif(request["blondel_max"])
    if alt > ust:
        raise ValueError("blondel_min blondel_max'tan buyuk")
    h_adi = _sd_ad(request["height_column"])
    n_adi = _sd_ad(request["riser_count_column"])
    g_adi = _sd_ad(request["tread_column"])
    if len({h_adi, n_adi, g_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _SD_YENI_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    h_yer, n_yer, g_yer = sutun_yeri(sutunlar, h_adi), sutun_yeri(sutunlar, n_adi), sutun_yeri(sutunlar, g_adi)

    yeni = []
    for satir in satirlar:
        yukseklik = _sd_pozitif(satir[h_yer])
        sayi = _sd_pozitif(satir[n_yer])  # ≥ 1 ve tam sayı değerli olmalı
        if sayi.denominator != 1:
            raise ValueError("riht sayisi tam degil")
        genislik = _sd_pozitif(satir[g_yer])
        riht = yukseklik / sayi
        blondel = 2 * riht + genislik  # kesin r'den
        uygun = "true" if alt <= blondel <= ust else "false"
        yeni.append(satir + [_sd_yaz(riht), _sd_yaz(blondel), uygun])
    return {"table": {"columns": sutunlar + list(_SD_YENI_ADLAR), "rows": yeni}}
