import unicodedata as _glr_ud

_GLR_ALANLAR = {"text", "glossary", "ignore_case", "whole_word"}
_GLR_SOZLUK_EN_AZ = 1
_GLR_SOZLUK_EN_COK = 500
_GLR_KAYNAK_EN_AZ = 1
_GLR_KAYNAK_EN_COK = 100
_GLR_HEDEF_EN_AZ = 0
_GLR_HEDEF_EN_COK = 200


def _glr_istek_denetle(request):
    """Şemanın da denetlediği koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != _GLR_ALANLAR:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")
    if not isinstance(request["ignore_case"], bool):
        raise ValueError("ignore_case mantiksal degil")
    if not isinstance(request["whole_word"], bool):
        raise ValueError("whole_word mantiksal degil")
    sozluk = request["glossary"]
    if not isinstance(sozluk, list) or not _GLR_SOZLUK_EN_AZ <= len(sozluk) <= _GLR_SOZLUK_EN_COK:
        raise ValueError("glossary")
    for girdi in sozluk:
        if not isinstance(girdi, dict) or set(girdi) != {"source", "target"}:
            raise ValueError("girdi alanlari")
        kaynak = girdi["source"]
        if not isinstance(kaynak, str) or not _GLR_KAYNAK_EN_AZ <= len(kaynak) <= _GLR_KAYNAK_EN_COK:
            raise ValueError("source")
        hedef = girdi["target"]
        if not isinstance(hedef, str) or not _GLR_HEDEF_EN_AZ <= len(hedef) <= _GLR_HEDEF_EN_COK:
            raise ValueError("target")


def _glr_katla(c):
    """c.lower() tek kod noktasıysa o, değilse c (keyword-in-context ile aynı kural)."""
    kucuk = c.lower()
    return kucuk if len(kucuk) == 1 else c


def _glr_sozcuk_karakteri(c):
    return c == "_" or _glr_ud.category(c)[0] in ("L", "N")


def perform(request):
    _glr_istek_denetle(request)
    metin = request["text"]
    buyuk_kucuk = request["ignore_case"]
    butun_sozcuk = request["whole_word"]
    if buyuk_kucuk:
        def katla(s):
            return "".join(_glr_katla(c) for c in s)
    else:
        def katla(s):
            return s
    girdiler = {}
    for sira, girdi in enumerate(request["glossary"]):
        anahtar = katla(girdi["source"])
        if anahtar in girdiler:
            raise ValueError("source yinelenmis")
        girdiler[anahtar] = (sira, girdi["target"])
    uzunluklar = sorted({len(a) for a in girdiler}, reverse=True)
    tarama = katla(metin)
    n = len(metin)
    parca = []
    sayi = 0
    i = 0
    while i < n:
        secilen = None
        for k in uzunluklar:
            if i + k > n:
                continue
            bulunan = girdiler.get(tarama[i:i + k])
            if bulunan is None:
                continue
            if butun_sozcuk and ((i > 0 and _glr_sozcuk_karakteri(metin[i - 1])) or
                                 (i + k < n and _glr_sozcuk_karakteri(metin[i + k]))):
                continue
            secilen = (k, bulunan[1])
            break
        if secilen is None:
            parca.append(metin[i])
            i += 1
        else:
            parca.append(secilen[1])
            sayi += 1
            i += secilen[0]
    return {"text": "".join(parca), "replacements": sayi}
