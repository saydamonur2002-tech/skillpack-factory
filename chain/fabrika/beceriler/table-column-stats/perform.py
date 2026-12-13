from decimal import ROUND_HALF_EVEN as _CS_YARIM_CIFT, Context as _CS_Baglam, Decimal as _CS_Ondalik
from fractions import Fraction as _CS_Kesir

_CS_SABIT_ADLAR = ("column", "count", "min", "max", "mean", "stdev")
_CS_B = _CS_Baglam(prec=50, rounding=_CS_YARIM_CIFT, Emin=-999999, Emax=999999)


def _cs_istek_denetle(request, zorunlu, secimli):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cs_kisa(deger):
    """Girdi değeri yuvarlamasız, en kısa biçim: baştaki tam sıfırlar ve sondaki kesir sıfırları atılır, -0 yok."""
    if deger.is_zero():
        return "0"
    metin = format(deger, "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    return metin


def _cs_kesir_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up); -0 yok; 32 tam basamak."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _CS_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim else ""
    metin = f"{isaret}{birim // olcek}" + (f".{birim % olcek:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _cs_ondalik_yaz(deger, basamak):
    try:
        yuvarlanmis = yuvarla(deger, basamak, "half_up")
    except ArithmeticError:
        raise ValueError("aralik disi") from None
    return ondalik_yaz(yuvarlanmis)


def _cs_ozet(degerler, basamak):
    """[count, min, max, mean, stdev] metinleri; degerler: (Decimal, ...) en az bir öğe."""
    n = len(degerler)
    kesirler = [_CS_Kesir(d) for d in degerler]
    mu = sum(kesirler, _CS_Kesir(0)) / n
    satir = [str(n), _cs_kisa(min(degerler)), _cs_kisa(max(degerler)), _cs_kesir_yaz(mu, basamak)]
    if n == 1:
        satir.append("")
    else:
        v = sum(((x - mu) ** 2 for x in kesirler), _CS_Kesir(0)) / (n - 1)
        vd = _CS_B.divide(_CS_Ondalik(v.numerator), _CS_Ondalik(v.denominator))
        satir.append(_cs_ondalik_yaz(_CS_B.sqrt(vd), basamak))
    return satir


def perform(request):
    _cs_istek_denetle(request, ("table", "value_columns", "decimals"), ("group_column",))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    deger_adlari = request["value_columns"]
    if not isinstance(deger_adlari, list) or not deger_adlari:
        raise ValueError("value_columns bos ya da dizi degil")
    deger_adlari = [_cs_ad(ad) for ad in deger_adlari]
    if len(set(deger_adlari)) != len(deger_adlari):
        raise ValueError("yinelenen deger sutunu")
    yerler = [sutun_yeri(sutunlar, ad) for ad in deger_adlari]
    if "group_column" in request:
        grup_adi = _cs_ad(request["group_column"])
        if grup_adi in deger_adlari or grup_adi in _CS_SABIT_ADLAR:
            raise ValueError("gecersiz grup sutunu")
        g_yer = sutun_yeri(sutunlar, grup_adi)
        basliklar = [grup_adi] + list(_CS_SABIT_ADLAR)
    else:
        g_yer = None
        basliklar = list(_CS_SABIT_ADLAR)

    gruplar = {}  # grup → her değer sütunu için Decimal listesi (ilk görülme sırası korunur)
    for satir in satirlar:
        degerler = [ondalik(satir[yer]) for yer in yerler]
        anahtar = satir[g_yer] if g_yer is not None else None
        hedef = gruplar.setdefault(anahtar, [[] for _ in yerler])
        for liste, deger in zip(hedef, degerler):
            liste.append(deger)

    yeni = []
    for anahtar, listeler in gruplar.items():
        for ad, liste in zip(deger_adlari, listeler):
            on = [anahtar] if g_yer is not None else []
            yeni.append(on + [ad] + _cs_ozet(liste, basamak))
    return {"table": {"columns": basliklar, "rows": yeni}}
