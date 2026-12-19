from fractions import Fraction as _RiKesir

_RI_ALANLAR = ("table", "rent_column", "index_rate_column", "cap_rate_column", "decimals")
_RI_YENI_ADLAR = ("applied_rate", "new_rent")


def _ri_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_RI_ALANLAR):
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


def _ri_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ri_oran_yaz(deger):
    """Oran (Decimal) → en kısa biçim: sondaki kesir sıfırları, baştaki tam sıfırlar ve -0 yazılmaz."""
    if deger.is_zero():
        return "0"
    return ondalik_yaz(deger.normalize(BAGLAM))


def _ri_kira_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up)."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _RiKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # 32 tam basamağı aşan sonuç bütün girdiyi geçersiz kılar
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ri_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _RI_YENI_ADLAR:  # satır olmasa da denetlenir
        yeni_sutun(sutunlar, sabit)
    kira_adi = _ri_ad(request["rent_column"])
    endeks_adi = _ri_ad(request["index_rate_column"])
    tavan_adi = _ri_ad(request["cap_rate_column"])
    if len({kira_adi, endeks_adi, tavan_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    k_yer = sutun_yeri(sutunlar, kira_adi)
    e_yer = sutun_yeri(sutunlar, endeks_adi)
    t_yer = sutun_yeri(sutunlar, tavan_adi)

    yeni = []
    for satir in satirlar:
        kira = ondalik(satir[k_yer])
        endeks = ondalik(satir[e_yer])
        tavan = ondalik(satir[t_yer])
        if kira <= 0:
            raise ValueError("kira pozitif degil")
        if endeks < -1:
            raise ValueError("endeks -1'den kucuk")
        if tavan < 0:
            raise ValueError("negatif tavan")
        oran = endeks if endeks <= tavan else tavan
        yeni_kira = _RiKesir(kira) * (1 + _RiKesir(oran))
        yeni.append(satir + [_ri_oran_yaz(oran), _ri_kira_yaz(yeni_kira, basamak)])
    return {"table": {"columns": sutunlar + list(_RI_YENI_ADLAR), "rows": yeni}}
