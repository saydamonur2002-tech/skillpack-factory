# tender-threshold-value 0.1.0 sözleşmesi

Görev: her satırı bir teklif olan tablodan, yaklaşık maliyet ve istekte verilen katsayılarla yapım işi ihalesinin aşırı düşük teklif sınır değerini (SD) hesaplar ve her satıra SD'yi ve teklifin kesin SD'nin altında olup olmadığını gösteren etiketi iki yeni sütun olarak en sona ekler. Kaynak: Türkiye'de yapım işleri ihalelerinde kamu ihale mevzuatıyla belirlenen aşırı düşük teklif sınır değeri yöntemi (kamuya açık mevzuat); atıf bellekten, doğrulanmadı; yürürlükteki mevzuatla karşılaştırılmalı. Adımlar ve formüller bu sözleşmenin kendi sözleriyle, sayısal olgu olarak verilir; mevzuat metni, Kamu İhale Kurumu tebliği, kılavuz ya da yazılım belgesinden metin, tablo ya da kod kopyalanmamıştır.

Kapsam: beceri yalnız bu sayısal adımı yapar. Hiçbir çıktı resmî ihale kararı, hukuki görüş ya da teklif tavsiyesi değildir; bir teklifin aşırı düşük sayılıp sayılmadığına, açıklama istenip istenmeyeceğine ya da ihalenin kime verileceğine idare ve yürürlükteki mevzuat karar verir. Bütün katsayılar (geçerlik oranları, N katsayısı, K'nın parça sınırları ve K formülünün katsayıları) beceride gömülü değildir, her istekte verilir; mevzuatta değişen ya da yanlış hatırlanmış bir değer isteğin değiştirilmesiyle düzeltilir. K formülünün biçimi (aşağıdaki üç parça) sabittir. Kapsam dışı: yerli malı fiyat avantajı, ekonomik açıdan en avantajlı teklif puanlaması, hizmet alımı ihalelerinin sınır değer formülü, teklif geçerliliğinin (belge, teminat, süre) denetimi, açıklama isteme ve açıklamaların değerlendirilmesi, istekli sıralaması. Kip alanı yoktur (standart §3).

## Girdi

```text
{"table": ortak tablo, "bid_column": ad, "estimated_cost": ondalık metin,
 "lower_ratio": ondalık metin, "upper_ratio": ondalık metin, "n_coefficient": ondalık metin,
 "k_rule": {"c_lower": ondalık metin, "c_upper": ondalık metin, "p": ondalık metin, "q": ondalık metin, "r": ondalık metin},
 "decimals": tam sayı, "threshold_column": ad, "flag_column": ad, "low_label": metin, "other_label": metin}
```

- On iki üst düzey alanın hepsi zorunludur, başka alan yok. `k_rule` tam olarak `c_lower`, `c_upper`, `p`, `q`, `r` alanlarını taşıyan nesnedir (eksik ya da fazla alan geçersiz).
- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py), başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün sütunlardaki bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir). Bir satır = bir teklif.
- `bid_column` tabloda vardır. `threshold_column` ve `flag_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki adlar (`bid_column`, `threshold_column`, `flag_column`) ve etiketler (`low_label`, `other_label`) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme ve karşılaştırma birebir dizgi eşitliğidir: harf duyarlıdır (`Teklif` ≠ `teklif`), kırpma ve Unicode normalleştirmesi yapılmaz. Tabloda yalnız boşluktan oluşan bir sütun adı bulunabilir, ama istekte adı geçemez. `low_label` ≠ `other_label` (birebir); etiketler hücreye birebir yazılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır). Boş metin, boşluk içeren metin, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım ve JSON sayısı geçersizdir. Bu desen bütün katsayılara ve teklif hücrelerine uygulanır.
- Katsayı kuralları (satır olmasa da doğrulanır; karşılaştırma sayısal değerle: `1.20` = `1.2`):
  - `estimated_cost` (yaklaşık maliyet, YM) > 0.
  - `lower_ratio` (alt oran, a) > 0; `upper_ratio` (üst oran, b) > a. Örnek değerler `0.40` ve `1.20`.
  - `n_coefficient` (N) > 0. Örnek değerler iş grubuna göre `1.00` ya da `1.20`; beceri iş grubunu bilmez, N'yi istekten alır.
  - `k_rule.c_lower` (c1) > 0; `k_rule.c_upper` (c2) > c1. Örnek değerler `0.60` ve `1.00`.
  - `k_rule.p`, `k_rule.q`, `k_rule.r` ≥ 0. Örnek değerler `3.2`, `0.6`, `1.6`.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `-1`, `9` geçersiz); yalnız SD'nin yazımına uygulanır; satır olmasa da doğrulanır.
- Teklif hücresi ondalık metindir ve > 0'dır (`0`, `-0`, `-100` geçersiz). Boş hücre (`""`) geçersizdir; eksik teklifli satır atlanmaz. Tek bir geçersiz teklif hücresi bütün girdiyi geçersiz yapar; geçerlik aralığı dışında kalacak bir hücre de bu desene ve > 0 kuralına uymak zorundadır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya değişmeden geçer. İstekli kimliği sütunu zorunlu değildir; yinelenen kimlik denetlenmez.
- Aynı tutarlı teklifler (aynı ya da sayısal değerce eşit hücreler, ör. `1000` ile `1000.00`) ayrı teklif sayılır; her biri n'ye, ortalamalara ve sapmaya ayrı girer.
- İstek JSON'unda yinelenen anahtar (üst düzeyde, `table` içinde ya da `k_rule` içinde) çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

## Hesap

Bütün hesap kesin kesirle (Fraction ya da paydaları çarpılmış tam sayılarla) yapılır. Kayan nokta, `math.sqrt`, Decimal karekökü, kuvvetle kök alma ve herhangi bir yaklaşık kök kullanılmaz; σ hiçbir adımda sayı olarak hesaplanmaz.

1. Geçerli teklifler: a × YM ≤ T ≤ b × YM olan teklifler (iki sınır dahil, kesin karşılaştırma). Sayıları n, değerleri T1 … Tn (tablo sırasıyla; sıra sonucu etkilemez).
2. n < 2 ise girdi geçersizdir (örneklem sapması tanımsız). Satırsız tablo n = 0 olduğundan geçersizdir; satırlı ama hiçbir teklifi ya da yalnız bir teklifi aralık içinde olan tablo da geçersizdir.
3. Tort1 = (T1 + … + Tn) / n. di = Ti − Tort1. S = Σ di². V = S / (n − 1) (örneklem varyansı; σ = √V örneklem standart sapmasıdır).
4. σ kümesi: Tort1 − σ ≤ Ti ≤ Tort1 + σ olan geçerli teklifler. Üyelik karekök almadan kesin denetlenir: di² ≤ V, yani tam sayıya indirgenmiş biçimiyle (n − 1) × di² ≤ S. Sınırlar dahildir: di² = V olan teklif kümededir. Tort2 = σ kümesindeki tekliflerin aritmetik ortalaması.
   - Küme n ≥ 2 iken boş olamaz (kanıt): di² değerlerinin en küçüğü ortalamalarını aşamaz, yani min di² ≤ S / n; n ≥ 2 iken S / n ≤ S / (n − 1) = V. O hâlde en küçük di²'yi veren teklif kümededir. Bütün geçerli teklifler eşitse S = 0, V = 0 ve bütün di = 0 olduğundan hepsi kümededir ve Tort2 = Tort1'dir; bu durum geçerlidir. Boş küme için ayrı kural gerekmez.
5. C = Tort2 / YM. Tort2 > 0 ve YM > 0 olduğundan C > 0.
6. K:
   - C < c1 ise K = C;
   - c1 ≤ C ≤ c2 ise K = (p × C − C² − q) / (C + r) (C + r > 0 olduğundan tanımlıdır);
   - C > c2 ise K = 1.
   - Parça sınırları: C = c1 ve C = c2 orta formüle girer. Parçaların sınırda sürekli olması aranmaz (örnek değerlerle C = c1'de orta formül C'den farklı değer verir); beceri formülü yazıldığı gibi uygular.
   - K ≤ 0 çıkarsa (yalnız orta parçada, olağan dışı p, q değerleriyle olabilir) SD pozitif olmaz; girdi geçersizdir.
7. SD = K × Tort2 / (C × N). C = Tort2 / YM olduğundan bu, kesin olarak SD = K × YM / N'ye eşittir (iki yol aynı kesri verir). SD kesin bir pozitif rasyonel sayıdır.

### SD'nin yazılması

- k = `decimals`. Yazılan değer R = ⌊SD × 10^k + 1/2⌋ × 10^−k'dır: kesin SD'nin k basamağa `half_up` yuvarlanmışı (tam yarıda sıfırdan uzağa: `2.125`→`2.13`, `836.5`→`837`).
- Yazım: her zaman tam k kesir basamağıyla (k 0 ise nokta yazılmaz; `940`, `940.00`). Baştaki sıfır yazılmaz; çok küçük SD 0'a yuvarlanırsa `0` ya da `0.00` yazılır (geçerlidir, işaret yine kesin SD ile verilir).
- R'nin tam kısmı 32 basamaktan uzunsa (R ≥ 10^32) girdi geçersizdir. Kesir kısmı her zaman k ≤ 8 basamaktır; yazılan değer ondalık metin desenine uyar.
- Her satırın `threshold_column` hücresi aynı R metnidir.

### İşaret

- Her satır için (geçerlik aralığı dışındakiler dahil): T < kesin SD ise `low_label`, değilse (T ≥ SD) `other_label`. Karşılaştırma yuvarlanmış R ile değil kesin SD ile yapılır; T = SD olan teklif `other_label` alır.
- Tam sayı biçimi: T, YM, N ve K kesir olduğundan T < SD ⇔ T × N < K × YM; paydalar çarpılarak tam sayı karşılaştırmasına indirgenebilir.
- Aralık dışındaki teklifler 1–7. adımlara girmez, ama aynı kuralla işaretlenir (a × YM'nin altındaki teklif çoğunlukla `low_label`, b × YM'nin üstündeki çoğunlukla `other_label` alır; karar her zaman T < SD karşılaştırmasıdır).

### Ara değerler

Tort1, Tort2, C, K ve n çıktıya yazılmaz; aşağıdaki örneklerde yalnız gösterim ve elle doğrulama için verilmiştir. Gerekçe: zincirde sonraki beceriler (`table-filter-rows`, `table-sort-rows`, `table-xlsx-write`) satır başına teklif, SD ve etiket ister; ara değerler satıra ait değildir ve ayrı bir tablo biçimi gerektirirdi.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `threshold_column`, sonra `flag_column`.
- Satır sırası: girdi sırası; girdi hücreleri değişmeden kalır (teklif hücresi `0400` yazılmışsa öyle kalır).
- Satırsız tablo başarı vermez (n = 0, adım 2).
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: on iki alandan biri eksik, fazla alan (ör. `"mode"`, `"domestic_advantage"`), bir ad ya da etiket metin değil, bir katsayı metin değil (JSON sayısı `1.2` dahil), `k_rule` nesne değil ya da beş alanından biri eksik ya da fazla alan taşıyor.
- Ortak tablo kuralı ihlali: `table` nesne değil ya da `columns`/`rows` dışında alan taşıyor, sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, herhangi bir sütunda metin olmayan hücre.
- `bid_column` tabloda yok (harf duyarlı); `threshold_column` ya da `flag_column` tabloda var; `threshold_column` = `flag_column`; istekteki bir ad ya da etiket boş ya da yalnız boşluk; `low_label` = `other_label`.
- Bir katsayı ondalık metin değil; YM ≤ 0; a ≤ 0; b ≤ a; N ≤ 0; c1 ≤ 0; c2 ≤ c1; p, q ya da r < 0.
- `decimals` JSON tam sayısı değil ya da 0–8 dışında.
- Bir teklif hücresi ondalık metin değil (boş metin dahil) ya da ≤ 0.
- Satırsız tablo; geçerli teklif sayısı n < 2.
- K ≤ 0; yazılan SD'nin tam kısmı 32 basamağı aşıyor.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Bütün örneklerde bütün kararlar kesin kesir ve tam sayı karşılaştırmasıyla doğrulanmıştır. İstekli kimlikleri uydurmadır. Örneklerde ortak katsayılar: `"lower_ratio":"0.40","upper_ratio":"1.20","k_rule":{"c_lower":"0.60","c_upper":"1.00","p":"3.2","q":"0.6","r":"1.6"}`.

Örnek 1 (C < c1; σ kümesinden çıkan teklif; T = SD olan teklif; aralık altındaki teklif).

Girdi:

```json
{"table":{"columns":["istekli","teklif"],"rows":[["IS-11","420"],["IS-12","440"],["IS-13","460"],["IS-14","720"],["IS-15","380"]]},"bid_column":"teklif","estimated_cost":"1000","lower_ratio":"0.40","upper_ratio":"1.20","n_coefficient":"1.00","k_rule":{"c_lower":"0.60","c_upper":"1.00","p":"3.2","q":"0.6","r":"1.6"},"decimals":2,"threshold_column":"sinir_deger","flag_column":"durum","low_label":"sinir_alti","other_label":"sinir_ustu"}
```

Elle yol:

- Geçerlik aralığı 400 ≤ T ≤ 1200. IS-15 (380) aralık dışıdır. Geçerli: 420, 440, 460, 720; n = 4.
- Tort1 = 2040 / 4 = 510. d: −90, −70, −50, 210; d²: 8100, 4900, 2500, 44100; S = 59600; V = 59600 / 3.
- σ kümesi ((n − 1) × d² ≤ S, yani 3 × d² ≤ 59600): 24300, 14700, 7500 → içeride; 132300 → 720 dışarıda. Tort2 = (420 + 440 + 460) / 3 = 440.
- C = 440 / 1000 = 11/25; 11/25 < 3/5 (55 < 75) → K = C = 11/25.
- SD = K × Tort2 / (C × N) = 440 / 1 = 440 (kesin). R (k = 2) = `440.00`.
- İşaret: 420 < 440 → `sinir_alti`; 440 < 440 yanlış → `sinir_ustu`; 460, 720 → `sinir_ustu`; 380 < 440 → `sinir_alti` (aralık dışı, hesaba girmedi, yine işaretlendi).

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["istekli","teklif","sinir_deger","durum"],"rows":[["IS-11","420","440.00","sinir_alti"],["IS-12","440","440.00","sinir_ustu"],["IS-13","460","440.00","sinir_ustu"],["IS-14","720","440.00","sinir_ustu"],["IS-15","380","440.00","sinir_alti"]]}}}
```

Örnek 2 (c1 ≤ C ≤ c2, orta formül; aralık üstündeki teklif).

Girdi:

```json
{"table":{"columns":["istekli","teklif"],"rows":[["IS-21","900"],["IS-22","1200"],["IS-23","1300"],["IS-24","1400"],["IS-25","2500"]]},"bid_column":"teklif","estimated_cost":"2000","lower_ratio":"0.40","upper_ratio":"1.20","n_coefficient":"1.00","k_rule":{"c_lower":"0.60","c_upper":"1.00","p":"3.2","q":"0.6","r":"1.6"},"decimals":2,"threshold_column":"sd","flag_column":"isaret","low_label":"ADT","other_label":"-"}
```

Elle yol:

- Geçerlik aralığı 800 ≤ T ≤ 2400. IS-25 (2500) aralık dışıdır. Geçerli: 900, 1200, 1300, 1400; n = 4.
- Tort1 = 4800 / 4 = 1200. d: −300, 0, 100, 200; d²: 90000, 0, 10000, 40000; S = 140000; V = 140000 / 3.
- σ kümesi (3 × d² ≤ 140000): 270000 → 900 dışarıda; 0, 30000, 120000 → içeride. Tort2 = 3900 / 3 = 1300.
- C = 1300 / 2000 = 13/20; 3/5 ≤ 13/20 ≤ 1 (12/20 ≤ 13/20 ≤ 20/20) → orta formül.
- p × C = 16/5 × 13/20 = 832/400; C² = 169/400; q = 240/400; pay = (832 − 169 − 240) / 400 = 423/400. Payda C + r = 13/20 + 32/20 = 9/4. K = 423/400 × 4/9 = 47/100.
- SD = K × Tort2 / (C × N) = (47/100 × 1300) / (13/20) = 611 × 20/13 = 940 (kesin; denetim: K × YM / N = 47/100 × 2000 = 940). R (k = 2) = `940.00`.
- İşaret: 900 < 940 → `ADT` (σ kümesinden çıktı ama geçerli teklif olarak işaretlendi); 1200, 1300, 1400, 2500 → `-`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["istekli","teklif","sd","isaret"],"rows":[["IS-21","900","940.00","ADT"],["IS-22","1200","940.00","-"],["IS-23","1300","940.00","-"],["IS-24","1400","940.00","-"],["IS-25","2500","940.00","-"]]}}}
```

Örnek 3 (C > c2, K = 1; N = 1.20; tam yarı yuvarlama, `decimals` 0; kesirli Tort1).

Girdi:

```json
{"table":{"columns":["istekli","teklif","not"],"rows":[["IS-31","1100",""],["IS-32","1150","ek"],["IS-33","1200",""],["IS-34","1000",""],["IS-36","300",""]]},"bid_column":"teklif","estimated_cost":"1003.8","lower_ratio":"0.40","upper_ratio":"1.20","n_coefficient":"1.20","k_rule":{"c_lower":"0.60","c_upper":"1.00","p":"3.2","q":"0.6","r":"1.6"},"decimals":0,"threshold_column":"sd","flag_column":"isaret","low_label":"alt","other_label":"ust"}
```

Elle yol:

- Geçerlik aralığı 0.40 × 1003.8 = 401.52 ≤ T ≤ 1.20 × 1003.8 = 1204.56. IS-36 (300) aralık dışıdır. Geçerli: 1100, 1150, 1200, 1000; n = 4.
- Tort1 = 4450 / 4 = 2225/2 (1112.5). d: −25/2, 75/2, 175/2, −225/2; d²: 625/4, 5625/4, 30625/4, 50625/4; S = 87500/4 = 21875; V = 21875 / 3.
- σ kümesi (3 × d² ≤ 21875, ya da 4'le çarpılmış 3 × 4d² ≤ 87500): 1875 ve 16875 → 1100, 1150 içeride; 91875 ve 151875 → 1200 ve 1000 dışarıda. Tort2 = 2250 / 2 = 1125.
- C = 1125 / 1003.8 = 1875/1673; 1875 > 1673 → C > 1 → K = 1.
- SD = K × Tort2 / (C × N) = 1125 / (1875/1673 × 6/5) = 1673/2 = 836.5 (kesin; denetim: YM / N = 1003.8 / 1.2 = 836.5).
- R (k = 0): ⌊836.5 + 1/2⌋ = 837 → `837`. (`half_even` 836 verirdi; bu örnek kuralı ayırt eder.)
- İşaret: 1100, 1150, 1200, 1000 ≥ 836.5 → `ust`; 300 < 836.5 → `alt`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["istekli","teklif","not","sd","isaret"],"rows":[["IS-31","1100","","837","ust"],["IS-32","1150","ek","837","ust"],["IS-33","1200","","837","ust"],["IS-34","1000","","837","ust"],["IS-36","300","","837","alt"]]}}}
```

Örnek 4 (sınırlar: tam a × YM'de teklif; σ sınırına tam denk gelen teklifler, (Ti − Tort1)² = V; C tam c1'de, orta formül; irrasyonel olmayan ama sonsuz ondalıklı SD).

Girdi:

```json
{"table":{"columns":["istekli","teklif"],"rows":[["IS-41","400"],["IS-42","600"],["IS-43","800"],["IS-44","390"],["IS-46","1250"]]},"bid_column":"teklif","estimated_cost":"1000","lower_ratio":"0.40","upper_ratio":"1.20","n_coefficient":"1.00","k_rule":{"c_lower":"0.60","c_upper":"1.00","p":"3.2","q":"0.6","r":"1.6"},"decimals":2,"threshold_column":"sd","flag_column":"isaret","low_label":"alt","other_label":"ust"}
```

Elle yol:

- Geçerlik aralığı 400 ≤ T ≤ 1200. IS-41 (400) tam alt sınırdadır ve geçerlidir (sınır dahil). IS-44 (390) ve IS-46 (1250) aralık dışıdır. Geçerli: 400, 600, 800; n = 3.
- Tort1 = 1800 / 3 = 600. d: −200, 0, 200; d²: 40000, 0, 40000; S = 80000; V = 80000 / 2 = 40000.
- σ kümesi: 400 ve 800 için d² = 40000 = V tam eşittir (2 × 40000 = 80000 = S) → sınır dahil olduğundan içeride; 600 içeride. Tort2 = 1800 / 3 = 600.
- C = 600 / 1000 = 3/5 = c1 → orta formül (C = c1 orta parçaya girer).
- p × C = 16/5 × 3/5 = 48/25; C² = 9/25; q = 15/25; pay = 24/25. Payda = 3/5 + 8/5 = 11/5. K = 24/25 × 5/11 = 24/55.
- SD = K × Tort2 / (C × N) = (24/55 × 600) / (3/5) = 4800/11 = 436.3636… (kesin kesir; denetim: 24/55 × 1000 = 4800/11).
- R (k = 2): ⌊480000/11 + 1/2⌋ = ⌊43636.36… + 1/2⌋ = 43636 → `436.36`.
- İşaret (T × 11 < 4800 ile): 400: 4400 < 4800 → `alt`; 600: 6600 → `ust`; 800 → `ust`; 390: 4290 < 4800 → `alt`; 1250 → `ust`.
- Not: 436.36 < kesin SD olduğundan, hesaba girmeyen bir hücre `436.36` olsaydı `alt` alırdı; işaret yazılan R ile değil kesin SD ile verilir.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["istekli","teklif","sd","isaret"],"rows":[["IS-41","400","436.36","alt"],["IS-42","600","436.36","ust"],["IS-43","800","436.36","ust"],["IS-44","390","436.36","alt"],["IS-46","1250","436.36","ust"]]}}}
```

Örnek 5 (geçersiz): Örnek 4'te `rows` `[]` olursa (satırsız tablo, n = 0); yalnız IS-41 ve IS-44 satırları kalırsa (n = 1); bir teklif `""`, `"0"`, `"-0"`, `"1.000,40"`, `" 400"` ya da JSON sayısı `400` olursa; `lower_ratio` `"1.20"` ve `upper_ratio` `"1.2"` olursa (b ≤ a); `n_coefficient` `"0"` olursa; `k_rule.c_upper` `"0.60"` olursa (c2 ≤ c1); `k_rule` `"r"` alanını taşımazsa ya da `"s":"1"` eklenirse; `estimated_cost` JSON sayısı `1000` olursa; `decimals` `9` ya da `"2"` olursa; `threshold_column` `"teklif"` olursa; `threshold_column` = `flag_column` olursa; `low_label` = `other_label` olursa; `bid_column` `"Teklif"` olursa (harf duyarlı); üst düzeye `"mode":"hizmet"` eklenirse; Örnek 2'de `k_rule.q` `"3"` olursa (orta parçada pay 832/400 − 169/400 − 1200/400 < 0, K ≤ 0) çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız SD'yi hesaplar ve satır başına işaretler. Okuma `csv-table-read`, yazma `table-xlsx-write` ile yapılır (077-01 Aşırı düşük teklif sınır değeri: `csv-table-read` → `tender-threshold-value` → `table-xlsx-write`). Çıktı ortak tablo olduğundan işaretli satırlar `table-filter-rows` ile ayrılabilir, `table-sort-rows` ile sıralanabilir, `table-join` ile istekli bilgisine bağlanabilir. Yerli malı fiyat avantajıyla düzeltme gerekiyorsa ayrı bir beceriyle (ör. `domestic-price-advantage`) zincirde önce yapılır; bu beceri teklifleri düzeltmez.
