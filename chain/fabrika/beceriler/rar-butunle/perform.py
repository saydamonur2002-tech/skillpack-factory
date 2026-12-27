"""rar-butunle: yan yana gelen parçaları RAR ilkesiyle tek bütüne eşitler.

Girdi : {"parcalar": [parça, ...]} (söz, kök ya da kararlı kök; tümcedeki sırasıyla, en az bir tane)
Sonuç : {"deger": 1, "parca_sayisi": n, "parcalar": [{"sira": 1.., "parca": parça, "deger": 1}], "bag": "+",
         "degil": true | false}
Kural : (Göktaş, Kökses Teorisi, s. 129-130, 102-103)
        1. Her parça 1 değerindedir; uzun, kısa, sık ya da seyrek olması değerini değiştirmez.
        2. Parçalar arasındaki tek bağıntı "artı"dır (yan yana gelme). Öncelik, ağırlık, sıralama puanı yoktur.
        3. Bütün de 1 değerindedir: 1 + 1 = 1. Parça sayısı bütünün değerini değiştirmez.
        4. "değil" ayırmaz: "değil" sözü parça olarak varsa öteki parçalarla birlikte aynı bütünün parçasıdır. Sonuçtaki
           "degil" alanı yalnız böyle bir parçanın bulunduğunu bildirir; doğru / yanlış değeri üretilmez.
        Parçaların sırası olduğu gibi korunur. Beceri anlam, doğruluk ya da benzerlik hesaplamaz.
"""


def perform(request):
    if not isinstance(request, dict) or set(request) != {"parcalar"} or not isinstance(request["parcalar"], list) \
            or not request["parcalar"] or not all(isinstance(p, str) and p for p in request["parcalar"]):
        raise ValueError("parcalar")
    parcalar = request["parcalar"]
    return {"deger": 1, "parca_sayisi": len(parcalar), "bag": "+",
            "parcalar": [{"sira": i, "parca": p, "deger": 1} for i, p in enumerate(parcalar, 1)],
            "degil": any(p.replace("İ", "i").lower() == "değil" for p in parcalar)}
