_BI_EN_YUKSEK = (("feeding", 10), ("bathing", 5), ("grooming", 5), ("dressing", 10), ("bowels", 10),
                 ("bladder", 10), ("toilet_use", 10), ("transfers", 15), ("mobility", 15), ("stairs", 10))
_BI_IZINLI = {anahtar: tuple(str(p) for p in range(0, ust + 1, 5)) for anahtar, ust in _BI_EN_YUKSEK}
_BI_DUZEYLER = ((20, "total"), (60, "severe"), (90, "moderate"), (99, "slight"), (100, "independent"))


def _bi_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"table", "item_columns", "total_column", "level_column"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    maddeler = request["item_columns"]
    if not isinstance(maddeler, dict) or set(maddeler) != set(_BI_IZINLI):
        raise ValueError("madde anahtarlari")


def _bi_ad(deger):
    """İstekteki ad: metin, boş değil, yalnız boşluk değil; kırpma ya da normalleştirme yok."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _bi_duzey(toplam):
    for ust, etiket in _BI_DUZEYLER:
        if toplam <= ust:
            return etiket
    raise ValueError("toplam aralik disi")


def perform(request):
    _bi_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    maddeler = request["item_columns"]
    yerler = []  # (sütun yeri, izinli metinler), sabit anahtar sırasıyla
    for anahtar, _ in _BI_EN_YUKSEK:
        yerler.append((sutun_yeri(sutunlar, _bi_ad(maddeler[anahtar])), _BI_IZINLI[anahtar]))
    if len({yer for yer, _ in yerler}) != len(yerler):
        raise ValueError("iki madde ayni sutunda")
    toplam_adi, duzey_adi = _bi_ad(request["total_column"]), _bi_ad(request["level_column"])
    yeni_sutun(sutunlar, toplam_adi)
    yeni_sutun(sutunlar, duzey_adi)
    if toplam_adi == duzey_adi:
        raise ValueError("cikti adlari ayni")

    yeni = []
    for satir in satirlar:
        toplam = 0
        for yer, izinli in yerler:
            hucre = satir[yer]
            if hucre not in izinli:
                raise ValueError("izinli puan degil")
            toplam += int(hucre)
        yeni.append(satir + [str(toplam), _bi_duzey(toplam)])
    return {"table": {"columns": sutunlar + [toplam_adi, duzey_adi], "rows": yeni}}
