# rar-butunle 0.1.0 sözleşmesi

Görev: yan yana gelen parçaları RAR ilkesiyle tek bütüne eşitler.

Usta (23 Aralık 2026): "RAR ilkesini baz al"; "Kaldır, bağlanmayı RAR'a taşı"; (24 Aralık 2026) betikler için
"Skillpack'e çevir".

Girdi: `{"parcalar": [parça, ...]}`; en az bir parça, her parça boş olmayan metin, başka alan yok.

Kural (Göktaş, Kökses Teorisi, s. 129-130, 102-103):
1. Her parça 1 değerindedir; uzunluğu ya da kaç kez geçtiği değerini değiştirmez.
2. Parçalar arasındaki tek bağ "artı"dır (yan yana gelme). Öncelik, ağırlık, sıralama puanı yoktur.
3. Bütün de 1 değerindedir: 1 + 1 = 1. Parça sayısı bütünün değerini değiştirmez.
4. "değil" ayırmaz: "değil" parçası öteki parçalarla aynı bütünün parçasıdır; `degil` alanı yalnız böyle bir
   parçanın bulunduğunu bildirir, doğru / yanlış değeri üretilmez.

Parçaların sırası korunur. Sonuç: `{"deger": 1, "parca_sayisi", "bag": "+", "parcalar": [{"sira", "parca",
"deger": 1}], "degil"}`. Beceri anlam, doğruluk ya da benzerlik hesaplamaz.
