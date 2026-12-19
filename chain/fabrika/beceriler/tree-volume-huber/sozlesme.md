# tree-volume-huber 0.1.0 sözleşmesi

Görev: her satırda tomruğun orta çapı d ve boyu L'den Huber formülü V = π/4 × (d/100)² × L ile tomruk hacmini (m³) hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: Huber'in orta kesit formülü (ormancılık ölçme bilgisinde genellikle M. Huber, 1828'e atfedilir; telif süresi çoktan dolmuş, kamu malı yayın): tomruk hacmi, boyun ortasındaki kesit alanı ile boyun çarpımıdır. Aynı tanım ABD Tarım Bakanlığı Orman Servisi (USDA Forest Service) ölçme yayınlarında da (ABD hükümeti belgeleri, kamu malı) genel bilgi olarak anlatılır. Yalnız formül kendi sözlerimizle alınmıştır; hacim tabloları kopyalanmamış, uygulama bağlamındaki depolardan kod alınmamıştır. Bu oturumda ağ olmadığı için yöntemin belirli bir belgedeki yeri doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanım ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "diameter_column": ad, "length_column": ad, "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; iki sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın (bir tomruğun) d ve L değerlerinden tek Huber hacmi. Parti ya da tür toplamı table-group-sum'ın, birim dönüşümü unit-convert'in, eşik denetimi table-threshold-flag'in işidir.
- Kapsam dışı (beceri bunları yapmaz, parametresi de yoktur): kabuk payı (kabuklu çaptan kabuksuz çapa düzeltme), Smalian formülü (iki uç kesit ortalaması), Newton formülü (iki uç ve orta kesit), dikili ağaç hacmi (tree-volume-table), çap ölçümünden ortalama çap türetme (iki dik çapın ortalaması kullanıcının ya da zincirin işidir), ticari hacim kesintileri ve yuvarlanmış çap sınıfı kuralları.
- Orta çap d girdidir: boyun tam ortasında ölçülmüş olduğu varsayılır; beceri bunu denetleyemez.

## Birimler (bağlayıcı)

- d: santimetre (cm). L: metre (m). V (`volume_m3`): metreküp (m³). `d/100` adımı cm'yi m'ye çevirir; başka birim dönüşümü yoktur.
- Beceri birimi denetleyemez: d milimetre ya da L santimetre verilirse sonuç yanlış çıkar; beceri bunu sezmez.

## Girdi değerleri

- d (`diameter_column`): ondalık metin ve > 0 (`0`, `-0`, eksi değer geçersiz). Üst sınır yoktur (yalnız 32 tam basamak kuralı).
- L (`length_column`): ondalık metin ve > 0 (`0`, `-0`, eksi değer geçersiz). Üst sınır yoktur.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta (`float`), `math` modülü ve `**`/`power` YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. π, 50 anlamlı basamaklı şu kesin Decimal literalidir ve yalnız bu literal kullanılır (π'yi hesaplamak ya da başka bir π değeri kullanmak yasaktır):

PI = `3.1415926535897932384626433832795028841971693993751`

Sabitler `100` ve `4` kesin Decimal tam sayılarıdır. Her satırda her adım tam olarak bu sırayla ve bu bağlamda yapılır; işlenen sırası yazıldığı gibidir:

1. a1 = K.divide(d, 100)  (orta çap, m)
2. a2 = K.multiply(a1, a1)
3. a3 = K.multiply(PI, a2)
4. a4 = K.divide(a3, 4)  (orta kesit alanı, m²)
5. V50 = K.multiply(a4, L)
6. V50, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve V50'ye (50 basamaklı değere) uygulanır, matematiksel kesin değere değil.

Notlar:
- K'nin her adımı tanımlı yuvarlamayla yapıldığından V50 her platformda bayt bayt aynıdır. Başka işlem sırası (ör. önce π/4'ü hesaplamak, d²'yi önce alıp 10000'e bölmek, L ile önce çarpmak) son basamakta farklı V50 verebilir ve bu sözleşmeye aykırıdır.
- π'nin 50 basamaklı literal olması nedeniyle V50'nin son basamakları matematiksel π × … değerinden ayrılabilir; bağlayıcı olan bu literal ve bu işlem sırasıdır.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). V > 0 olduğundan eksi işaret çıkmaz; yuvarlanınca sıfır kalan sonuç (çok küçük tomruk) `0`, `0.000` gibi yazılır ve geçerlidir; `-0` ya da üslü biçim (`0E-…`, `1E+…`) yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış V'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir. Bu büyüklükte bir V50'nin `quantize` adımında doğan `InvalidOperation` ve K'de doğan `InvalidOperation` ya da `Overflow` da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`30.0` yine `30.0`), ardından sabit adlı `volume_m3` sütunu. Satır sayısı ve sırası değişmez.
- `volume_m3` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Volume_m3` farklı addır).
- Satırlar bağımsızdır: aynı tomruk numarası ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur.
- Satırsız tablo: yalnız `volume_m3` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`d` ile `D` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen iki sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 30"`), `+30`, `.5`, `30.`, `30,5`, `3e1`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam, sabit π literali ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`decimals` 4):

Girdi: `{"table":{"columns":["tomruk","d","L"],"rows":[["T1","30","4"],["T2","45.5","6.2"],["T3","20","2.5"]]},"diameter_column":"d","length_column":"L","decimals":4}`

Hesap:
- T1: a1 = 0.3; a2 = 0.09; a3 = `0.28274333882308139146163790449515525957774524594376`; a4 = `0.07068583470577034786540947612378881489443631148594`; V50 = `0.28274333882308139146163790449515525957774524594376` → `0.2827`. (Kaba denetim: 0.09 × π ≈ 0.2827.)
- T2: a1 = 0.455; a2 = 0.207025; a3 = `0.65038821910942694519272874642343908460091899490563`; a4 = `0.16259705477735673629818218660585977115022974872641`; V50 = `1.0081017396196117650487295569563305811314244421037` → `1.0081`.
- T3: a1 = 0.2; a2 = 0.04; a3 = `0.12566370614359172953850573533118011536788677597500`; a4 = `0.03141592653589793238462643383279502884197169399375`; V50 = `0.078539816339744830961566084581987572104929234984375` → `0.0785`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["tomruk","d","L","volume_m3"],"rows":[["T1","30","4","0.2827"],["T2","45.5","6.2","1.0081"],["T3","20","2.5","0.0785"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 3; başka sütun adları; adı geçmeyen sütunda boş hücre taşınır; sıfıra yuvarlanan küçük hacimler):

Girdi: `{"table":{"columns":["no","orta_cap","boy","not"],"rows":[["K1","1","0.1",""],["K2","38.25","12","kabuklu"],["K3","0.00000001","1","x"]]},"diameter_column":"orta_cap","length_column":"boy","decimals":3}`

Hesap:
- K1: a1 = 0.01; a2 = 0.0001; a3 = `0.00031415926535897932384626433832795028841971693993751`; a4 = `0.000078539816339744830961566084581987572104929234984378`; V50 = `0.0000078539816339744830961566084581987572104929234984378` → `0.000`.
- K2: a1 = 0.3825; a2 = 0.14630625; a3 = `0.45963464017427168699482511849493676885107211543732`; a4 = `0.11490866004356792174870627962373419221276802885933`; V50 = `1.3789039205228150609844753554848103065532163463120` → `1.379`.
- K3: a1 = 1E-10; a2 = 1E-20; a3 = `3.1415926535897932384626433832795028841971693993751E-20`; a4 = `7.8539816339744830961566084581987572104929234984378E-21`; V50 = `7.8539816339744830961566084581987572104929234984378E-21` → `0.000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","orta_cap","boy","not","volume_m3"],"rows":[["K1","1","0.1","","0.000"],["K2","38.25","12","kabuklu","1.379"],["K3","0.00000001","1","x","0.000"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["tomruk","d","L","volume_m3"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da `"4"`, tabloda olmayan `length_column`, ya da tabloda zaten `volume_m3` sütunu bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): d ya da L hücresi `"0"`, `"-0"`, `"-30"`, `""`, `" 30"`, `"30,5"`, `"3e1"`; `diameter_column` ile `length_column` aynı ad; adı geçen sütun tabloda yok; tabloda `volume_m3` adlı sütun var; `decimals` `-1`, `2.0`, `"2"` ya da eksik; fazladan alan (ör. `"output_column":"V"`, `"bark_allowance":"0"` ya da `"formula":"smalian"`); satır başlık genişliğinde değil; d `"10000000000000000000"`, L `"1"` (V ≈ 7.85 × 10^33, 32 tam basamağı aşar).
