import re as _re_hrz
from fractions import Fraction as _Fraction_hrz

_HRZ_TAMSAYI_DESENI = _re_hrz.compile(r"[0-9]{1,32}")
_HRZ_ALANLAR = ("table", "age_column", "resting_hr_column", "lower_percent", "upper_percent", "lower_column",
                "upper_column")


def _hrz_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_HRZ_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _hrz_ad(deger):
    """İstekteki sütun adı: dizgi, boş değil, yalnız boşluk değil; kırpılmaz, harf duyarlı."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _hrz_yuzde(deger):
    """JSON tam sayısı (bool, kesirli sayı ve metin değil)."""
    if isinstance(deger, bool) or not isinstance(deger, int):
        raise ValueError("yuzde tam sayi degil")
    return deger


def _hrz_tamsayi(metin, alt, ust):
    """^[0-9]{1,32}$ tam sayı metni (baştaki sıfır kabul) ve alt ≤ değer ≤ üst."""
    if not isinstance(metin, str) or not _HRZ_TAMSAYI_DESENI.fullmatch(metin):
        raise ValueError("tam sayi metni degil")
    deger = int(metin)
    if not alt <= deger <= ust:
        raise ValueError("aralik disi")
    return deger


def _hrz_hedef(dinlenik, yedek, yuzde):
    """H + R × p / 100 kesin kesirle; tam bpm'e tam yarıda yukarı (değer hep pozitif)."""
    kesin = dinlenik + _Fraction_hrz(yedek * yuzde, 100)
    return str((kesin + _Fraction_hrz(1, 2)).__floor__())


def perform(request):
    _hrz_istek_denetle(request)
    alt_yuzde, ust_yuzde = _hrz_yuzde(request["lower_percent"]), _hrz_yuzde(request["upper_percent"])
    if not 0 < alt_yuzde < ust_yuzde <= 100:
        raise ValueError("yuzde araligi")
    sutunlar, satirlar = tablo_ac(request["table"])
    yas_adi, dinlenik_adi = _hrz_ad(request["age_column"]), _hrz_ad(request["resting_hr_column"])
    alt_adi, ust_adi = _hrz_ad(request["lower_column"]), _hrz_ad(request["upper_column"])
    if yas_adi == dinlenik_adi:
        raise ValueError("girdi sutunlari ayni")
    yas_yer, dinlenik_yer = sutun_yeri(sutunlar, yas_adi), sutun_yeri(sutunlar, dinlenik_adi)
    yeni_sutun(sutunlar, alt_adi)
    yeni_sutun(sutunlar, ust_adi)
    if alt_adi == ust_adi:
        raise ValueError("cikti adlari ayni")

    yeni = []
    for satir in satirlar:
        yas = _hrz_tamsayi(satir[yas_yer], 10, 100)
        dinlenik = _hrz_tamsayi(satir[dinlenik_yer], 30, 120)
        yedek = 220 - yas - dinlenik
        if yedek <= 0:
            raise ValueError("yedek nabiz sifir ya da eksi")
        yeni.append(satir + [_hrz_hedef(dinlenik, yedek, alt_yuzde), _hrz_hedef(dinlenik, yedek, ust_yuzde)])
    return {"table": {"columns": sutunlar + [alt_adi, ust_adi], "rows": yeni}}
