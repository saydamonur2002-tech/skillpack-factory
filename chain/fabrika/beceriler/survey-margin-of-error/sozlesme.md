# survey-margin-of-error 0.1.0 sözleşmesi

Görev: her satırı bir kategori ve sayısı olan ortak tabloda, her kategorinin payını ve bu payın hata payını (yüzde puan olarak) hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: basit rastgele örneklemede oran için normal yaklaşımlı hata payı z·√(p(1−p)/n) ve sonlu evren düzeltmesi √((N−n)/(N−1)); kamu malı eşdeğer olarak ABD hükümeti eserleri: U.S. Census Bureau örneklem doğruluğu (accuracy of the data) belgeleri ve NIST/SEMATECH e-Handbook of Statistical Methods (atıf bellekten, doğrulanmadı). Formül sayısal olgu olarak verilmiştir; kitap, yazılım belgesi ya da tablo metni ve kodu kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "count_column": ad, "z": ondalık metin, "population": tam sayı, "decimals": 0–8 tam sayı, "proportion_column": ad, "margin_column": ad}`; `population` isteğe bağlıdır, diğer alanlar zorunludur; başka alan yok.

- Zincir yeri: 079-01'de `csv-table-read` → `table-group-count` → bu beceri → `table-xlsx-write`. Bir satır = bir kategori; `count_column` o kategorideki yanıt sayısıdır. Beceri güven düzeyinden z türetmez: z, kullanıcının seçtiği güven düzeyinin kritik değeridir ve istekte ondalık metin olarak verilir (ör. `"1.96"`). Ters normal dağılım hesaplanmaz.
- Sayı hücresi: ondalık metin, tam sayı değerli ve ≥ 0 (`12.0` tam sayıdır ve 12 sayılır, `-0` sıfırdır, `12.4`, `-3`, `""`, `" 12"` geçersiz).
- `z`: ondalık metin ve > 0 (`"0"`, `"-0"`, `"-1.96"` geçersiz). JSON sayısı (`1.96`) geçersizdir; metin olmalıdır.
- `population` (N): JSON tam sayısı (`true`, `2500.0`, `"2500"` geçersiz), 2 ≤ N ≤ 10^32 − 1. Verilmezse evren sonsuz sayılır ve düzeltme uygulanmaz.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); iki çıkış sütununa da uygulanır.
- n = sayı sütununun bütün satırlardaki toplamı. n = 0 geçersizdir (bütün sayılar 0 ya da satırsız tablo). `population` verilmişse n > N geçersizdir; n = N geçerlidir ve düzeltme 0 olduğundan her hata payı 0 olur.
- Her satırda p = sayı / n (kesin kesir). Pay sütunu = 100·p, yani yüzde (0–100); hata payı sütunu yüzde puandır: M = 100·z·√(p(1−p)/n)·D, D = √((N−n)/(N−1)) (N yoksa D = 1). Oran (0–1) yazılmaz; ikisi de yüzde biçimindedir.
- Pay: 100·p kesin hesaplanır, `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `12.125`→`12.13`). Payların toplamı yuvarlama yüzünden 100'den sapabilir; düzeltme yapılmaz.
- Hata payının karekökü kesin yuvarlanır, kayan nokta, Decimal karekökü, kuvvet ya da logaritma kullanılmaz. Q = M² = 10000·z²·p(1−p)/n·(N−n)/(N−1) (N yoksa son çarpan yok) kesin kesirdir. h = ½·10^−d (d = `decimals`). Yazılan değer m, 10^−d katı olan ve (m − h)² ≤ Q < (m + h)² koşulunu sağlayan tek negatif olmayan sayıdır. Tam eşitlik (√Q tam olarak m − h, yani yarı) yukarıya, m'ye gider: bu `half_up` kuralıdır. Q = 0 ise m = 0.
- Eşdeğer tam sayı biçimi: T = 4·10^(2d)·Q; m = k·10^−d, k ≥ 0 ve (2k − 1)² ≤ T < (2k + 1)² (k = 0 için alt sınır yok). k, r = ⌊√T⌋ (T'nin tam kısmının tam sayı karekökü, isqrt) alınarak k = ⌊(r + 1)/2⌋ ile bulunur.
- Yazım: iki çıkış değeri her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. Sonuç 32 tam basamağı aşarsa (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$` dışına çıkarsa, ör. çok büyük z) girdi geçersizdir.
- Sütun sırası: girdi sütunları aynen, sonra `proportion_column`, sonra `margin_column`. Satır sırası ve diğer hücreler değişmez.
- Adlar: sütun adları birebir dizgi eşitliğiyle eşleşir; harf duyarlıdır (`Sayi` ≠ `sayi`), kırpma yapılmaz; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz ve geçerli bir addır. `count_column` tabloda vardır; `proportion_column` ve `margin_column` boş olmayan, birbirinden farklı ve tabloda bulunmayan adlardır.
- Kategori sütunu ya da adı geçmeyen başka sütunlar denetlenmez ve olduğu gibi kopyalanır; aynı kategori adı iki satırda geçse bile beceri birleştirme yapmaz, her satır kendi sayısıyla hesaplanır.
- Satırsız tablo: n = 0 olduğundan geçersizdir.
- Belirlenimlilik: hesap baştan sona kesin kesirdir; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam: tek adım; z seçimi, tasarım etkisi, ağırlıklı örneklem ve küçük örneklem düzeltmeleri kapsam dışıdır. Sonuç bilimsel ya da resmî bir sonuç, karar veya tavsiye değildir; yalnız tanımlanan hesaptır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Her satır başlık genişliğindedir; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (düzeltmesiz). n = 100. Evet: p = 3/5, p(1−p) = 6/25; Q = 10000·3.8416·(6/25)/100 = 57624/625; d = 2, T = 40000·Q = 3687936; 1919² = 3682561 ≤ 3687936 < 1921² = 3690241, k = 960 → `9.60`. Hayir: p(1−p) aynı, `9.60`.

```json
{"table":{"columns":["cevap","sayi"],"rows":[["Evet","60"],["Hayir","40"]]},"count_column":"sayi","z":"1.96","decimals":2,"proportion_column":"oran_yuzde","margin_column":"hata_payi_yuzde"}
```
```json
{"ok":true,"result":{"table":{"columns":["cevap","sayi","oran_yuzde","hata_payi_yuzde"],"rows":[["Evet","60","60.00","9.60"],["Hayir","40","40.00","9.60"]]}}}
```

Örnek 2 (sonlu evren düzeltmeli). n = 100, N = 2500; D² = 2400/2499 = 800/833. A: p = 3/10, p(1−p) = 21/100; Q = 10000·3.8416·(21/100)/100·800/833 = 32928/425; T = 40000·Q = 52684800/17; 1759² = 3094081 ≤ 52684800/17 < 1761² = 3101121, k = 880 → `8.80` (düzeltmesiz `8.98` olurdu). B: aynı p(1−p), `8.80`.

```json
{"table":{"columns":["bolge","sayi"],"rows":[["A","30"],["B","70"]]},"count_column":"sayi","z":"1.96","population":2500,"decimals":2,"proportion_column":"oran_yuzde","margin_column":"hata_payi_yuzde"}
```
```json
{"ok":true,"result":{"table":{"columns":["bolge","sayi","oran_yuzde","hata_payi_yuzde"],"rows":[["A","30","30.00","8.80"],["B","70","70.00","8.80"]]}}}
```

Örnek 3 (p = 0 olan satır). n = 60. Evet: p = 3/4, p(1−p) = 3/16; Q = 10000·3.8416·(3/16)/60 = 2401/20; d = 1, T = 400·Q = 48020; 219² = 47961 ≤ 48020 < 221² = 48841, k = 110 → `11.0`. Hayir: p = 1/4, aynı değer. Kararsiz: p = 0, Q = 0 → `0.0`.

```json
{"table":{"columns":["cevap","sayi"],"rows":[["Evet","45"],["Hayir","15"],["Kararsiz","0"]]},"count_column":"sayi","z":"1.96","decimals":1,"proportion_column":"oran_yuzde","margin_column":"hata_payi_yuzde"}
```
```json
{"ok":true,"result":{"table":{"columns":["cevap","sayi","oran_yuzde","hata_payi_yuzde"],"rows":[["Evet","45","75.0","11.0"],["Hayir","15","25.0","11.0"],["Kararsiz","0","0.0","0.0"]]}}}
```

Örnek 4 (kökte tam yarı). n = 10000, p = 1/2, p(1−p) = 1/4; Q = 10000·6.25·(1/4)/10000 = 25/16, √Q = 1.25 tam yarı; d = 1, T = 400·Q = 625; 25² = 625 ≤ 625 < 27² = 729, k = 13 → `1.3` (yukarı).

```json
{"table":{"columns":["cevap","sayi"],"rows":[["Evet","5000"],["Hayir","5000"]]},"count_column":"sayi","z":"2.5","decimals":1,"proportion_column":"oran_yuzde","margin_column":"hata_payi_yuzde"}
```
```json
{"ok":true,"result":{"table":{"columns":["cevap","sayi","oran_yuzde","hata_payi_yuzde"],"rows":[["Evet","5000","50.0","1.3"],["Hayir","5000","50.0","1.3"]]}}}
```

Kısa sınır notları: tek satırlı tabloda p = 1 ve hata payı 0'dır (`decimals` 2 → `100.00`, `0.00`). Örnek 2'de `population` 100 verilirse n = N, hata payları `0.00`. Geçersiz örnekler: `population` 99 (n > N), `population` 1, bütün sayılar `"0"`, sayı `"12.4"`, `z` `"0"`, `decimals` 9, `proportion_column` tabloda zaten var, iki çıkış adı aynı, fazladan bir alan.
