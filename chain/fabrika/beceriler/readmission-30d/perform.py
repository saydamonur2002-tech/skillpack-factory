import re as _re_yy
from datetime import date as _date_yy

_YY_TARIH_DESENI = _re_yy.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_YY_ALANLAR = ("table", "patient_column", "admit_column", "discharge_column", "window_days", "readmit_column",
               "days_since_column")


def _yy_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_YY_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _yy_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _yy_gun(metin):
    """YYYY-MM-DD → proleptik Gregoryen gün numarası (yıl 0001–9999); desen önce denetlenir."""
    if not isinstance(metin, str) or not _YY_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_yy(int(metin[0:4]), int(metin[5:7]), int(metin[8:10])).toordinal()  # olmayan gün → ValueError


def perform(request):
    _yy_istek_denetle(request)
    pencere = request["window_days"]
    if type(pencere) is not int or not 1 <= pencere <= 365:  # bool, float (30.0) ve metin dışarıda kalır
        raise ValueError("window_days")
    sutunlar, satirlar = tablo_ac(request["table"])
    hasta_adi = _yy_ad(request["patient_column"])
    giris_adi = _yy_ad(request["admit_column"])
    cikis_adi = _yy_ad(request["discharge_column"])
    if len({hasta_adi, giris_adi, cikis_adi}) != 3:
        raise ValueError("girdi sutunlari ayni")
    h_yer = sutun_yeri(sutunlar, hasta_adi)
    g_yer = sutun_yeri(sutunlar, giris_adi)
    c_yer = sutun_yeri(sutunlar, cikis_adi)
    isaret_adi, fark_adi = _yy_ad(request["readmit_column"]), _yy_ad(request["days_since_column"])
    yeni_sutun(sutunlar, isaret_adi)
    yeni_sutun(sutunlar, fark_adi)
    if isaret_adi == fark_adi:
        raise ValueError("cikti adlari ayni")

    hastalar = {}  # hasta → [(yatış günü, satır no), ...]
    gunler = []  # satır no → (yatış günü, taburcu günü)
    for no, satir in enumerate(satirlar):
        hasta = satir[h_yer]
        if hasta == "" or hasta.isspace():
            raise ValueError("bos hasta kimligi")
        giris, cikis = _yy_gun(satir[g_yer]), _yy_gun(satir[c_yer])
        if cikis < giris:
            raise ValueError("taburcu yatistan once")
        gunler.append((giris, cikis))
        hastalar.setdefault(hasta, []).append((giris, no))

    sonuc = [None] * len(satirlar)
    for yatislar in hastalar.values():
        yatislar.sort()  # yatış günü kesin artan olmalı; eşitlik aşağıda reddedilir
        onceki = None
        for giris, no in yatislar:
            if onceki is None:
                sonuc[no] = ("false", "")
            else:
                if giris == gunler[onceki][0]:
                    raise ValueError("ayni yatis tarihi")
                fark = giris - gunler[onceki][1]
                if fark < 0:
                    raise ValueError("cakisan yatis")
                sonuc[no] = ("true" if fark <= pencere else "false", str(fark))
            onceki = no
    yeni = [satir + list(sonuc[no]) for no, satir in enumerate(satirlar)]
    return {"table": {"columns": sutunlar + [isaret_adi, fark_adi], "rows": yeni}}
