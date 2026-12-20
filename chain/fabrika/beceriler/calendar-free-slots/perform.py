import re as _cfs_re

_CFS_SAAT_DESENI = _cfs_re.compile(r"[0-9]{2}:[0-9]{2}")
_CFS_ALANLAR = ("day_start", "day_end", "busy", "min_minutes")
_CFS_EN_COK_DOLU = 500


def _cfs_dakika(metin):
    """HH:MM → günün dakikası; 00:00–23:59 ve gün sonu olarak 24:00 (1440)."""
    if not isinstance(metin, str) or not _CFS_SAAT_DESENI.fullmatch(metin):
        raise ValueError("saat degil")
    if metin == "24:00":
        return 1440
    saat, dakika = int(metin[0:2]), int(metin[3:5])
    if saat > 23 or dakika > 59:
        raise ValueError("saat ya da dakika disi")
    return saat * 60 + dakika


def _cfs_yaz(dakika):
    return f"{dakika // 60:02d}:{dakika % 60:02d}"


def _cfs_istek_denetle(request):
    """Şemanın da denetlediği biçim ve alanlar arası koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CFS_ALANLAR):
        raise ValueError("istek alanlari")
    bas = _cfs_dakika(request["day_start"])
    son = _cfs_dakika(request["day_end"])
    if not bas < son:
        raise ValueError("gun araligi")
    en_az = request["min_minutes"]
    if isinstance(en_az, bool) or not isinstance(en_az, int) or not 1 <= en_az <= 1440:
        raise ValueError("min_minutes")
    dolular = request["busy"]
    if not isinstance(dolular, list) or len(dolular) > _CFS_EN_COK_DOLU:
        raise ValueError("busy")
    araliklar = []
    for aralik in dolular:
        if not isinstance(aralik, dict) or set(aralik) != {"start", "end"}:
            raise ValueError("dolu aralik alanlari")
        a, b = _cfs_dakika(aralik["start"]), _cfs_dakika(aralik["end"])
        if not a < b:
            raise ValueError("dolu aralik")
        araliklar.append((a, b))
    return bas, son, araliklar, en_az


def perform(request):
    bas, son, araliklar, en_az = _cfs_istek_denetle(request)
    # Çalışma aralığına kırp; dışarıda kalanları at; yarı açık [a, b) aralıkları birleştir.
    kirpik = sorted((max(a, bas), min(b, son)) for a, b in araliklar if max(a, bas) < min(b, son))
    birlesik = []
    for a, b in kirpik:
        if birlesik and a <= birlesik[-1][1]:
            if b > birlesik[-1][1]:
                birlesik[-1][1] = b
        else:
            birlesik.append([a, b])
    bosluklar = []
    imlec = bas
    for a, b in birlesik:
        if a > imlec:
            bosluklar.append((imlec, a))
        imlec = max(imlec, b)
    if son > imlec:
        bosluklar.append((imlec, son))
    return {"slots": [{"start": _cfs_yaz(a), "end": _cfs_yaz(b), "minutes": b - a}
                      for a, b in bosluklar if b - a >= en_az]}
