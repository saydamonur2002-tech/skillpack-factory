# linear-regression-baseline 0.1.0 sözleşmesi

Görev: iki sayı sütunu (x bağımsız, y bağımlı) için, isteğe bağlı grup başına, en küçük kareler doğrusunu y = a + b·x ve belirleme katsayısı R²'yi hesaplar ve her satıra tahmin ŷ, kalıntı (y − ŷ), eğim, kesişim ve R² olarak beş sabit adlı yeni sütun ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: sıradan en küçük kareler (ordinary least squares) basit doğrusal regresyon ve R² tanımları; NIST/SEMATECH e-Handbook of Statistical Methods, Bölüm 4 "Process Modeling" (ABD hükümeti, NIST yayını, kamu malı). Bu oturumda ağ olmadığı için alt bölüm numarası doğrulanamadı; bağlayıcı olan bu sözleşmedeki formüllerdir. Enerji referans çizgisi bağlamı (ISO 50001/50006, ASHRAE Guideline 14) telifli belgelerdir; onlardan içerik, tablo ya da ölçüt alınmadı. Kod alınmamıştır; yalnız tanım ve formül.

Zincirdeki yeri (uygulama 015-10, ör. üretim miktarına göre kWh referans doğrusu): `csv-table-read` → `linear-regression-baseline` → `table-xlsx-write`.

Girdi: `{"table": ortak tablo, "x_column": ad, "y_column": ad, "group_column": ad, "decimals": 0–8 tam sayı}`. Zorunlu: `table`, `x_column`, `y_column`, `decimals`. İsteğe bağlı: `group_column` (yoksa bütün tablo tek gruptur). İsteğe bağlı alanın değeri `null` olamaz. Başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: tek bağımsız değişkenli, kesişimli en küçük kareler doğrusu ve onun satır başına tahmin ve kalıntısı. Çok değişkenli regresyon, kesişimsiz (orijinden geçen) doğru, ağırlıklı regresyon, güven/öngörü aralığı, standart hata, CV(RMSE), anlamlılık testi, aykırı değer ayıklama, düzeltilmiş R² ve yeni x değerleri için tahmin KAPSAM DIŞIDIR. Tasarruf hesabı ya da eşik işaretleme zincirde `table-column-subtract`, `table-threshold-flag` gibi becerilerin işidir.
- Birimler girdideki birimlerdir; ŷ, kalıntı ve kesişim y biriminde, eğim y/x biriminde çıkar; R² birimsizdir.

## Girdi değerleri

- Bir satır = bir gözlem (x, y). `x_column` ve `y_column` hücreleri ondalık metindir; negatif ve sıfır geçerlidir. Aynı (x, y) çiftinin birden çok satırda geçmesi olağandır; her satır ayrı gözlemdir (yinelenen anahtar denetimi yapılmaz).
- Grup başına gözlem sayısı n ≥ 2. n = 1 olan tek bir grup bütün girdiyi geçersiz yapar.
- Bir grubun bütün x değerleri sayısal değerce eşitse (`5`, `5.0`, `05` eşittir) eğim tanımsızdır (Sxx = 0): bütün girdi geçersizdir.
- Bir grubun bütün y değerleri sayısal değerce eşitse (Syy = 0) doğru geçerlidir (b = 0, a = ȳ, bütün kalıntılar 0) ama R² tanımsızdır: o grubun satırlarında `r_squared` hücresi boş metindir (`""`). Bu geçersizlik değildir.
- `x_column`, `y_column` ve (verilmişse) `group_column` birbirinden farklıdır ve tabloda vardır (satır olmasa da denetlenir).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.

## Gruplar

- Grup anahtarı `group_column` hücresinin birebir dizgi eşitliğidir (harf duyarlı, kırpmasız: `A`, `a`, `A ` üç ayrı gruptur); boş hücre (`""`) ve yalnız boşluk (`" "`) geçerli ve birbirinden farklı grup adlarıdır. Grup hücresi ondalık metin olmak zorunda değildir ve denetlenmez (yalnız ortak tablo gereği JSON metnidir).
- Aynı anahtarın tabloda dağınık satırlarda geçmesi olağandır; satırlar o grubun doğrusuna katılır. Her satır kendi grubunun doğrusuyla hesaplanır; satırlar yeniden sıralanmaz.

## Hesap (grup başına; tamamı kesin kesir)

Python `fractions.Fraction` ya da eşdeğeri kesin kesir; kayan nokta, karekök ve ara yuvarlama YOKTUR. Grubun gözlemleri (xᵢ, yᵢ), i = 1 … n:

1. x̄ = Σx / n; ȳ = Σy / n.
2. Sxx = Σ(xᵢ − x̄)²; Sxy = Σ(xᵢ − x̄)(yᵢ − ȳ); Syy = Σ(yᵢ − ȳ)².
3. Eğim b = Sxy / Sxx; kesişim a = ȳ − b·x̄.
4. Her satır için ŷᵢ = a + b·xᵢ; kalıntı eᵢ = yᵢ − ŷᵢ.
5. Syy > 0 ise R² = Sxy² / (Sxx·Syy); Syy = 0 ise R² tanımsızdır (boş hücre).

- Kesin kesirle R² = Sxy²/(Sxx·Syy) = 1 − Σeᵢ²/Syy eşitliği tam olarak sağlanır; iki formülden hangisi kullanılırsa kullanılsın sonuç aynıdır. 0 ≤ R² ≤ 1'dir; n = 2 ve iki farklı y'de R² = 1'dir.
- Kalıntı, yuvarlanmamış kesin ŷ'den hesaplanır; yuvarlanmış ŷ'den hesaplanmaz. Bu yüzden yazılı `y_hat` + `residual` yuvarlama nedeniyle yazılı y'den son basamakta sapabilir.
- Yazım: `y_hat`, `residual`, `slope`, `intercept`, `r_squared` kendi kesin kesirlerinden ayrı ayrı, tek adımda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `-0.125`→`-0.13`, `0.125`→`0.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Üs gösterimi yoktur. Negatif sıfır yazılmaz (kesin kalıntı −0.001 ve `decimals` 2 ise `0.00`).
- Yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Girdi sütunları, sırası, hücreleri ve satır sırası aynen korunur. Sona sırasıyla beş sabit adlı sütun eklenir: `y_hat` (ŷ), `residual` (y − ŷ), `slope` (b), `intercept` (a), `r_squared` (R² ya da `""`). `slope`, `intercept` ve `r_squared` aynı grubun bütün satırlarında aynıdır.
- Bu beş addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `Slope` farklı bir addır ve sorun değildir).
- Satırsız tablo: yalnız beş sütun adı eklenir, `rows` boş kalır. n sınırı satırsız tabloda doğmaz; `decimals`, sütun varlığı, ad farklılığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`kWh` ile `kwh` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). x ve y hücrelerinde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+5`, `.5`, `5.`, `5,2`, `1e3`, `NaN` geçersizdir; eksik değer atlanmaz, varsayılan değer yoktur (eksik satırlar önce `table-filter-rows` ile ayıklanır).
- Adı geçmeyen sütunlar denetlenmez; hücreleri (boş ya da sayısal olmayan dahil) aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da tek bir geçersiz grup (n < 2, bütün x'ler eşit) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (grup yok; üretim tonu x, tüketim kWh y; `decimals` 2):

Girdi:
`{"table":{"columns":["ay","ton","kwh"],"rows":[["Oca","10","120"],["Sub","20","150"],["Mar","30","200"],["Nis","40","210"]]},"x_column":"ton","y_column":"kwh","decimals":2}`

Hesap: n = 4; x̄ = 25; ȳ = 170; Sxx = 225 + 25 + 25 + 225 = 500; Sxy = (−15)(−50) + (−5)(−20) + 5·30 + 15·40 = 750 + 100 + 150 + 600 = 1600; Syy = 2500 + 400 + 900 + 1600 = 5400. b = 1600/500 = 3.2 → `3.20`; a = 170 − 3.2·25 = 90 → `90.00`; R² = 1600²/(500·5400) = 128/135 = 0.948148… → `0.95`.
- Oca: ŷ = 90 + 32 = 122 → `122.00`; e = −2 → `-2.00`.
- Sub: ŷ = 154 → `154.00`; e = −4 → `-4.00`.
- Mar: ŷ = 186 → `186.00`; e = 14 → `14.00`.
- Nis: ŷ = 218 → `218.00`; e = −8 → `-8.00`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["ay","ton","kwh","y_hat","residual","slope","intercept","r_squared"],"rows":[["Oca","10","120","122.00","-2.00","3.20","90.00","0.95"],["Sub","20","150","154.00","-4.00","3.20","90.00","0.95"],["Mar","30","200","186.00","14.00","3.20","90.00","0.95"],["Nis","40","210","218.00","-8.00","3.20","90.00","0.95"]]}}}`, çıkış 0.

Örnek 2 (dağınık üç grup; bütün y'leri eşit grup; n = 2; eksi tam yarı; sıfır kalıntı; `decimals` 2):

Girdi:
`{"table":{"columns":["tesis","x","y"],"rows":[["A","1","2"],["B","5","40"],["C","0","1"],["A","2","3"],["B","7.5","40"],["A","3","5"],["C","8","0"],["B","10","40.0"]]},"x_column":"x","y_column":"y","group_column":"tesis","decimals":2}`

Hesap:
- A (1,2), (2,3), (3,5): x̄ = 2; ȳ = 10/3; Sxx = 2; Sxy = (−1)(−4/3) + 0 + 1·(5/3) = 3; Syy = 16/9 + 1/9 + 25/9 = 14/3. b = 3/2 → `1.50`; a = 10/3 − 3 = 1/3 → `0.33`; R² = 9/(2·14/3) = 27/28 = 0.964285… → `0.96`. ŷ: 11/6 = 1.8333… → `1.83`, e = 1/6 → `0.17`; ŷ = 10/3 → `3.33`, e = −1/3 → `-0.33`; ŷ = 29/6 = 4.8333… → `4.83`, e = 1/6 → `0.17`.
- B (5,40), (7.5,40), (10,40.0): bütün y'ler eşit, Syy = 0. x̄ = 7.5; Sxx = 12.5; Sxy = 0; b = 0 → `0.00`; a = 40 → `40.00`; ŷ = 40 → `40.00`; e = 0 → `0.00`; R² tanımsız → `""`.
- C (0,1), (8,0): x̄ = 4; ȳ = 0.5; Sxx = 32; Sxy = (−4)(0.5) + 4(−0.5) = −4; Syy = 0.5. b = −1/8 = −0.125 → `-0.13` (tam yarı, sıfırdan uzağa); a = 0.5 + 0.125·4 = 1 → `1.00`; R² = 16/(32·0.5) = 1 → `1.00`. ŷ(0) = 1 → `1.00`, e = 0 → `0.00`; ŷ(8) = 0 → `0.00`, e = 0 → `0.00`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["tesis","x","y","y_hat","residual","slope","intercept","r_squared"],"rows":[["A","1","2","1.83","0.17","1.50","0.33","0.96"],["B","5","40","40.00","0.00","0.00","40.00",""],["C","0","1","1.00","0.00","-0.13","1.00","1.00"],["A","2","3","3.33","-0.33","1.50","0.33","0.96"],["B","7.5","40","40.00","0.00","0.00","40.00",""],["A","3","5","4.83","0.17","1.50","0.33","0.96"],["C","8","0","0.00","0.00","-0.13","1.00","1.00"],["B","10","40.0","40.00","0.00","0.00","40.00",""]]}}}`, çıkış 0.

Örnek 3 (satırsız tablo): Örnek 2'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["tesis","x","y","y_hat","residual","slope","intercept","r_squared"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 2'den tek değişiklikle:
- C grubunun yalnız bir satırı kalırsa (n = 1); `group_column` verilmeden tablo tek satırlıysa.
- C grubunun x'leri `4` ve `4.0` (bütün x'ler eşit).
- Bir `x` hücresi `""` ya da `"1,5"`; bir `y` hücresi `" 2"`.
- `"group_column":"x"` (x_column ile aynı); `"x_column":"X"` (tabloda yok); `"group_column":null`.
- Tabloda `slope` adlı sütun var; `"decimals":2.0`; fazladan `"intercept_zero":true` alanı.
