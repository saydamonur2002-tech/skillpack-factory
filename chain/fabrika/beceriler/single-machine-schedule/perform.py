from fractions import Fraction as _SMS_Kesir

_SMS_SABIT_ADLAR = ("start_time", "completion_time", "lateness", "tardiness")


def _sms_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    zorunlu = {"table", "processing_column", "due_column"}
    if not isinstance(request, dict) or not zorunlu <= set(request) <= zorunlu | {"start"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sms_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sms_yaz(deger):
    """Kesin değer → en kısa ondalık metin (sondaki kesir sıfırları ve boş nokta atılır, -0 yok)."""
    olcekli = deger * 10 ** 8
    if olcekli.denominator != 1:
        raise ValueError("8 kesir basamagini asiyor")
    birim = int(olcekli)
    isaret = "-" if birim < 0 else ""
    tam, kesir = divmod(abs(birim), 10 ** 8)
    kesir_metni = f"{kesir:08d}".rstrip("0")
    metin = isaret + str(tam) + ("." + kesir_metni if kesir_metni else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _sms_istek_denetle(request)
    baslangic = _SMS_Kesir(ondalik(request["start"])) if "start" in request else _SMS_Kesir(0)
    if baslangic < 0:
        raise ValueError("start negatif")
    sutunlar, satirlar = tablo_ac(request["table"])
    islem_adi, teslim_adi = _sms_ad(request["processing_column"]), _sms_ad(request["due_column"])
    if islem_adi == teslim_adi:
        raise ValueError("sutun adlari ayni")
    p_yer = sutun_yeri(sutunlar, islem_adi)
    d_yer = sutun_yeri(sutunlar, teslim_adi)
    for sabit in _SMS_SABIT_ADLAR:
        yeni_sutun(sutunlar, sabit)

    zaman = baslangic
    yeni = []
    for satir in satirlar:
        islem, teslim = _SMS_Kesir(ondalik(satir[p_yer])), _SMS_Kesir(ondalik(satir[d_yer]))
        if islem < 0 or teslim < 0:
            raise ValueError("negatif sure")
        bas, zaman = zaman, zaman + islem
        gecikme = zaman - teslim
        yeni.append(satir + [_sms_yaz(bas), _sms_yaz(zaman), _sms_yaz(gecikme), _sms_yaz(max(_SMS_Kesir(0), gecikme))])
    return {"table": {"columns": sutunlar + list(_SMS_SABIT_ADLAR), "rows": yeni}}
