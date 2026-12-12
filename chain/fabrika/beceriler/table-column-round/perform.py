def _tcr_istek_denetle(request, alanlar):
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


def perform(request):
    _tcr_istek_denetle(request, ("table", "columns", "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    secilen = request["columns"]
    if not isinstance(secilen, list) or not secilen or not all(isinstance(ad, str) and ad for ad in secilen):
        raise ValueError("gecersiz sutun listesi")
    if len(set(secilen)) != len(secilen):
        raise ValueError("yinelenen sutun")
    sutunlar, satirlar = tablo_ac(request["table"])
    yerler = sorted(sutun_yeri(sutunlar, ad) for ad in secilen)
    yeni = []
    for satir in satirlar:
        satir = list(satir)
        for yer in yerler:
            satir[yer] = ondalik_yaz(yuvarla(ondalik(satir[yer]), basamak, "half_up"))
        yeni.append(satir)
    return {"table": {"columns": sutunlar, "rows": yeni}}
