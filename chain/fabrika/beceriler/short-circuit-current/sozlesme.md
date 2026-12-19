# short-circuit-current 0.1.0 sözleşmesi

Görev: her satırda trafo anma gücü S (kVA), sekonder hat (faz arası) gerilimi U (V) ve kısa devre gerilimi uk (%) değerlerinden, şebekeyi sonsuz güçlü sayarak trafo sekonder terminalindeki anma akımını In ve üç fazlı simetrik kısa devre akımını Ik hesaplar ve üç yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: kamuya açık genel elektrik tanımları; üç fazlı dengeli sistemde görünür güç S = √3·U·I, dolayısıyla In = S·1000 / (√3·U); kısa devre gerilimi uk, anma akımını sargılardan geçirmek için gereken gerilimin anma gerilimine yüzde oranıdır, dolayısıyla trafo empedansı yalnızken Ik = In / (uk/100) = S·1000 / (√3·U·uk/100). Belirli bir standarda dayanmaz; IEC 60909 kaynak olarak kullanılmaz ve yöntemi uygulanmaz. Kod alınmamıştır; yalnız tanım ve formül.

**Basitleştirme ve doğruluk sınırı (açıkça):** şebeke sonsuz güçlüdür (üst şebeke empedansı sıfır sayılır); trafo ile arıza noktası arasındaki kablo ve bara empedansı yok sayılır (arıza trafo terminalindedir); motor ve generatör katkısı, ark direnci, yük akımı yok sayılır; IEC 60909'daki gerilim katsayısı c (1.05/1.10) ve trafo düzeltme katsayısı KT uygulanmaz (c = 1, KT = 1); empedansın direnç/reaktans ayrımı yapılmaz, yalnız uk büyüklüğü kullanılır. Hesaplanan yalnız başlangıç simetrik etkin değeridir; tepe akımı ip, DC bileşen, kesme akımı, sürekli kısa devre akımı, tek fazlı ve iki fazlı arızalar kapsam dışıdır. Sonuç gerçek arıza akımının yaklaşık değeridir, koruma ayarı ya da cihaz seçimi için tek başına kanıt değildir. Birim dönüşümü yoktur: S kVA, U V (faz arası), uk yüzde olarak verilmelidir (MVA, kV ya da 0–1 kesri olarak verilen değer yanlış sonuç verir; beceri bunu ayırt edemez).

Zincirdeki yeri (uygulama 016-09): `csv-table-read` → `short-circuit-current` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "power_column": ad, "voltage_column": ad, "uk_column": ad, "decimals": 0–8 tam sayı}`; beş alanın beşi de zorunludur; başka alan yok.

## Parametreler

- `power_column`, `voltage_column`, `uk_column` boş olmayan JSON metinleridir, birbirinden farklıdır ve tabloda vardır.
- `decimals`: JSON tam sayısı, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); üç çıkış sütununun hepsi için ortaktır. Satır olmasa da doğrulanır.
- Çıkış sütun adları sabittir: `in_a`, `ik_a`, `ik_ka`. Bunlardan biri girdi tablosunda zaten varsa girdi geçersizdir.

## Geçerlilik kuralları (satır başına)

- S: `power_column` hücresi, ondalık metin, S > 0 (`0`, `-0`, eksi değer geçersiz).
- U: `voltage_column` hücresi, ondalık metin, U > 0.
- uk: `uk_column` hücresi, ondalık metin, 0 < uk ≤ 100 (`0`, `-0`, eksi değer, `100.00000001` geçersiz; `100` geçerlidir ve Ik = In verir). uk yüzde olarak verilir (`6`, `0.06` değil; `0.06` geçerli bir değerdir ama %0.06 sayılır).
- Satırlar bağımsızdır; aynı trafo adı ya da aynı değerler birden çok satırda gelirse her biri ayrı ve aynı biçimde hesaplanır; yinelenme denetimi yoktur.

## Hesap (adım adım, belirlenimli)

Ara hesaplar Python `decimal` anlamıyla (General Decimal Arithmetic) şu bağlamda yapılır: `B = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999)`. "Bağlamda" demek, işlemin sonucunun 50 anlamlı basamağa yarımda çifte yuvarlanması demektir (50 kesir basamağı değil). Kayan nokta kullanılmaz. S, U, uk girdideki kesin değerlerdir.

1. r = `B.sqrt(Decimal(3))` = 1.7320508075688772935274463415058723669428052538104 (50 anlamlı basamak; her satırda aynıdır).
2. a = `B.multiply(r, U)` (√3·U).
3. P = `B.multiply(S, Decimal(1000))` (S·1000; S en çok 40 anlamlı basamaklı olduğundan kesindir).
4. In50 = `B.divide(P, a)`.
5. b = `B.divide(B.multiply(a, uk), Decimal(100))` (√3·U·uk/100; önce a × uk bağlamda çarpılır, sonra 100'e bölünür; 100'e bölme kesindir).
6. Ik50 = `B.divide(P, b)` (A).
7. IkkA50 = `B.divide(Ik50, Decimal(1000))` (kA; kesin kaydırma).
8. Son adım: In50, Ik50 ve IkkA50 ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) bir kez yuvarlanır (`x.quantize(10^-decimals, rounding=ROUND_HALF_UP)`). `ik_ka`, yuvarlanmış `ik_a` değerinden değil, IkkA50'den yuvarlanır. Başka yuvarlama yoktur; Ik, In50 × 100 / uk yoluyla hesaplanmaz.

- Yazım: her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz). Değerler > 0 olduğundan eksi işaret oluşmaz; çok küçük değer yuvarlanınca sıfır olabilir ve `0.00` biçiminde yazılır (negatif sıfır yazılmaz).
- 32 basamak sınırı: yuvarlanmış üç değerden herhangi birinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir (ör. çok büyük S ile çok küçük U ve uk).

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından sırasıyla `in_a` (anma akımı, A), `ik_a` (kısa devre akımı, A), `ik_ka` (kısa devre akımı, kA). Satır sayısı ve sırası girdiyle aynıdır.
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır (parametreler yine doğrulanır; sabit adlar tabloda olmamalıdır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+400`, `.4`, `400.`, `0,4`, `4e2`, `6%`, `400V` geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleridir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`S` ile `s` farklıdır; `In_A` sabit `in_a` ile çakışmaz); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı INVALID_INPUT'tur.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 2; denetlenmeyen sütun):

Girdi:
`{"table":{"columns":["trafo","S_kVA","U_V","uk","not"],"rows":[["TR1","1000","400","6",""],["TR2","630","400","4","x"],["TR3","2500","690","6",""]]},"power_column":"S_kVA","voltage_column":"U_V","uk_column":"uk","decimals":2}`

Hesap:
- TR1: a = √3 × 400 = 692.8203230275509174…; In50 = 1000000 / a = 1443.3756729740644112… → `1443.38`; b = a × 6 / 100 = 41.5692193816530550…; Ik50 = 1000000 / b = 24056.2612162344068545… → `24056.26`; IkkA50 = 24.0562612162… → `24.06`.
- TR2: In50 = 630000 / 692.8203230275… = 909.3266739736605791… → `909.33`; b = 27.7128129211020366…; Ik50 = 22733.1668493415144775… → `22733.17`; `22.73`.
- TR3: a = √3 × 690 = 1195.1150572225253325…; In50 = 2500000 / a = 2091.8488014116875525… → `2091.85`; b = 71.7069034333515199…; Ik50 = 34864.1466901947925428… → `34864.15`; `34.86`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["trafo","S_kVA","U_V","uk","not","in_a","ik_a","ik_ka"],"rows":[["TR1","1000","400","6","","1443.38","24056.26","24.06"],["TR2","630","400","4","x","909.33","22733.17","22.73"],["TR3","2500","690","6","","2091.85","34864.15","34.86"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 3; uk = 100 sınırı, sıfır sonlu yazım, kA ayrı yuvarlama):

Girdi:
`{"table":{"columns":["no","S","U","uk"],"rows":[["1","100","400","4"],["2","1600","400","6"],["3","0.5","400","100"]]},"power_column":"S","voltage_column":"U","uk_column":"uk","decimals":3}`

Hesap:
- 1: In50 = 100000 / 692.8203230275… = 144.3375672974064411… → `144.338`; Ik50 = 100000 / 27.7128129211… = 3608.4391824351610281… → `3608.439`; IkkA50 = 3.6084391824… → `3.608`.
- 2: In50 = 2309.4010767585030580… → `2309.401`; Ik50 = 38490.0179459750509672… → `38490.018`; IkkA50 = 38.4900179459… → `38.490` (sondaki sıfır yazılır).
- 3: uk = 100 → b = a; In50 = Ik50 = 500 / 692.8203230275… = 0.7216878364870322056… → `0.722`; IkkA50 = 0.0007216878… → `0.001`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["no","S","U","uk","in_a","ik_a","ik_ka"],"rows":[["1","100","400","4","144.338","3608.439","3.608"],["2","1600","400","6","2309.401","38490.018","38.490"],["3","0.5","400","100","0.722","0.722","0.001"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["trafo","S_kVA","U_V","uk","not","in_a","ik_a","ik_ka"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- TR1'in `uk` hücresi `"0"`, `"-6"`, `"100.5"`, `"6%"` ya da `""`; `S_kVA` hücresi `"0"` ya da `"1 000"`; `U_V` hücresi `"0.4kV"` ya da `"-400"`.
- `"uk_column":"U_V"` (`voltage_column` ile aynı); `"power_column":"s_kva"` (tabloda yok; harf duyarlı).
- Tablonun `not` sütunu `ik_a` adıyla yeniden adlandırılmış (sabit çıkış adı tabloda var).
- `"decimals":9`, `"decimals":2.0`, `decimals` alanı yok; fazladan bir alan (`"c_factor":"1.1"`).
