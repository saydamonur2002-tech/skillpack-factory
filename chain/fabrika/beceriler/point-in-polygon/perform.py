from fractions import Fraction as _PipKesir


def _pip_istek_denetle(request, alanlar):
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


def _pip_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pip_kesir(metin):
    """Ondalık metin (tablo.py deseni) → kesin kesir; desen önce denetlenir."""
    if not isinstance(metin, str) or not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("ondalik degil")
    return _PipKesir(metin)


def _pip_capraz(ax, ay, bx, by):
    return ax * by - ay * bx


def _pip_bolge(bolge):
    """Bölge nesnesi → (ad, köşeler); sözleşmenin bölge kuralları burada denetlenir."""
    if not isinstance(bolge, dict) or set(bolge) != {"name", "vertices"}:
        raise ValueError("bolge alanlari")
    ad, koseler = bolge["name"], bolge["vertices"]
    if not isinstance(ad, str) or not ad.strip():
        raise ValueError("bolge adi")
    if not isinstance(koseler, list) or not 3 <= len(koseler) <= 50:
        raise ValueError("kose sayisi")
    noktalar = []
    for kose in koseler:
        if not isinstance(kose, list) or len(kose) != 2:
            raise ValueError("kose iki ogeli degil")
        noktalar.append((_pip_kesir(kose[0]), _pip_kesir(kose[1])))
    n = len(noktalar)
    for i in range(n):
        if noktalar[i] == noktalar[(i + 1) % n]:
            raise ValueError("art arda ayni kose")
    (x0, y0), (x1, y1) = noktalar[0], noktalar[1]
    if all(_pip_capraz(x1 - x0, y1 - y0, x - x0, y - y0) == 0 for x, y in noktalar):
        raise ValueError("dogrudas kose")
    return ad, noktalar


def _pip_icinde(px, py, noktalar):
    """Kenar üzerinde (köşe dahil) ya da çift-tek kuralıyla içeride mi."""
    n = len(noktalar)
    for i in range(n):
        (ax, ay), (bx, by) = noktalar[i], noktalar[(i + 1) % n]
        if (_pip_capraz(bx - ax, by - ay, px - ax, py - ay) == 0
                and min(ax, bx) <= px <= max(ax, bx) and min(ay, by) <= py <= max(ay, by)):
            return True
    kesim = 0
    for i in range(n):
        (ax, ay), (bx, by) = noktalar[i], noktalar[(i + 1) % n]
        if (ay > py) != (by > py):
            xk = ax + (py - ay) * (bx - ax) / (by - ay)
            if xk > px:
                kesim += 1
    return kesim % 2 == 1


def perform(request):
    _pip_istek_denetle(request, ("table", "x_column", "y_column", "zones", "outside_label", "zone_column"))
    sutunlar, satirlar = tablo_ac(request["table"])
    x_adi, y_adi = _pip_ad(request["x_column"]), _pip_ad(request["y_column"])
    if x_adi == y_adi:
        raise ValueError("ayni sutun")
    x_yer = sutun_yeri(sutunlar, x_adi)
    y_yer = sutun_yeri(sutunlar, y_adi)
    bolge_adi = _pip_ad(request["zone_column"])
    yeni_sutun(sutunlar, bolge_adi)

    bolgeler = request["zones"]
    if not isinstance(bolgeler, list) or not 1 <= len(bolgeler) <= 20:
        raise ValueError("bolge sayisi")
    cozulmus = [_pip_bolge(bolge) for bolge in bolgeler]
    adlar = [ad for ad, _ in cozulmus]
    if len(set(adlar)) != len(adlar):
        raise ValueError("bolge adi yinelenmis")
    disari = request["outside_label"]
    if not isinstance(disari, str) or disari in adlar:
        raise ValueError("disari etiketi")

    yeni = []
    for satir in satirlar:
        px, py = _pip_kesir(satir[x_yer]), _pip_kesir(satir[y_yer])
        etiket = disari
        for ad, noktalar in cozulmus:
            if _pip_icinde(px, py, noktalar):
                etiket = ad
                break
        yeni.append(satir + [etiket])
    return {"table": {"columns": sutunlar + [bolge_adi], "rows": yeni}}
