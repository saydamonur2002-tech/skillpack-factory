def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    yer = sutun_yeri(sutunlar, request["column"])
    if "lower" not in request and "upper" not in request:
        raise ValueError("esik yok")
    alt = ondalik(request["lower"]) if "lower" in request else None
    ust = ondalik(request["upper"]) if "upper" in request else None
    if alt is not None and ust is not None and alt > ust:
        raise ValueError("alt esik ustten buyuk")
    yeni_sutun(sutunlar, request["output_column"])
    yeni = []
    for satir in satirlar:
        deger = ondalik(satir[yer])
        if alt is not None and deger < alt:
            isaret = "low"
        elif ust is not None and deger > ust:
            isaret = "high"
        else:
            isaret = "ok"
        yeni.append(satir + [isaret])
    return {"table": {"columns": sutunlar + [request["output_column"]], "rows": yeni}}
