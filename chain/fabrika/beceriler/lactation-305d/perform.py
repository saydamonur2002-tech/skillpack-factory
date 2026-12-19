from fractions import Fraction as _LakKesir

_LAK_ALANLAR = ("table", "dim_column", "yield_column", "group_columns", "lactation_length", "decimals")
_LAK_SABIT_ADLAR = ("total_yield", "test_count", "first_dim", "last_dim")


def _lak_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_LAK_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _lak_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _lak_tam(metin, en_az):
    """Ondalık metin → tam sayı değerli kesin değer (≥ en_az); `10.0` = 10, `045` = 45."""
    deger = _LakKesir(ondalik(metin))
    if deger.denominator != 1 or deger < en_az:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _lak_toplam(kayitlar, uzunluk):
    """Kontrol aralığı yöntemi: f'nin 0'dan L'ye integrali (ilk/son kontrol sabit, arası doğrusal)."""
    d1, y1 = kayitlar[0]
    if uzunluk <= d1:
        return y1 * uzunluk
    toplam = y1 * d1
    for (da, ya), (db, yb) in zip(kayitlar, kayitlar[1:]):
        if db <= uzunluk:
            toplam += (ya + yb) / 2 * (db - da)
        else:  # da < L < db: L'deki aradeğere kadar yamuk; sonraki kayıtlar etkisiz
            y_l = ya + (yb - ya) * (uzunluk - da) / (db - da)
            return toplam + (ya + y_l) / 2 * (uzunluk - da)
    dn, yn = kayitlar[-1]
    return toplam + yn * (uzunluk - dn)


def _lak_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım en çok 32 basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _LakKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _lak_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    gun_adi, verim_adi = _lak_ad(request["dim_column"]), _lak_ad(request["yield_column"])
    if gun_adi == verim_adi:
        raise ValueError("dim ve verim ayni sutun")
    g_yer = sutun_yeri(sutunlar, gun_adi)
    v_yer = sutun_yeri(sutunlar, verim_adi)
    grup_adlari = request["group_columns"]
    if not isinstance(grup_adlari, list):
        raise ValueError("group_columns dizi degil")
    grup_adlari = [_lak_ad(ad) for ad in grup_adlari]
    if len(set(grup_adlari)) != len(grup_adlari):
        raise ValueError("yinelenen grup sutunu")
    if any(ad in (gun_adi, verim_adi) or ad in _LAK_SABIT_ADLAR for ad in grup_adlari):
        raise ValueError("grup sutunu cakisiyor")
    grup_yerleri = [sutun_yeri(sutunlar, ad) for ad in grup_adlari]
    uzunluk_metni = request["lactation_length"]
    if not isinstance(uzunluk_metni, str):
        raise ValueError("lactation_length metin degil")
    uzunluk = _lak_tam(uzunluk_metni, 1)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    gruplar = {}  # anahtar → [(DIM, verim), ...]; ilk görülme sırası (dict ekleme sırası)
    for satir in satirlar:
        gun = _lak_tam(satir[g_yer], 1)
        verim = _LakKesir(ondalik(satir[v_yer]))
        if verim < 0:
            raise ValueError("negatif verim")
        kayitlar = gruplar.setdefault(tuple(satir[yer] for yer in grup_yerleri), [])
        if kayitlar and gun <= kayitlar[-1][0]:
            raise ValueError("DIM kesin artan degil")
        kayitlar.append((gun, verim))

    yeni = []
    for anahtar, kayitlar in gruplar.items():
        yeni.append(list(anahtar) + [_lak_yaz(_lak_toplam(kayitlar, uzunluk), basamak), str(len(kayitlar)),
                                     str(kayitlar[0][0].numerator), str(kayitlar[-1][0].numerator)])
    return {"table": {"columns": grup_adlari + list(_LAK_SABIT_ADLAR), "rows": yeni}}
