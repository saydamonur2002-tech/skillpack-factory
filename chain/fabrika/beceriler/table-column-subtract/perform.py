def _tcs_istek_denetle(request, alanlar):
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


def _tcs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def perform(request):
    _tcs_istek_denetle(request, ("table", "minuend_column", "subtrahend", "result_column"))
    sutunlar, satirlar = tablo_ac(request["table"])
    eksilen_yer = sutun_yeri(sutunlar, _tcs_ad(request["minuend_column"]))
    cikan = request["subtrahend"]
    if not isinstance(cikan, dict):
        raise ValueError("subtrahend nesne degil")
    if set(cikan) == {"column"}:
        cikan_yer, sabit = sutun_yeri(sutunlar, _tcs_ad(cikan["column"])), None
    elif set(cikan) == {"constant"}:
        cikan_yer, sabit = None, ondalik(cikan["constant"])  # satır olmasa da doğrulanır
    else:
        raise ValueError("subtrahend tam olarak bir alan icermeli")
    sonuc_adi = _tcs_ad(request["result_column"])
    yeni_sutun(sutunlar, sonuc_adi)
    yeni = []
    for satir in satirlar:
        eksilen = ondalik(satir[eksilen_yer])
        cikarilan = ondalik(satir[cikan_yer]) if cikan_yer is not None else sabit
        # Decimal farkının üssü iki üssün küçüğüdür: kesir basamağı = yazılı basamakların büyüğü; kesin (prec 100).
        fark = BAGLAM.subtract(eksilen, cikarilan)
        yeni.append(satir + [ondalik_yaz(fark)])  # -0 yazılmaz; 32 tam basamağı aşan → ValueError
    return {"table": {"columns": sutunlar + [sonuc_adi], "rows": yeni}}
