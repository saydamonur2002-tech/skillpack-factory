import math as _bm25_math
import unicodedata as _bm25_ud

_BM25_K1 = 1.2
_BM25_B = 0.75
_BM25_BELGE_EN_COK = 500
_BM25_ID_EN_COK = 100


def _bm25_tam_sayi(deger):
    """bool int sayılmaz."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _bm25_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"documents", "query", "top"}:
        raise ValueError("istek alanlari")
    belgeler = request["documents"]
    if not isinstance(belgeler, list) or not 1 <= len(belgeler) <= _BM25_BELGE_EN_COK:
        raise ValueError("documents gecersiz")
    kimlikler = set()
    for belge in belgeler:
        if not isinstance(belge, dict) or set(belge) != {"id", "text"}:
            raise ValueError("belge alanlari")
        kimlik = belge["id"]
        if not isinstance(kimlik, str) or not 1 <= len(kimlik) <= _BM25_ID_EN_COK:
            raise ValueError("id gecersiz")
        if kimlik in kimlikler:
            raise ValueError("id yinelenmis")
        kimlikler.add(kimlik)
        if not isinstance(belge["text"], str):
            raise ValueError("text metin degil")
    if not isinstance(request["query"], str):
        raise ValueError("query metin degil")
    ust = request["top"]
    if not _bm25_tam_sayi(ust) or not 1 <= ust <= 100:
        raise ValueError("top gecersiz")


def _bm25_sozcukler(metin):
    """Genel kategorisi L ya da N olan karakterlerin en uzun kesintisiz dizileri; her birine str.casefold()."""
    sozcukler = []
    parca = []
    for c in metin:
        if _bm25_ud.category(c)[0] in ("L", "N"):
            parca.append(c)
        elif parca:
            sozcukler.append("".join(parca).casefold())
            parca = []
    if parca:
        sozcukler.append("".join(parca).casefold())
    return sozcukler


def _bm25_puanla(belgeler, sorgu):
    """Her belge için float puan; toplam q (yinelenmesiz sorgu sözcükleri, ilk geçiş sırası) sırasıyla."""
    q = []
    gorulen = set()
    for t in _bm25_sozcukler(sorgu):
        if t not in gorulen:
            gorulen.add(t)
            q.append(t)
    sayimlar = []
    uzunluklar = []
    for belge in belgeler:
        sayim = {}
        sozcukler = _bm25_sozcukler(belge["text"])
        for t in sozcukler:
            sayim[t] = sayim.get(t, 0) + 1
        sayimlar.append(sayim)
        uzunluklar.append(len(sozcukler))
    n_belge = len(belgeler)
    toplam_uzunluk = sum(uzunluklar)
    if toplam_uzunluk == 0:
        return [0.0] * n_belge
    avgdl = toplam_uzunluk / n_belge
    idf = []
    for t in q:
        n_t = sum(1 for sayim in sayimlar if t in sayim)
        idf.append(_bm25_math.log(1 + (n_belge - n_t + 0.5) / (n_t + 0.5)))
    k1 = _BM25_K1
    b = _BM25_B
    puanlar = []
    for sayim, dl in zip(sayimlar, uzunluklar):
        puan = 0.0
        for t, idf_t in zip(q, idf):
            f = sayim.get(t, 0)
            puan += idf_t * f * (k1 + 1) / (f + k1 * (1 - b + b * dl / avgdl))
        puanlar.append(puan)
    return puanlar


def perform(request):
    _bm25_istek_denetle(request)
    belgeler = request["documents"]
    puanlar = _bm25_puanla(belgeler, request["query"])
    sirali = sorted((i for i in range(len(belgeler)) if puanlar[i] > 0), key=lambda i: (-puanlar[i], i))
    return {"results": [{"id": belgeler[i]["id"], "score": format(puanlar[i], ".6f")}
                        for i in sirali[:request["top"]]]}
