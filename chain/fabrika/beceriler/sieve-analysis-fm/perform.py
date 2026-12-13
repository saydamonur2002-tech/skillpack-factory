from fractions import Fraction as _ElekKesir

_ELEK_ZORUNLU = ("table", "sieve_column", "mass_column", "fm_sieves", "percent_decimals", "fm_decimals")
_ELEK_SECIMLI = ("specimen_column",)
_ELEK_SABIT = ("retained_pct", "cumulative_retained_pct", "passing_pct", "fineness_modulus")


def _elek_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_ELEK_ZORUNLU) <= set(request) <= set(_ELEK_ZORUNLU) | set(
            _ELEK_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _elek_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _elek_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("basamak")
    return deger


def _elek_yaz(deger, basamak):
    """Negatif olmayan kesin kesri half_up ile bir kez yuvarlayıp tam basamakla yazar."""
    if deger < 0:
        raise ValueError("eksi sonuc")
    olcek = 10 ** basamak
    tam = (deger * olcek * 2 + 1) // 2  # floor(x·10^b + 1/2): x ≥ 0 için yarıda sıfırdan uzağa
    return ondalik_yaz(Decimal(tam).scaleb(-basamak, context=BAGLAM))


def perform(request):
    _elek_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = []
    if "specimen_column" in request:
        adlar.append(_elek_ad(request["specimen_column"]))
    elek_adi, kutle_adi = _elek_ad(request["sieve_column"]), _elek_ad(request["mass_column"])
    adlar += [elek_adi, kutle_adi]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun")
    if any(ad in _ELEK_SABIT for ad in adlar):
        raise ValueError("sabit adla cakisma")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    n_yer = yerler[0] if len(yerler) == 3 else None
    e_yer, k_yer = yerler[-2], yerler[-1]

    fm_liste = request["fm_sieves"]
    if not isinstance(fm_liste, list) or not fm_liste:
        raise ValueError("fm_sieves")
    fm_elekler = [ondalik(oge) for oge in fm_liste]
    if any(d <= 0 for d in fm_elekler):
        raise ValueError("fm elegi sifir ya da eksi")
    if len(set(fm_elekler)) != len(fm_elekler):
        raise ValueError("fm elegi yinelenmis")
    yuzde_b = _elek_basamak(request["percent_decimals"])
    fm_b = _elek_basamak(request["fm_decimals"])

    sira, numuneler = [], {}  # numune kimliği → [(açıklık, kütle, satır), ...]
    for satir in satirlar:
        kimlik = satir[n_yer] if n_yer is not None else None
        if kimlik == "":
            raise ValueError("bos numune")
        acik = ondalik(satir[e_yer])
        kutle = ondalik(satir[k_yer])
        if acik < 0 or kutle < 0:
            raise ValueError("eksi deger")
        if kimlik not in numuneler:
            numuneler[kimlik] = []
            sira.append(kimlik)
        numuneler[kimlik].append((acik, kutle, satir))

    yeni = []
    for kimlik in sira:
        grup = numuneler[kimlik]
        acikliklar = [acik for acik, _, _ in grup]
        if len(set(acikliklar)) != len(acikliklar):
            raise ValueError("ayni aciklik")  # iki tava da burada yakalanır
        if any(d not in acikliklar for d in fm_elekler):
            raise ValueError("fm elegi numunede yok")
        grup = sorted(grup, key=lambda oge: oge[0], reverse=True)
        toplam = sum((_ElekKesir(kutle) for _, kutle, _ in grup), _ElekKesir(0))
        if toplam <= 0:
            raise ValueError("toplam kutle sifir")
        birikim, sonuclar, fm_toplam = _ElekKesir(0), [], _ElekKesir(0)
        for acik, kutle, satir in grup:
            birikim += _ElekKesir(kutle)
            kalan = _ElekKesir(kutle) * 100 / toplam
            kumulatif = birikim * 100 / toplam
            if acik in fm_elekler:
                fm_toplam += kumulatif
            sonuclar.append((satir, kalan, kumulatif, 100 - kumulatif))
        fm_metin = _elek_yaz(fm_toplam / 100, fm_b)
        for satir, kalan, kumulatif, gecen in sonuclar:
            kopya = ([satir[n_yer]] if n_yer is not None else []) + [satir[e_yer], satir[k_yer]]
            yeni.append(kopya + [_elek_yaz(kalan, yuzde_b), _elek_yaz(kumulatif, yuzde_b),
                                 _elek_yaz(gecen, yuzde_b), fm_metin])
    return {"table": {"columns": adlar + list(_ELEK_SABIT), "rows": yeni}}
