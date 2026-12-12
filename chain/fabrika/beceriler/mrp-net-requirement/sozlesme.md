# mrp-net-requirement 0.1.0 sözleşmesi

Görev: parça–dönem satırlarından, eldeki stoku dönemden döneme taşıyarak her dönemin net ihtiyacını, planlı sipariş (teslim alma) miktarını ve dönem sonu stokunu hesaplar. Kaynak: klasik MRP kayıt hesabı (Orlicky), parti katı kuralıyla.

Girdi: `{"table": ortak tablo, "item_column": ad, "period_column": ad, "gross_column": ad, "receipts_column": ad, "on_hand_column": ad, "safety_stock_column": ad, "lot_size_column": ad}`; başka alan yok; yedi ad birbirinden farklıdır.

- Bir satır = bir parçanın bir dönemi: brüt ihtiyaç ve o dönem gelecek açık sipariş. Eldeki (başlangıç) stok, emniyet stoku ve parti büyüklüğü parça parametresidir; parçanın bütün satırlarında sayısal değerce aynı olmalıdır. Parça eşitliği birebir dizgi eşitliğidir.
- Dönem tam sayı değerli (`3.0` = 3, `3.5` geçersiz) ve ≥ 0. Bir parçanın satırları tablodaki sırayla dönemce kesin artan olmalıdır; parçalar araya karışabilir; atlanan dönem sayılmaz (hesap satırdan satıra ilerler).
- Brüt, açık sipariş, eldeki, emniyet ≥ 0; parti büyüklüğü > 0 (kesirli olabilir; lot-for-lot için `1` ya da en küçük birim verilir).
- Hesap (parça başına satır sırasıyla, S0 = eldeki): P = S(önceki) + açık sipariş − brüt; net = max(0, emniyet − P) (= brüt − eldeki − açık sipariş + emniyet, alttan 0'a kırpılmış); planlı = net 0 ise 0, değilse ⌈net / parti⌉ × parti (net'ten küçük olmayan en küçük parti katı); S = P + planlı.
- Tedarik süresi ötelemesi kapsam dışıdır: planlı sipariş, ihtiyacın doğduğu dönemde teslim alınacak miktardır; serbest bırakma dönemi hesaplanmaz.
- Çıkış: girdi sütunları ve satır sırası aynen; sona sabit adlı `net_requirement`, `planned_order`, `ending_on_hand` eklenir. Değerler kesindir, en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `12.50`→`12.5`, `5.0`→`5`); negatif sıfır yazılmaz.
- Bir sonuç 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: yalnız üç sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; üç sabit çıkış adı tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
