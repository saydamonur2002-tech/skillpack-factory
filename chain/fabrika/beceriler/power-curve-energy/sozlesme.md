# power-curve-energy 0.1.0 sözleşmesi

Görev: her satırda rüzgâr hızını, istekte verilen türbin güç eğrisinden parçalı doğrusal aradeğerlemeyle güce (kW) çevirir, aralık süresi verilmişse enerjiyi (kWh) de hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: genel tanımlar; parçalı doğrusal aradeğerleme (matematik, kamu malı) ve enerji = güç × süre (kWh = kW × h). Güç eğrisi kavramı (hız–güç noktaları tablosu) rüzgâr türbini belgelerinde genel kullanımdadır; telifli bir standardın tablosu ya da metni alınmaz, türbin eğrisi gömülü değildir, eğriyi kullanıcı üretici belgesinden istekte verir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "speed_column": ad, "curve": [N, N, ...], "hours": P, "decimals": 0–8 tam sayı}`; burada N = `{"speed": ondalık metin, "power": ondalık metin}` (tam olarak bu iki alan) ve P = `{"column": ad} | {"constant": ondalık metin}` (tam olarak bir alan); `hours` isteğe bağlıdır, diğerleri zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın hızından, verilen eğriye göre o satırın gücü ve (süre verilmişse) enerjisi. Hava yoğunluğu düzeltmesi (air-density-correction), toplam enerji (table-group-sum), kapasite faktörü (table-column-divide), kullanılabilirlik, kayıp ve verim düşümü kapsam dışıdır.
- Gömülü türbin eğrisi, varsayılan eğri ya da üretici veritabanı yoktur. Eğri, istekte verilen noktalardan ibarettir; eğrinin hangi hava yoğunluğuna ait olduğu denetlenmez.
- Birimler: hız m/s, güç kW, süre saat (h), enerji kWh. Beceri birim dönüşümü yapmaz ve birimi denetleyemez (hız km/h, güç W verilirse sonuç o birimlerdedir; sütun adları yine `power_kw`, `energy_kwh` olur).
- Her satırın hızı o aralığın temsil hızıdır (ör. 10 dakikalık ortalama); aralık içi dağılım modellenmez. 018-08 zincirinde `speed_column`, air-density-correction'ın yazdığı düzeltilmiş hız sütunu (`speed_normalized`) olabilir; beceri hücredeki yazılı (yuvarlanmış) değeri kullanır.

## Girdi değerleri

- `curve`: en az 2 nokta. Her noktada `speed` ve `power` JSON metni olarak ondalık metindir (`{"speed": 3, "power": "0"}` geçersiz). `speed` ≥ 0, `power` ≥ 0. Noktalar `speed` değerine göre sayısal değerce kesin artan sırada verilir (`4` ile `4.0` eşittir → geçersiz; sırasız ya da azalan → geçersiz; sıralama yapılmaz). Güç değerlerinde artma koşulu yoktur (düşen ya da sabit güç geçerlidir). Eğri satır olmasa da doğrulanır.
- `speed_column` V: rüzgâr hızı, ondalık metin, V ≥ 0 (`-0` sıfırdır ve geçerlidir; eksi hız geçersizdir).
- `hours` h: aralık süresi, saat; ondalık metin, h > 0 (`0` ve `-0` geçersiz). `constant` satır olmasa da doğrulanır; `column` her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. Güç ve enerji aynı `decimals` ile yazılır.

## Hesap

Eğri noktaları (v1, p1), …, (vk, pk), v1 < v2 < … < vk. Her satırın hızı V için güç P(V):

- V < v1 (devreye girme altı): P = 0.
- V > vk (durdurma üstü): P = 0. Eğrinin son noktası durdurma (cut-out) hızı sayılır; son değer sürdürülmez. Son noktanın ötesinde sabit güç isteniyorsa kullanıcı eğriye o hıza kadar nokta ekler (ör. `{"speed":"30","power":"2000"}`).
- vi ≤ V ≤ v(i+1) olan bölüt için: P = pi + (p(i+1) − pi) × (V − vi) / (v(i+1) − vi). V tam bir eğri noktasına eşitse (V = vi) P = pi'dir; iki komşu bölüt aynı değeri verir. V = v1 ise P = p1, V = vk ise P = pk (uç noktalar eğriye dahildir; p1 ya da pk sıfır değilse eğrinin uçlarında süreksizlik olur, bu sözleşmeye uygundur).
- Enerji (yalnız `hours` verilmişse): E = P × h, P'nin yuvarlanmamış kesin değerinden (yazılan `power_kw` değerinden değil).
- Bütün adımlar kesin kesirdir (Fraction ya da eşdeğer kesin aritmetik; bölmeler sonlu bir Decimal bağlamına yapılmaz); kayan nokta ve ara yuvarlama yoktur.
- Her sonuç kesin değerinden bir kez, birbirinden bağımsız olarak `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `142.5` → 0 basamakta `143`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Sıfır sonuç `0`, `0.00` gibi yazılır; `-0` yazılmaz (bütün değerler ≥ 0 olduğundan eksi sonuç çıkmaz). Bu yüzden yazılan `power_kw` × h, yazılan `energy_kwh` ile son basamakta farklı olabilir; bu sözleşmeye uygundur.
- 32 tam basamak sınırı: yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`7.50` yine `7.50`), ardından sabit adlı `power_kw` ve yalnız `hours` verilmişse `energy_kwh`. Satır sayısı ve sırası değişmez.
- `hours` yoksa `energy_kwh` sütunu yazılmaz; bu durumda girdi tablosunda `energy_kwh` adlı sütun bulunması serbesttir ve sütun aynen taşınır.
- Yazılacak sabit adlardan biri (`energy_kwh` yalnız `hours` verilmişse) girdi tablosunda varsa girdi geçersizdir (harf duyarlı: `Power_kW` sorun değildir).
- Satırlar bağımsızdır: aynı zaman damgası, aynı türbin ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır. `curve`, `hours.constant`, adı geçen sütunların varlığı, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Hiz` ile `hiz` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen adlar (`speed_column` ve verilmişse `hours.column`) tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem `curve` değerleri hem `hours.constant` buna uyar. Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 4"`), `+4`, `.5`, `4.`, `4,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer (0 gibi) verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre, nokta ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Bütün örneklerde eğri C: `[{"speed":"3","power":"0"},{"speed":"4","power":"80"},{"speed":"6","power":"330"},{"speed":"13","power":"2000"},{"speed":"25","power":"2000"}]`.

Örnek 1 (süre yok, `decimals` 2; devreye girme altı, uç noktalar, durdurma üstü):

Girdi: `{"table":{"columns":["zaman","hiz"],"rows":[["00:00","2.9"],["00:10","3"],["00:20","4.5"],["00:30","7"],["00:40","12.5"],["00:50","25"],["01:00","25.5"]]},"speed_column":"hiz","curve":C,"decimals":2}`

Hesap:
- 2.9 < 3 → 0 → `0.00`.
- 3 = v1 → p1 = 0 → `0.00`.
- 4.5: bölüt (4, 80)–(6, 330): 80 + 250 × 0.5 / 2 = 142.5 → `142.50`.
- 7: bölüt (6, 330)–(13, 2000): 330 + 1670 × 1 / 7 = 3980/7 = 568.571428… → `568.57`.
- 12.5: 330 + 1670 × 6.5 / 7 = 13165/7 = 1880.714285… → `1880.71`.
- 25 = vk → pk = 2000 → `2000.00`.
- 25.5 > 25 → 0 → `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["zaman","hiz","power_kw"],"rows":[["00:00","2.9","0.00"],["00:10","3","0.00"],["00:20","4.5","142.50"],["00:30","7","568.57"],["00:40","12.5","1880.71"],["00:50","25","2000.00"],["01:00","25.5","0.00"]]}}}`, çıkış 0.

Örnek 2 (süre sütundan, `decimals` 0; tam yarı ve enerjinin kesin güçten hesaplanması):

Girdi: `{"table":{"columns":["id","v","h"],"rows":[["a","4.5","0.5"],["b","7","1"],["c","10","0.25"],["d","2","1"]]},"speed_column":"v","curve":C,"hours":{"column":"h"},"decimals":0}`

Hesap:
- a: P = 142.5 → `143` (tam yarı, sıfırdan uzağa); E = 142.5 × 0.5 = 71.25 → `71` (yazılan 143 × 0.5 = 71.5 → 72 değil; E kesin P'den hesaplanır).
- b: P = 3980/7 = 568.571… → `569`; E = 568.571… → `569`.
- c: P = 330 + 1670 × 4 / 7 = 8990/7 = 1284.285… → `1284`; E = 8990/7 × 0.25 = 4495/14 = 321.071… → `321`.
- d: 2 < 3 → P = 0 → `0`; E = 0 → `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["id","v","h","power_kw","energy_kwh"],"rows":[["a","4.5","0.5","143","71"],["b","7","1","569","569"],["c","10","0.25","1284","321"],["d","2","1","0","0"]]}}}`, çıkış 0.

Örnek 3 (süre sabit, 10 dakika ≈ `0.16666667` h, `decimals` 2):

Girdi: `{"table":{"columns":["v"],"rows":[["13"],["12.5"]]},"speed_column":"v","curve":C,"hours":{"constant":"0.16666667"},"decimals":2}`

Hesap: 13 = eğri noktası → P = 2000 → `2000.00`; E = 2000 × 0.16666667 = 333.33334 → `333.33`. 12.5 → P = 13165/7 → `1880.71`; E = 13165/7 × 0.16666667 = 313.452387221428… → `313.45`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["v","power_kw","energy_kwh"],"rows":[["13","2000.00","333.33"],["12.5","1880.71","313.45"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["id","v","h","power_kw","energy_kwh"],"rows":[]}}}`, çıkış 0. Satırsız olsa da tek noktalı eğri ya da `hours` `{"constant":"0"}` INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): hız hücresi `"-1"`, `""`, `" 5"`, `"5,5"`; süre hücresi `"0"` ya da `"-0.5"`; eğride tek nokta; eğri hızları `["3","4","4.0"]` (kesin artan değil) ya da `["4","3"]`; eğri noktasında `"power":"-5"`; eğri noktasında üçüncü alan ya da sayı tipi değer; `hours` nesnesinde iki alan ya da hiç alan yok; `speed_column` ile `hours.column` aynı ad; tabloda `power_kw` adlı sütun var; `hours` verilmiş ve tabloda `energy_kwh` var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan (ör. `"cut_out":"25"`).
