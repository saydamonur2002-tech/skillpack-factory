import re as _re_lt
from datetime import date as _date_lt
from fractions import Fraction as _Fraction_lt

_LT_ZAMAN_DESENI = _re_lt.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}")
_LT_ALANLAR = ("table", "id_column", "quantity_column", "rate_column", "nor_column", "completion_column",
               "excluded_hours_column", "turn_time_hours", "allowed_column", "used_column", "balance_column",
               "status_column", "decimals")
_LT_GIRDI_ADLARI = ("id_column", "quantity_column", "rate_column", "nor_column", "completion_column",
                    "excluded_hours_column")
_LT_YENI_ADLAR = ("allowed_column", "used_column", "balance_column", "status_column")


def _lt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_LT_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _lt_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _lt_dakika(metin):
    """YYYY-MM-DDTHH:MM → mutlak dakika (proleptik Gregoryen, yıl 0001–9999); desen önce denetlenir."""
    if not isinstance(metin, str) or not _LT_ZAMAN_DESENI.fullmatch(metin):
        raise ValueError("zaman degil")
    gun = _date_lt(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0 ya da olmayan gün → ValueError
    saat, dakika = int(metin[11:13]), int(metin[14:16])
    if saat > 23 or dakika > 59:
        raise ValueError("saat ya da dakika disi")
    return gun.toordinal() * 1440 + saat * 60 + dakika


def _lt_kesin(metin):
    return _Fraction_lt(ondalik(metin))


def _lt_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, half_up (sıfırdan uzağa); -0 yazılmaz; aralık dışı ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _Fraction_lt(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + str(birim // olcek)
    if basamak:
        metin += "." + f"{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _lt_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    bekleme = _lt_kesin(request["turn_time_hours"])
    if bekleme < 0:
        raise ValueError("negatif bekleme")
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_lt_ad(request[alan]) for alan in _LT_GIRDI_ADLARI]
    yeni_adlar = [_lt_ad(request[alan]) for alan in _LT_YENI_ADLAR]
    if len(set(girdi_adlari)) != len(girdi_adlari) or len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yinelenen sutun adi")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    k_yer, q_yer, o_yer, n_yer, b_yer, h_yer = yerler

    yeni = []
    for satir in satirlar:
        if satir[k_yer] == "":
            raise ValueError("bos kimlik")
        miktar, oran = _lt_kesin(satir[q_yer]), _lt_kesin(satir[o_yer])
        if miktar <= 0 or oran <= 0:
            raise ValueError("miktar ya da oran pozitif degil")
        haric = _lt_kesin(satir[h_yer])
        if haric < 0:
            raise ValueError("negatif haric")
        nor, bitis = _lt_dakika(satir[n_yer]), _lt_dakika(satir[b_yer])
        if bitis < nor:
            raise ValueError("bitis nor'dan once")
        gecen = _Fraction_lt(bitis - nor, 60) - bekleme
        etkin = gecen if gecen > 0 else _Fraction_lt(0)
        if haric > etkin:
            raise ValueError("haric etkin sureden buyuk")
        izinli = miktar / oran * 24
        kullanilan = etkin - haric
        kalan = izinli - kullanilan
        durum = "despatch" if kalan > 0 else ("exact" if kalan == 0 else "demurrage")
        yeni.append(satir + [_lt_yaz(izinli, basamak), _lt_yaz(kullanilan, basamak), _lt_yaz(kalan, basamak),
                             durum])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
