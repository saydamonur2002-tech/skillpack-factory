"""mlm-gereklilik (z = Gereklilik bağı): her yöntemin gerekliliği başlangıç durumunda tam karşılanıyor mu?

Girdi : {"yontemler": [{"ad": ad, "data": [gereken data adları], "araclar": [gereken araç adları]}],
         "data": [eldeki data adları], "araclar": [eldeki araç adları]}
Sonuç : {"yontemler": [{"ad": ad, "karsilandi": true|false, "eksik_data": [...], "eksik_arac": [...]}]}
Kural : gereklilik, gereken her data ve her araç eldeyse tam karşılanmıştır; biri eksikse karşılanmamıştır.
        Kısmi karşılanma derecesi, puan ya da sıra üretilmez. Komuta bakmaz.
"""


def _adlar(d):
    return isinstance(d, list) and all(isinstance(a, str) and a for a in d) and len(set(d)) == len(d)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"yontemler", "data", "araclar"}:
        raise ValueError("istek alanlari")
    if not _adlar(request["data"]) or not _adlar(request["araclar"]) or not isinstance(request["yontemler"], list):
        raise ValueError("adlar")
    data, araclar, sonuc, gorulen = set(request["data"]), set(request["araclar"]), [], set()
    for y in request["yontemler"]:
        if not isinstance(y, dict) or set(y) != {"ad", "data", "araclar"} or not isinstance(y["ad"], str) \
                or not y["ad"] or y["ad"] in gorulen or not _adlar(y["data"]) or not _adlar(y["araclar"]):
            raise ValueError("yontem")
        gorulen.add(y["ad"])
        eksik_data = [a for a in y["data"] if a not in data]
        eksik_arac = [a for a in y["araclar"] if a not in araclar]
        sonuc.append({"ad": y["ad"], "karsilandi": not eksik_data and not eksik_arac,
                      "eksik_data": eksik_data, "eksik_arac": eksik_arac})
    return {"yontemler": sonuc}
