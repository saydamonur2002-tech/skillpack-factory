def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    anahtarlar, toplananlar = request["keys"], request["sum_columns"]
    if set(anahtarlar) & set(toplananlar):
        raise ValueError("anahtar ve toplam sutunu ortak")
    a_yer = [sutun_yeri(sutunlar, ad) for ad in anahtarlar]
    t_yer = [sutun_yeri(sutunlar, ad) for ad in toplananlar]
    gruplar = {}
    for satir in satirlar:
        anahtar = tuple(satir[i] for i in a_yer)
        degerler = [ondalik(satir[i]) for i in t_yer]
        if anahtar in gruplar:
            gruplar[anahtar] = [BAGLAM.add(x, y) for x, y in zip(gruplar[anahtar], degerler)]
        else:
            gruplar[anahtar] = degerler
    satirlar = [list(anahtar) + [ondalik_yaz(x) for x in toplam] for anahtar, toplam in gruplar.items()]
    return {"table": {"columns": list(anahtarlar) + list(toplananlar), "rows": satirlar}}
