from fractions import Fraction

_TSM_CIKTI = ("passes", "truck_load", "truck_cycle_time", "truck_count", "match_factor")
_TSM_ALANLAR = ("bucket_capacity", "fill_factor", "loose_density", "truck_payload", "shovel_cycle_time",
                "truck_travel_time", "shovel_count")


def _tsm_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(("table", "decimals") + _TSM_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")


def _tsm_aralik(alan, deger):
    """Hepsi > 0; shovel_count ayrıca tam sayı değerli (≥ 1)."""
    if deger <= 0:
        raise ValueError("aralik disi: " + alan)
    if alan == "shovel_count" and deger.denominator != 1:
        raise ValueError("yukleyici sayisi tam sayi degil")
    return deger


def _tsm_kaynak(sutunlar, alan, kaynak):
    """(sütun yeri, None) ya da (None, sabit Fraction); kaynak tam olarak bir anahtar içerir."""
    if not isinstance(kaynak, dict) or len(kaynak) != 1:
        raise ValueError("kaynak tek anahtarli olmali")
    if "column" in kaynak:
        ad = kaynak["column"]
        if not isinstance(ad, str) or not ad:
            raise ValueError("sutun adi")
        return sutun_yeri(sutunlar, ad), None
    if "constant" in kaynak:
        return None, _tsm_aralik(alan, Fraction(ondalik(kaynak["constant"])))
    raise ValueError("bilinmeyen kaynak anahtari")


def _tsm_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim else ""
    tam, kesir = divmod(birim, olcek)
    metin = isaret + str(tam) + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _tsm_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _TSM_CIKTI:  # satır olmasa da denetlenir
        yeni_sutun(sutunlar, ad)
    kaynaklar = {alan: _tsm_kaynak(sutunlar, alan, request[alan]) for alan in _TSM_ALANLAR}

    yeni = []
    for satir in satirlar:
        d = {}
        for alan in _TSM_ALANLAR:
            yer, sabit = kaynaklar[alan]
            d[alan] = sabit if yer is None else _tsm_aralik(alan, Fraction(ondalik(satir[yer])))
        kova = d["bucket_capacity"] * d["fill_factor"] * d["loose_density"]
        gecis = (d["truck_payload"] / kova).__floor__()  # aşağı
        if gecis == 0:
            raise ValueError("kova yuku kamyon kapasitesini asiyor")
        yukleme = gecis * d["shovel_cycle_time"]
        cevrim = yukleme + d["truck_travel_time"]
        ns = d["shovel_count"]
        kamyon = -((-(ns * cevrim / yukleme)).__floor__())  # yukarı
        eslesme = kamyon * yukleme / (ns * cevrim)
        yeni.append(satir + [_tsm_yaz(Fraction(gecis), 0), _tsm_yaz(gecis * kova, basamak),
                             _tsm_yaz(cevrim, basamak), _tsm_yaz(Fraction(kamyon), 0),
                             _tsm_yaz(eslesme, basamak)])
    return {"table": {"columns": sutunlar + list(_TSM_CIKTI), "rows": yeni}}
