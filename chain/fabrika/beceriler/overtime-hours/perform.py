_OTH_ALANLAR = ("table", "hours_column", "weekly_limit")
_OTH_SABIT_ADLAR = ("normal_hours", "overtime_hours")


def _oth_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_OTH_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _oth_kisa(deger):
    """Kesin Decimal → en kısa biçim: sondaki kesir sıfırları, baştaki sıfırlar ve -0 yazılmaz."""
    return ondalik_yaz(deger.normalize(context=BAGLAM))


def perform(request):
    _oth_istek_denetle(request)
    sinir = ondalik(request["weekly_limit"])
    if sinir <= 0:
        raise ValueError("sinir pozitif degil")
    sutunlar, satirlar = tablo_ac(request["table"])
    h_adi = request["hours_column"]
    if not isinstance(h_adi, str) or not h_adi:
        raise ValueError("sutun adi")
    h_yer = sutun_yeri(sutunlar, h_adi)
    for ad in _OTH_SABIT_ADLAR:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        saat = ondalik(satir[h_yer])
        if saat < 0:
            raise ValueError("negatif saat")
        if saat > sinir:
            normal, fazla = sinir, BAGLAM.subtract(saat, sinir)
        else:
            normal, fazla = saat, Decimal(0)
        yeni.append(satir + [_oth_kisa(normal), _oth_kisa(fazla)])
    return {"table": {"columns": sutunlar + list(_OTH_SABIT_ADLAR), "rows": yeni}}
