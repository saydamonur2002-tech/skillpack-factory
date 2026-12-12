def perform(request):
    sol_sutunlar, sol_satirlar = tablo_ac(request["left"])
    sag_sutunlar, sag_satirlar = tablo_ac(request["right"])
    anahtarlar = list(request["keys"])
    if not anahtarlar or len(set(anahtarlar)) != len(anahtarlar):
        raise ValueError("anahtarlar bos ya da tekrarli")
    sol_yer = [sutun_yeri(sol_sutunlar, ad) for ad in anahtarlar]
    sag_yer = [sutun_yeri(sag_sutunlar, ad) for ad in anahtarlar]
    tasinan = [i for i, ad in enumerate(sag_sutunlar) if ad not in anahtarlar]
    for i in tasinan:
        yeni_sutun(sol_sutunlar, sag_sutunlar[i])  # anahtar olmayan sağ sütun solda da varsa geçersiz
    dizin = {}
    for satir in sag_satirlar:
        dizin.setdefault(tuple(satir[i] for i in sag_yer), []).append(satir)
    yeni = []
    for satir in sol_satirlar:
        for eslesen in dizin.get(tuple(satir[i] for i in sol_yer), []):
            yeni.append(list(satir) + [eslesen[i] for i in tasinan])
    return {"table": {"columns": sol_sutunlar + [sag_sutunlar[i] for i in tasinan], "rows": yeni}}
