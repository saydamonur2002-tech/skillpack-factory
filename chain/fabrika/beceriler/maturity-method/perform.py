from fractions import Fraction as _MmKesir

_MM_ALANLAR = ("table", "specimen_column", "time_column", "temperature_column", "datum_temperature", "decimals")
_MM_SONUC_ADI = "maturity"


def _mm_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MM_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _mm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mm_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _MmKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa (≥ 10^32)
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mm_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    numune_adi = _mm_ad(request["specimen_column"])
    zaman_adi = _mm_ad(request["time_column"])
    sicaklik_adi = _mm_ad(request["temperature_column"])
    if len({numune_adi, zaman_adi, sicaklik_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    n_yer = sutun_yeri(sutunlar, numune_adi)
    z_yer = sutun_yeri(sutunlar, zaman_adi)
    s_yer = sutun_yeri(sutunlar, sicaklik_adi)
    yeni_sutun(sutunlar, _MM_SONUC_ADI)
    datum = _MmKesir(ondalik(request["datum_temperature"]))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    numuneler = {}  # numune → [son zaman, son sıcaklık, kümülatif olgunluk]
    yeni = []
    for satir in satirlar:
        numune = satir[n_yer]
        if numune == "":
            raise ValueError("bos numune")
        zaman = _MmKesir(ondalik(satir[z_yer]))
        sicaklik = _MmKesir(ondalik(satir[s_yer]))
        durum = numuneler.get(numune)
        if durum is None:
            durum = numuneler[numune] = [zaman, sicaklik, _MmKesir(0)]
        else:
            if zaman <= durum[0]:
                raise ValueError("zaman kesin artan degil")
            ortalama = (durum[1] + sicaklik) / 2
            if ortalama > datum:
                durum[2] += (ortalama - datum) * (zaman - durum[0])
            durum[0], durum[1] = zaman, sicaklik
        yeni.append(satir + [_mm_yaz(durum[2], basamak)])
    return {"table": {"columns": sutunlar + [_MM_SONUC_ADI], "rows": yeni}}
