_NBC_ALANLAR = ("table", "value_column", "from_base", "to_base", "result_column")
_NBC_ALFABE = "0123456789abcdefghijklmnopqrstuvwxyz"
_NBC_DEGER = {c: i for i, c in enumerate(_NBC_ALFABE)}
_NBC_DEGER.update({c.upper(): i for c, i in list(_NBC_DEGER.items()) if c.isalpha()})


def _nbc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_NBC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _nbc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _nbc_taban(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 2 <= deger <= 36:
        raise ValueError("gecersiz taban")
    return deger


def _nbc_oku(metin, taban):
    """Elle okuma: int() işaret, önek, alt çizgi, boşluk ve Unicode rakam kabul ettiği için kullanılmaz."""
    if not 1 <= len(metin) <= 128:
        raise ValueError("hucre uzunlugu")
    sayi = 0
    for c in metin:
        rakam = _NBC_DEGER.get(c)
        if rakam is None or rakam >= taban:
            raise ValueError("gecersiz rakam")
        sayi = sayi * taban + rakam
    return sayi


def _nbc_yaz(sayi, taban):
    if sayi == 0:
        return "0"
    rakamlar = []
    while sayi:
        sayi, kalan = divmod(sayi, taban)
        rakamlar.append(_NBC_ALFABE[kalan])
    return "".join(reversed(rakamlar))


def perform(request):
    _nbc_istek_denetle(request)
    kaynak, hedef = _nbc_taban(request["from_base"]), _nbc_taban(request["to_base"])
    sutunlar, satirlar = tablo_ac(request["table"])
    yer = sutun_yeri(sutunlar, _nbc_ad(request["value_column"]))
    sonuc_adi = _nbc_ad(request["result_column"])
    yeni_sutun(sutunlar, sonuc_adi)
    yeni = [satir + [_nbc_yaz(_nbc_oku(satir[yer], kaynak), hedef)] for satir in satirlar]
    return {"table": {"columns": sutunlar + [sonuc_adi], "rows": yeni}}
