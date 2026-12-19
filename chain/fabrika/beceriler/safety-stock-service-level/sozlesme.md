# safety-stock-service-level 0.1.0 sözleşmesi

Görev: her satırda dönem başına talep standart sapması, dönem cinsinden tedarik süresi ve servis düzeyi z değerinden emniyet stokunu SS = z · σ · √L ile hesaplar ve tek yeni sütun olarak tablonun en sonuna ekler. Kaynak: genel istatistik tanımı, bu sözleşmenin kendi sözleriyle: dönem talepleri birbirinden bağımsız ve aynı σ standart sapmalıysa, bağımsız rastgele değişkenlerin varyansları toplandığından L dönemlik tedarik süresi boyunca toplam talebin varyansı L·σ², standart sapması σ·√L'dir; emniyet stoku, bu standart sapmanın istenen servis düzeyine karşılık gelen standart normal z değeriyle çarpımıdır (z, tedarik süresi talebinin ortalamasını en çok z standart sapma aşan değerleri karşılayacak stok payıdır). Standart normal dağılımın tanımı için kamu malı başvuru: NIST/SEMATECH e-Handbook of Statistical Methods, §1.3.6.6.1 "Normal Distribution" (ABD hükümeti, NIST). Telifli kitaplardan metin, z tablosu ya da kod alınmamıştır. Bu oturumda ağ olmadığı için bölüm numarası kaynakla yeniden karşılaştırılamadı; bağlayıcı olan bu sözleşmedeki formül ve işlem sırasıdır.

Zincirdeki yeri (uygulama 040-03): `csv-table-read` → `safety-stock-service-level` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "std_column": ad, "lead_time_column": ad, "z_column": ad, "output_column": ad, "decimals": 0–8 tam sayı}`; altı alanın altısı da zorunludur (varsayılan değer yoktur); başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın σ, L ve z değerlerinden o satırın emniyet stoku. Satırlar arası işlem yoktur.
- z değeri doğrudan verilir. Servis yüzdesinden (ör. %95) z hesaplanmaz; ters normal dağılım, gömülü z tablosu ve servis yüzdesi girdisi kapsam dışıdır. z başka bir adımda ya da elle hazırlanıp sütun olarak verilir.
- Kapsam dışı (bu becerinin işi değildir): tedarik süresi değişkenliği (σ_L terimi, birleşik formül √(L·σ² + d̄²·σ_L²)), talep ortalaması d̄ ve ondan türeyen yeniden sipariş noktası (d̄·L + SS), dolum oranı (fill rate) tabanlı servis düzeyi, periyodik gözden geçirme aralığı (R + L), dönemler arası talep korelasyonu, talep geçmişinden σ'nın kestirilmesi (table-column-stats gibi ayrı adımın işi), sonucun tam sayıya ya da paket katına yuvarlanması, EOQ (eoq-calc).

## Anlam ve birimler

- σ (`std_column`): bir dönemlik talebin standart sapması, miktar birimiyle (ör. adet).
- L (`lead_time_column`): tedarik süresi, σ'nın dönemi cinsinden (σ günlükse L gün, σ haftalıksa L hafta). Kesirli dönem geçerlidir (ör. `2.5`).
- z (`z_column`): servis düzeyine karşılık gelen standart normal değer, birimsiz.
- SS: σ'nın miktar birimiyle emniyet stoku.
- Beceri birim dönüşümü yapmaz ve tutarlılığı denetleyemez: σ haftalık, L gün verilirse sonuç yanlış çıkar ve beceri bunu sezmez. Gerekirse dönüşüm zincirde önceden (ör. table-column-divide / table-column-multiply ile) yapılır.

## Girdi değerleri

- σ: ondalık metin, σ ≥ 0. σ = 0 geçerlidir ve SS = 0 verir.
- L: ondalık metin, L ≥ 0. L = 0 geçerlidir ve SS = 0 verir.
- z: ondalık metin, z ≥ 0. z = 0 geçerlidir ve SS = 0 verir (%50 servis düzeyine karşılık gelir). Eksi z (%50'nin altındaki servis düzeyi) geçersizdir. Üst sınır yoktur; yüzde olarak yazılmış değer (ör. `95`) denetlenemez ve z = 95 olarak hesaplanır.
- `-0` sıfırdır ve üç alanda da geçerlidir (0 sayılır).
- Üç değer de yalnız sütundan verilir; sabit değer alanı yoktur (bütün tabloda aynı z ya da L gerekiyorsa tabloya zincirde sütun olarak eklenir).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta (float, `math` modülü, `**` ile kesirli üs) hiçbir adımda kullanılmaz. Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her satırda adımlar tam olarak bu sırayla yapılır:

1. σ, L ve z hücre metinlerinden kesin Decimal olarak alınır (`Decimal(metin)` kesindir; çevirme yuvarlamaz).
2. r = K.sqrt(L) (Python `decimal` karekökü; 50 anlamlı basamağa doğru yuvarlanmış, ROUND_HALF_EVEN). L = 0 ise r = 0; L tam kare ise (ör. `4`, `9`, `0.25`) r kesindir.
3. a = z × σ, kesin çarpım (iki girdi en çok 40'ar anlamlı basamak olduğundan a en çok 80 anlamlı basamaktır; `Fraction` ile ya da en az 100 basamaklı bir bağlamda, ör. ortak `tablo.py` `BAGLAM.multiply(z, σ)`, yuvarlamasız hesaplanır).
4. SS50 = K.multiply(a, r). İşlenenler (kesin a ve 50 basamaklı r) olduğu gibi alınır; tek yuvarlama bu çarpımın sonucunun 50 anlamlı basamağa yarımda çifte yuvarlanmasıdır.
5. Son adım (tek `half_up`): SS50, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır: `SS50.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP, context=C)`, burada C en az 100 anlamlı basamaklı bir bağlamdır (ortak `tablo.py` `BAGLAM`'ı uygundur). `half_up` yalnız bu adımda ve 50 basamaklı SS50'ye uygulanır, matematiksel kesin değere değil.

Notlar:
- Başka işlem sırası (ör. önce σ·√L'yi K'de çarpıp sonra z ile çarpmak, z·σ'yı K'de 50 basamağa yuvarlamak, √L'yi Newton yinelemesiyle başka basamakta kesmek ya da √(L·σ²) biçiminde hesaplamak) son basamakta farklı sonuç verebilir ve bu sözleşmeye aykırıdır.
- L tam kareyse SS50 kesindir; tam yarıda `half_up` sıfırdan uzağa yuvarlar (2.5 → `3`, `decimals` 0).

Yazım ve sınır:
- Sonuç her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `23`, `66.00`). SS ≥ 0'dır; `-0`, `0E-…` ya da üs gösterimi yazılmaz (sıfır sonuç `0.00`, `decimals` 0 ise `0`; σ, L ya da z `-0` olsa da). Birim yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış SS'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. z ve σ `99999999999999999999999999999999`, L `1`) bütün girdi geçersizdir. K'de doğan `InvalidOperation` ya da `Overflow` ve son `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur (geçerli aralıkta oluşmaz).

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`4.0` yine `4.0`, `-0` yine `-0`), ardından `output_column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırlar bağımsızdır; anahtar sütunu yoktur: aynı ürün kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı ve aynı biçimde hesaplanır; tekilleştirme, birleştirme ya da toplama yapılmaz.
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların tabloda olması, birbirinden farklı olması ve `output_column`'un tabloda olmaması yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null`, dizi geçersizdir); her satır başlık genişliğindedir.
- Ad alanları (`std_column`, `lead_time_column`, `z_column`, `output_column`) boş olmayan JSON metinleridir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Sigma` ile `sigma` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir (`output_column` dahil). Boş ad (`""`) geçersizdir.
- `std_column`, `lead_time_column` ve `z_column` tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez). `output_column` girdi tablosunda yoktur (harf duyarlı: `SS` varken `ss` sorun değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `07` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen üç sütunda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 20"`), `+1.65`, `.5`, `4.`, `1,65`, `1e1`, `NaN`, `%95`, `7 gün` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; sabit bağlam ve sabit işlem sırasıyla aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (r ve SS50 değerleri 2. ve 4. adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`decimals` 2; tam kare L, irrasyonel √L, L = 0, z = 0, kesirli L, adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["urun","sigma","tedarik","z","not"],"rows":[["A","20","4","1.65",""],["B","35.5","7","1.28","x"],["C","12","0","2.33",""],["D","50","9","0",""],["E","8.4","2.5","1.96",""]]},"std_column":"sigma","lead_time_column":"tedarik","z_column":"z","output_column":"emniyet_stoku","decimals":2}`

Hesap:
- A: r = 2; a = 1.65·20 = 33; SS50 = 66 → `66.00`.
- B: r = `2.6457513110645905905016157536392604257102591830825`; a = 1.28·35.5 = 45.44; SS50 = `120.22293957477499643239341984536799374427417727927` → `120.22`.
- C: L = 0 → r = 0 → SS50 = 0 → `0.00`.
- D: z = 0 → a = 0 → `0.00`.
- E: r = `1.5811388300841896659994467722163592668597775696626`; a = 1.96·8.4 = 16.464; SS50 = `26.031869698506098661014891657770138969579377906925` → `26.03`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["urun","sigma","tedarik","z","not","emniyet_stoku"],"rows":[["A","20","4","1.65","","66.00"],["B","35.5","7","1.28","x","120.22"],["C","12","0","2.33","","0.00"],["D","50","9","0","","0.00"],["E","8.4","2.5","1.96","","26.03"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 0; tam yarıda `half_up`, `-0` σ, yalnız boşluklu çıkış adı):

Girdi: `{"table":{"columns":["s","L","z"],"rows":[["5","0.25","1"],["5","9","1.5"],["10","3","2.05"],["-0","16","2"]]},"std_column":"s","lead_time_column":"L","z_column":"z","output_column":" ","decimals":0}`

Hesap:
- 1: r = 0.5; a = 5; SS50 = 2.5 (tam yarı) → `3` (yarımda çift `2` verirdi; yanlış).
- 2: r = 3; a = 7.5; SS50 = 22.5 (tam yarı) → `23`.
- 3: r = `1.7320508075688772935274463415058723669428052538104`; a = 20.5; SS50 = `35.507041555161984517312650000870383522327507703113` → `36`.
- 4: σ = `-0` = 0 → SS50 = 0 → `0` (`-0` yazılmaz); girdi hücresi `-0` aynen taşınır.

Çıktı: `{"ok":true,"result":{"table":{"columns":["s","L","z"," "],"rows":[["5","0.25","1","3"],["5","9","1.5","23"],["10","3","2.05","36"],["-0","16","2","0"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["s","L","z"," "],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9`, adı geçen bir sütunun tabloda olmaması ya da `output_column`'un tabloda bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `sigma` hücresi `"-20"`, `""`, `" 20"` ya da `"20,5"`; bir `tedarik` hücresi `"-1"` ya da `"7 gün"`; bir `z` hücresi `"-1.65"`, `"%95"` ya da `"1e0"`.
- `lead_time_column` `"sigma"` (`std_column` ile aynı); `z_column` `"Z"` (tabloda yok; harf duyarlı); `output_column` `"not"` (tabloda var); `output_column` `""`.
- `decimals` `9`, `-1`, `2.0` ya da `"2"`; `z_column` alanı yok; fazladan alan (ör. `"service_level":"0.95"`, `"lead_time_std_column":"sL"` ya da `"mean_column":"d"`).
- Bir satırda `sigma` ve `z` `"99999999999999999999999999999999"`, `tedarik` `"1"` (SS ≈ 10^64; 32 tam basamağı aşar).
