from fractions import Fraction as _ThiKesir

_THI_ALANLAR = ("table", "temperature_column", "humidity_column", "decimals")
_THI_SUTUN = "thi"
_THI_K18 = _ThiKesir("1.8")
_THI_K32 = _ThiKesir(32)
_THI_K055 = _ThiKesir("0.55")
_THI_K0055 = _ThiKesir("0.0055")
_THI_K26 = _ThiKesir(26)


def _thi_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_THI_ALANLAR):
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


def _thi_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _thi_sayi(metin, alt, ust):
    """Ondalık metin → kesin kesir; desen ve [alt, ust] (iki uç dahil) denetlenir."""
    deger = _ThiKesir(ondalik(metin))
    if not alt <= deger <= ust:
        raise ValueError("aralik disi")
    return deger


def _thi_yaz(deger, basamak):
    """Kesin kesir → half_up (sıfırdan uzağa) yuvarlanmış metin; -0 yazılmaz, 32 tam basamak sınırı ondalik_yaz'da."""
    olcekli = abs(deger) * 10 ** basamak
    tam = (olcekli + _ThiKesir(1, 2)).__floor__()
    if deger < 0:
        tam = -tam
    return ondalik_yaz(Decimal(tam).scaleb(-basamak, context=BAGLAM))


def perform(request):
    _thi_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    t_adi = _thi_ad(request["temperature_column"])
    rh_adi = _thi_ad(request["humidity_column"])
    if t_adi == rh_adi:
        raise ValueError("ayni sutun")
    t_yer = sutun_yeri(sutunlar, t_adi)
    rh_yer = sutun_yeri(sutunlar, rh_adi)
    yeni_sutun(sutunlar, _THI_SUTUN)
    basamak = request["decimals"]
    yeni = []
    for satir in satirlar:
        t = _thi_sayi(satir[t_yer], -60, 60)
        rh = _thi_sayi(satir[rh_yer], 0, 100)
        thi = (_THI_K18 * t + _THI_K32) - (_THI_K055 - _THI_K0055 * rh) * (_THI_K18 * t - _THI_K26)
        yeni.append(satir + [_thi_yaz(thi, basamak)])
    return {"table": {"columns": sutunlar + [_THI_SUTUN], "rows": yeni}}
