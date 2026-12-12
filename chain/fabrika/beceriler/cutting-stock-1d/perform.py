from fractions import Fraction as _CsKesir

_CS_SUTUNLAR = ["bar", "seq", "type", "piece", "length"]
_CS_EN_COK_ADET = 1000


def _cs_istek_denetle(request, alanlar):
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


def _cs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cs_yaz(deger):
    """Kesin değer (≥ 0, sonlu ondalık) → üssüz en kısa düz ondalık; -0 yok, 32 tam / 8 kesir sınırı."""
    olcek = 10 ** 8
    birim = deger * olcek
    if birim.denominator != 1:
        raise ValueError("8 kesir basamagini asti")
    birim = birim.numerator
    isaret = "-" if birim < 0 else ""
    birim = abs(birim)
    tam, kesir = divmod(birim, olcek)
    metin = str(tam)
    if kesir:
        metin += "." + f"{kesir:08d}".rstrip("0")
    metin = isaret + metin if birim else metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cs_istek_denetle(request, ("table", "name_column", "length_column", "quantity_column", "stock_length",
                                "kerf"))
    stok = _CsKesir(ondalik(request["stock_length"]))
    kerf = _CsKesir(ondalik(request["kerf"]))
    if stok <= 0 or kerf < 0:
        raise ValueError("stok > 0, kerf >= 0 olmali")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_cs_ad(request[alan]) for alan in ("name_column", "length_column", "quantity_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")
    ad_yer, boy_yer, adet_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    gorulen, turler, toplam = set(), [], 0
    for satir in satirlar:
        ad = satir[ad_yer]
        if ad == "" or ad.isspace():
            raise ValueError("bos parca adi")
        if ad in gorulen:
            raise ValueError("yinelenen parca adi")
        gorulen.add(ad)
        boy = _CsKesir(ondalik(satir[boy_yer]))
        if not 0 < boy <= stok:
            raise ValueError("parca boyu 0 < boy <= stok olmali")
        adet = _CsKesir(ondalik(satir[adet_yer]))
        if adet.denominator != 1 or adet < 0:
            raise ValueError("adet tam ve >= 0 olmali")
        adet = adet.numerator
        toplam += adet
        if toplam > _CS_EN_COK_ADET:
            raise ValueError("toplam adet siniri")
        turler.append((ad, boy, adet))

    parcalar = [(ad, boy) for ad, boy, adet in turler for _ in range(adet)]
    parcalar.sort(key=lambda parca: -parca[1])  # kararlı: eşit boyda tablo sırası korunur

    cubuklar = []  # her çubuk: [kullanılan boy, [(ad, boy), ...]]
    for ad, boy in parcalar:
        for cubuk in cubuklar:
            if cubuk[0] + kerf + boy <= stok:
                cubuk[0] += kerf + boy
                cubuk[1].append((ad, boy))
                break
        else:
            cubuklar.append([boy, [(ad, boy)]])

    yeni = []
    for no, (kullanilan, icerik) in enumerate(cubuklar, 1):
        for sira, (ad, boy) in enumerate(icerik, 1):
            yeni.append([str(no), str(sira), "cut", ad, _cs_yaz(boy)])
        yeni.append([str(no), str(len(icerik) + 1), "waste", "", _cs_yaz(stok - kullanilan)])
    return {"table": {"columns": list(_CS_SUTUNLAR), "rows": yeni}}
