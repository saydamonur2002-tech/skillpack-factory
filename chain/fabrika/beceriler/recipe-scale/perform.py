from fractions import Fraction as _RS_Kesir


def _rs_istek_denetle(request, alanlar):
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


def _rs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rs_kisa_yaz(deger):
    """Kesin değer (≥ 0) → 8 kesir basamağına tam yarıda sıfırdan uzağa; en kısa biçim, 32 tam basamak sınırı."""
    olcek = 10 ** 8
    birim = (deger * olcek + _RS_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam)
    kesir_metni = f"{kesir:08d}".rstrip("0")
    if kesir_metni:
        metin += "." + kesir_metni
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _rs_istek_denetle(request, ("table", "quantity_column", "base_batch", "target_batch", "output_column"))
    taban = _RS_Kesir(ondalik(request["base_batch"]))
    hedef = _RS_Kesir(ondalik(request["target_batch"]))
    if taban <= 0 or hedef <= 0:
        raise ValueError("parti buyuklugu pozitif degil")
    katsayi = hedef / taban
    sutunlar, satirlar = tablo_ac(request["table"])
    m_yer = sutun_yeri(sutunlar, _rs_ad(request["quantity_column"]))
    cikti_adi = _rs_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        miktar = _RS_Kesir(ondalik(satir[m_yer]))
        if miktar < 0:
            raise ValueError("negatif miktar")
        yeni.append(satir + [_rs_kisa_yaz(miktar * katsayi)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
