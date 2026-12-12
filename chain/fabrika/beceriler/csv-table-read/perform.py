import csv
import io


def perform(request):
    metin = request["csv_text"]
    if metin.startswith("﻿"):
        metin = metin[1:]
    if metin == "":
        raise ValueError("bos metin")
    okuyucu = csv.reader(io.StringIO(metin, newline=""), delimiter=request["delimiter"], quotechar='"',
                         doublequote=True, strict=True)
    try:
        satirlar = list(okuyucu)
    except csv.Error as hata:
        raise ValueError("csv") from hata
    tablo = {"columns": satirlar[0], "rows": satirlar[1:]}
    tablo_ac(tablo)
    return {"table": tablo}
