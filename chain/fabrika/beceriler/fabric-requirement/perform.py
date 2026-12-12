from fractions import Fraction as _FrKesir

_FR_ALANLAR = ("table", "marker_length_column", "plies_column", "width_cm", "gsm", "waste_percent")
_FR_CIKIS = ("fabric_m", "fabric_kg")


def _fr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_FR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _fr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _fr_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Decimal); başka biçim ValueError."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _fr_ad(deger["column"])
    if "constant" in deger:
        return "constant", ondalik(deger["constant"])
    raise ValueError("bilinmeyen kaynak alani")


def _fr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _FrKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return f"{tam}.{kesir:0{basamak}d}"


def _fr_boy(d):
    if not d > 0:
        raise ValueError("pastal boyu > 0 degil")
    return _FrKesir(d)


def _fr_kat(d):
    if d != d.to_integral_value(context=BAGLAM) or not d >= 1:
        raise ValueError("kat sayisi tam ve >= 1 degil")
    return _FrKesir(d)


def _fr_pozitif(d):
    if not d > 0:
        raise ValueError("> 0 degil")
    return _FrKesir(d)


def _fr_fire(d):
    if not 0 <= d <= 100:
        raise ValueError("fire 0-100 disi")
    return _FrKesir(d)


def perform(request):
    _fr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _FR_CIKIS:  # sabit adlı çıkış sütunları girdide yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)

    boy_adi, kat_adi = _fr_ad(request["marker_length_column"]), _fr_ad(request["plies_column"])
    adlar = [boy_adi, kat_adi]
    # (sütun yeri ya da None, sabit kesir ya da None, doğrulayıcı)
    kaynaklar = [(sutun_yeri(sutunlar, boy_adi), None, _fr_boy), (sutun_yeri(sutunlar, kat_adi), None, _fr_kat)]
    for alan, dogrula in (("width_cm", _fr_pozitif), ("gsm", _fr_pozitif), ("waste_percent", _fr_fire)):
        tur, deger = _fr_kaynak(request[alan])
        if tur == "column":
            adlar.append(deger)
            kaynaklar.append((sutun_yeri(sutunlar, deger), None, dogrula))
        else:
            kaynaklar.append((None, dogrula(deger), dogrula))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari farkli degil")

    yeni = []
    for satir in satirlar:
        boy, kat, en, gramaj, fire = (dogrula(ondalik(satir[yer])) if yer is not None else sabit
                                      for yer, sabit, dogrula in kaynaklar)
        metre = boy * kat * (1 + fire / 100)
        kilo = metre * (en / 100) * gramaj / 1000
        yeni.append(satir + [_fr_yaz(metre, 2), _fr_yaz(kilo, 3)])
    return {"table": {"columns": sutunlar + list(_FR_CIKIS), "rows": yeni}}
