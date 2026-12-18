from bisect import bisect_left as _pr_sol, bisect_right as _pr_sag
from fractions import Fraction as _PR_Kesir

_PR_ZORUNLU = ("table", "score_column", "output_column", "decimals")
_PR_SECIMLI = ("group_column",)


def _pr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_PR_ZORUNLU) <= set(request) <= set(_PR_ZORUNLU) | set(_PR_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pr_ad(deger):
    """İstekteki ad: metin, boş değil, yalnız boşluk değil; kırpma ya da normalleştirme yok."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _pr_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _PR_Kesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pr_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    p_yer = sutun_yeri(sutunlar, _pr_ad(request["score_column"]))
    cikti_adi = _pr_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    g_yer = None
    if "group_column" in request:
        grup_adi = _pr_ad(request["group_column"])
        if grup_adi == request["score_column"]:
            raise ValueError("grup sutunu puan sutunuyla ayni")
        g_yer = sutun_yeri(sutunlar, grup_adi)

    puanlar = [_PR_Kesir(ondalik(satir[p_yer])) for satir in satirlar]  # tek geçersiz puan bütün girdiyi bozar
    gruplar = {}  # grup → puan listesi (satır sırası önemsiz; yalnız sayım)
    for satir, puan in zip(satirlar, puanlar):
        gruplar.setdefault(satir[g_yer] if g_yer is not None else None, []).append(puan)

    for grup in gruplar.values():
        grup.sort()
    yeni = []
    for satir, puan in zip(satirlar, puanlar):
        grup = gruplar[satir[g_yer] if g_yer is not None else None]
        alt = _pr_sol(grup, puan)  # B: kesin küçük
        esit = _pr_sag(grup, puan) - alt  # E: sayısal değerce eşit (kendisi dahil)
        sira = _PR_Kesir(100 * (2 * alt + esit), 2 * len(grup))
        yeni.append(satir + [_pr_yaz(sira, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
