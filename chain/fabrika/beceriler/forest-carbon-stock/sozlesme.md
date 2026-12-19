# forest-carbon-stock 0.1.0 sözleşmesi

Görev: her satırda gövde hacmi V, odun yoğunluğu D, biyokütle genişletme çarpanı BEF, kök/gövde oranı R ve karbon oranı CF'den canlı biyokütle karbon stokunu C = V × D × BEF × (1 + R) × CF (t C) hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: Hükümetlerarası İklim Değişikliği Paneli'nin (IPCC) kamuya açık yayımlanmış envanter yöntemi: IPCC Good Practice Guidance for Land Use, Land-Use Change and Forestry (2003), Bölüm 3.2 ve 2006 IPCC Guidelines for National Greenhouse Gas Inventories, Cilt 4 (AFOLU), Bölüm 2 ve 4'teki gövde hacminden yer üstü biyokütleye (D × BEF), kök/gövde oranıyla toplam canlı biyokütleye (1 + R) ve karbon oranıyla karbona (CF) geçen genel denklem. Denklem genel bilgi olarak kendi sözlerimizle alınmıştır; IPCC'nin varsayılan değer tabloları (odun yoğunlukları, BEF, R ve CF değerleri) kopyalanmamış ve gömülmemiştir; uygulama bağlamındaki depolardan kod alınmamıştır. Bu oturumda ağ olmadığı için denklemin yayınlardaki numarası doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanımdır.

Girdi: `{"table": ortak tablo, "volume_column": ad, "density_column": ad, "bef_column": ad, "root_shoot_column": ad, "carbon_fraction_column": ad, "decimals": 0–8 tam sayı}`; altı alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; beş sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın beş değerinden tek karbon stoku. D, BEF, R ve CF beceriye gömülmez ve türe göre seçilmez: her satırda sütun olarak gelir (tür ya da bölge değerleri gerekiyorsa önce zincirde table-join ile satıra eklenir). Meşcere ya da tür toplamı table-group-sum'ın işidir.
- Kapsam dışı: CO2 eşdeğerine çevirme (zincirde table-column-multiply ile 44/12 çarpanı uygulanır), ölü odun, döküntü ve toprak karbonu, yıllık artım ya da kayıp (stok farkı) yöntemleri, BCEF (hacimden doğrudan biyokütleye tek çarpan) biçimi (gerekirse D = 1 ve BEF = BCEF verilerek aynı beceriyle alınır), alana (ha) bölme ya da hektara çevirme (table-column-divide), hacmin kendisinin hesaplanması (tree-volume-huber, tree-volume-table).
- Çıktı ara değerleri (yer üstü biyokütle, toplam biyokütle) ayrı sütun olarak yazılmaz.

## Birimler (bağlayıcı)

- V: m³ (gövde hacmi). D: t kuru madde / m³. BEF: birimsiz (yer üstü biyokütle / gövde biyokütlesi). R: birimsiz (yer altı / yer üstü biyokütle). CF: t C / t kuru madde, kesir olarak (`0.47`; `47` değil). C (`carbon_t`): ton karbon (t C).
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: D kg/m³ verilirse (ör. `500`) sonuç 1000 kat büyük çıkar; beceri bunu sezmez. CF'nin yüzde olarak verilmesi (`47`) CF ≤ 1 kuralıyla geçersiz olur.

## Girdi değerleri

- V (`volume_column`): ondalık metin ve ≥ 0 (`0` ve `-0` geçerlidir ve C = 0 verir). Üst sınır yoktur.
- D (`density_column`): ondalık metin ve > 0 (`0`, `-0` geçersiz). Üst sınır yoktur.
- BEF (`bef_column`): ondalık metin ve > 0 (`0`, `-0` geçersiz). Üst sınır yoktur (BEF < 1 de kabul edilir; beceri ormancılıktaki anlamını denetlemez).
- R (`root_shoot_column`): ondalık metin ve ≥ 0 (`0` ve `-0` geçerlidir; kök biyokütlesi dahil edilmez demektir). Üst sınır yoktur.
- CF (`carbon_fraction_column`): ondalık metin, 0 < CF ≤ 1 (`0`, `-0` geçersiz; `1` geçerli; `1.00000001` geçersiz).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta (`float`) YASAKTIR. Girdi metinleri kesin kesre (Python `fractions.Fraction`) çevrilir (çevirme yuvarlamaz) ve çarpım kesirlerle kesin yapılır; sınırlı duyarlıklı Decimal bağlamında çarpma kullanılmaz (beş çarpanın kesin çarpımı 50 basamağı aşabilir):

1. C = V × D × BEF × (1 + R) × CF, kesin kesir (ara yuvarlama yok; işlem sırası sonucu değiştirmez).
2. C, `decimals` kesir basamağına `half_up` ile yuvarlanır: kesin değerin tam yarısında sıfırdan uzağa (C ≥ 0 olduğundan yukarı); `94.705` → `94.71`, `2.5` → `3` (`decimals` 0). `half_up` matematiksel kesin değere ve yalnız bu son adımda uygulanır.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). C ≥ 0'dır; eksi işaret çıkmaz. C = 0 (V = 0) ya da yuvarlanınca sıfır kalan sonuç `0`, `0.00` gibi yazılır ve geçerlidir; `-0` ya da üslü biçim yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış C'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük V, D ya da BEF) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`0.50` yine `0.50`), ardından sabit adlı `carbon_t` sütunu. Satır sayısı ve sırası değişmez.
- `carbon_t` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Carbon_t` farklı addır).
- Satırlar bağımsızdır: aynı bölme adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur. Tür sütunu (varsa) denetlenmez ve hesaba girmez.
- Satırsız tablo: yalnız `carbon_t` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`BEF` ile `bef` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen beş sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez; D ile CF aynı değerde olsa bile ayrı sütun olmalıdır).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 0.5"`), `+0.5`, `.5`, `5.`, `0,5`, `5e-1`, `%47`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin kesir aritmetiği; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (kesin)

Örnek 1 (`decimals` 2; tam yarı, V = 0; değerler gösterim amaçlıdır, IPCC tablolarından alınmamıştır):

Girdi: `{"table":{"columns":["bolme","V","D","BEF","R","CF"],"rows":[["B1","250","0.5","1.3","0.24","0.47"],["B2","0","0.5","1.3","0.24","0.47"],["B3","120.5","0.42","1.15","0.2","0.5"]]},"volume_column":"V","density_column":"D","bef_column":"BEF","root_shoot_column":"R","carbon_fraction_column":"CF","decimals":2}`

Hesap:
- B1: 250 × 0.5 = 125; × 1.3 = 162.5; × 1.24 = 201.5; × 0.47 = 94.705 (kesin 18941/200) → `94.71` (tam yarı, sıfırdan uzağa).
- B2: V = 0 → C = 0 → `0.00`.
- B3: 120.5 × 0.42 = 50.61; × 1.15 = 58.2015; × 1.2 = 69.8418; × 0.5 = 34.9209 → `34.92`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["bolme","V","D","BEF","R","CF","carbon_t"],"rows":[["B1","250","0.5","1.3","0.24","0.47","94.71"],["B2","0","0.5","1.3","0.24","0.47","0.00"],["B3","120.5","0.42","1.15","0.2","0.5","34.92"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 0; CF = 1 ve R = 0 sınırları, tam yarı, sıfıra yuvarlanan küçük stok; adı geçmeyen tür sütunu taşınır):

Girdi: `{"table":{"columns":["no","tur","hacim","yogunluk","bef","kok","cf"],"rows":[["N1","","10","0.6","1","0","1"],["N2","kayin","3","0.55","1.4","0.3","0.48"],["N3","x","5","0.5","1","0","1"],["N4","cam","0.3","0.35","1.25","0.27","0.49"]]},"volume_column":"hacim","density_column":"yogunluk","bef_column":"bef","root_shoot_column":"kok","carbon_fraction_column":"cf","decimals":0}`

Hesap:
- N1: 10 × 0.6 × 1 × 1 × 1 = 6 → `6`.
- N2: 3 × 0.55 = 1.65; × 1.4 = 2.31; × 1.3 = 3.003; × 0.48 = 1.44144 → `1`.
- N3: 5 × 0.5 × 1 × 1 × 1 = 2.5 → `3` (tam yarı, sıfırdan uzağa).
- N4: 0.3 × 0.35 = 0.105; × 1.25 = 0.13125; × 1.27 = 0.1666875; × 0.49 = 0.081676875 → `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","tur","hacim","yogunluk","bef","kok","cf","carbon_t"],"rows":[["N1","","10","0.6","1","0","1","6"],["N2","kayin","3","0.55","1.4","0.3","0.48","1"],["N3","x","5","0.5","1","0","1","3"],["N4","cam","0.3","0.35","1.25","0.27","0.49","0"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["bolme","V","D","BEF","R","CF","carbon_t"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da `2.0`, tabloda olmayan `bef_column`, iki parametreye aynı sütun adı ya da tabloda zaten `carbon_t` sütunu bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): V `"-1"`; D ya da BEF `"0"`, `"-0"` ya da `"-0.5"`; R `"-0.01"`; CF `"0"`, `"-0"`, `"1.00000001"` ya da `"47"`; adı geçen sütunda `""`, `" 0.5"`, `"0,5"`, `"5e-1"`; iki parametreye aynı sütun adı (ör. `density_column` ile `carbon_fraction_column` aynı); adı geçen sütun tabloda yok; tabloda `carbon_t` adlı sütun var; `decimals` `-1`, `"2"` ya da eksik; fazladan alan (ör. `"co2":true`, `"carbon_fraction":"0.47"` ya da `"output_column":"C"`); V `"10000000000000000000000000000000"` (10^31), D `"10"`, BEF ve CF `"1"`, R `"0"` (C = 10^32, 32 tam basamağı aşar; D `"9.99999999"` ile C = 99999999900000000000000000000000 geçerlidir).
