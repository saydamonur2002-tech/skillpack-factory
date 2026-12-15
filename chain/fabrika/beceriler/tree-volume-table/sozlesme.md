# tree-volume-table 0.1.0 sözleşmesi

Görev: her satırda ağacın göğüs çapı d ve boyu h'den, istekte verilen a, b, c katsayılarıyla Schumacher–Hall biçimli genel hacim denklemi V = a × d^b × h^c ile tek ağaç hacmini (m³) hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: F. X. Schumacher ve F. dos S. Hall, "Logarithmic expression of timber-tree volume", Journal of Agricultural Research 47(9), 1933 (ABD Tarım Bakanlığı yayını; ABD hükümeti belgesi, kamu malı): ağaç hacminin logaritmasının çap ve boy logaritmalarının doğrusal birleşimi olduğunu, yani V = a·d^b·h^c biçimini veren genel denklemdir. Denklemin yalnız bu genel biçimi kendi sözlerimizle alınmıştır; hiçbir tür ya da bölge katsayısı gömülmez; ulusal hacim tabloları, orman idaresi tabloları ve yayımlanmış katsayı listeleri kopyalanmamış, uygulama bağlamındaki depolardan (ör. hassan-akhter/tree_volume_analysis) kod alınmamıştır. Bu oturumda ağ olmadığı için kaynağın sayfa yeri doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanım ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "diameter_column": ad, "height_column": ad, "a": ondalık metin, "b": ondalık metin, "c": ondalık metin, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; iki sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın (bir ağacın) d ve h değerlerinden ve istekteki üç katsayıdan tek hacim. Katsayı tablosu yoktur ve türe göre katsayı seçilmez: tür ya da bölge başına farklı katsayı gerekiyorsa tablo zincirde bölünür ve her parça ayrı çağrılır. Meşcere ya da tür toplamı table-group-sum'ın işidir.
- Denklem biçimi sabittir: V = a × d^b × h^c. Kapsam dışı: logaritmik katsayılarla verilen biçim (log10 V = a′ + b·log10 d + c·log10 h ya da ln V = a′ + …; kullanıcı a = 10^a′ ya da a = e^a′ değerini kendisi verir; b ve c aynı kalır), oransal (form faktörlü) denklemler, ek terimli denklemler (ör. d²h biçimli birleşik değişken, sabit terim eklenmiş biçimler), logaritmik regresyon düzeltme çarpanı (gerekirse a'ya katılmış olarak verilir), kabuk payı, ticari hacim ve katsayı tahmini (regresyon).
- Beceri katsayıların hangi birim için kestirildiğini bilemez: a, b, c, d'nin cm ve h'nin m cinsinden verildiği, sonucu m³ veren denkleme ait olmalıdır.

## Birimler (bağlayıcı)

- d: santimetre (cm), göğüs yüksekliğinde. h: metre (m). V (`volume_m3`): metreküp (m³). a'nın birimi m³/(cm^b·m^c)'dir; b ve c birimsizdir.
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: katsayılar d mm ya da inç, h ft için kestirilmişse ya da sonucu dm³ veriyorsa sonuç yanlış çıkar; beceri bunu sezmez.

## Girdi değerleri

- d (`diameter_column`): ondalık metin ve > 0 (`0`, `-0`, eksi değer geçersiz; ln tanımsızdır). Üst sınır yoktur.
- h (`height_column`): ondalık metin ve > 0 (`0`, `-0`, eksi değer geçersiz). Üst sınır yoktur.
- `a`: JSON metni olarak ondalık metin (`{"a": 0.00004}` geçersiz) ve > 0 (`0`, `-0` geçersiz).
- `b`, `c`: JSON metni olarak ondalık metin; işaretli olabilir (`"-0.5"` geçerlidir), sıfır olabilir (`"0"`, `"-0"`; ilgili çarpan 1 olur). Aralık sınırı yoktur; çok büyük üslerin taşma sonucu aşağıdaki 32 tam basamak kuralıyla bağlıdır.
- Üç katsayı sabittir (sütundan verilemez) ve satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta (`float`), `math` modülü ve `**`/`power` YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her satırda her adım tam olarak bu sırayla ve bu bağlamda yapılır; işlenen sırası yazıldığı gibidir:

1. La = K.ln(a)
2. Ld = K.ln(d)
3. Lh = K.ln(h)
4. x1 = K.multiply(b, Ld)
5. x2 = K.multiply(c, Lh)
6. s1 = K.add(La, x1)
7. s2 = K.add(s1, x2)
8. V50 = K.exp(s2)
9. V50, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve V50'ye (50 basamaklı değere) uygulanır, matematiksel kesin değere değil.

Notlar:
- `ln` ve `exp` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da K'nin tanımlı yuvarlamasıyla yapıldığından V50 her platformda bayt bayt aynıdır. Başka işlem sırası (ör. a × exp(b·ln d) × exp(c·ln h), `power` ile üs, ya da s1'i b·ln d + c·ln h olarak toplamak) son basamakta farklı V50 verebilir ve bu sözleşmeye aykırıdır.
- b ve c tam sayı değerli olsa da (`"2"`) kesin kuvvet yolu YOKTUR; her zaman bu ln/exp yolu kullanılır. Bu yüzden matematiksel değeri tam sayı olan bir hacim 50. basamakta tam sayıdan ayrılabilir (ör. 1 × 10² × 16^−0.5 için V50 = `25.000000000000000000000000000000000000000000000002`); `decimals` ≤ 8 yuvarlaması bunu `25.0000` gibi doğru yazar.
- a = 1, d = 1 ya da h = 1 ise ilgili ln kesin olarak 0'dır; hepsi 1 ise s2 = 0 ve V50 = 1'dir. b ya da c `-0` ise çarpım `-0` olabilir; toplama ve exp sonucu değiştirmez.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). V > 0 olduğundan eksi işaret çıkmaz; yuvarlanınca sıfır kalan sonuç `0`, `0.0000` gibi yazılır ve geçerlidir; `-0` ya da üslü biçim yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış V'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir. K.exp'te doğan `Overflow` (çok büyük s2, ör. b = `1000000`, d = `100`), K'de doğan `InvalidOperation` ve son `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur.
- Alt taşma tuzak değildir: çok küçük s2 (ör. b = `-1000000`, d = `100`) K.exp'te sıfıra ya da alt normal bir değere iner; bu sonuç `decimals`'a yuvarlanınca `0.0000` gibi yazılır ve geçerlidir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`30.0` yine `30.0`), ardından sabit adlı `volume_m3` sütunu. Satır sayısı ve sırası değişmez.
- `volume_m3` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Volume_m3` farklı addır).
- Satırlar bağımsızdır: aynı ağaç numarası ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur. Tür sütunu (varsa) denetlenmez ve hesaba girmez.
- Satırsız tablo: yalnız `volume_m3` adı eklenir, `rows` boş kalır. Katsayılar, `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`dbh` ile `DBH` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen iki sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler ve üç katsayı buna uyar. Katsayılarda üslü yazım (`"4.03e-5"`) ve 8'den çok kesir basamağı (`"0.000040312"`) geçersizdir; çok küçük a gerekiyorsa 8 kesir basamağına sığacak biçimde verilmelidir. Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 30"`), `+30`, `.5`, `30.`, `30,5`, `3e1`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`a` `"0.0000403"`, `b` `"1.85"`, `c` `"1.1"` — gösterim amaçlı katsayılar, gerçek bir türün denklemi değildir; `decimals` 4):

Girdi: `{"table":{"columns":["agac","tur","dbh","boy"],"rows":[["A1","karacam","30","20"],["A2","karacam","18.5","14.2"],["A3","karacam","45","27"]]},"diameter_column":"dbh","height_column":"boy","a":"0.0000403","b":"1.85","c":"1.1","decimals":4}`

Hesap (La üç satırda aynıdır: `-10.119159089011636806143288416682873637952503545161`):
- A1: Ld = `3.4011973816621553754132366916068899122485920464515`; Lh = `2.9957322735539909934352235761425407756766016229890`; x1 = `6.2922151560749874445144878794727463376598952859353`; x2 = `3.2953055009093900927787459337567948532442617852879`; s1 = `-3.8269439329366493616288005372101273002926082592257`; s2 = `-0.5316384320272592688500546034533324470483464739378`; V50 = `0.58764137005643321825143253311158611144085286956176` → `0.5876`. (Kaba denetim: 30^1.85 ≈ 541.3; 20^1.1 ≈ 26.98; 0.0000403 × 541.3 × 26.98 ≈ 0.589.)
- A2: Ld = `2.9177707320842791349508635495732705958245774528074`; Lh = `2.6532419646072150467286951992868464572339751724420`; x1 = `5.3978758543559163996590975667105506022754682876937`; x2 = `2.9185661610679365514015647192155311029573726896862`; s1 = `-4.7212832346557204064841908499723230356770352574673`; s2 = `-1.8027170735877838550826261307567919327196625677811`; V50 = `0.16485036858467173031917053121940561466736137451135` → `0.1649`.
- A3: Ld = `3.8066624897703197573912498070712390488205824699140`; Lh = `3.2958368660043290741857357107675771139424716734682`; x1 = `7.0423256060750915511738121430817922403180775693409`; x2 = `3.6254205526047619816043092818443348253367188408150`; s1 = `-3.0768334829365452549694762736010813976344259758201`; s2 = `0.5485870696682167266348330082432534277022928649949`; V50 = `1.7308057814002451143027574476712468586762494528583` → `1.7308`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["agac","tur","dbh","boy","volume_m3"],"rows":[["A1","karacam","30","20","0.5876"],["A2","karacam","18.5","14.2","0.1649"],["A3","karacam","45","27","1.7308"]]}}}`, çıkış 0.

Örnek 2 (`a` `"1"`, `b` `"2"`, `c` `"-0.5"`; tam sayı üste de ln/exp yolu; eksi üs; `decimals` 4):

Girdi: `{"table":{"columns":["no","d","h"],"rows":[["B1","1","1"],["B2","3","5"],["B3","10","16"]]},"diameter_column":"d","height_column":"h","a":"1","b":"2","c":"-0.5","decimals":4}`

Hesap (La = 0):
- B1: Ld = 0; Lh = 0; x1 = 0; x2 = `-0.0`; s1 = 0; s2 = `0.0`; V50 = 1 → `1.0000`.
- B2: Ld = `1.0986122886681096913952452369225257046474905578227`; Lh = `1.6094379124341003746007593332261876395256013542685`; x1 = `2.1972245773362193827904904738450514092949811156454`; x2 = `-0.80471895621705018730037966661309381976280067713425`; s1 = x1; s2 = `1.3925056211191691954901108072319575895321804385112`; V50 = `4.0249223594996214535365126037162972237931130473006` → `4.0249`. (Kaba denetim: 9 / √5 ≈ 4.0249.)
- B3: Ld = `2.3025850929940456840179914546843642076011014886288`; Lh = `2.7725887222397812376689284858327062723020005374410`; x1 = `4.6051701859880913680359829093687284152022029772576`; x2 = `-1.3862943611198906188344642429163531361510002687205`; s1 = x1; s2 = `3.2188758248682007492015186664523752790512027085371`; V50 = `25.000000000000000000000000000000000000000000000002` → `25.0000`. (Matematiksel değer 100 / 4 = 25.)

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","d","h","volume_m3"],"rows":[["B1","1","1","1.0000"],["B2","3","5","4.0249"],["B3","10","16","25.0000"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["agac","tur","dbh","boy","volume_m3"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `a` `"0"` ya da `"-0.00004"`, `b` `1.85` (JSON sayısı), `c` `"1e0"` ya da `decimals` `9` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): d ya da h hücresi `"0"`, `"-0"`, `"-20"`, `""`, `" 20"`, `"20,5"`; `a` `"0"`, `"-0"`, `"4.03e-5"` ya da `"0.000040312"`; katsayılardan biri eksik (ör. `c` verilmemiş); `diameter_column` ile `height_column` aynı ad; adı geçen sütun tabloda yok; tabloda `volume_m3` adlı sütun var; `decimals` `-1`, `2.0` ya da `"4"`; fazladan alan (ör. `"species":"karacam"`, `"log_base":"10"`); `a` `"1"`, `b` `"40"`, `c` `"0"`, d `"10"`, h `"1"` (V ≈ 10^40, 32 tam basamağı aşar); `a` `"1"`, `b` `"1000000"`, `c` `"0"`, d `"100"` (K.exp'te `Overflow`).
