from fractions import Fraction as _ER_Kesir

_ER_ALANLAR = ("table", "rainfall_column", "output_column", "decimals")
_ER_SINIR = _ER_Kesir(250)


def _er_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ER_ALANLAR):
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


def _er_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _er_pe(p):
    """USDA SCS basitleştirilmiş aylık biçim (mm); P = 250 birinci dala aittir."""
    if p <= _ER_SINIR:
        return p * (125 - p / 5) / 125
    return 125 + p / 10


def _er_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _ER_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _er_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    p_yer = sutun_yeri(sutunlar, _er_ad(request["rainfall_column"]))
    cikti_adi = _er_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        p = _ER_Kesir(ondalik(satir[p_yer]))
        if p < 0:
            raise ValueError("eksi yagis")
        yeni.append(satir + [_er_yaz(_er_pe(p), basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
