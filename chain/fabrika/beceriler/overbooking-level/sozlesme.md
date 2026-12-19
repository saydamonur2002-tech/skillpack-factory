# overbooking-level 0.1.0 sözleşmesi

Görev: geçmiş günlerin gelmeyen (no-show) sayılarından kurulan eşit ağırlıklı ampirik dağılım ve iki birim maliyetle, 0'dan verilen üst sınıra kadar her fazla rezervasyon sayısı b için beklenen boş oda, beklenen geri çevrilen misafir ve beklenen maliyeti hesaplar ve beklenen maliyeti en küçük olan b'yi işaretler. Kaynak: gelir yönetiminde yaygın statik fazla rezervasyon modeli (tek dönemli, haber satıcısı / newsvendor biçimi; Beckmann 1958, Econometrica — atıf bellekten, doğrulanmadı). Model burada kendi sözlerimizle, sayısal olgu olarak verilir; ders kitabı, yazılım belgesi ya da sektör raporundan metin veya tablo alınmamıştır. Beklenen değer tanımı temel olasılık hesabıdır.

Kapsam notu: çıktı yalnız bu modelin aritmetik sonucudur; ticari karar ya da tavsiye değildir. Misafirin geri çevrilmesinin hukuki ve müşteri ilişkisi sonuçları kapsam dışıdır. Zincirdeki yeri: önce `csv-table-read`, sonra `table-xlsx-write`; dağılımı verilerden kestirmek, tahmin modeli kurmak ya da kapasite planlamak bu becerinin işi değildir (§2 tek beceri tek işlev). Kip alanı yoktur; tek iş yapılır (§3).

## Model

- Girdi tablosunun her satırı geçmiş bir gündür; N o günün gelmeyen sayısıdır. m satır varsa dağılım her güne 1/m ağırlık veren ampirik dağılımdır: P(N = k) = (N'si k olan gün sayısı) / m.
- Fazla rezervasyon b iken: boş kalan oda sayısı max(N − b, 0), geri çevrilen misafir sayısı max(b − N, 0).
- E_bos(b) = (1/m) × Σ max(Ni − b, 0); E_geri(b) = (1/m) × Σ max(b − Ni, 0); toplamlar bütün satırlar üzerindedir.
- Beklenen maliyet C(b) = boş oda maliyeti × E_bos(b) + geri çevirme maliyeti × E_geri(b).
- Aday b = 0, 1, …, `max_overbook`. En iyi b, kesin C(b) değeri en küçük olan adaydır; birden çok aday aynı kesin değeri taşıyorsa en küçük b seçilir. Karşılaştırma yuvarlanmış değerle değil kesin kesirle yapılır.
- Varsayımlar (modelin parçasıdır, beceri denetlemez): gelmeyen sayıları kapasiteye ve b'ye bağlı değildir (fazladan alınan rezervasyonların kendi gelmeme olasılığı modellenmez); otel kapasitesi ve gelen rezervasyon sayısı modelde yer almaz; her gün aynı dağılım varsayılır (mevsim, hafta günü, olay ayrımı yoktur); maliyetler birim başına sabit ve doğrusaldır, boş oda maliyeti bir odanın boş kalmasıyla kaybedilen gelir, geri çevirme maliyeti fazla gelen bir misafiri başka yere yönlendirmenin maliyetidir. İki maliyet aynı para birimindedir; birim dönüşümü yoktur, beklenen maliyet o birimdedir.

### Kritik oran ile ilişki (açıklama; hesap bununla yapılmaz)

F(k) = P(N ≤ k) ve r = boş oda maliyeti / (boş oda maliyeti + geri çevirme maliyeti) olsun. Ardışık iki aday arasındaki fark C(b + 1) − C(b) = −boş oda maliyeti + (boş oda maliyeti + geri çevirme maliyeti) × F(b)'dir. F azalmadığı için C dışbükeydir: F(b) < r iken C azalır, F(b) = r iken C(b + 1) = C(b), F(b) > r iken C artar. Bu yüzden sınırsız en iyi b, F(b) ≥ r koşulunu sağlayan en küçük b'dir (eşitlik kuralı bunu seçer) ve aday kümesinde en iyi b = min(o değer, `max_overbook`) olur. Beceri sonucu bu kuralla değil, bütün adayların kesin C(b) değerlerini karşılaştırarak bulur; iki yol bu modelde aynı b'yi verir ve test tarafı bunu çapraz denetim olarak kullanabilir.

## Girdi

```json
{"table": ortak tablo,
 "no_show_column": ad,
 "empty_room_cost": ondalık metin,
 "denied_guest_cost": ondalık metin,
 "max_overbook": tam sayı,
 "decimals": tam sayı,
 "output_columns": {"overbook": ad, "expected_empty_rooms": ad, "expected_denied_guests": ad, "expected_cost": ad, "best": ad},
 "flag_labels": {"best": metin, "other": metin}}
```

Sekiz alanın hepsi zorunludur; başka alan yoktur. `output_columns` tam olarak bu beş anahtarı, `flag_labels` tam olarak bu iki anahtarı taşır; eksik ya da fazla anahtar geçersizdir.

- `table`: ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`. Sütun adları boş değil ve birbirinden farklıdır; her satır başlık genişliğindedir; her hücre JSON dizgisidir. En az bir satır olmalıdır: satırsız tablo geçersizdir (dağılım yoktur).
- `no_show_column`: tabloda bulunan sütunun adı. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Gelmeyen` ≠ `gelmeyen`), kırpma yapılmaz (`" gelmeyen"` ≠ `"gelmeyen"`).
- Gelmeyen hücresi: `^[0-9]{1,32}$` desenine uyan negatif olmayan tam sayı metni, onluk tabanda okunur (baştaki sıfırlar kabul edilir: `007` = 7). Boş hücre `""`, boşluk içeren (`" 2"`, `"2 "`), işaretli (`"+1"`, `"-0"`, `"-1"`), noktalı (`"2.0"`) ya da başka karakterli hücre geçersizdir. Gelmeyen sayısının `max_overbook`'tan büyük olması geçerlidir.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre dahil) sonucu etkilemez ve çıktıya taşınmaz. Gün kimliği sütunu gerekmez; tablo bir anahtar sütunu tanımlamaz, bu yüzden yinelenen anahtar kavramı yoktur: aynı içerikli iki satır, ya da aynı gün kimliğini taşıyan iki satır, iki ayrı gözlem sayılır ve her biri 1/m ağırlık alır.
- `empty_room_cost`, `denied_guest_cost`: ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç, kırpma yok) ve değerce > 0 (`0`, `0.00`, `-0`, `-3` geçersiz).
- `max_overbook`: JSON tam sayısı, 0 ≤ `max_overbook` ≤ 1000 (`2.0`, `"2"`, `true` geçersiz). Aday sayısı `max_overbook` + 1'dir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz).
- `output_columns` değerleri: beş çıktı sütununun adları; her biri boş olmayan dizgi, birbirinden farklı (birebir dizgi eşitliği, harf duyarlı) ve yalnız boşluk karakterlerinden (U+0020, U+0009, U+000A, U+000D) oluşmayan. Kırpma yapılmaz; `"b"` ile `" b"` farklı addır. Çıktı yeni tablodur: bu adların girdi tablosunda bulunması sorun değildir.
- `flag_labels.best`, `flag_labels.other`: işaret sütununa yazılacak etiketler; her biri boş olmayan, yalnız yukarıdaki boşluk karakterlerinden oluşmayan dizgi, ikisi birbirinden farklı (birebir, harf duyarlı). Hücreye birebir yazılır.
- Bütün alanlar ve tablonun bütün gelmeyen hücreleri her zaman doğrulanır; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.

## Hesap

- Bütün ara değerler kesin kesirdir (Fraction ya da eşdeğer kesin akıl yürütme); kayan nokta kullanılmaz. Kesirler 1/m ile ve maliyetlerin ondalık değerleriyle kesin hesaplanır.
- E_bos(b), E_geri(b) ve C(b) her biri kendi kesin değerinden ayrı ayrı yuvarlanır; C(b) yuvarlanmış E_bos ve E_geri'den yeniden hesaplanmaz.
- Yuvarlama `half_up` (tam yarıda sıfırdan uzağa: `2.125` → `2.13`), `decimals` kesir basamağına. Bütün değerler ≥ 0 olduğundan bu, x için ⌊x × 10^decimals + 1/2⌋ / 10^decimals ile aynıdır.
- Yazım: tam kısım baştaki sıfırsız (sıfır `0` yazılır), ardından `decimals` > 0 ise nokta ve tam `decimals` kesir basamağı (sondaki sıfırlar korunur: `1.00`); `decimals` 0 ise nokta yazılmaz. Negatif sıfır oluşmaz.
- `overbook` sütunu b'yi ondalıksız tam sayı metni olarak yazar (`0`, `1`, `12`); `decimals`'tan etkilenmez.
- Sınır: yuvarlanmış herhangi bir değerin tam kısmı 32 basamağı aşarsa (yani ≥ 10^32 ise) bütün girdi INVALID_INPUT olur; kısmi sonuç verilmez. (Ör. 32 basamaklı maliyet ile 2 ya da daha büyük beklenen sayı çarpımı bu sınırı aşabilir.)

## Çıktı

Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0. Çıktı girdi tablosunu değiştirmez; yeni bir tablodur.

- Gerekçe: sonuç günlere değil adaylara aittir, bu yüzden girdi tablosuna sütun eklenmez, her aday b için bir satırlık yeni ortak tablo verilir. Böylece bütün maliyet eğrisi görünür, en iyi b işaret sütunuyla seçilir ve tablo `table-xlsx-write`'a doğrudan, gerekirse `table-sort-rows` ya da `table-threshold-flag` gibi becerilere de geçer.
- Sütun sırası sabittir: `output_columns.overbook`, `output_columns.expected_empty_rooms`, `output_columns.expected_denied_guests`, `output_columns.expected_cost`, `output_columns.best`.
- Satır sırası: b = 0, 1, …, `max_overbook` artan; tam `max_overbook` + 1 satır.
- İşaret sütununda en iyi b'nin satırına `flag_labels.best`, diğer bütün satırlara `flag_labels.other` yazılır; `flag_labels.best` her zaman tam bir satırda bulunur (`max_overbook` 0 ise tek satır en iyidir).
- Künyenin çıktı limiti en büyük çıktıyı (1001 satır) karşılayacak biçimde ilan edilir.

## Hata

Şemaya ya da bu sözleşmedeki herhangi bir koşula uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Hata gövdesi hangi koşulun bozulduğunu söylemez. JSON düzeyindeki hatalar (bozuk JSON, yinelenen JSON anahtarı, boyut) standart §5.2'ye göre `INVALID_JSON` ya da `INPUT_TOO_LARGE` olur.

Geçersiz durumların tam listesi: alan eksik ya da fazla; `output_columns` / `flag_labels` anahtar kümesi farklı; tür yanlış; tablo başlığı boş, yinelenen adlı ya da boş ad içeren; satır genişliği başlıktan farklı; hücre dizgi değil; satırsız tablo; `no_show_column` tabloda yok; gelmeyen hücresi desen dışı (boş hücre dahil); maliyet desen dışı ya da ≤ 0; `max_overbook` ya da `decimals` aralık dışı ya da JSON tam sayısı değil; çıktı sütun adlarından biri boş, yalnız boşluklu ya da ikisi aynı; etiketlerden biri boş, yalnız boşluklu ya da iki etiket aynı; yuvarlanmış bir sonucun tam kısmı 32 basamağı aşıyor.

## Elle hesaplanmış örnekler

Bütün örneklerde `output_columns` = `{"overbook":"b","expected_empty_rooms":"bos_oda","expected_denied_guests":"geri_cevrilen","expected_cost":"maliyet","best":"en_iyi"}` ve `flag_labels` = `{"best":"EN IYI","other":"-"}`; aşağıda yalnız değişen alanlar yazılır. Gün kimlikleri uydurmadır.

### Örnek 1 — en iyi b = 0

Girdi: `table` = `{"columns":["gun","gelmeyen"],"rows":[["GN-11","0"],["GN-12","1"],["GN-13","3"]]}`, `no_show_column` `"gelmeyen"`, `empty_room_cost` `"80"`, `denied_guest_cost` `"240"`, `max_overbook` 2, `decimals` 2.

m = 3, N = 0, 1, 3.
- b = 0: E_bos = (0 + 1 + 3)/3 = 4/3; E_geri = 0; C = 80 × 4/3 = 320/3 = 106.666… → `106.67`.
- b = 1: E_bos = (0 + 0 + 2)/3 = 2/3; E_geri = (1 + 0 + 0)/3 = 1/3; C = 160/3 + 80 = 400/3 → `133.33`.
- b = 2: E_bos = (0 + 0 + 1)/3 = 1/3; E_geri = (2 + 1 + 0)/3 = 1; C = 80/3 + 240 = 800/3 → `266.67`.
- En küçük C: b = 0. Kritik oran: r = 80/320 = 1/4, F(0) = 1/3 ≥ 1/4 → b = 0 (uyumlu).

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["b","bos_oda","geri_cevrilen","maliyet","en_iyi"],"rows":[["0","1.33","0.00","106.67","EN IYI"],["1","0.67","0.33","133.33","-"],["2","0.33","1.00","266.67","-"]]}}}
```

### Örnek 2 — eşit maliyetli adaylar (eşitlik kuralı) ve kesin değerle karşılaştırma

Girdi: `table` = `{"columns":["gun","gelmeyen"],"rows":[["GN-21","1"],["GN-22","1"],["GN-23","3"],["GN-24","3"]]}`, `no_show_column` `"gelmeyen"`, `empty_room_cost` `"70"`, `denied_guest_cost` `"70"`, `max_overbook` 4, `decimals` 0.

m = 4, N = 1, 1, 3, 3.
- b = 0: E_bos = 8/4 = 2; E_geri = 0; C = 140.
- b = 1: E_bos = (0 + 0 + 2 + 2)/4 = 1; E_geri = 0; C = 70.
- b = 2: E_bos = (0 + 0 + 1 + 1)/4 = 1/2 → `1` (half_up); E_geri = (1 + 1 + 0 + 0)/4 = 1/2 → `1`; C = 70 × 1/2 + 70 × 1/2 = 70 (kesin değerden; yuvarlanmış 1 ve 1'den hesaplansaydı 140 çıkardı, bu yanlıştır).
- b = 3: E_bos = 0; E_geri = (2 + 2 + 0 + 0)/4 = 1; C = 70.
- b = 4: E_bos = 0; E_geri = (3 + 3 + 1 + 1)/4 = 2; C = 140.
- b = 1, 2, 3'ün kesin C değeri eşittir (70); eşitlikte en küçük b seçilir → b = 1. Kritik oran: r = 1/2, F(0) = 0, F(1) = 1/2 ≥ 1/2 → b = 1 (uyumlu; F(1) = F(2) = r olduğu için düz bölge oluşur).

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["b","bos_oda","geri_cevrilen","maliyet","en_iyi"],"rows":[["0","2","0","140","-"],["1","1","0","70","EN IYI"],["2","1","1","70","-"],["3","0","1","70","-"],["4","0","2","140","-"]]}}}
```

### Örnek 3 — en iyi b = `max_overbook` sınırında

Girdi: `table` = `{"columns":["gun","gelmeyen"],"rows":[["GN-31","2"],["GN-32","3"],["GN-33","4"]]}`, `no_show_column` `"gelmeyen"`, `empty_room_cost` `"300"`, `denied_guest_cost` `"100"`, `max_overbook` 2, `decimals` 1.

m = 3, N = 2, 3, 4.
- b = 0: E_bos = 9/3 = 3; E_geri = 0; C = 900.
- b = 1: E_bos = (1 + 2 + 3)/3 = 2; E_geri = 0; C = 600.
- b = 2: E_bos = (0 + 1 + 2)/3 = 1; E_geri = 0; C = 300.
- C adaylar içinde hep azalır; en küçük C: b = 2 = `max_overbook`. Kritik oran: r = 300/400 = 3/4; F(2) = 1/3, F(3) = 2/3, F(4) = 1 → sınırsız en iyi b = 4, sınırla min(4, 2) = 2 (uyumlu).

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["b","bos_oda","geri_cevrilen","maliyet","en_iyi"],"rows":[["0","3.0","0.0","900.0","-"],["1","2.0","0.0","600.0","-"],["2","1.0","0.0","300.0","EN IYI"]]}}}
```

### Örnek 4 — tipik (ondalıklı maliyet, denetlenmeyen sütunda boş hücre, sıralı olmayan satırlar)

Girdi: `table` = `{"columns":["gun","gelmeyen","not"],"rows":[["GN-44","2",""],["GN-41","0","yagmur"],["GN-43","4",""],["GN-42","1",""],["GN-45","1","kongre"]]}`, `no_show_column` `"gelmeyen"`, `empty_room_cost` `"132.6"`, `denied_guest_cost` `"210"`, `max_overbook` 3, `decimals` 2.

m = 5, N = 2, 0, 4, 1, 1 (satır sırası sonucu etkilemez). `not` sütunu denetlenmez; boş hücreleri geçerlidir.
- b = 0: E_bos = (2 + 0 + 4 + 1 + 1)/5 = 8/5 → `1.60`; E_geri = 0 → `0.00`; C = 132.6 × 8/5 = 212.16.
- b = 1: E_bos = (1 + 0 + 3 + 0 + 0)/5 = 4/5 → `0.80`; E_geri = (0 + 1 + 0 + 0 + 0)/5 = 1/5 → `0.20`; C = 132.6 × 4/5 + 210 × 1/5 = 148.08.
- b = 2: E_bos = (0 + 0 + 2 + 0 + 0)/5 = 2/5 → `0.40`; E_geri = (0 + 2 + 0 + 1 + 1)/5 = 4/5 → `0.80`; C = 132.6 × 2/5 + 210 × 4/5 = 221.04.
- b = 3: E_bos = (0 + 0 + 1 + 0 + 0)/5 = 1/5 → `0.20`; E_geri = (1 + 3 + 0 + 2 + 2)/5 = 8/5 → `1.60`; C = 132.6 × 1/5 + 210 × 8/5 = 362.52.
- En küçük C: b = 1. Kritik oran: r = 132.6/342.6 ≈ 0.387; F(0) = 1/5 < r, F(1) = 3/5 ≥ r → b = 1 (uyumlu).

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["b","bos_oda","geri_cevrilen","maliyet","en_iyi"],"rows":[["0","1.60","0.00","212.16","-"],["1","0.80","0.20","148.08","EN IYI"],["2","0.40","0.80","221.04","-"],["3","0.20","1.60","362.52","-"]]}}}
```

### Geçersiz örnekler (her biri tek başına, Örnek 1'in girdisinde yalnız belirtilen değişiklikle)

- `table.rows` = `[]` (satırsız tablo) → INVALID_INPUT, çıkış 2.
- `GN-12` satırının gelmeyen hücresi `"1.0"`, `""`, `" 1"` ya da `"-1"` → INVALID_INPUT, çıkış 2.
- `no_show_column` `"Gelmeyen"` (harf farkı) → INVALID_INPUT, çıkış 2.
- `denied_guest_cost` `"0"` → INVALID_INPUT, çıkış 2.
- `max_overbook` 1001 ya da `2.0` → INVALID_INPUT, çıkış 2.
- `output_columns.best` `"maliyet"` (`expected_cost` ile aynı) ya da `"  "` → INVALID_INPUT, çıkış 2.
- `flag_labels` = `{"best":"-","other":"-"}` → INVALID_INPUT, çıkış 2.
- Fazladan üst düzey alan (ör. `"mode"`) → INVALID_INPUT, çıkış 2.

Hata gövdesi her durumda: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`.

## Belirlenimlilik

Aynı girdi her işletim sisteminde ve Python sürümünde bayt bayt aynı çıktıyı verir: kayan nokta, yerel ayar, saat, rastgelelik ve ortam değişkeni kullanılmaz; hesap kesin kesirle, yuvarlama yalnız yazımda `half_up` ile yapılır; satır sırası b'ye göre, sütun sırası sabittir; eşitlik bozma kuralı (en küçük b) kesin değerle uygulanır.
