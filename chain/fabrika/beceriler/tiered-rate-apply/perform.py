from fractions import Fraction as _TrKesir

_TR_ALANLAR = ("table", "quantity_column", "tiers", "output_column", "decimals")


def _tr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tr_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("decimals")
    return deger


def _tr_kademeler(tiers):
    """[(üst sınır Fraction | None, fiyat Fraction), ...]; birikimli sınırlar kesin artan, son öğe sınırsız."""
    if not isinstance(tiers, list) or not tiers:
        raise ValueError("tiers bos ya da dizi degil")
    kademeler, onceki = [], _TrKesir(0)
    for sira, oge in enumerate(tiers):
        if not isinstance(oge, dict) or set(oge) != {"up_to", "price"}:
            raise ValueError("kademe alanlari")
        fiyat = _TrKesir(ondalik(oge["price"]))
        if fiyat < 0:
            raise ValueError("eksi fiyat")
        son = sira == len(tiers) - 1
        if son:
            if oge["up_to"] is not None:
                raise ValueError("son kademe sinirsiz degil")
            kademeler.append((None, fiyat))
            continue
        if oge["up_to"] is None:
            raise ValueError("ara kademe sinirsiz")
        sinir = _TrKesir(ondalik(oge["up_to"]))
        if sinir <= onceki:  # ilk sınır için > 0, sonrakiler için kesin artan
            raise ValueError("sinirlar kesin artan degil")
        kademeler.append((sinir, fiyat))
        onceki = sinir
    return kademeler


def _tr_tutar(miktar, kademeler):
    """Σ max(0, min(q, b_i) − b_(i−1)) × p_i, kesin."""
    toplam, alt = _TrKesir(0), _TrKesir(0)
    for ust, fiyat in kademeler:
        tepe = miktar if ust is None else min(miktar, ust)
        if tepe > alt:
            toplam += (tepe - alt) * fiyat
        if ust is None or miktar <= ust:
            break
        alt = ust
    return toplam


def _tr_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım < 10^32."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _TrKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("32 tam basamak asildi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def perform(request):
    _tr_istek_denetle(request)
    basamak = _tr_basamak(request["decimals"])
    kademeler = _tr_kademeler(request["tiers"])
    sutunlar, satirlar = tablo_ac(request["table"])
    q_yer = sutun_yeri(sutunlar, _tr_ad(request["quantity_column"]))
    cikti_adi = _tr_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        miktar = _TrKesir(ondalik(satir[q_yer]))
        if miktar < 0:
            raise ValueError("eksi miktar")
        yeni.append(satir + [_tr_yaz(_tr_tutar(miktar, kademeler), basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
