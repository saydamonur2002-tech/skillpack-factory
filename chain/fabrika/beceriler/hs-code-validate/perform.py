_HS_ALANLAR = ("table", "code_column", "allowed_lengths", "sections", "reserved_chapters", "digits_column",
               "chapter_column", "section_column", "valid_column", "reason_column")
_HS_YENI_ALANLAR = ("digits_column", "chapter_column", "section_column", "valid_column", "reason_column")
_HS_BICIM = _re.compile(r"[0-9]+(?:[. ][0-9]+)*")
_HS_FASIL = _re.compile(r"[0-9][0-9]")


def _hs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_HS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _hs_ad(deger):
    """İstekteki sütun adı: metin, boş değil, yalnız boşluk karakterlerinden oluşmaz; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _hs_fasil_metni(deger):
    """"01"–"99" iki ASCII rakamlı metin; fasıl numarasını tam sayı olarak döndürür."""
    if not isinstance(deger, str) or not _HS_FASIL.fullmatch(deger) or deger == "00":
        raise ValueError("fasil metni")
    return int(deger)


def _hs_uzunluklar(deger):
    if not isinstance(deger, list) or not 1 <= len(deger) <= 6:
        raise ValueError("allowed_lengths")
    for n in deger:
        if isinstance(n, bool) or not isinstance(n, int) or n % 2 or not 2 <= n <= 12:
            raise ValueError("allowed_lengths ogesi")
    if len(set(deger)) != len(deger):
        raise ValueError("allowed_lengths yinelenen")
    return frozenset(deger)


def _hs_bolumler(deger):
    """Fasıl (1–99) → bölüm metni; aralıklar kapalı, çakışmaz."""
    if not isinstance(deger, list) or not 1 <= len(deger) <= 30:
        raise ValueError("sections")
    harita = {}
    for oge in deger:
        if not isinstance(oge, dict) or set(oge) != {"section", "from", "to"}:
            raise ValueError("sections ogesi")
        ad = oge["section"]
        if not isinstance(ad, str) or not ad or ad.isspace():
            raise ValueError("section metni")
        bas, son = _hs_fasil_metni(oge["from"]), _hs_fasil_metni(oge["to"])
        if bas > son:
            raise ValueError("from > to")
        for fasil in range(bas, son + 1):
            if fasil in harita:
                raise ValueError("cakisan aralik")
            harita[fasil] = ad
    return harita


def _hs_ayrilmis(deger):
    if not isinstance(deger, list) or len(deger) > 20:
        raise ValueError("reserved_chapters")
    fasillar = [_hs_fasil_metni(oge) for oge in deger]
    if len(set(fasillar)) != len(fasillar):
        raise ValueError("reserved_chapters yinelenen")
    return frozenset(fasillar)


def _hs_satir(hucre, uzunluklar, bolumler, ayrilmis):
    """[hane, fasıl, bölüm, geçerli, gerekçe]; yalnız metin işlemi."""
    if not _HS_BICIM.fullmatch(hucre):
        return ["", "", "", "false", "format"]
    hane = hucre.replace(".", "").replace(" ", "")
    fasil = hane[:2] if len(hane) >= 2 else ""
    bolum = bolumler.get(int(fasil), "") if fasil else ""
    if len(hane) not in uzunluklar:
        neden = "length"
    elif int(fasil) in ayrilmis:
        neden = "reserved"
    elif not bolum:
        neden = "chapter"
    else:
        neden = ""
    return [hane, fasil, bolum, "false" if neden else "true", neden]


def perform(request):
    _hs_istek_denetle(request)
    uzunluklar = _hs_uzunluklar(request["allowed_lengths"])
    bolumler = _hs_bolumler(request["sections"])
    ayrilmis = _hs_ayrilmis(request["reserved_chapters"])
    sutunlar, satirlar = tablo_ac(request["table"])
    kod_yer = sutun_yeri(sutunlar, _hs_ad(request["code_column"]))
    yeni_adlar = [_hs_ad(request[alan]) for alan in _HS_YENI_ALANLAR]
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutun adlari ayni")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    yeni = [satir + _hs_satir(satir[kod_yer], uzunluklar, bolumler, ayrilmis) for satir in satirlar]
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
