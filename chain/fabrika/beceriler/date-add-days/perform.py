import re as _re_tarih
from datetime import date as _date, timedelta as _timedelta

_TARIH_DESENI = _re_tarih.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_GUN_DESENI = _re_tarih.compile(r"-?[0-9]{1,7}")


def _tarih(metin):
    """YYYY-MM-DD → date; desen önce denetlenir (fromisoformat'ın fazladan biçimleri kabul edilmez)."""
    if not isinstance(metin, str) or not _TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0 ya da olmayan gün → ValueError


def _gun(metin):
    if not isinstance(metin, str) or not _GUN_DESENI.fullmatch(metin):
        raise ValueError("gun sayisi degil")
    return int(metin)


def _ekle(tarih, gun):
    try:
        sonuc = tarih + _timedelta(days=gun)
    except OverflowError:
        raise ValueError("aralik disi") from None
    return f"{sonuc.year:04d}-{sonuc.month:02d}-{sonuc.day:02d}"


def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    t_yer = sutun_yeri(sutunlar, request["date_column"])
    gunler = request["days"]
    if len(gunler) != 1 or not ("column" in gunler or "constant" in gunler):
        raise ValueError("days tek alan olmali")
    g_yer = sutun_yeri(sutunlar, gunler["column"]) if "column" in gunler else None
    sabit = None if g_yer is not None else _gun(gunler["constant"])
    cikti = request["output_column"]
    yeni_sutun(sutunlar, cikti)
    yeni = []
    for satir in satirlar:
        gun = _gun(satir[g_yer]) if g_yer is not None else sabit
        yeni.append(satir + [_ekle(_tarih(satir[t_yer]), gun)])
    return {"table": {"columns": sutunlar + [cikti], "rows": yeni}}
