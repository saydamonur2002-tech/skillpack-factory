# thread-dimensions 0.1.0 sözleşmesi

Görev: her satırda metrik ISO diş anma çapı ve hatvesinden temel profil ölçülerini (H, böğür çapı, diş dibi çapı, kılavuz matkap çapı) hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: ISO 68-1 metrik temel profil formülleri (H = (√3/2)·P, d2 = D2 = d − (3/4)·H, d1 = D1 = d − (5/4)·H); kamu malı eşdeğeri ABD federal vida dişi standardı FED-STD-H28/21 (metrik M profili, ABD hükümeti belgesi). Kılavuz matkap çapı d − P, yaygın %100'e yakın diş yüksekliği yaklaşımıdır. Yalnız formül alınmıştır; tablo kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "diameter_column": ad, "pitch_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunludur; iki sütun adı birbirinden farklıdır; başka alan yok. Birim milimetredir (anma çapı d ve hatve P aynı birimde; sonuç da o birimde); birim dönüşümü yoktur.

- Katsayılar sabit ondalıktır (√3 katlarının 30 kesir basamağına `half_up` yuvarlanmış hali; başka basamak sayısı kullanılmaz):
  - kH = `0.866025403784438646763723170753` (√3/2)
  - k2 = `0.649519052838328985072792378065` (3√3/8 = (3/4)·(√3/2))
  - k1 = `1.082531754730548308454653963441` (5√3/8 = (5/4)·(√3/2))
- Hesap (kesin Decimal çarpma/çıkarma; her ölçü kendi katsayısıyla doğrudan girdiden hesaplanır, yuvarlanmış H'den türetilmez):
  - `H` = kH·P (temel üçgen yüksekliği)
  - `d2` = d − k2·P (böğür çapı; temel profilde d2 = D2)
  - `d1` = d − k1·P (temel profil diş dibi çapı; temel profilde d1 = D1. ISO 965 dış diş dibi yarıçaplı d3 kapsam dışıdır)
  - `tap_drill` = d − P (kılavuz matkap çapı)
- Her kesin değer `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `9.25`→`9.3`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; sıfır `0`, `0.00` gibi, `-0` yazılmaz). Dört sütun aynı `decimals` değerini kullanır.
- Değerler: d > 0, P > 0 ve kesin d1 = d − k1·P > 0 (yuvarlamadan önce sınanır; d − k1·P ≤ 0 olan satır geçersizdir). Bu koşul d2 > 0 ve d − P > 0 sonucunu da verir. Anma çapı ile hatvenin ISO 261 standart serisinde bulunması denetlenmez; formül her pozitif çifte uygulanır.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Çıkış: `{"table": ortak tablo}`; sütunlar girdi sütunları aynı sırayla, sonra sabit adlarla `H`, `d2`, `d1`, `tap_drill` (bu sırada, harf duyarlı); satırlar girdi sırasıyla; diğer hücreler birebir korunur. Bu dört addan biri girdi tablosunda varsa girdi geçersizdir (`h`, `D2` gibi harf farkı olan adlar çakışma sayılmaz). Satırsız tablo: yalnız dört sütun adı eklenir, satır yoktur.
- Sonuçlar girdiden büyük olamaz (H < P, d2 < d, d1 < d, d − P < d); 32 tam basamak sınırı girdi deseniyle sağlanır, yine de yuvarlanmış bir sonuç ondalık desene uymazsa girdi geçersizdir.
- Adlar: boş olmayan JSON dizgileridir; kırpma yapılmaz, harf duyarlıdır; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve tabloda birebir aranır. Verilen sütun adları tabloda vardır.
- Boş hücre (`""`) ya da yalnız boşluk içeren hücre adı geçen sütunlarda ondalık desene uymadığı için geçersizdir. `M10x1.5` gibi gösterim ayrıştırılmaz; d ve P ayrı sütunlarda sayı olarak verilir.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo şemasındaki "her hücre JSON dizgisi" kuralı uygulanır). Aynı anma ölçüsünün birden çok satırda geçmesi serbesttir; satırlar bağımsız hesaplanır, anahtar teklik denetimi yoktur.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; başta/sonda boşluk, `+`, üs gösterimi, virgül geçersiz; `-0` sıfırdır).
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Girdi JSON'unda yinelenen anahtar standart gereği `INVALID_JSON` hatasıdır (bu becerinin kuralı değildir).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnekler (elle hesaplı):

1. Kaba diş, `decimals` 3. Girdi: `{"table":{"columns":["designation","d","P"],"rows":[["M10","10","1.5"],["M6","6","1"],["M3","3","0.5"]]},"diameter_column":"d","pitch_column":"P","decimals":3}`.
   Hesap (M10×1.5): H = kH·1.5 = 1.2990381056766579701455847561295 → `1.299`; d2 = 10 − 0.9742785792574934776091885670975 = 9.0257214207425065223908114329025 → `9.026`; d1 = 10 − 1.6237976320958224626819809451615 = 8.3762023679041775373180190548385 → `8.376`; d − P = 8.5 → `8.500`.
   M6×1: H 0.866025403784438646763723170753 → `0.866`; d2 5.350480947161671014927207621935 → `5.350`; d1 4.917468245269451691545346036559 → `4.917`; `5.000`.
   M3×0.5: H 0.4330127018922193233818615853765 → `0.433`; d2 2.6752404735808355074636038109675 → `2.675`; d1 2.4587341226347258457726730182795 → `2.459`; `2.500`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["designation","d","P","H","d2","d1","tap_drill"],"rows":[["M10","10","1.5","1.299","9.026","8.376","8.500"],["M6","6","1","0.866","5.350","4.917","5.000"],["M3","3","0.5","0.433","2.675","2.459","2.500"]]}}}`, çıkış 0.
2. Yarım yuvarlama ve sınır, `decimals` 1 ve 4.
   - `{"table":{"columns":["d","P"],"rows":[["10.25","1"]]},"diameter_column":"d","pitch_column":"P","decimals":1}` → H 0.866… → `0.9`; d2 9.600480947… → `9.6`; d1 9.167468245… → `9.2`; d − P = 9.25 → `9.3` (half_up; half_even `9.2` verirdi). Çıktı: `{"ok":true,"result":{"table":{"columns":["d","P","H","d2","d1","tap_drill"],"rows":[["10.25","1","0.9","9.6","9.2","9.3"]]}}}`.
   - d = `1`, P = `0.92`, `decimals` 4: d1 = 1 − 0.99592921435210444377828164636572 = 0.00407078564789555622171835363428 > 0 → geçerli; H `0.7967`, d2 `0.4024`, d1 `0.0041`, tap_drill `0.0800`.
   - d = `1`, P = `0.93`: d1 = 1 − 1.00675453189941… < 0 → INVALID_INPUT, çıkış 2.
3. Satırsız: `{"table":{"columns":["d","P"],"rows":[]},"diameter_column":"d","pitch_column":"P","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["d","P","H","d2","d1","tap_drill"],"rows":[]}}}`. Tabloda `H` adlı sütun varsa (satırsız olsa da) → INVALID_INPUT.
