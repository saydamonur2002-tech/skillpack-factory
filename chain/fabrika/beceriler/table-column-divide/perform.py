def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    pay_yer = sutun_yeri(sutunlar, request["numerator_column"])
    payda = request["denominator"]
    if set(payda) == {"column"}:
        payda_yer, sabit = sutun_yeri(sutunlar, payda["column"]), None
    elif set(payda) == {"constant"}:
        payda_yer, sabit = None, ondalik(payda["constant"])
        if sabit.is_zero():
            raise ValueError("payda sifir")
    else:
        raise ValueError("payda tam olarak bir alan icermeli")
    basamak, kural = request["decimals"], request["rounding"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8 or kural not in KURALLAR:
        raise ValueError("gecersiz yuvarlama")
    yeni_sutun(sutunlar, request["result_column"])
    yeni = []
    for satir in satirlar:
        pay = ondalik(satir[pay_yer])
        bolen = ondalik(satir[payda_yer]) if payda_yer is not None else sabit
        if bolen.is_zero():
            raise ValueError("payda sifir")
        bolum = BAGLAM.divide(pay, bolen)
        yeni.append(satir + [ondalik_yaz(yuvarla(bolum, basamak, kural))])
    return {"table": {"columns": sutunlar + [request["result_column"]], "rows": yeni}}
