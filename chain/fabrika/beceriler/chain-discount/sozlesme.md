# chain-discount 0.1.0 sözleşmesi

Görev: her satırda liste fiyatına sıralı (zincir) iskonto oranlarını uygulayarak net fiyatı hesaplar ve yeni sütun olarak en sona ekler; istenirse toplam etkin iskonto yüzdesini ikinci yeni sütun olarak ekler. Kaynak: ticari aritmetikteki zincir (ardışık, "series/chain") iskonto tanımı; her oran, bir önceki iskontodan sonra kalan fiyata uygulanır. Tanım kamuya açık genel tanımdır ve burada kendi sözlerimizle yazılmıştır; telifli bir metin ya da tablo kullanılmaz.

Girdi: `{"table": ortak tablo, "price_column": ad, "discount_columns": [ad, ...], "net_column": ad, "effective_column": ad, "decimals": 0–8 tam sayı}`; `effective_column` isteğe bağlıdır, öteki alanlar zorunludur; başka alan yok.

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`: sütun adları boş olmayan, birbirinden farklı dizgilerdir; her hücre JSON dizgisidir; her satır başlık genişliğindedir.
- Adlar (istek alanları ve tablo başlıkları) birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`Price` ≠ `price`), boşluk kırpılmaz (`"price "` ≠ `"price"`). Yalnız boşluktan oluşan ad (`" "`) boş sayılmaz, geçerli bir addır ve birebir eşleşir. Boş ad (`""`) geçersizdir.
- `price_column` ve `discount_columns` öğelerinin her biri tabloda vardır. `discount_columns` en az 1, en çok 10 öğeli bir dizidir; öğeler birbirinden farklıdır (aynı adın iki kez yazılması geçersizdir) ve `price_column` bu dizide yer almaz. Dizinin sırası uygulama sırasıdır.
- `net_column` tabloda yoktur. `effective_column` verilmişse dizgidir (`null` geçersiz), tabloda yoktur ve `net_column`'dan farklıdır.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz).
- Ad ve `decimals` kuralları satır olmasa da doğrulanır.
- Fiyat hücresi P: ondalık metin ve P ≥ 0. Negatif fiyat geçersizdir; `-0` sıfırdır ve geçerlidir.
- İskonto hücresi d: yüzde olarak ondalık metin ve 0 ≤ d ≤ 100 (`100` geçerli, `100.00000001` ve `-0.1` geçersiz; `-0` sıfırdır ve geçerlidir).
- Boş hücre (`""`) fiyat ya da iskonto sütununda geçersizdir; boş iskonto sıfır sayılmaz. Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`: nokta ayraçtır; virgül, baştaki `+`, üs gösterimi, baş/son boşluk geçersizdir; baştaki sıfırlar geçerlidir (`007` = 7).
- Adı geçmeyen sütunların hücreleri denetlenmez ve olduğu gibi taşınır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.

Hesap (her satır ayrı; ara hesap kesin, `Fraction` ya da eşdeğer kesin kesir; kayan nokta yok):

- Kalan oran K = Π (1 − dᵢ/100), i = `discount_columns` sırasıyla.
- Net = P × K.
- Etkin iskonto yüzdesi E = (1 − K) × 100; yalnız fiyattan bağımsız iskonto hücrelerinden hesaplanır.
- Yuvarlama yalnız son adımda: Net ve E kesin değerlerinden `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `2.125`→`2.13`) ile yuvarlanır. Ara çarpımlar yuvarlanmaz. Çarpma değişmeli olduğundan ve ara yuvarlama olmadığından sütun sırası sonucu değiştirmez.
- Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz: `1949`); negatif sıfır yazılmaz (`0.00`). Sonuçlar ≥ 0 ve E ≤ 100'dür.
- Yuvarlanmış Net'in tam kısmı 32 basamağı aşarsa (ör. P = `99999999999999999999999999999999.9`, iskonto 0, `decimals` 0 → 10³²) girdi INVALID_INPUT'tur.
- Sıralı iskonto toplanmış oranla aynı değildir: %10 ardından %5, %15 değil %14.5 etkin iskontodur (aşağıdaki örnek, A ve D satırları).

Çıkış: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

- Sütun sırası: girdi sütunları aynen, ardından `net_column`, ardından (verilmişse) `effective_column`.
- Satır sırası ve girdi hücreleri aynen korunur (hücreler normalleştirilmez; `-0` fiyat hücresi `-0` olarak kalır).
- Satırsız tablo: yeni sütun adları eklenmiş, satırsız tablo.
- Satır sayısı için ayrı bir üst sınır yoktur; sınırı 65.536 baytlık girdi sınırı belirler (aşan girdi INPUT_TOO_LARGE, çıkış 2).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı INVALID_JSON'dur (standart §5.2).

Örnek 1 (elle hesaplı, `decimals` 2, etkin sütunla):

Girdi:
```json
{"table":{"columns":["sku","list_price","d1","d2"],"rows":[["A","200","10","5"],["B","2.5","15","0"],["C","1000","100","20"],["D","200","15","0"]]},"price_column":"list_price","discount_columns":["d1","d2"],"net_column":"net_price","effective_column":"effective_pct","decimals":2}
```

- A: K = 0.90 × 0.95 = 0.855; Net = 200 × 0.855 = 171 → `171.00`; E = 14.5 → `14.50`.
- B: K = 0.85; Net = 2.125 → `half_up` `2.13`; E = 15 → `15.00`.
- C: K = 0 × 0.80 = 0; Net `0.00`; E `100.00`.
- D: tek %15 → Net 170 → `170.00`; E `15.00`. A ile kıyas: 10+5 ≠ 15 (171.00 ≠ 170.00; 14.50 ≠ 15.00).

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["sku","list_price","d1","d2","net_price","effective_pct"],"rows":[["A","200","10","5","171.00","14.50"],["B","2.5","15","0","2.13","15.00"],["C","1000","100","20","0.00","100.00"],["D","200","15","0","170.00","15.00"]]}}}
```

Örnek 2 (elle hesaplı, `decimals` 0, etkin sütun yok, tek iskonto sütunu):

Girdi:
```json
{"table":{"columns":["item","price","disc"],"rows":[["x","1999","2.5"],["y","0.5","0"]]},"price_column":"price","discount_columns":["disc"],"net_column":"net","decimals":0}
```

- x: 1999 × 0.975 = 1949.025 → `1949`.
- y: 0.5 × 1 = 0.5 → tam yarı, `half_up` → `1`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["item","price","disc","net"],"rows":[["x","1999","2.5","1949"],["y","0.5","0","1"]]}}}
```

Örnek 3 (satırsız tablo):

Girdi: `{"table":{"columns":["p","d"],"rows":[]},"price_column":"p","discount_columns":["d"],"net_column":"n","decimals":2}`
Çıktı: `{"ok":true,"result":{"table":{"columns":["p","d","n"],"rows":[]}}}`

Örnek 4 (geçersiz girdiler; her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): Örnek 2'de `disc` hücresi `"100.5"` ya da `""`; `price` hücresi `"-1"`; `net_column` `"price"` (ad çakışması); `discount_columns` `[]` ya da `["disc","disc"]` ya da `["price"]`; `price_column` `"Price"` (harf duyarlı, tabloda yok); `effective_column` `"net"` (`net_column` ile aynı); `decimals` `9` ya da `2.0`.
