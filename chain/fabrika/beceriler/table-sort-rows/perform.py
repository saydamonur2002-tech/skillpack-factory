def _anahtar_islevi(yer, tur):
    if tur == "text":
        return lambda satir: satir[yer]
    if tur == "decimal":
        return lambda satir: ondalik(satir[yer])
    raise ValueError("bilinmeyen tur")


def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    anahtarlar = request["keys"]
    if not anahtarlar:
        raise ValueError("anahtar yok")
    adlar = [anahtar["column"] for anahtar in anahtarlar]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki kez")
    islevler = []
    for anahtar in anahtarlar:
        if anahtar["order"] not in ("asc", "desc"):
            raise ValueError("bilinmeyen yon")
        islev = _anahtar_islevi(sutun_yeri(sutunlar, anahtar["column"]), anahtar["type"])
        for satir in satirlar:
            islev(satir)  # decimal hücreleri satır sayısından bağımsız denetlenir
        islevler.append((islev, anahtar["order"] == "desc"))
    # Kararlı sort: en az öncelikli anahtardan başlayarak art arda sırala; reverse=True eşitlerin sırasını korur.
    for islev, ters in reversed(islevler):
        satirlar.sort(key=islev, reverse=ters)
    return {"table": {"columns": sutunlar, "rows": satirlar}}
