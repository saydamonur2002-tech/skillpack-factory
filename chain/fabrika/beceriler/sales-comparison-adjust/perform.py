from fractions import Fraction as _SCA_Kesir

_SCA_ZORUNLU = ("table", "price_column", "adjustment_columns", "adjusted_column", "decimals")
_SCA_MIKTAR_CIFTI = ("quantity_column", "unit_value_column")


def _sca_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    alanlar = set(request)
    if alanlar == set(_SCA_ZORUNLU):
        miktarli = False
    elif alanlar == set(_SCA_ZORUNLU) | set(_SCA_MIKTAR_CIFTI):
        miktarli = True
    else:
        raise ValueError("istek alanlari")  # eksik, fazla ya da miktar çiftinden yalnız biri
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    return miktarli


def _sca_ad(deger):
    """Boş olmayan dizgi; kırpılmaz, harf duyarlı (yalnız boşluktan oluşan ad geçerlidir)."""
    if not isinstance(deger, str) or deger == "":
        raise ValueError("sutun adi")
    return deger


def _sca_kesir(metin):
    return _SCA_Kesir(ondalik(metin))


def _sca_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; en çok 32 tam basamak."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _SCA_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    miktarli = _sca_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    fiyat_adi = _sca_ad(request["price_column"])
    duzeltme_adlari = request["adjustment_columns"]
    if not isinstance(duzeltme_adlari, list) or not 1 <= len(duzeltme_adlari) <= 10:
        raise ValueError("adjustment_columns 1-10 ogeli dizi olmali")
    duzeltme_adlari = [_sca_ad(ad) for ad in duzeltme_adlari]
    girdi_adlari = [fiyat_adi] + duzeltme_adlari
    if miktarli:
        miktar_adi = _sca_ad(request["quantity_column"])
        girdi_adlari.append(miktar_adi)
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    fiyat_yer, duzeltme_yerleri = yerler[0], yerler[1:1 + len(duzeltme_adlari)]
    miktar_yer = yerler[-1] if miktarli else None

    yeni_adlar = [_sca_ad(request["adjusted_column"])]
    if miktarli:
        yeni_adlar.append(_sca_ad(request["unit_value_column"]))
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutun adlari ayni")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yuz = _SCA_Kesir(100)
    yeni = []
    for satir in satirlar:
        fiyat = _sca_kesir(satir[fiyat_yer])
        if fiyat <= 0:
            raise ValueError("fiyat pozitif degil")
        toplam = _SCA_Kesir(0)
        for yer in duzeltme_yerleri:
            kalem = _sca_kesir(satir[yer])  # boş hücre ondalık değildir → ValueError
            if not -yuz < kalem <= yuz:
                raise ValueError("duzeltme aralik disi")
            toplam += kalem
        if toplam <= -yuz:
            raise ValueError("toplam duzeltme -100 ya da altinda")
        duzeltilmis = fiyat * (1 + toplam / yuz)
        ekler = [_sca_yaz(duzeltilmis, basamak)]
        if miktarli:
            miktar = _sca_kesir(satir[miktar_yer])
            if miktar <= 0:
                raise ValueError("miktar pozitif degil")
            ekler.append(_sca_yaz(duzeltilmis / miktar, basamak))  # yuvarlanmamış kesin A'dan
        yeni.append(satir + ekler)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
