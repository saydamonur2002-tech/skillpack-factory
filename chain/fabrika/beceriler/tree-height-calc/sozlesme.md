# tree-height-calc 0.1.0 sözleşmesi

Görev: her satırda ağaca yatay mesafe D, tepeye eğim açısı α_top ve dibe eğim açısı α_base'den tanjant yöntemiyle ağaç boyunu H = D × (tan α_top − tan α_base) (m) hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: klinometre (eğim ölçer) ile boy ölçümünün tanjant yöntemi; ABD Tarım Bakanlığı Orman Servisi (USDA Forest Service) ölçme ve envanter yönergelerinde (ABD hükümeti belgeleri, kamu malı) anlatılan, göz hizasından tepeye ve dibe okunan iki açının tanjantları farkının yatay mesafeyle çarpımıdır; dik üçgen trigonometrisinin genel bilgisidir. sin ve cos için Maclaurin (Taylor) serileri genel matematik bilgisidir. Yalnız tanım ve formül kendi sözlerimizle alınmıştır; uygulama bağlamındaki depolardan (ör. milos-agathon/tree-height-maps-meta) kod alınmamıştır. Bu oturumda ağ olmadığı için yöntemin belirli bir belgedeki yeri doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanım ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "distance_column": ad, "top_angle_column": ad, "base_angle_column": ad, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; üç sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: bir satırın (bir ağacın) D, α_top ve α_base değerlerinden tek boy. Ortalama boy, boy eğrisi ya da toplam table-group-sum ve benzeri becerilerin işidir.
- Kapsam dışı (beceri bunları yapmaz, parametresi de yoktur): yüzde eğim skalası (açı yerine % okuma; kullanıcı açıyı derece olarak verir), eğik (eğim boyunca) mesafeden yatay mesafeye düzeltme (D her zaman yatay mesafedir), ağacın eğikliği (yatık ağaç) düzeltmesi, tek açı ile göz yüksekliği ekleme yöntemi, sinüs yöntemi (lazer mesafe ölçerle tepeye eğik mesafe), derece dışında açı birimleri (grad, radyan) ve dakika/saniye gösterimi.
- Tepenin ve dibin aynı ağaca ait ve aynı noktadan okunmuş olduğu varsayılır; beceri bunu denetleyemez.

## Birimler ve işaret (bağlayıcı)

- D: metre (m), gözlemciden ağaç gövdesine yatay mesafe. α_top, α_base: ondalık derece. H (`height_m`): metre (m).
- Açı işareti: göz hizasının (yatayın) üstü artı, altı eksi. Düz arazide dip genellikle eksidir (ör. −5); gözlemci ağacın dibinden aşağıdaysa (ağaç yamaç yukarıda) α_base artı olabilir; gözlemci ağaç tepesinden yukarıdaysa α_top da eksi olabilir. Formül her durumda aynıdır.
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: D adım ya da ft verilirse sonuç o birimde çıkar ama sütun adı yine `height_m`'dir; beceri bunu sezmez.

## Girdi değerleri

- D (`distance_column`): ondalık metin ve > 0 (`0`, `-0`, eksi değer geçersiz). Üst sınır yoktur (yalnız 32 tam basamak kuralı).
- α_top (`top_angle_column`), α_base (`base_angle_column`): ondalık metin, −80 ≤ α ≤ 80 (iki uç dahil; `80.00000001` ve `-80.00000001` geçersiz). `-0` sıfırdır.
- Her satırda α_top > α_base (sayısal değerce kesin büyük; eşitlik geçersizdir, `5` ile `5.0` eşittir).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta (`float`), `math` modülü ve `**`/`power` YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. π, 50 anlamlı basamaklı şu kesin Decimal literalidir ve yalnız bu literal kullanılır (π'yi hesaplamak ya da başka bir π değeri kullanmak yasaktır):

PI = `3.1415926535897932384626433832795028841971693993751`

Seri durdurma sınırı E = kesin Decimal `1E-60`. Sabitler `180` ve `1` kesin Decimal tam sayılarıdır. Bütün adımlar K'de yapılır (K.add, K.subtract, K.multiply, K.divide, K.minus); işlenen sırası yazıldığı gibidir.

Derece → radyan, bir açı α için:
- r1 = K.multiply(α, PI); x = K.divide(r1, 180)

sin(x) (Maclaurin serisi x − x³/3! + x⁵/5! − …), şu döngüyle:
1. x2 = K.multiply(x, x)
2. t = x; S = x; k = 1  (ilk terim her zaman toplamdadır)
3. m = (2k)·(2k+1) kesin tam sayı (k = 1 için 6, k = 2 için 20, …); q = K.multiply(t, x2); t = K.divide(q, m); t = K.minus(t)
4. |t| < E ise döngü biter ve bu t toplama EKLENMEZ; değilse S = K.add(S, t), k = k + 1 ve 3. adıma dönülür.
5. sin(x) = S.

cos(x) (Maclaurin serisi 1 − x²/2! + x⁴/4! − …), şu döngüyle:
1. x2 = K.multiply(x, x)
2. t = 1; S = 1; k = 1  (ilk terim her zaman toplamdadır)
3. m = (2k−1)·(2k) kesin tam sayı (k = 1 için 2, k = 2 için 12, …); q = K.multiply(t, x2); t = K.divide(q, m); t = K.minus(t)
4. |t| < E ise döngü biter ve bu t toplama EKLENMEZ; değilse S = K.add(S, t), k = k + 1 ve 3. adıma dönülür.
5. cos(x) = S.

tan(α) = K.divide(sin(x), cos(x)); sin ve cos aynı x'ten, her biri kendi x2'siyle ayrı ayrı hesaplanır. |α| ≤ 80° iken |x| ≤ 1.3963, cos(x) > 0.17'dir; sıfıra bölme oluşmaz.

Boy, her satırda:
1. Tt = tan(α_top)
2. Tb = tan(α_base)
3. dT = K.subtract(Tt, Tb)
4. H50 = K.multiply(D, dT)
5. H50, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve H50'ye (50 basamaklı değere) uygulanır, matematiksel kesin değere değil.

Notlar:
- Sınır E = 1E-60, K'nin 50 anlamlı basamağının altındadır; döngü |x| ≤ 1.3963 için en çok 25 ek terimde biter. Durdurma testi yeni hesaplanan terimin mutlak değeriyle (kesin karşılaştırma) yapılır; toplamın değişip değişmediğine bakılmaz.
- α = 0 (ya da `-0`) ise r1 ve x sıfırdır (Decimal gösterimi `0E-49` olabilir; değeri 0'dır), sin döngüsünün ilk yeni terimi 0 < E olduğundan sin = 0, cos = 1, tan = 0'dır.
- Seri toplamı her adımda K'de yuvarlandığından sin, cos ve tan matematiksel değerden 50. basamakta ayrılabilir (ör. cos 60° = `0.49999999999999999999999999999999999999999999999995`, tan 45° = `1.0000000000000000000000000000000000000000000000001`); bağlayıcı olan bu döngü ve bu işlem sırasıdır. Başka yöntem (ör. tan serisi, açı indirgeme, `math.tan`, farklı E, toplama sırası ya da terimi K.minus yerine sonradan çıkarma) son basamakta farklı H50 verebilir ve bu sözleşmeye aykırıdır.
- α_top > α_base ve tan aralıkta artan olduğundan dT > 0 ve H > 0'dır.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). H > 0 olduğundan eksi işaret çıkmaz; yuvarlanınca sıfır kalan sonuç `0`, `0.000` gibi yazılır ve geçerlidir; `-0` ya da üslü biçim yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış H'nin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük D) girdi geçersizdir. Bu büyüklükte bir H50'nin `quantize` adımında doğan `InvalidOperation` ve K'de doğan `InvalidOperation` ya da `Overflow` da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`-5.0` yine `-5.0`), ardından sabit adlı `height_m` sütunu. Satır sayısı ve sırası değişmez.
- `height_m` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Height_m` farklı addır).
- Satırlar bağımsızdır: aynı ağaç numarası ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur.
- Satırsız tablo: yalnız `height_m` adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`D` ile `d` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen üç sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 35"`), `+35`, `.5`, `35.`, `35,5`, `35°`, `35%`, `3.5e1`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam, sabit π literali, sabit seri sınırı ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`decimals` 2; düz arazi, yamaç yukarıdaki ağaç ve 45°/0° durumu):

Girdi: `{"table":{"columns":["agac","D","tepe","dip"],"rows":[["A1","20","35","-5"],["A2","15","60","10"],["A3","10","45","0"]]},"distance_column":"D","top_angle_column":"tepe","base_angle_column":"dip","decimals":2}`

Hesap:
- A1, α_top = 35: x = `0.61086523819801535192329176897101444970500516098961`; sin = `0.57357643635104609610803191282615786462043337145099`; cos = `0.81915204428899178968448838591684343189001146902618`; Tt = `0.70020753820970977945852271944483265185285804456783`. α_base = −5: x = `-0.087266462599716478846184538424430635672143594427089`; sin = `-0.087155742747658173558064270837473551377701156149706`; cos = `0.99619469809174553229501040247388804618356267264584`; Tb = `-0.087488663525924005222018669434961458119454276368113`. dT = `0.78769620173563378468054138887979410997231232093594`; H50 = `15.753924034712675693610827777595882199446246418719` → `15.75`. (Kaba denetim: tan 35° ≈ 0.7002, tan 5° ≈ 0.0875; 20 × 0.7877 ≈ 15.75.)
- A2, α_top = 60: x = `1.0471975511965977461542144610931676280657231331251`; sin = `0.86602540378443864676372317075293618347140262690524`; cos = `0.49999999999999999999999999999999999999999999999995`; Tt = `1.7320508075688772935274463415058723669428052538107`. α_base = 10: x = `0.17453292519943295769236907684886127134428718885417`; sin = `0.17364817766693034885171662676931479600037567718405`; cos = `0.98480775301220805936674302458952301367064325171984`; Tb = `0.17632698070846497347109038686861898612163306234808`. dT = `1.5557238268604123200563559546372533808211721914626`; H50 = `23.335857402906184800845339319558800712317582871939` → `23.34`.
- A3, α_top = 45: x = `0.78539816339744830961566084581987572104929234984378`; sin = `0.70710678118654752440084436210484903928483593768850`; cos = `0.70710678118654752440084436210484903928483593768846`; Tt = `1.0000000000000000000000000000000000000000000000001`. α_base = 0: sin = 0, cos = 1, Tb = 0. dT = Tt; H50 = `10.000000000000000000000000000000000000000000000001` → `10.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["agac","D","tepe","dip","height_m"],"rows":[["A1","20","35","-5","15.75"],["A2","15","60","10","23.34"],["A3","10","45","0","10.00"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 3; ±80 sınırları, iki açı da eksi, sıfıra yuvarlanan çok küçük boy):

Girdi: `{"table":{"columns":["no","mesafe","ust","alt"],"rows":[["B1","1","80","-80"],["B2","12.5","-10","-40"],["B3","8","0.00000001","0"]]},"distance_column":"mesafe","top_angle_column":"ust","base_angle_column":"alt","decimals":3}`

Hesap:
- B1, α_top = 80: x = `1.3962634015954636615389526147908901707542975108334`; sin = `0.98480775301220805936674302458952301367064325171985`; cos = `0.17364817766693034885171662676931479600037567718405`; Tt = `5.6712818196177095309944184398639644216253782606904`. α_base = −80: x = `-1.3962634015954636615389526147908901707542975108334`; sin = `-0.98480775301220805936674302458952301367064325171985`; cos aynı; Tb = `-5.6712818196177095309944184398639644216253782606904`. dT = `11.342563639235419061988836879727928843250756521381`; H50 = dT → `11.343`.
- B2, α_top = −10: x = `-0.17453292519943295769236907684886127134428718885417`; sin = `-0.17364817766693034885171662676931479600037567718405`; cos = `0.98480775301220805936674302458952301367064325171984`; Tt = `-0.17632698070846497347109038686861898612163306234808`. α_base = −40: x = `-0.69813170079773183076947630739544508537714875541667`; sin = `-0.64278760968653932632264340990726343290755988420566`; cos = `0.76604444311897803520239265055541667393583245708040`; Tb = `-0.83909963117728001176312729812318136468743428301231`. dT = `0.66277265046881503829203691125456237856580122066423`; H50 = `8.2846581308601879786504613906820297320725152583029` → `8.285`.
- B3, α_top = 0.00000001: x = `1.7453292519943295769236907684886127134428718885417E-10`; sin = `1.7453292519943295769148298069315997332829984632424E-10`; cos = `0.99999999999999999998476912901066457003270148576958`; Tt = `1.7453292519943295769414126916026386737628616674323E-10`. α_base = 0: Tb = 0. H50 = `1.3962634015954636615531301532821109390102893339458E-9` → `0.000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","mesafe","ust","alt","height_m"],"rows":[["B1","1","80","-80","11.343"],["B2","12.5","-10","-40","8.285"],["B3","8","0.00000001","0","0.000"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["agac","D","tepe","dip","height_m"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da `"2"`, tabloda olmayan `base_angle_column`, ya da tabloda zaten `height_m` sütunu bulunması INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): D `"0"`, `"-0"` ya da `"-20"`; açı `"80.00000001"`, `"-81"` ya da `"90"`; α_top = α_base (ör. `"5"` ile `"5.0"`) ya da α_top < α_base (ör. tepe `"-5"`, dip `"35"`); adı geçen sütunda `""`, `" 35"`, `"35,5"`, `"35°"`; iki parametreye aynı sütun adı (ör. `top_angle_column` ile `base_angle_column` aynı); adı geçen sütun tabloda yok; tabloda `height_m` adlı sütun var; `decimals` `-1`, `2.0` ya da eksik; fazladan alan (ör. `"eye_height":"1.6"`, `"angle_unit":"percent"` ya da `"slope_distance":true`); D `"20000000000000000000000000000000"`, tepe `"80"`, dip `"0"` (H ≈ 1.13 × 10^32, 32 tam basamağı aşar; aynı açılarla D `"10000000000000000000000000000000"` H ≈ 5.67 × 10^31 verir ve geçerlidir).
