def _tpv_istek_denetle(request, alanlar):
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


def perform(request):
    _tpv_istek_denetle(request, ("table", "index_columns", "pivot_column", "value_column", "fill"))
    anahtarlar = request["index_columns"]
    pivot, deger, dolgu = request["pivot_column"], request["value_column"], request["fill"]
    if not isinstance(anahtarlar, list) or not 1 <= len(anahtarlar) <= 16 or \
            not all(isinstance(ad, str) for ad in anahtarlar) or len(set(anahtarlar)) != len(anahtarlar):
        raise ValueError("gecersiz index_columns")
    if not isinstance(pivot, str) or not isinstance(deger, str) or not isinstance(dolgu, str):
        raise ValueError("gecersiz alan tipi")
    if pivot == deger or pivot in anahtarlar or deger in anahtarlar:
        raise ValueError("cakisan sutunlar")
    sutunlar, satirlar = tablo_ac(request["table"])
    anahtar_yerleri = [sutun_yeri(sutunlar, ad) for ad in anahtarlar]
    pivot_yeri, deger_yeri = sutun_yeri(sutunlar, pivot), sutun_yeri(sutunlar, deger)
    yeni_adlar = []       # pivot değerleri, ilk görülme sırası
    yeni_sira = {}
    birlesimler = []      # anahtar birleşimleri, ilk görülme sırası
    hucreler = {}         # birleşim → {pivot değeri: hücre}
    yasak = set(anahtarlar)
    for satir in satirlar:
        ad = satir[pivot_yeri]
        if ad == "" or ad in yasak:
            raise ValueError("gecersiz pivot degeri")
        if ad not in yeni_sira:
            yeni_sira[ad] = len(yeni_adlar)
            yeni_adlar.append(ad)
            if len(yeni_adlar) > 256:
                raise ValueError("cok fazla yeni sutun")
        birlesim = tuple(satir[yer] for yer in anahtar_yerleri)
        if birlesim not in hucreler:
            hucreler[birlesim] = {}
            birlesimler.append(birlesim)
        if ad in hucreler[birlesim]:
            raise ValueError("yinelenen cift")
        hucreler[birlesim][ad] = satir[deger_yeri]
    yeni_satirlar = [list(b) + [hucreler[b].get(ad, dolgu) for ad in yeni_adlar] for b in birlesimler]
    tablo = {"columns": list(anahtarlar) + yeni_adlar, "rows": yeni_satirlar}
    tablo_ac(tablo)
    return {"table": tablo}
