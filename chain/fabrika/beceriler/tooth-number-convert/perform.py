import re as _re_dis

# Sözleşmedeki 52 dişlik eşleme tablosu (normalize yazım): FDI, Universal, Palmer.
_DIS_ESLEME = (
    ("11", "8", "UR1"), ("12", "7", "UR2"), ("13", "6", "UR3"), ("14", "5", "UR4"),
    ("15", "4", "UR5"), ("16", "3", "UR6"), ("17", "2", "UR7"), ("18", "1", "UR8"),
    ("21", "9", "UL1"), ("22", "10", "UL2"), ("23", "11", "UL3"), ("24", "12", "UL4"),
    ("25", "13", "UL5"), ("26", "14", "UL6"), ("27", "15", "UL7"), ("28", "16", "UL8"),
    ("31", "24", "LL1"), ("32", "23", "LL2"), ("33", "22", "LL3"), ("34", "21", "LL4"),
    ("35", "20", "LL5"), ("36", "19", "LL6"), ("37", "18", "LL7"), ("38", "17", "LL8"),
    ("41", "25", "LR1"), ("42", "26", "LR2"), ("43", "27", "LR3"), ("44", "28", "LR4"),
    ("45", "29", "LR5"), ("46", "30", "LR6"), ("47", "31", "LR7"), ("48", "32", "LR8"),
    ("51", "E", "URA"), ("52", "D", "URB"), ("53", "C", "URC"), ("54", "B", "URD"), ("55", "A", "URE"),
    ("61", "F", "ULA"), ("62", "G", "ULB"), ("63", "H", "ULC"), ("64", "I", "ULD"), ("65", "J", "ULE"),
    ("71", "O", "LLA"), ("72", "N", "LLB"), ("73", "M", "LLC"), ("74", "L", "LLD"), ("75", "K", "LLE"),
    ("81", "P", "LRA"), ("82", "Q", "LRB"), ("83", "R", "LRC"), ("84", "S", "LRD"), ("85", "T", "LRE"),
)
_DIS_SIRA = {"fdi": 0, "universal": 1, "palmer": 2}
_DIS_DIZIN = {sistem: {kayit[yer]: kayit for kayit in _DIS_ESLEME} for sistem, yer in _DIS_SIRA.items()}

# Desenler yalnız ASCII sınıflarıyla yazıldı; IGNORECASE kullanılmaz (Unicode eşdeğer harfler eşleşmesin).
_DIS_DESEN = {
    "fdi": _re_dis.compile(r"[1-4][1-8]|[5-8][1-5]"),
    "universal": _re_dis.compile(r"[1-9]|[12][0-9]|3[0-2]|[A-Ta-t]"),
    "palmer": _re_dis.compile(r"(?:[Uu][Rr]|[Uu][Ll]|[Ll][Ll]|[Ll][Rr])(?:[1-8]|[A-Ea-e])"),
}
_DIS_ALANLAR = ("table", "tooth_column", "source_system", "fdi_column", "universal_column", "palmer_column")


def _dis_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DIS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dis_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _dis_cevir(hucre, sistem):
    """Hücre → eşleme satırı; desen önce denetlenir, harf ancak sonra büyütülür."""
    if not _DIS_DESEN[sistem].fullmatch(hucre):
        raise ValueError("gecersiz dis numarasi")
    return _DIS_DIZIN[sistem][hucre.upper()]


def perform(request):
    _dis_istek_denetle(request)
    sistem = request["source_system"]
    if not isinstance(sistem, str) or sistem not in _DIS_SIRA:
        raise ValueError("bilinmeyen gosterim")
    dis_adi = _dis_ad(request["tooth_column"])
    yeni_adlar = [_dis_ad(request[alan]) for alan in ("fdi_column", "universal_column", "palmer_column")]
    sutunlar, satirlar = tablo_ac(request["table"])
    dis_yer = sutun_yeri(sutunlar, dis_adi)
    if len(set(yeni_adlar)) != 3:
        raise ValueError("ayni yeni sutun")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    yeni = [satir + list(_dis_cevir(satir[dis_yer], sistem)) for satir in satirlar]
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
