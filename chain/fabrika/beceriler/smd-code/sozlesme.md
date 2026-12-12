# smd-code 0.1.0 sözleşmesi

Görev: her satırda SMD direnç üzerindeki işaret kodunu (3 haneli, 4 haneli, R gösterimli ya da EIA-96) ohm değerine çevirir ve değeri tek yeni sütun olarak en sona ekler. Kaynak: 3 ve 4 haneli kod ile R gösterimi, "anlamlı rakamlar + on üssü, R ondalık noktanın yeri" tanımıdır; ABD askeri belgelerinde (ör. MIL-PRF-55342 yüzey montaj direnç parça numarasındaki direnç gösterimi; ABD hükümeti belgesi, kamu malı) aynı tanım kullanılır. EIA-96 kodundaki 01–96 değerleri E96 serisidir ve her biri 100 × 10^((k − 1)/96) değerinin tam sayıya `half_up` yuvarlanmasına eşittir (matematiksel tanım; aşağıdaki tablonun 96 değeri bu formülle birebir doğrulanmıştır). EIA-96 harf çarpanları yaygın yayımlanmış eşlemedir. Telifli standart metninden tablo kopyalanmamıştır; tablolar bu sözleşmenin normatif parçasıdır.

Girdi: `{"table": ortak tablo, "code_column": ad, "output_column": ad}`; üç alanın hepsi zorunlu, başka alan yok. `code_column` tabloda vardır; `output_column` tabloda yoktur.

## Anlam ve kapsam

- Bir satır = bir direnç kodu. Kod türü bir parametreyle seçilmez; yalnız kodun biçiminden, aşağıdaki sırayla belirlenir.
- Kapsam dışı: milliohm gösterimi (`4m7`, `L` harfli kodlar), alt çizgi ya da üst çizgili (hassas) işaretler, tek karakterli `0` atlama kodu, kondansatör kodları, tolerans çıkarımı (EIA-96 %1 kabul edilmez, tolerans yazılmaz), değerin E serisine uygunluk denetimi.

## Biçim tanıma (normatif, ilk eşleşen kural uygulanır)

Kod hücresi birebir okunur: kırpma ve harf dönüştürme yoktur, harfler yalnız büyük harftir. `0`–`9` ASCII rakamdır.

1. **EIA-96**: tam 3 karakter; ilk ikisi rakam, üçüncüsü `Z Y R X S A B H C D E F` harflerinden biri. İlk iki rakamın oluşturduğu k sayısı 01 ≤ k ≤ 96 olmalıdır; değilse (`00A`, `97B`, `99R`) kod geçersizdir ve başka biçime düşülmez.
2. **R gösterimi**: 3 ya da 4 karakter; tam bir `R`, geri kalanı rakam, en az bir rakam. Kural 1'e uyan kod buraya gelmez: 3 karakterli ve `R` ile biten kod (`47R`, `10R`) her zaman EIA-96 okunur; R gösterimiyle 47 Ω yazmak için 4 karakter kullanılır (`47R0`). `R` başta, ortada ya da 4 karakterli kodun sonunda olabilir (`R47`, `4R7`, `R005`, `10R0`, `470R`).
3. **3 haneli**: tam 3 rakam.
4. **4 haneli**: tam 4 rakam.
5. Başka her şey geçersizdir: boş hücre (`""`), yalnız boşluklu ya da boşluk içeren hücre (`" 472"`, `"472 "`), küçük harf (`4r7`, `01c`), tabloda olmayan harf (`47G`, `47M`), iki `R` (`4RR`, `R4R7`), yalnız `R`, 1, 2 ya da 5+ karakter (`47`, `47000`), `+`, `-`, `.`, `,` gibi işaretler (`4.7`).

## EIA-96 değer tablosu (normatif, kod k → anlamlı değer)

| k | değer | k | değer | k | değer | k | değer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 100 | 25 | 178 | 49 | 316 | 73 | 562 |
| 02 | 102 | 26 | 182 | 50 | 324 | 74 | 576 |
| 03 | 105 | 27 | 187 | 51 | 332 | 75 | 590 |
| 04 | 107 | 28 | 191 | 52 | 340 | 76 | 604 |
| 05 | 110 | 29 | 196 | 53 | 348 | 77 | 619 |
| 06 | 113 | 30 | 200 | 54 | 357 | 78 | 634 |
| 07 | 115 | 31 | 205 | 55 | 365 | 79 | 649 |
| 08 | 118 | 32 | 210 | 56 | 374 | 80 | 665 |
| 09 | 121 | 33 | 215 | 57 | 383 | 81 | 681 |
| 10 | 124 | 34 | 221 | 58 | 392 | 82 | 698 |
| 11 | 127 | 35 | 226 | 59 | 402 | 83 | 715 |
| 12 | 130 | 36 | 232 | 60 | 412 | 84 | 732 |
| 13 | 133 | 37 | 237 | 61 | 422 | 85 | 750 |
| 14 | 137 | 38 | 243 | 62 | 432 | 86 | 768 |
| 15 | 140 | 39 | 249 | 63 | 442 | 87 | 787 |
| 16 | 143 | 40 | 255 | 64 | 453 | 88 | 806 |
| 17 | 147 | 41 | 261 | 65 | 464 | 89 | 825 |
| 18 | 150 | 42 | 267 | 66 | 475 | 90 | 845 |
| 19 | 154 | 43 | 274 | 67 | 487 | 91 | 866 |
| 20 | 158 | 44 | 280 | 68 | 499 | 92 | 887 |
| 21 | 162 | 45 | 287 | 69 | 511 | 93 | 909 |
| 22 | 165 | 46 | 294 | 70 | 523 | 94 | 931 |
| 23 | 169 | 47 | 301 | 71 | 536 | 95 | 953 |
| 24 | 174 | 48 | 309 | 72 | 549 | 96 | 976 |

## EIA-96 çarpan harfleri (normatif)

| Harf | Çarpan |
| --- | --- |
| Z | 0.001 |
| Y, R | 0.01 |
| X, S | 0.1 |
| A | 1 |
| B, H | 10 |
| C | 100 |
| D | 1000 |
| E | 10000 |
| F | 100000 |

## Hesap (satır başına, kesin ondalık; kayan nokta yok, yuvarlama yok)

- EIA-96: ohm = tablo değeri(k) × harf çarpanı. Aralık `0.1` (`01Z`) – `97600000` (`96F`).
- R gösterimi: `R` ondalık nokta yerine konur, ortaya çıkan ondalık sayının değeridir (`R` başta ise önüne `0` konur): `4R7` = 4.7, `R47` = 0.47, `R005` = 0.005, `47R0` = 47, `470R` = 470, `0R0` = 0. Öndeki sıfırlar değeri değiştirmez (`04R7` = 4.7).
- 3 haneli `abc`: ohm = (10a + b) × 10^c; c = 0–9'un hepsi düz on üssüdür (8 ve 9'a ×0.01, ×0.1 gibi özel anlam verilmez). Öndeki sıfır geçerlidir (`010` = 1 × 10⁰ = 1; `000` = 0).
- 4 haneli `abcd`: ohm = (100a + 10b + c) × 10^d; d = 0–9 düz on üssü (`0000` = 0, `0100` = 10).
- Sonuç kesindir; yuvarlama yoktur. Değer aralığı 0 – 999000000000 (`9999`), en çok 3 kesir basamağı (`R001`); hiçbir geçerli kod 32 tam ya da 8 kesir basamağı sınırına ulaşmaz, bu becerinin bu sınırdan doğan ayrı bir hatası yoktur.
- Yazım: en kısa ondalık biçim; sondaki kesir sıfırları ve boş kalan nokta atılır (`10.00`→`10`, `0.470`→`0.47`), sıfır `0` yazılır (`0.000`, `-0` yazılmaz), üs gösterimi, binlik ayırıcı, birim ya da önek yoktur (`4700`, `4.7k` değil).

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `output_column`. Satır sayısı ve sırası değişmez. Satırlar bağımsızdır; aynı kodun birden çok satırda geçmesi sorun değildir, tekilleştirme yapılmaz (bu becerinin anahtar sütunu yoktur). Kod türü ayrı sütun olarak yazılmaz.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır.

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir (`output_column` dahil). `code_column` ve `output_column` boş olmayan JSON metnidir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- `code_column` sütununda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (dört biçim):

Girdi: `{"table":{"columns":["ref","kod"],"rows":[["R1","472"],["R2","4702"],["R3","4R7"],["R4","R47"],["R5","01C"],["R6","68X"]]},"code_column":"kod","output_column":"ohm"}`

Hesap: R1 3 haneli: 47 × 10² = 4700. R2 4 haneli: 470 × 10² = 47000. R3 R gösterimi: 4.7. R4 R gösterimi: 0.47. R5 EIA-96: k = 01 → 100, C → ×100 = 10000. R6 EIA-96: k = 68 → 499, X → ×0.1 = 49.9.

Çıktı: `{"ok":true,"result":{"table":{"columns":["ref","kod","ohm"],"rows":[["R1","472","4700"],["R2","4702","47000"],["R3","4R7","4.7"],["R4","R47","0.47"],["R5","01C","10000"],["R6","68X","49.9"]]}}}`

Örnek 2 (`R` ile biten 3 karakter EIA-96'dır; sıfırlar, yinelenen kod, sınırlar):

Girdi: `{"table":{"columns":["kod","not"],"rows":[["47R",""],["47R0",""],["000","atlama"],["96F",""],["01Z",""],["R005",""],["9999",""],["47R",""]]},"code_column":"kod","output_column":" "}`

Hesap: `47R` EIA-96: k = 47 → 301, R → ×0.01 = 3.01 (47 Ω değil). `47R0` R gösterimi: 47.0 → `47`. `000`: 00 × 10⁰ = 0. `96F`: 976 × 100000 = 97600000 (en büyük EIA-96). `01Z`: 100 × 0.001 = 0.100 → `0.1` (en küçük EIA-96). `R005`: 0.005. `9999`: 999 × 10⁹ = 999000000000 (en büyük değer). Son satır ilk satırın aynısıdır, aynı sonuç. Çıkış sütun adı yalnız boşluktur ve geçerlidir.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","not"," "],"rows":[["47R","","3.01"],["47R0","","47"],["000","atlama","0"],["96F","","97600000"],["01Z","","0.1"],["R005","","0.005"],["9999","","999000000000"],["47R","","3.01"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de herhangi bir `kod` hücresi `4r7` ya da `01c` (küçük harf), `97A` ya da `00B` ya da `99R` (k aralık dışı; R gösterimine düşülmez), `47G` (harf tabloda yok), `4RR` (iki R), `R`, `47`, `47000`, `4.7`, `" 472"` ya da `""` ise; ya da `output_column` `"kod"` (tabloda var) veya `code_column` tabloda olmayan bir adsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
