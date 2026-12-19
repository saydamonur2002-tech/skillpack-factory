# specific-growth-rate 0.1.0 sözleşmesi

Görev: her satırda başlangıç ağırlığı, son ağırlık ve gün sayısından spesifik büyüme oranını SGR = 100 × (ln Wf − ln Wi) / t (%/gün) hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: W. E. Ricker, "Computation and Interpretation of Biological Statistics of Fish Populations", Bulletin of the Fisheries Research Board of Canada 191, Ottawa, 1975 (Kanada hükümeti yayını, ücretsiz kamuya açık): anlık büyüme oranı G = (ln w2 − ln w1) / (t2 − t1) tanımı; su ürünleri yetiştiriciliğinde SGR bu oranın yüz katı olarak (günlük yüzde) kullanılır. Yalnız tanım kendi sözlerimizle alınmıştır; tür büyüme katsayıları ya da tablolar gömülmemiş, uygulama bağlamındaki depolardan (ör. grantdadams/Growth-Models) kod alınmamıştır. Bu oturumda ağ olmadığı için tanımın belgedeki yeri yeniden doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanım ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "initial_weight_column": ad, "final_weight_column": ad, "days_column": ad, "decimals": 0–8 tam sayı}`; dört alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; üç sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın (bir grup ya da balık için bir dönemin) Wi, Wf ve t değerlerinden tek SGR.
- Kapsam dışı (ayrı beceri değildir ve bu beceri yapmaz): termal büyüme katsayısı (TGC), mutlak ya da yüzde ağırlık kazancı, günlük ağırlık artışı (g/gün), yem dönüşüm oranı, uzunluk-ağırlık ilişkisi, von Bertalanffy ya da başka büyüme eğrisi uydurma, hedef ağırlığa ulaşma süresi ve tarihten gün sayısı hesabı (gün sayısı gerekiyorsa zincirde date-diff-days ile önceden bulunur).
- Ortalama ağırlıkların örneklemeden hesaplanması (ör. toplam ağırlık / adet) bu becerinin işi değildir; zincirde table-column-divide ile yapılır.

## Birimler (bağlayıcı)

- Wi, Wf: aynı birimde ağırlık (gram önerilir; oran birimden bağımsızdır, ama ikisi aynı birimde olmalıdır). t: gün. SGR (`sgr`): %/gün (`1.527` = günde %1.527).
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: Wi gram, Wf kg verilirse sonuç yanlış çıkar; t hafta verilirse sonuç %/hafta olur; beceri bunu sezmez.

## Girdi değerleri

- Wi (`initial_weight_column`): ondalık metin ve > 0 (`0`, `-0` geçersiz; ln tanımsızdır). Üst sınır yoktur (yalnız desen).
- Wf (`final_weight_column`): ondalık metin ve > 0. Wf < Wi geçerlidir ve eksi SGR verir (kilo kaybı); Wf = Wi geçerlidir ve 0 verir.
- t (`days_column`): ondalık metin, tam sayı değerli (`30.0` = 30, `30.5` geçersiz) ve ≥ 1 (`0` ve eksi değerler geçersiz).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta, `math` modülü, `power` ve `**` ile kesirli üs YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Sabit kesin Decimal `100`'dür. Her satırda her adım tam olarak bu sırayla ve bu bağlamda yapılır; işlenen sırası yazıldığı gibidir:

1. L1 = K.ln(Wf)
2. L2 = K.ln(Wi)
3. d = K.subtract(L1, L2)
4. n = K.multiply(100, d)
5. S50 = K.divide(n, t)
6. S50, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; tam yarıda sıfırdan uzağa, eksi değerlerde de: `-0.3665`→`-0.367`; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve S50'ye (50 basamaklı değere) uygulanır, matematiksel kesin değere değil.

Notlar:
- `ln` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da K'nin tanımlı yuvarlamasıyla yapıldığından S50 her platformda bayt bayt aynıdır. Başka işlem sırası (ör. önce Wf/Wi bölüp tek ln almak, önce d/t bölüp sonra 100 ile çarpmak) son basamakta farklı S50 verebilir ve bu sözleşmeye aykırıdır.
- W = 1 ise ln W = 0 kesin çıkar. Wf = Wi ise L1 = L2 ve d = 0, S50 = 0 kesin çıkar.
- Desen sınırları içinde |d| ≤ ln(10^32) + ln(10^8) ≈ 92.1 ve t ≥ 1 olduğundan |SGR| < 9300'dür; 32 tam basamak sınırı aşılamaz, ama kural yine bağlayıcıdır.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). Eksi SGR `-` işaretiyle yazılır (`-0.366`). Sıfır ya da yuvarlanınca sıfır kalan eksi değer `-0.000` değil `0.000` yazılır; `0E-…` biçimi yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış SGR'nin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir; K'de doğan `InvalidOperation` ya da `Overflow` ve son `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`30.0` yine `30.0`), ardından sabit adlı `sgr` sütunu. Satır sayısı ve sırası değişmez.
- `sgr` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `SGR` farklı addır ve sorun değildir).
- Satırlar bağımsızdır: aynı grup adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur; dönemlerin ardışıklığı denetlenmez.
- Satırsız tablo: yalnız `sgr` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Wi` ile `wi` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen üç sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez). Sütun adı alanları JSON metnidir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 10"`), `+10`, `.5`, `10.`, `10,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`decimals` 3; büyüme, kilo kaybı, değişmeyen ağırlık ve yuvarlanınca sıfır kalan eksi değer):

Girdi: `{"table":{"columns":["grup","Wi","Wf","gun"],"rows":[["A","10","25","60"],["B","150","450.5","90"],["C","200","190","14"],["D","5","5","30"],["E","1000","999.99","30"]]},"initial_weight_column":"Wi","final_weight_column":"Wf","days_column":"gun","decimals":3}`

Hesap:
- A: L1 = `3.2188758248682007492015186664523752790512027085370`; L2 = `2.3025850929940456840179914546843642076011014886288`; d = `0.9162907318741550651835272117680110714501012199082`; S50 = `1.5271512197902584419725453529466851190835020331803` → `1.527`. (Kaba denetim: ln 2.5 ≈ 0.9163; 91.63 / 60 ≈ 1.527.)
- B: L1 = `6.1103580770483926049767716354440077378726806311367`; L2 = `5.0106352940962557500139960248330775517741934007200`; d = `1.0997227829521368549627756106109301860984872304167`; S50 = `1.2219142032801520610697506784565890956649858115741` → `1.222`.
- C: L1 = `5.2470240721604861440270188865722177448384807499279`; L2 = `5.2983173665480366774532150308269049832777031116178`; d = `-0.0512932943875505334261961442546872384392223616899`; S50 = `-0.36638067419678952447282960181919456028015972635643` → `-0.366`.
- D: L1 = L2 = `1.6094379124341003746007593332261876395256013542685`; d = 0; S50 = 0 → `0.000`.
- E: L1 = `6.9077452789321367187181410107195926213747205372038`; L2 = `6.9077552789821370520539743640530926228033044658863`; d = `-0.0000100000500003333358333533335000014285839286825`; S50 = `-0.000033333500001111119444511111666671428613095608333333` → `0.000` (`-0.000` yazılmaz).

Çıktı: `{"ok":true,"result":{"table":{"columns":["grup","Wi","Wf","gun","sgr"],"rows":[["A","10","25","60","1.527"],["B","150","450.5","90","1.222"],["C","200","190","14","-0.366"],["D","5","5","30","0.000"],["E","1000","999.99","30","0.000"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 2; W = 1 ile ln = 0; `7.0` tam sayı sayılır; büyük kayıp; adı geçmeyen sütunda boş hücre denetlenmez):

Girdi: `{"table":{"columns":["id","w0","w1","t","not"],"rows":[["X1","1","2.71828182","1",""],["X2","0.5","1","7.0","?"],["X3","100","1","1",""]]},"initial_weight_column":"w0","final_weight_column":"w1","days_column":"t","decimals":2}`

Hesap:
- X1: L1 = `0.99999999688809116112971735211087089142051298695607`; L2 = 0; d = L1; S50 = `99.999999688809116112971735211087089142051298695607` → `100.00`.
- X2: L1 = 0; L2 = `-0.69314718055994530941723212145817656807550013436026`; d = `0.69314718055994530941723212145817656807550013436026`; S50 = `9.9021025794277901345318874494025224010785733480037` → `9.90`.
- X3: L1 = 0; L2 = `4.6051701859880913680359829093687284152022029772575`; d = `-4.6051701859880913680359829093687284152022029772575`; S50 = `-460.51701859880913680359829093687284152022029772575` → `-460.52`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["id","w0","w1","t","not","sgr"],"rows":[["X1","1","2.71828182","1","","100.00"],["X2","0.5","1","7.0","?","9.90"],["X3","100","1","1","","-460.52"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["id","w0","w1","t","not","sgr"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9`, adı geçen bir sütunun tabloda olmaması ya da tabloda `sgr` sütunu bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): Wi ya da Wf `"0"`, `"-0"` ya da `"-1"`; t `"0"`, `"-5"`, `"30.5"`; adı geçen sütunda `""`, `" 10"`, `"10,5"`, `"1e2"`; iki parametreye aynı sütun adı (ör. `initial_weight_column` ile `final_weight_column` aynı); adı geçen sütun tabloda yok; tabloda `sgr` adlı sütun var; `decimals` `-1`, `2.0` ya da `"2"`; zorunlu alan eksik (ör. `days_column` yok); fazladan alan (ör. `"output_column":"sgr2"`, `"temperature_column":"T"` ya da `"tgc":true`).
