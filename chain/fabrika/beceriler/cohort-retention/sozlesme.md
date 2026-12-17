# cohort-retention 0.1.0 sözleşmesi

Görev: sipariş ya da etkinlik satırlarından her müşteriyi ilk göründüğü aya (kohort) atar ve her kohort için sonraki her ayda en az bir satırı olan müşterilerin kohort boyutuna oranını (elde tutma) yeni bir tablo olarak döndürür. Kaynak: kohort analizinin kamuya açık genel tanımı (aynı dönemde başlangıç olayını yaşayan birimler bir kohort oluşturur ve kohort zaman içinde izlenir; demografi ve epidemiyolojide yaygın yöntem) ve müşteri elde tutma oranının genel tanımı (kohorttan belirli bir dönemde yeniden etkin olan müşterilerin kohort boyutuna oranı). Tanımlar burada kendi sözlerimizle yazılmıştır; hiçbir kitaptan, yayından ya da yazılımdan metin, tablo veya kod alınmamıştır.

Girdi: `{"table": ortak tablo, "customer_column": ad, "period_column": ad, "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunludur; başka alan yok; `customer_column` ile `period_column` farklı adlardır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: aylık kohort elde tutma tablosu. Tarihi aya çevirmek date-to-period'un (`"period":"month"`) işidir; bu beceri tarih okumaz, yalnız `YYYY-MM` dönem etiketi okur. Uygulama 041-07'de zincir csv-table-read → date-to-period (aylık) → cohort-retention → table-xlsx-write biçimindedir. Matris (pivot) biçimine çevirmek, sıralamak ya da eşik işaretlemek ayrı becerilerin işidir.
- Kapsam dışı: haftalık, çeyreklik, yıllık ya da günlük dönemler; gelir (tutar) kohortu ve tutar ağırlıklı elde tutma; kayıp (churn) tanımı ve kayıp oranı; "k. aydan sonra herhangi bir zamanda dönen" (sınırsız/yuvarlanan) elde tutma; müşteri kazanım kanalı ya da başka özellikle kohort bölme; kohortun ilk ayının kısmi olmasına göre düzeltme. Bunlar bu becerinin girdisi ya da çıktısı değildir.

## Tablo ve hücreler

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`, yalnız bu iki alan; en az bir sütun. Sütun adları boş olmayan ve birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- Ad eşleşmesi birebir dizgi eşitliğidir: harf duyarlı (`Musteri` ≠ `musteri`), kırpma yok. Yalnız boşluktan oluşan ad (`" "`) boş sayılmaz, geçerli bir addır ve birebir eşleşir. Boş ad (`""`) geçersizdir. İstekteki ad alanları JSON metnidir (`null`, sayı, dizi geçersiz).
- `customer_column` ve `period_column` tabloda vardır (satır olmasa da denetlenir).
- Müşteri hücresi boş (`""`) olamaz ve yalnız boşluk karakterlerinden oluşamaz; boşluk karakteri, paketin sabitlenmiş Python sürümünde `str.isspace()` doğru dönen karakterdir (boşluk, sekme, satır sonları, U+00A0, U+3000 gibi). Müşteri değerleri birebir dizgi eşitliğiyle karşılaştırılır: kırpma, harf katlama ve Unicode normalleştirmesi yoktur (`"M1"`, `"m1"` ve `" M1"` üç ayrı müşteridir). Başta ya da sonda boşluk taşıyan değer (yalnız boşluktan oluşmadıkça) geçerlidir ve ayrı bir müşteri olarak sayılır.
- Dönem hücresi tam olarak `^[0-9]{4}-(0[1-9]|1[0-2])$` desenine uyar ve yıl `0001`–`9999` aralığındadır: dört haneli yıl, tire, iki haneli ay `01`–`12`. Geçersiz örnekler: `""`, `" 2026-01"`, `"2026-1"`, `"2026-00"`, `"2026-13"`, `"0000-05"`, `"2026/01"`, `"2026-01-15"`, `"2026-Q1"`, `"2026-W01"`. Bu biçim date-to-period'un `month` çıktısıyla aynıdır.
- Adı geçmeyen sütunlar (tutar, tarih, sipariş kimliği vb.) hiç denetlenmez, hesaba girmez ve çıkışa taşınmaz.
- Bir müşterinin satırları tabloda ardışık ya da sıralı olmak zorunda değildir. Aynı (müşteri, ay) ikilisinin birden çok satırı geçersiz değildir ve o ay için bir kez sayılır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Parametreler

- `decimals`: JSON tam sayı yazımı (kesir ya da üs yok; `2.0`, `2e0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8. Satır olmasa da doğrulanır.

## Hesap

- Ay sırası: `YYYY-MM` için i = YYYY × 12 + (MM − 1). İki ayın farkı i farkıdır (`2026-01` − `2025-12` = 1). Sabit genişlikli biçim yüzünden dizgi sırası takvim sırasıyla aynıdır.
- Müşterinin kohortu = o müşterinin bütün satırlarındaki en küçük (en erken) ay.
- Kohort boyutu S(c) = kohortu c olan farklı müşteri sayısı (≥ 1).
- L = bütün tablodaki en büyük (en geç) ay; her kohort bu ortak son aya kadar izlenir.
- c kohortu için ay endeksi k = 0, 1, …, i(L) − i(c); her k bir takvim ayıdır. Verinin hiçbir satırının bulunmadığı ara aylar da (takvimde boşluk) satır olarak yazılır; ay atlanmaz.
- active(c, k) = kohortu c olan ve i(c) + k ayında en az bir satırı bulunan farklı müşteri sayısı. Kohortun dışındaki müşteriler (o ayda ilk kez görünenler dahil) sayılmaz.
- k = 0'da her müşteri kendi kohort ayında görünmüştür; active(c, 0) = S(c) ve oran her zaman 1'dir.
- Oran = active(c, k) / S(c), kesin kesir (Fraction); `decimals` kesir basamağına `half_up` (tam yarıda yukarı: 1/4 = 0.25 → `decimals` 1 ile `0.3`; 1/2 → `decimals` 0 ile `1`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`1` → `decimals` 2 ile `1.00`); `decimals` 0 ise nokta yazılmaz. Yuvarlama yalnız bu son adımdadır. Oran 0 ile 1 arasındadır; `-0` oluşmaz.
- Kayan nokta kullanılmaz. Sayımlar ve oranlar giriş boyutuyla sınırlı olduğundan ortak ondalık desenin 32 tam basamak sınırı aşılamaz.

## Çıkış

- Çıkış yeni bir tablodur; girdi sütunları taşınmaz. Sütunlar bu sırayla: `cohort`, `period_index`, `cohort_size`, `active_customers`, `retention`.
  - `cohort`: kohort ayı, girdideki `YYYY-MM` biçiminde.
  - `period_index`: k, başında sıfır olmayan ondalıksız tam sayı metni (`"0"`, `"12"`).
  - `cohort_size`: S(c), ondalıksız tam sayı metni; aynı kohortun bütün satırlarında aynıdır.
  - `active_customers`: active(c, k), ondalıksız tam sayı metni (`"0"` olabilir).
  - `retention`: yukarıdaki yuvarlanmış oran.
- Girdi tablosunda bu adlarda sütun bulunması ya da `customer_column`/`period_column` adının bunlardan biri olması sorun değildir.
- Satır sırası: `cohort` artan (takvim sırası), aynı kohortta `period_index` sayısal değerce artan. Her (kohort, k) ikilisi tam bir kez yazılır.
- Satır sayısı = Σ (i(L) − i(c) + 1), bütün kohortlar üzerinden. Üst sınır: en çok 10.000 çıktı satırı; 10.000 geçerli, 10.001 ve üstü bütün girdiyi INVALID_INPUT yapar. Örnek: tek müşterinin iki satırı `2000-01` ve `2833-04` ise tek kohort, k = 0…9999, 10.000 satır (geçerli); ikinci satır `2833-05` olursa 10.001 satır (geçersiz).
- Satırsız girdi tablosu: beş çıkış sütun adını taşıyan satırsız tablo `{"ok":true,"result":{"table":{"columns":["cohort","period_index","cohort_size","active_customers","retention"],"rows":[]}}}`. Ad kuralları ve `decimals` yine denetlenir.
- Bütün hücreler metindir. Yanıt standart §5.2 gereği JCS baytları ve tek LF ile yazılır.
- Belirlenimli: aynı girdi (satır sırası farklı olsa bile aynı satır kümesi) her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat dilimi, gerçek zaman, ortam değişkeni sonucu etkilemez (L verinin kendisinden gelir, bugünün tarihinden değil).

## Hata

- Şemaya ya da bu sözleşmedeki herhangi bir koşula uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bütün geçersizlik durumları aynı yanıtı verdiğinden denetim sırası sonucu değiştirmez.
- Geçersiz durumların tam listesi: eksik ya da fazla alan; `table` ortak tablo değil (sütun yok, sütun adı boş ya da yinelenen, satır genişliği farklı, metin olmayan hücre, `columns`/`rows` dışında alan); ad alanı metin değil ya da boş; `customer_column` ya da `period_column` tabloda yok ya da ikisi aynı; boş ya da yalnız boşluklu müşteri hücresi; dönem hücresi desene uymuyor ya da yıl `0000`; `decimals` tam sayı yazımı değil ya da 0–8 dışında; çıktı satır sayısı > 10.000.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir).

## Elle hesaplanmış örnekler

### Örnek 1: `decimals` 2; sırasız satırlar, yinelenen satır, aktifsiz ay

Girdi (satırlar karışık sırada; A'nın `2026-01` satırı iki kez geçer ve bir kez sayılır; `tutar` denetlenmez):

```json
{"table":{"columns":["musteri","ay","tutar"],"rows":[
 ["A","2026-03","10"],["D","2026-02","5"],["B","2026-01",""],["E","2026-04","x"],
 ["A","2026-01","7"],["C","2026-01","1"],["D","2026-03","2"],["B","2026-02","3"],
 ["E","2026-02","4"],["D","2026-04","8"],["A","2026-01","9"]]},
 "customer_column":"musteri","period_column":"ay","decimals":2}
```

Hesap: kohortlar A `2026-01`, B `2026-01`, C `2026-01`, D `2026-02`, E `2026-02`. L = `2026-04`.
- Kohort `2026-01`, S = 3 {A, B, C}; k = 0…3. k0 `2026-01`: 3 → 3/3 → `1.00`; k1 `2026-02`: B → 1/3 → `0.33`; k2 `2026-03`: A → 1/3 → `0.33`; k3 `2026-04`: kimse yok (E bu ayda görünür ama kohortu `2026-02`'dir) → 0 → `0.00`.
- Kohort `2026-02`, S = 2 {D, E}; k = 0…2. k0: 2 → `1.00`; k1 `2026-03`: D → 1/2 → `0.50`; k2 `2026-04`: D, E → 2/2 → `1.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["cohort","period_index","cohort_size","active_customers","retention"],"rows":[
 ["2026-01","0","3","3","1.00"],
 ["2026-01","1","3","1","0.33"],
 ["2026-01","2","3","1","0.33"],
 ["2026-01","3","3","0","0.00"],
 ["2026-02","0","2","2","1.00"],
 ["2026-02","1","2","1","0.50"],
 ["2026-02","2","2","2","1.00"]]}}}
```

### Örnek 2: `decimals` 1; yıl geçişi, veride boş ay, harf duyarlılığı, `half_up` tam yarı

Girdi:

```json
{"table":{"columns":["cust","period"],"rows":[
 ["P","2025-12"],["Q","2025-12"],["R","2025-12"],["S","2025-12"],
 ["T","2026-01"],["p","2026-01"],["P","2026-02"]]},
 "customer_column":"cust","period_column":"period","decimals":1}
```

Hesap: `P` ile `p` ayrı müşterilerdir. Kohortlar P, Q, R, S `2025-12`; T, p `2026-01`. L = `2026-02`.
- Kohort `2025-12`, S = 4; k = 0…2. k0: 4/4 → `1.0`; k1 `2026-01`: kohorttan kimse yok (T ve p başka kohort) → 0 → `0.0`; k2 `2026-02`: P → 1/4 = 0.25 → tam yarı, `half_up` → `0.3` (`half_even` olsaydı `0.2`).
- Kohort `2026-01`, S = 2 {T, p}; k = 0…1. k0: 2/2 → `1.0`; k1 `2026-02`: 0 → `0.0`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["cohort","period_index","cohort_size","active_customers","retention"],"rows":[
 ["2025-12","0","4","4","1.0"],
 ["2025-12","1","4","0","0.0"],
 ["2025-12","2","4","1","0.3"],
 ["2026-01","0","2","2","1.0"],
 ["2026-01","1","2","0","0.0"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: `{"table":{"columns":["musteri","ay"],"rows":[]},"customer_column":"musteri","period_column":"ay","decimals":2}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["cohort","period_index","cohort_size","active_customers","retention"],"rows":[]}}}`

### Örnek 4: geçersiz girdiler

Her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Örnek 2'de bir dönem hücresi `"2026-13"`, `"2026-1"`, `"2026-00"`, `"0000-12"`, `"2026-01-15"` ya da `""`.
- Örnek 2'de bir müşteri hücresi `""` ya da `"   "`.
- `"period_column":"Period"` (tabloda `period` var; harf duyarlı); `"customer_column":"period"` (iki ad aynı).
- Örnek 3'te `"decimals":9`, `"decimals":-1` ya da `"decimals":"2"` (satır olmasa da doğrulanır).
- Fazla alan (ör. `"granularity":"week"`) ya da eksik alan (ör. `decimals` yok).
- Tek müşterinin `2000-01` ve `2833-05` satırları (10.001 çıktı satırı).
