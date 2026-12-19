# rebalance-trades 0.1.0 sözleşmesi

Görev: varlıkların mevcut değerleri, hedef ağırlıkları ve eklenen ya da çekilen paradan her varlığın hedef değerini, yeniden dengeleme için gereken işlem tutarını ve işlem yönünü (al/sat/tut) hesaplayıp üç yeni sütun olarak en sona ekler. Kaynak: genel portföy aritmetiği (kamuya açık tanım): toplam değer = mevcut değerler toplamı + eklenen para; bir varlığın hedef değeri = hedef ağırlığı × toplam değer; işlem tutarı = hedef değer − mevcut değer. Metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Girdi: `{"table": ortak tablo, "asset_column": ad, "value_column": ad, "weight_column": ad, "contribution": ondalık metin, "target_value_column": ad, "trade_column": ad, "side_column": ad, "decimals": tam sayı}`; dokuz alan da zorunludur, başka alan yok.

## Kapsam

- Bir satır = bir varlık. Değerler tek bir para biriminde, aynı anda ölçülmüş piyasa değerleridir; beceri kur çevirisi yapmaz.
- Toplam T = Σ mevcut değer + `contribution`; varlık i için hedef_i = w_i × T; işlem_i = hedef_i − mevcut_i. İşlem artı ise yön `al`, eksi ise `sat`, sıfır ise `tut`.
- `contribution` portföye eklenen yeni paradır; eksi değer çekiştir (ör. `"-2000"` = 2000 birim çekilir).
- Beceri yalnız tutar hesaplar; emir vermez, aracı kuruma ya da herhangi bir sisteme bağlanmaz, işlemi gerçekleştirmez. Yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; hedef ağırlıkları kullanıcı belirler.
- Kapsam dışı: komisyon, vergi, kayma (fiyat etkisi), en küçük işlem eşiği ve tolerans bandı, lot büyüklüğü, fiyat ve adet hesabı, kesirli pay kısıtı, nakit tamponu, açığa satış kuralları, işlem sıralaması. İşlem tutarları para birimi cinsindendir, adet değildir.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yoktur, harf duyarlıdır (`Varlik` ≠ `varlik`); yalnız `""` boş sayılır; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tam o adla eşleşir.
- Üç girdi sütunu (`asset_column`, `value_column`, `weight_column`) tabloda vardır ve birbirinden farklıdır. Üç yeni sütun (`target_value_column`, `trade_column`, `side_column`) tabloda yoktur ve birbirinden farklıdır.
- Varlık kimliği hücresi `""` olamaz; kimlikler birbirinden farklıdır (birebir dizgi eşitliği; yinelenen kimlik girdiyi geçersiz yapar, satırlar birleştirilmez). Kimliğin içeriği başka kurala bağlı değildir; kısa kod ya da serbest metin olabilir.
- Mevcut değer ondalık metin ve ≥ 0'dır (eksi değer, yani açık pozisyon geçersizdir).
- Hedef ağırlık ondalık metin, kesir olarak 0 ≤ w ≤ 1'dir (yüzde değil: `"0.25"` = %25; `"25"` geçersiz). Ağırlıkların kesin toplamı tam 1 olmalıdır; 1'den en küçük fark (ör. toplam 0.99999999) bile girdiyi geçersiz yapar. Beceri ağırlıkları normalleştirmez.
- Satırsız tablo geçersizdir (ağırlık toplamı 1 olamaz).
- `contribution` ondalık metindir; eksi olabilir. T > 0 olmalıdır; T ≤ 0 (çekiş toplam değere eşit ya da büyük) girdiyi geçersiz yapar.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır). Boş hücre (`""`), boşluk içeren hücre, `+5`, `5.`, `.5`, `1e3`, `%25`, virgüllü yazım geçersizdir.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz).
- Adı geçmeyen sütunların içeriği denetlenmez ve olduğu gibi kopyalanır.

## Hesap

- Bütün hesap kesin kesirle (Fraction) yapılır; kayan nokta kullanılmaz.
- T, hedef_i ve işlem_i kesin hesaplanır. Yazılan hedef değer, kesin hedef_i'nin; yazılan işlem tutarı, kesin işlem_i'nin `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `2.125`→`2.13`, `-2.125`→`-2.13`) ayrı ayrı yuvarlanmışıdır. Yazılan işlem, yuvarlanmış hedeften yuvarlanmış mevcut değer çıkarılarak bulunmaz.
- Yön, yazılan (yuvarlanmış) işlem tutarından belirlenir: > 0 → `al`, < 0 → `sat`, = 0 → `tut`. Kesin işlem sıfır olmasa da yuvarlanmışı sıfırsa yön `tut`'tur (ör. kesin işlem 0.004, `decimals` 2 → `0.00`, `tut`); böylece yazılan tutar ile yön hiçbir zaman çelişmez.
- Her değer tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (`-0.004`, `decimals` 2 → `0.00`).
- Yuvarlama farkı: her değer ayrı yuvarlandığından yazılan işlemlerin toplamı `contribution`'dan, yazılan hedeflerin toplamı T'den birkaç son basamak birimi (en çok satır sayısı × ½ × 10^−`decimals`) farklı olabilir. Beceri bu farkı dağıtmaz, düzeltmez ve uyarmaz (bkz. Örnek 2).
- Yazılacak herhangi bir değerin tam kısmı 32 basamağı aşarsa (yuvarlanmış metin desene sığmazsa) bütün girdi geçersizdir.
- Kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `target_value_column`, `trade_column`, `side_column`. Satır sırası ve girdi hücreleri değişmez. Yön hücresi tam olarak `al`, `sat` ya da `tut` metnidir (küçük harf).

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplanmış)

Örnek 1 (üç yön de görülür, yeni para eklenir, `decimals` 2):

Girdi:

```json
{"table":{"columns":["kod","deger","hedef_agirlik","sinif"],"rows":[["HS1","4800","0.4","hisse"],["TH1","5200","0.4","tahvil"],["NK1","1000","0.2","nakit"]]},"asset_column":"kod","value_column":"deger","weight_column":"hedef_agirlik","contribution":"1000","target_value_column":"hedef_deger","trade_column":"islem","side_column":"yon","decimals":2}
```

Elle hesap: ağırlık toplamı 0.4 + 0.4 + 0.2 = 1. T = 4800 + 5200 + 1000 + 1000 = 12000.

- HS1: hedef 0.4 × 12000 = 4800 → `4800.00`; işlem 4800 − 4800 = 0 → `0.00`, `tut`.
- TH1: hedef 4800 → `4800.00`; işlem 4800 − 5200 = −400 → `-400.00`, `sat`.
- NK1: hedef 0.2 × 12000 = 2400 → `2400.00`; işlem 2400 − 1000 = 1400 → `1400.00`, `al`.

İşlemler toplamı 0 − 400 + 1400 = 1000 = `contribution`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["kod","deger","hedef_agirlik","sinif","hedef_deger","islem","yon"],"rows":[["HS1","4800","0.4","hisse","4800.00","0.00","tut"],["TH1","5200","0.4","tahvil","4800.00","-400.00","sat"],["NK1","1000","0.2","nakit","2400.00","1400.00","al"]]}}}
```

Örnek 2 (yuvarlama farkı, `decimals` 0):

Girdi:

```json
{"table":{"columns":["v","m","w"],"rows":[["W","0","0.25"],["X","0","0.25"],["Y","0","0.25"],["Z","2","0.25"]]},"asset_column":"v","value_column":"m","weight_column":"w","contribution":"0","target_value_column":"hedef","trade_column":"tutar","side_column":"yon","decimals":0}
```

Elle hesap: T = 2 + 0 = 2. Her hedef kesin 0.25 × 2 = 1/2 (tam yarı) → `half_up` → `1`.

- W, X, Y: işlem 1/2 − 0 = 1/2 → `1`, `al`.
- Z: işlem 1/2 − 2 = −3/2 → sıfırdan uzağa → `-2`, `sat`.

Yazılan işlemler toplamı 1 + 1 + 1 − 2 = 1, `contribution` ise 0'dır (1 birim fark); yazılan hedefler toplamı 4, T ise 2'dir. Kesin değerlerde işlem toplamı 0'dır; fark yalnız ayrı ayrı yuvarlamadan gelir ve sözleşmeye uygundur.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["v","m","w","hedef","tutar","yon"],"rows":[["W","0","0.25","1","1","al"],["X","0","0.25","1","1","al"],["Y","0","0.25","1","1","al"],["Z","2","0.25","1","-2","sat"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): ağırlıklar `0.4`, `0.4`, `0.1` (toplam 0.9); ağırlık `1.2` ya da `-0.1`; mevcut değer `-10`; Örnek 1'de `contribution` `"-11000"` (T = 0); satırsız tablo; iki satırda aynı kod; kod `""`; `side_column` tabloda zaten var; `trade_column` ile `side_column` aynı ad; `decimals` `9`.
