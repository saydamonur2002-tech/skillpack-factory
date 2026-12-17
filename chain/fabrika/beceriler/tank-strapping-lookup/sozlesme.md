# tank-strapping-lookup 0.1.0 sözleşmesi

Görev: her satırda ölçülen seviyeyi, istekte verilen kalibrasyon cetvelinde (seviye → hacim) parçalı doğrusal aradeğerlemeyle hacme çevirir ve sonucu tek yeni sütun olarak en sona ekler. Kaynak: iki noktadan geçen doğrunun denklemiyle parçalı doğrusal aradeğerleme (genel matematik tanımı, kamu malı bilgi). Tank kalibrasyon yöntemlerini anlatan standartlar (ör. API MPMS Bölüm 2) telifli olabilir; onlardan tablo, sabit ya da metin alınmaz. Tank cetvelleri tanka özgüdür ve kullanıcı tarafından verilir; beceri hiçbir gerçek tankın cetvelini taşımaz, bu sözleşmedeki cetveller uydurmadır.

Girdi: `{"table": ortak tablo, "level_column": ad, "calibration": [[ondalık metin, ondalık metin], ...], "output_column": ad, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur, başka alan yok.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`, başka alan yok. `columns` en az bir öğe; her ad boş olmayan JSON dizgisi ve adlar birbirinden farklı. `rows` boş olabilir; her satır başlık genişliğinde bir dizi, her hücre JSON dizgisi.
- Ad eşleşmesi birebir dizgi eşitliğidir: harf duyarlı (`Seviye` ≠ `seviye`), kırpma ya da Unicode normalleştirme yok. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve yalnız aynı dizgiyle eşleşir; boş ad `""` her yerde geçersizdir.
- `level_column` tabloda bulunur. `output_column` boş olmayan dizgidir ve tabloda yoktur.
- Seviye hücresi (yalnız `level_column`): ondalık metin, ≥ 0. Boş hücre, boşluklu hücre, `+5`, `1e3`, virgül ayraç geçersizdir. Birim (mm ya da cm) cetvelin seviye birimiyle aynı olmalıdır; beceri birimi bilmez ve denetlemez.
- `calibration` (cetvel): 2–2000 öğeli JSON dizisi; her öğe tam iki JSON dizgisinden oluşan dizi `[seviye, hacim]`, ikisi de ondalık metin. Seviyeler ≥ 0 ve sayısal değerce kesin artan (`"10"` ile `"10.0"` eşittir, ikisi birlikte geçersiz — yinelenen seviye geçersizdir). Hacimler ≥ 0 ve sayısal değerce azalmayan (eşit ardışık hacim kabul, azalma geçersiz). İlk seviye 0 olmak zorunda değildir. Hacim birimi (genellikle litre) çıktının birimidir. Cetvel satır olmasa da doğrulanır. Not: 2000 nokta, 65.536 baytlık girdi sınırına ancak kısa değerlerle sığar; sınırı aşan istek `INPUT_TOO_LARGE` olur (standart §5.2).
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.
- Adı geçmeyen sütunlar denetlenmez: içerikleri boş, boşluklu ya da sayı dışı olabilir ve birebir kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar kabul, `-0` sıfırdır).

Hesap (her satır, cetvel noktaları (L1, V1) … (Ln, Vn)):

- Seviye L bir cetvel seviyesine sayısal değerce eşitse (`1000.0` = `1000`) o noktanın hacmi alınır.
- Li < L < Li+1 ise V = Vi + (L − Li) · (Vi+1 − Vi) / (Li+1 − Li). Hesap kesin kesirle (Fraction) yapılır; ara yuvarlama yoktur.
- L < L1 ya da L > Ln ise (cetvel aralığı dışı) dışdeğerleme yapılmaz; bütün girdi geçersizdir. L1 ve Ln sınırları dahildir.
- Sonuç yalnız son adımda `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `2986.25` → `2986.3`, `6264.5` → `6265`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Nokta eşitliğinde de cetvel hacmi aynı biçimde yuvarlanıp yazılır (`"1234.567"`, `decimals` 2 → `1234.57`; `"0"`, `decimals` 1 → `0.0`). Sonuç negatif olamaz; `-0` yazılmaz.
- Cetvel hacimleri 32 tam basamağı aşamadığı ve sonuç iki komşu hacim arasında kaldığı için yuvarlanmış sonucun tam kısmı en çok 32 basamaktır; yuvarlama sonucu 32 basamağı aşarsa (ör. hacim `99999999999999999999999999999999.99`, `decimals` 0) bütün girdi geçersizdir.

Çıkış: başarı satırı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Sütunlar: girdi sütunları aynı sırayla, sonra `output_column`. Satırlar girdi sırasıyla; girdi hücreleri hiç değiştirilmeden kopyalanır (`0350` olduğu gibi kalır), her satırın sonuna hacim metni eklenir. Satırsız tablo: yalnız sütun adı eklenir, `rows` `[]`.

Kapsam dışı (beceri yapmaz): sıcaklık düzeltmesi (bkz. ayrı beceri petroleum-volume-correction), tank eğimi (trim/list) düzeltmesi, su dibi (serbest su) düşümü, birim dönüşümü (mm ↔ cm, litre ↔ m³), cetvel üretimi ya da tank geometrisinden hacim hesabı, eğri (spline) aradeğerleme, dışdeğerleme.

Örnek 1 (elle hesap; uydurma dik silindir benzeri cetvel, seviye mm, hacim litre, `decimals` 1):

Cetvel A: `[["0","0"],["100","150"],["1000","2400"],["2000","4900"]]` (dipteki bombe bölümü 0–100 mm, üstü sabit kesit).

Girdi:
```json
{"table":{"columns":["olcum","seviye_mm"],"rows":[["1","0"],["2","50"],["3","1000.0"],["4","333"],["5","1234.5"],["6","2000"]]},"level_column":"seviye_mm","calibration":[["0","0"],["100","150"],["1000","2400"],["2000","4900"]],"output_column":"litre","decimals":1}
```
Hesap: `0` ilk nokta → 0 → `0.0`. `50`: 0 + 50 · 150 / 100 = 75 → `75.0`. `1000.0` noktaya eşit → `2400.0`. `333`: 150 + 233 · 2250 / 900 = 150 + 582.5 = 732.5 → `732.5`. `1234.5`: 2400 + 234.5 · 2500 / 1000 = 2400 + 586.25 = 2986.25 (tam yarı) → `2986.3`. `2000` son nokta → `4900.0`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["olcum","seviye_mm","litre"],"rows":[["1","0","0.0"],["2","50","75.0"],["3","1000.0","2400.0"],["4","333","732.5"],["5","1234.5","2986.3"],["6","2000","4900.0"]]}}}
```

Örnek 2 (elle hesap; uydurma yatay silindir benzeri cetvel, seviye cm, ilk seviye 0 değil, `decimals` 0):

Cetvel B: `[["5","40"],["20","310"],["50","1250"],["100","3140"],["150","5030"],["180","5970"],["200","6280"]]` (altta ve üstte dar, ortada geniş kesit; 5 cm altı ölçülemeyen bölge).

Girdi:
```json
{"table":{"columns":["tank","seviye","not"],"rows":[["B1","12.3",""],["B1","35","x"],["B2","100"," "],["B2","199","-"],["B3","5","ilk"],["B3","200","son"]]},"level_column":"seviye","calibration":[["5","40"],["20","310"],["50","1250"],["100","3140"],["150","5030"],["180","5970"],["200","6280"]],"output_column":"hacim_l","decimals":0}
```
Hesap: `12.3`: 40 + 7.3 · 270 / 15 = 40 + 131.4 = 171.4 → `171`. `35`: 310 + 15 · 940 / 30 = 310 + 470 = 780 → `780`. `100` noktaya eşit → `3140`. `199`: 5970 + 19 · 310 / 20 = 5970 + 294.5 = 6264.5 (tam yarı) → `6265`. `5` ilk nokta → `40`. `200` son nokta → `6280`. `not` sütunundaki boş ve boşluklu hücreler denetlenmez, aynen kalır.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["tank","seviye","not","hacim_l"],"rows":[["B1","12.3","","171"],["B1","35","x","780"],["B2","100"," ","3140"],["B2","199","-","6265"],["B3","5","ilk","40"],["B3","200","son","6280"]]}}}
```

Örnek 3 (satırsız tablo): `{"table":{"columns":["seviye"],"rows":[]},"level_column":"seviye","calibration":[["0","0"],["10","5"]],"output_column":"hacim","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["seviye","hacim"],"rows":[]}}}`.

Geçersiz örnekler (hepsi INVALID_INPUT): Cetvel B ile seviye `"4.9"` (ilk seviyenin altı) ya da `"200.01"` (son seviyenin üstü); seviye `"-1"` ya da `""`; cetvelde tek nokta; 2001 nokta; `[["0","0"],["10","5"],["10.0","6"]]` (yinelenen seviye); `[["0","0"],["10","5"],["8","6"]]` (azalan seviye); `[["0","10"],["10","5"]]` (azalan hacim); `[["-1","0"],["10","5"]]` (negatif seviye); `[["0","-1"],["10","5"]]` (negatif hacim); öğe `["0","0","0"]`, `["0"]` ya da `[0,0]` (sayı); `output_column` tabloda var ya da `""`; `decimals` 9 ya da `"2"`; bilinmeyen alan; eksik alan.

Ortak kurallar:

- Belirlenimli: kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kurala uymayan tek bir hücre, cetvel öğesi ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Yinelenen JSON anahtarı ve bozuk JSON standart §5.2 gereği `INVALID_JSON` olur (bu becerinin kuralı değildir); yinelenen sütun adı ve yinelenen cetvel seviyesi INVALID_INPUT'tur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
