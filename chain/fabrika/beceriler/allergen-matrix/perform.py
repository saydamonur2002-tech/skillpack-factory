def _istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def perform(request):
    _istek_denetle(request, ("table", "product_column", "allergen_column"))
    sutunlar, satirlar = tablo_ac(request["table"])
    urun_adi, alerjen_adi = _ad(request["product_column"]), _ad(request["allergen_column"])
    if urun_adi == alerjen_adi:
        raise ValueError("ayni sutun")
    u_yer = sutun_yeri(sutunlar, urun_adi)
    a_yer = sutun_yeri(sutunlar, alerjen_adi)

    urunler = {}  # ürün → içerdiği alerjenler (ekleme sırası dict ile korunur)
    alerjenler = {}
    for satir in satirlar:
        urun, alerjen = satir[u_yer], satir[a_yer]
        icerik = urunler.setdefault(urun, {})
        if alerjen != "":
            icerik[alerjen] = True
            alerjenler[alerjen] = True
    if urun_adi in alerjenler:
        raise ValueError("alerjen adi urun sutunuyla ayni")
    sirali = sorted(alerjenler)  # str karşılaştırması Unicode kod noktası sırasıdır
    yeni = [[urun] + ["X" if a in icerik else "" for a in sirali] for urun, icerik in urunler.items()]
    return {"table": {"columns": [urun_adi] + sirali, "rows": yeni}}
