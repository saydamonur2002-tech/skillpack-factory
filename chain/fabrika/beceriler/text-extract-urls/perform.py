import re as _teu_re

# Sözleşmedeki aday kalıbı, bayraksız (yalnız ASCII sınıflar).
_TEU_DESEN = _teu_re.compile(
    r"(?<![A-Za-z0-9+.-])[Hh][Tt][Tt][Pp][Ss]?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+")
_TEU_HEP_KIRP = frozenset(".,;:!?'*")


def _teu_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"text"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")


def _teu_kirp(aday):
    """Sondan kırpma; parantez sayıları adayın o anki hâli için artımlı tutulur."""
    son = len(aday)
    acik, kapali = aday.count("("), aday.count(")")
    k_acik, k_kapali = aday.count("["), aday.count("]")
    while son > 0:
        c = aday[son - 1]
        if c in _TEU_HEP_KIRP:
            son -= 1
        elif c == ")" and kapali > acik:
            kapali -= 1
            son -= 1
        elif c == "]" and k_kapali > k_acik:
            k_kapali -= 1
            son -= 1
        else:
            break
    return aday[:son]


def _teu_yetki_bos(adres):
    bas = adres.index("://") + 3
    son = len(adres)
    for i in range(bas, len(adres)):
        if adres[i] in "/?#":
            son = i
            break
    return son == bas


def perform(request):
    _teu_istek_denetle(request)
    satirlar = []
    for eslesme in _TEU_DESEN.finditer(request["text"]):
        adres = _teu_kirp(eslesme.group(0))
        if _teu_yetki_bos(adres):
            continue
        satirlar.append([adres, str(eslesme.start())])
    return {"table": {"columns": ["url", "start"], "rows": satirlar}}
