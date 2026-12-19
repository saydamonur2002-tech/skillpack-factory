from fractions import Fraction as _pchg_Fraction


def _pchg_istek_denetle(request, alanlar):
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


def _pchg_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("gecersiz sutun adi")
    return deger


def _pchg_yaz(deger, basamak, kural):
    """Kesin kesri tam sayı aritmetiğiyle tek adımda yuvarlar; yazımı ve 32 basamak sınırını ondalik_yaz denetler."""
    olcek = 10 ** basamak
    bolum, kalan = divmod(abs(deger.numerator) * olcek, deger.denominator)
    iki_kalan = 2 * kalan
    if iki_kalan > deger.denominator or (iki_kalan == deger.denominator and (kural == "half_up" or bolum % 2 == 1)):
        bolum += 1
    isaret = "-" if deger.numerator < 0 and bolum != 0 else ""
    return ondalik_yaz(Decimal(f"{isaret}{bolum}E-{basamak}"))


def perform(request):
    _pchg_istek_denetle(request, ("table", "old_column", "new_column", "result_column", "decimals", "rounding"))
    basamak, kural = request["decimals"], request["rounding"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    if not isinstance(kural, str) or kural not in KURALLAR:
        raise ValueError("gecersiz yuvarlama")
    eski_adi, yeni_adi = _pchg_ad(request["old_column"]), _pchg_ad(request["new_column"])
    sonuc_adi = _pchg_ad(request["result_column"])
    sutunlar, satirlar = tablo_ac(request["table"])
    eski_yer, yeni_yer = sutun_yeri(sutunlar, eski_adi), sutun_yeri(sutunlar, yeni_adi)
    yeni_sutun(sutunlar, sonuc_adi)
    yeni = []
    for satir in satirlar:
        eski = _pchg_Fraction(ondalik(satir[eski_yer]))
        son = _pchg_Fraction(ondalik(satir[yeni_yer]))
        if eski == 0:
            hucre = ""
        else:
            hucre = _pchg_yaz((son - eski) * 100 / abs(eski), basamak, kural)
        yeni.append(satir + [hucre])
    return {"table": {"columns": sutunlar + [sonuc_adi], "rows": yeni}}
