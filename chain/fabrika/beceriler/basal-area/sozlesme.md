# basal-area 0.1.0 sözleşmesi

Görev: her satırda (bir ağaç) göğüs çapı d ve ağacın ölçüldüğü örnek alanın büyüklüğü A'dan, ağacın göğüs yüzeyi g = π/40000 × d² (m²) üzerinden hektara düşen göğüs yüzeyi katkısını g / A (m²/ha) hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: göğüs yüzeyinin (basal area) ormancılık ölçme bilgisindeki genel tanımı, yani göğüs yüksekliğinde ölçülen çapın daire kesit alanı g = π·d²/4; ABD Tarım Bakanlığı Orman Servisi'nin Orman Envanteri ve Analizi (USDA Forest Service, Forest Inventory and Analysis) yayınlarında (ABD hükümeti belgeleri, kamu malı) İngiliz birimleriyle BA = 0.005454 × DBH² (ft², DBH inç; 0.005454 ≈ π/576) olarak verilen tanımın metrik karşılığıdır. π/40000 katsayısı d cm → m dönüşümünden gelir: π/4 × (d/100)² = π·d²/40000. Hektara çevirme, sabit alanlı örnek alanın her ağacına 1/A hektar çarpanı veren genel envanter yöntemidir. Yalnız tanım kendi sözlerimizle alınmıştır; envanter tabloları kopyalanmamış, uygulama bağlamındaki depolardan (ör. PRBonn/forest_inventory_pipeline) kod alınmamıştır. Bu oturumda ağ olmadığı için tanımın belirli bir belgedeki yeri doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanım ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "diameter_column": ad, "plot_area_column": ad, "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; iki sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın d ve A değerlerinden o ağacın hektar başına göğüs yüzeyi katkısı. Çıktı her ağacın katkısıdır, meşcere toplamı değildir: meşcere (ya da örnek alan, tür) toplamı zincirde table-group-sum ile alınır; ağaç sayısı table-group-count'un, eşik ya da çap alt sınırı denetimi table-threshold-flag'in işidir.
- Ağacın kendi göğüs yüzeyi g ayrı sütun olarak yazılmaz (g gerekiyorsa A = `1` verilerek aynı beceriyle alınır; o zaman çıktı m²'dir).
- Kapsam dışı: relaskop (Bitterlich açı sayımı, değişken yarıçaplı örnek alan) yöntemi ve onun göğüs yüzeyi çarpanı (BAF), iç içe (eş merkezli) örnek alanlarda çapa göre alan seçimi (her ağacın A'sı satırda hazır gelir), kenar düzeltmesi, eğimli arazide yatay alan düzeltmesi, çap sınıflarına ayırma (table-bucketize) ve ortalama çap (quadratic mean diameter) hesabı.
- Çapın göğüs yüksekliğinde (genellikle yerden 1.30 m) ölçülmüş olduğu varsayılır; beceri bunu denetleyemez.

## Birimler (bağlayıcı)

- d: santimetre (cm). A: hektar (ha). Çıktı (`basal_area_m2_ha`): m²/ha.
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: A m² verilirse (ör. 400 m² yerine `400`) ya da d mm verilirse sonuç yanlış çıkar; beceri bunu sezmez. 400 m²'lik örnek alan `0.04` ha olarak verilir.

## Girdi değerleri

- d (`diameter_column`): ondalık metin ve > 0 (`0`, `-0`, eksi değer geçersiz). Üst sınır yoktur.
- A (`plot_area_column`): ondalık metin ve > 0 (`0`, `-0`, eksi değer geçersiz; sıfıra bölme yoktur). Üst sınır yoktur. A satırdan satıra farklı olabilir; aynı örnek alanın satırlarında A'nın aynı olup olmadığı denetlenmez.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta (`float`), `math` modülü ve `**`/`power` YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. π, 50 anlamlı basamaklı şu kesin Decimal literalidir ve yalnız bu literal kullanılır (π'yi hesaplamak ya da başka bir π değeri kullanmak yasaktır):

PI = `3.1415926535897932384626433832795028841971693993751`

Sabit `40000` kesin Decimal tam sayısıdır. Her satırda her adım tam olarak bu sırayla ve bu bağlamda yapılır; işlenen sırası yazıldığı gibidir:

1. a1 = K.multiply(d, d)
2. a2 = K.multiply(PI, a1)
3. g = K.divide(a2, 40000)  (ağacın göğüs yüzeyi, m²)
4. B50 = K.divide(g, A)
5. B50, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve B50'ye (50 basamaklı değere) uygulanır, matematiksel kesin değere değil.

Notlar:
- K'nin her adımı tanımlı yuvarlamayla yapıldığından B50 her platformda bayt bayt aynıdır. Başka işlem sırası (ör. önce π/40000, önce d/A, ya da d/100'ü önce alıp π/4 ile çarpmak) son basamakta farklı B50 verebilir ve bu sözleşmeye aykırıdır.
- g yazılmaz ve yuvarlanmaz; 50 basamaklı g doğrudan 4. adıma girer.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). Sonuç > 0 olduğundan eksi işaret çıkmaz; yuvarlanınca sıfır kalan sonuç `0`, `0.00` gibi yazılır ve geçerlidir; `-0` ya da üslü biçim yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük d ya da çok küçük A) girdi geçersizdir. Bu büyüklükte bir B50'nin `quantize` adımında doğan `InvalidOperation` ve K'de doğan `InvalidOperation` ya da `Overflow` da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`0.040` yine `0.040`), ardından sabit adlı `basal_area_m2_ha` sütunu. Satır sayısı ve sırası değişmez; satırlar gruplanmaz ve toplanmaz.
- `basal_area_m2_ha` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Basal_area_m2_ha` farklı addır).
- Satırlar bağımsızdır: aynı ağaç numarası ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır (aynı ağacı iki kez saymak kullanıcının hatasıdır, beceri sezmez); anahtar sütunu ve teklik denetimi yoktur.
- Satırsız tablo: yalnız `basal_area_m2_ha` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`dbh` ile `DBH` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen iki sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 30"`), `+30`, `.5`, `30.`, `30,5`, `3e1`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam, sabit π literali ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (400 m²'lik örnek alan = `0.04` ha ve 0.1 ha; `decimals` 4):

Girdi: `{"table":{"columns":["agac","dbh","alan_ha"],"rows":[["A1","30","0.04"],["A2","12.5","0.04"],["A3","52","0.1"]]},"diameter_column":"dbh","plot_area_column":"alan_ha","decimals":4}`

Hesap:
- A1: a1 = 900; a2 = `2827.4333882308139146163790449515525957774524594376`; g = `0.07068583470577034786540947612378881489443631148594`; B50 = `1.7671458676442586966352369030947203723609077871485` → `1.7671`. (Kaba denetim: 30 cm çaplı ağacın g ≈ 0.0707 m²; 0.04 ha'da 25 kat → ≈ 1.767 m²/ha.)
- A2: a1 = 156.25; a2 = `490.87385212340519350978802863742232565580771865236`; g = `0.012271846303085129837744700715935558141395192966309`; B50 = `0.30679615757712824594361751789838895353487982415772` → `0.3068`.
- A3: a1 = 2704; a2 = `8494.8665353068009168029877083877757988691460559103`; g = `0.21237166338267002292007469270969439497172865139776`; B50 = `2.1237166338267002292007469270969439497172865139776` → `2.1237`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["agac","dbh","alan_ha","basal_area_m2_ha"],"rows":[["A1","30","0.04","1.7671"],["A2","12.5","0.04","0.3068"],["A3","52","0.1","2.1237"]]}}}`, çıkış 0. Zincirde `table-group-sum` ile örnek alan başına toplanırsa (400 m²'lik alan için 1.7671 + 0.3068) meşcere göğüs yüzeyi elde edilir; bu toplama bu becerinin işi değildir.

Örnek 2 (meşcere sütunu denetlenmeden taşınır; birebir aynı iki satır ayrı hesaplanır; sıfıra yuvarlanan katkı; `decimals` 2):

Girdi: `{"table":{"columns":["mescere","cap","A"],"rows":[["M1","24","0.05"],["M1","24","0.05"],["M1","8","0.05"],["M2","41.3","0.05"],["","1","10000"]]},"diameter_column":"cap","plot_area_column":"A","decimals":2}`

Hesap:
- Satır 1 ve 2 (aynı): a1 = 576; a2 = `1809.5573684677209053544825887689936612975695740401`; g = `0.045238934211693022633862064719224841532439239351002`; B50 = `0.90477868423386045267724129438449683064878478702004` → `0.90`.
- Satır 3: a1 = 64; a2 = `201.06192982974676726160917652988818458861884156001`; g = `0.0050265482457436691815402294132472046147154710390002`; B50 = `0.10053096491487338363080458826494409229430942078000` → `0.10`.
- Satır 4: a1 = 1705.69; a2 = `5358.5831733015744289133461924260152745462698728201`; g = `0.13396457933253936072283365481065038186365674682050`; B50 = `2.679291586650787214456673096213007637273134936410` → `2.68`.
- Satır 5: a1 = 1; a2 = PI; g = `0.000078539816339744830961566084581987572104929234984378`; B50 = `7.8539816339744830961566084581987572104929234984378E-9` → `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["mescere","cap","A","basal_area_m2_ha"],"rows":[["M1","24","0.05","0.90"],["M1","24","0.05","0.90"],["M1","8","0.05","0.10"],["M2","41.3","0.05","2.68"],["","1","10000","0.00"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["agac","dbh","alan_ha","basal_area_m2_ha"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da `true`, tabloda olmayan `plot_area_column`, ya da tabloda zaten `basal_area_m2_ha` sütunu bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): d ya da A hücresi `"0"`, `"-0"`, `"-0.04"`, `""`, `" 30"`, `"30,5"`, `"4e-2"`; `diameter_column` ile `plot_area_column` aynı ad; adı geçen sütun tabloda yok; tabloda `basal_area_m2_ha` adlı sütun var; `decimals` `-1`, `2.0` ya da eksik; fazladan alan (ör. `"baf":"4"`, `"plot_area":"0.04"` ya da `"group_column":"mescere"`); satır başlık genişliğinde değil; d `"1000000000000000"`, A `"0.00000001"` (sonuç ≈ 7.85 × 10^33, 32 tam basamağı aşar).
