# cronbach-alpha 0.1.0 sözleşmesi

Görev: satırları katılımcı, seçilen sütunları madde olan ortak tablodan Cronbach alfa iç tutarlılık katsayısını hesaplar ve tek satırlık bir tablo döndürür. Kaynak: Cronbach, L. J. (1951), "Coefficient alpha and the internal structure of tests", Psychometrika 16 (atıf bellekten, doğrulanmadı): α = k/(k − 1)·(1 − Σ varyans_i / varyans_toplam). Formül sayısal olgu olarak verilmiştir; makale, ders kitabı ya da istatistik yazılımı belgesi metni ve kodu kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "item_columns": [ad, ...], "decimals": 0–8 tam sayı, "output_column": ad}`; hepsi zorunlu; başka alan yok.

- Zincir yeri: 079-06'da `csv-table-read` → bu beceri → `table-xlsx-write`. Bir satır = bir katılımcı; `item_columns` madde sütunlarıdır.
- `item_columns`: en az 2 öğe, her biri tabloda bulunan bir sütun adı, tekrarsız (aynı ad iki kez geçersiz). Sıra sonucu değiştirmez.
- Madde hücresi: ondalık metin (negatif ve kesirli değer kabul edilir: `-1`, `2.5`). Boş hücre (`""`) ve yalnız boşluklu hücre geçersizdir; eksik veri kapsam dışıdır, beceri satır atmaz ve doldurma yapmaz.
- k = madde sayısı, n = katılımcı (satır) sayısı. n < 2 geçersizdir (satırsız tablo ve tek satır dahil).
- Hesap (kesin kesir): her madde i için kareler toplamı SS_i = Σ(x − x̄_i)² = Σx² − (Σx)²/n; her satırın madde toplamı t için SS_T = Σ(t − t̄)². α = k/(k − 1)·(1 − ΣSS_i / SS_T).
- Varyansın paydası (n ya da n − 1) her varyansta aynı olduğu için oranda sadeleşir; α buna göre değişmez. Bu yüzden payda seçimi bir parametre değildir.
- SS_T = 0 (bütün katılımcıların madde toplamı eşit) geçersizdir. Bu, bütün maddelerin sabit olduğu durumu da kapsar.
- α ≤ 1'dir; bütün maddeler aynıysa α = 1. α negatif olabilir (maddeler ters yönlü) ve alt sınırı yoktur; negatif değer olduğu gibi yazılır, düzeltme ya da kırpma yapılmaz.
- Yazım: α kesin değerden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `0.9165`→`0.917`, `-1.2345`→`-1.235`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. Sonuç 32 tam basamağı aşarsa (çok küçük SS_T ile büyük negatif α) girdi geçersizdir.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Çıkış yeni tablodur, tek satır. Sütunlar sırasıyla: `items` (k), `respondents` (n), `output_column` (α). `items` ve `respondents` ondalıksız tam sayı metnidir. `output_column` boş değil ve `items` ya da `respondents` olamaz; girdi tablosunda bulunması sorun değildir.
- Adlar: birebir dizgi eşitliği, harf duyarlı (`M1` ≠ `m1`), kırpma yok; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz ve geçerli bir addır. Madde listesinde olmayan sütunlar (ör. katılımcı kodu) denetlenmez.
- Belirlenimlilik: kayan nokta yok; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam: tek adım; madde silinirse alfa, standartlaştırılmış alfa, güven aralığı ve eksik veri yöntemleri kapsam dışıdır. Sonuç bilimsel ya da resmî bir sonuç, karar veya tavsiye değildir; yalnız tanımlanan hesaptır (bir eşiğin "yeterli" sayılması kullanıcının kararıdır).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Her satır başlık genişliğindedir; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (k = 3, n = 4, `decimals` 3). m1: 2, 4, 3, 5 → Σ = 14, Σx² = 54, SS = 54 − 196/4 = 5. m2: 3, 4, 2, 4 → Σ = 13, Σx² = 45, SS = 45 − 169/4 = 11/4. m3: 3, 4, 3, 5 → Σ = 15, Σx² = 59, SS = 59 − 225/4 = 11/4. Satır toplamları 8, 12, 8, 14 → Σ = 42, Σt² = 468, SS_T = 468 − 1764/4 = 27. α = 3/2·(1 − (21/2)/27) = 3/2·11/18 = 11/12 = 0.91666… → `0.917`.

```json
{"table":{"columns":["kod","m1","m2","m3"],"rows":[["KT-1","2","3","3"],["KT-2","4","4","4"],["KT-3","3","2","3"],["KT-4","5","4","5"]]},"item_columns":["m1","m2","m3"],"decimals":3,"output_column":"alfa"}
```
```json
{"ok":true,"result":{"table":{"columns":["items","respondents","alfa"],"rows":[["3","4","0.917"]]}}}
```

Örnek 2 (negatif alfa, `decimals` 2). s1: 1, 5, 3 → Σ = 9, Σx² = 35, SS = 35 − 81/3 = 8. s2: 5, 1, 4 → Σ = 10, Σx² = 42, SS = 42 − 100/3 = 26/3. Satır toplamları 6, 6, 7 → Σ = 19, Σt² = 121, SS_T = 121 − 361/3 = 2/3. α = 2·(1 − (50/3)/(2/3)) = 2·(1 − 25) = −48 → `-48.00`.

```json
{"table":{"columns":["kod","s1","s2"],"rows":[["KT-7","1","5"],["KT-8","5","1"],["KT-9","3","4"]]},"item_columns":["s1","s2"],"decimals":2,"output_column":"alfa"}
```
```json
{"ok":true,"result":{"table":{"columns":["items","respondents","alfa"],"rows":[["2","3","-48.00"]]}}}
```

Örnek 3 (aynı iki madde, kesirli hücre, `decimals` 2). Her madde: 2.5, 4, 3 → Σ = 9.5, Σx² = 31.25, SS = 31.25 − 90.25/3 = 7/6. Satır toplamları 5, 8, 6 → Σ = 19, Σt² = 125, SS_T = 125 − 361/3 = 14/3. α = 2·(1 − (7/3)/(14/3)) = 2·(1/2) = 1 → `1.00`.

```json
{"table":{"columns":["kod","a","b"],"rows":[["KT-14","2.5","2.5"],["KT-16","4","4"],["KT-17","3","3"]]},"item_columns":["a","b"],"decimals":2,"output_column":"alfa"}
```
```json
{"ok":true,"result":{"table":{"columns":["items","respondents","alfa"],"rows":[["2","3","1.00"]]}}}
```

Geçersiz örnekler: satırlar `["KT-7","1","4"]`, `["KT-8","4","1"]` (toplamlar 5 ve 5, SS_T = 0); tek satır (n = 1); satırsız tablo; `item_columns` `["s1"]` ya da `["s1","s1"]`; boş madde hücresi; `output_column` `"items"`; `decimals` 9; fazladan bir alan.
