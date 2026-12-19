import unicodedata as _kwr_ud

_KWR_ALANLAR = {"text", "routes", "default"}
_KWR_YOL_EN_AZ = 1
_KWR_YOL_EN_COK = 100
_KWR_AD_EN_AZ = 1
_KWR_AD_EN_COK = 100
_KWR_ANAHTAR_SAYI_EN_AZ = 1
_KWR_ANAHTAR_SAYI_EN_COK = 200
_KWR_ANAHTAR_EN_AZ = 1
_KWR_ANAHTAR_EN_COK = 100


def _kwr_sozcukler(metin):
    """Genel kategorisi L ya da N olan karakterlerin en uzun kesintisiz dizileri; her birine str.casefold()."""
    sozcukler = []
    parca = []
    for c in metin:
        if _kwr_ud.category(c)[0] in ("L", "N"):
            parca.append(c)
        elif parca:
            sozcukler.append("".join(parca).casefold())
            parca = []
    if parca:
        sozcukler.append("".join(parca).casefold())
    return sozcukler


def _kwr_ad_gecerli(deger):
    return isinstance(deger, str) and _KWR_AD_EN_AZ <= len(deger) <= _KWR_AD_EN_COK


def _kwr_istek_denetle(request):
    """Şemanın da denetlediği koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != _KWR_ALANLAR:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")
    if not _kwr_ad_gecerli(request["default"]):
        raise ValueError("default")
    yollar = request["routes"]
    if not isinstance(yollar, list) or not _KWR_YOL_EN_AZ <= len(yollar) <= _KWR_YOL_EN_COK:
        raise ValueError("routes")
    for yol in yollar:
        if not isinstance(yol, dict) or set(yol) != {"route", "keywords"}:
            raise ValueError("yol alanlari")
        if not _kwr_ad_gecerli(yol["route"]):
            raise ValueError("route")
        anahtarlar = yol["keywords"]
        if not isinstance(anahtarlar, list) or \
                not _KWR_ANAHTAR_SAYI_EN_AZ <= len(anahtarlar) <= _KWR_ANAHTAR_SAYI_EN_COK:
            raise ValueError("keywords")
        for anahtar in anahtarlar:
            if not isinstance(anahtar, str) or not _KWR_ANAHTAR_EN_AZ <= len(anahtar) <= _KWR_ANAHTAR_EN_COK:
                raise ValueError("anahtar")
            if not _kwr_sozcukler(anahtar):
                raise ValueError("anahtar sozcuksuz")


def perform(request):
    _kwr_istek_denetle(request)
    sozcukler = _kwr_sozcukler(request["text"])
    n = len(sozcukler)
    diziler = {}
    for yol in request["routes"]:
        for anahtar in yol["keywords"]:
            dizi = tuple(_kwr_sozcukler(anahtar))
            k = len(dizi)
            if k not in diziler:
                diziler[k] = {tuple(sozcukler[i:i + k]) for i in range(n - k + 1)}
    for yol in request["routes"]:
        for anahtar in yol["keywords"]:
            dizi = tuple(_kwr_sozcukler(anahtar))
            if dizi in diziler[len(dizi)]:
                return {"route": yol["route"], "matched_keyword": anahtar}
    return {"route": request["default"], "matched_keyword": None}
