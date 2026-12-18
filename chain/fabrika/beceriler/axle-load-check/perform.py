import re as _re_alc
from fractions import Fraction as _Fraction_alc

_ALC_DINGIL_DESENI = _re_alc.compile(r"[1-9][0-9]*")
_ALC_ZORUNLU = ("table", "id_column", "tare_column", "load_column", "axles_column", "gross_column",
                "axle_load_column", "margin_column", "status_column", "decimals")


def _alc_istek_denetle(request):
    """Alan kümesi, sınır biçimi ve ortak tablo şekli; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    sinif_bicimi = set(_ALC_ZORUNLU) | {"class_column", "limits"}
    tek_bicim = set(_ALC_ZORUNLU) | {"max_axle_t"}
    if anahtarlar != sinif_bicimi and anahtarlar != tek_bicim:
        raise ValueError("istek alanlari ya da sinir bicimi")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _alc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _alc_pozitif(metin):
    deger = _Fraction_alc(ondalik(metin))
    if deger <= 0:
        raise ValueError("sinir ya da dara > 0 degil")
    return deger


def _alc_sinirlar(limits):
    """limits dizisi → {sınıf: sınır}; 1–10 öğe, tam anahtar kümesi, benzersiz ve boş olmayan sınıf."""
    if not isinstance(limits, list) or not 1 <= len(limits) <= 10:
        raise ValueError("limits boyutu")
    sinirlar = {}
    for oge in limits:
        if not isinstance(oge, dict) or set(oge) != {"class", "max_axle_t"}:
            raise ValueError("limits ogesi")
        sinif = oge["class"]
        if not isinstance(sinif, str) or not sinif.strip():
            raise ValueError("sinif adi")
        if sinif in sinirlar:
            raise ValueError("yinelenen sinif")
        sinirlar[sinif] = _alc_pozitif(oge["max_axle_t"])
    return sinirlar


def _alc_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _Fraction_alc(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}" + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _alc_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    if "limits" in request:
        sinirlar, tek_sinir = _alc_sinirlar(request["limits"]), None
    else:
        sinirlar, tek_sinir = None, _alc_pozitif(request["max_axle_t"])

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_alc_ad(request[alan]) for alan in ("id_column", "tare_column", "load_column", "axles_column")]
    if sinirlar is not None:
        girdi_adlari.append(_alc_ad(request["class_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    yeni_adlar = [_alc_ad(request[alan]) for alan in ("gross_column", "axle_load_column", "margin_column",
                                                      "status_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutunlar ayni")

    yeni = []
    for satir in satirlar:
        if not satir[yerler[0]].strip():
            raise ValueError("bos kimlik")
        dara = _alc_pozitif(satir[yerler[1]])
        yuk = _Fraction_alc(ondalik(satir[yerler[2]]))
        if yuk < 0:
            raise ValueError("negatif yuk")
        dingil_metni = satir[yerler[3]]
        if len(dingil_metni) > 2 or not _ALC_DINGIL_DESENI.fullmatch(dingil_metni) or int(dingil_metni) > 12:
            raise ValueError("dingil sayisi")
        if sinirlar is not None:
            sinif = satir[yerler[4]]
            if sinif not in sinirlar:
                raise ValueError("bilinmeyen sinif")
            sinir = sinirlar[sinif]
        else:
            sinir = tek_sinir
        brut = dara + yuk
        dingil_yuku = brut / int(dingil_metni)
        kalan = sinir - dingil_yuku
        durum = "over" if dingil_yuku > sinir else "ok"
        yeni.append(satir + [_alc_yaz(brut, basamak), _alc_yaz(dingil_yuku, basamak), _alc_yaz(kalan, basamak),
                             durum])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
