import re as _re_fm

_FM_PUAN_DESENI = _re_fm.compile(r"10|[1-9]")


def _istek_denetle(request, alanlar):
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


def _ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _fm_puan(metin):
    """1–10 tam sayı puanı; `07`, `7.0`, `+7`, boş hücre vb. geçersiz."""
    if not isinstance(metin, str) or not _FM_PUAN_DESENI.fullmatch(metin):
        raise ValueError("puan 1-10 tam sayi degil")
    return int(metin)


def perform(request):
    _istek_denetle(request, ("table", "severity_column", "occurrence_column", "detection_column", "output_column"))
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_ad(request[a]) for a in ("severity_column", "occurrence_column", "detection_column")]
    if len(set(adlar)) != 3:
        raise ValueError("puan sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    cikti_adi = _ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        rpn = 1
        for yer in yerler:
            rpn *= _fm_puan(satir[yer])
        yeni.append(satir + [str(rpn)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
