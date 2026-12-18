from fractions import Fraction as _SfsKesir

_SFS_ZORUNLU = ("table", "ref_consumption_column", "ref_speed_column", "speed_column", "exponent",
                "daily_column", "decimals")
_SFS_MESAFE = ("distance_column", "days_column", "voyage_column")


def _sfs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if anahtarlar != set(_SFS_ZORUNLU) and anahtarlar != set(_SFS_ZORUNLU) | set(_SFS_MESAFE):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sfs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sfs_tam(deger, alt, ust):
    """JSON tam sayısı (bool ve kayan nokta değil), alt ≤ değer ≤ ust."""
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _sfs_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("negatif deger")
    olcek = 10 ** basamak
    birim = (deger * olcek + _SfsKesir(1, 2)).__floor__()
    if basamak == 0:
        metin = str(birim)
    else:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _sfs_istek_denetle(request)
    mesafeli = "distance_column" in request
    us = _sfs_tam(request["exponent"], 2, 4)
    basamak = _sfs_tam(request["decimals"], 0, 8)
    sutunlar, satirlar = tablo_ac(request["table"])

    girdi_adlari = [_sfs_ad(request["ref_consumption_column"]), _sfs_ad(request["ref_speed_column"]),
                    _sfs_ad(request["speed_column"])]
    yeni_adlar = [_sfs_ad(request["daily_column"])]
    if mesafeli:
        girdi_adlari.append(_sfs_ad(request["distance_column"]))
        yeni_adlar += [_sfs_ad(request["days_column"]), _sfs_ad(request["voyage_column"])]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutunlar ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        ref_tuketim, ref_hiz, hiz = (_SfsKesir(ondalik(satir[yer])) for yer in yerler[:3])
        if ref_tuketim <= 0 or ref_hiz <= 0 or hiz <= 0:
            raise ValueError("pozitif degil")
        gunluk = ref_tuketim * (hiz / ref_hiz) ** us
        ekler = [_sfs_yaz(gunluk, basamak)]
        if mesafeli:
            mesafe = _SfsKesir(ondalik(satir[yerler[3]]))
            if mesafe < 0:
                raise ValueError("negatif mesafe")
            gun = mesafe / (hiz * 24)
            ekler += [_sfs_yaz(gun, basamak), _sfs_yaz(gunluk * gun, basamak)]
        yeni.append(satir + ekler)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
