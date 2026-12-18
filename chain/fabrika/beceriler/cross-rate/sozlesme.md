# cross-rate 0.1.0 sözleşmesi

Görev: her satırda ortak bir para birimi X üzerinden verilen iki kurdan (1 A = r1 X, 1 B = r2 X) A/B çapraz kurunu (1 A = r1 / r2 B) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: genel kambiyo aritmetiği (ortak para birimi üzerinden oran); kamuya açık başvuru, ABD Federal Reserve Kurulu H.10 "Foreign Exchange Rates" yayınının kotasyon düzeni (ABD hükümeti eseri, kamu malı): kurlar tek ortak para birimine (USD) göre verilir; bu düzende iki para birimi arasındaki kur, aynı ortak birime göre yazılmış iki kurun oranıyla elde edilir. Tanım kendi sözlerimizle yazılmıştır; yayından tablo ya da metin kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "rate_a_column": ad, "rate_b_column": ad, "cross_rate_column": ad, "decimals": 0–8 tam sayı}`; beş alan da zorunludur, başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` nesnesidir; tabloda başka alan yok.

- Bir satır = bir çapraz kur hesabı. `rate_a_column` hücresi r1'dir (1 A kaç X eder), `rate_b_column` hücresi r2'dir (1 B kaç X eder). Sonuç 1 A'nın kaç B ettiğidir. A, B ve X'in hangi para birimleri olduğu beceriye verilmez ve sonucu değiştirmez; satırdaki iki kurun aynı ortak X'e göre yazılmış olması kullanıcının sorumluluğudur, beceri bunu denetleyemez.
- Yalnız bu tek kotasyon yönü desteklenir. Ters kotasyon (1 X = r A) desteklenmez ve isteğe yön, kip ya da ters çevirme alanı konmaz (standart §3: bağımsız iş seçen kip alanı yasak); ters kotasyon gerekiyorsa ayrı bir beceridir.
- Yalnız tek (orta) kur işlenir. Alış-satış makası, alış ve satış kurları için ayrı sütunlar, komisyon ve marj kapsam dışıdır.
- Bu beceri döviz alım-satım işlemi yapmaz, kur kotasyonu vermez; yasal bildirim ya da vergi hesabı değildir. Yalnız verilen iki sayının oranını hesaplar.
- r1 ve r2 ondalık metin ve > 0 (sıfır, `-0` ve negatif değer geçersiz).
- Hesap: çapraz kur = r1 / r2, kesin kesir (Fraction) olarak hesaplanır; kayan nokta kullanılmaz. Yalnız yazılan değer `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.23445`, `decimals` 4 → `1.2345`; `half_even` olsaydı `1.2344` olurdu) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `1.5` → `2`).
- Yuvarlanmış sonuç sıfır olabilir (çok küçük oran); bu geçerlidir ve işaretsiz yazılır (`decimals` 2 → `0.00`). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (ör. çok büyük r1, çok küçük r2) bütün girdi INVALID_INPUT olur.
- `decimals` JSON tam sayısıdır, 0 ile 8 arasında (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz) ve satır olmasa da doğrulanır.
- `rate_a_column` ile `rate_b_column` farklıdır ve ikisi de tabloda vardır; `cross_rate_column` tabloda yoktur (dolayısıyla ikisinden de farklıdır).
- Sütun adları ve istekteki adlar birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır (`USD_TRY` ≠ `usd_try`), kırpma yapılmaz (`" r1"` ≠ `"r1"`). İstekteki adlar boş olmayan metindir; yalnız boşluktan oluşan ad (ör. `" "`) sıradan bir addır, kırpılmaz ve tabloda aynen bulunmalıdır (yeni sütun adı olarak da kabul edilir). Tablo başlığı en az bir sütun içerir; sütun adları boş olmayan ve benzersiz metinlerdir.
- Her satır başlık genişliğindedir; her hücre JSON metnidir. Adı geçmeyen sütunların hücreleri denetlenmez (boş metin, boşluk, harf olabilir) ve olduğu gibi kopyalanır. Adı geçen iki sütunda boş hücre (`""`) ya da boşluk içeren hücre ondalık metin değildir, geçersizdir.
- Para birimi kodları: beceri para birimi kodunu girdi olarak okumaz. Kodlar (ISO 4217 biçiminde üç büyük harf, ör. USD, EUR, TRY) tabloda adı geçmeyen sütunlarda durabilir ve denetlenmez. Fabrikada bir beceri kod denetlediğinde yalnız biçim (`^[A-Z]{3}$`) denetlenir, kodun gerçek bir ISO kodu olup olmadığına bakılmaz.
- Çıkış: girdi sütunları aynı sırayla, sonra `cross_rate_column`; satırlar girdi sırasıyla, her satırın girdi hücreleri değişmeden kopyalanır, yeni hücre sona eklenir. Yinelenen satırlar (aynı değerler) ayrı ayrı işlenir; tekilleştirme ya da sıralama yapılmaz.
- Satırsız tablo: yalnız sütun adı eklenir, `rows` boş kalır (`decimals` ve sütun kuralları yine denetlenir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, virgül, baştaki ya da sondaki boşluk geçersiz; baştaki sıfırlar kabul edilir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Belirlenimlilik: aynı girdi her işletim sisteminde ve her çağrıda bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam değişkeni sonucu etkilemez.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı (örneğin istekte iki kez `decimals`) standart §5.2 gereği `INVALID_JSON` ("Girdi geçerli JSON değil."), çıkış 2.

## Örnekler (elle hesaplı)

Örnek 1, `decimals` 4. Satırlar: 35.20 / 32.00 = 1.1 → `1.1000`; 2.4689 / 2 = 1.23445 → tam yarı, sıfırdan uzağa `1.2345`; 41.30 / 35.20 = 413/352 = 1.17329545… → `1.1733`.

```json
{"table":{"columns":["parite","a_x","b_x"],"rows":[["EUR/USD","35.20","32.00"],["AAA/BBB","2.4689","2"],["GBP/EUR","41.30","35.20"]]},"rate_a_column":"a_x","rate_b_column":"b_x","cross_rate_column":"capraz","decimals":4}
```

```json
{"ok":true,"result":{"table":{"columns":["parite","a_x","b_x","capraz"],"rows":[["EUR/USD","35.20","32.00","1.1000"],["AAA/BBB","2.4689","2","1.2345"],["GBP/EUR","41.30","35.20","1.1733"]]}}}
```

Örnek 2, `decimals` 0; `not` sütunu adı geçmediği için boş hücresi denetlenmez. 9 / 6 = 1.5 → `2`; 7 / 2 = 3.5 → `4`; 1 / 3 = 0.333… → `0`.

```json
{"table":{"columns":["r1","r2","not"],"rows":[["9","6",""],["7","2","x"],["1","3"," "]]},"rate_a_column":"r1","rate_b_column":"r2","cross_rate_column":"r1_r2","decimals":0}
```

```json
{"ok":true,"result":{"table":{"columns":["r1","r2","not","r1_r2"],"rows":[["9","6","","2"],["7","2","x","4"],["1","3"," ","0"]]}}}
```

Örnek 3, satırsız tablo:

```json
{"table":{"columns":["r1","r2"],"rows":[]},"rate_a_column":"r1","rate_b_column":"r2","cross_rate_column":"capraz","decimals":2}
```

```json
{"ok":true,"result":{"table":{"columns":["r1","r2","capraz"],"rows":[]}}}
```

Örnek 4, geçersiz: ikinci satırda r2 = `0` (> 0 değil); ilk satır geçerli olsa da sonuç verilmez.

```json
{"table":{"columns":["r1","r2"],"rows":[["35.20","32.00"],["1","0"]]},"rate_a_column":"r1","rate_b_column":"r2","cross_rate_column":"capraz","decimals":2}
```

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```
