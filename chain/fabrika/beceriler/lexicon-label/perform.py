import unicodedata as _lxl_ud

_LXL_ALANLAR = {"text", "lexicon", "default"}
_LXL_ETIKET_EN_AZ = 1
_LXL_ETIKET_EN_COK = 50
_LXL_AD_EN_AZ = 1
_LXL_AD_EN_COK = 100
_LXL_TERIM_SAYI_EN_AZ = 1
_LXL_TERIM_SAYI_EN_COK = 200
_LXL_TERIM_EN_AZ = 1
_LXL_TERIM_EN_COK = 100


def _lxl_sozcukler(metin):
    """Genel kategorisi L ya da N olan karakterlerin en uzun kesintisiz dizileri; her birine str.casefold()."""
    sozcukler = []
    parca = []
    for c in metin:
        if _lxl_ud.category(c)[0] in ("L", "N"):
            parca.append(c)
        elif parca:
            sozcukler.append("".join(parca).casefold())
            parca = []
    if parca:
        sozcukler.append("".join(parca).casefold())
    return sozcukler


def _lxl_ad_gecerli(deger):
    return isinstance(deger, str) and _LXL_AD_EN_AZ <= len(deger) <= _LXL_AD_EN_COK


def _lxl_istek_denetle(request):
    """Şemanın da denetlediği koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != _LXL_ALANLAR:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")
    if not _lxl_ad_gecerli(request["default"]):
        raise ValueError("default")
    sozluk = request["lexicon"]
    if not isinstance(sozluk, dict) or not _LXL_ETIKET_EN_AZ <= len(sozluk) <= _LXL_ETIKET_EN_COK:
        raise ValueError("lexicon")
    for etiket, terimler in sozluk.items():
        if not _lxl_ad_gecerli(etiket):
            raise ValueError("etiket")
        if not isinstance(terimler, list) or not _LXL_TERIM_SAYI_EN_AZ <= len(terimler) <= _LXL_TERIM_SAYI_EN_COK:
            raise ValueError("terim listesi")
        for terim in terimler:
            if not isinstance(terim, str) or not _LXL_TERIM_EN_AZ <= len(terim) <= _LXL_TERIM_EN_COK:
                raise ValueError("terim")
            if not _lxl_sozcukler(terim):
                raise ValueError("terim sozcuksuz")


def perform(request):
    _lxl_istek_denetle(request)
    sozcukler = _lxl_sozcukler(request["text"])
    sozluk = request["lexicon"]
    etiketler = sorted(sozluk)
    terim_dizileri = {etiket: [tuple(_lxl_sozcukler(t)) for t in sozluk[etiket]] for etiket in etiketler}
    uzunluklar = sorted({len(d) for diziler in terim_dizileri.values() for d in diziler})
    aranan = {d for diziler in terim_dizileri.values() for d in diziler}
    gecis = {}
    n = len(sozcukler)
    for i in range(n):
        for k in uzunluklar:
            if i + k > n:
                break
            dizi = tuple(sozcukler[i:i + k])
            if dizi in aranan:
                gecis[dizi] = gecis.get(dizi, 0) + 1
    puanlar = [{"label": etiket, "score": sum(gecis.get(d, 0) for d in terim_dizileri[etiket])}
               for etiket in etiketler]
    en_buyuk = max(p["score"] for p in puanlar)
    if en_buyuk == 0:
        sonuc = request["default"]
    else:
        sonuc = next(p["label"] for p in puanlar if p["score"] == en_buyuk)
    return {"label": sonuc, "scores": puanlar}
