# market-basket-pairs 0.1.0 sözleşmesi

Görev: fiş satırları tablosundan, birlikte satın alınan her sırasız ürün çifti için birlikte görülme sayısını, desteği, iki yöndeki güveni ve kaldıracı (lift) hesaplayıp yeni bir tablo olarak döndürür. Kaynak: birliktelik kuralı ölçülerinin kamuya açık genel tanımları; destek ve güven Agrawal, Imieliński ve Swami (1993, büyük veri tabanlarında ürün kümeleri arasında birliktelik kuralları), kaldıraç Brin, Motwani, Ullman ve Tsur (1997, orada "interest" adıyla). Tanımlar burada kendi sözlerimizle yazılmıştır; hiçbir yayından ya da yazılımdan metin, tablo veya kod alınmamıştır. Bu sözleşmede "kaldıraç" yalnız lift demektir; literatürdeki "leverage" (s(AB) − s(A)·s(B)) ölçüsü değildir ve hesaplanmaz.

Girdi: `{"table": ortak tablo, "transaction_column": ad, "item_column": ad, "min_count": tam sayı, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunlu, başka alan yok; `transaction_column` ile `item_column` farklı adlardır.

## Tablo ve hücreler

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`, yalnız bu iki alan. Sütun adları boş olmayan ve birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- `transaction_column` ve `item_column` tabloda bulunur; sütun adı eşleşmesi birebir dizgi eşitliğidir (harf duyarlı, kırpmasız). Bu iki koşul satır olmasa da denetlenir.
- Fiş hücresi (`transaction_column`) ve ürün hücresi (`item_column`) boş (`""`) olamaz ve yalnız boşluk karakterlerinden oluşamaz; boşluk karakteri, paketin sabitlenmiş Python sürümünde `str.isspace()` doğru dönen karakterdir (boşluk, sekme, satır sonları, U+00A0, U+3000 gibi). Böyle tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Fiş ve ürün değerleri birebir dizgi eşitliğiyle karşılaştırılır: kırpma, harf katlama ve Unicode normalleştirmesi yoktur. `"süt"`, `"Süt"` ve `" süt"` üç ayrı üründür; `"T1"` ile `"t1"` iki ayrı fiştir. Hücre içeriği başta ya da sonda boşluk taşıyabilir (yalnız boşluktan oluşmadıkça geçerlidir) ve çıkışa birebir yazılır.
- Adı geçmeyen sütunlar (ör. miktar, fiyat, tarih) hiç denetlenmez: boş olabilir, ondalık olmak zorunda değildir ve hesaba girmez. Miktar sütunu yoktur; varsa da etkisizdir.
- Bir fişin satırları tabloda ardışık olmak zorunda değildir; aynı fiş değerini taşıyan bütün satırlar tek fiştir. Aynı (fiş, ürün) ikilisinin yinelenen satırları geçersiz değildir ve bir kez sayılır.

## Parametreler

- `min_count`: JSON tam sayı yazımı (kesir ya da üs yok; `2.0`, `2e0`, `"2"`, `true` geçersiz), ≥ 1. Kendi üst sınırı yoktur; hiçbir çiftin ulaşamayacağı kadar büyükse sonuç satırsızdır. Satır olmasa da doğrulanır.
- `decimals`: JSON tam sayı yazımı, 0 ≤ `decimals` ≤ 8. Satır olmasa da doğrulanır.

## Hesap

- T = tablodaki farklı fiş değerlerinin sayısı.
- Her fiş için ürün kümesi = o fişin satırlarındaki farklı ürün değerleri. n_X = ürün kümesinde X bulunan fiş sayısı. Tek ürünlü fiş T'ye ve n_X'e katılır, çift üretmez.
- Sırasız çift {A, B}: A ≠ B ve A < B; sıra Unicode kod noktası dizilerinin sözlük sırasıdır (Python `str` karşılaştırması; UTF-16 kod birimi sırası ya da yerel ayara bağlı sıralama değildir; biri ötekinin öneki ise kısa olan öncedir). n_AB = ürün kümesinde hem A hem B bulunan fiş sayısı. Yalnız n_AB ≥ 1 olan çiftler adaydır; n_AB ≥ `min_count` olanlar yazılır.
- Ölçüler, kesin kesir (Fraction) olarak:
  - `support` = n_AB / T
  - `confidence_a_b` = n_AB / n_A (A'yı içeren fişlerde B'nin de bulunma oranı)
  - `confidence_b_a` = n_AB / n_B
  - `lift` = n_AB × T / (n_A × n_B)
  Her ölçü bu tanımdan doğrudan hesaplanır; yuvarlanmış başka bir ölçüden türetilmez. Bütün paydalar ≥ 1'dir (yazılan her çiftte n_A, n_B, T ≥ 1), sıfıra bölme oluşmaz.
- Yuvarlama yalnız son adımda: kesin değer x ≥ 0 için yazılan değer ⌊x × 10^`decimals` + 1/2⌋ / 10^`decimals` (`half_up`, tam yarıda yukarı: 0.625 → `decimals` 2 ile `0.63`, 1.25 → `decimals` 1 ile `1.3`). Dört ölçü de aynı `decimals` ile yazılır ve her zaman tam `decimals` kesir basamağı taşır (`1` → `decimals` 4 ile `1.0000`); `decimals` 0 ise nokta yazılmaz (`1.25` → `1`, `0.5` → `1`). Değerler pozitif olduğundan `-0` oluşmaz; çok küçük bir oran `0.00` gibi sıfıra yuvarlanabilir ve böyle yazılır.
- `pair_count` = n_AB, başında sıfır olmayan ondalıksız tam sayı metni (`"3"`).
- Kayan nokta kullanılmaz; hesap Fraction ya da tam sayı aritmetiğidir.
- Sınır: support ve güvenler ≤ 1, lift ≤ T; T girdi bayt sınırıyla (65.536) sınırlı olduğundan sonuç ortak ondalık desenin 32 tam basamağını aşamaz. Yine de desen dışına çıkan bir çıkış değeri INVALID_INPUT sayılır.

## Çıkış

- Çıkış yeni bir tablodur; girdi sütunları taşınmaz. Sütunlar bu sırayla: `item_a`, `item_b`, `pair_count`, `support`, `confidence_a_b`, `confidence_b_a`, `lift`. Girdi tablosunda bu adlarda sütun bulunması ya da `transaction_column`/`item_column` adının bunlardan biri olması sorun değildir.
- Satır sırası: `pair_count` sayısal değerce azalan; eşitlikte `item_a` artan, sonra `item_b` artan (kod noktası sırası). (A, B) ikilisi benzersiz olduğundan sıra tamdır.
- Üst sınır: yazılacak çift sayısı (`min_count` süzgecinden sonra) en çok 10.000'dir; 10.000 geçerli, 10.001 ve üstü INVALID_INPUT. `min_count` altında kalan aday çiftler bu sayıya girmez.
- Satırsız girdi tablosu (T = 0) ya da `min_count`'u karşılayan çift olmaması (ör. bütün fişler tek ürünlü) geçerlidir: yedi çıkış sütun adını taşıyan satırsız tablo döner.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0. Bütün hücreler metindir. Yanıt standart §5.2 gereği JCS baytları ve tek LF ile yazılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç); bütün çıkış ölçüleri buna uyar.

## Kapsam dışı

Üç ve daha çok ürünlü kümeler (itemset), kural madenciliği (yönlü kural üretimi, güven ya da destek eşiğiyle kural seçimi, Apriori budaması), oranla verilen destek eşiği (eşik yalnız mutlak sayı `min_count`), miktar ya da tutarla ağırlıklandırma, zaman ya da sıra örüntüleri (ardışık satın alma), müşteri düzeyinde gruplama ve leverage, conviction gibi başka ölçüler kapsam dışıdır. Zincirde girdi `csv-table-read`'den gelir; çıktı doğrudan `table-xlsx-write`'a ya da `table-sort-rows`, `table-threshold-flag` gibi ortak tablo becerilerine verilebilir.

## Hata

- Şemaya ya da bu sözleşmedeki herhangi bir koşula uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bütün geçersizlik durumları aynı yanıtı verdiğinden denetim sırası sonucu değiştirmez.
- Geçersiz durumların tam listesi: eksik ya da fazla alan; `table` ortak tablo değil (sütun adı boş/yinelenen, satır genişliği farklı, metin olmayan hücre, `columns`/`rows` dışında alan); `transaction_column` ya da `item_column` metin değil, tabloda yok ya da ikisi aynı; boş ya da yalnız boşluklu fiş veya ürün hücresi; `min_count` tam sayı yazımı değil ya da < 1; `decimals` tam sayı yazımı değil ya da 0–8 dışında; yazılacak çift sayısı > 10.000; desen dışı çıkış değeri.

## Elle hesaplanmış örnekler

Ortak girdi tablosu (örnek 1 ve 2), `qty` sütunu denetlenmez ve hesaba girmez; T4'te `milk` iki kez geçer ve bir kez sayılır:

```json
{"columns":["receipt","product","qty"],"rows":[
 ["T1","milk","2"],["T1","bread","1"],["T1","eggs","12"],
 ["T2","milk","1"],["T2","bread","1"],
 ["T3","bread","1"],["T3","cheese","1"],
 ["T4","milk","1"],["T4","bread","2"],["T4","cheese","1"],["T4","milk","1"],
 ["T5","eggs","6"]]}
```

Ara değerler: T = 5. Ürün kümeleri: T1 {bread, eggs, milk}, T2 {bread, milk}, T3 {bread, cheese}, T4 {bread, cheese, milk}, T5 {eggs}. n_bread = 4, n_milk = 3, n_eggs = 2, n_cheese = 2. Çiftler: (bread, milk) 3 [T1, T2, T4]; (bread, cheese) 2 [T3, T4]; (bread, eggs) 1 [T1]; (cheese, milk) 1 [T4]; (eggs, milk) 1 [T1].

Kesin değerler:

| çift | support | conf_a_b | conf_b_a | lift |
| --- | --- | --- | --- | --- |
| bread, milk | 3/5 | 3/4 | 3/3 | 15/12 = 5/4 |
| bread, cheese | 2/5 | 2/4 | 2/2 | 10/8 = 5/4 |
| bread, eggs | 1/5 | 1/4 | 1/2 | 5/8 |
| cheese, milk | 1/5 | 1/2 | 1/3 | 5/6 |
| eggs, milk | 1/5 | 1/2 | 1/3 | 5/6 |

### Örnek 1: `min_count` 1, `decimals` 4

Girdi: `{"table": <yukarıdaki tablo>, "transaction_column":"receipt", "item_column":"product", "min_count":1, "decimals":4}`

Çıktı (çıkış 0); sayı 1 olan üç çift `item_a` artan sırada (bread < cheese < eggs); 1/3 → `0.3333`, 5/6 → `0.8333`, 5/8 → `0.6250`:

```json
{"ok":true,"result":{"table":{"columns":["item_a","item_b","pair_count","support","confidence_a_b","confidence_b_a","lift"],"rows":[
 ["bread","milk","3","0.6000","0.7500","1.0000","1.2500"],
 ["bread","cheese","2","0.4000","0.5000","1.0000","1.2500"],
 ["bread","eggs","1","0.2000","0.2500","0.5000","0.6250"],
 ["cheese","milk","1","0.2000","0.5000","0.3333","0.8333"],
 ["eggs","milk","1","0.2000","0.5000","0.3333","0.8333"]]}}}
```

### Örnek 2: `min_count` 2, `decimals` 1 (half_up tam yarı)

Girdi: aynı tablo, `"min_count":2`, `"decimals":1`. Yalnız n_AB ≥ 2 olan iki çift kalır. 3/4 = 0.75 → `0.8`; 5/4 = 1.25 → `1.3` (half_even olsaydı `1.2` olurdu; burada `1.3` doğrudur):

```json
{"ok":true,"result":{"table":{"columns":["item_a","item_b","pair_count","support","confidence_a_b","confidence_b_a","lift"],"rows":[
 ["bread","milk","3","0.6","0.8","1.0","1.3"],
 ["bread","cheese","2","0.4","0.5","1.0","1.3"]]}}}
```

### Örnek 3: harf duyarlılığı ve kod noktası sırası, `min_count` 1, `decimals` 2

Girdi:

```json
{"table":{"columns":["fis","urun"],"rows":[["F1","süt"],["F1","Süt"],["F2","süt"],["F2","Zeytin"],["F3","Zeytin"],["F3","süt"]]},
 "transaction_column":"fis","item_column":"urun","min_count":1,"decimals":2}
```

T = 3; `"süt"` ile `"Süt"` ayrı ürünlerdir. Kod noktası sırası: `"Süt"` (S = U+0053) < `"Zeytin"` (Z = U+005A) < `"süt"` (s = U+0073). n_süt = 3, n_Süt = 1, n_Zeytin = 2. Çiftler: (Zeytin, süt) 2 [F2, F3]; (Süt, süt) 1 [F1].
(Zeytin, süt): support 2/3 → `0.67`, conf_a_b 2/2 → `1.00`, conf_b_a 2/3 → `0.67`, lift 2×3/(2×3) = 1 → `1.00`.
(Süt, süt): support 1/3 → `0.33`, conf_a_b 1/1 → `1.00`, conf_b_a 1/3 → `0.33`, lift 1×3/(1×3) = 1 → `1.00`.

```json
{"ok":true,"result":{"table":{"columns":["item_a","item_b","pair_count","support","confidence_a_b","confidence_b_a","lift"],"rows":[
 ["Zeytin","süt","2","0.67","1.00","0.67","1.00"],
 ["Süt","süt","1","0.33","1.00","0.33","1.00"]]}}}
```

### Örnek 4: satırsız tablo ve çiftsiz sonuç

`{"table":{"columns":["receipt","product"],"rows":[]},"transaction_column":"receipt","item_column":"product","min_count":1,"decimals":2}` ve `{"table":{"columns":["receipt","product"],"rows":[["T1","milk"],["T2","bread"]]},"transaction_column":"receipt","item_column":"product","min_count":1,"decimals":2}` (iki fiş de tek ürünlü) ikisi de:

```json
{"ok":true,"result":{"table":{"columns":["item_a","item_b","pair_count","support","confidence_a_b","confidence_b_a","lift"],"rows":[]}}}
```

### Örnek 5: geçersiz girdiler

Her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Örnek 4'ün ikinci girdisinde `["T2","bread"]` yerine `["T2","  "]` (yalnız boşluklu ürün hücresi).
- Aynı girdide `"min_count":0`, ya da `"min_count":1.0`.
- Satırsız tabloda `"decimals":9` (satır olmasa da doğrulanır).
- `"item_column":"Product"` (tabloda `product` var; ad eşleşmesi harf duyarlı).
- `"transaction_column":"receipt","item_column":"receipt"` (aynı sütun).
