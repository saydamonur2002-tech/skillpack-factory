# recipe-scale 0.1.0 sözleşmesi

Görev: her satırda bir reçete bileşeninin miktarını hedef parti büyüklüğü / taban parti büyüklüğü oranıyla çarpar ve ölçeklenmiş miktarı tek yeni sütun olarak en sona ekler. Kaynak: doğru orantı (kamu malı aritmetik tanım): ölçek katsayısı k = hedef parti / taban parti, ölçekli miktar = miktar × k; uygulama bağlamı ABD 21 CFR 211.186(a)–(b) (ana üretim kaydı her parti büyüklüğü için bileşen miktarlarını verir; ABD hükümeti metni, kamu malı). Yalnız bu çarpma adımıdır; gösterim yuvarlaması zincirde sonraki `table-column-round` adımının işidir.

Girdi: `{"table": ortak tablo, "quantity_column": ad, "base_batch": ondalık metin, "target_batch": ondalık metin, "output_column": ad}`; beş alan da zorunlu, başka alan yok. Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`.

- Birim: `base_batch` ile `target_batch` aynı birimdedir (ör. ikisi de kg); miktar sütununun birimi ne ise sonuç da odur. Birim dönüşümü yoktur, birim sütunu okunmaz.
- `base_batch` > 0 ve `target_batch` > 0 ondalık metindir; satır olmasa da doğrulanır (`0`, `-0`, `-5`, `""`, JSON sayısı `100` geçersiz).
- Miktar hücreleri ondalık metin ve ≥ 0'dır (`0` geçerli; `-0` sıfırdır ve geçerlidir; negatif geçersiz).
- Hesap kesindir (Fraction ya da kesin Decimal bölmesi; kayan nokta yok): x = miktar × `target_batch` / `base_batch`. x, 8 kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa; değerler ≥ 0 olduğu için yukarı: `0.000000005`→`0.00000001`).
- Yazım: yuvarlanmış değer en kısa biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır (`100.00000000`→`100`, `31.25000000`→`31.25`), tam kısım en az bir basamaktır (`0.5`), `-0` yazılmaz (sıfır `0` yazılır).
- Sonucun tam kısmı 32 basamağı aşarsa (yuvarlamadan sonra) bütün girdi geçersizdir.
- Çift yuvarlama notu: bu adım 8 basamakta yuvarlar; zincirde `table-column-round` daha az basamağa yuvarlarsa bu 8 basamaklı değer esas alınır (bu beceri kesin değeri taşımaz).
- Çıkış: girdi tablosunun bütün sütunları aynı sırayla, sonuna `output_column`; satırlar girdi sırasıyla; diğer hücreler birebir korunur. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Satırsız tablo: `base_batch`, `target_batch`, sütun adları yine doğrulanır; sonuç yalnız `output_column` adı eklenmiş satırsız tablodur.
- Yinelenen bileşen adları ya da aynı değerli satırlar denetlenmez; her satır bağımsız ölçeklenir. Bileşen adı sütunu gerekli değildir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; işaret `+`, boşluk, üs, `1.`, `.5`, binlik ayraç geçersiz). Boş hücre (`""`) miktar sütununda geçersizdir.
- Sütun adları birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır (`Miktar` ≠ `miktar`), kırpma yapılmaz (`" miktar"` ≠ `"miktar"`). Yalnız boşluktan oluşan ad boş olmayan geçerli bir addır ve olduğu gibi kullanılır. `output_column` boş olmayan metindir.
- Her hücre JSON metnidir; her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. `quantity_column` tabloda vardır; `output_column` tabloda yoktur. Adı geçmeyen sütunların hücre içeriği denetlenmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2'ye göredir.

## Elle hesaplanmış örnekler

Örnek 1 (k = 250 / 100 = 2.5, kesin):

```json
{"table":{"columns":["bilesen","miktar_kg"],"rows":[["su","40"],["tuz","12.5"],["katki","0.75"],["renk","0"]]},
 "quantity_column":"miktar_kg","base_batch":"100","target_batch":"250","output_column":"olcekli_kg"}
```
→ 40×2.5 = 100; 12.5×2.5 = 31.25; 0.75×2.5 = 1.875; 0×2.5 = 0.

```json
{"ok":true,"result":{"table":{"columns":["bilesen","miktar_kg","olcekli_kg"],"rows":[["su","40","100"],["tuz","12.5","31.25"],["katki","0.75","1.875"],["renk","0","0"]]}}}
```

Örnek 2 (k = 10 / 3, sonu gelmeyen kesir; 8 basamak `half_up`):

```json
{"table":{"columns":["bilesen","miktar"],"rows":[["A","1"],["B","2"],["C","0.5"],["D","1.2"]]},
 "quantity_column":"miktar","base_batch":"3","target_batch":"10","output_column":"yeni"}
```
→ 1×10/3 = 3.333333333…→`3.33333333`; 2×10/3 = 6.666666666…→`6.66666667`; 0.5×10/3 = 1.666666666…→`1.66666667`; 1.2×10/3 = 4 → `4`.

```json
{"ok":true,"result":{"table":{"columns":["bilesen","miktar","yeni"],"rows":[["A","1","3.33333333"],["B","2","6.66666667"],["C","0.5","1.66666667"],["D","1.2","4"]]}}}
```

Örnek 3 (tam yarı ve sıfıra yuvarlanma; k = 1/16): miktar `0.00000008` → 0.000000005 → `0.00000001`; miktar `0.00000004` → 0.0000000025 → `0`.

Örnek 4 (geçersiz): `base_batch` `"0"` ya da miktar hücresi `"-1"` ya da `" 5"` → INVALID_INPUT, çıkış 2.
