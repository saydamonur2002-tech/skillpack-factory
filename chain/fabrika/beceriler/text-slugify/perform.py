import unicodedata as _tsl_unicodedata

_TSL_TABLO = {"ı": "i", "İ": "i", "ß": "ss", "ẞ": "ss", "æ": "ae", "Æ": "ae", "œ": "oe", "Œ": "oe",
              "ø": "o", "Ø": "o", "đ": "d", "Đ": "d", "ł": "l", "Ł": "l", "þ": "th", "Þ": "th",
              "ð": "d", "Ð": "d"}
_TSL_CEVIRI = str.maketrans(_TSL_TABLO)
_TSL_ASCII_HARF = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")
_TSL_BUYUK = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")
_TSL_ASCII_TUT = frozenset("abcdefghijklmnopqrstuvwxyz0123456789")


def _tsl_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"text", "separator", "max_length"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")
    if not isinstance(request["separator"], str) or request["separator"] not in ("-", "_"):
        raise ValueError("gecersiz ayirici")
    sinir = request["max_length"]
    if isinstance(sinir, bool) or not isinstance(sinir, int) or not 0 <= sinir <= 256:
        raise ValueError("gecersiz max_length")


def _tsl_isaret_sil(metin):
    """Adım 3: ASCII harfin hemen ardındaki Mn silinir; silinen Mn'den sonra gelen Mn de silinir."""
    parcalar = []
    sil = False
    for ch in metin:
        if sil and _tsl_unicodedata.category(ch) == "Mn":
            continue
        parcalar.append(ch)
        sil = ch in _TSL_ASCII_HARF
    return "".join(parcalar)


def _tsl_tutulur(ch):
    if ch in _TSL_ASCII_TUT:
        return True
    return ord(ch) > 0x7F and _tsl_unicodedata.category(ch)[0] in ("L", "M", "N")


def _tsl_ayir(metin, ayirici):
    """Adım 6: tutulmayan karakterlerin her kesintisiz dizisi tek ayırıcı olur."""
    parcalar = []
    onceki_tutulmadi = False
    for ch in metin:
        if _tsl_tutulur(ch):
            parcalar.append(ch)
            onceki_tutulmadi = False
        elif not onceki_tutulmadi:
            parcalar.append(ayirici)
            onceki_tutulmadi = True
    return "".join(parcalar)


def perform(request):
    _tsl_istek_denetle(request)
    ayirici, sinir = request["separator"], request["max_length"]
    metin = request["text"].translate(_TSL_CEVIRI)              # 1
    metin = _tsl_unicodedata.normalize("NFKD", metin)            # 2
    metin = _tsl_isaret_sil(metin)                               # 3
    metin = _tsl_unicodedata.normalize("NFC", metin)             # 4
    metin = metin.translate(_TSL_BUYUK)                          # 5
    metin = _tsl_ayir(metin, ayirici)                            # 6
    metin = metin.strip(ayirici)                                 # 7
    if sinir > 0 and len(metin) > sinir:                         # 8
        metin = metin[:sinir].rstrip(ayirici)
    return {"slug": metin}
