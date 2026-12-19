from fractions import Fraction

_INK_ZORUNLU = ("table", "area_column", "coverage_column", "run_column", "area_unit", "ink_factor",
                "output_column", "decimals")
_INK_SECIMLI = ("waste_rate",)
_INK_BIRIMLER = {"m2": Fraction(1), "cm2": Fraction(1, 10000)}  # birim → m² çarpanı


def _ink_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_INK_ZORUNLU) <= set(request) <= set(_INK_ZORUNLU) | set(
            _INK_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ink_ad(deger):
    """İstekteki sütun adı: boş olmayan, yalnız boşluktan oluşmayan dizgi; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _ink_kesir(metin):
    return Fraction(ondalik(metin))  # desen ondalik() içinde denetlenir; Decimal → Fraction kesin


def _ink_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda yukarı (half_up); 32 tam basamağı aşarsa ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ink_istek_denetle(request)
    alan_adi = _ink_ad(request["area_column"])
    kaplama_adi = _ink_ad(request["coverage_column"])
    tiraj_adi = _ink_ad(request["run_column"])
    cikti_adi = _ink_ad(request["output_column"])
    if len({alan_adi, kaplama_adi, tiraj_adi}) != 3:
        raise ValueError("girdi sutun adlari ayni")

    birim = request["area_unit"]
    if not isinstance(birim, str) or birim not in _INK_BIRIMLER:
        raise ValueError("gecersiz alan birimi")
    carpan = _INK_BIRIMLER[birim]
    katsayi = _ink_kesir(request["ink_factor"])
    if katsayi <= 0:
        raise ValueError("ink_factor sifirdan buyuk degil")
    fire = _ink_kesir(request["waste_rate"]) if "waste_rate" in request else Fraction(0)
    if not 0 <= fire <= 1:
        raise ValueError("waste_rate aralik disi")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    sutunlar, satirlar = tablo_ac(request["table"])
    a_yer = sutun_yeri(sutunlar, alan_adi)
    k_yer = sutun_yeri(sutunlar, kaplama_adi)
    t_yer = sutun_yeri(sutunlar, tiraj_adi)
    yeni_sutun(sutunlar, cikti_adi)

    sabit = katsayi * (1 + fire) * carpan
    yeni = []
    for satir in satirlar:
        alan = _ink_kesir(satir[a_yer])
        if alan <= 0:
            raise ValueError("alan sifirdan buyuk degil")
        kaplama = _ink_kesir(satir[k_yer])
        if not 0 <= kaplama <= 1:
            raise ValueError("kaplama aralik disi")
        tiraj = _ink_kesir(satir[t_yer])
        if tiraj.denominator != 1 or tiraj <= 0:
            raise ValueError("tiraj pozitif tam sayi degil")
        yeni.append(satir + [_ink_yaz(alan * kaplama * tiraj * sabit, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
