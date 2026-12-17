from fractions import Fraction as _CdKesir

_CD_ZORUNLU = ("table", "price_column", "discount_columns", "net_column", "decimals")
_CD_SECIMLI = ("effective_column",)


def _cd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_CD_ZORUNLU) <= set(request) <= set(_CD_ZORUNLU) | set(_CD_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cd_ad(deger):
    """Boş olmayan dizgi; yalnız boşluktan oluşan ad geçerlidir, kırpılmaz."""
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cd_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; 32 tam basamağı aşarsa hata."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CdKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cd_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    f_yer = sutun_yeri(sutunlar, _cd_ad(request["price_column"]))
    iskontolar = request["discount_columns"]
    if not isinstance(iskontolar, list) or not 1 <= len(iskontolar) <= 10:
        raise ValueError("iskonto sutunlari 1-10 ogeli dizi olmali")
    iskonto_adlari = [_cd_ad(ad) for ad in iskontolar]
    if len(set(iskonto_adlari)) != len(iskonto_adlari) or request["price_column"] in iskonto_adlari:
        raise ValueError("iskonto sutunlari yinelenmis ya da fiyat sutunu iceriyor")
    i_yerler = [sutun_yeri(sutunlar, ad) for ad in iskonto_adlari]
    net_adi = _cd_ad(request["net_column"])
    yeni_sutun(sutunlar, net_adi)
    yeni_adlar = [net_adi]
    if "effective_column" in request:
        etkin_adi = _cd_ad(request["effective_column"])
        yeni_sutun(sutunlar, etkin_adi)
        if etkin_adi == net_adi:
            raise ValueError("etkin sutun net sutunla ayni")
        yeni_adlar.append(etkin_adi)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    yeni = []
    for satir in satirlar:
        fiyat = _CdKesir(ondalik(satir[f_yer]))
        if fiyat < 0:
            raise ValueError("negatif fiyat")
        kalan = _CdKesir(1)
        for yer in i_yerler:
            oran = _CdKesir(ondalik(satir[yer]))
            if not 0 <= oran <= 100:
                raise ValueError("iskonto 0-100 disi")
            kalan *= 1 - oran / 100
        ekler = [_cd_yaz(fiyat * kalan, basamak)]
        if len(yeni_adlar) == 2:
            ekler.append(_cd_yaz((1 - kalan) * 100, basamak))
        yeni.append(satir + ekler)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
