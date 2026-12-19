_IMEI_ZORUNLU = ("table", "imei_column", "valid_label", "invalid_label", "output_column")
_IMEI_SECIMLI = ("normalized_column", "tac_column")
_IMEI_RAKAMLAR = "0123456789"


def _imei_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_IMEI_ZORUNLU) <= anahtarlar <= set(_IMEI_ZORUNLU) | set(_IMEI_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _imei_metin(deger):
    """Boş olmayan, en az bir boşluk dışı (str.isspace anlamında) karakter içeren dizgi; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("bos ya da yalniz bosluk")
    return deger


def _imei_gecerli_mi(hucre):
    """Yalnız U+002D ve U+0020 silinir; 15 ASCII rakam ve Luhn koşulu → normalize dizgi, aksi halde None."""
    normal = hucre.replace("-", "").replace(" ", "")
    if len(normal) != 15 or any(ch not in _IMEI_RAKAMLAR for ch in normal):
        return None
    toplam = 0
    for sira, ch in enumerate(normal[:14], start=1):
        hane = _IMEI_RAKAMLAR.index(ch)
        if sira % 2 == 0:
            hane *= 2
            if hane > 9:
                hane -= 9
        toplam += hane
    if _IMEI_RAKAMLAR.index(normal[14]) != (10 - toplam % 10) % 10:
        return None
    return normal


def perform(request):
    _imei_istek_denetle(request)
    gecerli, gecersiz = _imei_metin(request["valid_label"]), _imei_metin(request["invalid_label"])
    if gecerli == gecersiz:
        raise ValueError("etiketler ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    i_yer = sutun_yeri(sutunlar, _imei_metin(request["imei_column"]))
    yeni_adlar = [_imei_metin(request["output_column"])]
    normal_var, tac_var = "normalized_column" in request, "tac_column" in request
    if normal_var:
        yeni_adlar.append(_imei_metin(request["normalized_column"]))
    if tac_var:
        yeni_adlar.append(_imei_metin(request["tac_column"]))
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("cikti adlari ayni")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        normal = _imei_gecerli_mi(satir[i_yer])
        ek = [gecerli if normal is not None else gecersiz]
        if normal_var:
            ek.append(normal if normal is not None else "")
        if tac_var:
            ek.append(normal[:8] if normal is not None else "")
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
