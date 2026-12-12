def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    anahtarlar, cikis = list(request["keys"]), request["output_column"]
    if not anahtarlar or len(set(anahtarlar)) != len(anahtarlar):
        raise ValueError("anahtarlar bos ya da tekrarli")
    if cikis in anahtarlar:
        raise ValueError("cikis sutunu anahtar")
    a_yer = [sutun_yeri(sutunlar, ad) for ad in anahtarlar]
    yeni_sutun(sutunlar, cikis)
    sayilar = {}
    for satir in satirlar:
        anahtar = tuple(satir[i] for i in a_yer)
        sayilar[anahtar] = sayilar.get(anahtar, 0) + 1
    satirlar = [list(anahtar) + [str(sayi)] for anahtar, sayi in sayilar.items()]
    return {"table": {"columns": anahtarlar + [cikis], "rows": satirlar}}
