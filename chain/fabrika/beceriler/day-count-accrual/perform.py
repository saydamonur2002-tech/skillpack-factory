import re as _re_dca
from datetime import date as _date_dca
from fractions import Fraction as _Fraction_dca

_DCA_TARIH_DESENI = _re_dca.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DCA_TABAN = {"ACT/360": 360, "ACT/365F": 365, "30E/360": 360}
_DCA_GIRDI_ADLARI = ("id_column", "amount_column", "rate_column", "start_column", "end_column")
_DCA_CIKTI_ADLARI = ("days_column", "year_fraction_column", "accrual_column")
_DCA_ZORUNLU = ("table",) + _DCA_GIRDI_ADLARI + _DCA_CIKTI_ADLARI + ("decimals",)
_DCA_YK_DESENI = _re_dca.compile(r"-?[0-9]{1,32}\.[0-9]{10}")


def _dca_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_DCA_ZORUNLU) <= anahtarlar <= set(_DCA_ZORUNLU) | {"convention", "convention_column"}:
        raise ValueError("istek alanlari")
    if ("convention" in request) == ("convention_column" in request):
        raise ValueError("convention ve convention_column'dan tam olarak biri")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dca_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _dca_kural(deger):
    if not isinstance(deger, str) or deger not in _DCA_TABAN:
        raise ValueError("bilinmeyen gun sayim kurali")
    return deger


def _dca_tarih(metin):
    """YYYY-MM-DD → date (proleptik Gregoryen, yıl 0001–9999); olmayan gün ValueError."""
    if not isinstance(metin, str) or not _DCA_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_dca(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))


def _dca_gun(kural, bas, bit):
    if kural == "30E/360":
        d1 = 30 if bas.day == 31 else bas.day
        d2 = 30 if bit.day == 31 else bit.day
        return 360 * (bit.year - bas.year) + 30 * (bit.month - bas.month) + (d2 - d1)
    return bit.toordinal() - bas.toordinal()


def _dca_yaz(deger, basamak):
    """Kesin Fraction → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz."""
    olcek = 10 ** basamak
    mutlak = abs(deger) * olcek
    birim = (mutlak + _Fraction_dca(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    if basamak == 0:
        return f"{isaret}{birim}"
    return f"{isaret}{birim // olcek}.{birim % olcek:0{basamak}d}"


def perform(request):
    _dca_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals 0-8 tam sayi degil")
    sabit_kural = _dca_kural(request["convention"]) if "convention" in request else None

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_dca_ad(request[alan]) for alan in _DCA_GIRDI_ADLARI]
    if sabit_kural is None:
        girdi_adlari.append(_dca_ad(request["convention_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    cikti_adlari = [_dca_ad(request[alan]) for alan in _DCA_CIKTI_ADLARI]
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)
    if len(set(cikti_adlari)) != len(cikti_adlari):
        raise ValueError("cikti sutunlari ayni")
    k_yer, a_yer, o_yer, b_yer, s_yer = yerler[:5]
    kural_yer = yerler[5] if sabit_kural is None else None

    kimlikler = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "" or kimlik in kimlikler:
            raise ValueError("bos ya da yinelenen kimlik")
        kimlikler.add(kimlik)
        anapara = _Fraction_dca(ondalik(satir[a_yer]))
        if anapara < 0:
            raise ValueError("negatif anapara")
        oran = _Fraction_dca(ondalik(satir[o_yer]))
        bas, bit = _dca_tarih(satir[b_yer]), _dca_tarih(satir[s_yer])
        if bit < bas:
            raise ValueError("bitis baslangictan once")
        kural = sabit_kural if kural_yer is None else _dca_kural(satir[kural_yer])
        gun = _dca_gun(kural, bas, bit)
        if gun < 0:
            raise ValueError("negatif gun")
        taban = _DCA_TABAN[kural]
        yil_kesri = _dca_yaz(_Fraction_dca(gun, taban), 10)
        if not _DCA_YK_DESENI.fullmatch(yil_kesri):
            raise ValueError("yil kesri aralik disi")
        tahakkuk = _dca_yaz(anapara * oran * gun / taban, basamak)
        if not ONDALIK_DESENI.fullmatch(tahakkuk):
            raise ValueError("tahakkuk aralik disi")
        yeni.append(satir + [str(gun), yil_kesri, tahakkuk])
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
