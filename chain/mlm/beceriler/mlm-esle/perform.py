"""mlm-esle (c = Eşleme): komutun anlamına en mantıklı yöntemi eşler.

Girdi : {"anlam": ad, "yontemler": [{"ad": ad, "anlam": ad, "karsilandi": true|false, "adim_sayisi": n >= 1}]}
Sonuç : {"durum": "tamam", "yontem": ad}
        {"durum": "bilmiyorum", "neden": "yontem-yok" | "gereklilik-karsilanmadi" | "esit-adimli-yontemler",
         "yontemler": [nedenle ilgili yöntem adları, girdi sırasıyla]}
Kural : (ustanın ölçüsü) en mantıklı seçenek, gerekliliği tam karşılanan yöntemdir; birden çoksa en az adımlısı;
        hiçbiri karşılamıyorsa "bilmiyorum". Aday, anlamı komutun anlamına eşit olan yöntemdir.
        En az adımda eşitlik için ölçü bir şey söylemez: seçim yapılmaz, "bilmiyorum" denir.
"""


def perform(request):
    if not isinstance(request, dict) or set(request) != {"anlam", "yontemler"}:
        raise ValueError("istek alanlari")
    anlam, yontemler = request["anlam"], request["yontemler"]
    if not isinstance(anlam, str) or not anlam or not isinstance(yontemler, list):
        raise ValueError("anlam")
    gorulen = set()
    for y in yontemler:
        if not isinstance(y, dict) or set(y) != {"ad", "anlam", "karsilandi", "adim_sayisi"} \
                or not isinstance(y["ad"], str) or not y["ad"] or y["ad"] in gorulen \
                or not isinstance(y["anlam"], str) or not y["anlam"] or not isinstance(y["karsilandi"], bool) \
                or type(y["adim_sayisi"]) is not int or y["adim_sayisi"] < 1:
            raise ValueError("yontem")
        gorulen.add(y["ad"])
    adaylar = [y for y in yontemler if y["anlam"] == anlam]
    if not adaylar:
        return {"durum": "bilmiyorum", "neden": "yontem-yok", "yontemler": []}
    karsilanan = [y for y in adaylar if y["karsilandi"]]
    if not karsilanan:
        return {"durum": "bilmiyorum", "neden": "gereklilik-karsilanmadi", "yontemler": [y["ad"] for y in adaylar]}
    en_az = min(y["adim_sayisi"] for y in karsilanan)
    secilen = [y["ad"] for y in karsilanan if y["adim_sayisi"] == en_az]
    if len(secilen) > 1:
        return {"durum": "bilmiyorum", "neden": "esit-adimli-yontemler", "yontemler": secilen}
    return {"durum": "tamam", "yontem": secilen[0]}
