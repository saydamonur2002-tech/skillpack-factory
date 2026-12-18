from fractions import Fraction as _LbKesir

_LB_ZORUNLU = ("table", "tx_power_column", "tx_gain_column", "rx_gain_column", "frequency_column",
               "distance_column", "fspl_column", "received_column")
_LB_SECIMLI = ("loss_column", "sensitivity_column", "margin_column")
_LB_K_YUZDE = 3244  # 100·K, K = 32.44 (d km, f MHz)
_LB_DB_SINIR = 1000
_LB_F_SINIR = 1000000
_LB_D_SINIR = 100000


def _lb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_LB_ZORUNLU) <= anahtarlar <= set(_LB_ZORUNLU) | set(_LB_SECIMLI):
        raise ValueError("istek alanlari")
    if ("sensitivity_column" in request) != ("margin_column" in request):
        raise ValueError("sensitivity_column ve margin_column birlikte verilir")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _lb_ad(deger):
    """Boş olmayan, en az bir boşluk dışı karakterli dizgi; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _lb_sayi(metin, kesir_en_cok):
    """Ondalık metin → kesin kesir; yazımdaki kesir basamağı sayısı sınırlanır."""
    ondalik(metin)  # ortak desen (tür ve biçim)
    if "." in metin and len(metin.split(".", 1)[1]) > kesir_en_cok:
        raise ValueError("kesir basamagi fazla")
    return _LbKesir(metin)


def _lb_db(metin, negatif_olur=True):
    deger = _lb_sayi(metin, 2)
    if not -_LB_DB_SINIR <= deger <= _LB_DB_SINIR or (not negatif_olur and deger < 0):
        raise ValueError("dB aralik disi")
    return deger


def _lb_pozitif(metin, sinir):
    deger = _lb_sayi(metin, 4)
    if not 0 < deger <= sinir:
        raise ValueError("f ya da d aralik disi")
    return deger


def _lb_karsilastir(buyuk, kucuk, us):
    """buyuk ile kucuk·10^us karşılaştırması (−1, 0, 1); us negatif olabilir."""
    if us >= 0:
        sol, sag = buyuk, kucuk * 10 ** us
    else:
        sol, sag = buyuk * 10 ** (-us), kucuk
    return (sol > sag) - (sol < sag)


def _lb_fspl_yuzde(r):
    """Yuvarlanmış 100·FSPL (tam sayı): m + 3244; 10^e ≤ r^4000 < 10^(e+1), m = ⌈e/2⌉ (kesin tamsayı)."""
    ust_p, ust_q = r.numerator ** 4000, r.denominator ** 4000
    # tahmin: log10(2) ≈ 30103/100000 ile bit uzunluklarından; ardından kesin karşılaştırmayla düzeltilir
    e = ((ust_p.bit_length() - ust_q.bit_length()) * 30103) // 100000
    while _lb_karsilastir(ust_p, ust_q, e) < 0:  # 10^e·Q > P
        e -= 1
    while _lb_karsilastir(ust_p, ust_q, e + 1) >= 0:  # 10^(e+1)·Q ≤ P
        e += 1
    m = -((-e) // 2)
    return m + _LB_K_YUZDE


def _lb_yaz(yuzde):
    """Tam sayı (yüzde birim) → tam 2 kesir basamaklı metin; negatif sıfır yok."""
    isaret = "-" if yuzde < 0 else ""
    mutlak = -yuzde if yuzde < 0 else yuzde
    metin = f"{isaret}{mutlak // 100}.{mutlak % 100:02d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _lb_istek_denetle(request)
    girdi_alanlari = ["tx_power_column", "tx_gain_column", "rx_gain_column", "frequency_column",
                      "distance_column"]
    girdi_alanlari += [alan for alan in ("loss_column", "sensitivity_column") if alan in request]
    cikti_alanlari = ["fspl_column", "received_column"] + (["margin_column"] if "margin_column" in request else [])
    girdi_adlari = [_lb_ad(request[alan]) for alan in girdi_alanlari]
    cikti_adlari = [_lb_ad(request[alan]) for alan in cikti_alanlari]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    if len(set(cikti_adlari)) != len(cikti_adlari):
        raise ValueError("cikti sutunlari ayni")

    sutunlar, satirlar = tablo_ac(request["table"])
    yer = {alan: sutun_yeri(sutunlar, request[alan]) for alan in girdi_alanlari}
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)

    l_yer = yer.get("loss_column")
    s_yer = yer.get("sensitivity_column")
    yeni = []
    for satir in satirlar:
        pt = _lb_db(satir[yer["tx_power_column"]])
        gt = _lb_db(satir[yer["tx_gain_column"]])
        gr = _lb_db(satir[yer["rx_gain_column"]])
        f = _lb_pozitif(satir[yer["frequency_column"]], _LB_F_SINIR)
        d = _lb_pozitif(satir[yer["distance_column"]], _LB_D_SINIR)
        kayip = _lb_db(satir[l_yer], negatif_olur=False) if l_yer is not None else _LbKesir(0)
        duyarlilik = _lb_db(satir[s_yer]) if s_yer is not None else None

        fspl = _lb_fspl_yuzde(d * f)
        toplam = (pt + gt + gr - kayip) * 100  # 2 kesir basamaklı girdiler → tam sayı
        if toplam.denominator != 1:
            raise ValueError("beklenmeyen kesir")
        alinan = int(toplam) - fspl
        ekler = [_lb_yaz(fspl), _lb_yaz(alinan)]
        if duyarlilik is not None:
            ekler.append(_lb_yaz(alinan - int(duyarlilik * 100)))
        yeni.append(satir + ekler)
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
