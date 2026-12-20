import re as _tdl_re

_TDL_SATIR_SONU = _tdl_re.compile(r"\r\n|\r|\n")
# Sözleşmedeki boşluk karakteri kümesi (Python 3.12 str.isspace() kümesi), açıkça yazılmış.
_TDL_BOSLUK = "\t\n\x0b\x0c\r\x1c\x1d\x1e\x1f \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005" \
              "\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000"
_TDL_BOSLUK_SINIFI = "[" + "".join("\\u%04x" % ord(c) for c in _TDL_BOSLUK) + "]"
_TDL_BAS_SON = _tdl_re.compile(r"\A" + _TDL_BOSLUK_SINIFI + "+|" + _TDL_BOSLUK_SINIFI + r"+\Z")
_TDL_IC = _tdl_re.compile(_TDL_BOSLUK_SINIFI + "+")


def _tdl_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"text", "keep", "ignore_case", "ignore_whitespace"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")
    if not isinstance(request["keep"], str) or request["keep"] not in ("first", "last"):
        raise ValueError("gecersiz keep")
    if not isinstance(request["ignore_case"], bool) or not isinstance(request["ignore_whitespace"], bool):
        raise ValueError("mantiksal degil")


def _tdl_satirlar(metin):
    """LF, CRLF, CR satır sonu; sondaki satır sonundan sonra boş satır başlamaz."""
    if metin == "":
        return [], False
    parcalar = _TDL_SATIR_SONU.split(metin)
    sonla_biter = metin.endswith("\n") or metin.endswith("\r")
    if sonla_biter:
        parcalar.pop()
    return parcalar, sonla_biter


def _tdl_anahtar(satir, harf, bosluk):
    if bosluk:
        satir = _TDL_IC.sub(" ", _TDL_BAS_SON.sub("", satir))
    if harf:
        satir = satir.casefold()
    return satir


def perform(request):
    _tdl_istek_denetle(request)
    satirlar, sonla_biter = _tdl_satirlar(request["text"])
    anahtarlar = [_tdl_anahtar(s, request["ignore_case"], request["ignore_whitespace"]) for s in satirlar]
    sira = range(len(satirlar)) if request["keep"] == "first" else range(len(satirlar) - 1, -1, -1)
    gorulen = set()
    tutulan = []
    for i in sira:
        if anahtarlar[i] not in gorulen:
            gorulen.add(anahtarlar[i])
            tutulan.append(i)
    tutulan.sort()
    metin = "\n".join(satirlar[i] for i in tutulan)
    if sonla_biter and tutulan:
        metin += "\n"
    return {"text": metin, "removed": len(satirlar) - len(tutulan)}
