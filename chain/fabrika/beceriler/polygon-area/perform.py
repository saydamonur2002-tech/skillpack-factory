from fractions import Fraction as _PaKesir

_PA_ALANLAR = ("table", "polygon_column", "x_column", "y_column", "decimals")


def _pa_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PA_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pa_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pa_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; basamak 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _PaKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # 32 tam basamağı aşan alan
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pa_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    kimlik_adi = _pa_ad(request["polygon_column"])
    x_adi, y_adi = _pa_ad(request["x_column"]), _pa_ad(request["y_column"])
    if len({kimlik_adi, x_adi, y_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    if kimlik_adi == "area":
        raise ValueError("cikti sutunlari ayni")
    k_yer = sutun_yeri(sutunlar, kimlik_adi)
    x_yer = sutun_yeri(sutunlar, x_adi)
    y_yer = sutun_yeri(sutunlar, y_adi)

    cokgenler = {}  # kimlik → köşe listesi (satır sırasıyla); dict ekleme sırası = ilk görülme sırası
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "":
            raise ValueError("bos kimlik")
        kose = (_PaKesir(ondalik(satir[x_yer])), _PaKesir(ondalik(satir[y_yer])))
        cokgenler.setdefault(kimlik, []).append(kose)

    yeni = []
    for kimlik, koseler in cokgenler.items():
        if len(koseler) < 3:
            raise ValueError("uc koseden az")
        toplam = _PaKesir(0)
        for i, (x1, y1) in enumerate(koseler):
            x2, y2 = koseler[(i + 1) % len(koseler)]
            toplam += x1 * y2 - x2 * y1
        yeni.append([kimlik, _pa_yaz(abs(toplam) / 2, basamak)])
    return {"table": {"columns": [kimlik_adi, "area"], "rows": yeni}}
