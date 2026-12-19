from fractions import Fraction as _EhcKesir

_EHC_ALANLAR = ("table", "passengers_column", "floors_column", "floor_height_column", "speed_column",
                "cars_column", "stop_time_s", "passenger_time_s", "decimals")
_EHC_ROLLER = ("passengers_column", "floors_column", "floor_height_column", "speed_column", "cars_column")
_EHC_YENI_ADLAR = ("rtt_s", "interval_s", "hc5")
_EHC_TAM_SINIR = 10 ** 32


def _ehc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_EHC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ehc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ehc_kesir(metin):
    """Ondalık metin → kesin Fraction (desen tablo.py'deki ondalik ile denetlenir)."""
    return _EhcKesir(ondalik(metin))


def _ehc_tam(metin, alt, ust=None):
    """Değerce tam sayı olan ondalık metin → int, alt ≤ değer (≤ ust)."""
    deger = _ehc_kesir(metin)
    if deger.denominator != 1:
        raise ValueError("tam sayi degil")
    deger = deger.numerator
    if deger < alt or (ust is not None and deger > ust):
        raise ValueError("aralik disi")
    return deger


def _ehc_pozitif(metin):
    deger = _ehc_kesir(metin)
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _ehc_yaz(deger, basamak):
    """Kesin pozitif değer → `basamak` kesir basamağı, half_up; tam kısım ≥ 10^32 ise ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _EhcKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam < 0 or tam >= _EHC_TAM_SINIR:
        raise ValueError("32 tam basamak siniri")
    if basamak == 0:
        return str(tam)
    return f"{tam}.{kesir:0{basamak}d}"


def _ehc_hesap(yolcu, kat, kat_h, hiz, adet, t_s, t_p):
    """(RTT, aralık, HC5) kesin Fraction olarak; S ve H Bassett Jones / beklenen en büyük kat formülleri."""
    payda = kat ** yolcu
    durak = _EhcKesir(payda - (kat - 1) ** yolcu, kat ** (yolcu - 1))  # S = N·(1 − (1 − 1/N)^P)
    donus = kat - _EhcKesir(sum(i ** yolcu for i in range(1, kat)), payda)  # H = N − Σ (i/N)^P
    rtt = 2 * donus * (kat_h / hiz) + (durak + 1) * t_s + 2 * yolcu * t_p
    if rtt <= 0:
        raise ValueError("rtt pozitif degil")
    return rtt, rtt / adet, _EhcKesir(300 * yolcu * adet) / rtt


def perform(request):
    _ehc_istek_denetle(request)
    t_s = _ehc_kesir(request["stop_time_s"])
    t_p = _ehc_kesir(request["passenger_time_s"])
    if t_s < 0 or t_p < 0:
        raise ValueError("negatif sure")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_ehc_ad(request[rol]) for rol in _EHC_ROLLER]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki rolde")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    for sabit in _EHC_YENI_ADLAR:
        yeni_sutun(sutunlar, sabit)
    p_yer, n_yer, h_yer, v_yer, l_yer = yerler

    yeni = []
    for satir in satirlar:
        yolcu = _ehc_tam(satir[p_yer], 1, 100)
        kat = _ehc_tam(satir[n_yer], 1, 200)
        kat_h = _ehc_pozitif(satir[h_yer])
        hiz = _ehc_pozitif(satir[v_yer])
        adet = _ehc_tam(satir[l_yer], 1)
        degerler = _ehc_hesap(yolcu, kat, kat_h, hiz, adet, t_s, t_p)
        yeni.append(satir + [_ehc_yaz(deger, basamak) for deger in degerler])
    return {"table": {"columns": sutunlar + list(_EHC_YENI_ADLAR), "rows": yeni}}
