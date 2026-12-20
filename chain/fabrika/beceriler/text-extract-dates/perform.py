import re as _ted_re

_TED_RAKAM = "0123456789"
_TED_YIL = r"([1-9][0-9]{3})"
_TED_AYLAR = {}
for _ted_sira, _ted_ad in enumerate(("Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos",
                                     "Eylül", "Ekim", "Kasım", "Aralık"), start=1):
    _TED_AYLAR[_ted_ad] = _ted_sira
for _ted_sira, _ted_ad in enumerate(("ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos",
                                     "eylül", "ekim", "kasım", "aralık"), start=1):
    _TED_AYLAR[_ted_ad] = _ted_sira
_TED_AY_DESENI = "|".join(sorted((_ted_re.escape(a) for a in _TED_AYLAR), key=len, reverse=True))

# Yazımlar 1, 2, 3, 4 sırasıyla; her biri (desen, (yıl, ay, gün) grup sırası, ay adlı mı).
_TED_YAZIMLAR = (
    (_ted_re.compile(_TED_YIL + r"-([0-9]{2})-([0-9]{2})"), (1, 2, 3), False),
    (_ted_re.compile(r"([0-9]{1,2})\.([0-9]{1,2})\." + _TED_YIL), (3, 2, 1), False),
    (_ted_re.compile(r"([0-9]{1,2})/([0-9]{1,2})/" + _TED_YIL), (3, 2, 1), False),
    (_ted_re.compile(r"([0-9]{1,2}) (" + _TED_AY_DESENI + r") " + _TED_YIL), (3, 2, 1), True),
)


def _ted_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"text"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")


def _ted_artik_yil(yil):
    return yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)


def _ted_gecerli(yil, ay, gun):
    if ay < 1 or ay > 12 or gun < 1:
        return False
    gunler = (31, 29 if _ted_artik_yil(yil) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    return gun <= gunler[ay - 1]


def _ted_dene(metin, i):
    """i konumunda yazımları sırayla dener; biçime uyan ve takvimde geçerli ilk eşleşme ya da None."""
    if i > 0 and metin[i - 1] in _TED_RAKAM:
        return None
    for desen, (y, a, g), adli in _TED_YAZIMLAR:
        e = desen.match(metin, i)
        if e is None:
            continue
        son = e.end()
        if son < len(metin) and metin[son] in _TED_RAKAM:
            continue
        yil, gun = int(e.group(y)), int(e.group(g))
        ay = _TED_AYLAR[e.group(a)] if adli else int(e.group(a))
        if not _ted_gecerli(yil, ay, gun):
            continue
        return e.group(0), "%04d-%02d-%02d" % (yil, ay, gun), son
    return None


def perform(request):
    _ted_istek_denetle(request)
    metin = request["text"]
    satirlar = []
    i = 0
    while i < len(metin):
        bulgu = _ted_dene(metin, i)
        if bulgu is None:
            i += 1
            continue
        yazi, tarih, son = bulgu
        satirlar.append([yazi, tarih, str(i)])
        i = son
    return {"table": {"columns": ["text", "date", "start"], "rows": satirlar}}
