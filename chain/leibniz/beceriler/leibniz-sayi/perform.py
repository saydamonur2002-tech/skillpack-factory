"""leibniz-sayi: bir öğenin Leibniz sayısını verir.

Girdi : {"ozellikler": [özellik, ...] (öğenin özellikleri, sırasıyla), "asallar": {özellik: asal sayı}}
Sonuç : {"durum": "tamam", "sira": [özellik, ...], "sayi": "ondalık dizge"}
        {"durum": "bilmiyorum", "neden": "asalsiz-ozellik", "ozellikler": [tablosunda asalı olmayanlar]}
Kural : öğenin sayısı, özelliklerinin asallarının çarpımıdır; yinelenen özellik asalını bir kez daha çarpar.
        Sıra sayıdan ayrı tutulur (çarpım sırayı taşımaz). Sayı büyük olabildiği için dizge olarak verilir.
        Asal olmayan ya da iki özelliğe verilmiş sayı geçersiz girdidir. Asalı olmayan özelliğe sayı uydurulmaz.
"""


def _asal(n):
    if type(n) is not int or n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def perform(request):
    if not isinstance(request, dict) or set(request) != {"ozellikler", "asallar"}:
        raise ValueError("istek alanlari")
    ozellikler, asallar = request["ozellikler"], request["asallar"]
    if not isinstance(ozellikler, list) or not all(isinstance(o, str) and o for o in ozellikler) \
            or not isinstance(asallar, dict) or len(set(asallar.values())) != len(asallar) \
            or not all(_asal(a) for a in asallar.values()):
        raise ValueError("ozellikler ya da asallar")
    eksik = [o for o in ozellikler if o not in asallar]
    if eksik:
        return {"durum": "bilmiyorum", "neden": "asalsiz-ozellik", "ozellikler": eksik}
    sayi = 1
    for o in ozellikler:
        sayi *= asallar[o]
    return {"durum": "tamam", "sira": ozellikler, "sayi": str(sayi)}
