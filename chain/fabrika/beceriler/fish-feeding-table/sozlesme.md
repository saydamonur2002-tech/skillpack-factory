# fish-feeding-table 0.1.0 sözleşmesi

Görev: her satırda (havuz/kafes) balık sayısı, ortalama ağırlık ve su sıcaklığından, istekte verilen yemleme oranı tablosunda eşleşen bandın oranıyla biyokütleyi ve günlük yem miktarını hesaplar ve üç sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: R. G. Piper, I. B. McElwain, L. E. Orme, J. P. McCraren, L. G. Fowler, J. R. Leonard, "Fish Hatchery Management", U.S. Fish and Wildlife Service, Washington D.C., 1982 (ABD hükümeti yayını, kamu malı), yemleme bölümündeki genel yöntem: günlük yem = biyokütle × vücut ağırlığı yüzdesi olarak yemleme oranı / 100, oran balık büyüklüğüne ve su sıcaklığına göre bir tablodan okunur. Yalnız bu tanım kendi sözlerimizle alınmıştır; bu ya da başka bir belgenin yemleme tabloları, yem üreticisi katalogları ve tür kılavuzlarındaki oranlar kopyalanmamış, beceriye hiçbir oran gömülmemiştir. Bu oturumda ağ olmadığı için yöntemin belgedeki yeri yeniden doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanımdır.

Girdi: `{"table": ortak tablo, "count_column": ad, "weight_column": ad, "temperature_column": ad, "feeding_table": ortak tablo, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; üç sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın N, W ve t değerlerinden, istekteki tablodan tek bant seçip biyokütle ve günlük yem. Oran tablosu her çağrıda girdidir; tür, yem markası ya da üretim aşamasına göre tablo seçmek beceriye gömülmez (farklı tablo gerekiyorsa ana tablo zincirde bölünür ve her parça ayrı çağrılır).
- Kapsam dışı: oran tablosunda bantlar arasında ara değer bulma (interpolasyon), yem dönüşüm oranı (FCR) ya da büyüme beklentisinden yem hesabı, öğün sayısına bölme, ölüm oranıyla N'nin güncellenmesi, stok yoğunluğu (kg/m³) ve sınır denetimi, yem maliyeti. Toplam yem (bütün havuzlar ya da çiftlik) table-group-sum'ın, sınır karşılaştırması table-threshold-flag'in işidir.

## Birimler (bağlayıcı)

- N: balık (adet). W: ortalama canlı ağırlık, gram/balık. t: su sıcaklığı, °C. `feeding_table` içinde `weight_min`, `weight_max` W ile aynı birimde (gram), `temp_min`, `temp_max` t ile aynı birimde (°C); `rate`: günlük yem, biyokütlenin yüzdesi (`2.5` = biyokütlenin %2.5'i/gün).
- Çıktılar: `biomass_kg` kg; `feeding_rate` yüzde/gün (tablodaki metin); `feed_kg_day` kg/gün.
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: W kg verilirse ya da bant sınırları kg ise sonuç yanlış çıkar ya da bant bulunamaz; beceri bunu sezmez.

## Ana tablo girdi değerleri

- N (`count_column`): ondalık metin, tam sayı değerli (`12000.0` = 12000, `12000.5` geçersiz) ve ≥ 0 (`0` ve `-0` geçerlidir; boş havuz 0 yem verir, ama yine de bir bantla eşleşmelidir).
- W (`weight_column`): ondalık metin ve > 0 (`0`, `-0` geçersiz). Üst sınır yoktur (yalnız 32 tam basamak kuralı).
- t (`temperature_column`): ondalık metin, işareti serbesttir; becerinin kendi aralığı yoktur, geçerli aralığı `feeding_table` bantları belirler.

## `feeding_table` (oran tablosu)

- Ortak tablo kurallarına uyar (en az bir sütun, boş olmayan ve birbirinden farklı sütun adları, her satır başlık genişliğinde). Sütun adları sabittir ve birebir şunlardır: `weight_min`, `weight_max`, `temp_min`, `temp_max`, `rate`; beşi de bulunmalıdır (harf duyarlı; `Rate` ya da `rate ` bu ad değildir). Sütun sırası serbesttir. Başka sütunlar (ör. açıklama) bulunabilir; hücreleri denetlenmez ve hiçbir yere taşınmaz.
- Bir satır = bir bant. Beş sütunun hücreleri ondalık metindir ve her satırda: 0 ≤ `weight_min` < `weight_max`; `temp_min` < `temp_max` (işaret serbest); 0 ≤ `rate` ≤ 100.
- Bant aralıkları yarı açıktır: W ve t için `weight_min` ≤ W < `weight_max` ve `temp_min` ≤ t < `temp_max`. Alt sınır banda dahildir, üst sınır dahil değildir: W tam `weight_max`'a eşitse o bantla değil, `weight_min`'i o değer olan bantla eşleşir (ör. bantlar 0–50 ve 50–200 ise W = 50 ikinci banda gider). Karşılaştırma sayısal değerle yapılır (`50.0` = `50`, `-0` = `0`).
- Çakışma: iki farklı bant i ve j için `weight_min_i` < `weight_max_j` ve `weight_min_j` < `weight_max_i` ve `temp_min_i` < `temp_max_j` ve `temp_min_j` < `temp_max_i` ise bantlar çakışır ve girdi geçersizdir. Bu denetim bütün tablo üzerinde, ana tablonun satırlarından bağımsız ve ana tablo satırsız olsa da yapılır; böylece bir satır hiçbir zaman birden çok bantla eşleşmez. Uç uca değen bantlar (ör. 0–50 ile 50–200) çakışmaz. Birebir aynı iki bant satırı çakışır.
- Boşluklar serbesttir: bantların kapsamadığı W/t bölgeleri olabilir; ama ana tablonun her satırı tam bir bantla eşleşmelidir. Hiçbir bantla eşleşmeyen tek satır bütün girdiyi geçersiz yapar (yemleme oranı sıfır sayılmaz, en yakın bant seçilmez).
- `feeding_table` satırsız olabilir: ana tablo da satırsızsa geçerlidir; ana tabloda satır varsa hiçbir satır eşleşmeyeceğinden girdi geçersizdir.
- Bant satırlarının sırası sonucu değiştirmez.

## Hesap yolu (bağlayıcıdır)

Kayan nokta YASAKTIR. Hücreler kesin kesre (Fraction) ya da kesin Decimal'e çevrilir; bütün hesap kesindir, ara yuvarlama yoktur. Her satırda:

1. Bant: yukarıdaki yarı açık kurala göre W ve t'yi içeren tek bant bulunur; oranı r.
2. B = N × W / 1000  (biyokütle, kg; kesin)
3. F = B × r / 100  (günlük yem, kg/gün; kesin, yuvarlanmamış B'den)
4. B ve F ayrı ayrı `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `0.005`→`0.01`). `half_up` yalnız bu son adımda, kesin değere uygulanır. `feed_kg_day` yuvarlanmış `biomass_kg`'dan hesaplanmaz.

Yazım ve sınır:
- `biomass_kg` ve `feed_kg_day` her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). İkisi de ≥ 0'dır; `-0` yazılmaz (N = 0 ya da r = 0 ise `0.00` gibi).
- `feeding_rate`, eşleşen bandın `rate` hücresinin metnidir, olduğu gibi kopyalanır (yeniden biçimlenmez ve yuvarlanmaz: `1.50` yine `1.50`, `007` yine `007`, `-0` yine `-0`); bu bir kopyadır, hesaplanmış değer değildir.
- 32 tam basamak sınırı: yuvarlanmış `biomass_kg` ya da `feed_kg_day` değerinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük N ve W) bütün girdi geçersizdir.

## Çıkış

- Çıkış tablosu: ana tablonun sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`12000.0` yine `12000.0`), ardından sırasıyla `biomass_kg`, `feeding_rate`, `feed_kg_day`. Satır sayısı ve sırası ana tabloyla aynıdır. `feeding_table` çıkışa yazılmaz.
- `biomass_kg`, `feeding_rate` ya da `feed_kg_day` ana tabloda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Biomass_kg` farklı addır). `feeding_table` sütun adlarının ana tabloda bulunması sorun değildir.
- Satırlar bağımsızdır: aynı havuz adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur.
- Satırsız ana tablo: yalnız üç sütun adı eklenir, `rows` boş kalır. `feeding_table` (sütunlar, hücreler, bant koşulları, çakışma), `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`N` ile `n` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen üç sütun ana tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez). Sütun adı alanları JSON metnidir; `feeding_table` JSON nesnesidir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve hesaplanan sütunlarda `-0` yazılmaz); ana tablonun adı geçen sütunları ve `feeding_table`'ın beş sütunu buna uyar. Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 35"`), `+35`, `.5`, `35.`, `35,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez. `feeding_table`'da üst sınırı açık bırakmak için boş hücre kullanılamaz; büyük bir sayı yazılır.
- Adı geçmeyen sütunların hücreleri (ana tabloda da `feeding_table`'da da) denetlenmez.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); iki tablodan herhangi birinde yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin hesap ve sabit kurallar; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki oranlar sözleşme için uydurulmuştur; hiçbir katalogdan ya da kılavuzdan alınmamıştır.

Örnek 1 (`decimals` 2; W = 50 ve t = 20 alt sınır olarak ikinci banda gider):

Girdi: `{"table":{"columns":["kafes","N","W","t"],"rows":[["K1","10000","35","18"],["K2","5000","50","20"],["K3","1234","333.3","25.5"],["K4","0","120","12"]]},"count_column":"N","weight_column":"W","temperature_column":"t","feeding_table":{"columns":["weight_min","weight_max","temp_min","temp_max","rate"],"rows":[["0","50","10","20","4"],["0","50","20","30","6"],["50","200","10","20","2.5"],["50","200","20","30","3.5"],["200","1000","10","30","1.50"]]},"decimals":2}`

Hesap:
- K1: 0 ≤ 35 < 50, 10 ≤ 18 < 20 → r = `4`; B = 10000 × 35 / 1000 = 350 → `350.00`; F = 350 × 4 / 100 = 14 → `14.00`.
- K2: W = 50 → 50 ≤ 50 < 200; t = 20 → 20 ≤ 20 < 30 → r = `3.5`; B = 250 → `250.00`; F = 8.75 → `8.75`.
- K3: 200 ≤ 333.3 < 1000, 10 ≤ 25.5 < 30 → r = `1.50`; B = 411.2922 → `411.29`; F = 411.2922 × 1.5 / 100 = 6.169383 → `6.17`.
- K4: 50 ≤ 120 < 200, 10 ≤ 12 < 20 → r = `2.5`; N = 0 → B = 0 → `0.00`; F = 0 → `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kafes","N","W","t","biomass_kg","feeding_rate","feed_kg_day"],"rows":[["K1","10000","35","18","350.00","4","14.00"],["K2","5000","50","20","250.00","3.5","8.75"],["K3","1234","333.3","25.5","411.29","1.50","6.17"],["K4","0","120","12","0.00","2.5","0.00"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 2; `feeding_table` sütun sırası farklı ve fazladan sütunlu; tam yarıda `half_up`; `12000.0` tam sayı sayılır; F yuvarlanmamış B'den):

Girdi: `{"table":{"columns":["havuz","adet","gram","sicaklik"],"rows":[["P1","5","25","15"],["P2","12000.0","199.99","29.99"]]},"count_column":"adet","weight_column":"gram","temperature_column":"sicaklik","feeding_table":{"columns":["rate","weight_min","weight_max","temp_min","temp_max","aciklama"],"rows":[["4","0","50","10","20",""],["3.5","50","200","20","30","yaz"]]},"decimals":2}`

Hesap:
- P1: 0 ≤ 25 < 50, 10 ≤ 15 < 20 → r = `4`; B = 5 × 25 / 1000 = 0.125 → `0.13` (tam yarı, sıfırdan uzağa); F = 0.125 × 4 / 100 = 0.005 (kesin B'den) → `0.01` (tam yarı, sıfırdan uzağa; `half_even` olsaydı `0.00`).
- P2: 50 ≤ 199.99 < 200, 20 ≤ 29.99 < 30 → r = `3.5`; B = 12000 × 199.99 / 1000 = 2399.88 → `2399.88`; F = 83.9958 → `84.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["havuz","adet","gram","sicaklik","biomass_kg","feeding_rate","feed_kg_day"],"rows":[["P1","5","25","15","0.13","4","0.01"],["P2","12000.0","199.99","29.99","2399.88","3.5","84.00"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin ana tablo `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["havuz","adet","gram","sicaklik","biomass_kg","feeding_rate","feed_kg_day"],"rows":[]}}}`, çıkış 0. Ana tablo satırsızken `feeding_table` `rows` alanı da `[]` olsa yine aynı sonuç. Satırsız olsa da `feeding_table`'da çakışan iki bant, `rate` sütununun eksikliği, `weight_min` = `weight_max` olan bant ya da `decimals` `9` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): Örnek 1'de K1 için W `"200"` ve t `"30"` (t = 30 hiçbir bandın içinde değil: 200–1000 bandı t < 30 ister) ya da t `"9.99"` (eşleşen bant yok); W `"1000"` (son bandın üst sınırı dahil değil); `feeding_table`'a `["40","100","15","25","3"]` bandının eklenmesi (0–50/10–20 ile çakışır); aynı bant satırının iki kez yazılması; bant `["50","50","10","20","2"]` (`weight_min` = `weight_max`) ya da `["0","50","20","10","2"]` (`temp_min` > `temp_max`); `weight_min` `"-1"`; `rate` `"-0.5"` ya da `"100.01"`; `feeding_table` sütun adı `Rate` (`rate` yok) ya da `feeding_table` alanı eksik; `feeding_table` hücresinde `""` ya da `"2,5"`; ana tabloda satır varken `feeding_table` satırsız; N `"-1"` ya da `"100.5"`; W `"0"` ya da `"-0"`; adı geçen ana tablo sütununda `""`, `" 35"`, `"1e2"`; iki parametreye aynı sütun adı (ör. `count_column` ile `weight_column` aynı); ana tabloda `feed_kg_day` adlı sütun var; `decimals` `-1`, `2.0` ya da `"2"`; fazladan alan (ör. `"rate_column":"rate"`); N `"100000000000000000000000000000000"` (33 basamak, desene uymaz); `feeding_table`'a `["1000","10000","10","30","1"]` bandı eklenip N `"99999999999999999999999999999999"` (32 basamak) ve W `"5000"` verilmesi (B ≈ 5 × 10^32 kg, 32 tam basamağı aşar).
