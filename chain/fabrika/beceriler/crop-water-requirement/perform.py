from fractions import Fraction as _CWR_Kesir

_CWR_ALANLAR = ("table", "et0_column", "kc_column", "effective_rainfall_column", "decimals")
_CWR_SABIT_ADLAR = ("etc", "net_irrigation")


def _cwr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CWR_ALANLAR):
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


def _cwr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cwr_sayi(metin):
    """Ondalık metin → kesin kesir; desen dışı ya da eksi (−0 hariç) değer ValueError."""
    deger = _CWR_Kesir(ondalik(metin))
    if deger < 0:
        raise ValueError("eksi deger")
    return deger


def _cwr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CWR_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cwr_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_cwr_ad(request[alan]) for alan in ("et0_column", "kc_column", "effective_rainfall_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun iki parametrede")
    for sabit in _CWR_SABIT_ADLAR:
        yeni_sutun(sutunlar, sabit)
    e_yer, k_yer, p_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    yeni = []
    for satir in satirlar:
        et0, kc, pe = _cwr_sayi(satir[e_yer]), _cwr_sayi(satir[k_yer]), _cwr_sayi(satir[p_yer])
        etc = et0 * kc
        fark = etc - pe
        net = fark if fark > 0 else _CWR_Kesir(0)
        yeni.append(satir + [_cwr_yaz(etc, basamak), _cwr_yaz(net, basamak)])
    return {"table": {"columns": sutunlar + list(_CWR_SABIT_ADLAR), "rows": yeni}}
