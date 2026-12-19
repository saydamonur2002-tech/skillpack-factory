from fractions import Fraction as _PgKesir

_PG_ALANLAR = ("table", "id_column", "gross_column", "prior_base_column", "deductions", "brackets",
               "stamp_rate", "base_column", "cum_base_column", "income_tax_column", "stamp_column",
               "net_column", "decimals")
_PG_SINIR = 10 ** 32


def _pg_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PG_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pg_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("ad")
    return deger


def _pg_sayi(metin):
    """Ondalık metin (JSON dizgisi) → kesin kesir."""
    return _PgKesir(ondalik(metin))


def _pg_oran(metin):
    oran = _pg_sayi(metin)
    if not 0 <= oran <= 1:
        raise ValueError("oran aralik disi")
    return oran


def _pg_kesintiler(liste):
    if not isinstance(liste, list) or not 1 <= len(liste) <= 5:
        raise ValueError("deductions")
    sonuc = []
    for oge in liste:
        if not isinstance(oge, dict) or set(oge) != {"name", "rate", "ceiling"}:
            raise ValueError("kesinti anahtarlari")
        ad = _pg_ad(oge["name"])
        oran = _pg_oran(oge["rate"])
        tavan = None
        if oge["ceiling"] is not None:
            tavan = _pg_sayi(oge["ceiling"])
            if tavan < 0:
                raise ValueError("negatif tavan")
        sonuc.append((ad, oran, tavan))
    return sonuc


def _pg_dilimler(liste):
    """[(alt, üst ya da None, oran), ...]; üst sınırlar kesin artan, ilki > 0, yalnız sonuncusu null."""
    if not isinstance(liste, list) or not 1 <= len(liste) <= 10:
        raise ValueError("brackets")
    sonuc, alt = [], _PgKesir(0)
    for sira, oge in enumerate(liste):
        if not isinstance(oge, dict) or set(oge) != {"upto", "rate"}:
            raise ValueError("dilim anahtarlari")
        oran = _pg_oran(oge["rate"])
        if sira == len(liste) - 1:
            if oge["upto"] is not None:
                raise ValueError("son dilim sinirli")
            sonuc.append((alt, None, oran))
        else:
            if oge["upto"] is None:
                raise ValueError("ara dilim sinirsiz")
            ust = _pg_sayi(oge["upto"])
            if ust <= alt:  # ilki > 0, sonrakiler kesin artan
                raise ValueError("dilim siniri artan degil")
            sonuc.append((alt, ust, oran))
            alt = ust
    return sonuc


def _pg_vergi(dilimler, x):
    """V(x) = Σ oran × max(0, min(x, üst) − alt), kesin."""
    toplam = _PgKesir(0)
    for alt, ust, oran in dilimler:
        tepe = x if ust is None else min(x, ust)
        if tepe > alt:
            toplam += oran * (tepe - alt)
    return toplam


def _pg_yuvarla(deger, basamak):
    """`basamak` kesir basamağına, tam yarıda sıfırdan uzağa (half_up); sonuç kesin kesir."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _PgKesir(1, 2)).__floor__()
    return _PgKesir(-birim if deger < 0 else birim, olcek)


def _pg_kat_mi(deger, basamak):
    return (deger * 10 ** basamak).denominator == 1


def _pg_yaz(deger, basamak):
    """10^−basamak katı kesin değer → tam `basamak` kesir basamaklı metin; -0 yok; tam kısım ≤ 32 basamak."""
    if abs(deger) >= _PG_SINIR:
        raise ValueError("aralik disi")
    olcek = 10 ** basamak
    birim = deger * olcek
    if birim.denominator != 1:
        raise ValueError("basamak disi")
    birim = birim.numerator
    isaret = "-" if birim < 0 else ""
    birim = abs(birim)
    if basamak == 0:
        return f"{isaret}{birim}"
    return f"{isaret}{birim // olcek}.{birim % olcek:0{basamak}d}"


def perform(request):
    _pg_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    kesintiler = _pg_kesintiler(request["deductions"])
    dilimler = _pg_dilimler(request["brackets"])
    damga_orani = _pg_oran(request["stamp_rate"])

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_pg_ad(request[alan]) for alan in ("id_column", "gross_column", "prior_base_column")]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    k_yer, b_yer, p_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    sabit_adlar = [_pg_ad(request[alan]) for alan in ("base_column", "cum_base_column", "income_tax_column",
                                                       "stamp_column", "net_column")]
    yeni_adlar = [ad for ad, _, _ in kesintiler] + sabit_adlar
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("yeni sutun adlari ayni")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        if not satir[k_yer]:
            raise ValueError("bos kimlik")
        brut = _pg_sayi(satir[b_yer])
        onceki = _pg_sayi(satir[p_yer])
        if brut < 0 or onceki < 0 or not _pg_kat_mi(brut, basamak) or not _pg_kat_mi(onceki, basamak):
            raise ValueError("brut ya da onceki matrah")
        kalemler = []
        for _, oran, tavan in kesintiler:
            taban = brut if tavan is None else min(brut, tavan)
            kalemler.append(_pg_yuvarla(oran * taban, basamak))
        matrah = brut - sum(kalemler, _PgKesir(0))
        if matrah < 0:
            raise ValueError("negatif matrah")
        kumulatif = onceki + matrah
        gelir_vergisi = _pg_yuvarla(_pg_vergi(dilimler, kumulatif) - _pg_vergi(dilimler, onceki), basamak)
        damga = _pg_yuvarla(brut * damga_orani, basamak)
        net = matrah - gelir_vergisi - damga
        degerler = kalemler + [matrah, kumulatif, gelir_vergisi, damga, net]
        yeni.append(list(satir) + [_pg_yaz(deger, basamak) for deger in degerler])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
