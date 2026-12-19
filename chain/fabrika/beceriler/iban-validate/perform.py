import re as _re_iban

_IBAN_ALANLAR = ("table", "number_column", "country_lengths", "electronic_column", "country_column",
                 "valid_column", "reason_column")
_IBAN_ULKE_DESENI = _re_iban.compile(r"[A-Z]{2}")
_IBAN_BOSLUKSUZ = _re_iban.compile(r"[A-Z0-9]+")
_IBAN_GRUPLU = _re_iban.compile(r"[A-Z0-9]{4}(?: [A-Z0-9]{4})* [A-Z0-9]{1,4}")
_IBAN_HARF = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_IBAN_RAKAM = "0123456789"


def _iban_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_IBAN_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _iban_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _iban_uzunluklar(liste):
    """country_lengths → {ülke: uzunluk}; 1–100 öğe, ^[A-Z]{2}$, 15–34 tam sayı, yinelenen ülke yok."""
    if not isinstance(liste, list) or not 1 <= len(liste) <= 100:
        raise ValueError("country_lengths boyu")
    sozluk = {}
    for oge in liste:
        if not isinstance(oge, dict) or set(oge) != {"country", "length"}:
            raise ValueError("country_lengths ogesi")
        ulke, uzunluk = oge["country"], oge["length"]
        if not isinstance(ulke, str) or not _IBAN_ULKE_DESENI.fullmatch(ulke):
            raise ValueError("ulke kodu")
        if isinstance(uzunluk, bool) or not isinstance(uzunluk, int) or not 15 <= uzunluk <= 34:
            raise ValueError("uzunluk")
        if ulke in sozluk:
            raise ValueError("yinelenen ulke")
        sozluk[ulke] = uzunluk
    return sozluk


def _iban_mod97(elektronik):
    """İlk dört karakter sona; A=10 … Z=35, rakam kendisi; kesin tam sayının 97'ye kalanı."""
    duzen = elektronik[4:] + elektronik[:4]
    parcalar = []
    for karakter in duzen:
        if karakter in _IBAN_RAKAM:
            parcalar.append(karakter)
        else:
            parcalar.append(str(_IBAN_HARF.index(karakter) + 10))
    return int("".join(parcalar)) % 97


def _iban_satir(hucre, uzunluklar):
    """(elektronik, ülke, geçerli, gerekçe) dörtlüsü; sınamalar sırayla, ilk tutmayanda durulur."""
    if not (_IBAN_BOSLUKSUZ.fullmatch(hucre) or _IBAN_GRUPLU.fullmatch(hucre)):
        return "", "", "false", "format"
    elektronik = hucre.replace(" ", "")
    if (len(elektronik) < 4 or elektronik[0] not in _IBAN_HARF or elektronik[1] not in _IBAN_HARF
            or elektronik[2] not in _IBAN_RAKAM or elektronik[3] not in _IBAN_RAKAM):
        return "", "", "false", "format"
    ulke = elektronik[:2]
    if ulke not in uzunluklar:
        return elektronik, ulke, "false", "country"
    if len(elektronik) != uzunluklar[ulke]:
        return elektronik, ulke, "false", "length"
    if _iban_mod97(elektronik) != 1:
        return elektronik, ulke, "false", "checksum"
    return elektronik, ulke, "true", ""


def perform(request):
    _iban_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    n_yer = sutun_yeri(sutunlar, _iban_ad(request["number_column"]))
    yeniler = [_iban_ad(request[alan]) for alan in _IBAN_ALANLAR[3:]]
    for ad in yeniler:
        yeni_sutun(sutunlar, ad)
    if len(set(yeniler)) != len(yeniler):
        raise ValueError("yeni sutun adlari ayni")
    uzunluklar = _iban_uzunluklar(request["country_lengths"])
    yeni = [satir + list(_iban_satir(satir[n_yer], uzunluklar)) for satir in satirlar]
    return {"table": {"columns": sutunlar + yeniler, "rows": yeni}}
