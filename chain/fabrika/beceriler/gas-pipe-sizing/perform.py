from fractions import Fraction

_GPS_ALANLAR = ("table", "flow_column", "length_column", "allowed_loss_column", "allowed_loss_unit",
                "formula_unit", "k", "a", "b", "diameters", "decimals")
_GPS_CIKTI_ADLARI = ("diameter_mm", "pressure_loss")
_GPS_BIRIMLER = ("mbar", "Pa")
# ΔP* < 2·izin_f ≤ 2e34 olan adaylarda |v − ΔP*| < 1e-40 için bağıl hata < 5e-75 yeter; 220 basamak bol payla karşılar.
_GPS_BAGLAM = Context(prec=220, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                      traps=[InvalidOperation, DivisionByZero, Overflow])
_GPS_ARA_BASAMAK = 30
_GPS_KAYDIR = {Fraction(1): 0, Fraction(100): 2, Fraction(1, 100): -2}


def _gps_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_GPS_ALANLAR):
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
    for alan in ("allowed_loss_unit", "formula_unit"):
        if not isinstance(request[alan], str) or request[alan] not in _GPS_BIRIMLER:
            raise ValueError(alan)


def _gps_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _gps_pozitif(metin):
    deger = ondalik(metin)
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _gps_us(deger, ust_sinir):
    us = _gps_pozitif(deger)
    if us > ust_sinir:
        raise ValueError("us aralik disi")
    return us


def _gps_kanonik(metin):
    """Pozitif ondalık metnin en kısa yazımı: baştaki gereksiz sıfırlar, sondaki kesir sıfırları ve boş nokta atılır."""
    tam, _, kesir = metin.partition(".")
    tam = tam.lstrip("0") or "0"
    kesir = kesir.rstrip("0")
    return tam + "." + kesir if kesir else tam


def _gps_kuvvet(taban, us):
    """taban^us (taban > 0): us tam sayıysa kesin Fraction, değilse exp(us·ln taban) Decimal yaklaşığı."""
    if us == us.to_integral_value():
        return Fraction(taban) ** int(us)
    K = _GPS_BAGLAM
    return K.exp(K.multiply(us, K.ln(taban)))


def _gps_ara_deger(carpanlar, iki_izin):
    """carpanlar çarpımı ΔP*; ΔP* ≥ 2·izin_f ise None (yetmez), değilse 30 kesir basamağına half_even I (Decimal)."""
    if all(isinstance(c, Fraction) for c in carpanlar):
        kesin = Fraction(1)
        for c in carpanlar:
            kesin *= c
        if kesin >= iki_izin:
            return None
        olcekli = kesin * 10 ** _GPS_ARA_BASAMAK
        taban = olcekli.numerator // olcekli.denominator
        kalan = olcekli - taban
        if kalan > Fraction(1, 2) or (kalan == Fraction(1, 2) and taban % 2 == 1):
            taban += 1
        return Decimal(taban).scaleb(-_GPS_ARA_BASAMAK, context=_GPS_BAGLAM)
    K = _GPS_BAGLAM
    v = Decimal(1)
    for c in carpanlar:
        if isinstance(c, Fraction):
            c = K.divide(Decimal(c.numerator), Decimal(c.denominator))
        v = K.multiply(v, c)
    if Fraction(v) >= iki_izin:  # bağıl hata ~1e-200: v ≥ 2·izin_f iken ΔP* > izin_f + 5e-31 kesin
        return None
    return v.quantize(Decimal(1).scaleb(-_GPS_ARA_BASAMAK), rounding=ROUND_HALF_EVEN, context=K)


def perform(request):
    _gps_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _GPS_CIKTI_ADLARI:  # çıkış adları tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    adlar = [_gps_ad(request[alan]) for alan in ("flow_column", "length_column", "allowed_loss_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    q_yer, l_yer, i_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    k = _gps_pozitif(request["k"])
    a = _gps_us(request["a"], Decimal(10))
    b = _gps_us(request["b"], Decimal(10))
    capler = request["diameters"]
    if not isinstance(capler, list) or not 1 <= len(capler) <= 100:
        raise ValueError("diameters")
    cap_degerleri = [_gps_pozitif(metin) for metin in capler]
    if any(sonraki <= onceki for onceki, sonraki in zip(cap_degerleri, cap_degerleri[1:])):
        raise ValueError("diameters kesin artan degil")
    basamak = request["decimals"]

    izin_birim, formul_birim = request["allowed_loss_unit"], request["formula_unit"]
    if izin_birim == formul_birim:
        c = Fraction(1)
    elif formul_birim == "mbar":  # mbar → Pa
        c = Fraction(100)
    else:  # Pa → mbar
        c = Fraction(1, 100)

    # önce bütün satırların desen ve aralık denetimi, sonra hesap
    girdiler = [(_gps_pozitif(satir[q_yer]), _gps_pozitif(satir[l_yer]), _gps_pozitif(satir[i_yer]))
                for satir in satirlar]
    cap_kuvvetleri = [_gps_kuvvet(d, -b) for d in cap_degerleri]
    k_kesin = Fraction(k)

    yeni = []
    for satir, (q, uzunluk, izin) in zip(satirlar, girdiler):
        izin_f = Fraction(izin) / c
        iki_izin = 2 * izin_f
        ortak = [k_kesin, Fraction(uzunluk), _gps_kuvvet(q, a)]
        secilen = None
        for metin, d_kuvvet in zip(capler, cap_kuvvetleri):
            ara = _gps_ara_deger(ortak + [d_kuvvet], iki_izin)
            if ara is not None and Fraction(ara) <= izin_f:
                secilen = (metin, ara)
                break
        if secilen is None:
            yeni.append(satir + ["", ""])
            continue
        metin, ara = secilen
        kayip = ara.scaleb(_GPS_KAYDIR[c], context=_GPS_BAGLAM)  # I·c kesin (c = 1, 100 ya da 1/100)
        yeni.append(satir + [_gps_kanonik(metin), ondalik_yaz(yuvarla(kayip, basamak, "half_up"))])
    return {"table": {"columns": sutunlar + list(_GPS_CIKTI_ADLARI), "rows": yeni}}
