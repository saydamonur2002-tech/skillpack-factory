from fractions import Fraction as _BmiKesir

_BMI_ALANLAR = ("table", "weight_column", "height_column", "bmi_column", "class_column", "decimals")
_BMI_SINIFLAR = (  # (alt sınır dahil, etiket); üst sınır bir sonrakinin alt sınırıdır, hariç
    (_BmiKesir(40), "obese_class_3"),
    (_BmiKesir(35), "obese_class_2"),
    (_BmiKesir(30), "obese_class_1"),
    (_BmiKesir(25), "overweight"),
    (_BmiKesir(37, 2), "normal"),
)


def _bmi_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_BMI_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _bmi_ad(deger):
    """İstekteki ad: dizgi, boş değil, yalnız boşluk değil; kırpılmaz, harf duyarlı."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _bmi_pozitif(metin):
    deger = _BmiKesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _bmi_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _BmiKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _bmi_sinif(bki):
    for alt, etiket in _BMI_SINIFLAR:
        if bki >= alt:
            return etiket
    return "underweight"


def perform(request):
    _bmi_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 4:
        raise ValueError("gecersiz decimals")
    kilo_adi, boy_adi = _bmi_ad(request["weight_column"]), _bmi_ad(request["height_column"])
    bki_adi, sinif_adi = _bmi_ad(request["bmi_column"]), _bmi_ad(request["class_column"])
    if kilo_adi == boy_adi:
        raise ValueError("kilo ve boy ayni sutun")
    if bki_adi == sinif_adi:
        raise ValueError("cikti adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    k_yer = sutun_yeri(sutunlar, kilo_adi)
    b_yer = sutun_yeri(sutunlar, boy_adi)
    yeni_sutun(sutunlar, bki_adi)
    yeni_sutun(sutunlar, sinif_adi)

    yeni = []
    for satir in satirlar:
        kilo, boy = _bmi_pozitif(satir[k_yer]), _bmi_pozitif(satir[b_yer])
        bki = 10000 * kilo / (boy * boy)
        yeni.append(satir + [_bmi_yaz(bki, basamak), _bmi_sinif(bki)])
    return {"table": {"columns": sutunlar + [bki_adi, sinif_adi], "rows": yeni}}
