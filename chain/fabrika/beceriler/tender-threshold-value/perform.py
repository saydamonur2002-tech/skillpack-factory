from fractions import Fraction

_TT_ALANLAR = ("table", "bid_column", "estimated_cost", "lower_ratio", "upper_ratio", "n_coefficient",
               "k_rule", "decimals", "threshold_column", "flag_column", "low_label", "other_label")
_TT_K_ALANLAR = ("c_lower", "c_upper", "p", "q", "r")


def _tt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TT_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    k_kural = request["k_rule"]
    if not isinstance(k_kural, dict) or set(k_kural) != set(_TT_K_ALANLAR):
        raise ValueError("k_rule alanlari")


def _tt_ad(deger):
    """İstekteki ad ya da etiket: metin, boş değil, yalnız boşluk değil; birebir kullanılır."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("ad ya da etiket")
    return deger


def _tt_kesir(metin):
    """Ondalık metin (ortak desen) → kesin Fraction."""
    return Fraction(ondalik(metin))


def _tt_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up)."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("tam kisim 32 basamagi asiyor")
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else f"{tam}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _tt_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    t_yer = sutun_yeri(sutunlar, _tt_ad(request["bid_column"]))
    sd_adi, isaret_adi = _tt_ad(request["threshold_column"]), _tt_ad(request["flag_column"])
    yeni_sutun(sutunlar, sd_adi)
    yeni_sutun(sutunlar, isaret_adi)
    if sd_adi == isaret_adi:
        raise ValueError("cikti adlari ayni")
    alt_etiket, ust_etiket = _tt_ad(request["low_label"]), _tt_ad(request["other_label"])
    if alt_etiket == ust_etiket:
        raise ValueError("etiketler ayni")

    ym = _tt_kesir(request["estimated_cost"])
    a = _tt_kesir(request["lower_ratio"])
    b = _tt_kesir(request["upper_ratio"])
    n_kat = _tt_kesir(request["n_coefficient"])
    k_kural = request["k_rule"]
    c1, c2 = _tt_kesir(k_kural["c_lower"]), _tt_kesir(k_kural["c_upper"])
    p, q, r = _tt_kesir(k_kural["p"]), _tt_kesir(k_kural["q"]), _tt_kesir(k_kural["r"])
    if ym <= 0 or a <= 0 or b <= a or n_kat <= 0 or c1 <= 0 or c2 <= c1 or p < 0 or q < 0 or r < 0:
        raise ValueError("katsayi kurali")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")

    teklifler = []
    for satir in satirlar:
        t = _tt_kesir(satir[t_yer])
        if t <= 0:
            raise ValueError("teklif pozitif degil")
        teklifler.append(t)

    # 1-2. Geçerli teklifler (iki sınır dahil), n ≥ 2.
    alt_sinir, ust_sinir = a * ym, b * ym
    gecerli = [t for t in teklifler if alt_sinir <= t <= ust_sinir]
    n = len(gecerli)
    if n < 2:
        raise ValueError("gecerli teklif sayisi 2'den az")
    # 3. Tort1, S; V = S / (n - 1). σ hiç hesaplanmaz.
    tort1 = sum(gecerli, Fraction(0)) / n
    farklar_kare = [(t - tort1) ** 2 for t in gecerli]
    s = sum(farklar_kare, Fraction(0))
    # 4. σ kümesi: (n - 1) × d² ≤ S (sınır dahil); n ≥ 2 iken boş olamaz.
    kume = [t for t, d2 in zip(gecerli, farklar_kare) if (n - 1) * d2 <= s]
    if not kume:
        raise ValueError("sigma kumesi bos")
    tort2 = sum(kume, Fraction(0)) / len(kume)
    # 5-6. C ve K (üç parça; C = c1 ve C = c2 orta formüle girer).
    c = tort2 / ym
    if c < c1:
        k = c
    elif c <= c2:
        k = (p * c - c * c - q) / (c + r)
    else:
        k = Fraction(1)
    if k <= 0:
        raise ValueError("K pozitif degil")
    # 7. SD = K × Tort2 / (C × N) (= K × YM / N), kesin.
    sd = k * tort2 / (c * n_kat)
    sd_metin = _tt_yaz(sd, basamak)

    yeni = [satir + [sd_metin, alt_etiket if t < sd else ust_etiket] for satir, t in zip(satirlar, teklifler)]
    return {"table": {"columns": sutunlar + [sd_adi, isaret_adi], "rows": yeni}}
