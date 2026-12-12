# container-load-count 0.1.0 sözleşmesi

Görev: her satırda konteyner iç taban ölçüleri ve palet taban ölçülerinden, boyuna, enine ve boyuna-sonra-enine karışık sıra adaylarının en büyüğüyle tabana sığan palet sayısını bulur, isteğe bağlı istif katıyla çarpar ve sonucu beş yeni sütun olarak en sona ekler. Kaynak: dikdörtgen taban üzerine eş dikdörtgenlerin sıra sıra yerleşiminin geometrik tanımı (bir sıradaki adet = ⌊konteyner genişliği / palet kenarı⌋, sıra sayısı = ⌊kalan uzunluk / palet kenarı⌋). Konteyner tiplerinin iç ölçüleri beceriye gömülmez (üreticiye göre değişir); her ölçü girdidir.

Girdi: `{"table": ortak tablo, "container_length_column": ad, "container_width_column": ad, "pallet_length_column": ad, "pallet_width_column": ad, "stack_column": ad}`; `stack_column` isteğe bağlıdır, diğer dördü zorunludur, başka alan yok; her alan JSON dizgisidir (`null` geçersiz; isteğe bağlı alan ya hiç yazılmaz ya ad verir) ve verilen sütun adları birbirinden farklıdır.

- Bir satır = bir konteyner ve bir palet tipi. Birim mm; birim dönüşümü yoktur. Anahtar sütunu yoktur: aynı değerli satırlar ayrı ayrı hesaplanır, yinelenen satır hata değildir.
- Anlamlar: konteyner iç uzunluğu C_L ve iç genişliği C_W; palet uzunluğu p_L ve genişliği p_W (p_L ≥ p_W şartı yoktur; değerler verildiği gibi kullanılır). Dördü de > 0.
- İstif katı S: `stack_column` verilmişse hücre tam sayı değerli ondalık metindir (`2.0` 2 sayılır, `2.5` geçersiz) ve S ≥ 1; verilmemişse S = 1. Yükseklik, ağırlık, kapı açıklığı ya da istiflenebilirlik denetlenmez; S yalnız çarpandır.
- Sıra tanımı: boyuna sıra, palet uzunluğu konteyner uzunluğu boyunca duran paletlerden oluşur; konteyner uzunluğundan p_L yer kaplar ve a = ⌊C_W/p_W⌋ palet içerir. Enine sıra, palet 90° döndürülmüş durur; uzunluktan p_W yer kaplar ve b = ⌊C_W/p_L⌋ palet içerir.
- Tarama sınırı: K = ⌊C_L/p_L⌋ en çok 1000'dir; K > 1000 olan tek satır bütün girdiyi geçersiz yapar (K = 1000 geçerlidir). Bu sınır, satır başına aday sayısını sabitler.
- Adaylar: her k = 0, 1, …, K için konteynerin bir ucundan k boyuna sıra, kalan uzunlukta enine sıralar: M(k) = k·a + ⌊(C_L − k·p_L)/p_W⌋·b. M(0) hepsi enine yerleşimdir (⌊C_L/p_W⌋·b). Hepsi boyuna yerleşim K·a, M(K)'nın ilk terimidir ve M(K) ≥ K·a olduğundan ayrı aday olarak hiçbir zaman M(K)'yı geçmez; 0 < k ≤ K olup kalan uzunlukta en az bir enine sıra bulunan adaylar karışık yerleşimdir. Sıraların konteyner boyunca hangi sırayla dizildiği (önce boyuna ya da önce enine) sayıyı değiştirmez.
- Seçim: `floor_count` = max M(k). Birden çok k en büyük değeri veriyorsa en büyük k seçilir. `lengthwise_count` = seçilen k·a, `crosswise_count` = `floor_count` − `lengthwise_count`.
- `layout`: `floor_count` = 0 ise `none`; değilse `crosswise_count` = 0 ise `lengthwise`, `lengthwise_count` = 0 ise `crosswise`, ikisi de > 0 ise `mixed`.
- `pallet_count` = `floor_count` · S.
- Optimum değildir: genişlik boyunca bölünmüş karışık desenler, bir sıra içinde iki yönün karışması ve sıra sonlarında kalan boşluğun başka biçimde kullanımı hesaba katılmaz; gerçek en büyük sayı bu sonuçtan büyük olabilir.
- Hesap kesindir (Fraction ya da kesin Decimal; kayan nokta yok). ⌊⌋ negatif olmayan kesin bölümün tabanıdır; başka yuvarlama yoktur.
- Çıkış biçimi: dört sayısal sütun ondalıksız tam sayı metnidir (`0`, `18`; nokta, işaret ya da baştaki sıfır yok). Yazılan herhangi bir sayı 32 tam basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri aynen, satır sırası aynen; sonuna sırasıyla `layout`, `lengthwise_count`, `crosswise_count`, `floor_count`, `pallet_count` eklenir. Bu beş addan biri girdi tablosunda varsa girdi geçersizdir.
- Satırsız tablo: yalnız beş sütun adı eklenir, satırsız sonuç.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: büyük/küçük harf duyarlı, kırpma yok (yalnız boşluktan oluşan ad tabloda varsa geçerli bir addır).
- Adı geçen sütunların her hücresi ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` ile eşleşir (nokta ayraç; `-0` sıfırdır; boş hücre, boşluk, `+`, virgül, üs gösterimi geçersizdir). Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır.
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yok).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Ölçüler yalnız örnektir; beceri bir konteyner tipini tanımaz.

Örnek 1 (`stack_column` verilmiş): `{"table":{"columns":["id","cl","cw","pl","pw","st"],"rows":[["R1","12032","2352","1200","800","1"],["R2","5898","2352","1200","1000","2"]]},"container_length_column":"cl","container_width_column":"cw","pallet_length_column":"pl","pallet_width_column":"pw","stack_column":"st"}`

- R1: a = ⌊2352/800⌋ = 2, b = ⌊2352/1200⌋ = 1, K = ⌊12032/1200⌋ = 10. M(k) = 2k + ⌊(12032 − 1200k)/800⌋: k = 0…10 için 15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20. En büyük 20, k = 10: boyuna 20, enine 0 → `lengthwise`; S = 1 → 20.
- R2: a = ⌊2352/1000⌋ = 2, b = 1, K = ⌊5898/1200⌋ = 4. M(k) = 2k + ⌊(5898 − 1200k)/1000⌋: k = 0…4 için 5, 6, 7, 8, 9. En büyük 9, k = 4: boyuna 8, enine 1 → `mixed`; S = 2 → 18.

Çıktı `{"ok":true,"result":{"table":{"columns":["id","cl","cw","pl","pw","st","layout","lengthwise_count","crosswise_count","floor_count","pallet_count"],"rows":[["R1","12032","2352","1200","800","1","lengthwise","20","0","20","20"],["R2","5898","2352","1200","1000","2","mixed","8","1","9","18"]]}}}`, çıkış 0.

Örnek 2 (`stack_column` yok, S = 1): `{"table":{"columns":["id","cl","cw","pl","pw"],"rows":[["R3","2400","1200","1200","800"],["R4","2400","2400","1200","1200"],["R5","1000","1000","1200","800"]]},"container_length_column":"cl","container_width_column":"cw","pallet_length_column":"pl","pallet_width_column":"pw"}`

- R3: a = ⌊1200/800⌋ = 1, b = ⌊1200/1200⌋ = 1, K = 2; M = 3, 2, 2 (k = 0, 1, 2). En büyük 3, k = 0 → `crosswise`, boyuna 0, enine 3; 3.
- R4: a = 2, b = 2, K = 2; M = 4, 4, 4. Eşitlikte en büyük k = 2 → boyuna 4, enine 0 → `lengthwise`; 4.
- R5: a = ⌊1000/800⌋ = 1, b = ⌊1000/1200⌋ = 0, K = ⌊1000/1200⌋ = 0; M(0) = ⌊1000/800⌋·0 = 0 → `none`; 0.

Çıktı satırları (girdi hücrelerinden sonra eklenen beş hücre): R3 `["crosswise","0","3","3","3"]`, R4 `["lengthwise","4","0","4","4"]`, R5 `["none","0","0","0","0"]`; çıkış 0.

Geçersiz örnekler (her biri çıkış 2, INVALID_INPUT): `st` `"0"` ya da `"1.5"`; `cl` `"1001"` ile `pl` `"1"` (K = 1001); `pw` `"0"`; `cl` `" 12032"`; `"stack_column": null`; `stack_column` ile `pallet_width_column` aynı sütun; tabloda `layout` adlı sütun bulunması.
