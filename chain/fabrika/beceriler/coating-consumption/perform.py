from fractions import Fraction as _CcKesir

_CC_SONUC_ADLARI = ("spread_rate_m2_per_l", "coating_l")


def _cc_istek_denetle(request, zorunlu, secimli=()):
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


def _cc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cc_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Fraction); başka biçim ValueError."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _cc_ad(deger["column"])
    if "constant" in deger:
        return "constant", _CcKesir(ondalik(deger["constant"]))
    raise ValueError("bilinmeyen kaynak alani")


def _cc_kat(deger):
    if deger.denominator != 1 or deger < 1:
        raise ValueError("kat sayisi tam ve >= 1 olmali")
    return deger


def _cc_pozitif(deger):
    if deger <= 0:
        raise ValueError("pozitif olmali")
    return deger


def _cc_yuzde(deger):
    if not 0 < deger <= 100:
        raise ValueError("yuzde 0 < x <= 100 olmali")
    return deger


def _cc_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağına half_up; her zaman tam o kadar basamak, 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CcKesir(1, 2)).__floor__()
    if basamak:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    else:
        metin = str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cc_istek_denetle(request, ("table", "area_column", "coats", "film_thickness", "film_basis",
                                "solids_percent", "decimals"), ("efficiency",))
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _CC_SONUC_ADLARI:
        yeni_sutun(sutunlar, sabit)

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    temel = request["film_basis"]
    if not isinstance(temel, str) or temel not in ("dry", "wet"):
        raise ValueError("gecersiz film_basis")

    alan_adi = _cc_ad(request["area_column"])
    kaynaklar = {
        "coats": (_cc_kaynak(request["coats"]), _cc_kat),
        "film": (_cc_kaynak(request["film_thickness"]), _cc_pozitif),
        "solids": (_cc_kaynak(request["solids_percent"]), _cc_yuzde),
        "eff": (_cc_kaynak(request["efficiency"]) if "efficiency" in request else ("constant", _CcKesir(100)),
                _cc_yuzde),
    }
    adlar = [alan_adi] + [deger for (tur, deger), _ in kaynaklar.values() if tur == "column"]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")

    alan_yer = sutun_yeri(sutunlar, alan_adi)
    okuyucular = {}  # anahtar → (sütun yeri ya da None, denetlenmiş sabit, denetçi)
    for anahtar, ((tur, deger), denetci) in kaynaklar.items():
        if tur == "column":
            okuyucular[anahtar] = (sutun_yeri(sutunlar, deger), None, denetci)
        else:
            okuyucular[anahtar] = (None, denetci(deger), denetci)

    def oku(satir, anahtar):
        yer, sabit, denetci = okuyucular[anahtar]
        if yer is None:
            return sabit
        return denetci(_CcKesir(ondalik(satir[yer])))

    yeni = []
    for satir in satirlar:
        alan = _cc_pozitif(_CcKesir(ondalik(satir[alan_yer])))
        kat = oku(satir, "coats")
        kalinlik = oku(satir, "film")
        kati = oku(satir, "solids")
        verim = oku(satir, "eff")
        dft = kalinlik if temel == "dry" else kalinlik * kati / 100
        yayilim = 10 * kati / dft
        miktar = alan * kat * dft / (10 * kati) * 100 / verim
        yeni.append(satir + [_cc_yaz(yayilim, basamak), _cc_yaz(miktar, basamak)])
    return {"table": {"columns": sutunlar + list(_CC_SONUC_ADLARI), "rows": yeni}}
