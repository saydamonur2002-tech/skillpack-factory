_FD_ALANLAR = ("table", "factor_column", "level_column", "run_column")
_FD_UST_SINIR = 4096
_FD_EN_UZUN = 32


def _fd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_FD_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _fd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("alan adi")
    return deger


def _fd_etiket(metin):
    """Faktör adı ya da seviye: boş olmayan, en çok 32 kod noktalı metin."""
    if not isinstance(metin, str) or not metin or len(metin) > _FD_EN_UZUN:
        raise ValueError("gecersiz etiket")
    return metin


def perform(request):
    _fd_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    f_adi = _fd_ad(request["factor_column"])
    s_adi = _fd_ad(request["level_column"])
    deney_adi = _fd_ad(request["run_column"])
    if f_adi == s_adi:
        raise ValueError("faktor ve seviye sutunu ayni")
    f_yer = sutun_yeri(sutunlar, f_adi)
    s_yer = sutun_yeri(sutunlar, s_adi)
    if not satirlar:
        raise ValueError("satirsiz tablo")

    faktorler = []   # ilk görülme sırasıyla faktör adları
    seviyeler = {}   # faktör → ilk görülme sırasıyla seviye listesi
    gorulen = {}     # faktör → seviye kümesi (yalnız üyelik denetimi; yinelenmez)
    for satir in satirlar:
        faktor = _fd_etiket(satir[f_yer])
        seviye = _fd_etiket(satir[s_yer])
        if faktor not in seviyeler:
            faktorler.append(faktor)
            seviyeler[faktor] = []
            gorulen[faktor] = set()
        if seviye in gorulen[faktor]:
            raise ValueError("yinelenen faktor-seviye cifti")
        gorulen[faktor].add(seviye)
        seviyeler[faktor].append(seviye)

    if deney_adi in seviyeler:
        raise ValueError("deney sutunu bir faktor adina esit")
    sayilar = [len(seviyeler[faktor]) for faktor in faktorler]
    if any(n < 2 for n in sayilar):
        raise ValueError("tek seviyeli faktor")
    toplam = 1
    for n in sayilar:
        toplam *= n
        if toplam > _FD_UST_SINIR:
            raise ValueError("deney sayisi ust siniri asiyor")

    adimlar = []     # P1 = 1, Pj = n1 · … · n(j−1)
    p = 1
    for n in sayilar:
        adimlar.append(p)
        p *= n
    yeni = []
    for r in range(1, toplam + 1):
        satir = [str(r)]
        for faktor, n, adim in zip(faktorler, sayilar, adimlar):
            satir.append(seviyeler[faktor][((r - 1) // adim) % n])
        yeni.append(satir)
    return {"table": {"columns": [deney_adi] + faktorler, "rows": yeni}}
