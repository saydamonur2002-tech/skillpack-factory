def _trt_istek_denetle(request, zorunlu, secimli=()):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _trt_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def perform(request):
    _trt_istek_denetle(request, ("table", "value_column", "output_column"), ("group_column",))
    sutunlar, satirlar = tablo_ac(request["table"])
    deger_adi = _trt_ad(request["value_column"])
    d_yer = sutun_yeri(sutunlar, deger_adi)
    g_yer = None
    if "group_column" in request:
        grup_adi = _trt_ad(request["group_column"])
        if grup_adi == deger_adi:
            raise ValueError("grup sutunu deger sutunuyla ayni")
        g_yer = sutun_yeri(sutunlar, grup_adi)
    cikti_adi = _trt_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    toplamlar = {}  # seri anahtarı (grup hücresi; grup yoksa None) → ara toplam
    yeni = []
    for satir in satirlar:
        deger = ondalik(satir[d_yer])
        anahtar = satir[g_yer] if g_yer is not None else None
        onceki = toplamlar.get(anahtar)
        # Decimal toplamının üssü işlenen üslerinin küçüğüdür: kesir basamağı = serideki yazılı basamakların en büyüğü.
        toplam = deger if onceki is None else BAGLAM.add(onceki, deger)
        toplamlar[anahtar] = toplam
        yeni.append(satir + [ondalik_yaz(toplam)])  # -0 yazılmaz; 32 tam basamağı aşan ara toplam → ValueError
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
