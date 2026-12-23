"""leibniz-karsilar: istenen öğe sağlanan öğeye bağlanır mı?

Girdi : {"istenen": {"sira": [özellik, ...], "sayi": "ondalık dizge"}, "saglanan": {aynı biçim}}
Sonuç : {"karsilar": true|false, "boler": true|false, "sira_korunur": true|false}
Kural : (Leibniz eşleşmesi) istenenin sayısı sağlananın sayısını tam bölüyorsa VE istenenin özellikleri sağlananın
        içinde aynı sırayla geçiyorsa (arada başka özellik olabilir) bağlanır. İkisi birlikte gerekir; kalan,
        yakınlık ya da kısmi bölünme puanı yoktur.
"""


def _oge(o):
    if not isinstance(o, dict) or set(o) != {"sira", "sayi"} or not isinstance(o["sira"], list) \
            or not all(isinstance(x, str) and x for x in o["sira"]) or not isinstance(o["sayi"], str) \
            or not o["sayi"].isascii() or not o["sayi"].isdigit() or o["sayi"] != str(int(o["sayi"])) \
            or int(o["sayi"]) < 1:
        raise ValueError("oge")
    return o["sira"], int(o["sayi"])


def perform(request):
    if not isinstance(request, dict) or set(request) != {"istenen", "saglanan"}:
        raise ValueError("istek alanlari")
    (isira, isayi), (ssira, ssayi) = _oge(request["istenen"]), _oge(request["saglanan"])
    boler = ssayi % isayi == 0
    kalan = iter(ssira)
    sira = all(o in kalan for o in isira)
    return {"karsilar": boler and sira, "boler": boler, "sira_korunur": sira}
