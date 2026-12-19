import re as _re_egfr

_EGFR_YAS_DESENI = _re_egfr.compile(r"[0-9]{1,3}")
_EGFR_ALANLAR = frozenset(("table", "creatinine_column", "age_column", "sex_column", "female_label",
                           "male_label", "output_column", "decimals"))
_EGFR_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                       traps=[InvalidOperation, DivisionByZero, Overflow])
# cinsiyet → (κ, α, cinsiyet çarpanı ya da None)
_EGFR_KADIN = (Decimal("0.7"), Decimal("-0.241"), Decimal("1.012"))
_EGFR_ERKEK = (Decimal("0.9"), Decimal("-0.302"), None)
_EGFR_US_B = Decimal("-1.200")
_EGFR_YAS_TABANI = Decimal("0.9938")
_EGFR_KATSAYI = Decimal("142")
_EGFR_BIR = Decimal(1)


def _egfr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != _EGFR_ALANLAR:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _egfr_metin(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("bos ya da metin olmayan deger")
    return deger


def _egfr_kreatinin(metin):
    deger = ondalik(metin)
    if deger <= 0:
        raise ValueError("kreatinin pozitif degil")
    return deger


def _egfr_yas(metin):
    if not isinstance(metin, str) or not _EGFR_YAS_DESENI.fullmatch(metin):
        raise ValueError("yas tam sayi degil")
    yas = int(metin)
    if not 18 <= yas <= 120:
        raise ValueError("yas aralik disi")
    return Decimal(yas)


def _egfr_hesap(scr, yas, katsayilar):
    C = _EGFR_BAGLAM
    kappa, alfa, carpan = katsayilar
    r = C.divide(scr, kappa)
    a = r if r < _EGFR_BIR else _EGFR_BIR
    b = r if r > _EGFR_BIR else _EGFR_BIR
    p1 = C.exp(C.multiply(alfa, C.ln(a)))
    p2 = C.exp(C.multiply(_EGFR_US_B, C.ln(b)))
    p3 = C.exp(C.multiply(yas, C.ln(_EGFR_YAS_TABANI)))
    e = C.multiply(C.multiply(C.multiply(_EGFR_KATSAYI, p1), p2), p3)
    if carpan is not None:
        e = C.multiply(e, carpan)
    return e


def perform(request):
    _egfr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    scr_adi = _egfr_metin(request["creatinine_column"])
    yas_adi = _egfr_metin(request["age_column"])
    cins_adi = _egfr_metin(request["sex_column"])
    if len({scr_adi, yas_adi, cins_adi}) != 3:
        raise ValueError("girdi sutunlari ayni")
    scr_yer = sutun_yeri(sutunlar, scr_adi)
    yas_yer = sutun_yeri(sutunlar, yas_adi)
    cins_yer = sutun_yeri(sutunlar, cins_adi)
    cikti_adi = _egfr_metin(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    kadin, erkek = _egfr_metin(request["female_label"]), _egfr_metin(request["male_label"])
    if kadin == erkek:
        raise ValueError("etiketler ayni")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 4:
        raise ValueError("gecersiz decimals")
    yeni = []
    for satir in satirlar:
        scr = _egfr_kreatinin(satir[scr_yer])
        yas = _egfr_yas(satir[yas_yer])
        cins = satir[cins_yer]
        if cins == kadin:
            katsayilar = _EGFR_KADIN
        elif cins == erkek:
            katsayilar = _EGFR_ERKEK
        else:
            raise ValueError("bilinmeyen cinsiyet")
        yeni.append(satir + [ondalik_yaz(yuvarla(_egfr_hesap(scr, yas, katsayilar), basamak, "half_up"))])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
