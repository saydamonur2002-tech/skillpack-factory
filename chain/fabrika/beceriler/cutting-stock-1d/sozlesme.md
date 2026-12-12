# cutting-stock-1d 0.1.0 sözleşmesi

Görev: parça adı, boyu ve adedi verilen kesim listesini, tek bir standart stok boyundan ve testere payından (kerf), First-Fit Decreasing (FFD) sezgisel kuralıyla çubuklara yerleştirir ve her çubuğun kesim listesini ve firesini ortak tablo olarak verir. Kaynak: tek boyutlu kesim stoku problemi tanımı (Gilmore ve Gomory, 1961) ve kutu yerleştirme (bin packing) problemindeki "first fit decreasing" algoritma tanımı (NIST Dictionary of Algorithms and Data Structures, "first fit decreasing" ve "bin packing problem" maddeleri; ABD hükümeti eseri, kamu malı). Kod alınmamıştır; yalnız algoritma tanımı. Hesap özgündür.

**Sonuç optimum değildir.** Beceri en az çubuk sayısını ya da en az fireyi aramaz; yalnız aşağıda tanımlanan FFD adımlarını uygular. Aynı liste için daha az çubuk kullanan yerleşimler olabilir (Örnek 2). İyileştirme, yeniden deneme, kolon üretimi ya da tamsayılı programlama yoktur.

Girdi: `{"table": ortak tablo, "name_column": ad, "length_column": ad, "quantity_column": ad, "stock_length": ondalık metin, "kerf": ondalık metin}`; altı alanın hepsi zorunlu, başka alan yok; üç sütun adı birbirinden farklıdır.

Kapsam: tek stok boyu, sınırsız stok çubuğu, düz (dik) kesim. Birden çok stok boyu, eldeki artık (kalan) çubuklar, uç kırpma (trim) payı, açılı/gönye kesim payı, yerleşimin malzeme/renk gruplaması ve toplamlar kapsam dışıdır (toplam fire table-filter-rows + table-group-sum'ın işidir).

## Girdi değerleri ve birimler

- Bir satır = bir parça türü. Birim girdideki birimdir (uygulamada mm); boylar, `stock_length` ve `kerf` aynı birimde verilir; dönüşüm yoktur.
- Parça adı (`name_column` hücresi): boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz; kırpma yapılmaz, karşılaştırma birebir dizgi eşitliğidir ve harf duyarlıdır (`A`, `a`, ` A` üç ayrı ad). Aynı ad iki satırda geçerse girdi geçersizdir (birleştirme yapılmaz). Ad çıkışa birebir yazılır.
- Parça boyu (`length_column`): ondalık metin, > 0 ve ≤ `stock_length` (boyu stoka eşit parça geçerlidir; stoktan uzun parça geçersizdir; adedi 0 olan satırda da bu kural uygulanır).
- Adet (`quantity_column`): ondalık metin, tam sayı değerli (`2.0` = 2, `2.5` geçersiz), ≥ 0. Adedi 0 olan satır geçerlidir ve çıkışa hiç girmez.
- Toplam adet (bütün satırların adet toplamı) ≤ 1000; aşarsa girdi geçersizdir.
- `stock_length`: ondalık metin, > 0. `kerf`: ondalık metin, ≥ 0 (`0` kayıpsız kesim). İkisi de JSON metni olmalıdır (`"stock_length": 6000` geçersiz) ve satır olmasa da doğrulanır. `kerf` ≥ `stock_length` geçerlidir (o zaman her çubuğa tek parça düşer).
- `-0` sıfırdır: `kerf` için geçerli (0), `stock_length` ve boy için geçersizdir.

## Algoritma (FFD, kesin)

1. **Parça dizisi.** Her satır, adedi kadar ayrı parçaya açılır. Parçalar boya göre sayısal değerce azalan sıralanır; eşit boylarda (`1200` = `1200.0`) tablodaki satır sırası korunur (kararlı sıralama; önce gelen satırın parçaları önce); aynı satırın kopyaları ardışıktır.
2. **Yerleşim.** Çubuklar açılış sırasıyla 1'den numaralanır; başta çubuk yoktur. Dizideki her parça sırayla ele alınır ve numarası en küçük olan, parçanın sığdığı ilk açık çubuğa (first fit) eklenir; hiçbir açık çubuğa sığmıyorsa yeni çubuk açılır ve parça oraya konur. Bir çubuğa yerleşmiş parça bir daha taşınmaz.
3. **Kerf kuralı.** Kerf yalnız aynı çubukta ardışık iki parça arasında düşülür: k parçalı bir çubuğun kullanılan boyu Σ boy + (k − 1) × kerf'tir. İlk parçadan önce kerf düşülmez (çubuk ucu kesimsiz kabul edilir); son parçadan sonra kerf düşülmez (son kesimin kaybı fireden karşılanır ve fireye dahildir). Dolayısıyla boş çubuğa parça boyu ≤ stok ise sığar; k ≥ 1 parçalı çubuğa yeni parça, kullanılan boy + kerf + parça boyu ≤ `stock_length` ise sığar (eşitlik sığar).
4. **Fire.** Bir çubuğun firesi = `stock_length` − Σ boy − (k − 1) × kerf (≥ 0). Her çubuk için Σ kesilen boy + fire + (k − 1) × kerf = `stock_length` özdeşliği sağlanır.
- Bütün karşılaştırma ve çıkarmalar kesindir (Decimal ya da Fraction; kayan nokta yok). Yuvarlama yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış yeni tablodur, sütunları sabit adlı ve bu sırada: `bar`, `seq`, `type`, `piece`, `length`. Girdi tablosunun sütun adları çıkış adlarıyla çakışabilir (sorun değildir); girdi sütunları ve adı geçmeyen sütunlar çıkışa taşınmaz.
- Her çubuk için önce parça satırları, sonra tek bir fire satırı:
  - Parça satırı: `bar` çubuk numarası; `seq` çubuk içi yerleşme sırası (1'den); `type` `cut`; `piece` parça adı (birebir); `length` parça boyu.
  - Fire satırı: `bar` çubuk numarası; `seq` = k + 1; `type` `waste`; `piece` `""` (boş metin); `length` fire. Fire 0 olsa da satır yazılır (`0`).
- Satır sırası: `bar` artan, çubuk içinde `seq` artan (fire satırı çubuğun son satırı).
- `bar` ve `seq` ondalıksız tam sayı metnidir (`1`, `12`; nokta, işaret, baştaki sıfır yok). `length` kesin değerin üssüz düz ondalık en kısa biçimidir (`1E+3` gibi üslü yazım yok): sondaki kesir sıfırları ve boş kalan nokta atılır (`1200.0` → `1200`, `1234.50` → `1234.5`), baştaki gereksiz sıfırlar yazılmaz (`0700` → `700`, `0.5` → `0.5`); negatif sıfır yazılmaz (fire 0 ise `0`). Parça boyu da bu biçimle yeniden yazılır (girdi hücresi birebir kopyalanmaz).
- Satırsız tablo ya da bütün adetler 0: beş sütunlu, satırsız sonuç `{"columns":["bar","seq","type","piece","length"],"rows":[]}`; `stock_length`, `kerf` ve adı geçen sütunların varlığı yine denetlenir.
- Sonuçlar `stock_length`'i aşmadığından 32 tam basamak sınırı aşılamaz.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boy ve adet sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 1200"`), `+1200`, `.5`, `1200.`, `1200,5`, `1e3` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Boy` ile `boy` farklıdır); yalnız boşluktan oluşan sütun adı (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir).
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı ve yinelenen parça adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik, sabit sıralama ve eşitlik bozma; rastgelelik yok; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (stok 6000, kerf 5; ilk sığan çubuğa geri dönüş):

Girdi: `{"table":{"columns":["ad","boy","adet"],"rows":[["A","2500","2"],["B","1800","3"],["C","1200","2"],["D","700","1"]]},"name_column":"ad","length_column":"boy","quantity_column":"adet","stock_length":"6000","kerf":"5"}`

Hesap: dizi A2500, A2500, B1800, B1800, B1800, C1200, C1200, D700.
- A: çubuk 1 açılır (kullanılan 2500). A: 2500 + 5 + 2500 = 5005 ≤ 6000 → çubuk 1 (5005).
- B: çubuk 1'de 5005 + 5 + 1800 = 6810 > 6000 → çubuk 2 açılır (1800). B: çubuk 1 sığmaz; çubuk 2'de 1800 + 1805 = 3605 → çubuk 2. B: çubuk 1 sığmaz; çubuk 2'de 3605 + 1805 = 5410 → çubuk 2.
- C: çubuk 1'de 5005 + 1205 = 6210, çubuk 2'de 5410 + 1205 = 6615 sığmaz → çubuk 3 açılır (1200). C: çubuk 1, 2 sığmaz; çubuk 3'te 1200 + 1205 = 2405 → çubuk 3.
- D: çubuk 1'de 5005 + 705 = 5710 ≤ 6000 → çubuk 1.
- Fire: çubuk 1: 6000 − 5700 − 2 × 5 = 290; çubuk 2: 6000 − 5400 − 2 × 5 = 590; çubuk 3: 6000 − 2400 − 1 × 5 = 3595.

Çıktı: `{"ok":true,"result":{"table":{"columns":["bar","seq","type","piece","length"],"rows":[["1","1","cut","A","2500"],["1","2","cut","A","2500"],["1","3","cut","D","700"],["1","4","waste","","290"],["2","1","cut","B","1800"],["2","2","cut","B","1800"],["2","3","cut","B","1800"],["2","4","waste","","590"],["3","1","cut","C","1200"],["3","2","cut","C","1200"],["3","3","waste","","3595"]]}}}`

Örnek 2 (stok 10, kerf 0; eşit boyda satır sırası, `4.0` biçimi, optimum olmayan sonuç):

Girdi: `{"table":{"columns":["ad","boy","adet"],"rows":[["K","2","2"],["X","4","1"],["Y","4.0","1"],["L","5","1"],["M","3","1"]]},"name_column":"ad","length_column":"boy","quantity_column":"adet","stock_length":"10","kerf":"0"}`

Hesap: dizi L5, X4, Y4.0 (X ile eşit; X tabloda önce), M3, K2, K2. L → çubuk 1 (5); X: 5 + 4 = 9 → çubuk 1; Y: çubuk 1'de 13 > 10 → çubuk 2 (4); M: çubuk 1'de 12, sığmaz; çubuk 2'de 7 → çubuk 2; K: çubuk 1'de 11 sığmaz; çubuk 2'de 9 → çubuk 2; K: çubuk 1'de 11, çubuk 2'de 11 sığmaz → çubuk 3 (2). Fire: 1, 1, 8. FFD 3 çubuk kullanır; oysa {5, 3, 2} ve {4, 4, 2} ile 2 çubuk yeterdir: sonuç optimum değildir ve beceri bunu aramaz.

Çıktı: `{"ok":true,"result":{"table":{"columns":["bar","seq","type","piece","length"],"rows":[["1","1","cut","L","5"],["1","2","cut","X","4"],["1","3","waste","","1"],["2","1","cut","Y","4"],["2","2","cut","M","3"],["2","3","cut","K","2"],["2","4","waste","","1"],["3","1","cut","K","2"],["3","2","waste","","8"]]}}}`

Örnek 3 (stok 3000, kerf 4; eşitlikte sığma, stok boyunda parça, adedi 0 satır):

Girdi: `{"table":{"columns":["ad","boy","adet"],"rows":[["P","1498","2"],["Q","3000","1"],["R","100","0"]]},"name_column":"ad","length_column":"boy","quantity_column":"adet","stock_length":"3000","kerf":"4"}`

Hesap: dizi Q3000, P1498, P1498 (R'nin adedi 0). Q → çubuk 1 (3000). P: çubuk 1'de 3000 + 4 + 1498 > 3000 → çubuk 2 (1498). P: çubuk 1 sığmaz; çubuk 2'de 1498 + 4 + 1498 = 3000 ≤ 3000 → çubuk 2. Fire: çubuk 1: 0; çubuk 2: 3000 − 2996 − 4 = 0.

Çıktı: `{"ok":true,"result":{"table":{"columns":["bar","seq","type","piece","length"],"rows":[["1","1","cut","Q","3000"],["1","2","waste","","0"],["2","1","cut","P","1498"],["2","2","cut","P","1498"],["2","3","waste","","0"]]}}}`

Örnek 4 (geçersiz): Örnek 1'de `boy` hücresi `"6001"` (stoktan uzun) ya da `""` ise; `adet` hücresi `"1.5"` ya da `"-1"` ise; iki satırın adı `"A"` ise; ad hücresi `"  "` ise; `"kerf":"-1"` ya da `"stock_length":"0"` ise; toplam adet 1001 ise; ya da `"quantity_column":"boy"` ise (aynı sütun iki kez) çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
