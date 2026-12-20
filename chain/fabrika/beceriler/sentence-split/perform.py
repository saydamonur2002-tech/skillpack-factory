import unicodedata as _ssp_ud

_SSP_BITIS = ".!?\u2026"
_SSP_KAPANIS = "\"')]\u00bb\u201d\u2019"
_SSP_ACILIS = "\"'([\u00ab\u201c\u2018"
_SSP_KISALTMALAR = {
    "tr": frozenset(["Dr", "Prof", "Doç", "Av", "Bkz", "vb", "vs", "Sn", "Yrd", "Alb", "No", "Tel", "örn", "St", "Cad",
                     "Sok", "Mah"]),
    "en": frozenset(["Mr", "Mrs", "Ms", "Dr", "Prof", "Sr", "Jr", "St", "vs", "etc", "e.g", "i.e", "No", "Inc", "Ltd",
                     "Co", "Mt"]),
}


def _ssp_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"text", "language"}:
        raise ValueError("istek alanlari")
    metin, dil = request["text"], request["language"]
    if not isinstance(metin, str):
        raise ValueError("text metin degil")
    if not isinstance(dil, str) or dil not in _SSP_KISALTMALAR:
        raise ValueError("gecersiz language")
    return metin, dil


def _ssp_noktali_sinir(metin, bas, son, kisaltmalar):
    """Yalnız noktalardan oluşan dizi metin[bas:...] için; son: kapanışlardan sonraki konum."""
    i = bas
    while i > 0 and not metin[i - 1].isspace():
        i -= 1
    sozcuk = metin[i:bas].lstrip(_SSP_ACILIS)
    if sozcuk in kisaltmalar:
        return False
    if len(sozcuk) == 1 and _ssp_ud.category(sozcuk)[0] == "L":
        return False
    j = son
    while j < len(metin) and metin[j].isspace():
        j += 1
    if j < len(metin) and _ssp_ud.category(metin[j]) == "Ll":
        return False
    return True


def _ssp_sinirlar(metin, kisaltmalar):
    """Kesim konumları: bitiş sınırında kapanışlardan sonrası, paragraf arasında boşluk dizisinin başı."""
    kesimler = set()
    n = len(metin)
    i = 0
    while i < n:
        c = metin[i]
        if c in _SSP_BITIS:
            bas = i
            while i < n and metin[i] in _SSP_BITIS:
                i += 1
            dizi = metin[bas:i]
            while i < n and metin[i] in _SSP_KAPANIS:
                i += 1
            if i < n and not metin[i].isspace():
                continue
            if any(k in dizi for k in "!?\u2026") or _ssp_noktali_sinir(metin, bas, i, kisaltmalar):
                kesimler.add(i)
        elif c.isspace():
            bas = i
            satir_sonu = 0
            while i < n and metin[i].isspace():
                if metin[i] == "\n":
                    satir_sonu += 1
                elif metin[i] == "\r":
                    satir_sonu += 1
                    if i + 1 < n and metin[i + 1] == "\n":
                        i += 1
                i += 1
            if satir_sonu >= 2:
                kesimler.add(bas)
        else:
            i += 1
    return sorted(kesimler)


def _ssp_cumleler(metin, dil):
    kesimler = [0] + _ssp_sinirlar(metin, _SSP_KISALTMALAR[dil]) + [len(metin)]
    cumleler = []
    for a, b in zip(kesimler, kesimler[1:]):
        while a < b and metin[a].isspace():
            a += 1
        while b > a and metin[b - 1].isspace():
            b -= 1
        if a < b:
            cumleler.append({"text": metin[a:b], "start": a})
    return cumleler


def perform(request):
    metin, dil = _ssp_istek_denetle(request)
    return {"sentences": _ssp_cumleler(metin, dil)}
