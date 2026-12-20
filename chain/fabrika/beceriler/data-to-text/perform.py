import re as _dtt_re

_DTT_YER_TUTUCU = _dtt_re.compile(r"\{\{([^}]*)\}\}")


def _dtt_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"table", "template", "separator"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    if len(tablo["rows"]) > 1000:
        raise ValueError("satir sayisi")
    sablon = request["template"]
    if not isinstance(sablon, str) or not 1 <= len(sablon) <= 5000:
        raise ValueError("template")
    ayirac = request["separator"]
    if not isinstance(ayirac, str) or len(ayirac) > 100:
        raise ValueError("separator")


def perform(request):
    _dtt_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    sablon = request["template"]
    parcalar = []
    son = 0
    for eslesme in _DTT_YER_TUTUCU.finditer(sablon):
        ad = eslesme.group(1).strip(" ")
        if not ad:
            raise ValueError("bos ad")
        parcalar.append((sablon[son:eslesme.start()], sutun_yeri(sutunlar, ad)))
        son = eslesme.end()
    kuyruk = sablon[son:]
    metinler = []
    for satir in satirlar:
        metinler.append("".join(duz + satir[yer] for duz, yer in parcalar) + kuyruk)
    return {"text": request["separator"].join(metinler)}
