import re as _re_tarih
from datetime import date as _date

_TARIH_DESENI = _re_tarih.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_ISLECLER = {
    "eq": lambda a, b: a == b,
    "ne": lambda a, b: a != b,
    "lt": lambda a, b: a < b,
    "le": lambda a, b: a <= b,
    "gt": lambda a, b: a > b,
    "ge": lambda a, b: a >= b,
}


def _metin(metin):
    if not isinstance(metin, str):
        raise ValueError("metin degil")
    return metin


def _tarih(metin):
    """YYYY-MM-DD → date; desen önce denetlenir (fromisoformat'ın fazladan biçimleri kabul edilmez)."""
    if not isinstance(metin, str) or not _TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0 ya da olmayan gün → ValueError


_CEVIRICILER = {"text": _metin, "decimal": ondalik, "date": _tarih}


def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    yer = sutun_yeri(sutunlar, request["column"])
    islec = _ISLECLER.get(request["operator"])
    cevir = _CEVIRICILER.get(request["type"])
    if islec is None or cevir is None:
        raise ValueError("bilinmeyen islec ya da tur")
    deger = cevir(request["value"])
    anahtarlar = [cevir(satir[yer]) for satir in satirlar]  # her hücre, elenecek olsa da denetlenir
    kalan = [satir for satir, anahtar in zip(satirlar, anahtarlar) if islec(anahtar, deger)]
    return {"table": {"columns": sutunlar, "rows": kalan}}
