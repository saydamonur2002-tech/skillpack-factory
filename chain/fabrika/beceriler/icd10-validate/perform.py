_ICD_NOKTALI = _re.compile(r"[A-Z][0-9]{2}\.[0-9A-Z]{1,4}")
_ICD_NOKTASIZ = _re.compile(r"[A-Z][0-9]{2}[0-9A-Z]{0,4}")
_ICD_ARALIKLAR = (  # (alt uç, üst uç); iki uç dahil, üç karakterlik ASCII dizgi sırası
    ("A00", "B99"), ("C00", "D49"), ("D50", "D89"), ("E00", "E89"), ("F01", "F99"), ("G00", "G99"),
    ("H00", "H59"), ("H60", "H95"), ("I00", "I99"), ("J00", "J99"), ("K00", "K95"), ("L00", "L99"),
    ("M00", "M99"), ("N00", "N99"), ("O00", "O99"), ("P00", "P96"), ("Q00", "Q99"), ("R00", "R99"),
    ("S00", "T88"), ("U00", "U85"), ("V00", "Y99"), ("Z00", "Z99"),
)


def _icd_istek_denetle(request, alanlar):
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


def _icd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _icd_bolum(kod):
    """Biçim ve bölüm aralığı tutuyorsa aralık etiketi, tutmuyorsa None; kırpma ve harf dönüşümü yok."""
    if not (_ICD_NOKTALI.fullmatch(kod) or _ICD_NOKTASIZ.fullmatch(kod)):
        return None
    anahtar = kod[:3]
    for alt, ust in _ICD_ARALIKLAR:
        if alt <= anahtar <= ust:
            return alt + "-" + ust
    return None


def perform(request):
    _icd_istek_denetle(request, ("table", "code_column", "valid_column", "chapter_column"))
    sutunlar, satirlar = tablo_ac(request["table"])
    kod_adi = _icd_ad(request["code_column"])
    gecerli_adi = _icd_ad(request["valid_column"])
    bolum_adi = _icd_ad(request["chapter_column"])
    k_yer = sutun_yeri(sutunlar, kod_adi)
    yeni_sutun(sutunlar, gecerli_adi)
    yeni_sutun(sutunlar, bolum_adi)
    if gecerli_adi == bolum_adi:
        raise ValueError("yeni sutunlar ayni")

    yeni = []
    for satir in satirlar:
        etiket = _icd_bolum(satir[k_yer])
        yeni.append(satir + (["false", ""] if etiket is None else ["true", etiket]))
    return {"table": {"columns": sutunlar + [gecerli_adi, bolum_adi], "rows": yeni}}
