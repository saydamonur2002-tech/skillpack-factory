import re as _re_gs

_GS_RAKAM_DESENI = _re_gs.compile(r"[0-9]+")
_GS_UZUNLUK = {"compute": (7, 11, 12, 13, 17), "verify": (8, 12, 13, 14, 18)}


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


def _gs_hane(veri):
    """Mod-10: en sağdaki veri hanesinden sola ağırlıklar 3, 1, 3, 1, …"""
    toplam = sum(int(h) * (3 if i % 2 == 0 else 1) for i, h in enumerate(reversed(veri)))
    return str((10 - toplam % 10) % 10)


def perform(request):
    _istek_denetle(request, ("table", "code_column", "mode", "output_column"))
    kip = request["mode"]
    if not isinstance(kip, str) or kip not in _GS_UZUNLUK:
        raise ValueError("bilinmeyen kip")
    sutunlar, satirlar = tablo_ac(request["table"])
    k_yer = sutun_yeri(sutunlar, _ad(request["code_column"]))
    cikti_adi = _ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        kod = satir[k_yer]
        if not _GS_RAKAM_DESENI.fullmatch(kod) or len(kod) not in _GS_UZUNLUK[kip]:
            raise ValueError("gecersiz kod")
        if kip == "compute":
            sonuc = kod + _gs_hane(kod)
        else:
            sonuc = "valid" if _gs_hane(kod[:-1]) == kod[-1] else "invalid"
        yeni.append(satir + [sonuc])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
