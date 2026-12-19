import re as _awb_re

_AWB_ALANLAR = ("table", "awb_column", "serial_column", "valid_column")
_AWB_TIRELI = _awb_re.compile(r"[0-9]{3}-([0-9]{8})")
_AWB_TIRESIZ = _awb_re.compile(r"[0-9]{3}([0-9]{8})")


def _awb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_AWB_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _AWB_ALANLAR[1:]:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")


def _awb_seri(hucre):
    """Geçerli biçimde 8 haneli seri, değilse None. Yalnız ASCII rakam, kırpma yok."""
    eslesme = _AWB_TIRELI.fullmatch(hucre) or _AWB_TIRESIZ.fullmatch(hucre)
    return eslesme.group(1) if eslesme else None


def perform(request):
    _awb_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    awb_yer = sutun_yeri(sutunlar, request["awb_column"])
    seri_adi, gecerli_adi = request["serial_column"], request["valid_column"]
    yeni_sutun(sutunlar, seri_adi)
    yeni_sutun(sutunlar, gecerli_adi)
    if seri_adi == gecerli_adi:
        raise ValueError("yeni sutun adlari ayni")
    yeni = []
    for satir in satirlar:
        seri = _awb_seri(satir[awb_yer])
        if seri is None:
            yeni.append(satir + ["", "false"])
            continue
        n = int(seri[:7], 10)
        c = ord(seri[7]) - ord("0")
        yeni.append(satir + [seri, "true" if n % 7 == c else "false"])
    return {"table": {"columns": sutunlar + [seri_adi, gecerli_adi], "rows": yeni}}
