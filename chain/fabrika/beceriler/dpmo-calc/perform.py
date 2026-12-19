from fractions import Fraction as _Fraction_dpmo

_DPMO_ALANLAR = ("table", "defects_column", "units_column", "opportunities_column")
_DPMO_CIKIS_ADLARI = ("dpu", "dpo", "dpmo")


def _dpmo_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DPMO_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _DPMO_ALANLAR[1:]:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")


def _dpmo_tam(metin, en_az):
    """Ondalık metin → tam sayı değerli Fraction (≥ en_az); kesirli ya da küçük değer ValueError."""
    deger = _Fraction_dpmo(ondalik(metin))
    if deger.denominator != 1 or deger < en_az:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _dpmo_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _Fraction_dpmo(1, 2)).__floor__()
    metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _dpmo_istek_denetle(request)
    d_ad, u_ad, o_ad = (request[alan] for alan in _DPMO_ALANLAR[1:])
    if len({d_ad, u_ad, o_ad}) != 3:
        raise ValueError("sutun adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    d_yer, u_yer, o_yer = sutun_yeri(sutunlar, d_ad), sutun_yeri(sutunlar, u_ad), sutun_yeri(sutunlar, o_ad)
    for ad in _DPMO_CIKIS_ADLARI:
        yeni_sutun(sutunlar, ad)
    yeni = []
    for satir in satirlar:
        hata = _dpmo_tam(satir[d_yer], 0)
        birim = _dpmo_tam(satir[u_yer], 1)
        firsat = _dpmo_tam(satir[o_yer], 1)
        toplam_firsat = birim * firsat
        if hata > toplam_firsat:
            raise ValueError("hata firsattan fazla")
        yeni.append(satir + [_dpmo_yaz(hata / birim, 4), _dpmo_yaz(hata / toplam_firsat, 8),
                             _dpmo_yaz(hata * 1000000 / toplam_firsat, 2)])
    return {"table": {"columns": sutunlar + list(_DPMO_CIKIS_ADLARI), "rows": yeni}}
