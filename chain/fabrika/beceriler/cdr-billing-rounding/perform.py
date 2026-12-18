import re as _re_cdr
from fractions import Fraction as _Fraction_cdr

_CDR_ALANLAR = ("table", "duration_column", "rate_column", "first_interval", "increment", "decimals",
                "billed_seconds_column", "charge_column")
_CDR_SURE_DESENI = _re_cdr.compile(r"(?:0|[1-9][0-9]{0,31})")


def _cdr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CDR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cdr_ad(deger):
    """Boş olmayan, en az bir boşluk dışı karakterli ad; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _cdr_tam(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi alani")
    return deger


def _cdr_ucretlenen(sure, ilk, artim):
    """Ücretlenen saniye: 0 → 0; 0 < s ≤ F → F; s > F → F + tavan((s − F) / I) × I."""
    if sure == 0:
        return 0
    if sure <= ilk:
        return ilk
    return ilk + -(-(sure - ilk) // artim) * artim


def _cdr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, half_up; her zaman o kadar basamak, -0 yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _Fraction_cdr(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cdr_istek_denetle(request)
    ilk = _cdr_tam(request["first_interval"], 1, 3600)
    artim = _cdr_tam(request["increment"], 1, 3600)
    basamak = _cdr_tam(request["decimals"], 0, 8)
    sure_adi, ucret_adi = _cdr_ad(request["duration_column"]), _cdr_ad(request["rate_column"])
    saniye_adi, tutar_adi = _cdr_ad(request["billed_seconds_column"]), _cdr_ad(request["charge_column"])
    if sure_adi == ucret_adi:
        raise ValueError("girdi sutunlari ayni")
    if saniye_adi == tutar_adi:
        raise ValueError("cikti sutunlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    s_yer = sutun_yeri(sutunlar, sure_adi)
    u_yer = sutun_yeri(sutunlar, ucret_adi)
    yeni_sutun(sutunlar, saniye_adi)
    yeni_sutun(sutunlar, tutar_adi)

    yeni = []
    for satir in satirlar:
        hucre = satir[s_yer]
        if not _CDR_SURE_DESENI.fullmatch(hucre):
            raise ValueError("sure tam saniye degil")
        ucret = ondalik(satir[u_yer])
        if ucret < 0:
            raise ValueError("negatif ucret")
        saniye = _cdr_ucretlenen(int(hucre), ilk, artim)
        saniye_metni = str(saniye)
        if len(saniye_metni) > 32:
            raise ValueError("ucretlenen saniye aralik disi")
        tutar = _Fraction_cdr(saniye, 60) * _Fraction_cdr(ucret)
        yeni.append(satir + [saniye_metni, _cdr_yaz(tutar, basamak)])
    return {"table": {"columns": sutunlar + [saniye_adi, tutar_adi], "rows": yeni}}
