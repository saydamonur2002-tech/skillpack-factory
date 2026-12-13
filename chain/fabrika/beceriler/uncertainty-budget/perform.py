_UB_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])
_UB_ZORUNLU = ("table", "value_column", "distribution_column", "decimals")
_UB_SECIMLI = ("coverage_factor_column", "sensitivity_column", "group_column", "coverage_factor", "per_component")
_UB_OZET_ADLAR = ("components", "combined_u", "k", "expanded_u")
_UB_BUTCE_ADLAR = ("standard_u", "contribution_pct", "combined_u", "expanded_u")
_UB_DAGILIMLAR = ("normal", "rectangular", "triangular", "u-shaped")


def _ub_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_UB_ZORUNLU) <= set(request) <= set(_UB_ZORUNLU) | set(_UB_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    if "per_component" in request and not isinstance(request["per_component"], bool):
        raise ValueError("per_component")


def _ub_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ub_k(metin):
    """1 ≤ k ≤ 10 olan ondalık metin → Decimal (kesin)."""
    k = ondalik(metin)
    if not Decimal(1) <= k <= Decimal(10):
        raise ValueError("kapsam carpani aralik disi")
    return k


def _ub_yaz(deger, basamak):
    """50 basamaklı Decimal → `basamak` kesir basamağı half_up (100 basamaklı bağlamda); 32 tam basamak sınırı."""
    if not deger.is_zero() and deger.adjusted() > 40:
        raise ValueError("aralik disi")
    return ondalik_yaz(yuvarla(deger, basamak, "half_up"))


def _ub_hesap(satirlar, a_yer, d_yer, k_yer, c_yer, g_yer, k, basamak, butce):
    c = _UB_BAGLAM
    kokler = {"rectangular": c.sqrt(Decimal(3)), "triangular": c.sqrt(Decimal(6)), "u-shaped": c.sqrt(Decimal(2))}
    bilesenler = []  # satır başına (grup anahtarı, u_i, q_i)
    for satir in satirlar:
        a = ondalik(satir[a_yer])
        if a < 0:
            raise ValueError("negatif a")
        dagilim = satir[d_yer]
        if dagilim not in _UB_DAGILIMLAR:
            raise ValueError("bilinmeyen dagilim")
        if dagilim == "normal":
            if k_yer is None:
                raise ValueError("coverage_factor_column gerekli")
            bolen = _ub_k(satir[k_yer])
        else:
            if k_yer is not None and satir[k_yer] != "":
                raise ValueError("normal olmayan satirda k_i dolu")
            bolen = kokler[dagilim]
        duyarlilik = ondalik(satir[c_yer]) if c_yer is not None else Decimal(1)
        p = c.multiply(duyarlilik.copy_abs(), a)
        u = c.divide(p, bolen)
        q = c.multiply(u, u)
        bilesenler.append((satir[g_yer] if g_yer is not None else None, u, q))

    gruplar = {}  # grup → [bileşen sayısı, S]; ekleme sırası = ilk görülme sırası
    for anahtar, _, q in bilesenler:
        grup = gruplar.setdefault(anahtar, [0, Decimal(0)])
        grup[0] += 1
        grup[1] = c.add(grup[1], q)
    sonuc = {}
    for anahtar, (sayi, toplam) in gruplar.items():
        if toplam.is_zero():
            raise ValueError("birlesik belirsizlik sifir")
        uc = c.sqrt(toplam)
        sonuc[anahtar] = (sayi, toplam, _ub_yaz(uc, basamak), _ub_yaz(c.multiply(k, uc), basamak))

    if butce:
        ekler = []
        for anahtar, u, q in bilesenler:
            _, toplam, uc_metin, buyuk_u_metin = sonuc[anahtar]
            yuzde = c.divide(c.multiply(Decimal(100), q), toplam)
            ekler.append([_ub_yaz(u, basamak), _ub_yaz(yuzde, basamak), uc_metin, buyuk_u_metin])
        return ekler
    return [(anahtar, sayi, uc_metin, buyuk_u_metin) for anahtar, (sayi, _, uc_metin, buyuk_u_metin) in sonuc.items()]


def perform(request):
    _ub_istek_denetle(request)
    basamak = request["decimals"]
    butce = request.get("per_component", False)
    k = _ub_k(request["coverage_factor"]) if "coverage_factor" in request else Decimal(2)
    sutunlar, satirlar = tablo_ac(request["table"])

    adlar = [_ub_ad(request["value_column"]), _ub_ad(request["distribution_column"])]
    secimli = {}
    for alan in ("coverage_factor_column", "sensitivity_column", "group_column"):
        if alan in request:
            secimli[alan] = _ub_ad(request[alan])
            adlar.append(secimli[alan])
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    a_yer, d_yer = yerler[0], yerler[1]
    k_yer = sutun_yeri(sutunlar, secimli["coverage_factor_column"]) if "coverage_factor_column" in secimli else None
    c_yer = sutun_yeri(sutunlar, secimli["sensitivity_column"]) if "sensitivity_column" in secimli else None
    grup_adi = secimli.get("group_column")
    g_yer = sutun_yeri(sutunlar, grup_adi) if grup_adi is not None else None

    if butce:
        for ad in _UB_BUTCE_ADLAR:
            yeni_sutun(sutunlar, ad)
    elif grup_adi is not None and grup_adi in _UB_OZET_ADLAR:
        raise ValueError("grup sutunu sabit adla ayni")

    try:
        sonuc = _ub_hesap(satirlar, a_yer, d_yer, k_yer, c_yer, g_yer, k, basamak, butce)
    except ArithmeticError:  # bağlam tuzakları (InvalidOperation, DivisionByZero, Overflow)
        raise ValueError("baglam tuzagi")

    if butce:
        return {"table": {"columns": sutunlar + list(_UB_BUTCE_ADLAR),
                          "rows": [satir + ek for satir, ek in zip(satirlar, sonuc)]}}
    k_metin = format(k.normalize(context=_UB_BAGLAM), "f")
    yeni = []
    for anahtar, sayi, uc_metin, buyuk_u_metin in sonuc:
        satir = [str(sayi), uc_metin, k_metin, buyuk_u_metin]
        yeni.append([anahtar] + satir if grup_adi is not None else satir)
    basliklar = ([grup_adi] if grup_adi is not None else []) + list(_UB_OZET_ADLAR)
    return {"table": {"columns": basliklar, "rows": yeni}}
