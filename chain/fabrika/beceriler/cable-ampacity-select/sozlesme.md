# cable-ampacity-select 0.1.0 sözleşmesi

Görev: her satırda tasarım akımı Ib ve isteğe bağlı düzeltme katsayılarından, istekte verilen akım taşıma tablosunda düzeltilmiş taşıma akımı Iz = It × k ≥ Ib olan en küçük kesiti seçer ve seçilen kesiti ile düzeltilmiş taşıma akımını iki yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: kamuya açık genel kablo boyutlandırma tanımı; iletkenin sürekli akım taşıma kapasitesi, döşeme koşullarına ait düzeltme katsayılarıyla çarpılmış tablo değeridir (Iz = It × k1 × k2 × …) ve devrenin tasarım akımından küçük olamaz (Ib ≤ Iz). Bu ölçüt IEC 60364-4-43 / 60364-5-52 ve ABD NFPA 70 (NEC) gibi belgelerde aynı anlamla geçer; bu yalnız bilgi notudur, o belgeler kaynak olarak kullanılmaz ve tabloları kopyalanmaz. Beceriye gömülü kesit/akım tablosu yoktur: tablo her çağrıda kullanıcıdan gelir. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız verilen tablo ve katsayılar kadar doğrudur. Beceri döşeme yöntemini, ortam sıcaklığını, gruplamayı ya da toprak ısıl direncini yorumlamaz, katsayı tablosuna bakmaz (katsayılar hücrede hazır gelir); koruma cihazı koordinasyonunu (Ib ≤ In ≤ Iz, I2 ≤ 1.45·Iz), gerilim düşümünü, kısa devre ısıl dayanımını, iletken malzemesini ve damar sayısını denetlemez. Bunlar ayrı adımlardır. Birim dönüşümü yoktur: akımlar A, kesit mm² kabul edilir; tablo ve Ib aynı birimde verilmelidir.

Zincirdeki yeri (uygulama 016-08): `csv-table-read` → `cable-ampacity-select` → `table-xlsx-write`. Gerekirse katsayılar önceden `table-join` ya da `table-column-multiply` ile tabloya getirilir.

Girdi: `{"table": ortak tablo, "current_column": ad, "factor_columns": [ad, ...], "ampacity_table": [{"size": ondalık metin, "ampacity": ondalık metin}, ...], "size_output_column": ad, "ampacity_output_column": ad, "decimals": 0–8 tam sayı}`; `factor_columns` isteğe bağlıdır, diğer altı alan zorunludur; başka alan yok.

## Parametreler

- `current_column`, `size_output_column`, `ampacity_output_column` ve `factor_columns` öğeleri boş olmayan JSON metinleridir.
- `current_column` ve her `factor_columns` öğesi tabloda vardır ve hepsi birbirinden farklıdır (aynı katsayı sütunu iki kez yazılamaz; akım sütunu katsayı sütunu olamaz).
- `factor_columns` verilmişse en az 1 öğeli dizidir (`[]` ve `null` geçersizdir). Alan yoksa k = 1.
- `size_output_column` ve `ampacity_output_column` tabloda yoktur ve birbirinden farklıdır.
- `decimals`: JSON tam sayısı, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz); yalnız düzeltilmiş taşıma akımının yazımı içindir.
- Bütün parametreler ve `ampacity_table` satır olmasa da doğrulanır.

## Akım taşıma tablosu (`ampacity_table`)

- JSON dizisi, en az 1 öğe. Her öğe tam olarak iki alanlı nesnedir: `size` (kesit, mm²) ve `ampacity` (düzeltilmemiş taşıma akımı It, A). Başka alan, eksik alan, dizi biçimli öğe (`["1.5","16"]`) geçersizdir.
- İki değer de JSON metnidir (JSON sayısı `16` geçersiz), ondalık metin desenine uyar ve > 0'dır (`0`, `-0`, eksi değer geçersiz).
- Sıra zorunludur ve beceri sıralama yapmaz: `size` değerleri dizideki sırayla sayısal değerce kesin artan, `ampacity` değerleri de kesin artan olmalıdır. Aynı kesit iki kez (`2.5` ve `2.50` dahil), azalan ya da eşit komşu kesit, kesit büyürken eşit ya da azalan taşıma akımı bütün girdiyi INVALID_INPUT yapar.

## Geçerlilik kuralları (satır başına)

- Ib: `current_column` hücresi, ondalık metin, Ib ≥ 0 (`0` geçerlidir ve ilk kesiti seçer; eksi değer geçersizdir).
- Her katsayı: `factor_columns` sütunlarının hücresi, ondalık metin, > 0 (`0`, `-0`, eksi değer geçersizdir; 1'den büyük katsayı geçerlidir, ör. düşük ortam sıcaklığı için `1.15`). Katsayı yüzde değil çarpandır (`87` değil `0.87`).
- Satırlar bağımsızdır; aynı devre adı ya da aynı değerler birden çok satırda gelirse her biri ayrı hesaplanır; yinelenme denetimi yoktur.

## Hesap (adım adım, belirlenimli)

1. k = verilen katsayı hücrelerinin `factor_columns` sırasıyla kesin çarpımı (yuvarlama yok; alan yoksa k = 1).
2. `ampacity_table` dizideki sırayla taranır; her öğe için Iz = It × k kesin (yuvarlamasız) hesaplanır.
3. Iz ≥ Ib olan ilk öğe seçilir. Eşitlik yeterlidir (Iz = Ib → seçilir). Karşılaştırma kesin değerle yapılır, yuvarlanmış değerle değil.
4. Seçilen öğe yoksa (en büyük kesitte bile Iz < Ib) iki çıkış hücresi de boş metindir (`""`); bu hata değildir, satır yine yazılır.
5. Seçilen öğe varsa:
   - `size_output_column` hücresi: seçilen `size` değeri, yuvarlamasız ve en kısa biçimde (sondaki kesir sıfırları ve boş kalan nokta atılır: `2.50`→`2.5`, `16.0`→`16`).
   - `ampacity_output_column` hücresi: seçilen öğenin kesin Iz değeri, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `19.25`→`19.3`) bir kez yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Iz > 0 olduğundan negatif sıfır oluşmaz.
- 32 basamak sınırı: yazılacak Iz değerinin yuvarlanmış tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. Seçilmeyen öğelerin Iz değerleri ve boş yazılan satırlar bu sınıra girmez.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `size_output_column`, ardından `ampacity_output_column`. Satır sayısı ve sırası girdiyle aynıdır.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır (parametreler ve `ampacity_table` yine doğrulanır).
- Zincir notu: boş çıkış hücresi ondalık metin değildir; bu sütunu ondalık bekleyen bir adıma vermek o adımda INVALID_INPUT verir.

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+20`, `.5`, `20.`, `0,87`, `2e1`, `87%` geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleridir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Ib` ile `ib` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı INVALID_INPUT'tur.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki taşıma tablosu yalnız hesap gösterimi için uydurulmuş değerlerdir; herhangi bir standardın tablosu değildir ve tasarımda kullanılmamalıdır.

Örnek 1 (iki katsayı sütunu, `decimals` 1; eşitlik, tam yarı, yetmeyen kesit, Ib = 0, denetlenmeyen sütun):

Girdi:
`{"table":{"columns":["devre","Ib","k_sic","k_grup","not"],"rows":[["D1","20","1","1",""],["D2","19.25","0.875","1","x"],["D3","45","0.91","0.8",""],["D4","80","1","1",""],["D5","0","0.5","1",""]]},"current_column":"Ib","factor_columns":["k_sic","k_grup"],"ampacity_table":[{"size":"1.5","ampacity":"16"},{"size":"2.50","ampacity":"22"},{"size":"4","ampacity":"30"},{"size":"6","ampacity":"38"},{"size":"10","ampacity":"52"},{"size":"16","ampacity":"70"}],"size_output_column":"kesit_mm2","ampacity_output_column":"Iz_A","decimals":1}`

Hesap:
- D1: k = 1; 16 < 20; 22 ≥ 20 → kesit `2.50` → `2.5`; Iz = 22 → `22.0`.
- D2: k = 0.875; 16 × 0.875 = 14 < 19.25; 22 × 0.875 = 19.25 = Ib, eşitlik yeterli → `2.5`; Iz = 19.25, tam yarı → `half_up` ile `19.3` (yarımda çift kuralı `19.2` verirdi; bu yanlıştır).
- D3: k = 0.91 × 0.8 = 0.728; Iz sırasıyla 11.648, 16.016, 21.84, 27.664, 37.856 (hepsi < 45), 50.96 ≥ 45 → `16`; `51.0`.
- D4: k = 1; en büyük kesitte Iz = 70 < 80 → iki hücre de `""`.
- D5: Ib = 0; k = 0.5; ilk öğe 16 × 0.5 = 8 ≥ 0 → `1.5`; `8.0`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["devre","Ib","k_sic","k_grup","not","kesit_mm2","Iz_A"],"rows":[["D1","20","1","1","","2.5","22.0"],["D2","19.25","0.875","1","x","2.5","19.3"],["D3","45","0.91","0.8","","16","51.0"],["D4","80","1","1","","",""],["D5","0","0.5","1","","1.5","8.0"]]}}}`, çıkış 0.

Örnek 2 (katsayı yok, `decimals` 0; tek öğeli tablo):

Girdi:
`{"table":{"columns":["hat","akim"],"rows":[["H1","100"],["H2","100.5"],["H3","99.99"]]},"current_column":"akim","ampacity_table":[{"size":"35","ampacity":"100"}],"size_output_column":"S","ampacity_output_column":"Iz","decimals":0}`

Hesap: k = 1, Iz = 100. H1: 100 ≥ 100 → `35`, `100`. H2: 100 < 100.5 → `""`, `""`. H3: 100 ≥ 99.99 → `35`, `100`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["hat","akim","S","Iz"],"rows":[["H1","100","35","100"],["H2","100.5","",""],["H3","99.99","35","100"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["devre","Ib","k_sic","k_grup","not","kesit_mm2","Iz_A"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Tablo sırasız: ilk iki öğenin yeri değişmiş (`2.50` önce, `1.5` sonra); aynı kesit iki kez (`{"size":"2.5","ampacity":"22"}` ve `{"size":"2.50","ampacity":"24"}`); kesit artarken taşıma akımı eşit (`{"size":"4","ampacity":"22"}`, önceki öğeyle aynı akım) ya da azalan (`{"size":"4","ampacity":"20"}`).
- Tablo öğesi `{"size":"1.5","ampacity":16}` (JSON sayısı), `{"size":"0","ampacity":"16"}`, `{"size":"1.5"}` (eksik alan), `{"size":"1.5","ampacity":"16","cu":"1"}` (fazla alan); `"ampacity_table":[]`.
- D1'in `Ib` hücresi `"-20"`, `""` ya da `"20 "`; D3'ün `k_grup` hücresi `"0"` ya da `"80%"`.
- `"factor_columns":[]`, `"factor_columns":["k_sic","k_sic"]`, `"factor_columns":["Ib"]` (akım sütunu), `"factor_columns":["K_sic"]` (tabloda yok; harf duyarlı).
- `"size_output_column":"not"` (tabloda var); `"ampacity_output_column":"kesit_mm2"` (öteki çıkış adıyla aynı); `"decimals":9`; `decimals` alanı yok.
