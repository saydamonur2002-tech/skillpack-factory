# cif-value-calc 0.1.0 sözleşmesi

Görev: her satırda FOB bedeli, navlun ve sigortayı toplayarak CIF kıymetini hesaplar ve sigorta ile CIF'i iki yeni sütun olarak en sona ekler. Kaynak: CIF tipi kıymetin genel tanımı (malın yükleme yerindeki FOB bedeline varış yerine kadarki navlun ve sigortanın eklenmesi); kamu malı karşılığı ABD Census Bureau dış ticaret istatistiklerindeki "CIF value" tanımı (gümrük kıymeti + ithalat masrafları: navlun ve sigorta), kamuya açık karşılığı BM "International Merchandise Trade Statistics: Concepts and Definitions 2010" CIF tipi değerleme tanımı. Tanım kendi sözlerimizle yazılmıştır; hiçbir mevzuat, tarife ya da ticari yazılım metni veya tablosu alınmamıştır.

Girdi: `{"table": ortak tablo, "id_column": ad, "fob_column": ad, "freight_column": ad, "insurance_column": ad, "insurance_rate": ondalık metin, "insurance_out_column": ad, "cif_column": ad, "decimals": 0–8 tam sayı}`; `insurance_column` ile `insurance_rate` alanlarından tam olarak biri bulunur (ikisi birden ya da hiçbiri geçersiz; alanın `null` değerle yazılması da geçersizdir), diğer bütün alanlar zorunludur; başka alan yok.

Kapsam ve sınır:

- Beceri yalnız bu toplama adımını yapar. Gümrük kıymeti tespiti, kıymet unsurlarının belirlenmesi ya da uygunluğu, vergi veya hukuki görüş vermez.
- Bütün tutarların aynı para biriminde olduğu varsayılır; döviz çevrimi yoktur (zincirde ayrı adımdır). Ek maliyetler (yükleme, boşaltma, liman, komisyon, lisans bedeli vb.), indirimler ve gümrük kıymeti düzeltmeleri kapsam dışıdır; satırda bu tür sütunlar olsa da kullanılmaz.
- Sigorta oranla verilirse sigorta = oran × (FOB + navlun) yöntemi uygulanır. Bu bir yöntem seçimidir; CIF'in %110'u üzerinden sigorta, CIF'e göre geri çözülen sigorta gibi başka uygulamalar kapsam dışıdır.

Sütun ve alan kuralları:

- Bir satır = bir kalem ya da bir beyan. Satır sayısı ve sırası değişmez; girdi sütunları ve hücreleri aynen korunur; `insurance_out_column` sonra `cif_column` bu sırayla en sona eklenir.
- Ortak tablo kuralı: sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne hücre geçersizdir; bu tür kuralı bütün sütunlara uygulanır).
- İstekteki bütün sütun adı alanları JSON metnidir; boş ya da yalnız boşluk karakterlerinden oluşan ad (Python `str.isspace()` anlamında, ör. `" "`) geçersizdir. Adlar birebir, harf duyarlı karşılaştırılır, kırpılmaz (`FOB` ile `fob` farklı sütundur; `"fob "` tablodaki `fob` sütununu göstermez).
- `id_column`, `fob_column`, `freight_column` ve (verilmişse) `insurance_column` tabloda vardır ve birbirinden farklıdır. `insurance_out_column` ve `cif_column` tabloda yoktur ve birbirinden farklıdır.
- Kimlik hücresi boş olmayan ve yalnız boşluk karakterlerinden oluşmayan metindir; içeriği başka biçimde denetlenmez. Kimlikler tabloda benzersizdir (birebir dizgi eşitliği, harf duyarlı, kırpma yok: `K1` ile `k1` ve `K1 ` farklı kimliktir); yinelenen kimlik bütün girdiyi geçersiz yapar.
- FOB, navlun ve (sütundan veriliyorsa) sigorta hücreleri ondalık metindir ve ≥ 0'dır. Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç, binlik ayracı yok, baş/son boşluk yok; boş hücre `""` ondalık değildir). `-0` sıfırdır ve kabul edilir.
- `insurance_rate` ondalık metindir (aynı desen; JSON sayısı geçersiz) ve 0 ≤ oran ≤ 1'dir; iki uç dahil. `"0.002"` binde 2 demektir; yüzde değil kesir olarak verilir.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz) ve 0–8 arasıdır.
- `decimals` ve `insurance_rate` satır olmasa da doğrulanır. Satırsız tablo: iki sütun adı eklenir, `rows` boş kalır.
- Adı geçmeyen sütunlar denetlenmez (hücre metin olduğu sürece içeriği ne olursa olsun korunur).
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.

Hesap (her satır için):

- Oranla: sigorta_kesin = oran × (FOB + navlun). Sütundan: sigorta_kesin = sigorta hücresinin değeri.
- cif_kesin = FOB + navlun + sigorta_kesin.
- Hesap kesindir: Python `fractions.Fraction` ya da `tablo.py`'deki 100 basamaklı Decimal bağlamı (yalnız toplama ve çarpma olduğundan iki yol aynı kesin değeri verir). Kayan nokta kullanılmaz.
- Yazım: `insurance_out_column` = sigorta_kesin, `cif_column` = cif_kesin; ikisi de ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `3.125`→`3.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). CIF, yuvarlanmış sigortadan değil kesin sigortadan bulunur; bu yüzden yuvarlanmış sigorta + FOB + navlun ile yazılan CIF farklı olabilir (Örnek 3). Sigorta sütundan verildiğinde de yeni sütuna yuvarlanmış değer yazılır (`12.345`, `decimals` 2 → `12.35`).
- Negatif sıfır yazılmaz (`-0` girdileri `0.00` verir).
- Yazılan (yuvarlanmış) değerlerden biri 32 tam basamağı aşarsa (ör. üç tutarın toplamı 10^32'ye ulaşırsa) bütün girdi INVALID_INPUT olur.

Çıkış: `{"ok":true,"result":{"table":{"columns":[girdi sütunları..., insurance_out_column, cif_column],"rows":[...]}}}`; satırlar girdi sırasıyla.

Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (oranla, `decimals` 2):

Girdi: `{"table":{"columns":["kalem","fob","navlun","not"],"rows":[["K1","10000","1250.50","a"],["K2","1500","62.50",""]]},"id_column":"kalem","fob_column":"fob","freight_column":"navlun","insurance_rate":"0.002","insurance_out_column":"sigorta","cif_column":"cif","decimals":2}`

- K1: FOB + navlun = 10000 + 1250.50 = 11250.50; sigorta = 0.002 × 11250.50 = 22.501 → `22.50`; CIF = 11250.50 + 22.501 = 11273.001 → `11273.00`.
- K2: FOB + navlun = 1562.50; sigorta = 0.002 × 1562.50 = 3.125 → `3.13` (tam yarı, half_up yukarı); CIF = 1562.50 + 3.125 = 1565.625 → `1565.63`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kalem","fob","navlun","not","sigorta","cif"],"rows":[["K1","10000","1250.50","a","22.50","11273.00"],["K2","1500","62.50","","3.13","1565.63"]]}}}`

Örnek 2 (sigorta sütundan, `decimals` 2):

Girdi: `{"table":{"columns":["beyan","fob","navlun","sig"],"rows":[["B1","8000","400","12.345"],["B2","0","-0","0"]]},"id_column":"beyan","fob_column":"fob","freight_column":"navlun","insurance_column":"sig","insurance_out_column":"sigorta","cif_column":"cif","decimals":2}`

- B1: sigorta 12.345 → `12.35`; CIF = 8000 + 400 + 12.345 = 8412.345 → `8412.35`.
- B2: sigorta 0 → `0.00`; CIF = 0 + 0 + 0 → `0.00` (`-0` sıfırdır, `-0.00` yazılmaz).

Çıktı: `{"ok":true,"result":{"table":{"columns":["beyan","fob","navlun","sig","sigorta","cif"],"rows":[["B1","8000","400","12.345","12.35","8412.35"],["B2","0","-0","0","0.00","0.00"]]}}}`

Örnek 3 (ayrı yuvarlama farkı, `decimals` 0):

Girdi: `{"table":{"columns":["kalem","fob","navlun"],"rows":[["K7","12000.40","850.30"]]},"id_column":"kalem","fob_column":"fob","freight_column":"navlun","insurance_rate":"0.003","insurance_out_column":"sigorta","cif_column":"cif","decimals":0}`

- FOB + navlun = 12850.70; sigorta_kesin = 0.003 × 12850.70 = 38.5521 → `39`; cif_kesin = 12850.70 + 38.5521 = 12889.2521 → `12889`.
- Yuvarlanmış sigorta ile toplam 39 + 12000.40 + 850.30 = 12889.70 olurdu (yuvarlanınca 12890); beceri bunu değil kesin değerden `12889` yazar.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kalem","fob","navlun","sigorta","cif"],"rows":[["K7","12000.40","850.30","39","12889"]]}}}`

Örnek 4 (satırsız tablo):

Girdi: `{"table":{"columns":["kalem","fob","navlun"],"rows":[]},"id_column":"kalem","fob_column":"fob","freight_column":"navlun","insurance_rate":"0","insurance_out_column":"sigorta","cif_column":"cif","decimals":2}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["kalem","fob","navlun","sigorta","cif"],"rows":[]}}}`

Geçersiz örnekler (hepsi INVALID_INPUT, çıkış 2): hem `insurance_column` hem `insurance_rate` verilmiş; ikisi de yok; `insurance_rate` `"1.5"`, `"-0.1"`, `".002"` ya da JSON sayısı `0.002`; FOB hücresi `"-1"`, `""`, `" 100"`, `"1,5"` ya da `"1e3"`; iki satırda aynı kimlik `K1`; kimlik hücresi `""` ya da `"  "`; `cif_column` tabloda zaten var; `insurance_out_column` ile `cif_column` aynı; `fob_column` ile `freight_column` aynı; tabloda olmayan `fob_column`; `decimals` 9, `-1` ya da `2.0`; fazladan alan (ör. `"currency"`); sütun adı alanı `" "`; satırın bir hücresi JSON sayısı (adı geçmeyen sütunda bile).
