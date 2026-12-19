import re as _ntw_re

_NTW_DESEN = _ntw_re.compile(r"0|-?[1-9][0-9]{0,20}")

_NTW_TR_BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
_NTW_TR_ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
_NTW_TR_OLCEKLER = ["", "bin", "milyon", "milyar", "trilyon", "katrilyon", "kentilyon"]

_NTW_EN_BIRLER = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
_NTW_EN_ONLU = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
                "eighteen", "nineteen"]
_NTW_EN_ONLAR = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_NTW_EN_OLCEKLER = ["", "thousand", "million", "billion", "trillion", "quadrillion", "quintillion"]


def _ntw_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"number", "language"}:
        raise ValueError("istek alanlari")
    sayi, dil = request["number"], request["language"]
    if not isinstance(sayi, str) or not _NTW_DESEN.fullmatch(sayi):
        raise ValueError("gecersiz number")
    if not isinstance(dil, str) or dil not in ("tr", "en"):
        raise ValueError("gecersiz language")
    return sayi, dil


def _ntw_gruplar(mutlak):
    """Üçlük gruplar, en düşük ölçekten başlayarak."""
    gruplar = []
    while mutlak > 0:
        gruplar.append(mutlak % 1000)
        mutlak //= 1000
    return gruplar


def _ntw_tr_grup(g):
    sozcukler = []
    yuz, kalan = divmod(g, 100)
    on, bir = divmod(kalan, 10)
    if yuz:
        if yuz > 1:
            sozcukler.append(_NTW_TR_BIRLER[yuz])
        sozcukler.append("yüz")
    if on:
        sozcukler.append(_NTW_TR_ONLAR[on])
    if bir:
        sozcukler.append(_NTW_TR_BIRLER[bir])
    return sozcukler


def _ntw_en_grup(g):
    sozcukler = []
    yuz, kalan = divmod(g, 100)
    if yuz:
        sozcukler += [_NTW_EN_BIRLER[yuz], "hundred"]
    if 10 <= kalan <= 19:
        sozcukler.append(_NTW_EN_ONLU[kalan - 10])
    elif kalan:
        on, bir = divmod(kalan, 10)
        if on and bir:
            sozcukler.append(_NTW_EN_ONLAR[on] + "-" + _NTW_EN_BIRLER[bir])
        elif on:
            sozcukler.append(_NTW_EN_ONLAR[on])
        else:
            sozcukler.append(_NTW_EN_BIRLER[bir])
    return sozcukler


def _ntw_yaz(mutlak, dil):
    gruplar = _ntw_gruplar(mutlak)
    sozcukler = []
    for olcek in range(len(gruplar) - 1, -1, -1):
        g = gruplar[olcek]
        if g == 0:
            continue
        if dil == "tr":
            if olcek == 1 and g == 1:
                sozcukler.append("bin")
                continue
            sozcukler += _ntw_tr_grup(g)
            if olcek:
                sozcukler.append(_NTW_TR_OLCEKLER[olcek])
        else:
            sozcukler += _ntw_en_grup(g)
            if olcek:
                sozcukler.append(_NTW_EN_OLCEKLER[olcek])
    return " ".join(sozcukler)


def perform(request):
    sayi, dil = _ntw_istek_denetle(request)
    eksi = sayi.startswith("-")
    mutlak = int(sayi[1:] if eksi else sayi)
    if mutlak == 0:
        return {"words": "sıfır" if dil == "tr" else "zero"}
    metin = _ntw_yaz(mutlak, dil)
    if eksi:
        metin = ("eksi " if dil == "tr" else "minus ") + metin
    return {"words": metin}
