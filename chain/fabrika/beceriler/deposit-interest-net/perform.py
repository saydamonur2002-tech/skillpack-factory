from fractions import Fraction as _din_Fraction
import re as _din_re

_DIN_ZORUNLU = ("table", "id_column", "principal_column", "rate_column", "days_column", "day_basis",
                "gross_column", "tax_column", "net_column", "decimals")
_DIN_STOPAJ = ("withholding_rate", "withholding_column")
_DIN_GUN_DESENI = _din_re.compile(r"0|[1-9][0-9]{0,3}")


def _din_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_DIN_ZORUNLU) <= anahtarlar or not anahtarlar <= set(_DIN_ZORUNLU) | set(_DIN_STOPAJ):
        raise ValueError("istek alanlari")
    if sum(1 for ad in _DIN_STOPAJ if ad in anahtarlar) != 1:
        raise ValueError("stopaj orani tam olarak bir alandan verilmeli")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _din_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _din_tam(deger, izinli):
    if isinstance(deger, bool) or not isinstance(deger, int) or deger not in izinli:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _din_oran(metin, ust=None):
    """Ondalık metin → kesin kesir, 0 ≤ değer (≤ ust verilmişse)."""
    deger = _din_Fraction(ondalik(metin))
    if deger < 0 or (ust is not None and deger > ust):
        raise ValueError("aralik disi")
    return deger


def _din_gun(metin):
    if not isinstance(metin, str) or not _DIN_GUN_DESENI.fullmatch(metin):
        raise ValueError("gun tam sayi metni degil")
    gun = int(metin)
    if gun > 3660:
        raise ValueError("gun aralik disi")
    return gun


def _din_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tek adımda `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; ≥ 10^32 ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _din_Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("sonuc aralik disi")
    return metin


def perform(request):
    _din_istek_denetle(request)
    taban = _din_tam(request["day_basis"], (360, 365))
    basamak = _din_tam(request["decimals"], range(0, 9))
    sabit_w = _din_oran(request["withholding_rate"], 1) if "withholding_rate" in request else None

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_din_ad(request[alan]) for alan in ("id_column", "principal_column", "rate_column",
                                                         "days_column")]
    if sabit_w is None:
        girdi_adlari.append(_din_ad(request["withholding_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    yeni_adlar = [_din_ad(request[alan]) for alan in ("gross_column", "tax_column", "net_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("cikti adlari ayni")

    kimlikler = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[yerler[0]]
        if kimlik == "" or kimlik in kimlikler:
            raise ValueError("bos ya da yinelenen kimlik")
        kimlikler.add(kimlik)
        anapara = _din_oran(satir[yerler[1]])
        oran = _din_oran(satir[yerler[2]])
        gun = _din_gun(satir[yerler[3]])
        w = sabit_w if sabit_w is not None else _din_oran(satir[yerler[4]], 1)
        brut = anapara * oran * gun / taban
        stopaj = brut * w
        net = brut - stopaj
        yeni.append(satir + [_din_yaz(brut, basamak), _din_yaz(stopaj, basamak), _din_yaz(net, basamak)])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
