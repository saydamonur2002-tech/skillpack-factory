# moving-average-cost 0.1.0 sözleşmesi

Görev: satır sırası zaman olan giriş-çıkış hareketlerinden, kalem başına hareketli ağırlıklı ortalama birim maliyeti, kalan miktarı ve çıkış satırlarında gerçekleşen kârı hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: genel maliyet muhasebesi aritmetiği; kamuya açık başvuru, ABD Federal Muhasebe Standartları Danışma Kurulu (FASAB) SFFAS 3 "Accounting for Inventory and Related Property" (ABD hükümeti eseri, kamu malı), tarihî maliyetin bulunmasında kabul edilen yöntemler arasında hareketli ortalamayı (moving average) sayar. Formül ve tanımlar kendi sözlerimizle yazılmıştır; belgeden metin ya da tablo kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "item_column": ad, "side_column": ad, "in_label": metin, "out_label": metin, "quantity_column": ad, "price_column": ad, "avg_cost_column": ad, "balance_qty_column": ad, "realized_pnl_column": ad, "decimals": 0–8 tam sayı}`; on bir alan da zorunludur, başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` nesnesidir; tabloda başka alan yok.

- Bir satır = bir stok hareketi. Satır sırası zaman sırasıdır; beceri satırları sıralamaz. Aynı tablo birden çok kalem içerebilir; kalemler birbirinden bağımsız izlenir (bir kalemin hareketi başka kalemin durumunu değiştirmez) ve aynı kalemin satırları ardışık olmak zorunda değildir.
- `item_column` hücresi kalem kimliğidir: boş olmayan metin (`""` geçersiz); birebir dizgi eşitliğiyle karşılaştırılır, harf duyarlıdır (`USD` ≠ `usd`), kırpma yapılmaz (`" USD"` ≠ `"USD"`); yalnız boşluktan oluşan kimlik (ör. `" "`) ayrı ve geçerli bir kalemdir. Kimlik serbest metindir; para birimi kodu (ISO 4217 biçiminde üç büyük harf, ör. USD, EUR, TRY) olabilir ama biçimi ya da gerçek bir ISO kodu olup olmadığı denetlenmez. Fabrikada bir beceri para birimi kodu denetlediğinde yalnız biçim (`^[A-Z]{3}$`) denetlenir; bu beceri kodu ayrı bir girdi olarak almaz.
- `in_label` ve `out_label` boş olmayan metinlerdir ve birbirinden farklıdır (birebir dizgi eşitliği); satır olmasa da doğrulanır. `side_column` hücresi bunlardan birine birebir eşit olmalıdır (harf duyarlı, kırpma yok: `in_label` `"al"` iken `"AL"` ya da `"al "` geçersizdir). Eşit olduğu etiket satırı giriş ya da çıkış yapar.
- `quantity_column` hücresi miktardır: ondalık metin ve > 0 (sıfır, `-0` ve negatif geçersiz). `price_column` hücresi ondalık metin ve ≥ 0 (`-0` sıfırdır, geçerli): giriş satırında birim maliyet, çıkış satırında birim satış fiyatıdır. Birim ve para birimi girdidekidir; birim ya da kur dönüşümü yoktur.
- Kalem durumu: kalan miktar Q ve ortalama birim maliyet C; kalemin ilk satırından önce Q = 0, C = 0.
- Giriş satırı (miktar q, fiyat p): yeni C = (Q × C + q × p) / (Q + q); yeni Q = Q + q; gerçekleşen kâr 0.
- Çıkış satırı (miktar q, fiyat p): q ≤ Q olmalıdır, değilse bütün girdi geçersizdir (açığa satış yok; kalemin ilk satırı çıkışsa Q = 0 olduğundan geçersizdir). Gerçekleşen kâr = (p − C) × q, C hareketten önceki ortalamadır; yeni Q = Q − q. Çıkış ortalamayı değiştirmez; yalnız yeni Q = 0 olursa ortalama 0 olur (tanım: elde stok yokken ortalama maliyet 0'dır). Sonraki giriş bu durumdan başlar, dolayısıyla ortalama o girişin fiyatına eşit olur. Kâr negatif (zarar) olabilir.
- Hesap: Q, C ve kâr kesin kesir (Fraction) olarak satırdan satıra zincirlenir; kayan nokta kullanılmaz. Bir sonraki satırın hesabı yuvarlanmış değerle değil, kesin değerle yapılır. Yalnız yazılan değerler yuvarlanır.
- Yeni sütunlar, hareketten sonraki durumla: `avg_cost_column` = yeni C, `balance_qty_column` = yeni Q, `realized_pnl_column` = bu satırın gerçekleşen kârı (giriş satırında 0). Üçü de `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `-4.5`, `decimals` 0 → `-5`; `2.125`, `decimals` 2 → `2.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `90` → `90`, `decimals` 2 → `90.00`). Yuvarlama sonrası sıfır işaretsiz yazılır (`-0.004`, `decimals` 2 → `0.00`; `-0.00` yazılmaz).
- Yazılan herhangi bir değerin tam kısmı yuvarlamadan sonra 32 basamağı aşarsa bütün girdi INVALID_INPUT olur (ara kesin değerlerde sınır yoktur).
- `decimals` JSON tam sayısıdır, 0 ile 8 arasında (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz) ve satır olmasa da doğrulanır.
- Dört girdi sütunu (`item_column`, `side_column`, `quantity_column`, `price_column`) birbirinden farklıdır ve tabloda vardır. Üç yeni sütun adı tabloda yoktur ve birbirinden farklıdır.
- Sütun adları ve istekteki adlar birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır, kırpma yapılmaz. İstekteki adlar boş olmayan metindir; yalnız boşluktan oluşan ad sıradan bir addır, kırpılmaz. Tablo başlığı en az bir sütun içerir; sütun adları boş olmayan ve benzersiz metinlerdir.
- Her satır başlık genişliğindedir; her hücre JSON metnidir. Adı geçmeyen sütunların hücreleri denetlenmez (boş metin, boşluk, harf olabilir) ve olduğu gibi kopyalanır. Miktar ve fiyat sütunlarında boş hücre (`""`) ya da boşluk içeren hücre ondalık metin değildir, geçersizdir.
- Yinelenen satırlar (aynı kalem, tür, miktar, fiyat) ayrı hareketlerdir ve sırayla ayrı ayrı uygulanır; tekilleştirme yapılmaz.
- Kapsam dışı: FIFO/LIFO ve katman maliyeti, komisyon, masraf, vergi, kur farkı muhasebesi, açığa satış, dönem kapanışı. Bu beceri döviz alım-satım işlemi yapmaz, kur kotasyonu vermez; yasal bildirim ya da vergi hesabı değildir. Yalnız verilen hareketlerin aritmetiğini yapar.
- Çıkış: girdi sütunları aynı sırayla, sonra `avg_cost_column`, `balance_qty_column`, `realized_pnl_column`; satırlar girdi sırasıyla, girdi hücreleri değişmeden kopyalanır, üç yeni hücre sona eklenir.
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır (`in_label`, `out_label`, `decimals` ve sütun kuralları yine denetlenir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, virgül, baştaki ya da sondaki boşluk geçersiz; baştaki sıfırlar kabul edilir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Kurala uymayan tek bir hücre ya da tek bir açığa satış bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez.
- Belirlenimlilik: aynı girdi her işletim sisteminde ve her çağrıda bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam değişkeni sonucu etkilemez.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı (örneğin istekte iki kez `in_label`) standart §5.2 gereği `INVALID_JSON` ("Girdi geçerli JSON değil."), çıkış 2.

## Örnekler (elle hesaplı)

Örnek 1, `decimals` 2, etiketler `al` / `sat`, iki kalem karışık sırada:

1. USD al 100 × 32.00: C = 32, Q = 100, kâr 0 → `32.00`, `100.00`, `0.00`.
2. USD al 50 × 33.50: C = (100 × 32 + 50 × 33.5) / 150 = 4875 / 150 = 32.5, Q = 150 → `32.50`, `150.00`, `0.00`.
3. USD sat 60 × 34.00: kâr = (34 − 32.5) × 60 = 90; Q = 90; C değişmez → `32.50`, `90.00`, `90.00`.
4. EUR al 40 × 35.20: EUR ayrı izlenir; C = 35.2, Q = 40 → `35.20`, `40.00`, `0.00`.
5. EUR al 20 × 35.30: C = (40 × 35.2 + 20 × 35.3) / 60 = 2114 / 60 = 35.2333…, Q = 60 → `35.23`, `60.00`, `0.00`.
6. EUR sat 30 × 36.00: kâr kesin C ile = 30 × (36 − 2114 / 60) = 30 × 46 / 60 = 23 → `23.00`; Q = 30 → `35.23`, `30.00`, `23.00`. (Yuvarlanmış `35.23` ile hesaplansaydı 23.10 çıkardı; bu yanlıştır.)
7. USD al 30 × 32.90: C = (90 × 32.5 + 30 × 32.9) / 120 = 3912 / 120 = 32.6, Q = 120 → `32.60`, `120.00`, `0.00`.
8. USD sat 120 × 32.00: kâr = (32 − 32.6) × 120 = −72; Q = 0 → ortalama 0 → `0.00`, `0.00`, `-72.00`.

```json
{"table":{"columns":["kalem","tur","miktar","fiyat"],"rows":[["USD","al","100","32.00"],["USD","al","50","33.50"],["USD","sat","60","34.00"],["EUR","al","40","35.20"],["EUR","al","20","35.30"],["EUR","sat","30","36.00"],["USD","al","30","32.90"],["USD","sat","120","32.00"]]},"item_column":"kalem","side_column":"tur","in_label":"al","out_label":"sat","quantity_column":"miktar","price_column":"fiyat","avg_cost_column":"ort_maliyet","balance_qty_column":"kalan","realized_pnl_column":"kar","decimals":2}
```

```json
{"ok":true,"result":{"table":{"columns":["kalem","tur","miktar","fiyat","ort_maliyet","kalan","kar"],"rows":[["USD","al","100","32.00","32.00","100.00","0.00"],["USD","al","50","33.50","32.50","150.00","0.00"],["USD","sat","60","34.00","32.50","90.00","90.00"],["EUR","al","40","35.20","35.20","40.00","0.00"],["EUR","al","20","35.30","35.23","60.00","0.00"],["EUR","sat","30","36.00","35.23","30.00","23.00"],["USD","al","30","32.90","32.60","120.00","0.00"],["USD","sat","120","32.00","0.00","0.00","-72.00"]]}}}
```

Örnek 2, `decimals` 0, etiketler `giris` / `cikis`, sıfıra inip yeniden başlama ve tam yarı yuvarlama:

1. GBP giris 3 × 41.5: C = 41.5 → tam yarı, sıfırdan uzağa `42`; Q `3`; kâr `0`.
2. GBP cikis 3 × 40: kâr = (40 − 41.5) × 3 = −4.5 → `-5`; Q = 0 → ortalama `0`; Q `0`.
3. GBP giris 2 × 40.20: C = (0 × 0 + 2 × 40.2) / 2 = 40.2 → `40`; Q `2`; kâr `0`.

```json
{"table":{"columns":["tur","kalem","fiyat","miktar"],"rows":[["giris","GBP","41.5","3"],["cikis","GBP","40","3"],["giris","GBP","40.20","2"]]},"item_column":"kalem","side_column":"tur","in_label":"giris","out_label":"cikis","quantity_column":"miktar","price_column":"fiyat","avg_cost_column":"ort","balance_qty_column":"kalan","realized_pnl_column":"kar","decimals":0}
```

```json
{"ok":true,"result":{"table":{"columns":["tur","kalem","fiyat","miktar","ort","kalan","kar"],"rows":[["giris","GBP","41.5","3","42","3","0"],["cikis","GBP","40","3","0","0","-5"],["giris","GBP","40.20","2","40","2","0"]]}}}
```

Örnek 3, geçersiz (açığa satış): USD için 10 giriş varken 11 çıkış.

```json
{"table":{"columns":["kalem","tur","miktar","fiyat"],"rows":[["USD","al","10","32"],["USD","sat","11","33"]]},"item_column":"kalem","side_column":"tur","in_label":"al","out_label":"sat","quantity_column":"miktar","price_column":"fiyat","avg_cost_column":"ort","balance_qty_column":"kalan","realized_pnl_column":"kar","decimals":2}
```

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

Örnek 4, geçersiz (harf duyarlılığı): `in_label` `al` iken hücre `AL`.

```json
{"table":{"columns":["kalem","tur","miktar","fiyat"],"rows":[["USD","AL","10","32"]]},"item_column":"kalem","side_column":"tur","in_label":"al","out_label":"sat","quantity_column":"miktar","price_column":"fiyat","avg_cost_column":"ort","balance_qty_column":"kalan","realized_pnl_column":"kar","decimals":2}
```

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```
