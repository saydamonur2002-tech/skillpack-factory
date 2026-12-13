# reorder-point 0.1.0 sözleşmesi

Görev: her satırda günlük ortalama tüketim, tedarik süresi ve emniyet stoğundan yeniden sipariş noktasını (ROP) hesaplar; mevcut stok sütunu verilmişse stok farkını ve sipariş kararını da yazar; sonuçları sabit adlı yeni sütunlar olarak en sona ekler. Kaynak: genel envanter yönetimi tanımı, yeniden sipariş noktası = tedarik süresi boyunca beklenen talep + emniyet stoğu (ROP = d × L + SS); belirli bir yayın gösterilmez ve bu ağsız ortamda bir kaynakla doğrulanmamıştır. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "demand_column": ad, "lead_time_column": ad, "safety_stock_column": ad, "on_hand_column": ad, "decimals": 0–8 tam sayı}`; `on_hand_column` isteğe bağlıdır, diğer dört alan zorunludur, başka alan yok. Verilen sütun adları (üç ya da dört) birbirinden farklıdır.

## Anlam ve kapsam

- Bir satır = bir stok kalemi (yedek parça). d günlük ortalama tüketim (birim/gün), L tedarik süresi (gün), SS emniyet stoğu (birim), S mevcut stok (birim).
- Birimler tutarlı varsayılır; beceri birim dönüştürmez (d gün başına, L gün olarak verilir).
- Emniyet stoğu girdidir; z × σ × √L gibi emniyet stoğu hesabı bu becerinin işi değildir (ayrı işlev).
- S fiziksel stok ya da stok pozisyonu (eldeki + yoldaki − ödenmemiş talepler) olabilir; hangisinin verileceği kullanıcıya aittir. Negatif S geçerlidir (ödenmemiş talep).
- Zincirde (uygulama 013-03) ardından `table-threshold-flag` gelir. O beceri bir sütunu sabit eşiklerle karşılaştırır, iki sütunu karşılaştıramaz; bu yüzden stok ile ROP'un karşılaştırması burada tek sütuna indirgenir: `stock_gap` = S − ROP. Örneğin `stock_gap` üzerinde `lower` `"0"` ile işaretleme yalnız S < ROP olanları `low` yapar (eşitlik `ok`); bağlayıcı sipariş kararı (S ≤ ROP, eşitlik dahil) `reorder` sütunundadır.
- Kapsam dışı: sipariş miktarı (EOQ), tedarik süresi değişkenliği, birden çok kalemin toplanması.

## Girdi değerleri

- d ondalık metin ve ≥ 0 (`0` geçerlidir: ROP = SS). L ondalık metin ve ≥ 0 (kesirli gün geçerlidir: `2.5`). SS ondalık metin ve ≥ 0.
- `on_hand_column` verilmişse S ondalık metindir; işaret sınırı yoktur (negatif ve sıfır geçerlidir).
- `on_hand_column` verilmişse JSON metni ve tabloda var olan bir sütun adıdır; `null` ya da boş metin geçersizdir (alan ya hiç yazılmaz ya da geçerli ad taşır).
- `decimals` JSON tam sayısıdır, 0 ≤ decimals ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.

## Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok)

- ROP kesin = d × L + SS.
- `rop`: ROP kesin değeri `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `8.625`, 2 basamak → `8.63`; `8.5`, 0 basamak → `9`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz).
- Karar eşiği yazılan (yuvarlanmış) `rop` değeridir; böylece tablodaki bütün sütunlar birbiriyle tutarlıdır. `on_hand_column` verilmişse:
  - `stock_gap` = S − `rop` (yuvarlanmış). Kesindir; en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `0.00`→`0`, `5.170`→`5.17`); üs yok; `-0` yazılmaz.
  - `reorder` = S ≤ `rop` (sayısal değerle; eşitlik dahil) ise `yes`, değilse `no`. Bu, `stock_gap` ≤ 0 ile aynıdır.
  - Sonuç: S, kesin ROP'a eşit olsa bile yuvarlanmış `rop`'tan büyükse `no` çıkar (Örnek 2, D); daha ince karar isteyen daha çok `decimals` verir.
- `rop` ya da `stock_gap`'ın tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış sütunları: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `on_hand_column` yoksa yalnız `rop`; varsa `rop`, `stock_gap`, `reorder`. Satır sayısı ve sırası değişmez.
- Satırlar bağımsızdır: aynı parça kodu iki kez gelirse ikisi ayrı hesaplanır, birleştirme yok, yinelenme geçersizlik değildir.
- Eklenecek sabit adlardan biri girdi tablosunda zaten varsa girdi geçersizdir (`on_hand_column` yokken yalnız `rop` denetlenir; tabloda `stock_gap` ya da `reorder` bulunması o durumda sorun değildir).
- Satırsız tablo: yalnız eklenecek sütun adları (bir ya da üç) eklenir, `rows` boş kalır (`decimals` yine doğrulanır).

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`ROP` ile `rop` ayrı addır; tabloda `ROP` bulunması sorun değildir); yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`; stok sütununda da), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e2` desene uymaz ve geçersizdir.
- Adı geçmeyen sütunların hücreleri (ör. parça kodu, açıklama) denetlenmez (boş olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (stok sütunu yok, `decimals` 0):

Girdi: `{"table":{"columns":["parca","gunluk","tedarik_gun","emniyet"],"rows":[["P1","4","7","10"],["P2","2.5","3","1"],["P3","0","14","5"]]},"demand_column":"gunluk","lead_time_column":"tedarik_gun","safety_stock_column":"emniyet","decimals":0}`

Hesap: P1: 4 × 7 + 10 = 38 → `38`. P2: 2.5 × 3 + 1 = 8.5 → `9` (tam yarı, sıfırdan uzağa). P3: 0 × 14 + 5 = 5 → `5`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","gunluk","tedarik_gun","emniyet","rop"],"rows":[["P1","4","7","10","38"],["P2","2.5","3","1","9"],["P3","0","14","5","5"]]}}}`

Örnek 2 (stok sütunu var, `decimals` 2):

Girdi: `{"table":{"columns":["parca","d","L","SS","stok"],"rows":[["A","1.25","4.5","3","8.6"],["B","3","2","0","6"],["C","0.333","10","1.5","10"],["D","1","2.004","0","2.004"]]},"demand_column":"d","lead_time_column":"L","safety_stock_column":"SS","on_hand_column":"stok","decimals":2}`

Hesap: A: 1.25 × 4.5 + 3 = 8.625 → `8.63`; fark 8.6 − 8.63 = −0.03 → `-0.03`; 8.6 ≤ 8.63 → `yes`. B: 3 × 2 + 0 = 6 → `6.00`; fark 6 − 6.00 = 0 → `0`; eşitlik → `yes`. C: 0.333 × 10 + 1.5 = 4.83 → `4.83`; fark 10 − 4.83 = 5.17 → `5.17`; `no`. D: 1 × 2.004 + 0 = 2.004 → `2.00`; fark 2.004 − 2.00 = 0.004 → `0.004`; 2.004 > 2.00 → `no` (karar yuvarlanmış `rop` ile).

Çıktı: `{"ok":true,"result":{"table":{"columns":["parca","d","L","SS","stok","rop","stock_gap","reorder"],"rows":[["A","1.25","4.5","3","8.6","8.63","-0.03","yes"],["B","3","2","0","6","6.00","0","yes"],["C","0.333","10","1.5","10","4.83","5.17","no"],["D","1","2.004","0","2.004","2.00","0.004","no"]]}}}`

Örnek 3 (satırsız, stok sütunu var): `{"table":{"columns":["parca","d","L","SS","stok"],"rows":[]},"demand_column":"d","lead_time_column":"L","safety_stock_column":"SS","on_hand_column":"stok","decimals":0}` → `{"ok":true,"result":{"table":{"columns":["parca","d","L","SS","stok","rop","stock_gap","reorder"],"rows":[]}}}`

Örnek 4 (geçersiz): Örnek 2'de bir `d` hücresi `"-1"` ya da `""`, ya da bir `stok` hücresi `" 6"`, ya da `"on_hand_column":"yok"` (tabloda olmayan ad) ya da `"on_hand_column":"d"` (başka girdi sütunuyla aynı), ya da `"decimals":"2"`, ya da tabloda `stock_gap` adlı sütun varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
