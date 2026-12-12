def _istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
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


def _ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _genislik_once(komsular, baslangic):
    """Başlangıçtan en kısa bağ sayısı; başlangıcın kendisi sonuçta yok, döngüler bir kez ziyaret edilir."""
    derinlik = {baslangic: 0}
    sira = [baslangic]
    i = 0
    while i < len(sira):
        lot = sira[i]
        i += 1
        for komsu in komsular.get(lot, ()):
            if komsu not in derinlik:
                derinlik[komsu] = derinlik[lot] + 1
                sira.append(komsu)
    del derinlik[baslangic]
    return derinlik


def perform(request):
    _istek_denetle(request, ("table", "parent_column", "child_column", "lot", "direction"))
    sutunlar, satirlar = tablo_ac(request["table"])
    ust_adi, alt_adi = _ad(request["parent_column"]), _ad(request["child_column"])
    if ust_adi == alt_adi:
        raise ValueError("ayni sutun")
    p_yer = sutun_yeri(sutunlar, ust_adi)
    c_yer = sutun_yeri(sutunlar, alt_adi)
    lot, yon = request["lot"], request["direction"]
    if not isinstance(lot, str):
        raise ValueError("lot metin degil")
    if yon not in ("forward", "backward", "both"):
        raise ValueError("bilinmeyen yon")

    ileri, geri, gorulen = {}, {}, set()
    for satir in satirlar:
        ust, alt = satir[p_yer], satir[c_yer]
        if ust == "" or alt == "":
            raise ValueError("bos lot")
        gorulen.add(ust)
        gorulen.add(alt)
        ileri.setdefault(ust, []).append(alt)
        geri.setdefault(alt, []).append(ust)
    if lot not in gorulen:
        raise ValueError("lot tabloda yok")

    yeni = []
    for ad, komsular in (("forward", ileri), ("backward", geri)):
        if yon in (ad, "both"):
            yeni += [(ad, d, l) for l, d in _genislik_once(komsular, lot).items()]
    yeni.sort()  # direction (kod noktası), depth (sayısal), lot (kod noktası)
    return {"table": {"columns": ["lot", "direction", "depth"], "rows": [[l, ad, str(d)] for ad, d, l in yeni]}}
