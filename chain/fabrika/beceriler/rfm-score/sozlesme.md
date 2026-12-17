# rfm-score 0.1.0 sözleşmesi

Görev: sipariş satırlarından müşteri başına yenilik (recency, gün), sıklık (frequency, satır sayısı) ve parasal değeri (monetary, tutar toplamı) hesaplar, her birini verilen eşik listesine göre 1'den başlayan bir puana çevirir ve sonucu yeni bir tablo olarak döndürür. Kaynak: doğrudan pazarlamada yaygın, kamuya açık RFM (Recency, Frequency, Monetary) yönteminin genel tanımı: müşteri son alımının yakınlığı, alım sıklığı ve harcama tutarıyla puanlanır; yakın tarih yüksek puan alır. Tarih farkı proleptik Gregoryen takvimin gün sayımıdır (4'e bölünen yıllar artıktır; 100'e bölünüp 400'e bölünmeyenler artık değildir). Tanım burada kendi sözlerimizle yazılmıştır; telifli bir pazarlama kitabından ya da yazılımdan metin, tablo, puan cetveli veya kod alınmamıştır. Kitaplarda yaygın olan veriye göre beşte birlik (quintile) bölme yerine, bu beceride eşikler açıkça girdiyle verilir.

Girdi: `{"table": ortak tablo, "customer_column": ad, "date_column": ad, "amount_column": ad, "as_of": tarih metni, "r_edges": [ondalık metin, ...], "f_edges": [ondalık metin, ...], "m_edges": [ondalık metin, ...], "decimals": 0–8 tam sayı}`; dokuz alanın hepsi zorunludur; başka alan yok; üç sütun adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: müşteri başına R, F, M değerleri ve eşikli puanları. Uygulama 041-08'de zincir csv-table-read → rfm-score → table-xlsx-write biçimindedir; sonucu sıralamak (table-sort-rows) ya da işaretlemek (table-threshold-flag) ayrı becerilerin işidir.
- Kapsam dışı: yüzdelik (quantile) ya da veriye göre otomatik eşik üretimi; R, F, M puanlarının ağırlıklı toplamı ya da ortalaması; segment adları ("şampiyon", "kaybedilmek üzere" vb.); iade ve eksi tutar mahsubu; sipariş kimliğine göre tekilleştirme (her satır bir alım sayılır); saat, saat dilimi ve zaman damgası; para birimi çevirisi.

## Tablo ve hücreler

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`, yalnız bu iki alan; en az bir sütun. Sütun adları boş olmayan ve birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- Ad eşleşmesi birebir dizgi eşitliğidir: harf duyarlı, kırpma yok. Yalnız boşluktan oluşan ad (`" "`) boş sayılmaz, geçerli bir addır ve birebir eşleşir. Boş ad (`""`) geçersizdir. İstekteki ad alanları JSON metnidir (`null`, sayı, dizi geçersiz).
- `customer_column`, `date_column`, `amount_column` tabloda vardır ve üçü birbirinden farklıdır (satır olmasa da denetlenir).
- Müşteri hücresi boş (`""`) olamaz ve yalnız boşluk karakterlerinden oluşamaz; boşluk karakteri, paketin sabitlenmiş Python sürümünde `str.isspace()` doğru dönen karakterdir (boşluk, sekme, satır sonları, U+00A0, U+3000 gibi). Müşteri değerleri birebir dizgi eşitliğiyle karşılaştırılır: kırpma, harf katlama ve Unicode normalleştirmesi yoktur (`"B"` ile `"b"` iki ayrı müşteridir). Başta ya da sonda boşluk taşıyan değer (yalnız boşluktan oluşmadıkça) geçerlidir, ayrı müşteridir ve çıkışa birebir yazılır.
- Tarih hücresi ve `as_of`: desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` (tam eşleşme; tam 4 haneli yıl, 2 haneli ay ve gün, baştaki sıfırlar zorunlu) ve geçerli takvim günü. Takvim proleptik Gregoryen; aralık `0001-01-01` ile `9999-12-31` (iki uç dahil); yıl `0000` geçersiz; ay 01–12; gün 01 ile ayın gün sayısı arasında (01, 03, 05, 07, 08, 10, 12 → 31; 04, 06, 09, 11 → 30; 02 → artık yılda 29, değilse 28). `2027-02-29`, `1900-02-29`, `2026-04-31`, `2026-3-1`, `2026/03/01`, `2026-03-01 08:00`, `""`, `" 2026-03-01"` geçersizdir; `2024-02-29` ve `2000-02-29` geçerlidir.
- Her tarih hücresi ≤ `as_of` olmalıdır (eşit geçerli); `as_of`'tan sonraki tek bir tarih bütün girdiyi INVALID_INPUT yapar.
- Tutar hücresi: ondalık metin ve ≥ 0 (`-0` sıfırdır ve geçerlidir); boş ya da yalnız boşluklu tutar geçersizdir, sıfır sayılmaz.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (tam eşleşme; nokta ayraç; virgül, `+`, üs, para simgesi, baş/son boşluk geçersiz; baştaki sıfırlar geçerli).
- Adı geçmeyen sütunlar hiç denetlenmez, hesaba girmez ve çıkışa taşınmaz.
- Bir müşterinin satırları ardışık ya da sıralı olmak zorunda değildir. Yinelenen satır geçersiz değildir: aynı gün ya da birebir aynı iki satır iki ayrı alım sayılır (sıklığa ve tutara iki kez katılır).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Parametreler

- `as_of`: yukarıdaki tarih kuralına uyan JSON metni; satır olmasa da doğrulanır. Gerçek zaman (bugün) kullanılmaz; referans tarih yalnız bu alandır.
- `r_edges`, `f_edges`, `m_edges`: her biri JSON dizisidir, 1 ile 8 arasında öğe taşır; her öğe ondalık desene uyan JSON metnidir (JSON sayısı `30` ya da `null` geçersiz; `"30"` geçerli). Öğeler sayısal değerce kesin artandır: her öğe bir öncekinden büyüktür (`["1","1.0"]` ve `["0","-0"]` eşit değer olduğundan, `["5","3"]` azaldığından geçersizdir). Eksi ve kesirli eşikler geçerlidir (`r_edges` gün cinsindendir; `"7.5"` gibi kesirli bir gün eşiği tam sayı günle kesin karşılaştırılır). Satır olmasa da doğrulanır.
- Öğe sayısı en çok 8'dir: puan 1 ile (öğe sayısı + 1) arasında olduğundan en büyük puan 9'dur ve her puan tek rakamdır.
- `decimals`: JSON tam sayı yazımı (`2.0`, `2e0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8; yalnız `monetary` yazımını etkiler. Satır olmasa da doğrulanır.

## Hesap (müşteri başına; kesin tam sayı ve Fraction; kayan nokta yok)

- `recency_days` = `as_of` − müşterinin en geç (en büyük) tarihi, gün olarak; proleptik Gregoryen gün sayımı (iki tarih arasındaki takvim günü sayısı; aynı gün 0, ardışık günler 1). Değer ≥ 0 tam sayıdır.
- `frequency` = müşterinin satır sayısı (≥ 1).
- Kesin M = müşterinin bütün tutar hücrelerinin kesin toplamı.
- `monetary` = M'nin `decimals` kesir basamağına `half_up` (tam yarıda yukarı: 500.625 → `decimals` 2 ile `500.63`) yuvarlanmış değeri; her zaman tam `decimals` kesir basamağıyla yazılır (`0` → `decimals` 2 ile `0.00`), `decimals` 0 ise nokta yazılmaz. M ≥ 0 olduğundan `-0` oluşmaz. Yuvarlama yalnız bu yazım adımındadır.
- Puanlar (eşiklerle kesin sayısal karşılaştırma):
  - `f_score` = 1 + (frequency ≥ eşik olan `f_edges` öğesi sayısı).
  - `m_score` = 1 + (kesin M ≥ eşik olan `m_edges` öğesi sayısı). Karşılaştırma yuvarlanmamış kesin M ile yapılır, yazılan `monetary` ile değil (M = 99.995 ve eşik 100 ise `monetary` `100.00` yazılır ama eşik geçilmemiştir).
  - `r_score` = 1 + (recency_days ≤ eşik olan `r_edges` öğesi sayısı). Yakın tarih (küçük recency) yüksek puan alır; eşiğe eşit recency eşiği geçmiş sayılır.
  - F ve M'de eşiğe eşit değer eşiği geçmiş sayılır (alt sınır dahil). Puan aralığı 1 ile (ilgili liste öğe sayısı + 1).
- `rfm` = `r_score`, `f_score`, `m_score` rakamlarının bu sırayla birleşimi (`3`,`2`,`3` → `"323"`); her zaman üç karakterdir.
- 32 tam basamak sınırı: yazılan `monetary` ortak ondalık desene uymalıdır; yuvarlanmış toplamın tam kısmı 32 basamağı aşarsa (ör. iki satırda `99999999999999999999999999999999` ve `1`) bütün girdi INVALID_INPUT'tur. `recency_days` en çok 3.652.058, `frequency` satır sayısı kadar olduğundan sınırı aşamaz.

## Çıkış

- Çıkış yeni bir tablodur; girdi sütunları taşınmaz. Sütunlar bu sırayla: `customer`, `recency_days`, `frequency`, `monetary`, `r_score`, `f_score`, `m_score`, `rfm`. Girdi tablosunda bu adlarda sütun bulunması ya da girdi sütun adlarının bunlardan biri olması sorun değildir.
- Bir satır = bir farklı müşteri. `customer` müşteri değeridir (birebir). `recency_days`, `frequency`, `r_score`, `f_score`, `m_score` başında sıfır olmayan ondalıksız tam sayı metnidir.
- Satır sırası: `customer` artan; sıra Unicode kod noktası dizilerinin sözlük sırasıdır (Python `str` karşılaştırması; yerel ayara bağlı sıralama değildir; biri ötekinin öneki ise kısa olan öncedir: `"B"` < `"C"` < `"b"`). Müşteri değerleri benzersiz olduğundan sıra tamdır.
- Satır sayısı için ayrı üst sınır yoktur (en çok girdi satır sayısı kadardır); sınırı standart §5.2'nin 65.536 baytlık girdi sınırı belirler.
- Satırsız girdi tablosu: sekiz çıkış sütun adını taşıyan satırsız tablo `{"ok":true,"result":{"table":{"columns":["customer","recency_days","frequency","monetary","r_score","f_score","m_score","rfm"],"rows":[]}}}`. Ad kuralları, `as_of`, üç eşik listesi ve `decimals` yine denetlenir.
- Bütün hücreler metindir. Yanıt standart §5.2 gereği JCS baytları ve tek LF ile yazılır.
- Belirlenimli: aynı girdi (satır sırası farklı olsa bile aynı satır kümesi) her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat dilimi, gerçek zaman, ortam değişkeni sonucu etkilemez.

## Hata

- Şemaya ya da bu sözleşmedeki herhangi bir koşula uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bütün geçersizlik durumları aynı yanıtı verdiğinden denetim sırası sonucu değiştirmez.
- Geçersiz durumların tam listesi: eksik ya da fazla alan; `table` ortak tablo değil (sütun yok, sütun adı boş ya da yinelenen, satır genişliği farklı, metin olmayan hücre, `columns`/`rows` dışında alan); ad alanı metin değil ya da boş; üç sütundan biri tabloda yok ya da ikisi aynı; boş ya da yalnız boşluklu müşteri hücresi; tarih hücresi ya da `as_of` desene uymuyor ya da geçerli takvim günü değil; bir tarih `as_of`'tan sonra; tutar hücresi ondalık desene uymuyor ya da < 0; bir eşik listesi dizi değil, boş ya da 8'den çok öğeli, öğesi metin değil ya da ondalık desene uymuyor, ya da kesin artan değil; `decimals` tam sayı yazımı değil ya da 0–8 dışında; `monetary`'nin tam kısmı 32 basamağı aşıyor.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir).

## Elle hesaplanmış örnekler

### Örnek 1: `decimals` 2; iki eşikli listeler, eşiğe eşit recency, yuvarlanmış ile kesin M farkı, harf duyarlı sıra

Girdi (satırlar karışık sırada; `C`'nin `2026-03-31` tarihli iki satırı iki ayrı alımdır):

```json
{"table":{"columns":["musteri","tarih","tutar"],"rows":[
 ["A","2026-03-01","120.50"],["B","2026-01-01","99.995"],["C","2026-03-31","250"],
 ["A","2026-03-20","80"],["b","2025-12-31","0"],["C","2026-03-31","250"],
 ["A","2026-01-15","300.125"],["C","2026-02-28","10"],["C","2025-11-30","0.5"]]},
 "customer_column":"musteri","date_column":"tarih","amount_column":"tutar",
 "as_of":"2026-03-31","r_edges":["30","90"],"f_edges":["2","4"],"m_edges":["100","500"],"decimals":2}
```

Hesap:
- A: en geç `2026-03-20` → recency 11; frequency 3; M = 120.50 + 80 + 300.125 = 500.625 → `500.63`. r: 11 ≤ 30 ve 11 ≤ 90 → 3; f: 3 ≥ 2, 3 < 4 → 2; m: 500.625 ≥ 100 ve ≥ 500 → 3 → `323`.
- B: `2026-01-01` → `2026-03-31` = 31 (1 ocak → 1 şubat) + 28 (1 şubat → 1 mart; 2026 artık değil) + 30 (1 mart → 31 mart) = 89 gün; frequency 1; M = 99.995 → `100.00`. r: 89 > 30, 89 ≤ 90 → 2; f: 1 < 2 → 1; m: kesin 99.995 < 100 → 1 (yazılan `100.00` olsa da) → `211`.
- C: en geç `2026-03-31` → recency 0; frequency 4; M = 250 + 250 + 10 + 0.5 = 510.5 → `510.50`. r 3; f: 4 ≥ 2 ve 4 ≥ 4 → 3; m 3 → `333`.
- b: `2025-12-31` → `2026-03-31` = 90 gün; frequency 1; M = 0 → `0.00`. r: 90 ≤ 90 (eşit, dahil) → 2; f 1; m 1 → `211`.
- Sıra: `"A"` (U+0041) < `"B"` (U+0042) < `"C"` (U+0043) < `"b"` (U+0062).

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["customer","recency_days","frequency","monetary","r_score","f_score","m_score","rfm"],"rows":[
 ["A","11","3","500.63","3","2","3","323"],
 ["B","89","1","100.00","2","1","1","211"],
 ["C","0","4","510.50","3","3","3","333"],
 ["b","90","1","0.00","2","1","1","211"]]}}}
```

### Örnek 2: `decimals` 0; tek eşikli listeler, artık gün, tam yarı

Girdi:

```json
{"table":{"columns":["id","d","amt","kanal"],"rows":[
 ["x","2024-02-28","999.5",""],["y","2024-03-01","600","web"],["y","2024-02-29","400.4","app"]]},
 "customer_column":"id","date_column":"d","amount_column":"amt",
 "as_of":"2024-03-01","r_edges":["0"],"f_edges":["2"],"m_edges":["1000"],"decimals":0}
```

Hesap:
- x: `2024-02-28` → `2024-03-01` = 2 gün (2024 artık yıl, `2024-02-29` arada); frequency 1; M = 999.5 → tam yarı, `half_up` → `1000`. r: 2 > 0 → 1; f: 1 < 2 → 1; m: kesin 999.5 < 1000 → 1 → `111`.
- y: en geç `2024-03-01` → recency 0; frequency 2; M = 1000.4 → `1000`. r: 0 ≤ 0 → 2; f: 2 ≥ 2 → 2; m: 1000.4 ≥ 1000 → 2 → `222`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["customer","recency_days","frequency","monetary","r_score","f_score","m_score","rfm"],"rows":[
 ["x","2","1","1000","1","1","1","111"],
 ["y","0","2","1000","2","2","2","222"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: `{"table":{"columns":["musteri","tarih","tutar"],"rows":[]},"customer_column":"musteri","date_column":"tarih","amount_column":"tutar","as_of":"2026-03-31","r_edges":["30"],"f_edges":["2"],"m_edges":["100"],"decimals":2}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["customer","recency_days","frequency","monetary","r_score","f_score","m_score","rfm"],"rows":[]}}}`

### Örnek 4: geçersiz girdiler

Her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Örnek 2'de bir tarih `"2024-03-02"` (`as_of`'tan sonra), `"2023-02-29"`, `"2024-3-1"` ya da `""`.
- Örnek 2'de bir tutar `"-1"`, `"1,5"` ya da `""`; bir müşteri hücresi `""` ya da `" "`.
- Örnek 3'te (satırsız) `"as_of":"2026-02-30"`; `"r_edges":[]`; `"f_edges":["2","2.0"]` (kesin artan değil); `"m_edges":[100]` (öğe metin değil); 9 öğeli bir eşik listesi; `"decimals":9`.
- `"amount_column":"tarih"` (`date_column` ile aynı); `"customer_column":"Musteri"` (harf duyarlı, tabloda yok).
- Fazla alan (ör. `"weights"`) ya da eksik alan (ör. `as_of` yok).
