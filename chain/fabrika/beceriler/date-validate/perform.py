import re as _dtv_re

# Biçim → (tam desen, yıl, ay, gün dilimleri); rakamlar yalnız ASCII [0-9], ayraçlar birebir.
_DTV_BICIMLER = {
    "YYYY-MM-DD": (_dtv_re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}"), (0, 4), (5, 7), (8, 10)),
    "DD.MM.YYYY": (_dtv_re.compile(r"[0-9]{2}\.[0-9]{2}\.[0-9]{4}"), (6, 10), (3, 5), (0, 2)),
    "DD/MM/YYYY": (_dtv_re.compile(r"[0-9]{2}/[0-9]{2}/[0-9]{4}"), (6, 10), (3, 5), (0, 2)),
    "MM/DD/YYYY": (_dtv_re.compile(r"[0-9]{2}/[0-9]{2}/[0-9]{4}"), (6, 10), (0, 2), (3, 5)),
}
_DTV_TARIH_EN_COK = 100
_DTV_AY_GUNLERI = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def _dtv_istek_denetle(request):
    """Şemanın da denetlediği koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"date", "format"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["date"], str) or len(request["date"]) > _DTV_TARIH_EN_COK:
        raise ValueError("date")
    if not isinstance(request["format"], str) or request["format"] not in _DTV_BICIMLER:
        raise ValueError("format")


def _dtv_artik(yil):
    return yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)


def _dtv_ay_gunu(yil, ay):
    return 29 if ay == 2 and _dtv_artik(yil) else _DTV_AY_GUNLERI[ay - 1]


def _dtv_yilin_gunu(yil, ay, gun):
    return sum(_dtv_ay_gunu(yil, a) for a in range(1, ay)) + gun


def _dtv_hafta_gunu(yil, yilin_gunu):
    """Proleptik Gregoryen sıra: 0001-01-01 = 1 (pazartesi); ISO hafta günü 1 = pazartesi … 7 = pazar."""
    onceki = yil - 1
    sira = 365 * onceki + onceki // 4 - onceki // 100 + onceki // 400 + yilin_gunu
    return (sira - 1) % 7 + 1


def _dtv_gecersiz(neden):
    return {"valid": False, "reason": neden, "iso": None, "weekday": None, "day_of_year": None}


def perform(request):
    _dtv_istek_denetle(request)
    metin = request["date"]
    desen, y, m, d = _DTV_BICIMLER[request["format"]]
    if not desen.fullmatch(metin):
        return _dtv_gecersiz("format")
    yil, ay, gun = int(metin[y[0]:y[1]]), int(metin[m[0]:m[1]]), int(metin[d[0]:d[1]])
    if not 1 <= yil <= 9999:
        return _dtv_gecersiz("year")
    if not 1 <= ay <= 12:
        return _dtv_gecersiz("month")
    if not 1 <= gun <= _dtv_ay_gunu(yil, ay):
        return _dtv_gecersiz("day")
    yilin_gunu = _dtv_yilin_gunu(yil, ay, gun)
    return {"valid": True, "reason": "ok", "iso": f"{yil:04d}-{ay:02d}-{gun:02d}",
            "weekday": _dtv_hafta_gunu(yil, yilin_gunu), "day_of_year": yilin_gunu}
