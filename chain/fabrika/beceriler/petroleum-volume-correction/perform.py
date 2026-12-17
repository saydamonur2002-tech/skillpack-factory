from fractions import Fraction as _PvcKesir

_PVC_ALANLAR = ("table", "volume_column", "temperature_column", "coefficient_column", "reference_temperature",
                "output_column", "decimals")
_PVC_T_ALT, _PVC_T_UST = _PvcKesir(-50), _PvcKesir(100)
_PVC_ALFA_UST = _PvcKesir(1, 100)


def _pvc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PVC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pvc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pvc_kesir(metin):
    """Ondalık metin → kesin Fraction (desen tablo.ondalik ile denetlenir)."""
    return _PvcKesir(ondalik(metin))


def _pvc_sicaklik(metin):
    deger = _pvc_kesir(metin)
    if not _PVC_T_ALT <= deger <= _PVC_T_UST:
        raise ValueError("sicaklik aralik disi")
    return deger


def _pvc_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _PvcKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pvc_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    t_ref = _pvc_sicaklik(request["reference_temperature"])
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_pvc_ad(request[alan]) for alan in ("volume_column", "temperature_column", "coefficient_column")]
    if len(set(adlar)) != 3:
        raise ValueError("girdi sutunlari ayni")
    v_yer, t_yer, a_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    cikti_adi = _pvc_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        hacim = _pvc_kesir(satir[v_yer])
        if hacim < 0:
            raise ValueError("hacim negatif")
        sicaklik = _pvc_sicaklik(satir[t_yer])
        alfa = _pvc_kesir(satir[a_yer])
        if not 0 <= alfa <= _PVC_ALFA_UST:
            raise ValueError("katsayi aralik disi")
        payda = 1 + alfa * (sicaklik - t_ref)
        if payda <= 0:
            raise ValueError("payda sifir ya da negatif")
        yeni.append(satir + [_pvc_yaz(hacim / payda, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
