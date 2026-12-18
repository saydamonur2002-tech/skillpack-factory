_UTM_ALANLAR = ("table", "url_column", "source_column", "medium_column", "campaign_column", "missing_label")
_UTM_PARAMETRELER = ("utm_source", "utm_medium", "utm_campaign")
_UTM_ONALTILIK = frozenset(b"0123456789ABCDEFabcdef")


def _utm_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_UTM_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _UTM_ALANLAR[1:]:
        if not isinstance(request[alan], str) or request[alan] == "":
            raise ValueError("bos ya da metin olmayan alan")


def _utm_coz(metin):
    """+ → boşluk, sonra yüzde kodlama; bayt dizisi katı UTF-8. Bozuk kodlamada ValueError."""
    try:
        baytlar = metin.replace("+", " ").encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("utf-8 baytlarina cevrilemeyen metin")
    cikti = bytearray()
    i, n = 0, len(baytlar)
    while i < n:
        b = baytlar[i]
        if b == 0x25:  # %
            if i + 2 >= n:
                raise ValueError("eksik yuzde dizisi")
            if baytlar[i + 1] not in _UTM_ONALTILIK or baytlar[i + 2] not in _UTM_ONALTILIK:
                raise ValueError("bozuk yuzde dizisi")
            cikti.append(int(baytlar[i + 1:i + 3].decode("ascii"), 16))
            i += 3
        else:
            cikti.append(b)
            i += 1
    try:
        return bytes(cikti).decode("utf-8", "strict")
    except UnicodeDecodeError:
        raise ValueError("gecersiz utf-8")


def _utm_ayir(hucre):
    """Hücreden üç parametrenin çözülmüş değeri (eksikse None), parametre sırasıyla."""
    govde = hucre.split("#", 1)[0]
    if "?" not in govde:
        return [None, None, None]
    sorgu = govde.split("?", 1)[1]
    degerler = {}
    for parca in sorgu.split("&"):
        if parca == "":
            continue
        ad_ham, esit, deger_ham = parca.partition("=")
        ad = _utm_coz(ad_ham)
        if ad in _UTM_PARAMETRELER and ad not in degerler:
            degerler[ad] = _utm_coz(deger_ham) if esit else ""
    return [degerler.get(ad) or None for ad in _UTM_PARAMETRELER]


def perform(request):
    _utm_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    url_yer = sutun_yeri(sutunlar, request["url_column"])
    yeniler = [request["source_column"], request["medium_column"], request["campaign_column"]]
    if len(set(yeniler)) != 3:
        raise ValueError("ayni yeni sutun adi")
    for ad in yeniler:
        yeni_sutun(sutunlar, ad)
    eksik = request["missing_label"]
    sonuc = []
    for satir in satirlar:
        sonuc.append(satir + [eksik if d is None else d for d in _utm_ayir(satir[url_yer])])
    return {"table": {"columns": sutunlar + yeniler, "rows": sonuc}}
