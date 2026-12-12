from fractions import Fraction as _BLR_Kesir


def _blr_istek_denetle(request, alanlar):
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


def _blr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _blr_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": ondalık metin} → ("constant", Fraction)."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _blr_ad(deger["column"])
    if "constant" in deger:
        return "constant", _BLR_Kesir(ondalik(deger["constant"]))
    raise ValueError("bilinmeyen kaynak alani")


def _blr_yaz(birim, basamak):
    """Negatif olmayan tam sayı birim (10^-basamak) → tam `basamak` kesir basamaklı metin."""
    if basamak == 0:
        return str(birim)
    olcek = 10 ** basamak
    return f"{birim // olcek}.{birim % olcek:0{basamak}d}"


def perform(request):
    _blr_istek_denetle(request, ("table", "property_a", "property_b", "target", "fraction_a_column",
                                 "fraction_b_column", "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    kaynaklar = [_blr_kaynak(request[alan]) for alan in ("property_a", "property_b", "target")]
    sutun_adlari = [deger for tur, deger in kaynaklar if tur == "column"]
    if len(set(sutun_adlari)) != len(sutun_adlari):
        raise ValueError("kaynak sutunlari ayni")
    oran_a_adi = _blr_ad(request["fraction_a_column"])
    oran_b_adi = _blr_ad(request["fraction_b_column"])
    if oran_a_adi == oran_b_adi:
        raise ValueError("cikti adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    yeni_sutun(sutunlar, oran_a_adi)
    yeni_sutun(sutunlar, oran_b_adi)
    yerler = [sutun_yeri(sutunlar, deger) if tur == "column" else None for tur, deger in kaynaklar]

    def denetle(pa, pb, t):
        if pa == pb:
            raise ValueError("P_A = P_B")
        if not min(pa, pb) <= t <= max(pa, pb):
            raise ValueError("hedef aralik disi")

    (tur_a, sabit_a), (tur_b, sabit_b), (tur_t, sabit_t) = kaynaklar
    if tur_a == "constant" and tur_b == "constant":  # satır olmasa da
        if sabit_a == sabit_b:
            raise ValueError("P_A = P_B")
        if tur_t == "constant":
            denetle(sabit_a, sabit_b, sabit_t)

    olcek = 10 ** basamak
    yeni = []
    for satir in satirlar:
        pa, pb, t = (_BLR_Kesir(ondalik(satir[yer])) if yer is not None else deger
                     for yer, (_, deger) in zip(yerler, kaynaklar))
        denetle(pa, pb, t)
        x_a = (t - pb) / (pa - pb)
        birim_a = (x_a * olcek + _BLR_Kesir(1, 2)).__floor__()  # half_up; x_a ≥ 0
        yeni.append(satir + [_blr_yaz(birim_a, basamak), _blr_yaz(olcek - birim_a, basamak)])
    return {"table": {"columns": sutunlar + [oran_a_adi, oran_b_adi], "rows": yeni}}
