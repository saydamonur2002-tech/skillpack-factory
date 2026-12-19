import re as _bmr_re
from fractions import Fraction as _BmrKesir

_BMR_ALANLAR = ("table", "weight_column", "height_column", "age_column", "sex_column", "female_label",
                "male_label", "output_column", "decimals")
_BMR_YAS_DESENI = _bmr_re.compile(r"[0-9]{1,32}")


def _bmr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_BMR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _bmr_ad(deger):
    """İstekteki ad ya da etiket: metin, boş değil, yalnız boşluk değil."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("ad ya da etiket")
    return deger


def _bmr_pozitif(metin):
    deger = _BmrKesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("kilo ya da boy pozitif degil")
    return deger


def _bmr_yas(metin):
    if not isinstance(metin, str) or not _BMR_YAS_DESENI.fullmatch(metin):
        raise ValueError("yas tam sayi degil")
    yas = int(metin)
    if not 18 <= yas <= 120:
        raise ValueError("yas aralik disi")
    return yas


def _bmr_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım en çok 32 basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _BmrKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if len(str(tam)) > 32:
        raise ValueError("aralik disi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _bmr_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 4:
        raise ValueError("gecersiz decimals")
    kadin, erkek = _bmr_ad(request["female_label"]), _bmr_ad(request["male_label"])
    if kadin == erkek:
        raise ValueError("etiketler ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_bmr_ad(request[alan]) for alan in ("weight_column", "height_column", "age_column", "sex_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("girdi sutunlari ayni")
    k_yer, b_yer, y_yer, c_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    cikti = _bmr_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti)

    yeni = []
    for satir in satirlar:
        kilo, boy, yas = _bmr_pozitif(satir[k_yer]), _bmr_pozitif(satir[b_yer]), _bmr_yas(satir[y_yer])
        if satir[c_yer] == erkek:
            ek = 5
        elif satir[c_yer] == kadin:
            ek = -161
        else:
            raise ValueError("cinsiyet etiketi")
        bmr = 10 * kilo + _BmrKesir(25, 4) * boy - 5 * yas + ek
        if bmr <= 0:
            raise ValueError("bmr pozitif degil")
        yeni.append(satir + [_bmr_yaz(bmr, basamak)])
    return {"table": {"columns": sutunlar + [cikti], "rows": yeni}}
