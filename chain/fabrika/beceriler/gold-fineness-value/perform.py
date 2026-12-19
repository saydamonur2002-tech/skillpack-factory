from fractions import Fraction as _gfv_Kesir

_GFV_ALANLAR = ("table", "gross_column", "fineness_column", "pure_price", "pure_column", "value_column",
                "weight_decimals", "value_decimals")


def _gfv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_GFV_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _gfv_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _gfv_basamak(deger):
    """JSON tam sayısı 0–8; mantıksal değer, kayan nokta ve metin geçersiz."""
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz basamak")
    return deger


def _gfv_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; basamak 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _gfv_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa (10^32'ye ulaşma dahil)
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _gfv_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    brut_adi, milyem_adi = _gfv_ad(request["gross_column"]), _gfv_ad(request["fineness_column"])
    if brut_adi == milyem_adi:
        raise ValueError("girdi sutunlari ayni")
    b_yer, m_yer = sutun_yeri(sutunlar, brut_adi), sutun_yeri(sutunlar, milyem_adi)
    has_adi, deger_adi = _gfv_ad(request["pure_column"]), _gfv_ad(request["value_column"])
    if has_adi == deger_adi:
        raise ValueError("cikti adlari ayni")
    yeni_sutun(sutunlar, has_adi)
    yeni_sutun(sutunlar, deger_adi)
    fiyat = _gfv_Kesir(ondalik(request["pure_price"]))  # ondalik() JSON metni olmayanı reddeder
    if fiyat <= 0:
        raise ValueError("fiyat pozitif degil")
    a_basamak = _gfv_basamak(request["weight_decimals"])
    d_basamak = _gfv_basamak(request["value_decimals"])

    yeni = []
    for satir in satirlar:
        brut = _gfv_Kesir(ondalik(satir[b_yer]))
        if brut <= 0:
            raise ValueError("brut pozitif degil")
        milyem = _gfv_Kesir(ondalik(satir[m_yer]))
        if not 0 < milyem <= 1000:
            raise ValueError("milyem aralik disi")
        has = brut * milyem / 1000  # kesin; ara yuvarlama yok
        deger = has * fiyat  # yuvarlanmamış has gramdan
        yeni.append(satir + [_gfv_yaz(has, a_basamak), _gfv_yaz(deger, d_basamak)])
    return {"table": {"columns": sutunlar + [has_adi, deger_adi], "rows": yeni}}
