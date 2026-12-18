from fractions import Fraction

_MAC_ALANLAR = ("table", "item_column", "side_column", "in_label", "out_label", "quantity_column", "price_column",
                "avg_cost_column", "balance_qty_column", "realized_pnl_column", "decimals")


def _mac_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MAC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _mac_metin(deger):
    """Boş olmayan metin; kırpılmaz, yalnız boşluktan oluşan metin sıradan bir değerdir."""
    if not isinstance(deger, str) or not deger:
        raise ValueError("bos ya da metin olmayan deger")
    return deger


def _mac_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if deger < 0 and birim != 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mac_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    giris, cikis = _mac_metin(request["in_label"]), _mac_metin(request["out_label"])
    if giris == cikis:
        raise ValueError("etiketler ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_mac_metin(request[alan]) for alan in ("item_column", "side_column", "quantity_column",
                                                     "price_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni girdi sutunu")
    k_yer, t_yer, m_yer, f_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    yeni_adlar = [_mac_metin(request[alan]) for alan in ("avg_cost_column", "balance_qty_column",
                                                          "realized_pnl_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("ayni yeni sutun")

    durum = {}  # kalem → [kalan miktar Q, ortalama birim maliyet C], kesin Fraction
    yeni = []
    for satir in satirlar:
        kalem, tur = satir[k_yer], satir[t_yer]
        if kalem == "":
            raise ValueError("bos kalem")
        miktar = Fraction(ondalik(satir[m_yer]))
        if miktar <= 0:
            raise ValueError("miktar sifir ya da negatif")
        fiyat = Fraction(ondalik(satir[f_yer]))
        if fiyat < 0:
            raise ValueError("negatif fiyat")
        kayit = durum.setdefault(kalem, [Fraction(0), Fraction(0)])
        kalan, ortalama = kayit
        if tur == giris:
            ortalama = (kalan * ortalama + miktar * fiyat) / (kalan + miktar)
            kalan += miktar
            kar = Fraction(0)
        elif tur == cikis:
            if miktar > kalan:
                raise ValueError("acik satis")
            kar = (fiyat - ortalama) * miktar
            kalan -= miktar
            if kalan == 0:
                ortalama = Fraction(0)
        else:
            raise ValueError("bilinmeyen tur")
        kayit[0], kayit[1] = kalan, ortalama
        yeni.append(satir + [_mac_yaz(ortalama, basamak), _mac_yaz(kalan, basamak), _mac_yaz(kar, basamak)])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
