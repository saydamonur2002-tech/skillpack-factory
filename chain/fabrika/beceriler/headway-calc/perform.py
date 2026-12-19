import re as _re_hw
from fractions import Fraction as _Fraction_hw

_HW_ARAC_DESENI = _re_hw.compile(r"[1-9][0-9]{0,31}")
_HW_ORTAK = ("table", "mode", "cycle_column", "decimals")
_HW_MOD_ALANLARI = {
    "headway": ("vehicles_column", "headway_column", "trips_per_hour_column"),
    "fleet": ("target_headway_column", "fleet_column", "actual_headway_column"),
}


def _hw_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or "mode" not in request:
        raise ValueError("istek alanlari")
    mod = request["mode"]
    if not isinstance(mod, str) or mod not in _HW_MOD_ALANLARI:
        raise ValueError("gecersiz mode")
    if set(request) != set(_HW_ORTAK) | set(_HW_MOD_ALANLARI[mod]):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    return mod, basamak


def _hw_ad(deger):
    """Boş olmayan metin; kırpma yok, yalnız boşluktan oluşan ad birebir kullanılır."""
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _hw_pozitif(metin):
    """Ondalık metin → kesin Fraction, > 0 olmalı (-0 ve boş hücre geçersiz)."""
    deger = _Fraction_hw(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _hw_arac(metin):
    if not isinstance(metin, str) or not _HW_ARAC_DESENI.fullmatch(metin):
        raise ValueError("arac sayisi degil")
    return int(metin)


def _hw_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; 32 tam basamağı aşarsa ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _Fraction_hw(1, 2)).__floor__()
    if basamak:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    else:
        metin = str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    mod, basamak = _hw_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi1, girdi2, yeni1, yeni2 = (_hw_ad(request[alan]) for alan in ("cycle_column",) + _HW_MOD_ALANLARI[mod])
    c_yer = sutun_yeri(sutunlar, girdi1)
    d_yer = sutun_yeri(sutunlar, girdi2)
    if c_yer == d_yer:
        raise ValueError("girdi sutunlari ayni")
    yeni_sutun(sutunlar, yeni1)
    yeni_sutun(sutunlar, yeni2)
    if yeni1 == yeni2:
        raise ValueError("yeni sutunlar ayni")

    yeni = []
    for satir in satirlar:
        tur = _hw_pozitif(satir[c_yer])
        if mod == "headway":
            arac = _hw_arac(satir[d_yer])
            aralik = tur / arac
            sefer = 60 * arac / tur  # kesin aralıktan; yuvarlanmış aralıktan değil
            yeni.append(satir + [_hw_yaz(aralik, basamak), _hw_yaz(sefer, basamak)])
        else:
            hedef = _hw_pozitif(satir[d_yer])
            gerekli = -((-tur / hedef).__floor__())  # tavan(C / H)
            arac_metni = str(gerekli)
            if not ONDALIK_DESENI.fullmatch(arac_metni):
                raise ValueError("aralik disi")
            yeni.append(satir + [arac_metni, _hw_yaz(tur / gerekli, basamak)])
    return {"table": {"columns": sutunlar + [yeni1, yeni2], "rows": yeni}}
