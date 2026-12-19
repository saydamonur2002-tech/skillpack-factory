import re as _re_orm
from fractions import Fraction as _Kesir_orm

_ORM_TEKRAR_DESENI = _re_orm.compile(r"[0-9]{1,32}")
_ORM_ALANLAR = ("table", "weight_column", "reps_column", "epley_column", "brzycki_column", "decimals")


def _orm_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ORM_ALANLAR):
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


def _orm_ad(deger):
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _orm_agirlik(metin):
    deger = ondalik(metin)  # desen denetimi; boş, boşluklu, virgüllü, birimli metin → ValueError
    if deger <= 0:
        raise ValueError("agirlik sifirdan buyuk degil")
    return _Kesir_orm(metin)


def _orm_tekrar(metin):
    if not isinstance(metin, str) or not _ORM_TEKRAR_DESENI.fullmatch(metin):
        raise ValueError("tekrar tam sayi degil")
    tekrar = int(metin)
    if not 1 <= tekrar <= 10:
        raise ValueError("tekrar 1-10 disi")
    return tekrar


def _orm_yaz(deger, basamak):
    """Kesin kesir (> 0) → half_up ile basamak kesir basamağı; tam kısım 32 basamağı aşarsa ValueError."""
    olcekli = deger * 10 ** basamak
    tam, kalan = divmod(olcekli.numerator, olcekli.denominator)
    if 2 * kalan >= olcekli.denominator:
        tam += 1
    rakamlar = str(tam).rjust(basamak + 1, "0")
    metin = rakamlar if basamak == 0 else rakamlar[:-basamak] + "." + rakamlar[-basamak:]
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _orm_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    agirlik_adi, tekrar_adi = _orm_ad(request["weight_column"]), _orm_ad(request["reps_column"])
    epley_adi, brzycki_adi = _orm_ad(request["epley_column"]), _orm_ad(request["brzycki_column"])
    if agirlik_adi == tekrar_adi:
        raise ValueError("agirlik ve tekrar ayni sutun")
    a_yer = sutun_yeri(sutunlar, agirlik_adi)
    t_yer = sutun_yeri(sutunlar, tekrar_adi)
    yeni_sutun(sutunlar, epley_adi)
    yeni_sutun(sutunlar, brzycki_adi)
    if epley_adi == brzycki_adi:
        raise ValueError("cikti adlari ayni")
    basamak = request["decimals"]
    yeni = []
    for satir in satirlar:
        agirlik = _orm_agirlik(satir[a_yer])
        tekrar = _orm_tekrar(satir[t_yer])
        if tekrar == 1:
            epley = brzycki = agirlik
        else:
            epley = agirlik * (30 + tekrar) / 30
            brzycki = agirlik * 36 / (37 - tekrar)
        yeni.append(satir + [_orm_yaz(epley, basamak), _orm_yaz(brzycki, basamak)])
    return {"table": {"columns": sutunlar + [epley_adi, brzycki_adi], "rows": yeni}}
