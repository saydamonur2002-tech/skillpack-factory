import re as _re_efa
from fractions import Fraction as _Fraction_efa

_EFA_GAZ_DESENI = _re_efa.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,31}")
_EFA_ZORUNLU = ("table", "activity_column", "key_column", "gases", "factors", "decimals")
_EFA_SECIMLI = ("gwp",)


def _efa_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not all(isinstance(k, str) for k in request):
        raise ValueError("istek alanlari")
    if not set(_EFA_ZORUNLU) <= set(request) <= set(_EFA_ZORUNLU) | set(_EFA_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _efa_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _efa_sayi(metin, sifir_olur):
    """Ondalık metin → kesin Fraction; ≥ 0 (sifir_olur) ya da > 0 koşulu."""
    deger = _Fraction_efa(ondalik(metin))
    if deger < 0 or (deger == 0 and not sifir_olur):
        raise ValueError("aralik disi deger")
    return deger


def _efa_gaz_nesnesi(nesne, gazlar, sifir_olur):
    """Anahtar kümesi gazlar kümesine tam eşit nesne → gaz sırasıyla Fraction listesi."""
    if not isinstance(nesne, dict) or not all(isinstance(k, str) for k in nesne):
        raise ValueError("gaz nesnesi")
    if len(nesne) != len(gazlar) or any(gaz not in nesne for gaz in gazlar):
        raise ValueError("gaz kumesi esit degil")
    return [_efa_sayi(nesne[gaz], sifir_olur) for gaz in gazlar]


def _efa_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _Fraction_efa(1, 2)).__floor__()
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _efa_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    faaliyet_adi, anahtar_adi = _efa_ad(request["activity_column"]), _efa_ad(request["key_column"])
    if faaliyet_adi == anahtar_adi:
        raise ValueError("ayni sutun")
    f_yer = sutun_yeri(sutunlar, faaliyet_adi)
    k_yer = sutun_yeri(sutunlar, anahtar_adi)

    gazlar = request["gases"]
    if not isinstance(gazlar, list) or not gazlar:
        raise ValueError("gazlar")
    for gaz in gazlar:
        if not isinstance(gaz, str) or not _EFA_GAZ_DESENI.fullmatch(gaz):
            raise ValueError("gaz adi")
    if len(set(gazlar)) != len(gazlar):
        raise ValueError("yinelenen gaz")

    faktor_nesnesi = request["factors"]
    if not isinstance(faktor_nesnesi, dict) or not faktor_nesnesi:
        raise ValueError("faktorler")
    faktorler = {}
    for anahtar, nesne in faktor_nesnesi.items():
        if not isinstance(anahtar, str) or not anahtar or anahtar.isspace():
            raise ValueError("faktor anahtari")
        faktorler[anahtar] = _efa_gaz_nesnesi(nesne, gazlar, True)

    gwp = _efa_gaz_nesnesi(request["gwp"], gazlar, False) if "gwp" in request else None

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    yeni_adlar = [gaz + "_kg" for gaz in gazlar] + (["co2e_kg"] if gwp is not None else [])
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutun adlari cakisiyor")

    yeni = []
    for satir in satirlar:
        miktar = _efa_sayi(satir[f_yer], True)
        anahtar = satir[k_yer]
        if anahtar not in faktorler:  # birebir dizgi eşitliği; boş ya da boşluklu hücre hiçbir anahtara eşit olamaz
            raise ValueError("bilinmeyen faktor anahtari")
        emisyonlar = [miktar * faktor for faktor in faktorler[anahtar]]
        sonuc = [_efa_yaz(e, basamak) for e in emisyonlar]
        if gwp is not None:
            sonuc.append(_efa_yaz(sum((e * g for e, g in zip(emisyonlar, gwp)), _Fraction_efa(0)), basamak))
        yeni.append(satir + sonuc)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
