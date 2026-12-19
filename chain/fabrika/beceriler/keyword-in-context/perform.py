_KWIC_ALANLAR = {"text", "keyword", "window", "ignore_case"}
_KWIC_ANAHTAR_EN_AZ = 1
_KWIC_ANAHTAR_EN_COK = 100
_KWIC_PENCERE_EN_AZ = 0
_KWIC_PENCERE_EN_COK = 200


def _kwic_istek_denetle(request):
    """Şemanın da denetlediği koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != _KWIC_ALANLAR:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")
    anahtar = request["keyword"]
    if not isinstance(anahtar, str) or not _KWIC_ANAHTAR_EN_AZ <= len(anahtar) <= _KWIC_ANAHTAR_EN_COK:
        raise ValueError("keyword")
    pencere = request["window"]
    if isinstance(pencere, bool) or not isinstance(pencere, int):
        raise ValueError("window tam sayi degil")
    if not _KWIC_PENCERE_EN_AZ <= pencere <= _KWIC_PENCERE_EN_COK:
        raise ValueError("window aralik disi")
    if not isinstance(request["ignore_case"], bool):
        raise ValueError("ignore_case mantiksal degil")


def _kwic_katla(c):
    """c.lower() tek kod noktasıysa o, değilse c (ör. İ → i̇ iki kod noktası, İ kalır)."""
    kucuk = c.lower()
    return kucuk if len(kucuk) == 1 else c


def perform(request):
    _kwic_istek_denetle(request)
    metin = request["text"]
    anahtar = request["keyword"]
    pencere = request["window"]
    if request["ignore_case"]:
        tarama = [_kwic_katla(c) for c in metin]
        aranan = [_kwic_katla(c) for c in anahtar]
    else:
        tarama = list(metin)
        aranan = list(anahtar)
    k = len(aranan)
    n = len(tarama)
    hits = []
    i = 0
    while i + k <= n:
        if tarama[i:i + k] == aranan:
            hits.append({
                "left": metin[max(0, i - pencere):i],
                "match": metin[i:i + k],
                "right": metin[i + k:i + k + pencere],
                "start": i,
            })
            i += k
        else:
            i += 1
    return {"hits": hits}
