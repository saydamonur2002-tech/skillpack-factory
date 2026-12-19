from fractions import Fraction

_PW_ALANLAR = ("table", "width_column", "height_column", "grammage_column", "sheets_column", "output_column",
               "decimals")


def _pw_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PW_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pw_ad(deger):
    """İstekteki sütun adı: boş olmayan, yalnız boşluktan oluşmayan dizgi; kırpma yok."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _pw_pozitif(metin):
    """Ondalık metin → kesin Fraction, > 0 (`-0` sıfırdır, geçmez)."""
    deger = Fraction(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _pw_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda yukarı (half_up); her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pw_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    adlar = [_pw_ad(request[alan]) for alan in ("width_column", "height_column", "grammage_column",
                                                "sheets_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun")
    cikti_adi = _pw_ad(request["output_column"])
    sutunlar, satirlar = tablo_ac(request["table"])
    en_yer, boy_yer, gr_yer, tb_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        en, boy, gramaj = _pw_pozitif(satir[en_yer]), _pw_pozitif(satir[boy_yer]), _pw_pozitif(satir[gr_yer])
        tabaka = _pw_pozitif(satir[tb_yer])
        if tabaka.denominator != 1:
            raise ValueError("tabaka tam sayi degil")
        agirlik = en * boy * gramaj * tabaka / 10 ** 9  # mm × mm / 10⁶ → m²; × g/m² × adet → g; / 1000 → kg
        yeni.append(satir + [_pw_yaz(agirlik, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
