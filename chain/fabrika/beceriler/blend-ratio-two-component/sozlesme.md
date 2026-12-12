# blend-ratio-two-component 0.1.0 sözleşmesi

Görev: her satırda iki bileşenin özellik değerinden ve hedef özellikten, doğrusal karışım kuralıyla hedefi veren A ve B bileşeni oranlarını hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: doğrusal karışım kuralı (ağırlıklı aritmetik ortalama) P = x·P_A + (1 − x)·P_B ve onun x için çözümü olan alligation / Pearson karesi yöntemi; kamuya açık matematiksel tanım, belirli bir standarttan tablo ya da kod alınmamıştır.

Girdi: `{"table": ortak tablo, "property_a": {"column": ad} | {"constant": ondalık metin}, "property_b": {"column": ad} | {"constant": ondalık metin}, "target": {"column": ad} | {"constant": ondalık metin}, "fraction_a_column": ad, "fraction_b_column": ad, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunlu, başka alan yok; üç kaynak nesnesinde tam olarak bir alan. Sütun olarak verilen adlar (`column` biçimindekiler) birbirinden farklıdır. `fraction_a_column` ile `fraction_b_column` birbirinden farklıdır ve ikisi de girdi tablosunda yoktur.

## Anlam ve kapsam

- Bir satır = bir harmanlama problemi. P_A: A bileşeninin özelliği, P_B: B bileşeninin özelliği, T: hedef özellik; üçü aynı birimdedir, beceri birim dönüştürmez.
- Oran, özelliğin doğrusal karıştığı temeldeki kesirdir (kütlece karışan özellikte kütle kesri, hacimce karışanda hacim kesri, molce karışanda mol kesri). Beceri özelliğin gerçekten doğrusal karışıp karışmadığını bilmez ve denetlemez (ör. oktan sayısı, viskozite, parlama noktası doğrusal karışmaz; sonuç o durumda yalnız birinci yaklaşımdır).
- Kapsam dışı: üç ve daha çok bileşen, doğrusal olmayan karışım kuralları (ör. viskozite karışım indeksi), oranın miktara çevrilmesi (sonraki adım `table-column-multiply`), yuvarlanmış oranla elde edilen özelliğin yeniden hesabı.

## Girdi değerleri

- P_A, P_B, T ondalık metindir; negatif değerler geçerlidir (ör. sıcaklık).
- Her satırda P_A ≠ P_B (sayısal değerce; `10` ile `10.0` eşittir → geçersiz).
- Her satırda min(P_A, P_B) ≤ T ≤ max(P_A, P_B); dışındaysa iki bileşenle hedefe ulaşılamaz ve girdi geçersizdir. Sınır dahildir (T = P_A ya da T = P_B geçerlidir).
- `constant` değerleri JSON metni olmalıdır (`{"constant": 5}` geçersiz) ve satır olmasa da desene uymalıdır. `property_a` ve `property_b` ikisi de sabitse P_A ≠ P_B satır olmasa da denetlenir; üçü de sabitse aralık koşulu da satır olmasa da denetlenir.
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

## Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok)

- x_A = (T − P_B) / (P_A − P_B). Koşullar gereği 0 ≤ x_A ≤ 1.
- `fraction_a` = x_A'nın `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `0.125`→`0.13`) yuvarlanmışı.
- `fraction_b` = 1 − `fraction_a` (yuvarlanmış değerden kesin çıkarma; ikinci bir yuvarlama yoktur). Böylece iki sütun her satırda tam 1'e toplanır. Not: tam yarı durumunda `fraction_b`, x_B'nin kendi başına `half_up` yuvarlanmışından farklı olabilir (x_B = 0.875, `decimals` 2 → `fraction_b` `0.87`); bu bilinçli kuraldır.
- Yazım: iki değer de her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1/9`, `decimals` 4 → `0.1111`; `1`, `decimals` 2 → `1.00`). `-0` yazılmaz (`0.00`). Değerler [0, 1] aralığında olduğundan 32 tam basamak sınırına ulaşılamaz.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `fraction_a_column`, ardından `fraction_b_column`. Satır sayısı ve sırası değişmez. Satırlar bağımsızdır; birleştirme yok.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır.

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir (çıkış sütun adları dahil). Adı geçen girdi sütunları tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sayısal sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e2` desene uymaz ve geçersizdir.
- Adı geçmeyen sütunların hücreleri (ör. ürün adı) denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre ya da koşulu sağlamayan tek bir satır bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (bileşen özellikleri sabit, hedef sütundan; kütlece kükürt %):

Girdi: `{"table":{"columns":["parti","hedef_s"],"rows":[["P-1","0.1"],["P-2","0.05"],["P-3","0.5"],["P-4","0.275"]]},"property_a":{"constant":"0.5"},"property_b":{"constant":"0.05"},"target":{"column":"hedef_s"},"fraction_a_column":"x_a","fraction_b_column":"x_b","decimals":4}`

Hesap: P_A − P_B = 0.45. P-1: 0.05 / 0.45 = 1/9 = 0.1111… → `0.1111`, 1 − 0.1111 = `0.8889`. P-2: 0 / 0.45 = 0 → `0.0000`, `1.0000` (alt sınır). P-3: 0.45 / 0.45 = 1 → `1.0000`, `0.0000` (üst sınır). P-4: 0.225 / 0.45 = 0.5 → `0.5000`, `0.5000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","hedef_s","x_a","x_b"],"rows":[["P-1","0.1","0.1111","0.8889"],["P-2","0.05","0.0000","1.0000"],["P-3","0.5","1.0000","0.0000"],["P-4","0.275","0.5000","0.5000"]]}}}`

Örnek 2 (hepsi sütundan; tam yarı, negatif değer, P_A < P_B):

Girdi: `{"table":{"columns":["no","pa","pb","pt"],"rows":[["1","10","2","3"],["2","-20","5","0"],["3","2","10","3"]]},"property_a":{"column":"pa"},"property_b":{"column":"pb"},"target":{"column":"pt"},"fraction_a_column":"oran_a","fraction_b_column":"oran_b","decimals":2}`

Hesap: 1: (3 − 2)/(10 − 2) = 1/8 = 0.125 → `0.13` (tam yarı, sıfırdan uzağa), 1 − 0.13 = `0.87`. 2: (0 − 5)/(−20 − 5) = −5/−25 = 0.2 → `0.20`, `0.80`. 3: (3 − 10)/(2 − 10) = −7/−8 = 0.875 → `0.88`, `0.12`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["no","pa","pb","pt","oran_a","oran_b"],"rows":[["1","10","2","3","0.13","0.87"],["2","-20","5","0","0.20","0.80"],["3","2","10","3","0.88","0.12"]]}}}`

Örnek 3 (geçersiz): Örnek 2'de bir satırda `pa` `"10"` ve `pb` `"10.0"` (P_A = P_B), ya da 1. satırda `pt` `"11"` (aralık dışı), ya da `"decimals":9`, ya da `fraction_a_column` `"pa"` (tabloda var) ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
