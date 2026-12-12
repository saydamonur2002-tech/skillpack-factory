from fractions import Fraction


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


def _kesir_basamagi(metin):
    return len(metin) - metin.index(".") - 1 if "." in metin else 0


def _iki_basamak(deger):
    """Kesin değer (≥ 0) → 2 kesir basamağı, tam yarıda sıfırdan uzağa."""
    birim = (deger * 100 + Fraction(1, 2)).__floor__()
    metin = f"{birim // 100}.{birim % 100:02d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _negatif_olmayan(metin):
    deger = ondalik(metin)
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def perform(request):
    _istek_denetle(request, ("table", "product_column", "amount_column", "nutrient_columns"))
    sutunlar, satirlar = tablo_ac(request["table"])
    urun_adi, miktar_adi = _ad(request["product_column"]), _ad(request["amount_column"])
    besinler = request["nutrient_columns"]
    if not isinstance(besinler, list) or not besinler:
        raise ValueError("besin sutunlari bos")
    besinler = [_ad(ad) for ad in besinler]
    if len(set(besinler)) != len(besinler):
        raise ValueError("besin sutunu tekrar")
    if urun_adi == miktar_adi or urun_adi in besinler or miktar_adi in besinler:
        raise ValueError("sutun adlari cakisiyor")
    u_yer = sutun_yeri(sutunlar, urun_adi)
    m_yer = sutun_yeri(sutunlar, miktar_adi)
    b_yer = [sutun_yeri(sutunlar, ad) for ad in besinler]

    gruplar = {}  # ürün → [toplam miktar (Decimal), en uzun kesir basamağı, [Σ miktar×besin (Fraction)]]
    for satir in satirlar:
        metin = satir[m_yer]
        miktar = _negatif_olmayan(metin)
        degerler = [_negatif_olmayan(satir[i]) for i in b_yer]
        urun = satir[u_yer]
        if urun not in gruplar:
            gruplar[urun] = [Decimal(0), 0, [Fraction(0)] * len(besinler)]
        grup = gruplar[urun]
        grup[0] = BAGLAM.add(grup[0], miktar)
        grup[1] = max(grup[1], _kesir_basamagi(metin))
        kesir_miktar = Fraction(miktar)
        grup[2] = [t + kesir_miktar * Fraction(d) for t, d in zip(grup[2], degerler)]

    yeni = []
    for urun, (toplam, basamak, carpimlar) in gruplar.items():
        if toplam.is_zero():
            raise ValueError("toplam miktar sifir")
        payda = Fraction(toplam)
        toplam_metni = ondalik_yaz(toplam.quantize(Decimal(1).scaleb(-basamak), context=BAGLAM))
        yeni.append([urun, toplam_metni] + [_iki_basamak(c / payda) for c in carpimlar])
    return {"table": {"columns": [urun_adi, miktar_adi] + besinler, "rows": yeni}}
