from fractions import Fraction as _SW_Kesir

_SW_PI = _SW_Kesir("3.14159265358979323846")  # sözleşmedeki sabit π, kesin kesir
_SW_B_GEREKMEZ = ("round_bar", "square_bar")
_SW_B_GEREKIR = ("rect_bar", "round_tube", "plate")


def _sw_istek_denetle(request, zorunlu, secimli=()):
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


def _sw_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sw_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("decimals")
    return deger


def _sw_pozitif(metin):
    """Ondalık metin → kesin kesir, > 0 ( -0 sıfırdır, geçmez)."""
    deger = _SW_Kesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _sw_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _SW_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim else ""
    metin = f"{isaret}{birim // olcek}" + (f".{birim % olcek:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _sw_istek_denetle(request, ("table", "shape_column", "dim_a_column", "length_column", "density",
                                "output_column", "decimals"), ("dim_b_column",))
    basamak = _sw_basamak(request["decimals"])
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_sw_ad(request["shape_column"]), _sw_ad(request["dim_a_column"]), _sw_ad(request["length_column"])]
    b_var = "dim_b_column" in request
    if b_var:
        adlar.append(_sw_ad(request["dim_b_column"]))
    yogunluk = request["density"]
    if not isinstance(yogunluk, dict) or len(yogunluk) != 1:
        raise ValueError("density tam olarak bir alan")
    if "column" in yogunluk:
        adlar.append(_sw_ad(yogunluk["column"]))
        sabit = None
    elif "constant" in yogunluk:
        sabit = _sw_pozitif(yogunluk["constant"])
    else:
        raise ValueError("density alani")
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")
    cikti = _sw_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti)
    p_yer = sutun_yeri(sutunlar, request["shape_column"])
    a_yer = sutun_yeri(sutunlar, request["dim_a_column"])
    l_yer = sutun_yeri(sutunlar, request["length_column"])
    b_yer = sutun_yeri(sutunlar, request["dim_b_column"]) if b_var else None
    y_yer = sutun_yeri(sutunlar, yogunluk["column"]) if sabit is None else None

    yeni = []
    for satir in satirlar:
        profil = satir[p_yer]
        a = _sw_pozitif(satir[a_yer])
        if profil in _SW_B_GEREKMEZ:
            if b_yer is not None and satir[b_yer] != "":
                raise ValueError("kullanilmayan b bos degil")
            alan = _SW_PI * a * a / 4 if profil == "round_bar" else a * a
        elif profil in _SW_B_GEREKIR:
            if b_yer is None:
                raise ValueError("b gerekli")
            b = _sw_pozitif(satir[b_yer])
            if profil == "round_tube":
                if not 2 * b < a:
                    raise ValueError("et kalinligi cok buyuk")
                alan = _SW_PI * b * (a - b)
            else:
                alan = a * b
        else:
            raise ValueError("bilinmeyen profil")
        boy = _sw_pozitif(satir[l_yer])
        rho = sabit if sabit is not None else _sw_pozitif(satir[y_yer])
        kg = alan * boy * rho / 1000000
        yeni.append(satir + [_sw_yaz(kg, basamak)])
    return {"table": {"columns": sutunlar + [cikti], "rows": yeni}}
