# lactation-305d 0.1.0 sözleşmesi

Görev: laktasyon (grup) başına, doğumdan sonraki gün (DIM) ve günlük süt verimi kontrol günü kayıtlarından, verilen laktasyon uzunluğu L'ye kadarki toplam süt verimini kontrol aralığı yöntemiyle (Test Interval Method) aradeğerleyerek hesaplar ve grup başına bir satırlık özet tablo döndürür. Kaynak: Sargent, F.D., Lytton, V.H., Wall, O.G. (1968), "Test interval method of calculating Dairy Herd Improvement Association records", Journal of Dairy Science 51:170–179 (USDA çalışanlarının ABD hükümeti çalışması; yöntemin özgün tanımı). Aynı yöntem ICAR kılavuzunda da "Test Interval Method" adıyla anılır; ICAR metni ya da ırk/uzatma katsayısı tabloları kopyalanmamış, yalnız genel bilgi olan yöntem kendi sözlerimizle yazılmış, uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "dim_column": ad, "yield_column": ad, "group_columns": [ad, ...], "lactation_length": tam sayı değerli ondalık metin, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: kontrol günü kayıtlarından L günlük toplam verim. Beceri satırları sıralamaz (gerekiyorsa önce table-sort-rows), süzmez (table-filter-rows), birleştirmez (table-join), birim çevirmez, eşik işaretlemez (table-threshold-flag) ve dosya yazmaz (table-xlsx-write).
- L (`lactation_length`) gömülü değildir ve varsayılanı yoktur; 305 günlük verim için `"305"` verilir. Kısa laktasyonları L'ye uzatma (projeksiyon/extension) katsayıları, ırk standartları, yaş-mevsim düzeltmeleri, kontrol aralığı uzunluğu üst sınırı, ilk kontrol için en geç gün kuralı ve kuru dönem/laktasyonun L'den önce bitmesi modellenmez: aralık ne kadar uzun olursa olsun aynı formül uygulanır ve son kontrolden sonra verim L'ye kadar sabit sayılır.
- Enerji düzeltilmiş süt (ECM), yağ/protein verimi kapsam dışıdır; yalnız `yield_column`'daki tek bir verim büyüklüğü toplanır.

## Birimler (bağlayıcı)

- DIM gündür (doğum günü gün 0; ilk gün 1). Günlük verim girdideki birimdedir (ör. kg/gün); `total_yield` aynı kütle birimindedir (verim birimi × gün, ör. kg). Beceri birim dönüşümü yapmaz ve birimi denetleyemez.

## Girdi değerleri

- `dim_column` hücreleri: ondalık metin, tam sayı değerli (`10.0` tam sayıdır ve 10 sayılır; `10.5` geçersiz), ≥ 1 (`0`, `-0`, `-3` geçersiz). Baştaki sıfırlar geçerlidir (`045` = 45).
- `yield_column` hücreleri: ondalık metin, ≥ 0 (`-0` sıfırdır ve geçerlidir; `0` geçerlidir).
- `lactation_length` (L): JSON metni olarak ondalık metin, tam sayı değerli, ≥ 1 (`"305"`, `"305.0"` geçerli ve 305; `"0"`, `"-305"`, `"305.5"` geçersiz; JSON sayısı `305` geçersiz). Üst sınırı yoktur (desenin 32 tam basamağı dışında). Satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.
- `group_columns`: JSON dizisi (boş olabilir); her öğe tabloda bulunan bir sütun adıdır (JSON metni); öğeler birbirinden farklıdır; `dim_column` ya da `yield_column` ile aynı olamaz. `dim_column` ile `yield_column` birbirinden farklıdır. `group_columns` dizi değilse (ör. tek metin `"inek"`, `null`) ya da öğesi metin değilse girdi geçersizdir.

## Gruplama ve sıra

- `group_columns` boş değilse her satırın grup anahtarı, bu sütunların hücrelerinin `group_columns` sırasıyla oluşturduğu metin dizisidir; iki satır yalnız bütün anahtar hücreleri birebir dizgi eşitse aynı gruptadır (harf duyarlı, kırpma yok: `A` ile `a`, `A` ile `A ` ayrı gruplardır). Grup sütunlarının hücreleri denetlenmez: boş metin (`""`) ve yalnız boşluk geçerli birer anahtar değeridir.
- `group_columns` boşsa bütün tablo tek bir laktasyondur (tek grup).
- Her grup ayrı bir laktasyondur. Bir grubun satırları tabloda ardışık olmak zorunda değildir (gruplar iç içe geçebilir); grubun kayıtları tablodaki görülme sırasıyla alınır.
- Bir grubun içinde DIM'ler bu sırada sayısal değerce kesin artan olmalıdır. Aynı DIM'in iki kez görülmesi (`10` ile `10.0` dahil) ya da azalan sıra girdiyi geçersiz yapar; beceri sıralama yapmaz. Farklı grupların DIM'leri birbiriyle karşılaştırılmaz.
- Tek kayıtlı grup geçerlidir.

## Hesap

Kesin kesir (Fraction) aritmetiği; kayan nokta ve ara yuvarlama yoktur. Bir grubun kayıtları (d1, y1), …, (dn, yn), d1 < d2 < … < dn. Verim eğrisi f(t), t ≥ 0 için şöyle tanımlanır: 0 ≤ t ≤ d1 iken f(t) = y1 (ilk kontrolden önce, doğum gününe kadar ilk kontrol verimi sabit); di ≤ t ≤ d(i+1) iken iki kontrol arasında doğrusal; t ≥ dn iken f(t) = yn (son kontrolden sonra son verim sabit). Toplam verim T = f'nin 0'dan L'ye integralidir. Açık hâliyle:

1. L ≤ d1 ise (ilk kontrol L'de ya da sonrasında): T = y1 × L.
2. Aksi hâlde T = y1 × d1 (ilk kontrolden önceki dönem) + her ardışık çift için, d(i+1) ≤ L oldukça, (yi + y(i+1)) / 2 × (d(i+1) − di) (yamuk kuralı) + kuyruk:
   - dn ≤ L ise kuyruk = yn × (L − dn) (dn = L ise 0);
   - dn > L ise dk < L < d(k+1) olan ilk çift için L'deki değer yL = yk + (y(k+1) − yk) × (L − dk) / (d(k+1) − dk) (doğrusal aradeğer) ve kuyruk = (yk + yL) / 2 × (L − dk); d(k+1)'den sonraki kayıtlar toplamı etkilemez. (L tam bir kontrol gününe eşitse o çift yamuk kuralına girer, kuyruk 0'dır.)

Tek kayıt: L ≥ d1 ise y1 × d1 + y1 × (L − d1) = y1 × L; L < d1 ise yine y1 × L. Yani tek kayıtlı grupta her zaman T = y1 × L.

Yazım:
- `total_yield`: kesin T bir kez `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `5293.25`, `decimals` 1 → `5293.3`; `half_even` olsaydı `5293.2`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). T ≥ 0'dır; `-0` yazılmaz.
- `test_count`: grubun bütün kayıt (satır) sayısıdır; L'den sonraki kayıtlar da sayılır. Ondalıksız tam sayı metni.
- `first_dim`, `last_dim`: grubun ilk ve son kaydının DIM'i (d1 ve dn; L'den büyük olabilir), en kısa tam sayı biçiminde: baştaki sıfırlar ve kesir kısmı atılır (`045`→`45`, `150.0`→`150`).
- 32 tam basamak sınırı: herhangi bir grubun yuvarlanmış `total_yield` değerinin tam kısmı 32 basamağı aşarsa (≥ 10^32, yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük verim × çok büyük L) girdi geçersizdir; kısmi sonuç yazılmaz.

## Çıkış

- Çıkış girdi tablosu değil, yeni özet tablodur: önce `group_columns` sütunları verilen sırayla (hücreleri grubun anahtar değerleri, aynen), sonra sabit adlı sütunlar bu sırayla: `total_yield`, `test_count`, `first_dim`, `last_dim`. `group_columns` boşsa yalnız bu dört sütun vardır.
- Grup başına bir satır; satırlar grupların tabloda ilk görüldüğü sırayla.
- Sabit adların girdi tablosunda bulunması sorun değildir (adı geçmeyen sütunlar çıkışa taşınmaz), ama `group_columns` öğelerinden biri sabit dört addan biriyse girdi geçersizdir (çıkış sütun adları birbirinden farklıdır; harf duyarlı: `Total_Yield` sorun değildir).
- Satırsız tablo: satırsız sonuç, `{"columns": [group_columns..., "total_yield", "test_count", "first_dim", "last_dim"], "rows": []}`; `group_columns` boş olsa da satır yazılmaz (kayıt yoksa laktasyon yoktur). `lactation_length`, `decimals`, adı geçen sütunların varlığı ve farklılığı ve sabit ad çakışması yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`DIM` ile `dim` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (çıkış sütun adı dahil). Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); DIM ve verim hücreleri ile `lactation_length` buna uyar. DIM ve verim sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 10"`), `+10`, `.5`, `5.`, `5,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer verilmez, kayıp kontrol satırı atlanmaz.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve çıkışa taşınmaz.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir. Bir grup içinde yinelenen DIM geçersizdir (yukarıda); birebir aynı iki satır da aynı DIM'i taşıdığından geçersizdir.
- Kurala uymayan tek bir hücre ya da alan (hangi satırda ya da grupta olursa olsun) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin rasyonel aritmetik, sabit grup ve sütun sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (iki grup sütunu, iç içe gruplar, L 305, `decimals` 1; L'de kesme ve tam yarı yuvarlama):

Girdi: `{"table":{"columns":["inek","lak","gun","sut","not"],"rows":[["A","1","10","30",""],["B","2","20","25","x"],["A","1","40","34",""],["C","1","045","20.5",""],["A","1","75","31.5",""],["B","2","290","9.5",""],["A","1","300","12.2",""],["B","2","330","7.1","kuru"]]},"dim_column":"gun","yield_column":"sut","group_columns":["inek","lak"],"lactation_length":"305","decimals":1}`

Hesap:
- A/1, kayıtlar (10, 30), (40, 34), (75, 31.5), (300, 12.2): ilk dönem 30 × 10 = 300; 10→40: (30 + 34)/2 × 30 = 960; 40→75: (34 + 31.5)/2 × 35 = 1146.25; 75→300: (31.5 + 12.2)/2 × 225 = 4916.25; kuyruk 12.2 × (305 − 300) = 61. T = 7383.5 → `7383.5`.
- B/2, kayıtlar (20, 25), (290, 9.5), (330, 7.1): ilk dönem 25 × 20 = 500; 20→290: (25 + 9.5)/2 × 270 = 4657.5; 330 > 305: yL = 9.5 + (7.1 − 9.5) × 15/40 = 8.6, kuyruk (9.5 + 8.6)/2 × 15 = 135.75. T = 5293.25 → `5293.3` (tam yarı, half_up).
- C/1, tek kayıt (45, 20.5): T = 20.5 × 305 = 6252.5 → `6252.5`; `045` → `45`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["inek","lak","total_yield","test_count","first_dim","last_dim"],"rows":[["A","1","7383.5","4","10","300"],["B","2","5293.3","3","20","330"],["C","1","6252.5","1","45","45"]]}}}`, çıkış 0.

Örnek 2 (`group_columns` boş, bütün tablo tek laktasyon, L 60, `decimals` 0; L'den sonraki ikinci kayıt etkisiz ama sayılır):

Girdi: `{"table":{"columns":["gun","kg"],"rows":[["5","20"],["30","26"],["90","22"],["120","18"]]},"dim_column":"gun","yield_column":"kg","group_columns":[],"lactation_length":"60","decimals":0}`

Hesap: ilk dönem 20 × 5 = 100; 5→30: (20 + 26)/2 × 25 = 575; 90 > 60: yL = 26 + (22 − 26) × 30/60 = 24, kuyruk (26 + 24)/2 × 30 = 750; 120'deki kayıt toplamı etkilemez. T = 1425 → `1425`; `test_count` 4, `last_dim` 120.

Çıktı: `{"ok":true,"result":{"table":{"columns":["total_yield","test_count","first_dim","last_dim"],"rows":[["1425","4","5","120"]]}}}`, çıkış 0.

Örnek 3 (tek kayıt, ilk kontrol L'den sonra, `decimals` 1):

Girdi: `{"table":{"columns":["gun","kg"],"rows":[["150.0","12.25"]]},"dim_column":"gun","yield_column":"kg","group_columns":[],"lactation_length":"100","decimals":1}`

Hesap: L = 100 ≤ d1 = 150 → T = 12.25 × 100 = 1225 → `1225.0`; `150.0` → `150`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["total_yield","test_count","first_dim","last_dim"],"rows":[["1225.0","1","150","150"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["inek","lak","total_yield","test_count","first_dim","last_dim"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `lactation_length` `"0"` ya da `decimals` `9` INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): DIM hücresi `"0"`, `"-3"`, `"10.5"`, `""`, `" 10"`; verim hücresi `"-1"`, `""`, `"5,5"`, `"1e2"` (tablonun hangi satırında olursa olsun); Örnek 1'de A/1'in `40` satırı `10` ya da `10.0` olursa (aynı DIM) veya `9` olursa (azalan); `group_columns` `[]` iken Örnek 1 tablosu ilk satırı `["A","1","50","30",""]` olursa (tek laktasyonda 50'den sonra 20: azalan DIM); `lactation_length` `"0"`, `"-305"`, `"305.5"` ya da JSON sayısı `305`; `decimals` `9`, `-1`, `2.0` ya da `"2"`; `group_columns` `"inek"` (dizi değil), `["inek","inek"]`, `["gun"]`, `["total_yield"]` ya da tabloda olmayan ad; `dim_column` ile `yield_column` aynı; adı geçen sütun tabloda yok; fazladan alan (ör. `"method":"tim"`); eksik alan (ör. `group_columns` ya da `lactation_length` yok).
