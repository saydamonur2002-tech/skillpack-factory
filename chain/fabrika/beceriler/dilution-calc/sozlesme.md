# dilution-calc 0.1.0 sözleşmesi

Görev: her satırda stok derişimi C1, hedef derişim C2 ve hedef son hacim V2'den C1V1 = C2V2 bağıntısıyla alınacak stok hacmini V1 ve eklenecek seyreltici hacmini (V2 − V1) hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: IUPAC Gold Book (kamuya açık) "amount concentration" c = n / V tanımı; seyreltmede madde miktarı korunur (n = C1·V1 = C2·V2), buradan V1 = C2 × V2 / C1. Yalnız bu hacim adımıdır; gösterim yuvarlaması zincirde sonraki `table-column-round` adımının işidir.

Girdi: `{"table": ortak tablo, "stock_concentration_column": ad, "target_concentration_column": ad, "final_volume_column": ad, "stock_volume_column": ad, "diluent_volume_column": ad}`; beş alan da zorunlu, başka alan yok; üç girdi sütun adı birbirinden farklıdır; iki çıkış sütun adı birbirinden farklıdır. Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`.

- Birim: C1 ve C2 aynı derişim birimindedir (mol/L, mg/mL, % ne ise ikisi de aynı); V2 hangi hacim birimindeyse V1 ve seyreltici hacmi de o birimdedir. Birim dönüşümü yoktur.
- Her satırda: C1 > 0, C2 > 0, V2 > 0 ve C2 ≤ C1. C2 > C1 geçersizdir (seyreltmeyle derişim artırılamaz). C2 = C1 geçerlidir: V1 = V2, seyreltici `0`.
- V1: kesin değer C2 × V2 / C1 hesaplanır (Fraction ya da kesin Decimal; kayan nokta yok), 8 kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; değer ≥ 0 olduğu için yukarı: `0.000000005`→`0.00000001`).
- Seyreltici hacmi = V2 − (8 basamağa yuvarlanmış V1), kesin çıkarma; böylece yazılan iki hacmin toplamı her zaman tam V2'dir ve seyreltici ≥ 0'dır.
- Yazım: iki sonuç da en kısa biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır (`25.00000000`→`25`), tam kısım en az bir basamaktır (`0.5`), `-0` yazılmaz (sıfır `0` yazılır). V1 sıfıra yuvarlanırsa `0` yazılır ve seyreltici V2'ye eşittir.
- V1 ≤ V2 olduğundan sonuçlar 32 tam basamak sınırını aşamaz; yine de yazılan değer desene uymazsa girdi geçersizdir.
- Çift yuvarlama notu: zincirde `table-column-round` daha az basamağa yuvarlarsa bu 8 basamaklı değerler esas alınır; o adımdan sonra iki hacmin toplamının V2'ye eşit kalması güvence değildir.
- Çıkış: girdi tablosunun bütün sütunları aynı sırayla, sonuna önce `stock_volume_column`, sonra `diluent_volume_column`; satırlar girdi sırasıyla; diğer hücreler birebir korunur. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: sütun adları yine doğrulanır; sonuç yalnız iki çıkış sütun adı eklenmiş satırsız tablodur.
- Yinelenen satırlar ya da aynı numune adı denetlenmez; her satır bağımsız hesaplanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin geçersiz). Adı geçen üç sütunda boş hücre (`""`) geçersizdir.
- Sütun adları birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan ad boş olmayan geçerli bir addır. Çıkış sütun adları boş olmayan metindir.
- Her hücre JSON metnidir; her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Üç girdi sütunu tabloda vardır; iki çıkış sütunu tabloda yoktur. Adı geçmeyen sütunların hücre içeriği denetlenmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2'ye göredir.

## Elle hesaplanmış örnekler

Örnek 1:

```json
{"table":{"columns":["numune","C1","C2","V2"],
          "rows":[["a","10","2.5","100"],["b","3","1","50"],["c","1.5","1.5","20"],["d","12.1","0.5","250"]]},
 "stock_concentration_column":"C1","target_concentration_column":"C2","final_volume_column":"V2",
 "stock_volume_column":"V1","diluent_volume_column":"seyreltici"}
```
- a: 2.5 × 100 / 10 = 25; 100 − 25 = 75.
- b: 1 × 50 / 3 = 16.666666666…→ `16.66666667`; 50 − 16.66666667 = `33.33333333`.
- c: 1.5 × 20 / 1.5 = 20; 20 − 20 = `0`.
- d: 0.5 × 250 / 12.1 = 10.330578512…→ `10.33057851`; 250 − 10.33057851 = `239.66942149`.

```json
{"ok":true,"result":{"table":{"columns":["numune","C1","C2","V2","V1","seyreltici"],
 "rows":[["a","10","2.5","100","25","75"],["b","3","1","50","16.66666667","33.33333333"],
         ["c","1.5","1.5","20","20","0"],["d","12.1","0.5","250","10.33057851","239.66942149"]]}}}
```

Örnek 2 (tam yarı): C1 `16`, C2 `1`, V2 `0.00000008` → V1 = 0.000000005 → `0.00000001`; seyreltici 0.00000008 − 0.00000001 = `0.00000007`.

Örnek 3 (geçersiz): C2 `5` ile C1 `2` (C2 > C1), C1 `0`, V2 `-10`, `stock_volume_column` ile `diluent_volume_column` aynı ad, ya da `stock_volume_column` tabloda zaten var → INVALID_INPUT, çıkış 2.
