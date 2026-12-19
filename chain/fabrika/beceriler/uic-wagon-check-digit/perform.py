import re as _uic_re

_UIC_ALANLAR = ("table", "number_column", "digits_column", "valid_column")
_UIC_BICIM = _uic_re.compile(r"[0-9]+(?:[ -][0-9]+)*")
_UIC_AGIRLIKLAR = (2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2)


def _uic_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_UIC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _UIC_ALANLAR[1:]:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")


def _uic_rakamlar(hucre):
    """Geçerli biçimde ayırıcısız 12 rakam, değilse None. Yalnız ASCII rakam, tek boşluk/tire ayırıcı, kırpma yok."""
    if not _UIC_BICIM.fullmatch(hucre):
        return None
    rakamlar = hucre.replace(" ", "").replace("-", "")
    return rakamlar if len(rakamlar) == 12 else None


def _uic_kontrol(rakamlar):
    """İlk 11 hanenin 2-1 ağırlıklı çarpımlarının rakam toplamından k = (10 − S mod 10) mod 10."""
    toplam = 0
    for rakam, agirlik in zip(rakamlar[:11], _UIC_AGIRLIKLAR):
        carpim = (ord(rakam) - ord("0")) * agirlik
        toplam += carpim // 10 + carpim % 10
    return (10 - toplam % 10) % 10


def perform(request):
    _uic_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    numara_yer = sutun_yeri(sutunlar, request["number_column"])
    rakam_adi, gecerli_adi = request["digits_column"], request["valid_column"]
    yeni_sutun(sutunlar, rakam_adi)
    yeni_sutun(sutunlar, gecerli_adi)
    if rakam_adi == gecerli_adi:
        raise ValueError("yeni sutun adlari ayni")
    yeni = []
    for satir in satirlar:
        rakamlar = _uic_rakamlar(satir[numara_yer])
        if rakamlar is None:
            yeni.append(satir + ["", "false"])
            continue
        gecerli = _uic_kontrol(rakamlar) == ord(rakamlar[11]) - ord("0")
        yeni.append(satir + [rakamlar, "true" if gecerli else "false"])
    return {"table": {"columns": sutunlar + [rakam_adi, gecerli_adi], "rows": yeni}}
