import unicodedata as _exs_ud
from fractions import Fraction as _ExsKesir

_EXS_BITIS = ".!?\u2026"
_EXS_KAPANIS = "\"')]\u00bb\u201d\u2019"
_EXS_ACILIS = "\"'([\u00ab\u201c\u2018"
_EXS_KISALTMALAR = {
    "tr": frozenset(["Dr", "Prof", "Doç", "Av", "Bkz", "vb", "vs", "Sn", "Yrd", "Alb", "No", "Tel", "örn", "St", "Cad",
                     "Sok", "Mah"]),
    "en": frozenset(["Mr", "Mrs", "Ms", "Dr", "Prof", "Sr", "Jr", "St", "vs", "etc", "e.g", "i.e", "No", "Inc", "Ltd",
                     "Co", "Mt"]),
}
_EXS_DURAK = {
    "tr": frozenset("ve veya ile bir bu şu o da de ki için gibi çok daha en ama ancak mi mı mu mü ne her ya olarak "
                    "olan sonra kadar".split()),
    "en": frozenset("a an the and or of to in on for with is are was were be it this that as at by from but "
                    "not".split()),
}


def _exs_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"text", "language", "count"}:
        raise ValueError("istek alanlari")
    metin, dil, adet = request["text"], request["language"], request["count"]
    if not isinstance(metin, str):
        raise ValueError("text metin degil")
    if not isinstance(dil, str) or dil not in _EXS_KISALTMALAR:
        raise ValueError("gecersiz language")
    if isinstance(adet, bool) or not isinstance(adet, int) or not 1 <= adet <= 20:
        raise ValueError("gecersiz count")
    return metin, dil, adet


def _exs_noktali_sinir(metin, bas, son, kisaltmalar):
    """Yalnız noktalardan oluşan dizi metin[bas:...] için; son: kapanışlardan sonraki konum."""
    i = bas
    while i > 0 and not metin[i - 1].isspace():
        i -= 1
    sozcuk = metin[i:bas].lstrip(_EXS_ACILIS)
    if sozcuk in kisaltmalar:
        return False
    if len(sozcuk) == 1 and _exs_ud.category(sozcuk)[0] == "L":
        return False
    j = son
    while j < len(metin) and metin[j].isspace():
        j += 1
    if j < len(metin) and _exs_ud.category(metin[j]) == "Ll":
        return False
    return True


def _exs_sinirlar(metin, kisaltmalar):
    """Kesim konumları: bitiş sınırında kapanışlardan sonrası, paragraf arasında boşluk dizisinin başı."""
    kesimler = set()
    n = len(metin)
    i = 0
    while i < n:
        c = metin[i]
        if c in _EXS_BITIS:
            bas = i
            while i < n and metin[i] in _EXS_BITIS:
                i += 1
            dizi = metin[bas:i]
            while i < n and metin[i] in _EXS_KAPANIS:
                i += 1
            if i < n and not metin[i].isspace():
                continue
            if any(k in dizi for k in "!?\u2026") or _exs_noktali_sinir(metin, bas, i, kisaltmalar):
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


def _exs_cumleler(metin, dil):
    kesimler = [0] + _exs_sinirlar(metin, _EXS_KISALTMALAR[dil]) + [len(metin)]
    cumleler = []
    for a, b in zip(kesimler, kesimler[1:]):
        while a < b and metin[a].isspace():
            a += 1
        while b > a and metin[b - 1].isspace():
            b -= 1
        if a < b:
            cumleler.append({"text": metin[a:b], "start": a})
    return cumleler


def _exs_sozcukler(metin):
    """Genel kategorisi L ya da N olan karakterlerin en uzun dizileri, casefold uygulanmış."""
    sozcukler = []
    bas = None
    for i, c in enumerate(metin):
        if _exs_ud.category(c)[0] in "LN":
            if bas is None:
                bas = i
        elif bas is not None:
            sozcukler.append(metin[bas:i].casefold())
            bas = None
    if bas is not None:
        sozcukler.append(metin[bas:].casefold())
    return sozcukler


def perform(request):
    metin, dil, adet = _exs_istek_denetle(request)
    durak = _EXS_DURAK[dil]
    cumleler = _exs_cumleler(metin, dil)
    siklik = {}
    for s in _exs_sozcukler(metin):
        if s not in durak:
            siklik[s] = siklik.get(s, 0) + 1
    puanlar = []
    for sira, cumle in enumerate(cumleler):
        anlamli = [s for s in _exs_sozcukler(cumle["text"]) if s not in durak]
        puan = _ExsKesir(sum(siklik[s] for s in anlamli), len(anlamli)) if anlamli else _ExsKesir(0)
        puanlar.append((-puan, sira))
    secilen = sorted(sira for _, sira in sorted(puanlar)[:adet])
    return {"summary": " ".join(cumleler[k]["text"] for k in secilen), "selected": secilen}
