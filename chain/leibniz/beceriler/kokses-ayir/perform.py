"""kokses-ayir: bir kökü değinge ve köksese ayırır, kararlı kökünü verir (yalnız yapı; anlam söylemez).

Girdi : {"kok": kök (tek söz)}
Sonuç : {"durum": "tamam", "deginge": ünsüz ya da "", "kokses": ünlü + ünsüz, "kararli_kok": değinge + kökses,
         "kalan": kararlı kökten sonra kalan harfler}
        {"durum": "bilmiyorum", "neden": "yapi-uymuyor"}
Kural : (Göktaş, Kökses Teorisi, s. 106-107, 111, 33) kökses, söz ünsüzle başlıyorsa o ünsüzden sonraki, ünlüyle
        başlıyorsa o ünlüyle okunan ilk ses öbeğidir: bir ünlü ve ardındaki ünsüz. Değinge köksesin önündeki tek
        ünsüzdür. Kararlı kök ikisinin bütünüdür ve tek hecedir: üç harf (değinge + kökses) ya da iki harf (yalnız
        kökses). Büyük-küçük harf ayrımı ses ayrımı değildir; kök Türkçe küçük harfe çevrilir.
        Yapıya uymayan kök (tek ünlü, ünsüz + ünlü ile biten, iki ünsüzle başlayan, harf dışı işaret taşıyan)
        için kararlı kök uydurulmaz. Sözün Türkçe kökenli olup olmadığına bakılmaz; kural her köke aynı uygulanır.
"""

UNLU = "aeıioöuüâîû"
UNSUZ = "bcçdfgğhjklmnprsştvyzqwx"


def kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def perform(request):
    if not isinstance(request, dict) or set(request) != {"kok"} or not isinstance(request["kok"], str) \
            or not request["kok"] or any(c.isspace() for c in request["kok"]) or len(request["kok"]) > 64:
        raise ValueError("kok")
    s = kucuk(request["kok"])
    if all(c in UNLU or c in UNSUZ for c in s):
        if len(s) >= 2 and s[0] in UNLU and s[1] in UNSUZ:
            return {"durum": "tamam", "deginge": "", "kokses": s[:2], "kararli_kok": s[:2], "kalan": s[2:]}
        if len(s) >= 3 and s[0] in UNSUZ and s[1] in UNLU and s[2] in UNSUZ:
            return {"durum": "tamam", "deginge": s[0], "kokses": s[1:3], "kararli_kok": s[:3], "kalan": s[3:]}
    return {"durum": "bilmiyorum", "neden": "yapi-uymuyor"}
