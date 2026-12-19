import re as _re_donem
from datetime import date as _date_donem

_DONEM_ALANLAR = ("table", "date_column", "period", "output_column")
_DONEM_TURLERI = ("month", "quarter", "year", "iso_week")
_DONEM_TARIH_DESENI = _re_donem.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _donem_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DONEM_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in ("date_column", "output_column"):
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")
    if not isinstance(request["period"], str) or request["period"] not in _DONEM_TURLERI:
        raise ValueError("donem turu")


def _donem_tarih(metin):
    """YYYY-MM-DD → date (proleptik Gregoryen, 0001-01-01 … 9999-12-31); desen önce denetlenir."""
    if not isinstance(metin, str) or not _DONEM_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_donem(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0 ya da olmayan gün → ValueError


def _donem_etiket(gun, donem):
    if donem == "month":
        return f"{gun.year:04d}-{gun.month:02d}"
    if donem == "quarter":
        return f"{gun.year:04d}-Q{(gun.month - 1) // 3 + 1}"
    if donem == "year":
        return f"{gun.year:04d}"
    sira = gun.toordinal()  # 0001-01-01 = 1, pazartesi
    haftanin_gunu = (sira - 1) % 7 + 1  # pazartesi 1 … pazar 7
    persembe = _date_donem.fromordinal(sira + 4 - haftanin_gunu)
    yil_gunu = persembe.toordinal() - _date_donem(persembe.year, 1, 1).toordinal() + 1
    return f"{persembe.year:04d}-W{(yil_gunu - 1) // 7 + 1:02d}"


def perform(request):
    _donem_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    t_yer = sutun_yeri(sutunlar, request["date_column"])
    cikis_adi, donem = request["output_column"], request["period"]
    yeni_sutun(sutunlar, cikis_adi)
    yeni = [satir + [_donem_etiket(_donem_tarih(satir[t_yer]), donem)] for satir in satirlar]
    return {"table": {"columns": sutunlar + [cikis_adi], "rows": yeni}}
