def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    sol = sutun_yeri(sutunlar, request["left_column"])
    sag = request["right"]
    sag_yer = sutun_yeri(sutunlar, sag["column"]) if "column" in sag else None
    sabit = None if sag_yer is not None else ondalik(sag["constant"])
    yeni_sutun(sutunlar, request["result_column"])
    yeni = []
    for satir in satirlar:
        carpan = ondalik(satir[sag_yer]) if sag_yer is not None else sabit
        carpim = BAGLAM.multiply(ondalik(satir[sol]), carpan)
        yeni.append(satir + [ondalik_yaz(yuvarla(carpim, request["decimals"], request["rounding"]))])
    return {"table": {"columns": sutunlar + [request["result_column"]], "rows": yeni}}
