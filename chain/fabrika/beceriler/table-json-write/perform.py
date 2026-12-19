_TJW_OZEL = {'"': '\\"', "\\": "\\\\", "\b": "\\b", "\f": "\\f", "\n": "\\n", "\r": "\\r", "\t": "\\t"}


def _tjw_istek_denetle(request, alanlar):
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


def _tjw_metin(deger):
    parca = ['"']
    for c in deger:
        if c in _TJW_OZEL:
            parca.append(_TJW_OZEL[c])
        elif ord(c) < 0x20:
            parca.append("\\u%04x" % ord(c))
        else:
            parca.append(c)
    parca.append('"')
    return "".join(parca)


def _tjw_sayi(hucre):
    """Ondalık metin, JSON sayısı olarak aynen; JSON'da geçersiz önde sıfır (01, -00.5) reddedilir."""
    ondalik(hucre)
    tam = hucre.lstrip("-").split(".")[0]
    if len(tam) > 1 and tam[0] == "0":
        raise ValueError("onde sifir JSON sayisi degil")
    return hucre


def perform(request):
    _tjw_istek_denetle(request, ("table", "number_columns"))
    sayisal = request["number_columns"]
    if not isinstance(sayisal, list) or not all(isinstance(ad, str) for ad in sayisal) or \
            len(set(sayisal)) != len(sayisal):
        raise ValueError("gecersiz number_columns")
    sutunlar, satirlar = tablo_ac(request["table"])
    yerler = {sutun_yeri(sutunlar, ad) for ad in sayisal}
    adlar = [_tjw_metin(ad) for ad in sutunlar]
    nesneler = []
    for satir in satirlar:
        ciftler = []
        for yer, hucre in enumerate(satir):
            ciftler.append(adlar[yer] + ":" + (_tjw_sayi(hucre) if yer in yerler else _tjw_metin(hucre)))
        nesneler.append("{" + ",".join(ciftler) + "}")
    return {"json_text": "[" + ",".join(nesneler) + "]"}
