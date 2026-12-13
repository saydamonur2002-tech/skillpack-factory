from fractions import Fraction as _WB_Kesir

_WB_ALANLAR = ("table", "system_input_column", "billed_authorized_column", "unbilled_authorized_column",
               "apparent_losses_column", "decimals")
_WB_SABIT_ADLAR = ("nrw", "nrw_percent", "water_losses", "real_losses")


def _wb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_WB_ALANLAR):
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
    return basamak


def _wb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _wb_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; desen dışı ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _WB_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + str(birim // olcek)
    if basamak:
        metin += f".{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _wb_hacim(metin):
    deger = _WB_Kesir(ondalik(metin))
    if deger < 0:
        raise ValueError("eksi hacim")
    return deger


def perform(request):
    basamak = _wb_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_wb_ad(request[alan]) for alan in _WB_ALANLAR[1:5]]
    if len(set(adlar)) != 4:
        raise ValueError("girdi sutun adlari ayni")
    for sabit in _WB_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    g_yer, f_yer, u_yer, a_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    yeni = []
    for satir in satirlar:
        giren, faturali, faturasiz, gorunur = (_wb_hacim(satir[yer]) for yer in (g_yer, f_yer, u_yer, a_yer))
        nrw = giren - faturali
        su_kaybi = giren - (faturali + faturasiz)
        fiziki = su_kaybi - gorunur
        if fiziki < 0:
            raise ValueError("eksi fiziki kayip")
        yuzde = "" if giren == 0 else _wb_yaz(nrw / giren * 100, basamak)
        yeni.append(satir + [_wb_yaz(nrw, basamak), yuzde, _wb_yaz(su_kaybi, basamak), _wb_yaz(fiziki, basamak)])
    return {"table": {"columns": sutunlar + list(_WB_SABIT_ADLAR), "rows": yeni}}
