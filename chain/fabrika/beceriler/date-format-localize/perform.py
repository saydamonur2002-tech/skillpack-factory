import re as _dfl_re

_DFL_DESEN = _dfl_re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")

_DFL_AYLAR = {
    "tr": ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım",
           "Aralık"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"],
    "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober",
           "November", "Dezember"],
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
           "novembre", "décembre"],
}
_DFL_KISA_AYLAR = {
    "tr": ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
}
# Haftanın günleri, pazartesiden başlayarak.
_DFL_GUNLER = {
    "tr": ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"],
    "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "de": ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"],
    "fr": ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"],
}


def _dfl_artik(yil):
    return yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)


def _dfl_ay_gunu(yil, ay):
    if ay == 2:
        return 29 if _dfl_artik(yil) else 28
    return 30 if ay in (4, 6, 9, 11) else 31


def _dfl_hafta_gunu(yil, ay, gun):
    """Proleptik Gregoryen; 0 pazartesi … 6 pazar. 1970-01-01 perşembe (3)."""
    y = yil - 1 if ay <= 2 else yil
    devir = y // 400
    yod = y - devir * 400
    gy = (153 * (ay + (-3 if ay > 2 else 9)) + 2) // 5 + gun - 1
    gd = yod * 365 + yod // 4 - yod // 100 + gy
    gunler = devir * 146097 + gd - 719468
    return (gunler + 3) % 7


def _dfl_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"date", "language", "style"}:
        raise ValueError("istek alanlari")
    tarih, dil, bicem = request["date"], request["language"], request["style"]
    if not isinstance(tarih, str):
        raise ValueError("date metin degil")
    m = _DFL_DESEN.fullmatch(tarih)
    if not m:
        raise ValueError("gecersiz date")
    yil, ay, gun = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if not 1 <= yil <= 9999 or not 1 <= ay <= 12 or not 1 <= gun <= _dfl_ay_gunu(yil, ay):
        raise ValueError("gecersiz date")
    if not isinstance(dil, str) or dil not in ("tr", "en", "de", "fr"):
        raise ValueError("gecersiz language")
    if not isinstance(bicem, str) or bicem not in ("long", "medium", "short"):
        raise ValueError("gecersiz style")
    return yil, ay, gun, dil, bicem


def perform(request):
    yil, ay, gun, dil, bicem = _dfl_istek_denetle(request)
    g, gg = str(gun), "%02d" % gun
    a, aa = str(ay), "%02d" % ay
    yyyy, yy = "%04d" % yil, "%02d" % (yil % 100)
    if bicem == "long":
        ad, hg = _DFL_AYLAR[dil][ay - 1], _DFL_GUNLER[dil][_dfl_hafta_gunu(yil, ay, gun)]
        metin = {"tr": f"{g} {ad} {yyyy} {hg}", "en": f"{hg}, {ad} {g}, {yyyy}",
                 "de": f"{hg}, {g}. {ad} {yyyy}", "fr": f"{hg} {g} {ad} {yyyy}"}[dil]
    elif bicem == "medium":
        if dil == "de":
            metin = f"{gg}.{aa}.{yyyy}"
        else:
            ky = _DFL_KISA_AYLAR[dil][ay - 1]
            metin = {"tr": f"{g} {ky} {yyyy}", "en": f"{ky} {g}, {yyyy}", "fr": f"{g} {ky} {yyyy}"}[dil]
    else:
        metin = {"tr": f"{gg}.{aa}.{yyyy}", "en": f"{a}/{g}/{yyyy}", "de": f"{gg}.{aa}.{yy}",
                 "fr": f"{gg}/{aa}/{yyyy}"}[dil]
    return {"text": metin}
