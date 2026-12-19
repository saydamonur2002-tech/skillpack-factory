from fractions import Fraction as _SrKesir

_SR_ZORUNLU = ("table", "margins", "iterations", "decimals", "output_column")
_SR_SECIMLI = ("weight_column",)
_SR_OLCEK = 10 ** 8  # iç hassasiyet: 8 kesir basamağı, ağırlıklar bu birimde tam sayı tutulur


def _sr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not all(isinstance(k, str) for k in request):
        raise ValueError("istek alanlari")
    if not set(_SR_ZORUNLU) <= set(request) <= set(_SR_ZORUNLU) | set(_SR_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sr_tam(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("gecersiz tam sayi")
    return deger


def _sr_birim(metin):
    """Pozitif ondalık metin → 10^-8 biriminde tam sayı (desen en çok 8 kesir basamağı verir)."""
    deger = _SrKesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return int(deger * _SR_OLCEK)


def _sr_yukari_bol(pay, payda):
    """Pozitif pay/payda → en yakın tam sayı, tam yarıda yukarı (half_up)."""
    return (2 * pay + payda) // (2 * payda)


def _sr_yaz(birim, basamak):
    """10^-8 birimli ağırlık → `basamak` kesir basamağına half_up, her zaman tam o kadar basamak."""
    bolen = 10 ** (8 - basamak)
    deger = _sr_yukari_bol(birim, bolen)
    olcek = 10 ** basamak
    metin = str(deger) if basamak == 0 else f"{deger // olcek}.{deger % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _sr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    agirlik_adi = _sr_ad(request["weight_column"]) if "weight_column" in request else None
    a_yer = sutun_yeri(sutunlar, agirlik_adi) if agirlik_adi is not None else None
    tur = _sr_tam(request["iterations"], 1, 100)
    basamak = _sr_tam(request["decimals"], 0, 8)
    cikti_adi = _sr_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    marjinler = request["margins"]
    if not isinstance(marjinler, list) or not marjinler:
        raise ValueError("margins bos ya da liste degil")
    gorulen_sutun, plan = set(), []  # plan: [(sütun yeri, {kategori: hedef})]
    for marjin in marjinler:
        if not isinstance(marjin, dict) or set(marjin) != {"column", "targets"}:
            raise ValueError("marjin alanlari")
        ad = _sr_ad(marjin["column"])
        if ad == agirlik_adi or ad in gorulen_sutun:
            raise ValueError("marjin sutunu gecersiz")
        gorulen_sutun.add(ad)
        yer = sutun_yeri(sutunlar, ad)
        hedefler = marjin["targets"]
        if not isinstance(hedefler, dict) or not hedefler:
            raise ValueError("targets bos ya da nesne degil")
        oranlar = {}
        for kategori, metin in hedefler.items():
            if not isinstance(kategori, str) or kategori == "":
                raise ValueError("bos kategori anahtari")
            oran = _SrKesir(ondalik(metin))
            if oran <= 0:
                raise ValueError("hedef pozitif degil")
            oranlar[kategori] = oran
        if sum(oranlar.values()) != 1:
            raise ValueError("hedef toplami 1 degil")
        veride = set()
        for satir in satirlar:
            hucre = satir[yer]
            if hucre == "" or hucre not in oranlar:
                raise ValueError("kategori hedefsiz ya da bos")
            veride.add(hucre)
        if veride != set(oranlar):
            raise ValueError("hedefli kategori veride yok")
        plan.append((yer, oranlar))

    agirliklar = [_sr_birim(satir[a_yer]) if a_yer is not None else _SR_OLCEK for satir in satirlar]
    t0 = sum(agirliklar)  # 10^-8 biriminde, kesin
    for _ in range(tur):
        for yer, oranlar in plan:
            toplamlar = {}
            for satir, w in zip(satirlar, agirliklar):
                toplamlar[satir[yer]] = toplamlar.get(satir[yer], 0) + w
            yeni = []
            for satir, w in zip(satirlar, agirliklar):
                oran = oranlar[satir[yer]]
                # w·hedef·T0/W_k, birimler: w_b·hedef·T0_b/W_b; 8 basamağa half_up
                deger = _sr_yukari_bol(w * oran.numerator * t0, oran.denominator * toplamlar[satir[yer]])
                if deger == 0:
                    raise ValueError("agirlik sifira yuvarlandi")
                yeni.append(deger)
            agirliklar = yeni
    satirlar_cikis = [satir + [_sr_yaz(w, basamak)] for satir, w in zip(satirlar, agirliklar)]
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": satirlar_cikis}}
