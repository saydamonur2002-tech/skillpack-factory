# erlang-b-channels 0.1.0 sözleşmesi

Görev: her satırda sunulan trafik (Erlang) ve hedef bloklama olasılığından, Erlang B formülüne göre bloklama olasılığı hedefi aşmayan en küçük kanal sayısını ve o kanal sayısındaki bloklama olasılığını bulur, iki yeni sütun olarak en sona ekler. Kaynak: A. K. Erlang, 1917 (kayıplı sistem, Erlang B formülü; kamu malı); ITU-T E.520 (atıf bellekten, doğrulanmadı). Kod kopyalanmaz; yalnız aşağıdaki tanım ve özyineleme kullanılır.

Girdi: `{"table": ortak tablo, "traffic_column": ad, "target_column": ad, "decimals": 0–8 tam sayı, "channels_column": ad, "blocking_column": ad}`; bütün alanlar zorunlu; başka alan yok.

- Zincir: önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Beceri yalnız kanal sayısı adımını yapar.
- Kapsam dışı: Erlang C (bekleme), yeniden deneme (retrial), sonlu kaynak (Engset), taşma trafiği. Çıktı şebeke planlama onayı ya da mühendislik onayı değildir; yalnız formülün sonucudur.
- Hedef bloklama olasılığı satır sütunundan okunur (`target_column`), istekte tek değer olarak verilmez. Gerekçe: farklı hücreler ya da hatlar farklı hizmet düzeyi isteyebilir; tek hedef gerekiyorsa her satıra aynı değer yazılır.
- `traffic_column` ve `target_column` birbirinden farklıdır. `channels_column` ve `blocking_column` birbirinden farklıdır ve tabloda yoktur.
- İstekteki her ad boş olmayan ve en az bir boşluk dışı karakter içeren dizgidir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan ad geçersizdir). Adlar kırpılmaz; karşılaştırma birebir ve harf duyarlıdır.
- `decimals` JSON tam sayısıdır, 0–8 (`4.0`, `"4"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Trafik A: ondalık metin, 0 < A ≤ 1000. Hedef t: ondalık metin, 0 < t < 1 (`0` ve `1` geçersiz). Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boş hücre, boşluklu hücre, virgüllü yazım geçersizdir.
- Tanım: B(0) = 1; B(n) = A·B(n−1) / (n + A·B(n−1)), n ≥ 1. Eşdeğer ve önerilen kesin yol: I(n) = 1/B(n); I(0) = 1, I(n) = 1 + n·I(n−1)/A. Hesap kesin kesirle yapılır (Fraction; kayan nokta yok, yaklaşık logaritma ya da faktöriyel yaklaşımı yok).
- Gereken kanal sayısı N: B(N) ≤ t olan en küçük N ≥ 1 (B(0) = 1 > t olduğundan N ≥ 1). Karşılaştırma kesindir: B(N) ≤ t ⇔ I(N) ≥ 1/t. Eşitlik sağlar (B(N) = t ise N kabul edilir).
- Kanal üst sınırı: N ≤ 2000. n = 1…2000 arasında koşulu sağlayan yoksa girdi geçersizdir. Not: A ≤ 1000 ve t ≥ 0.00000001 (desenin en küçük pozitif değeri) sınırları içinde en kötü durum A = 1000, t = 0.00000001 için N = 1172'dir; bu yüzden N sınırı bu sürümde koruma kuralıdır ve geçerli girdiyle tetiklenemez.
- `channels_column` hücresi N'nin baştaki sıfırsız tam sayı metnidir. `blocking_column` hücresi B(N) kesin değerinin `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanmış, her zaman tam `decimals` kesir basamağıyla yazılmış metnidir (`decimals` 0 ise nokta yazılmaz). Yuvarlanmış değer sıfır olabilir (`0.0000`); negatif sıfır oluşmaz.
- Sonuç sınırı: N ≤ 2000 ve 0 < B(N) ≤ t < 1 olduğundan 32 tam basamak sınırı aşılmaz.
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla, değişmeden; en sona önce `channels_column`, sonra `blocking_column` eklenir. Satırlar birbirinden bağımsızdır; yinelenen hücre kimliği ya da aynı değerli satırlar birleştirilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır (tablo kuralı gereği yine JSON dizgisi olmalıdır).
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir; her hücre JSON dizgisidir; adı geçen girdi sütunları tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı standart gereği `INVALID_JSON` olur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0. Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

Örnek 1 (`decimals` 4):

Girdi:
`{"table":{"columns":["cell","traffic_erl","target_b"],"rows":[["AB-12","0.1","0.1"],["BZ-14","1","0.2"],["HT-21","1","0.19999"],["KM-30","2","0.1"],["CD-31","1.5","0.01"]]},"traffic_column":"traffic_erl","target_column":"target_b","decimals":4,"channels_column":"channels","blocking_column":"blocking"}`

Elle hesap (I(n) = 1 + n·I(n−1)/A, I(0) = 1; koşul I(N) ≥ 1/t):
- AB-12 (A küçük, N = 1 yeterli): A = 1/10, 1/t = 10. I(1) = 1 + 1·1/(1/10) = 11 ≥ 10 → N = 1, B = 1/11 = 0.090909… → `0.0909`.
- BZ-14 (eşitlik sınırı): A = 1, 1/t = 5. I(1) = 2 < 5; I(2) = 1 + 2·2 = 5 ≥ 5 → N = 2, B = 1/5 → `0.2000` (B = t, eşitlik kabul).
- HT-21 (hedef sınırın hemen altında): A = 1, 1/t = 100000/19999 (5'ten biraz büyük). I(2) = 5 < 1/t; I(3) = 1 + 3·5 = 16 ≥ 1/t → N = 3, B = 1/16 = 0.0625 → `0.0625`.
- KM-30 (A tam sayı): A = 2, 1/t = 10. I(1) = 3/2; I(2) = 1 + 2·(3/2)/2 = 5/2; I(3) = 1 + 3·(5/2)/2 = 19/4; I(4) = 1 + 4·(19/4)/2 = 21/2 ≥ 10 → N = 4 (I(3) = 19/4 < 10), B = 2/21 = 0.095238… → `0.0952`.
- CD-31 (A ondalık): A = 3/2, 1/t = 100. I(1) = 5/3; I(2) = 29/9; I(3) = 67/9; I(4) = 563/27; I(5) = 5711/81 (< 100); I(6) = 1 + 6·(5711/81)·(2/3) = 22925/81 (≥ 100) → N = 6, B = 81/22925 = 0.003533… → `0.0035`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["cell","traffic_erl","target_b","channels","blocking"],"rows":[["AB-12","0.1","0.1","1","0.0909"],["BZ-14","1","0.2","2","0.2000"],["HT-21","1","0.19999","3","0.0625"],["KM-30","2","0.1","4","0.0952"],["CD-31","1.5","0.01","6","0.0035"]]}}}`

Örnek 2 (`half_up` yuvarlama, `decimals` 3):

Girdi:
`{"table":{"columns":["cell","traffic_erl","target_b"],"rows":[["HT-21","1","0.19999"]]},"traffic_column":"traffic_erl","target_column":"target_b","decimals":3,"channels_column":"channels","blocking_column":"blocking"}`

Elle hesap: N = 3, B = 1/16 = 0.0625 tam yarıda → `half_up` → `0.063`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["cell","traffic_erl","target_b","channels","blocking"],"rows":[["HT-21","1","0.19999","3","0.063"]]}}}`

Örnek 3 (geçersiz, trafik üst sınırı aşımı): Örnek 2 girdisinde trafik `"1000.01"` → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Trafik `"1000"` geçerlidir (sınır dahil). Hedef `"0"`, `"1"` ya da trafik `"0"` da aynı hatayı verir.
