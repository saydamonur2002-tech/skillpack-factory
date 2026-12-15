# poultry-ventilation-rate 0.1.0 sözleşmesi

Görev: her satırda hayvan sayısı N, ortalama canlı ağırlık W ve kümes içi sıcaklık T'den, istekte verilen katsayılarla metabolik ağırlığa dayalı minimum havalandırma debisini Q = N × W^0.75 × (k_min + k_temp × max(0, T − T_base)) hesaplar ve tek sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: hayvanın ısı/metabolik üretiminin metabolik vücut ağırlığı W^0.75 ile orantılı olduğunu söyleyen genel bilimsel kural (M. Kleiber, "Body size and metabolism", Hilgardia 6(11), 1932; "Kleiber yasası") ve minimum havalandırmanın metabolik ağırlık başına bir taban debiyle, sıcaklık bir taban değerin üstüne çıktıkça doğrusal artan ek debiyle verildiği genel yöntem. Denklemin bu parametrik biçimi bu sözleşmenin tanımıdır; hiçbir katsayı değeri gömülmez. Irk kataloglarından (Ross, Cobb vb.), üretici kılavuzlarından ya da yayımlanmış havalandırma tablolarından değer kopyalanmamış, uygulama bağlamındaki depolardan (ör. zeyadmohammedd/smart-poultry-ventilation) kod alınmamıştır. Bu oturumda ağ olmadığı için yöntemin belirli bir kamu malı belgedeki yeri doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanım ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "count_column": ad, "weight_column": ad, "temperature_column": ad, "k_min": ondalık metin, "k_temp": ondalık metin, "t_base": ondalık metin, "decimals": 0–8 tam sayı}`; sekiz alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; üç sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın N, W ve T değerlerinden ve istekteki üç katsayıdan tek havalandırma debisi. Katsayıların ırka, yaşa ya da kümes tipine göre seçilmesi beceriye gömülmez; farklı katsayı gerekiyorsa tablo zincirde bölünür ya da her grup ayrı çağrılır.
- Kapsam dışı: ısı dengesine dayalı (duyulur ısı üretimi ile iç-dış sıcaklık farkından) havalandırma hesabı, nem dengesine dayalı hesap, CO2 (ya da NH3) birikimine dayalı hesap, en yüksek (yaz) havalandırma, fan sayısı ve fan seçimi, hava hızı, giriş açıklığı, dış hava sıcaklığı ve zamanlayıcı (çevrim) süresi. Bunlar ayrı becerilerin ya da zincir adımlarının işidir.
- Debi toplamı (birden çok bölme/kümes) table-group-sum'ın, kapasiteyle kıyas table-threshold-flag'in işidir.

## Birimler (bağlayıcı)

- N: hayvan (adet). W: kg/hayvan. T ve T_base: °C. `k_min`: m³/saat per kg^0.75. `k_temp`: m³/saat per kg^0.75 per °C. Q (`ventilation_m3h`): m³/saat.
- Beceri birim dönüşümü yapmaz ve birimi denetleyemez: W gram verilirse ya da katsayılar m³/dk ise sonuç yanlış çıkar; beceri bunu sezmez. Katsayılar ve sıcaklıklar aynı sıcaklık ölçeğinde (°C) olmalıdır.

## Girdi değerleri

- N (`count_column`): ondalık metin, tam sayı değerli (`12000.0` = 12000, `12000.5` geçersiz) ve ≥ 0 (`0` ve `-0` geçerlidir; boş bölme Q = 0 verir).
- W (`weight_column`): ondalık metin ve > 0 (`0`, `-0` geçersiz; ln tanımsızdır). Üst sınır yoktur (yalnız 32 tam basamak kuralı).
- T (`temperature_column`): ondalık metin, −60 ≤ T ≤ 60 (iki uç dahil).
- `k_min`: JSON metni olarak ondalık metin (`{"k_min": 0.6}` geçersiz), ≥ 0 (`-0` geçerlidir ve 0'dır).
- `k_temp`: JSON metni olarak ondalık metin, ≥ 0.
- `t_base`: JSON metni olarak ondalık metin, −60 ≤ T_base ≤ 60 (iki uç dahil).
- `k_min` = `k_temp` = 0 geçerlidir (her satır 0 verir).
- Üç katsayı sabittir (sütundan verilemez) ve satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta, `math` modülü, `power` ve `**` ile kesirli üs YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Üs sabiti kesin Decimal `0.75`'tir. Her satırda her adım tam olarak bu sırayla ve bu bağlamda yapılır; işlenen sırası yazıldığı gibidir:

1. L = K.ln(W)
2. x = K.multiply(0.75, L)
3. M = K.exp(x)  (metabolik ağırlık W^0.75)
4. d = K.subtract(T, T_base)
5. d < 0 ise d+ = 0; değilse d+ = d  (max(0, T − T_base); d = 0 ise d+ = 0)
6. c1 = K.multiply(k_temp, d+)
7. c = K.add(k_min, c1)  (metabolik kg başına debi)
8. q1 = K.multiply(N, M)
9. Q50 = K.multiply(q1, c)
10. Q50, `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda kullanılır ve Q50'ye (50 basamaklı değere) uygulanır, matematiksel kesin değere değil.

Notlar:
- `ln` ve `exp` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da K'nin tanımlı yuvarlamasıyla yapıldığından Q50 her platformda bayt bayt aynıdır. Başka işlem sırası (ör. W^0.75'i `power` ile, N × c'yi önce çarpıp sonra M ile, ya da N × W'yi önce çarpıp üsse almak) son basamakta farklı Q50 verebilir ve bu sözleşmeye aykırıdır.
- W = 1 ise L = 0, x = 0, M = 1 kesin olarak çıkar.
- Sıcaklık taban değerin altında ya da ona eşitse ek debi sıfırdır ve Q = N × W^0.75 × k_min olur.

Yazım ve sınır:
- Her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz). Q ≥ 0'dır; eksi işaret çıkmaz. Q = 0 (N = 0 ya da c = 0) ya da yuvarlanınca sıfır kalan sonuç `0`, `0.00` gibi yazılır ve geçerlidir; `-0` ya da `0E-…` biçimi yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış Q'nun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük N, W ya da katsayı) girdi geçersizdir. Bu büyüklükte bir Q50'nin `quantize` adımında doğan `InvalidOperation` ve K'de doğan `InvalidOperation` ya da `Overflow` da INVALID_INPUT'tur. Alt taşma tuzak değildir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`12000.0` yine `12000.0`), ardından sabit adlı `ventilation_m3h` sütunu. Satır sayısı ve sırası değişmez.
- `ventilation_m3h` girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Ventilation_m3h` farklı addır).
- Satırlar bağımsızdır: aynı kümes adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur.
- Satırsız tablo: yalnız `ventilation_m3h` adı eklenir, `rows` boş kalır. Katsayılar, `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`W` ile `w` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen üç sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler ve üç katsayı buna uyar. Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 2"`), `+2`, `.5`, `2.`, `2,5`, `1e3`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (`k_min` `"0.6"`, `k_temp` `"0.05"`, `t_base` `"20"`, `decimals` 2):

Girdi: `{"table":{"columns":["bolme","N","W","T"],"rows":[["B1","10000","2","28"],["B2","20000","1","18"],["B3","0","0.5","30"],["B4","15000","0.045","32"]]},"count_column":"N","weight_column":"W","temperature_column":"T","k_min":"0.6","k_temp":"0.05","t_base":"20","decimals":2}`

Hesap:
- B1: L = `0.69314718055994530941723212145817656807550013436026`; x = `0.51986038541995898206292409109363242605662510077020`; M = `1.6817928305074290860622509524664297900800685247136`; d = 8; c1 = 0.40; c = 1.00; q1 = `16817.928305074290860622509524664297900800685247136`; Q50 = `16817.928305074290860622509524664297900800685247136` → `16817.93`. (Kaba denetim: 2^0.75 ≈ 1.6818; 10000 × 1.6818 × (0.6 + 0.05 × 8) ≈ 16818.)
- B2: W = 1 → L = 0, x = 0, M = 1; d = −2 < 0 → d+ = 0; c1 = 0; c = 0.60; q1 = 20000; Q50 = 12000 → `12000.00`.
- B3: L = `-0.69314718055994530941723212145817656807550013436026`; x = `-0.51986038541995898206292409109363242605662510077020`; M = `0.59460355750136053335874998528023795764648604623190`; d = 10; c = 1.10; N = 0 → q1 = 0; Q50 = 0 → `0.00`.
- B4: L = `-3.1010927892118172946627245569818535739827219959723`; x = `-2.3258195919088629709970434177363901804870414969792`; M = `0.097703334364894587150236547490149553700625246961312`; d = 12; c1 = 0.60; c = 1.20; q1 = `1465.5500154734188072535482123522433055093787044197`; Q50 = `1758.6600185681025687042578548226919666112544453036` → `1758.66`. (Kaba denetim: 0.045^0.75 ≈ 0.0977; 15000 × 0.0977 × 1.2 ≈ 1759.)

Çıktı: `{"ok":true,"result":{"table":{"columns":["bolme","N","W","T","ventilation_m3h"],"rows":[["B1","10000","2","28","16817.93"],["B2","20000","1","18","12000.00"],["B3","0","0.5","30","0.00"],["B4","15000","0.045","32","1758.66"]]}}}`, çıkış 0.

Örnek 2 (`k_min` `"0"`, `k_temp` `"0.1"`, `t_base` `"25.5"`, `decimals` 0; T = T_base ve T < T_base ile sıfır debi; `12000.0` tam sayı sayılır):

Girdi: `{"table":{"columns":["kumes","adet","agirlik","sicaklik"],"rows":[["K1","1000","2.5","25.5"],["K2","500","3","35"],["K3","12000.0","1.6","-5"]]},"count_column":"adet","weight_column":"agirlik","temperature_column":"sicaklik","k_min":"0","k_temp":"0.1","t_base":"25.5","decimals":0}`

Hesap:
- K1: M = `1.9881768219176266629346691890671330752326472766212`; d = 0 → d+ = 0; c = 0; Q50 = 0 → `0`.
- K2: L = `1.0986122886681096913952452369225257046474905578227`; x = `0.82395921650108226854643392769189427848561791836702`; M = `2.2795070569547776419935632519636360061903203466618`; d = 9.5; c1 = 0.95; c = 0.95; q1 = `1139.7535284773888209967816259818180030951601733309`; Q50 = `1082.7658520535193799469425446827271029404021646644` → `1083`.
- K3: M = `1.4226235280311382409803369561541478757886324211218`; d = −30.5 < 0 → d+ = 0; c = 0; Q50 = 0 → `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kumes","adet","agirlik","sicaklik","ventilation_m3h"],"rows":[["K1","1000","2.5","25.5","0"],["K2","500","3","35","1083"],["K3","12000.0","1.6","-5","0"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["bolme","N","W","T","ventilation_m3h"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `k_min` `"-0.1"`, `k_temp` `0.05` (JSON sayısı), `t_base` `"60.5"` ya da `decimals` `9` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): N `"-1"` ya da `"100.5"`; W `"0"`, `"-0"` ya da `"-2"`; T `"60.01"` ya da `"-60.5"`; adı geçen sütunda `""`, `" 2"`, `"2,5"`, `"1e3"`; `k_min` ya da `k_temp` negatif (`"-0.01"`); `t_base` `"-61"`; katsayılardan biri eksik (ör. `t_base` verilmemiş); iki parametreye aynı sütun adı (ör. `weight_column` ile `temperature_column` aynı); adı geçen sütun tabloda yok; tabloda `ventilation_m3h` adlı sütun var; `decimals` `-1`, `2.0` ya da `"2"`; fazladan alan (ör. `"output_column":"Q"` ya da `"exponent":"0.75"`); N `"10000000000000000000000000000000"`, W `"1"`, `k_min` `"10"`, `k_temp` `"0"` (Q = 10^32, 32 tam basamağı aşar).
