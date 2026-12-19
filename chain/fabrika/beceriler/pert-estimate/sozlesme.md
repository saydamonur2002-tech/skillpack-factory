# pert-estimate 0.1.0 sözleşmesi

Görev: her satırda iyimser, olası ve kötümser sürelerden PERT beklenen süresini ve standart sapmasını (istenirse varyansını) hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: PERT üç nokta tahmini, te = (o + 4m + p) / 6, σ = (p − o) / 6 (Malcolm, Roseboom, Clark, Fazar 1959, Operations Research; ABD Donanması Özel Projeler Bürosu PERT raporları, kamu malı; atıf bellekten, doğrulanmadı). Kod kopyalanmaz; yalnız bu iki formül uygulanır.

Girdi: `{"table": ortak tablo, "optimistic_column": ad, "most_likely_column": ad, "pessimistic_column": ad, "expected_column": ad, "stdev_column": ad, "variance_column": ad, "decimals": 0–8 tam sayı}`; `variance_column` isteğe bağlıdır, diğerleri zorunludur; başka alan yok.

Not: Hiçbir çıktı hukuki lisans görüşü, sözleşme taahhüdü ya da performans değerlendirmesi değildir.

- Bir satır = bir görev. Birim girdideki birimdir (gün verilirse sonuç gün); birim dönüşümü yoktur.
- o, m, p hücreleri ondalık metin ve ≥ 0 (`-0` sıfırdır ve kabul edilir). Her satırda sayısal değerce o ≤ m ≤ p zorunludur (eşitlik kabul); ihlal bütün girdiyi geçersiz yapar. Boş hücre (`""`), yalnız boşluklu hücre ve metin olmayan hücre geçersizdir.
- te = (o + 4m + p) / 6 ve σ = (p − o) / 6 kesin kesirle (Fraction ya da 100 basamaklı Decimal bağlamı) hesaplanır; kayan nokta kullanılmaz. Varyans σ² = (p − o)² / 36 de kesin kesirden hesaplanır (yuvarlanmış σ'nın karesi alınmaz).
- Her sonuç ayrı ayrı `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `2.25`, `decimals` 1 → `2.3`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). σ = 0 ise `0.00` biçiminde yazılır; `-0` hiçbir zaman yazılmaz.
- Yuvarlanmış bir sonuç 32 tam basamağı aşarsa (ondalık deseni dışına çıkarsa) bütün girdi geçersizdir.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8 aralığındadır ve satır olmasa da doğrulanır.
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla korunur; sona sırasıyla `expected_column`, `stdev_column` ve verilmişse `variance_column` eklenir. Varyans bir kip değil, isteğe bağlı çıktı sütunudur; ad verilmezse sütun yazılmaz.
- Satırsız tablo: yalnız yeni sütun adları eklenir, satır yok.
- Kapsam dışı: toplam satırı, proje ya da kritik yol toplamı, olasılık/güven aralığı, görevler arası bağımlılık. Bunlar zincirde başka becerilerle yapılır (ör. table-group-sum). Çıktı bir süre taahhüdü, sözleşme taahhüdü ya da performans değerlendirmesi değildir.
- Sütun adları birebir dizgi eşitliğiyle ve harf duyarlı eşleşir (`Olasi` ≠ `olasi`), kırpma yapılmaz. İstekteki her sütun adı boş olmayan ve en az bir boşluk dışı karakter içeren metindir; yalnız boşluk (U+0020), sekme, U+000A ya da U+000D karakterlerinden oluşan ad geçersizdir.
- Üç girdi sütunu birbirinden farklıdır ve tabloda vardır. Çıktı sütunları birbirinden farklıdır ve tabloda yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez ve olduğu gibi taşınır (yalnız ortak tablo kuralı gereği her hücre JSON metnidir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Ortak tablo sütunları: `["gorev","iyimser","olasi","kotumser"]`; istekte `"optimistic_column":"iyimser","most_likely_column":"olasi","pessimistic_column":"kotumser","expected_column":"beklenen","stdev_column":"sapma"`.

1. Eşit üç değer (σ 0) ve tam bölünen, `decimals` 2.
   GT-1: o = m = p = 4 → te = (4 + 16 + 4)/6 = 4 → `4.00`; σ = 0/6 → `0.00`.
   GT-2: o 1, m 4, p 7 → te = (1 + 16 + 7)/6 = 24/6 = 4 → `4.00`; σ = 6/6 = 1 → `1.00`.
   Girdi: `{"table":{"columns":["gorev","iyimser","olasi","kotumser"],"rows":[["GT-1","4","4","4"],["GT-2","1","4","7"]]},"optimistic_column":"iyimser","most_likely_column":"olasi","pessimistic_column":"kotumser","expected_column":"beklenen","stdev_column":"sapma","decimals":2}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["gorev","iyimser","olasi","kotumser","beklenen","sapma"],"rows":[["GT-1","4","4","4","4.00","0.00"],["GT-2","1","4","7","4.00","1.00"]]}}}`

2. Yarıya denk gelen yuvarlama, `decimals` 1.
   GT-3: o 1.5, m 2, p 4 → te = (1.5 + 8 + 4)/6 = 13.5/6 = 2.25 → `half_up` → `2.3`; σ = 2.5/6 = 0.41666… → `0.4`.
   Girdi: `{"table":{"columns":["gorev","iyimser","olasi","kotumser"],"rows":[["GT-3","1.5","2","4"]]},"optimistic_column":"iyimser","most_likely_column":"olasi","pessimistic_column":"kotumser","expected_column":"beklenen","stdev_column":"sapma","decimals":1}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["gorev","iyimser","olasi","kotumser","beklenen","sapma"],"rows":[["GT-3","1.5","2","4","2.3","0.4"]]}}}`

3. o = m, `decimals` 0.
   GT-4: o 2, m 2, p 11 → te = (2 + 8 + 11)/6 = 21/6 = 3.5 → `4`; σ = 9/6 = 1.5 → `2` (ikisi de tam yarıda, sıfırdan uzağa).
   Girdi: `{"table":{"columns":["gorev","iyimser","olasi","kotumser"],"rows":[["GT-4","2","2","11"]]},"optimistic_column":"iyimser","most_likely_column":"olasi","pessimistic_column":"kotumser","expected_column":"beklenen","stdev_column":"sapma","decimals":0}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["gorev","iyimser","olasi","kotumser","beklenen","sapma"],"rows":[["GT-4","2","2","11","4","2"]]}}}`

4. Varyanslı çıktı, `"variance_column":"varyans"`, `decimals` 2.
   GT-6: o 3, m 6, p 15 → te = 42/6 = 7 → `7.00`; σ = 12/6 = 2 → `2.00`; σ² = 144/36 = 4 → `4.00`.
   GT-7: o 0, m 1, p 4 → te = 8/6 = 1.3333… → `1.33`; σ = 4/6 = 0.6666… → `0.67`; σ² = 16/36 = 0.4444… → `0.44` (yuvarlanmış σ'nın karesinden değil).
   Girdi: `{"table":{"columns":["gorev","iyimser","olasi","kotumser"],"rows":[["GT-6","3","6","15"],["GT-7","0","1","4"]]},"optimistic_column":"iyimser","most_likely_column":"olasi","pessimistic_column":"kotumser","expected_column":"beklenen","stdev_column":"sapma","variance_column":"varyans","decimals":2}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["gorev","iyimser","olasi","kotumser","beklenen","sapma","varyans"],"rows":[["GT-6","3","6","15","7.00","2.00","4.00"],["GT-7","0","1","4","1.33","0.67","0.44"]]}}}`

5. Geçersiz sıra (o > m).
   Girdi: `{"table":{"columns":["gorev","iyimser","olasi","kotumser"],"rows":[["GT-8","6","3","9"]]},"optimistic_column":"iyimser","most_likely_column":"olasi","pessimistic_column":"kotumser","expected_column":"beklenen","stdev_column":"sapma","decimals":2}`
   Çıktı: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

6. Satırsız tablo, `decimals` 2.
   Girdi: `{"table":{"columns":["gorev","iyimser","olasi","kotumser"],"rows":[]},"optimistic_column":"iyimser","most_likely_column":"olasi","pessimistic_column":"kotumser","expected_column":"beklenen","stdev_column":"sapma","decimals":2}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["gorev","iyimser","olasi","kotumser","beklenen","sapma"],"rows":[]}}}`

7. `decimals` metin olarak verilmiş (`"decimals":"2"`): satır olmasa da `INVALID_INPUT`, çıkış 2.
