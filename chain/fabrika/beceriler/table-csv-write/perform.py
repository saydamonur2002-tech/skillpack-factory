_TCW_AYRACLAR = (",", ";", "\t")
_TCW_SATIR_SONU = {"lf": "\n", "crlf": "\r\n"}


def _tcw_istek_denetle(request, alanlar):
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


def _tcw_alan(deger, ayrac, tek_sutun):
    tirnak = (ayrac in deger or '"' in deger or "\n" in deger or "\r" in deger
              or (deger == "" and tek_sutun)
              or (deger != "" and (deger[0] in " \t" or deger[-1] in " \t")))
    return '"' + deger.replace('"', '""') + '"' if tirnak else deger


def perform(request):
    _tcw_istek_denetle(request, ("table", "delimiter", "line_ending"))
    ayrac, son = request["delimiter"], request["line_ending"]
    if not isinstance(ayrac, str) or ayrac not in _TCW_AYRACLAR:
        raise ValueError("gecersiz ayrac")
    if not isinstance(son, str) or son not in _TCW_SATIR_SONU:
        raise ValueError("gecersiz satir sonu")
    sutunlar, satirlar = tablo_ac(request["table"])
    tek = len(sutunlar) == 1
    parca = []
    for satir in [sutunlar] + satirlar:
        parca.append(ayrac.join(_tcw_alan(h, ayrac, tek) for h in satir) + _TCW_SATIR_SONU[son])
    return {"csv_text": "".join(parca)}
