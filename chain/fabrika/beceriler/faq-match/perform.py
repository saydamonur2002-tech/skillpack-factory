import re as _fqm_re
import unicodedata as _fqm_ud
from fractions import Fraction as _FqmKesir

_FQM_ESIK_DESENI = _fqm_re.compile(r"0|1|0\.[0-9]{1,6}")


def _fqm_metin(deger, en_az, en_cok):
    if not isinstance(deger, str) or not en_az <= len(deger) <= en_cok:
        raise ValueError("metin alani")
    return deger


def _fqm_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"question", "faq", "min_score"}:
        raise ValueError("istek alanlari")
    _fqm_metin(request["question"], 1, 1000)
    sss = request["faq"]
    if not isinstance(sss, list) or not 1 <= len(sss) <= 500:
        raise ValueError("faq listesi")
    for oge in sss:
        if not isinstance(oge, dict) or set(oge) != {"question", "answer"}:
            raise ValueError("faq ogesi")
        _fqm_metin(oge["question"], 1, 1000)
        _fqm_metin(oge["answer"], 1, 5000)
    esik = request["min_score"]
    if not isinstance(esik, str) or not _FQM_ESIK_DESENI.fullmatch(esik):
        raise ValueError("min_score")


def _fqm_sozcukler(metin):
    """Genel kategorisi L ya da N olan karakterlerin en uzun kesintisiz dizileri, casefold, yinelenmesiz küme."""
    kume = set()
    parca = []
    for c in metin:
        if _fqm_ud.category(c)[0] in ("L", "N"):
            parca.append(c)
        elif parca:
            kume.add("".join(parca).casefold())
            parca = []
    if parca:
        kume.add("".join(parca).casefold())
    return kume


def _fqm_benzerlik(a, b):
    birlesim = a | b
    if not birlesim:
        return _FqmKesir(0)
    return _FqmKesir(len(a & b), len(birlesim))


def _fqm_puan_yaz(deger):
    """⌊x·10⁶ + ½⌋ / 10⁶, 6 ondalık basamakla."""
    kaydir = deger * 10 ** 6 + _FqmKesir(1, 2)
    n = kaydir.numerator // kaydir.denominator
    return f"{n // 10 ** 6}.{n % 10 ** 6:06d}"


def perform(request):
    _fqm_istek_denetle(request)
    esik = _FqmKesir(request["min_score"])
    soru = _fqm_sozcukler(request["question"])
    en_iyi, yer = None, None
    for i, oge in enumerate(request["faq"]):
        benzerlik = _fqm_benzerlik(soru, _fqm_sozcukler(oge["question"]))
        if en_iyi is None or benzerlik > en_iyi:
            en_iyi, yer = benzerlik, i
    if en_iyi == 0 or en_iyi < esik:
        return {"matched": False, "index": None, "question": None, "answer": None, "score": _fqm_puan_yaz(en_iyi)}
    oge = request["faq"][yer]
    return {"matched": True, "index": yer, "question": oge["question"], "answer": oge["answer"],
            "score": _fqm_puan_yaz(en_iyi)}
