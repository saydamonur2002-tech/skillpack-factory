import re as _re_up
from datetime import date as _date_up
from fractions import Fraction as _Fraction_up

_UP_TARIH_DESENI = _re_up.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_UP_ALANLAR = ("table", "id_column", "start_column", "end_column", "premium_column", "valuation_date",
               "term_days_column", "unexpired_days_column", "unearned_column", "earned_column", "decimals")


def _up_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_UP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _up_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _up_gun(metin):
    """YYYY-MM-DD → takvim gün sırası (proleptik Gregoryen, yıl 0001–9999); desen önce denetlenir."""
    if not isinstance(metin, str) or not _UP_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_up(int(metin[0:4]), int(metin[5:7]), int(metin[8:10])).toordinal()  # olmayan gün → ValueError


def _up_yaz(olcekli, basamak):
    """Negatif olmayan tam sayı × 10^-basamak → tam `basamak` kesir basamaklı metin; 32 tam basamağı aşarsa ValueError."""
    metin = str(olcekli).rjust(basamak + 1, "0")
    tam, kesir = metin[:len(metin) - basamak], metin[len(metin) - basamak:]
    if len(tam) > 32:
        raise ValueError("aralik disi")
    return tam + "." + kesir if basamak else tam


def perform(request):
    _up_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    degerleme = _up_gun(request["valuation_date"])
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_up_ad(request[a]) for a in ("id_column", "start_column", "end_column", "premium_column")]
    yeni_adlar = [_up_ad(request[a]) for a in ("term_days_column", "unexpired_days_column", "unearned_column",
                                               "earned_column")]
    if len(set(girdi_adlari)) != 4 or len(set(yeni_adlar)) != 4:
        raise ValueError("adlar birbirinden farkli degil")
    k_yer, b_yer, s_yer, p_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    olcek = 10 ** basamak
    kimlikler = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "" or kimlik in kimlikler:
            raise ValueError("bos ya da yinelenen kimlik")
        kimlikler.add(kimlik)
        baslangic, bitis = _up_gun(satir[b_yer]), _up_gun(satir[s_yer])
        if bitis <= baslangic:
            raise ValueError("bitis baslangictan sonra degil")
        prim = _Fraction_up(ondalik(satir[p_yer]))
        if prim < 0:
            raise ValueError("negatif prim")
        prim_olcekli = prim * olcek
        if prim_olcekli.denominator != 1:
            raise ValueError("prim decimals basamagina oturmuyor")
        sure = bitis - baslangic
        kalan = min(max(bitis - degerleme, 0), sure)
        # half_up, U ≥ 0: floor(U × 10^d + 1/2); tek adım, ara yuvarlama yok.
        kazanilmamis = (prim * kalan * olcek / sure + _Fraction_up(1, 2)).__floor__()
        kazanilmis = prim_olcekli.numerator - kazanilmamis
        if kazanilmis < 0:
            raise ValueError("kazanilmis negatif")
        yeni.append(satir + [str(sure), str(kalan), _up_yaz(kazanilmamis, basamak), _up_yaz(kazanilmis, basamak)])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
