from fractions import Fraction as _HC_Kesir

_HC_OLCEKLER = ("HB", "HRC", "HV")


def _hc_tablo_denetle(tablo):
    """Ortak tablo biçimi (şemanın da denetlediği koşullar); perform doğrudan çağrıldığında da ValueError versin."""
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    return tablo_ac(tablo)


def _hc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _hc_olcek(deger):
    if not isinstance(deger, str) or deger not in _HC_OLCEKLER:
        raise ValueError("olcek kodu")
    return deger


def _hc_sayi(metin):
    return _HC_Kesir(ondalik(metin))


def _hc_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yok; tam kısım en çok 32 basamak."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _HC_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if len(str(tam)) > 32:
        raise ValueError("aralik disi")
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    return "-" + metin if deger < 0 and birim != 0 else metin


def _hc_cevir(x, kaynak, hedef, basamak):
    """Bir değeri bir hedef sütununa çevirir; tablo dışı ya da boş hücreye dayanan sonuç ""."""
    if x < min(kaynak[0], kaynak[-1]) or x > max(kaynak[0], kaynak[-1]):
        return ""
    for i, xi in enumerate(kaynak):
        if x == xi:
            return "" if hedef[i] is None else _hc_yaz(hedef[i], basamak)
    for i in range(len(kaynak) - 1):
        x0, x1 = kaynak[i], kaynak[i + 1]
        if min(x0, x1) < x < max(x0, x1):
            y0, y1 = hedef[i], hedef[i + 1]
            if y0 is None or y1 is None:
                return ""
            return _hc_yaz(y0 + (x - x0) * (y1 - y0) / (x1 - x0), basamak)
    raise ValueError("aralik bulunamadi")  # tekdüze tabloda olamaz


def perform(request):
    alanlar = {"table", "value_column", "from_scale", "targets", "conversion_table", "decimals"}
    if not isinstance(request, dict) or set(request) != alanlar:
        raise ValueError("istek alanlari")
    sutunlar, satirlar = _hc_tablo_denetle(request["table"])
    d_yer = sutun_yeri(sutunlar, _hc_ad(request["value_column"]))
    kaynak_olcek = _hc_olcek(request["from_scale"])

    hedefler = request["targets"]
    if not isinstance(hedefler, list) or not 1 <= len(hedefler) <= 2:
        raise ValueError("hedef sayisi")
    hedef_olcekler, hedef_adlar = [], []
    for hedef in hedefler:
        if not isinstance(hedef, dict) or set(hedef) != {"scale", "column"}:
            raise ValueError("hedef alanlari")
        olcek, ad = _hc_olcek(hedef["scale"]), _hc_ad(hedef["column"])
        if olcek == kaynak_olcek or olcek in hedef_olcekler:
            raise ValueError("hedef olcek")
        if ad in hedef_adlar:
            raise ValueError("hedef adlari ayni")
        yeni_sutun(sutunlar, ad)
        hedef_olcekler.append(olcek)
        hedef_adlar.append(ad)

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("basamak")

    d_sutunlar, d_satirlar = _hc_tablo_denetle(request["conversion_table"])
    if len(d_satirlar) < 2:
        raise ValueError("donusum tablosu en az 2 satir")
    k_yer = sutun_yeri(d_sutunlar, kaynak_olcek)
    kaynak = [_hc_sayi(satir[k_yer]) for satir in d_satirlar]
    yon = 1 if kaynak[1] > kaynak[0] else -1  # eşitlik aşağıda yakalanır
    for onceki, sonraki in zip(kaynak, kaynak[1:]):
        if (sonraki - onceki) * yon <= 0:
            raise ValueError("kaynak kesin tekduze degil")
    hedef_sutunlari = []
    for olcek in hedef_olcekler:
        h_yer = sutun_yeri(d_sutunlar, olcek)
        degerler = [None if satir[h_yer] == "" else _hc_sayi(satir[h_yer]) for satir in d_satirlar]
        dolu = [deger for deger in degerler if deger is not None]
        for onceki, sonraki in zip(dolu, dolu[1:]):
            if (sonraki - onceki) * yon < 0:
                raise ValueError("hedef kaynakla ayni yonde degil")
        hedef_sutunlari.append(degerler)

    yeni = []
    for satir in satirlar:
        x = _hc_sayi(satir[d_yer])
        yeni.append(satir + [_hc_cevir(x, kaynak, hedef, basamak) for hedef in hedef_sutunlari])
    return {"table": {"columns": sutunlar + hedef_adlar, "rows": yeni}}
