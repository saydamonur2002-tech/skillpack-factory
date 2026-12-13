from fractions import Fraction as _MV_Kesir

_MV_ALANLAR = ("table", "diesel_power", "air_per_kw", "personnel", "air_per_person", "combine", "decimals")
_MV_CIKTI = ("diesel_airflow", "personnel_airflow", "required_airflow")


def _mv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MV_ALANLAR):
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
    birlesim = request["combine"]
    if not isinstance(birlesim, str) or birlesim not in ("sum", "max"):
        raise ValueError("gecersiz combine")
    return basamak, birlesim


def _mv_aralik(deger, tam_sayi):
    """Her girdi ≥ 0; kişi sayısı ayrıca tam sayı değerli (12.0 → 12)."""
    if deger < 0 or (tam_sayi and deger.denominator != 1):
        raise ValueError("aralik disi girdi")
    return deger


def _mv_kaynak(kaynak, sutunlar, tam_sayi):
    """("sutun", yer, tam_sayi) ya da ("sabit", Fraction, tam_sayi); sabit hemen denetlenir."""
    if not isinstance(kaynak, dict) or len(kaynak) != 1:
        raise ValueError("kaynak tek alanli nesne degil")
    if "column" in kaynak:
        ad = kaynak["column"]
        if not isinstance(ad, str) or not ad:
            raise ValueError("sutun adi")
        return ("sutun", sutun_yeri(sutunlar, ad), tam_sayi)
    if "constant" in kaynak:
        return ("sabit", _mv_aralik(_MV_Kesir(ondalik(kaynak["constant"])), tam_sayi), tam_sayi)
    raise ValueError("bilinmeyen kaynak anahtari")


def _mv_deger(kaynak, satir):
    tur, deger, tam_sayi = kaynak
    if tur == "sabit":
        return deger
    return _mv_aralik(_MV_Kesir(ondalik(satir[deger])), tam_sayi)


def _mv_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _MV_Kesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    basamak, birlesim = _mv_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _MV_CIKTI:
        yeni_sutun(sutunlar, ad)
    p_k = _mv_kaynak(request["diesel_power"], sutunlar, False)
    qd_k = _mv_kaynak(request["air_per_kw"], sutunlar, False)
    n_k = _mv_kaynak(request["personnel"], sutunlar, True)
    qp_k = _mv_kaynak(request["air_per_person"], sutunlar, False)

    yeni = []
    for satir in satirlar:
        dizel = _mv_deger(p_k, satir) * _mv_deger(qd_k, satir)
        personel = _mv_deger(n_k, satir) * _mv_deger(qp_k, satir)
        gereken = dizel + personel if birlesim == "sum" else max(dizel, personel)
        yeni.append(satir + [_mv_yaz(dizel, basamak), _mv_yaz(personel, basamak), _mv_yaz(gereken, basamak)])
    return {"table": {"columns": sutunlar + list(_MV_CIKTI), "rows": yeni}}
