from fractions import Fraction as _MmKesir

_MM_SABIT_ADLAR = ("mtbf", "mttr", "availability")


def _mm_istek_denetle(request, alanlar):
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


def _mm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mm_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz basamak")
    return deger


def _mm_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); her zaman o kadar basamak."""
    olcek = 10 ** basamak
    mutlak = abs(deger)
    birim = (mutlak * olcek + _MmKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if deger < 0 and birim != 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa (yuvarlamayla 10^32 dahil)
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mm_istek_denetle(request, ("table", "uptime_column", "failures_column", "repair_column", "decimals",
                                "availability_decimals"))
    basamak = _mm_basamak(request["decimals"])
    oran_basamak = _mm_basamak(request["availability_decimals"])
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = (_mm_ad(request["uptime_column"]), _mm_ad(request["failures_column"]), _mm_ad(request["repair_column"]))
    if len(set(adlar)) != 3:
        raise ValueError("sutun adlari ayni")
    u_yer, n_yer, r_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    for sabit in _MM_SABIT_ADLAR:
        yeni_sutun(sutunlar, sabit)

    yeni = []
    for satir in satirlar:
        u = _MmKesir(ondalik(satir[u_yer]))
        n = _MmKesir(ondalik(satir[n_yer]))
        r = _MmKesir(ondalik(satir[r_yer]))
        if u <= 0:
            raise ValueError("calisma suresi pozitif degil")
        if n < 0 or n.denominator != 1:
            raise ValueError("ariza sayisi negatif olmayan tam sayi degil")
        if r < 0:
            raise ValueError("onarim suresi negatif")
        if n == 0:
            if r != 0:
                raise ValueError("arizasiz onarim suresi")
            yeni.append(satir + ["", "", ""])
            continue
        mtbf, mttr = u / n, r / n
        ai = mtbf / (mtbf + mttr)
        yeni.append(satir + [_mm_yaz(mtbf, basamak), _mm_yaz(mttr, basamak), _mm_yaz(ai, oran_basamak)])
    return {"table": {"columns": sutunlar + list(_MM_SABIT_ADLAR), "rows": yeni}}
