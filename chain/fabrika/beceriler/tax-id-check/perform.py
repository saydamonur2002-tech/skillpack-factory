import re as _vkn_re

_VKN_ALANLAR = ("table", "number_column", "digits_column", "valid_column")
_VKN_BICIM = _vkn_re.compile(r"[0-9]{10}")


def _vkn_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_VKN_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _VKN_ALANLAR[1:]:
        ad = request[alan]
        if not isinstance(ad, str) or not ad or ad.isspace():
            raise ValueError("sutun adi")


def _vkn_kontrol(rakamlar):
    """İlk dokuz haneden konum ağırlıklı mod 10 / mod 9 katkılarıyla k = (10 − S mod 10) mod 10; yalnız tam sayı."""
    toplam = 0
    for i in range(1, 10):
        t = (ord(rakamlar[i - 1]) - ord("0") + 10 - i) % 10
        toplam += 9 if t == 9 else (t * 2 ** (10 - i)) % 9
    return (10 - toplam % 10) % 10


def perform(request):
    _vkn_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    numara_yer = sutun_yeri(sutunlar, request["number_column"])
    rakam_adi, gecerli_adi = request["digits_column"], request["valid_column"]
    yeni_sutun(sutunlar, rakam_adi)
    yeni_sutun(sutunlar, gecerli_adi)
    if rakam_adi == gecerli_adi:
        raise ValueError("yeni sutun adlari ayni")
    yeni = []
    for satir in satirlar:
        hucre = satir[numara_yer]
        if not _VKN_BICIM.fullmatch(hucre):  # tam 10 ASCII rakam; kırpma ya da ayıraç atma yok
            yeni.append(satir + ["", "false"])
            continue
        gecerli = _vkn_kontrol(hucre) == ord(hucre[9]) - ord("0")
        yeni.append(satir + [hucre, "true" if gecerli else "false"])
    return {"table": {"columns": sutunlar + [rakam_adi, gecerli_adi], "rows": yeni}}
