# steam-properties 0.1.0 sözleşmesi

Görev: her satırda bir sütundaki doyma basıncı ya da doyma sıcaklığı değeri için doymuş sıvı entalpisini (hf), buharlaşma entalpisini (hfg), doymuş buhar entalpisini (hg) ve doymuş buhar özgül hacmini (vg), istekte verilen doyma tablosu üzerinde doğrusal aradeğerlemeyle bulur ve dört sabit adlı yeni sütun olarak tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: iki nokta arasında doğrusal aradeğerleme, genel matematik tanımı (y = y₀ + (x − x₀)·(y₁ − y₀)/(x₁ − x₀)); buharlaşma entalpisinin tanımı hfg = hg − hf, genel termodinamik tanımı. Buhar verisi beceride yoktur: IAPWS-IF97 denklemleri uygulanmadı, hiçbir buhar tablosu değeri gömülmedi, kopyalanmadı ve bellekten yazılmadı (hardness-convert'teki "istekte verilen tablo" yaklaşımı). Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız istekte verilen tablo ve doğrusal aradeğerleme kadar doğrudur. Buhar özellikleri basınç ve sıcaklıkla doğrusal değişmez; tablo aralıkları seyrekse aradeğerleme hatası büyür. Beceri tablonun hangi kaynaktan geldiğini, biriminin (bar/kPa/MPa, mutlak/gösterge, °C/K, kJ/kg, m³/kg) ne olduğunu ve doğruluğunu denetlemez ve bilemez; sonuç birimleri tablonun birimleridir. Çıkış bir ölçüm değil, verilen tablodan okunmuş bir tahmindir.

Zincirdeki yeri (uygulama 015-08): `csv-table-read` → `steam-properties` → `table-xlsx-write`. Doyma tablosu kullanıcının kendi tablosudur ve istekte ayrı alan olarak gelir.

Girdi: `{"table": ortak tablo, "key_column": ad, "steam_table": ortak tablo, "steam_columns": {"key": ad, "hf": ad, "hg": ad, "vg": ad} | {"key": ad, "hf": ad, "hfg": ad, "vg": ad}, "enthalpy_decimals": 0–8 tam sayı, "volume_decimals": 0–8 tam sayı}`; altı alanın hepsi zorunludur, başka alan yok. `steam_columns` nesnesinde tam olarak dört alan bulunur: `key`, `hf`, `vg` ve `hg` ile `hfg`'den tam olarak biri (ikisi birden, hiçbiri ya da başka alan geçersiz). Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: doyma tablosundan anahtar değere göre aradeğerleme. Kızgın buhar, ıslak buhar kuruluk derecesi (x), entropi, iç enerji, sıvı özgül hacmi (vf), ters arama (hg'den basınç bulma), birim dönüşümü, dış değerleme (extrapolation) ve gömülü tablo KAPSAM DIŞIDIR.
- Anahtarın basınç mı sıcaklık mı olduğu beceri için önemsizdir: tablonun `steam_columns.key` sütunu hangisiyse girdi `key_column` değerleri onunla aynı nicelik ve birimde olmalıdır (denetlenmez).

## Girdi değerleri ve hedefler

- `key_column`: girdi tablosunda (`table`) vardır. Hücreleri ondalık metindir; boş hücre (`""`) ve yalnız boşluklu hücre geçersizdir (eksik değer önce `table-filter-rows` ile ayıklanır). İşaret sınırı yoktur.
- `steam_columns` değerleri boş olmayan JSON metinleridir, birbirinden farklıdır ve hepsi `steam_table` içinde birebir adla bulunur. Bunlar **kullanılan sütunlardır**. `steam_table`'ın diğer sütunları (ör. vf, sf, açıklama) denetlenmez, boş ya da sayısal olmayan hücre taşıyabilir ve hiçbir yere taşınmaz.
- `enthalpy_decimals` ve `volume_decimals`: JSON tam sayısı, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `null`, `9`, `-1` geçersiz).
- `steam_columns`, `steam_table`, `enthalpy_decimals` ve `volume_decimals` girdi tablosu satırsız olsa da eksiksiz doğrulanır.

## Doyma tablosu (`steam_table`)

- Biçim ortak tablodur; bir satır, aynı doyma durumuna ait değerlerdir.
- En az 2 satır zorunludur; satırsız ya da tek satırlı doyma tablosu geçersizdir.
- Anahtar sütunu (`steam_columns.key`): her hücre ondalık metindir (boş hücre geçersiz). Değerler satır sırasıyla sayısal değerce **kesin artandır**: ardışık her satırda sonraki değer öncekinden büyüktür. Sayısal değerce eşit iki değer (`2` ile `2.0`) yinelenen anahtardır, azalan ya da karışık sıra da geçersizdir. Tablo sıralanmaz.
- Özellik sütunları (`hf`, `hg` ya da `hfg`, `vg` için eşlenen sütunlar): her hücre ondalık metindir; boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre geçersizdir. `vg` hücreleri > 0 olmalıdır. Entalpi hücrelerinde işaret ve büyüklük denetimi yoktur (hg ≥ hf gibi fiziksel tutarlılık tablonun işidir). Özellik sütunlarında tekdüzelik aranmaz (hg doyma eğrisi boyunca önce artıp sonra azalabilir).

## Hesap

Girdi tablosunun her satırında x = `key_column` hücresinin sayısal değeri; anahtar değerleri satır sırasıyla k₀ < k₁ < … < kₙ₋₁; bir özellik sütununun değerleri y₀, …, yₙ₋₁. Verilen üç özellik sütununun (`hf`, `vg` ve `hg` ya da `hfg`) her biri için:

1. **Tablo dışı:** x < k₀ ya da x > kₙ₋₁ ise o satırın dört çıkış hücresi de boş metindir (`""`). Dış değerleme yapılmaz; tablo dışı değer geçersizlik değildir. Sınır değerler (x = k₀, x = kₙ₋₁) tablo içidir.
2. **Tam eşleşme:** x bir kᵢ'ye sayısal değerce eşitse (`5.0` = `5`) değer yᵢ'dir.
3. **Aradeğerleme:** değilse x tek bir ardışık (kᵢ, kᵢ₊₁) çiftinin kesin arasındadır ve değer y = yᵢ + (x − kᵢ)·(yᵢ₊₁ − yᵢ)/(kᵢ₊₁ − kᵢ)'dir.

Türetilen dördüncü özellik, aradeğerlenmiş kesin değerlerden kesin hesaplanır: `hg` verilmişse hfg = hg − hf; `hfg` verilmişse hg = hf + hfg. (Doğrusal aradeğerleme toplama ve çıkarmayla değiştirilebilir olduğundan bu, türetilen sütunu tabloda önce hesaplayıp sonra aradeğerlemekle aynı kesin değeri verir.) Türetilen değer yuvarlanmış değerlerden hesaplanmaz; bu yüzden yazılı `hg` − `hf` yuvarlama nedeniyle yazılı `hfg`'den son basamakta sapabilir.

- Hesap kesindir (Fraction ya da yeterli duyarlıkta Decimal; kayan nokta yok); ara yuvarlama yoktur.
- Yazım: `hf`, `hfg`, `hg` kendi kesin değerlerinden `enthalpy_decimals`, `vg` `volume_decimals` kesir basamağına ayrı ayrı, tek adımda `half_up` ile (tam yarıda sıfırdan uzağa: `500.25`→`500.3`, `-1.25`→`-1.3`) yuvarlanır ve her zaman tam o kadar kesir basamağıyla yazılır (0 ise nokta yazılmaz). Tam eşleşmede de değer aynı biçimde yeniden yazılır (`400`→`400.0`). Üs gösterimi yoktur; negatif sıfır yazılmaz.
- Yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi geçersizdir.
- Satırlar bağımsızdır: aynı değer birden çok satırda gelirse her biri ayrı ve aynı biçimde hesaplanır; girdi tablosunda anahtar ya da yinelenme denetimi yoktur.

## Çıkış

- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından sırasıyla dört sabit adlı sütun: `hf`, `hfg`, `hg`, `vg`. Satır sayısı ve sırası girdiyle aynıdır.
- Bu dört addan biri girdi tablosunda (`table`) zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `HF` farklı bir addır ve sorun değildir). `steam_table` sütun adlarının bu adlarla aynı olması sorun değildir.
- Bir satırın dört çıkış hücresi ya hepsi yukarıdaki biçimde yazılmış ondalık metindir ya da hepsi boş metindir (`""`, tablo dışı). Boş hücreli satırlar sonraki adımda `table-filter-rows` ile ayıklanabilir; bu beceri süzme yapmaz.
- Satırsız girdi tablosu: yalnız dört sütun adı eklenir, `rows` boş kalır (doyma tablosu ve diğer alanlar yine eksiksiz doğrulanır).

## Ortak kurallar

- Ortak tablo (`table` ve `steam_table`): `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`P` ile `p` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). `+5`, `.5`, `5.`, `5,5`, `5e0`, `" 5"` geçersizdir.
- Adı geçmeyen sütunlar denetlenmez: girdi tablosunda `key_column` dışındaki, doyma tablosunda kullanılan sütunlar dışındaki sütunların hücreleri (boş metin dahil) denetlenmez.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre (adı geçen ya da kullanılan sütunlarda) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki doyma tabloları **uydurma sayılardır**, yalnız hesap kuralını göstermek içindir; gerçek buhar tablosu değeri değildir.

Örnek 1 (basınç anahtarlı, `hg` verilmiş, denetlenmeyen ek sütun, tablo dışı, tam yarı; `enthalpy_decimals` 1, `volume_decimals` 3):

Girdi:
`{"table":{"columns":["hat","p"],"rows":[["H1","1"],["H2","1.5"],["H3","4"],["H4","0.5"],["H5","5.0"],["H6","6"],["H7","2.005"]]},"key_column":"p","steam_table":{"columns":["P_bar","hf","hg","vg","not"],"rows":[["1","400","2600","1.6","a"],["2","500","2700","0.9",""],["5","650","2750","0.4","x"]]},"steam_columns":{"key":"P_bar","hf":"hf","hg":"hg","vg":"vg"},"enthalpy_decimals":1,"volume_decimals":3}`

Hesap (anahtar 1 < 2 < 5; `not` sütunu kullanılmaz, denetlenmez):
- H1: tam eşleşme 1 → hf 400, hg 2600, hfg 2200, vg 1.6 → `400.0`, `2200.0`, `2600.0`, `1.600`.
- H2: 1 < 1.5 < 2 → hf = 400 + 0.5·100/1 = 450; hg = 2600 + 0.5·100 = 2650; hfg = 2200; vg = 1.6 + 0.5·(−0.7) = 1.25 → `450.0`, `2200.0`, `2650.0`, `1.250`.
- H3: 2 < 4 < 5 → hf = 500 + 2·150/3 = 600; hg = 2700 + 2·50/3 = 2733.333… → `2733.3`; hfg = 2733.333… − 600 = 2133.333… → `2133.3`; vg = 0.9 + 2·(−0.5)/3 = 0.566666… → `0.567`.
- H4: 0.5 < 1 (tablo dışı) → `""`, `""`, `""`, `""`.
- H5: `5.0` = 5 tam eşleşme (son satır) → `650.0`, `2100.0`, `2750.0`, `0.400`.
- H6: 6 > 5 (tablo dışı) → dört boş hücre.
- H7: 2 < 2.005 < 5 → hf = 500 + 0.005·150/3 = 500.25 → `500.3` (tam yarı); hg = 2700 + 0.005·50/3 = 2700.083333… → `2700.1`; hfg = 2700.083333… − 500.25 = 2199.833333… → `2199.8`; vg = 0.9 − 0.005·0.5/3 = 0.899166… → `0.899`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["hat","p","hf","hfg","hg","vg"],"rows":[["H1","1","400.0","2200.0","2600.0","1.600"],["H2","1.5","450.0","2200.0","2650.0","1.250"],["H3","4","600.0","2133.3","2733.3","0.567"],["H4","0.5","","","",""],["H5","5.0","650.0","2100.0","2750.0","0.400"],["H6","6","","","",""],["H7","2.005","500.3","2199.8","2700.1","0.899"]]}}}`, çıkış 0.

Örnek 2 (sıcaklık anahtarlı, `hfg` verilmiş ve hg türetilmiş; `enthalpy_decimals` 0, `volume_decimals` 4):

Girdi:
`{"table":{"columns":["T"],"rows":[["100"],["101"],["99.99"],["135"],["120.0"],["150.5"],["141"]]},"key_column":"T","steam_table":{"columns":["T_C","h_f","h_fg","v_g"],"rows":[["100","420","2250","1.7"],["120","500","2200","0.9"],["150","630","2110","0.4"]]},"steam_columns":{"key":"T_C","hf":"h_f","hfg":"h_fg","vg":"v_g"},"enthalpy_decimals":0,"volume_decimals":4}`

Hesap:
- 100: tam eşleşme (ilk satır, alt sınır tablo içidir) → hf 420, hfg 2250, hg = 2670, vg 1.7 → `420`, `2250`, `2670`, `1.7000`.
- 101: hf = 420 + 1·80/20 = 424; hfg = 2250 + 1·(−50)/20 = 2247.5 → `2248` (tam yarı); hg = 424 + 2247.5 = 2671.5 → `2672` (tam yarı); vg = 1.7 − 0.8/20 = 1.66 → `1.6600`.
- 99.99: tablo dışı → dört boş hücre.
- 135: 120 < 135 < 150 → hf = 500 + 15·130/30 = 565; hfg = 2200 − 15·90/30 = 2155; hg = 2720; vg = 0.9 − 15·0.5/30 = 0.65 → `565`, `2155`, `2720`, `0.6500`.
- 120.0: tam eşleşme → `500`, `2200`, `2700`, `0.9000`.
- 150.5: tablo dışı → dört boş hücre.
- 141: hf = 500 + 21·130/30 = 591; hfg = 2200 − 21·3 = 2137; hg = 2728; vg = 0.9 − 21·0.5/30 = 0.55 → `591`, `2137`, `2728`, `0.5500`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["T","hf","hfg","hg","vg"],"rows":[["100","420","2250","2670","1.7000"],["101","424","2248","2672","1.6600"],["99.99","","","",""],["135","565","2155","2720","0.6500"],["120.0","500","2200","2700","0.9000"],["150.5","","","",""],["141","591","2137","2728","0.5500"]]}}}`, çıkış 0.

Örnek 3 (satırsız girdi tablosu): Örnek 2'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["T","hf","hfg","hg","vg"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- `P_bar` sütunu `1`, `2`, `2.0` (yinelenen anahtar) ya da `1`, `5`, `2` (kesin artan değil) ya da `5`, `2`, `1` (azalan).
- Doyma tablosunda yalnız bir satır; bir `hg` hücresi `""` ya da `" 2700"`; bir `vg` hücresi `0` ya da `-0.9`.
- `steam_columns` içinde hem `hg` hem `hfg`; ya da ikisi de yok; ya da `"vg":"hf"` (iki alan aynı sütun); ya da `"hg":"HG"` (doyma tablosunda yok).
- Girdi tablosunda bir `p` hücresi `""` ya da `"1,5"`; girdi tablosunda `vg` adlı sütun var; `"key_column":"P"` (tabloda yok).
- `"enthalpy_decimals":9`; `"volume_decimals":"3"`; fazladan `"units":"bar"` alanı.
