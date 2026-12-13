# water-balance-nrw 0.1.0 sözleşmesi

Görev: her satırda sisteme giren su, faturalı yetkili tüketim, faturasız yetkili tüketim ve görünür kayıp hacimlerinden IWA su dengesinin dört bileşenini (gelir getirmeyen su, gelir getirmeyen su yüzdesi, su kaybı, fiziki kayıp) hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: IWA standart su dengesi terimleri (Lambert ve Hirner 2000, "Losses from Water Supply Systems: Standard Terminology and Recommended Performance Measures"; yalnız terim tanımları kullanılır) ve aynı dengenin kamu malı anlatımı ABD EPA, "Water Audits and Water Loss Control for Public Water Systems" (EPA 816-F-13-002, 2013). Hiçbir tablo, örnek ya da kod kopyalanmaz; yalnız aşağıdaki tanımlar uygulanır.

Girdi: `{"table": ortak tablo, "system_input_column": ad, "billed_authorized_column": ad, "unbilled_authorized_column": ad, "apparent_losses_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunlu, başka alan yok; dört sütun adı birbirinden farklıdır.

- Bir satır = bir dengeleme birimi (ör. bölge × dönem). Satırlar birbirinden bağımsız hesaplanır; anahtar kavramı yoktur: aynı bölge ve dönemi taşıyan iki satır birleştirilmez, toplanmaz, ayrı ayrı yazılır. Gruplama gerekiyorsa zincirde önce `table-group-sum` kullanılır.
- Sütun anlamları (hepsi aynı birimde hacim; m³ beklenir, birim dönüşümü yoktur, sonuç girdinin birimindedir):
  - `system_input_column` (G): sisteme giren su hacmi.
  - `billed_authorized_column` (F): faturalı yetkili tüketim (faturalı sayaçlı ve sayaçsız tüketimin toplamı; beceri bu ayrımı yapmaz).
  - `unbilled_authorized_column` (U): faturasız yetkili tüketim.
  - `apparent_losses_column` (A): görünür (ticari) kayıp, yani sayaç hataları ile kaçak kullanım tahmininin toplamı; tahmin becerinin dışında yapılır, beceri verilen değeri kullanır.
- Hesap (her satırda, kesin kesirle; Fraction ya da 100 basamaklı Decimal bağlamı, kayan nokta yok):
  - `nrw` = G − F (gelir getirmeyen su).
  - `nrw_percent` = (G − F) / G × 100.
  - `water_losses` = G − (F + U) (su kaybı).
  - `real_losses` = (G − (F + U)) − A (fiziki kayıp).
- Geçerlilik: dört hücrenin her biri ondalık metin ve sayısal değerce ≥ 0. Ayrıca her satırda `real_losses` ≥ 0 olmalıdır, yani G ≥ F + U + A. Bu koşul `water_losses` ≥ 0 ve `nrw` ≥ 0 sonucunu da içerir; `real_losses` = 0 geçerlidir.
- Karar (fiziki kayıp eksi): eksi çıkan fiziki kayıp yazılmaz; tek bir satırda bile görülürse bütün girdi INVALID_INPUT olur. Gerekçe: su dengesinin bütün bileşenleri hacimdir ve eksi olamaz; eksi değer giren hacmin, tüketimlerin ya da görünür kayıp tahmininin tutarsız olduğunu gösterir. Bu değeri sütuna yazmak, zincirdeki toplama ve eşik adımlarında tutarsızlığı sessizce gerçek kayıpmış gibi taşırdı. Kullanıcı veriyi düzeltmeli ya da satırı zincirde önce ayıklamalıdır.
- Karar (giren 0): G = 0 geçerlidir; bu durumda yukarıdaki koşul gereği F = U = A = 0'dır. `nrw`, `water_losses` ve `real_losses` sıfır olarak yazılır; `nrw_percent` tanımsızdır ve hücresine boş metin `""` yazılır. Bütün girdi geçersiz sayılmaz (tek bir boş dönem tüm tabloyu düşürmesin diye). Boş hücre yalnız bu durumda yazılır.
- Yuvarlama: dört çıktının her biri kendi kesin değerinden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `500.25`, `decimals` 1 → `500.3`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Bir çıktı, başka bir çıktının yuvarlanmış değerinden hesaplanmaz; bu yüzden yazılan `real_losses`, yazılan `water_losses` eksi A'ya eşit olmayabilir (örnek 2). Negatif sıfır yazılmaz.
- `decimals` JSON tam sayısıdır ve 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz); satır olmasa da doğrulanır.
- Çıkış: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`. Girdi tablosunun bütün sütunları ve hücreleri aynı sırayla, değiştirilmeden yazılır; sonuna sırasıyla `nrw`, `nrw_percent`, `water_losses`, `real_losses` eklenir. Satır sırası girdi sırasıdır; satır eklenmez, silinmez.
- Bu dört sabit addan herhangi biri girdi tablosunda bir sütun adı olarak varsa girdi geçersizdir (üzerine yazılmaz).
- Satırsız tablo (`rows` `[]`): dört sütun adı eklenir, sonuç satırsızdır; adı geçen sütunların varlığı, ad çakışması ve `decimals` yine denetlenir.
- Sınır: sonuç değerleri G'yi aşamaz (`nrw_percent` 100'ü aşamaz), ama yuvarlama tam basamak sayısını artırabilir (ör. `99999999999999999999999999999999.5`, `decimals` 0 → 33 tam basamak). Yazılacak bir değer ondalık metin desenine (en çok 32 tam basamak) sığmazsa bütün girdi INVALID_INPUT olur.
- Hücreler: dört girdi sütunundaki her hücre ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` ile birebir eşleşmelidir (nokta ayraç; kırpma yok). Boş hücre `""`, yalnız boşluk, baştaki ya da sondaki boşluk, `+5`, `1,5`, `1e3`, `.5`, `5.` geçersizdir. `-0` ve `-0.0` sıfırdır ve geçerlidir; sıfırdan küçük her değer geçersizdir. Eksik veri atlanmaz ya da sıfır sayılmaz.
- Adı geçmeyen sütunlar denetlenmez: içerikleri herhangi bir metin olabilir (boş metin dahil) ve aynen yazılır.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Giren` ≠ `giren`), kırpma ya da Unicode normalleştirmesi yapılmaz. Yalnız boşluktan oluşan bir ad (ör. `" "`) boş değildir, geçerli bir addır ve yalnız aynı dizgiyle eşleşir. İstekteki ad boş dizgi `""` ise girdi geçersizdir.
- Ortak tablo: `columns` en az bir öğe, her biri boş olmayan ve birbirinden farklı metin; her satır başlık genişliğinde ve her hücresi JSON metni. Adı geçen dört sütun tabloda vardır.
- Kurala uymayan tek bir hücre ya da tek bir satır bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 2):

```json
{"table":{"columns":["zone","period","si","ba","ua","al"],
  "rows":[["A","2026-01","1000","700","50","30"],
          ["B","2026-01","3","1","0.5","0.25"],
          ["C","2026-01","0","0","0","-0"]]},
 "system_input_column":"si","billed_authorized_column":"ba",
 "unbilled_authorized_column":"ua","apparent_losses_column":"al","decimals":2}
```

- A: nrw = 1000 − 700 = 300; yüzde = 300/1000 × 100 = 30; su kaybı = 1000 − 750 = 250; fiziki = 250 − 30 = 220.
- B: nrw = 3 − 1 = 2; yüzde = 2/3 × 100 = 66.666… → `66.67`; su kaybı = 3 − 1.5 = 1.5; fiziki = 1.5 − 0.25 = 1.25.
- C: G = 0 → yüzde boş; diğerleri 0 (`-0` sıfırdır, `-0.00` yazılmaz).

```json
{"ok":true,"result":{"table":{"columns":["zone","period","si","ba","ua","al","nrw","nrw_percent","water_losses","real_losses"],
  "rows":[["A","2026-01","1000","700","50","30","300.00","30.00","250.00","220.00"],
          ["B","2026-01","3","1","0.5","0.25","2.00","66.67","1.50","1.25"],
          ["C","2026-01","0","0","0","-0","0.00","","0.00","0.00"]]}}}
```

Örnek 2 (`decimals` 0 ve 1, half_up ve bağımsız yuvarlama):

- `decimals` 0, satır G `8`, F `7.5`, U `0`, A `0.25`: nrw = 0.5 → `1`; yüzde = 0.5/8 × 100 = 6.25 → `6`; su kaybı = 0.5 → `1`; fiziki = 0.25 → `0`. Yazılan fiziki kayıp (`0`), yazılan su kaybı eksi A (1 − 0.25) değildir; her biri kendi kesin değerinden yuvarlanır.
- `decimals` 1, satır G `2400.5`, F `1800`, U `100.25`, A `60`: nrw = 600.5 → `600.5`; yüzde = 600.5/2400.5 × 100 = 25.0156… → `25.0`; su kaybı = 500.25 → `500.3`; fiziki = 440.25 → `440.3`.

Örnek 3 (geçersiz): satır G `100`, F `90`, U `10`, A `5` → su kaybı 0, fiziki kayıp −5 < 0 → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Aynı sonuç: F > G olan satır, boş hücre `""`, `decimals` `9`, tabloda zaten `nrw` adlı sütun bulunması.
