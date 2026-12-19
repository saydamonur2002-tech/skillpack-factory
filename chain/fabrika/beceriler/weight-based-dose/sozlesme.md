# weight-based-dose 0.1.0 sözleşmesi

**Uyarı (bağlayıcı):** Bu beceri bir hesap makinesidir, tıbbi öneri değildir. Doz değerleri (kilo başına doz mg/kg, günlük doz sayısı, tek doz üst sınırı) hekim reçetesinden ya da ürün etiketinden kullanıcı tarafından satır satır verilir. Beceri hiçbir ilaç verisi, ilaç adı, doz tablosu ya da varsayılan doz içermez; eksik değeri tamamlamaz. Sonucu bir sağlık profesyoneli denetlemelidir.

Görev: her satırda vücut ağırlığı ile kilo başına dozdan tek dozu ve günlük dozu kesin hesaplar, tek dozu verilen üst sınırla karşılaştırıp işaretler ve üç yeni sütun olarak tablonun sonuna ekler. Kaynak: ilaç hesaplarındaki kilo başına doz (mg/kg) tanımı, yani tek doz (mg) = vücut ağırlığı (kg) × kilo başına doz (mg/kg) ve günlük doz = tek doz × günlük doz sayısı; dozun "mg/kg" olarak ifade edilmesi ABD hükümeti yayınlarında (ör. ABD Gıda ve İlaç Dairesi, FDA belgeleri; kamu malı) kullanılan genel anlamıyladır. Tanım genel aritmetiktir ve burada kendi sözlerimizle yazılmıştır; ilaç prospektüsünden, ilaç veritabanından ya da doz kitabından değer, tablo ya da metin alınmamış, uygulama bağlamındaki depolardan (ör. Hossein-Sadeghian/Weight-based-dosing) kod alınmamıştır. Bu oturumda ağ olmadığı için tanımın belirli bir belgedeki yeri doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanım ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "weight_column": ad, "dose_per_kg_column": ad, "doses_per_day_column": ad, "max_single_column": ad, "single_dose_column": ad, "daily_dose_column": ad, "flag_column": ad, "decimals": 0–8 tam sayı}`; dokuz alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın kilo, mg/kg, günlük doz sayısı ve tek doz üst sınırından tek doz, günlük doz ve üst sınır işareti. Satırlar bağımsızdır; toplama, süzme ve sıralama yoktur. Okuma `csv-table-read`, yazma `table-xlsx-write` zincirin öteki adımlarıdır.
- Beceri dozu üst sınıra kırpmaz ve değiştirmez; yalnız işaretler. Üst sınırı aşan satırda da hesaplanan tek doz ve günlük doz olduğu gibi yazılır, `flag_column` `over` olur.
- Kapsam dışı (beceri bunları yapmaz ve denetlemez): vücut yüzey alanına (m²) göre doz, yaşa göre doz, böbrek ya da karaciğer işlevine göre doz ayarı, günlük doz üst sınırı (yalnız tek doz üst sınırı karşılaştırılır), birim dönüşümü (ör. g → mg, lb → kg, µg/kg → mg/kg, mg → mL), ilaç seçimi, etkileşim ve uygunluk denetimi, en küçük ölçülebilir miktara ya da tablet bölmesine yuvarlama.

## Birimler (bağlayıcı)

- Kilo: kilogram (kg). Kilo başına doz: mg/kg. Günlük doz sayısı: günde kaç kez (birimsiz tam sayı). Tek doz üst sınırı: mg.
- Çıktı: tek doz mg, günlük doz mg/gün. İşaret `ok` ya da `over`.
- Beceri birimi denetleyemez: kilo pound, doz µg/kg ya da üst sınır gram verilirse sonuç yanlış çıkar ve beceri bunu sezmez.

## Girdi değerleri

- Kilo w (`weight_column`): ondalık metin ve 0 < w ≤ 500 (`0`, `-0`, eksi değer ve `500.00000001` geçersiz; `500` geçerli).
- Kilo başına doz k (`dose_per_kg_column`): ondalık metin ve k ≥ 0 (`0` ve `-0` geçerlidir ve sıfırdır; eksi değer geçersiz). Ayrı üst sınır yoktur (desenin 32 tam basamağı).
- Günlük doz sayısı n (`doses_per_day_column`): tam sayı metni, desen `^[1-9][0-9]?$` ve 1 ≤ n ≤ 24; yani tam olarak `"1"`, `"2"`, …, `"24"` metinlerinden biri. `"0"`, `"25"`, `"01"`, `"2.0"`, `"-1"`, `"+2"`, `" 2"`, `""` geçersizdir (ondalık metin deseni burada uygulanmaz).
- Tek doz üst sınırı M (`max_single_column`): ondalık metin ve M > 0 (`0`, `-0`, eksi değer geçersiz).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap (kesin; bağlayıcıdır)

Kayan nokta (`float`) yasaktır. Girdi metinleri kesin kesre (`Fraction`) çevrilir. Her satırda:

1. S = w × k (kesin tek doz, mg).
2. D = S × n (kesin günlük doz, mg/gün). D, yuvarlanmamış S'den hesaplanır; yuvarlanmış tek doz ile n'nin çarpımı değildir.
3. İşaret: S > M ise `over`, değilse `ok`. Karşılaştırma kesin S ile kesin M arasındadır; eşitlik (S = M) `ok`'tur. Yuvarlanmış tek doz yazısı M'ye eşit görünse de kesin S > M ise işaret `over`'dır (aşağıdaki örnek 2, K-5).
4. Yalnız son adımda: S ve D ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `2.5`→`3`, `4.9995`→`5.00`) ile yuvarlanır.

Yazım ve sınır:
- Tek ve günlük doz her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `137`; 2 ise `543.00`). Değerler ≥ 0 olduğundan eksi işaret çıkmaz; sıfır doz `0`, `0.00` gibi yazılır, `-0` ya da üslü biçim yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış tek dozun ya da yuvarlanmış günlük dozun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi INVALID_INPUT'tur. Ör. w `500`, k `99999999999999999999999999999999` (S ≈ 5 × 10^34); ya da w `1`, k `99999999999999999999999999999999`, n `2` (S 32 basamağa sığar, D ≈ 2 × 10^32 sığmaz).

## Çıkış

- Sütun sırası: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`18.50` yine `18.50`, `-0` yine `-0`), ardından `single_dose_column`, `daily_dose_column`, `flag_column` bu sırayla.
- Satır sayısı ve sırası değişmez. Satırlar bağımsızdır: aynı ürün kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur.
- Satırsız tablo: yalnız üç yeni sütun adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı, ad çakışmaları ve öteki istek alanları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Kilo` ile `kilo` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen dört girdi sütunu tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Üç yeni sütun adı (`single_dose_column`, `daily_dose_column`, `flag_column`) tabloda yoktur (harf duyarlı: tabloda `Tek_doz` varken `tek_doz` yazılabilir) ve birbirinden farklıdır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); kilo, kilo başına doz ve üst sınır hücrelerine uygulanır. Bu sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 20"`), `+20`, `.5`, `20.`, `20,5`, `2e1`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin kesir hesabı ve tek son yuvarlama; saat, yerel ayar ya da ortam girdi değildir; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ürün kodları ve değerler uydurmadır)

Örnek 1 (`decimals` 2):

Girdi: `{"table":{"columns":["urun","kilo","mgkg","gunluk","ust"],"rows":[["U-12","18.5","15","3","300"],["U-07","72.4","7.5","2","500"],["U-31","20","12.5","4","250"],["U-12","3.333","1.5","1","10"]]},"weight_column":"kilo","dose_per_kg_column":"mgkg","doses_per_day_column":"gunluk","max_single_column":"ust","single_dose_column":"tek_doz","daily_dose_column":"gunluk_doz","flag_column":"isaret","decimals":2}`

Hesap:
- U-12 (1. satır): S = 18.5 × 15 = 277.5 → `277.50`; D = 277.5 × 3 = 832.5 → `832.50`; 277.5 ≤ 300 → `ok`.
- U-07: S = 72.4 × 7.5 = 543 → `543.00`; D = 1086 → `1086.00`; 543 > 500 → `over` (doz 500'e kırpılmaz).
- U-31: S = 20 × 12.5 = 250 → `250.00`; D = 1000 → `1000.00`; S = M = 250 → eşitlik `ok`.
- U-12 (4. satır; aynı ürün kodu ayrı hesaplanır): S = 3.333 × 1.5 = 4.9995 → `half_up` `5.00`; D = 4.9995 → `5.00`; 4.9995 ≤ 10 → `ok`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["urun","kilo","mgkg","gunluk","ust","tek_doz","gunluk_doz","isaret"],"rows":[["U-12","18.5","15","3","300","277.50","832.50","ok"],["U-07","72.4","7.5","2","500","543.00","1086.00","over"],["U-31","20","12.5","4","250","250.00","1000.00","ok"],["U-12","3.333","1.5","1","10","5.00","5.00","ok"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 0; denetlenmeyen not sütunu; sıfır doz; sınırdaki kilo ve günlük sayı; günlük doz kesin S'den):

Girdi: `{"table":{"columns":["kod","not","kg","doz","kez","sinir"],"rows":[["K-1","","13.7","10","3","137"],["K-2","x?","0.5","0","24","1"],["K-3","","500","0.0101","2","5"],["K-4","","2.5","1","3","3"],["K-5","","6.25","0.33","3","2"]]},"weight_column":"kg","dose_per_kg_column":"doz","doses_per_day_column":"kez","max_single_column":"sinir","single_dose_column":"tek","daily_dose_column":"gunluk","flag_column":"durum","decimals":0}`

Hesap:
- K-1: S = 13.7 × 10 = 137 → `137`; D = 411 → `411`; S = M → `ok`.
- K-2: S = 0.5 × 0 = 0 → `0`; D = 0 × 24 = 0 → `0`; 0 ≤ 1 → `ok`.
- K-3: S = 500 × 0.0101 = 5.05 → `5`; D = 10.1 → `10`; 5.05 > 5 → `over` (yazılan tek doz `5` sınıra eşit görünse de karşılaştırma kesin değerledir).
- K-4: S = 2.5 → tam yarı, `half_up` `3`; D = 2.5 × 3 = 7.5 → `8` (yuvarlanmış S ile 3 × 3 = 9 değil); 2.5 ≤ 3 → `ok`.
- K-5: S = 6.25 × 0.33 = 2.0625 → `2`; D = 6.1875 → `6`; 2.0625 > 2 → `over`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","not","kg","doz","kez","sinir","tek","gunluk","durum"],"rows":[["K-1","","13.7","10","3","137","137","411","ok"],["K-2","x?","0.5","0","24","1","0","0","ok"],["K-3","","500","0.0101","2","5","5","10","over"],["K-4","","2.5","1","3","3","3","8","ok"],["K-5","","6.25","0.33","3","2","2","6","over"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["urun","kilo","mgkg","gunluk","ust","tek_doz","gunluk_doz","isaret"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da `true`, tabloda olmayan `max_single_column`, ya da tabloda zaten var olan yeni sütun adı INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): kilo hücresi `"0"`, `"-0"`, `"-3"`, `"500.00000001"`, `""`, `" 20"`, `"20,5"`; kilo başına doz hücresi `"-0.5"` ya da `""`; günlük sayı hücresi `"0"`, `"25"`, `"2.0"`, `"02"`, `" 2"`; üst sınır hücresi `"0"` ya da `"-0"`; `weight_column` ile `dose_per_kg_column` aynı ad; adı geçen sütun tabloda yok (ör. `"Kilo"`, harf duyarlı); `single_dose_column` `"kilo"` (tabloda var); `flag_column` ile `daily_dose_column` aynı ad; `decimals` `-1`, `9`, `2.0` ya da eksik; herhangi bir zorunlu alan eksik; fazladan alan (ör. `"max_daily_column":"g"`, `"unit":"mg"`, `"clip":true`); satır başlık genişliğinde değil; w `"500"`, k `"99999999999999999999999999999999"` (tek doz 32 tam basamağı aşar).
