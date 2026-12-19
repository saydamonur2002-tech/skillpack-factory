# progress-payment 0.1.0 sözleşmesi

Görev: her satırda (bir iş kalemi/poz) kümülatif gerçekleşen miktarı birim fiyatla çarparak kümülatif iş tutarını, bundan önceki kümülatif hakediş tutarını düşerek bu dönem hakediş tutarını hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: tanım düzeyindeki birim fiyat hakediş kuralı; bu dönem tutarı = kümülatif gerçekleşen iş tutarı − önceki hakedişlerde ödenen kümülatif tutar. Kamu malı kaynaklar: ABD Federal Acquisition Regulation 52.232-5 "Payments under Fixed-Price Construction Contracts" (yapılan işin tahminine göre dönemsel ödeme) ve Türkiye mevzuat metni olarak Yapım İşleri Genel Şartnamesi'nin hakediş hükümleri (kümülatif iş tutarından önceki hakediş tutarının düşülmesi). Tablo ya da kod kopyalanmaz; yalnız tanım kullanılır.

Girdi: `{"table": ortak tablo, "contract_quantity_column": ad, "unit_price_column": ad, "cumulative_quantity_column": ad, "previous_amount_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu; başka alan yok; dört sütun adı birebir dizgi eşitliğiyle birbirinden farklıdır.

- Anlamlar (satır başına): sözleşme miktarı Q (`contract_quantity_column`; iş artışı onaylanmışsa revize edilmiş sözleşme miktarı verilir), birim fiyat P (`unit_price_column`), bu hakediş tarihine kadar kümülatif gerçekleşen miktar q (`cumulative_quantity_column`), önceki hakedişlerde bu kalem için ödenmiş kümülatif tutar A (`previous_amount_column`; ilk hakedişte `0`).
- Birim yoktur: miktar birimi (m³, m², ton, adet…) ve para birimi girdidekidir; beceri birim dönüşümü ve birim denetimi yapmaz. P, Q'nun birimi başına tutardır.
- Vergi (KDV), stopaj, teminat kesintisi, avans mahsubu, fiyat farkı ve benzeri kesinti/ekler bu becerinin işi değildir; hiçbir oran beceriye gömülmez. Bunlar zincirde diğer becerilerle (ör. table-column-multiply, table-column-subtract) yapılır.
- Aralıklar (satır başına): Q > 0, P > 0, q ≥ 0, A ≥ 0.
- Alanlar arası kural 1 (aşma): q ≤ Q olmalıdır (sayısal değerce; q = Q geçerlidir). q > Q **geçersizdir**: sözleşme miktarını aşan gerçekleşme için onaylı revize miktar Q olarak verilmelidir.
- Alanlar arası kural 2 (önceki hakediş): A, kümülatif tutardan büyük olabilir; bu **izinlidir** (ör. önceki dönem fazla metrajın düzeltilmesi) ve bu dönem tutarı negatif yazılır.
- Alanlar arası kural 3 (önceki hakedişin basamağı): A × 10^`decimals` sayısal değerce tam sayı olmalıdır (A, `decimals` basamağa yuvarlanmış bir ödeme tutarıdır). `decimals` 2 iken `1710.005` geçersiz, `1710.000` ve `1710` geçerlidir; `decimals` 0 iken `20.5` geçersizdir.
- Hesap (kesin ondalık/kesir aritmetiği, kayan nokta yok):
  - `cumulative_amount` = q × P kesin hesaplanır, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `6.125`→`6.13`) bir kez yuvarlanır.
  - `period_amount` = (yuvarlanmış `cumulative_amount`) − A. Kural 3 nedeniyle bu fark ek yuvarlama gerektirmez; böylece her satırda A + `period_amount` = `cumulative_amount` tam olarak sağlanır.
- Yazım: iki çıkış değeri her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `37500` ve `decimals` 2 → `37500.00`). `period_amount` negatif olabilir (`-400.00`); sıfır sonuç `-0` olarak yazılmaz (`0.00`). `cumulative_amount` hiçbir zaman negatif değildir.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Sonuç sınırı: yazılacak bir çıkış değerinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden, sonuna sırasıyla `cumulative_amount`, `period_amount` eklenir; satır sırası korunur. Bu iki ad girdi tablosunda bulunursa girdi geçersizdir.
- Satırlar birbirinden bağımsızdır; anahtar (poz no) sütunu yoktur, aynı değerli ya da aynı pozlu satırlar ayrı ayrı hesaplanır (yinelenen satır hata değildir, birleştirme ya da tekilleştirme yapılmaz; gerekiyorsa zincirde table-group-sum kullanılır).
- Satırsız tablo: sütunlara iki ad eklenir, `rows` boş dizidir; dört sütun yine tabloda bulunmalıdır, `decimals` yine doğrulanır, çıkış adları yine tabloda bulunmamalıdır.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`Q` ile `q` farklı sütundur), kırpma yapılmaz (`" Q"` ile `"Q"` farklıdır); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, yazıldığı gibi geçerli bir addır. Adı verilen dört sütunun her biri boş metin olamaz ve tabloda bulunmalıdır.
- Adı geçen dört sütunda her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü ya da `+` işaretli sayı geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır, yani q ve A için `-0` geçerli sıfırdır). `.5`, `5.`, `1e3` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap): girdi
`{"table":{"columns":["poz","Q","P","q","A"],"rows":[["P1","120","85.50","45.5","1710.00"],["P2","30","1250","30","37500"],["P3","10","12.25","0.5","0"]]},"contract_quantity_column":"Q","unit_price_column":"P","cumulative_quantity_column":"q","previous_amount_column":"A","decimals":2}`

- P1: 45.5 × 85.50 = 3890.25 → `3890.25`; 3890.25 − 1710.00 = 2180.25 → `2180.25`.
- P2: 30 × 1250 = 37500 → `37500.00` (q = Q, geçerli); 37500.00 − 37500 = 0 → `0.00`.
- P3: 0.5 × 12.25 = 6.125 → tam yarı, sıfırdan uzağa `6.13`; 6.13 − 0 = `6.13`.

çıktı
`{"ok":true,"result":{"table":{"columns":["poz","Q","P","q","A","cumulative_amount","period_amount"],"rows":[["P1","120","85.50","45.5","1710.00","3890.25","2180.25"],["P2","30","1250","30","37500","37500.00","0.00"],["P3","10","12.25","0.5","0","6.13","6.13"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, negatif dönem tutarı ve `decimals` 0): girdi
`{"table":{"columns":["kalem","sozlesme","fiyat","kumulatif","onceki"],"rows":[["K1","200","40","50","2400"],["K2","15","3","12.5","20"]]},"contract_quantity_column":"sozlesme","unit_price_column":"fiyat","cumulative_quantity_column":"kumulatif","previous_amount_column":"onceki","decimals":0}`

- K1: 50 × 40 = 2000 → `2000`; 2000 − 2400 = −400 → `-400` (A > kümülatif tutar izinlidir).
- K2: 12.5 × 3 = 37.5 → tam yarı, `38`; 38 − 20 = 18 → `18`.

çıktı
`{"ok":true,"result":{"table":{"columns":["kalem","sozlesme","fiyat","kumulatif","onceki","cumulative_amount","period_amount"],"rows":[["K1","200","40","50","2400","2000","-400"],["K2","15","3","12.5","20","38","18"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in parametreleriyle `{"columns":["poz","Q","P","q","A"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["poz","Q","P","q","A","cumulative_amount","period_amount"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz): Örnek 1'de P1 satırı `["P1","120","85.50","120.5","1710.00"]` (q > Q), ya da `["P1","120","85.50","45.5","1710.005"]` (A'nın 3. kesir basamağı, `decimals` 2), ya da `["P1","120","0","45.5","0"]` (P = 0), ya da `["P1","120","85.50","45.5","-1"]` (A < 0), ya da `["P1","","85.50","45.5","0"]` (boş hücre), ya da `"decimals":9`, ya da `"unit_price_column":"Q"` (aynı sütun iki alanda), ya da tabloda zaten `period_amount` sütunu varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
