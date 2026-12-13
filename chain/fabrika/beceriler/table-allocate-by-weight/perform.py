from fractions import Fraction as _TAW_Fraction


def _taw_istek_denetle(request, alanlar):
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


def _taw_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _taw_yaz(birim, basamak):
    """Birim sayısı (tam sayı ≥ 0) → tam `basamak` kesir basamaklı metin; baştaki sıfır ve -0 yazılmaz."""
    if birim < 0:
        raise ValueError("negatif pay")
    if basamak == 0:
        metin = str(birim)
    else:
        olcek = 10 ** basamak
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _taw_istek_denetle(request, ("table", "weight_column", "amount", "decimals", "output_column"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    tutar = _TAW_Fraction(ondalik(request["amount"]))  # metin değilse ValueError
    if tutar < 0:
        raise ValueError("negatif tutar")
    birim_toplam = tutar * 10 ** basamak
    if birim_toplam.denominator != 1:
        raise ValueError("tutar decimals birimine uymuyor")
    birim_toplam = birim_toplam.numerator
    sutunlar, satirlar = tablo_ac(request["table"])
    a_yer = sutun_yeri(sutunlar, _taw_ad(request["weight_column"]))
    cikis = _taw_ad(request["output_column"])
    yeni_sutun(sutunlar, cikis)
    if not satirlar:
        raise ValueError("satirsiz tablo")

    agirliklar = []
    for satir in satirlar:
        agirlik = _TAW_Fraction(ondalik(satir[a_yer]))
        if agirlik < 0:
            raise ValueError("negatif agirlik")
        agirliklar.append(agirlik)
    toplam = sum(agirliklar, _TAW_Fraction(0))
    if toplam <= 0:
        raise ValueError("toplam agirlik sifir")

    tabanlar, kalanlar = [], []
    for agirlik in agirliklar:
        kota = birim_toplam * agirlik / toplam
        taban = kota.numerator // kota.denominator
        tabanlar.append(taban)
        kalanlar.append(kota - taban)
    artan = birim_toplam - sum(tabanlar)
    if not 0 <= artan < len(satirlar):
        raise ValueError("artan birim aralik disi")  # matematiksel olarak olmaz; güvence
    sira = sorted(range(len(satirlar)), key=lambda i: (-kalanlar[i], i))  # azalan kalan, eşitte tablo sırası
    for i in sira[:artan]:
        tabanlar[i] += 1

    yeni = [satir + [_taw_yaz(tabanlar[i], basamak)] for i, satir in enumerate(satirlar)]
    return {"table": {"columns": sutunlar + [cikis], "rows": yeni}}
