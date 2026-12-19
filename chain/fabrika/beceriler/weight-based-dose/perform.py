import re as _re_wbd
from fractions import Fraction as _Kesir_wbd

_WBD_ALANLAR = ("table", "weight_column", "dose_per_kg_column", "doses_per_day_column", "max_single_column",
                "single_dose_column", "daily_dose_column", "flag_column", "decimals")
_WBD_SAYI_DESENI = _re_wbd.compile(r"[1-9][0-9]?")
_WBD_SINIR = 10 ** 32


def _wbd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_WBD_ALANLAR):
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
        raise ValueError("decimals")


def _wbd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _wbd_kesir(metin):
    """Ondalık metin → kesin kesir; desen tablo.py'deki ONDALIK_DESENI."""
    if not isinstance(metin, str) or not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("ondalik degil")
    return _Kesir_wbd(metin)


def _wbd_kez(metin):
    """Günlük doz sayısı: tam olarak "1" … "24"."""
    if not isinstance(metin, str) or not _WBD_SAYI_DESENI.fullmatch(metin) or int(metin) > 24:
        raise ValueError("gunluk doz sayisi")
    return int(metin)


def _wbd_yaz(deger, basamak):
    """Kesin, sıfır ya da artı kesir → half_up ile tam `basamak` kesir basamaklı metin; ≥ 10^32 ValueError."""
    olcek = 10 ** basamak
    tam = (deger * olcek * 2 + 1) // 2  # deger ≥ 0 için tam yarıda sıfırdan uzağa
    if tam >= _WBD_SINIR * olcek:
        raise ValueError("32 tam basamak asildi")
    tam_kisim, kesir_kisim = divmod(tam, olcek)
    if basamak == 0:
        return str(tam_kisim)
    return str(tam_kisim) + "." + str(kesir_kisim).zfill(basamak)


def perform(request):
    _wbd_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_wbd_ad(request[alan]) for alan in
                    ("weight_column", "dose_per_kg_column", "doses_per_day_column", "max_single_column")]
    if len(set(girdi_adlari)) != 4:
        raise ValueError("girdi sutunlari ayni")
    w_yer, k_yer, n_yer, m_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    cikti_adlari = [_wbd_ad(request[alan]) for alan in ("single_dose_column", "daily_dose_column", "flag_column")]
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)
    if len(set(cikti_adlari)) != 3:
        raise ValueError("cikti sutunlari ayni")

    yeni = []
    for satir in satirlar:
        kilo = _wbd_kesir(satir[w_yer])
        if not 0 < kilo <= 500:
            raise ValueError("kilo araligi")
        kilo_basina = _wbd_kesir(satir[k_yer])
        if kilo_basina < 0:
            raise ValueError("kilo basina doz eksi")
        kez = _wbd_kez(satir[n_yer])
        ust = _wbd_kesir(satir[m_yer])
        if not ust > 0:
            raise ValueError("ust sinir")
        tek = kilo * kilo_basina
        gunluk = tek * kez
        isaret = "over" if tek > ust else "ok"
        yeni.append(satir + [_wbd_yaz(tek, basamak), _wbd_yaz(gunluk, basamak), isaret])
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
