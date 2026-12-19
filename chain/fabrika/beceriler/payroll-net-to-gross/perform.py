from fractions import Fraction as _PnFraction

_PN_ALANLAR = ("table", "id_column", "net_column", "prior_base_column", "deductions", "brackets", "stamp_rate",
               "gross_column", "base_column", "cum_base_column", "income_tax_column", "stamp_column",
               "computed_net_column", "decimals")


def _pn_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PN_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pn_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("ad")
    return deger


def _pn_kesir(metin):
    """Ondalık metin (JSON dizgisi, desene uyar) → kesin Fraction."""
    return _PnFraction(ondalik(metin))


def _pn_oran(metin):
    oran = _pn_kesir(metin)
    if not 0 <= oran <= 1:
        raise ValueError("oran 0-1 disi")
    return oran


def _pn_kesintiler(deger):
    if not isinstance(deger, list) or not 1 <= len(deger) <= 5:
        raise ValueError("deductions")
    sonuc = []
    for oge in deger:
        if not isinstance(oge, dict) or set(oge) != {"name", "rate", "ceiling"}:
            raise ValueError("kesinti anahtarlari")
        tavan = None
        if oge["ceiling"] is not None:
            tavan = _pn_kesir(oge["ceiling"])
            if tavan < 0:
                raise ValueError("negatif tavan")
        sonuc.append((_pn_ad(oge["name"]), _pn_oran(oge["rate"]), tavan))
    return sonuc


def _pn_dilimler(deger):
    """[(alt, üst | None, oran), ...]; üst sınırlar kesin artan, ilki > 0, yalnız sonuncusu None."""
    if not isinstance(deger, list) or not 1 <= len(deger) <= 10:
        raise ValueError("brackets")
    sonuc, alt = [], _PnFraction(0)
    for sira, oge in enumerate(deger):
        if not isinstance(oge, dict) or set(oge) != {"upto", "rate"}:
            raise ValueError("dilim anahtarlari")
        son = sira == len(deger) - 1
        if son:
            if oge["upto"] is not None:
                raise ValueError("son dilim upto null degil")
            ust = None
        else:
            if oge["upto"] is None:
                raise ValueError("ara dilim upto null")
            ust = _pn_kesir(oge["upto"])
            if ust <= alt:  # ilki > 0, sonrakiler kesin artan
                raise ValueError("upto kesin artan degil")
        sonuc.append((alt, ust, _pn_oran(oge["rate"])))
        alt = ust
    return sonuc


def _pn_y(deger, olcek):
    """Kesin değer → olcek = 10^decimals birimine half_up (tam yarıda sıfırdan uzağa); birim sayısı (int)."""
    if deger < 0:
        return -((-deger * olcek + _PnFraction(1, 2)).__floor__())
    return (deger * olcek + _PnFraction(1, 2)).__floor__()


def _pn_v(x, dilimler):
    toplam = _PnFraction(0)
    for alt, ust, oran in dilimler:
        tavan = x if ust is None else min(x, ust)
        if tavan > alt:
            toplam += oran * (tavan - alt)
    return toplam


def _pn_bordro(k, olcek, kesintiler, dilimler, damga, onceki):
    """Brüt k birim için kalemler (birim sayısı olarak, int); M < 0 ise None. onceki: P'nin birim sayısı."""
    brut = _PnFraction(k, olcek)
    kalemler = []
    for _, oran, tavan in kesintiler:
        taban = brut if tavan is None else min(brut, tavan)
        kalemler.append(_pn_y(oran * taban, olcek))
    matrah = k - sum(kalemler)
    if matrah < 0:
        return None
    kumulatif = onceki + matrah
    gv = _pn_y(_pn_v(_PnFraction(kumulatif, olcek), dilimler) - _pn_v(_PnFraction(onceki, olcek), dilimler), olcek)
    dv = _pn_y(brut * damga, olcek)
    net = k - sum(kalemler) - gv - dv
    return kalemler, matrah, kumulatif, gv, dv, net


def _pn_yaz(birim, basamak):
    """Birim sayısı (10^-basamak katı) → tam `basamak` kesir basamaklı metin; -0 yok; 32 tam basamak sınırı."""
    isaret = "-" if birim < 0 else ""
    birim = abs(birim)
    if basamak == 0:
        metin = isaret + str(birim)
    else:
        olcek = 10 ** basamak
        metin = f"{isaret}{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pn_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    olcek = 10 ** basamak
    kesintiler = _pn_kesintiler(request["deductions"])
    dilimler = _pn_dilimler(request["brackets"])
    damga = _pn_oran(request["stamp_rate"])
    payda = 1 - sum(oran for _, oran, _ in kesintiler) - max(oran for _, _, oran in dilimler) - damga
    if payda <= 0:
        raise ValueError("D <= 0")

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_pn_ad(request[alan]) for alan in ("id_column", "net_column", "prior_base_column")]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    id_yer, net_yer, onceki_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    yeni_adlar = ([_pn_ad(request["gross_column"])] + [ad for ad, _, _ in kesintiler]
                  + [_pn_ad(request[alan]) for alan in ("base_column", "cum_base_column", "income_tax_column",
                                                         "stamp_column", "computed_net_column")])
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutunlar ayni")

    n = len(kesintiler)
    yeni = []
    for satir in satirlar:
        if satir[id_yer] == "":
            raise ValueError("bos kimlik")
        hedef = _pn_kesir(satir[net_yer])
        if hedef < 0:
            raise ValueError("negatif hedef net")
        onceki = _pn_kesir(satir[onceki_yer])
        if onceki < 0 or (onceki * olcek).denominator != 1:
            raise ValueError("onceki matrah")
        onceki_birim = int(onceki * olcek)

        def kabul(k):
            sonuc = _pn_bordro(k, olcek, kesintiler, dilimler, damga, onceki_birim)
            return sonuc if sonuc is not None and _PnFraction(sonuc[5], olcek) >= hedef else None

        k = 0
        if kabul(0) is None:
            birim = _PnFraction(1, olcek)
            lo, hi = 0, -((-(hedef + (n + 2) * birim) / (payda * birim)).__floor__())  # kesin tavan
            while hi - lo > 1:
                m = (lo + hi) // 2
                if kabul(m) is not None:
                    hi = m
                else:
                    lo = m
            k = hi
        sonuc = kabul(k)
        if sonuc is None:  # sözleşmeye göre olamaz (hi her zaman kabul edilir)
            raise ValueError("arama kabul edilmeyen brutte bitti")
        kalemler, matrah, kumulatif, gv, dv, net = sonuc
        degerler = [k] + kalemler + [matrah, kumulatif, gv, dv, net]
        yeni.append(satir + [_pn_yaz(d, basamak) for d in degerler])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
