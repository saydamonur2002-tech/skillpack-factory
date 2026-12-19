from fractions import Fraction as _UV_Kesir

_UV_ZORUNLU = ("table", "group_column", "thickness_column", "conductivity_column", "rsi", "rse", "decimals")
_UV_SECIMLI = ("carry_columns",)
_UV_CIKIS_ADLARI = ("r_total", "u_value")


def _uv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_UV_ZORUNLU) <= set(request) <= set(_UV_ZORUNLU) | set(_UV_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _uv_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _uv_direnc(metin):
    """Yüzey direnci: ondalık metin, ≥ 0 → kesin kesir."""
    deger = _UV_Kesir(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif yuzey direnci")
    return deger


def _uv_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım ≤ 32 basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _UV_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if len(str(tam)) > 32:
        raise ValueError("aralik disi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _uv_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    grup_adi = _uv_ad(request["group_column"])
    hesap_adlari = (grup_adi, _uv_ad(request["thickness_column"]), _uv_ad(request["conductivity_column"]))
    if len(set(hesap_adlari)) != 3:
        raise ValueError("hesap sutunlari ayni")
    g_yer, d_yer, l_yer = (sutun_yeri(sutunlar, ad) for ad in hesap_adlari)
    rsi, rse = _uv_direnc(request["rsi"]), _uv_direnc(request["rse"])
    tasinan = request.get("carry_columns", [])
    if not isinstance(tasinan, list):
        raise ValueError("carry_columns dizi degil")
    tasinan = [_uv_ad(ad) for ad in tasinan]
    if len(set(tasinan)) != len(tasinan) or any(ad in hesap_adlari for ad in tasinan):
        raise ValueError("tasinan sutunlar")
    t_yerler = [sutun_yeri(sutunlar, ad) for ad in tasinan]
    if any(ad in _UV_CIKIS_ADLARI for ad in [grup_adi] + tasinan):
        raise ValueError("cikis adi cakisiyor")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    gruplar = {}  # anahtar → [taşınan hücreler, Σ d/λ]; ilk görülme sırası korunur
    for satir in satirlar:
        anahtar = satir[g_yer]
        if not anahtar:
            raise ValueError("bos grup anahtari")
        kalinlik, iletkenlik = _UV_Kesir(ondalik(satir[d_yer])), _UV_Kesir(ondalik(satir[l_yer]))
        if not kalinlik > 0 or not iletkenlik > 0:
            raise ValueError("kalinlik ya da iletkenlik")
        hucreler = [satir[yer] for yer in t_yerler]
        grup = gruplar.get(anahtar)
        if grup is None:
            gruplar[anahtar] = [hucreler, kalinlik / iletkenlik]
            continue
        if grup[0] != hucreler:
            raise ValueError("tasinan deger grup icinde farkli")
        grup[1] += kalinlik / iletkenlik

    yeni = []
    for anahtar, (hucreler, toplam) in gruplar.items():
        direnc = rsi + toplam + rse
        yeni.append([anahtar] + hucreler + [_uv_yaz(direnc, basamak), _uv_yaz(1 / direnc, basamak)])
    return {"table": {"columns": [grup_adi] + tasinan + list(_UV_CIKIS_ADLARI), "rows": yeni}}
