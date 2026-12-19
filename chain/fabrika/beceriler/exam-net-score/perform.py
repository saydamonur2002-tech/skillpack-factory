import re as _re_ens
from fractions import Fraction as _Fraction_ens

_ENS_SAYI_DESENI = _re_ens.compile(r"0|[1-9][0-9]{0,31}")
_ENS_ZORUNLU = ("table", "correct_column", "wrong_column", "wrong_per_correct", "base_score", "points_per_net",
                "net_column", "score_column", "net_decimals", "score_decimals")
_ENS_SECIMLI = ("question_count",)


def _ens_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_ENS_ZORUNLU) <= set(request) <= set(_ENS_ZORUNLU) | set(
            _ENS_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ens_tam(deger, alt, ust=None):
    """JSON tam sayı (bool ve float değil), alt ≤ deger (≤ ust)."""
    if isinstance(deger, bool) or not isinstance(deger, int) or deger < alt or (ust is not None and deger > ust):
        raise ValueError("tam sayi alani")
    return deger


def _ens_ad(deger):
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _ens_sayi(metin):
    if not isinstance(metin, str) or not _ENS_SAYI_DESENI.fullmatch(metin):
        raise ValueError("dogru/yanlis hucresi")
    return int(metin)


def _ens_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _Fraction_ens(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + str(birim // olcek)
    if basamak:
        metin += "." + str(birim % olcek).rjust(basamak, "0")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ens_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    k = request["wrong_per_correct"]
    if k is not None:
        _ens_tam(k, 1, 10)
    soru = _ens_tam(request["question_count"], 1) if "question_count" in request else None
    taban = _Fraction_ens(ondalik(request["base_score"]))
    if taban < 0:
        raise ValueError("taban eksi")
    birim_puan = _Fraction_ens(ondalik(request["points_per_net"]))
    if birim_puan <= 0:
        raise ValueError("net basina puan pozitif degil")
    net_basamak = _ens_tam(request["net_decimals"], 0, 8)
    puan_basamak = _ens_tam(request["score_decimals"], 0, 8)

    dogru_adi, yanlis_adi = _ens_ad(request["correct_column"]), _ens_ad(request["wrong_column"])
    net_adi, puan_adi = _ens_ad(request["net_column"]), _ens_ad(request["score_column"])
    if dogru_adi == yanlis_adi:
        raise ValueError("dogru ve yanlis sutunu ayni")
    if net_adi == puan_adi:
        raise ValueError("cikti adlari ayni")
    d_yer = sutun_yeri(sutunlar, dogru_adi)
    y_yer = sutun_yeri(sutunlar, yanlis_adi)
    yeni_sutun(sutunlar, net_adi)
    yeni_sutun(sutunlar, puan_adi)

    yeni = []
    for satir in satirlar:
        dogru, yanlis = _ens_sayi(satir[d_yer]), _ens_sayi(satir[y_yer])
        if soru is not None and dogru + yanlis > soru:
            raise ValueError("soru sayisi asildi")
        net = _Fraction_ens(dogru) if k is None else dogru - _Fraction_ens(yanlis, k)
        puan = taban + net * birim_puan
        yeni.append(satir + [_ens_yaz(net, net_basamak), _ens_yaz(puan, puan_basamak)])
    return {"table": {"columns": sutunlar + [net_adi, puan_adi], "rows": yeni}}
