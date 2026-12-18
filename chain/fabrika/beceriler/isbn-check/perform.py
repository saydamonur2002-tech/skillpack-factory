_ISBN_ALANLAR = ("table", "isbn_column", "valid_label", "invalid_label")
_ISBN_YENI_ADLAR = ("isbn_status", "isbn_format", "isbn13", "isbn10")
_ISBN_RAKAMLAR = "0123456789"  # yalnız ASCII rakam; str.isdigit Unicode rakamları da kabul ederdi


def _isbn_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ISBN_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _isbn_etiket(deger):
    """Boş olmayan metin; kırpılmaz, yalnız boşluk da geçerlidir."""
    if not isinstance(deger, str) or not deger:
        raise ValueError("etiket")
    return deger


def _isbn_rakam_mi(metin):
    return all(ch in _ISBN_RAKAMLAR for ch in metin)


def _isbn10_hane(dokuz):
    """İlk 9 hane → ISBN-10 kontrol hanesi (10 ise X)."""
    s9 = sum((11 - i) * int(ch) for i, ch in enumerate(dokuz, 1))
    hane = (11 - s9 % 11) % 11
    return "X" if hane == 10 else str(hane)


def _isbn13_hane(oniki):
    """İlk 12 hane → ISBN-13 kontrol hanesi; ağırlıklar tek konum 1, çift konum 3."""
    s12 = sum((1 if i % 2 else 3) * int(ch) for i, ch in enumerate(oniki, 1))
    return str((10 - s12 % 10) % 10)


def _isbn_coz(hucre, gecerli, gecersiz):
    """Hücre → [durum, biçim, isbn13, isbn10]; içerik hiçbir zaman hata vermez."""
    cekirdek = hucre.replace("-", "").replace(" ", "")
    if len(cekirdek) == 10 and _isbn_rakam_mi(cekirdek[:9]) and (
            cekirdek[9] in _ISBN_RAKAMLAR or cekirdek[9] in "Xx"):
        cekirdek = cekirdek[:9] + cekirdek[9].upper()
        degerler = [10 if ch == "X" else int(ch) for ch in cekirdek]
        if sum((11 - i) * d for i, d in enumerate(degerler, 1)) % 11 != 0:
            return [gecersiz, "10", "", ""]
        isbn13 = "978" + cekirdek[:9]
        return [gecerli, "10", isbn13 + _isbn13_hane(isbn13), cekirdek]
    if len(cekirdek) == 13 and _isbn_rakam_mi(cekirdek):
        toplam = sum((1 if i % 2 else 3) * int(ch) for i, ch in enumerate(cekirdek, 1))
        onek = cekirdek[:3]
        if toplam % 10 != 0 or onek not in ("978", "979"):
            return [gecersiz, "13", "", ""]
        isbn10 = cekirdek[3:12] + _isbn10_hane(cekirdek[3:12]) if onek == "978" else ""
        return [gecerli, "13", cekirdek, isbn10]
    return [gecersiz, "", "", ""]


def perform(request):
    _isbn_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _ISBN_YENI_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    isbn_adi = request["isbn_column"]
    if not isinstance(isbn_adi, str) or not isbn_adi:
        raise ValueError("sutun adi")
    yer = sutun_yeri(sutunlar, isbn_adi)  # birebir eşitlik: harf duyarlı, kırpma yok
    gecerli, gecersiz = _isbn_etiket(request["valid_label"]), _isbn_etiket(request["invalid_label"])
    if gecerli == gecersiz:
        raise ValueError("etiketler ayni")
    yeni = [satir + _isbn_coz(satir[yer], gecerli, gecersiz) for satir in satirlar]
    return {"table": {"columns": sutunlar + list(_ISBN_YENI_ADLAR), "rows": yeni}}
