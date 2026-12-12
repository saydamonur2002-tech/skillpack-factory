from fractions import Fraction as _BA_Kesir

_BA_PI = _BA_Kesir("3.14159265358979323846")  # sözleşmedeki sabit π, kesin kesir
_BA_GIRDILER = ("thickness", "angle", "inner_radius", "k_factor", "flange_1", "flange_2")
_BA_CIKTILAR = ("bend_allowance_mm", "flat_length_mm")


def _ba_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ba_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ba_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("decimals")
    return deger


def _ba_deger(alan, metin):
    """Ondalık metin → kesin kesir; alanın değer kuralı denetlenir (-0 sıfırdır)."""
    deger = _BA_Kesir(ondalik(metin))
    if alan == "thickness":
        gecerli = deger > 0
    elif alan == "angle":
        gecerli = 0 < deger <= 180
    elif alan == "k_factor":
        gecerli = 0 <= deger <= 1
    else:  # inner_radius, flange_1, flange_2
        gecerli = deger >= 0
    if not gecerli:
        raise ValueError(alan + " aralik disi")
    return deger


def _ba_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _BA_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim else ""
    metin = f"{isaret}{birim // olcek}" + (f".{birim % olcek:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ba_istek_denetle(request, ("table",) + _BA_GIRDILER + ("decimals",))
    basamak = _ba_basamak(request["decimals"])
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _BA_CIKTILAR:
        yeni_sutun(sutunlar, ad)
    kaynaklar, adlar = {}, []  # alan → ("column", yer) | ("constant", değer)
    for alan in _BA_GIRDILER:
        d = request[alan]
        if not isinstance(d, dict) or len(d) != 1:
            raise ValueError(alan + " tam olarak bir alan")
        if "column" in d:
            adlar.append(_ba_ad(d["column"]))
            kaynaklar[alan] = ("column", sutun_yeri(sutunlar, d["column"]))
        elif "constant" in d:
            kaynaklar[alan] = ("constant", _ba_deger(alan, d["constant"]))
        else:
            raise ValueError(alan + " alani")
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")

    yeni = []
    for satir in satirlar:
        v = {}
        for alan in _BA_GIRDILER:
            tur, bilgi = kaynaklar[alan]
            v[alan] = _ba_deger(alan, satir[bilgi]) if tur == "column" else bilgi
        ba = v["angle"] * _BA_PI / 180 * (v["inner_radius"] + v["k_factor"] * v["thickness"])
        acinim = v["flange_1"] + v["flange_2"] + ba
        yeni.append(satir + [_ba_yaz(ba, basamak), _ba_yaz(acinim, basamak)])
    return {"table": {"columns": sutunlar + list(_BA_CIKTILAR), "rows": yeni}}
