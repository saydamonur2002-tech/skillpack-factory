# hardness-convert 0.1.0 sözleşmesi

Görev: her satırda bir sütundaki sertlik değerini bir ölçekten (HB, HRC, HV) istenen diğer ölçeklere, istekte verilen dönüşüm tablosu üzerinde doğrusal aradeğerlemeyle çevirir ve her hedef ölçeği bir yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: iki nokta arasında doğrusal aradeğerleme, genel matematik tanımı (y = y₀ + (x − x₀)·(y₁ − y₀)/(x₁ − x₀)). Dönüşüm verisi beceride yoktur: ASTM E140, ISO 18265 ve benzeri dönüşüm tabloları telifli standartlardır; hiçbir tablo değeri gömülmedi, kopyalanmadı ve bellekten yazılmadı. Kod alınmamıştır; yalnız tanım ve formül.

**Doğruluk sınırı:** sonuç yalnız istekte verilen tablo kadar doğrudur. Sertlik ölçekleri arasındaki dönüşüm malzemeye ve ısıl işlem durumuna bağlı, deneysel ve yaklaşıktır; beceri tablonun hangi malzemeye ait olduğunu, doğruluğunu ya da kaynağını denetlemez ve bunu bilemez. Çıkış bir ölçüm değil, verilen tablodan okunmuş bir tahmindir.

Zincirdeki yeri (uygulama 012-09): `csv-table-read` → `hardness-convert` → `table-xlsx-write`. Dönüşüm tablosu kullanıcının kendi tablosudur ve istekte ayrı alan olarak gelir.

Girdi: `{"table": ortak tablo, "value_column": ad, "from_scale": ölçek, "targets": [{"scale": ölçek, "column": ad}, ...], "conversion_table": ortak tablo, "decimals": 0–8 tam sayı}`; altı alanın hepsi zorunlu, başka alan yok. `targets` öğelerinde tam olarak `scale` ve `column` alanları bulunur, başka alan yok.

## Ölçekler ve hedefler

- Ölçek kodları tam olarak `HB`, `HRC`, `HV` metinleridir (birebir, harf duyarlı, kırpma yok; `hb`, `Hb`, `HBW`, `HRB`, `HV10`, `HRC ` geçersiz). Kodun anlamı (ör. HB'nin bilye türü, HV'nin yükü) verilen tablonun anlamıdır; beceri ayırt etmez.
- `targets` 1 ya da 2 öğelidir. Öğelerin `scale` değerleri birbirinden farklıdır ve hiçbiri `from_scale`'e eşit değildir. `column` değerleri boş olmayan JSON metinleridir, birbirinden farklıdır ve girdi tablosunda (`table`) bulunmaz. Yalnız boşluktan oluşan `column` (`" "`) geçerli bir addır.
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`1.0`, `"1"`, `true`, `9`, `-1` geçersiz).
- `from_scale`, `targets`, `decimals` ve `conversion_table` satır olmasa da (girdi tablosu satırsız olsa da) eksiksiz doğrulanır.

## Dönüşüm tablosu (`conversion_table`)

- Biçim ortak tablodur: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan ve birbirinden farklı metinler; her satır başlık genişliğinde; her hücre JSON metni. Bir satır, aynı malzemeye ait eşleşen değerlerdir (ör. aynı satırda HB, HRC, HV).
- Sütun adları ölçek kodlarıdır: `from_scale` adlı sütun ve her hedef `scale` adlı sütun tabloda birebir adla bulunur (harf duyarlı; `hrc` adlı sütun `HRC` yerine geçmez). Bunlar **kullanılan sütunlardır**. Diğer sütunlar (ör. `HRB`, `cekme_MPa`, açıklama) denetlenmez, boş ya da sayı olmayan hücre taşıyabilir ve hiçbir yere taşınmaz.
- En az 2 satır zorunludur. Satırsız ya da tek satırlı dönüşüm tablosu geçersizdir.
- Kaynak sütunu (`from_scale` adlı sütun): her hücre ondalık metindir; boş hücre (`""`) geçersizdir. Değerler satır sırasıyla **kesin tekdüzedir**: ya bütünüyle kesin artan ya da bütünüyle kesin azalan. Yön ilk iki satırdan belirlenir; ardışık her iki satırın farkı sıfırdan farklı ve aynı işaretlidir. Sayısal değerce eşit iki değer (`250` ile `250.0`) yinelenen anahtardır ve geçersizdir. Tablo sıralanmaz; satır sırası olduğu gibi kullanılır.
- Hedef sütunları (her hedef `scale` adlı sütun): her hücre ya boş metindir (`""`, o satırda bu ölçeğin değeri yok demektir) ya da ondalık metindir. Yalnız boşluklu (`" "`) ya da başı/sonu boşluklu hücre geçersizdir. Boş olmayan hücreler satır sırasıyla kaynak sütunuyla **aynı yönde tekdüzedir**, eşitliğe izin verilir: kaynak artanken azalmayan, kaynak azalanken artmayan. Boş hücreler bu denetimde atlanır. Bir hedef sütunun bütün hücreleri boş olabilir.
- İşaret sınırı yoktur: tablo ve değer hücreleri desene uyan her ondalık metni alabilir (ölçeğin fiziksel aralığı tablonun işidir).

## Hesap

Girdi tablosunun her satırında x = `value_column` hücresinin sayısal değeri; kaynak sütun değerleri satır sırasıyla x₀, x₁, …, xₙ₋₁; bir hedef sütunun değerleri y₀, …, yₙ₋₁ (boş olabilir). Her hedef için ayrı ayrı:

1. **Tablo dışı:** x, kaynak sütunun en küçük değerinden küçük ya da en büyük değerinden büyükse hedef hücre boş metindir (`""`). Dış değerleme (extrapolation) yapılmaz; tablo dışı değer geçersizlik değildir.
2. **Tam eşleşme:** x bir xᵢ'ye sayısal değerce eşitse (`250.0` = `250`) sonuç yᵢ'dir; yᵢ boşsa hedef hücre `""`dır (komşu satırlardan aradeğerleme yapılmaz).
3. **Aradeğerleme:** değilse x, ardışık tek bir (xᵢ, xᵢ₊₁) çiftinin kesin arasındadır. yᵢ ve yᵢ₊₁'nin ikisi de doluysa sonuç y = yᵢ + (x − xᵢ)·(yᵢ₊₁ − yᵢ)/(xᵢ₊₁ − xᵢ); biri boşsa hedef hücre `""`dır (boşluğun üzerinden atlanmaz). Formül artan ve azalan tabloda aynıdır.

- Hesap kesindir (Fraction ya da yeterli duyarlıkta Decimal; kayan nokta yok); ara yuvarlama yoktur. Kesin sonuç tek bir kez `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `24.25`→`24.3`, `-1.25`→`-1.3`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `289`→`289.0` `decimals` 1 ile). Tam eşleşmede de yᵢ aynı biçimde yeniden yazılır (`262`→`262.0`). Sonuç sıfırsa `-0` yazılmaz (`0`, `0.0` …).
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Satırlar bağımsızdır: aynı değer birden çok satırda gelirse her biri ayrı ve aynı biçimde çevrilir; girdi tablosunda anahtar ya da yinelenme denetimi yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `targets` sırasıyla her hedefin `column` adlı sütunu. Satır sayısı ve sırası girdiyle aynıdır.
- Hedef hücre ya yukarıdaki biçimde yazılmış ondalık metindir ya da boş metindir (`""`: tablo dışı ya da tabloda değer yok). Boş hücreli satırlar sonraki adımda `table-filter-rows` ile ayıklanabilir; bu beceri süzme yapmaz.
- Satırsız girdi tablosu: yalnız hedef sütun adları eklenir, `rows` boş kalır (dönüşüm tablosu ve diğer alanlar yine eksiksiz doğrulanır).

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). `+250`, `.5`, `250.`, `250,5`, `2.5e2`, `" 250"` geçersizdir.
- `value_column` hücreleri ondalık metindir; boş hücre (`""`) ya da yalnız boşluklu hücre geçersizdir (boş bırakılmış ölçüm desteklenmez; önce `table-filter-rows` ile ayıklanır).
- Ortak tablo (`table`): `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. `value_column` tabloda vardır. Aynı kurallar `conversion_table` için de geçerlidir.
- Adı geçmeyen sütunlar denetlenmez: girdi tablosunda `value_column` dışındaki sütunların, dönüşüm tablosunda kullanılan sütunlar dışındaki sütunların hücreleri (boş metin dahil) denetlenmez.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre (adı geçen ya da kullanılan sütunlarda) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örneklerdeki dönüşüm tabloları **uydurma sayılardır**, yalnız hesap kuralını göstermek içindir; gerçek bir malzemenin dönüşüm değeri değildir.

Örnek 1 (artan tablo, iki hedef, boş tablo hücresi, tablo dışı, tam yarı; `decimals` 1):

Girdi:
`{"table":{"columns":["parca","hb"],"rows":[["P1","250"],["P2","275"],["P3","220"],["P4","310"],["P5","200"],["P6","251.5625"]]},"value_column":"hb","from_scale":"HB","targets":[{"scale":"HV","column":"hv"},{"scale":"HRC","column":"hrc"}],"conversion_table":{"columns":["HB","HRC","HV"],"rows":[["200","","210"],["250","24","262"],["300","32","316"]]},"decimals":1}`

Hesap:
- P1: x = 250 tam eşleşme (satır 2) → HV 262 → `262.0`; HRC 24 → `24.0`.
- P2: 250 < 275 < 300 → HV = 262 + 25·54/50 = 289 → `289.0`; HRC = 24 + 25·8/50 = 28 → `28.0`.
- P3: 200 < 220 < 250 → HV = 210 + 20·52/50 = 230.8 → `230.8`; HRC: satır 1 hücresi boş → `""`.
- P4: 310 > 300 (tablo dışı) → `""`, `""`.
- P5: x = 200 tam eşleşme (satır 1) → HV `210.0`; HRC hücresi boş → `""`.
- P6: 250 < 251.5625 < 300 → HV = 262 + 1.5625·54/50 = 263.6875 → `263.7`; HRC = 24 + 1.5625·8/50 = 24.25 → `24.3` (tam yarı, sıfırdan uzağa).

Çıktı:
`{"ok":true,"result":{"table":{"columns":["parca","hb","hv","hrc"],"rows":[["P1","250","262.0","24.0"],["P2","275","289.0","28.0"],["P3","220","230.8",""],["P4","310","",""],["P5","200","210.0",""],["P6","251.5625","263.7","24.3"]]}}}`, çıkış 0.

Örnek 2 (azalan tablo, denetlenmeyen ek sütun, tek hedef; `decimals` 0):

Girdi:
`{"table":{"columns":["id","hrc"],"rows":[["A","35"],["B","20"],["C","40.0"],["D","19.9"],["E","25"],["F","32.5"]]},"value_column":"hrc","from_scale":"HRC","targets":[{"scale":"HB","column":"hb_tahmin"}],"conversion_table":{"columns":["HRC","HB","HV","not"],"rows":[["40","370","390","x"],["30","285","300",""],["20","225","235","?"]]},"decimals":0}`

Hesap (kaynak 40, 30, 20 kesin azalan; HB 370, 285, 225 aynı yönde; `HV` ve `not` sütunları kullanılmaz, denetlenmez):
- A: 40 > 35 > 30 → 370 + (35 − 40)·(285 − 370)/(30 − 40) = 370 − 42.5 = 327.5 → `328` (tam yarı).
- B: tam eşleşme 20 → `225`.
- C: `40.0` = 40 tam eşleşme → `370`.
- D: 19.9 < 20 (tablo dışı) → `""`.
- E: 30 > 25 > 20 → 285 + (25 − 30)·(225 − 285)/(20 − 30) = 285 − 30 = 255 → `255`.
- F: 40 > 32.5 > 30 → 370 + (−7.5)·(−85)/(−10) = 370 − 63.75 = 306.25 → `306`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["id","hrc","hb_tahmin"],"rows":[["A","35","328"],["B","20","225"],["C","40.0","370"],["D","19.9",""],["E","25","255"],["F","32.5","306"]]}}}`, çıkış 0.

Örnek 3 (satırsız girdi tablosu): Örnek 2'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["id","hrc","hb_tahmin"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Dönüşüm tablosunun HB sütunu `200`, `250`, `250.0` (yinelenen anahtar) ya da `200`, `300`, `250` (tekdüze değil).
- HV sütunu `210`, `262`, `250` (kaynakla aynı yönde değil).
- Dönüşüm tablosunda yalnız bir satır; ya da `HRC` sütunu yok; ya da HRC hücresi `" "`.
- `"from_scale":"hb"`; `targets` içinde `{"scale":"HB","column":"x"}` (kaynakla aynı ölçek); iki hedefin `column` değeri aynı; hedef `column` `"parca"` (girdi tablosunda var).
- Girdi tablosunda bir `hb` hücresi `""` ya da `"250,0"`; `"decimals":9`.
