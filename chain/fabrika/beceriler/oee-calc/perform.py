from fractions import Fraction


def _yuzde(oran):
    """Kesin oran → yüzde, 2 kesir basamağı, yarım yukarı (oran ≥ 0)."""
    birim = (oran * 10000 + Fraction(1, 2)).__floor__()
    return f"{birim // 100}.{birim % 100:02d}"


def _sayi(metin):
    return Fraction(ondalik(metin))


def _adet(metin):
    deger = _sayi(metin)
    if deger.denominator != 1:
        raise ValueError("adet tam sayi degil")
    return deger


def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi, cikti = request["columns"], request["output_columns"]
    yer = {ad: sutun_yeri(sutunlar, girdi[ad]) for ad in
           ("planned_minutes", "run_minutes", "ideal_cycle_seconds", "total_count", "good_count")}
    yeni_adlar = [cikti[ad] for ad in ("availability", "performance", "quality", "oee")]
    if len(set(yeni_adlar)) != 4:
        raise ValueError("cikti adlari ayni")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    yeni = []
    for satir in satirlar:
        planli = _sayi(satir[yer["planned_minutes"]])
        calisma = _sayi(satir[yer["run_minutes"]])
        cevrim = _sayi(satir[yer["ideal_cycle_seconds"]])
        toplam = _adet(satir[yer["total_count"]])
        saglam = _adet(satir[yer["good_count"]])
        if not (0 < calisma <= planli and cevrim > 0 and toplam > 0 and 0 <= saglam <= toplam):
            raise ValueError("oee kosulu")
        if cevrim * toplam > calisma * 60:
            raise ValueError("performans yuzde yuzu asiyor")
        kullanilabilirlik = calisma / planli
        performans = cevrim * toplam / (calisma * 60)
        kalite = saglam / toplam
        oee = kullanilabilirlik * performans * kalite
        yeni.append(satir + [_yuzde(kullanilabilirlik), _yuzde(performans), _yuzde(kalite), _yuzde(oee)])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
