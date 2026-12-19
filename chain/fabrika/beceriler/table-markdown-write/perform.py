_TMW_HIZA = {None: "---", "left": ":---", "center": ":---:", "right": "---:"}


def _tmw_istek_denetle(request, alanlar):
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


def _tmw_hucre(deger):
    """\\ → \\\\, | → \\|, CRLF / LF / CR → <br> (CRLF tek <br>)."""
    parca = []
    i = 0
    while i < len(deger):
        c = deger[i]
        if c == "\\":
            parca.append("\\\\")
        elif c == "|":
            parca.append("\\|")
        elif c == "\r":
            parca.append("<br>")
            if deger[i + 1:i + 2] == "\n":
                i += 1
        elif c == "\n":
            parca.append("<br>")
        else:
            parca.append(c)
        i += 1
    return "".join(parca)


def _tmw_satir(hucreler):
    return "| " + " | ".join(hucreler) + " |\n"


def perform(request):
    _tmw_istek_denetle(request, ("table", "align"))
    hiza = request["align"]
    if not isinstance(hiza, dict):
        raise ValueError("align nesne degil")
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad, deger in hiza.items():
        sutun_yeri(sutunlar, ad)
        if not isinstance(deger, str) or deger not in ("left", "center", "right"):
            raise ValueError("gecersiz hiza")
    parca = [_tmw_satir([_tmw_hucre(ad) for ad in sutunlar]),
             _tmw_satir([_TMW_HIZA[hiza.get(ad)] for ad in sutunlar])]
    for satir in satirlar:
        parca.append(_tmw_satir([_tmw_hucre(h) for h in satir]))
    return {"markdown_text": "".join(parca)}
