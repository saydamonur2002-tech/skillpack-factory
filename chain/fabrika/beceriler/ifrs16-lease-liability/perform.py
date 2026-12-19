import re as _kl_re
from fractions import Fraction as _KlKesir

_KL_ALANLAR = ("table", "period_column", "payment_column", "period_rate", "timing", "opening_column",
               "interest_column", "closing_column", "discount_factor_column", "decimals", "factor_decimals")
_KL_DONEM_DESENI = _kl_re.compile(r"[1-9][0-9]*")
_KL_EN_COK_DONEM = 600


def _kl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_KL_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _kl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _kl_basamak(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("basamak")
    return deger


def _kl_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak, -0 yok."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _KlKesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim else ""
    metin = f"{isaret}{birim // olcek}" + (f".{birim % olcek:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):  # 32 tam basamak sınırı
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _kl_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    donem_adi = _kl_ad(request["period_column"])
    odeme_adi = _kl_ad(request["payment_column"])
    if donem_adi == odeme_adi:
        raise ValueError("donem ve odeme sutunu ayni")
    d_yer = sutun_yeri(sutunlar, donem_adi)
    o_yer = sutun_yeri(sutunlar, odeme_adi)
    yeni_adlar = [_kl_ad(request[alan]) for alan in
                  ("opening_column", "interest_column", "closing_column", "discount_factor_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutun adlari ayni")
    oran_metni = request["period_rate"]
    if not isinstance(oran_metni, str):
        raise ValueError("oran dizgi degil")
    oran = _KlKesir(ondalik(oran_metni))
    if not 0 <= oran <= 1:
        raise ValueError("oran aralik disi")
    zaman = request["timing"]
    if not isinstance(zaman, str) or zaman not in ("end", "start"):
        raise ValueError("timing")
    basamak = _kl_basamak(request["decimals"], 0, 8)
    f_basamak = _kl_basamak(request["factor_decimals"], 1, 8)

    if len(satirlar) > _KL_EN_COK_DONEM:
        raise ValueError("cok fazla donem")
    odemeler = []
    for sira, satir in enumerate(satirlar, start=1):
        donem = satir[d_yer]
        if not _KL_DONEM_DESENI.fullmatch(donem) or donem != str(sira):
            raise ValueError("donem sirasi")
        odeme = _KlKesir(ondalik(satir[o_yer]))
        if odeme < 0:
            raise ValueError("negatif odeme")
        odemeler.append(odeme)

    v = 1 / (1 + oran)
    kaydirma = 1 if zaman == "end" else 0  # ödemeye uygulanan v üssü: t (end) ya da t-1 (start)
    faktorler = []
    carpan = v ** kaydirma
    for _ in odemeler:
        faktorler.append(carpan)
        carpan *= v
    acilis = sum((p * f for p, f in zip(odemeler, faktorler)), _KlKesir(0))

    yeni = []
    for satir, odeme, faktor in zip(satirlar, odemeler, faktorler):
        if zaman == "end":
            faiz = acilis * oran
            kapanis = acilis + faiz - odeme
        else:
            faiz = (acilis - odeme) * oran
            kapanis = acilis - odeme + faiz
        yeni.append(satir + [_kl_yaz(acilis, basamak), _kl_yaz(faiz, basamak), _kl_yaz(kapanis, basamak),
                             _kl_yaz(faktor, f_basamak)])
        acilis = kapanis
    if acilis != 0:
        raise ArithmeticError("son kapanis sifir degil")  # kesin hesapta olamaz
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
