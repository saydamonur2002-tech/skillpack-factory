"""mlm-iliskilendir (y = İlişki): sıralı sembol dizisini sabit bağıntıyla anlama bağlar.

Girdi : {"semboller": [sembol, ...], "bagintilar": [{"semboller": [sembol, ...], "anlam": ad}]}
Sonuç : {"durum": "tamam", "anlam": ad}
        {"durum": "bilmiyorum", "neden": "bagintisiz-dizi"}
Kural : komutun bütün sembol dizisi bir bağıntının dizisine sırasıyla ve tam eşitse anlam odur. Sıra anlamın
        parçasıdır: [a, b] ile [b, a] ayrı dizilerdir. Kısmi, yakın ya da sayıyla ölçülen eşleşme yoktur.
        Aynı diziyi iki ayrı anlama bağlayan arşiv geçersiz girdidir.
"""


def _dizi(d):
    return isinstance(d, list) and d and all(isinstance(s, str) and s for s in d)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"semboller", "bagintilar"}:
        raise ValueError("istek alanlari")
    semboller, bagintilar = request["semboller"], request["bagintilar"]
    if not _dizi(semboller) or not isinstance(bagintilar, list):
        raise ValueError("semboller")
    tablo = {}
    for b in bagintilar:
        if not isinstance(b, dict) or set(b) != {"semboller", "anlam"} or not _dizi(b["semboller"]) \
                or not isinstance(b["anlam"], str) or not b["anlam"]:
            raise ValueError("baginti")
        anahtar = tuple(b["semboller"])
        if tablo.setdefault(anahtar, b["anlam"]) != b["anlam"]:
            raise ValueError("celisen baginti")
    anlam = tablo.get(tuple(semboller))
    if anlam is None:
        return {"durum": "bilmiyorum", "neden": "bagintisiz-dizi"}
    return {"durum": "tamam", "anlam": anlam}
