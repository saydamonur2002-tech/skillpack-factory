_VS_ALANLAR = ("table", "velocity_column", "ab_column", "bc_column", "cd_column", "output_column")


def _vs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_VS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _vs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _vs_bolge(hiz, b1, b2, b3):
    """Sınır değer altındaki bölgeye aittir: A ≤ b1 < B ≤ b2 < C ≤ b3 < D."""
    if hiz <= b1:
        return "A"
    if hiz <= b2:
        return "B"
    if hiz <= b3:
        return "C"
    return "D"


def perform(request):
    _vs_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_vs_ad(request[alan]) for alan in _VS_ALANLAR[1:]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    v_yer, ab_yer, bc_yer, cd_yer = (sutun_yeri(sutunlar, ad) for ad in adlar[:4])
    cikti_adi = adlar[4]
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        hiz = ondalik(satir[v_yer])
        b1, b2, b3 = ondalik(satir[ab_yer]), ondalik(satir[bc_yer]), ondalik(satir[cd_yer])
        if hiz < 0:
            raise ValueError("negatif hiz")
        if not 0 < b1 < b2 < b3:
            raise ValueError("sinirlar kesin artan degil")
        yeni.append(satir + [_vs_bolge(hiz, b1, b2, b3)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
