from fractions import Fraction as _Fraction_stm

_STM_SABIT_ADLAR = ("total_water", "tank_count", "product_per_full_tank", "product_last_tank")
_STM_ALANLAR = ("table", "area_column", "rate_column", "volume_column", "tank_volume", "decimals")
_STM_SINIR = 10 ** 32


def _stm_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_STM_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _stm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _stm_sayi(metin):
    """Ondalık metin → kesin Fraction (desen tablo.py'deki ondalik ile denetlenir)."""
    return _Fraction_stm(ondalik(metin))


def _stm_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up); 32 tam basamak sınırı."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    olcek = 10 ** basamak
    birim = (deger * olcek + _Fraction_stm(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= _STM_SINIR:
        raise ValueError("32 tam basamak asildi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _stm_istek_denetle(request)
    ondalik_sayi = request["decimals"]
    if type(ondalik_sayi) is not int or not 0 <= ondalik_sayi <= 8:
        raise ValueError("decimals")
    tank = _stm_sayi(request["tank_volume"])
    if tank <= 0:
        raise ValueError("tank hacmi pozitif degil")
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _STM_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    adlar = [_stm_ad(request[alan]) for alan in ("area_column", "rate_column", "volume_column")]
    if len(set(adlar)) != 3:
        raise ValueError("girdi sutun adlari ayni")
    a_yer, r_yer, v_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    yeni = []
    for satir in satirlar:
        alan = _stm_sayi(satir[a_yer])
        doz = _stm_sayi(satir[r_yer])
        hacim = _stm_sayi(satir[v_yer])
        if alan < 0 or doz < 0:
            raise ValueError("negatif alan ya da doz")
        if hacim <= 0:
            raise ValueError("hacim pozitif degil")
        su = alan * hacim
        tank_sayisi = -((-su / tank).__floor__())  # tavan; su = 0 → 0, tam kat → su / tank
        if tank_sayisi >= _STM_SINIR:
            raise ValueError("32 tam basamak asildi")
        dolu = doz * tank / hacim
        if tank_sayisi == 0:
            son = _Fraction_stm(0)
        else:
            son = doz * (su - (tank_sayisi - 1) * tank) / hacim
        yeni.append(list(satir) + [_stm_yaz(su, ondalik_sayi), str(tank_sayisi),
                                   _stm_yaz(dolu, ondalik_sayi), _stm_yaz(son, ondalik_sayi)])
    return {"table": {"columns": sutunlar + list(_STM_SABIT_ADLAR), "rows": yeni}}
