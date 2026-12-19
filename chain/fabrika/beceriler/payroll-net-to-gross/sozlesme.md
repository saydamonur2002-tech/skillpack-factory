# payroll-net-to-gross 0.1.0 sözleşmesi

Görev: her satırda (bir çalışanın bir ayı) hedef net ücretten, `payroll-gross-to-net` 0.1.0 kurallarını 10^−`decimals` adımlı brüt değerleri üzerinde ikiye bölme aramasıyla tersine çözerek brüt ücreti bulur; brütü ve o brütle hesaplanan bütün bordro kalemlerini yeni sütunlar olarak en sona ekler. Kaynak: brütten nete hesabın tersi (net hedefinden ücreti "büyütme", gross-up); kamu malı başvuru olarak ABD Gelir İdaresi (IRS) Publication 15-A (Employer's Supplemental Tax Guide; çalışan payı vergilerin işverence üstlenildiği ücretin büyütülmesi kavramı) ve Publication 15 / 15-T (ABD hükümeti eserleri); arama, sayısal analizin genel ikiye bölme (bisection) yöntemidir. Tanımlar bu sözleşmenin kendi sözleriyledir; hiçbir kanun, genelge, bordro yazılımı ya da muhasebe yayınından metin, tablo ya da kod kopyalanmamıştır.

Zincirdeki yeri: `csv-table-read` → `payroll-net-to-gross` → `table-xlsx-write` (059-02). Yalnız bu ters çözüm adımını tanımlar.

Girdi: `{"table": ortak tablo, "id_column": ad, "net_column": ad, "prior_base_column": ad, "deductions": [kesinti, ...], "brackets": [dilim, ...], "stamp_rate": ondalık metin, "gross_column": ad, "base_column": ad, "cum_base_column": ad, "income_tax_column": ad, "stamp_column": ad, "computed_net_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur, başka alan yok. Dikkat: burada `net_column` girdi (hedef net) sütunudur; hesaplanan net `computed_net_column` adıyla yazılır.

## Kapsam

- Bütün oranlar, tavanlar ve dilim sınırları istekte verilir; becerinin içinde hiçbir ülkenin ya da yılın değeri yoktur.
- Kapsam dışı: `payroll-gross-to-net` sözleşmesindeki bütün kapsam dışı konular (asgari ücret istisnası, engellilik indirimi, AGİ, teşvikler, SGK prim günü hesabı, kısmi ay, işveren payları ve işveren maliyeti, kümülatif matrahın önceki aylardan türetilmesi); ayrıca birden çok aylık plan ya da yıllık net hedefi.
- Beceri hukuki, vergi ya da SGK görüşü vermez; yalnız verilen değerlerle aritmetik yapar.

## İstek alanları

`deductions`, `brackets`, `stamp_rate` ve `decimals`, `payroll-gross-to-net` 0.1.0 ile birebir aynı biçim ve kurallardadır (aşağıda tam yazılmıştır):

- `deductions`: JSON dizisi, 1–5 öğe. Her öğe tam olarak üç anahtarlı nesnedir: `{"name": ad, "rate": ondalık metin, "ceiling": ondalık metin | null}`. `ceiling` anahtarı her zaman yazılır; `null` tavansız demektir. Eksik ya da fazla anahtar geçersizdir. `name` yeni sütunun adıdır. `rate` kesir olarak oran (`"0.14"` = %14; yüzde dönüşümü yoktur), 0 ≤ rate ≤ 1. `ceiling` ≥ 0 (`"0"` kesintiyi 0 yapar).
- `brackets`: JSON dizisi, 1–10 öğe. Her öğe tam olarak `{"upto": ondalık metin | null, "rate": ondalık metin}`. Yalnız son öğenin `upto` değeri `null`'dır, ötekilerinki ondalık metindir; `upto` değerleri sayısal değerce kesin artandır ve ilki > 0'dır (`"100"` ile `"100.0"` eşittir → geçersiz). 0 ≤ rate ≤ 1; dilim oranlarının artan olması gerekmez. Tek öğeli dizi düz oranlı tarifedir.
- `stamp_rate`: ondalık metin, 0 ≤ oran ≤ 1; brüt üzerinden uygulanır.
- İstek alanlarındaki ondalık metinler JSON dizgisidir (`0.14` sayısı geçersiz, `"0.14"` geçerli) ve ondalık metin desenine uyar.
- `decimals`: JSON tam sayısı (`2.0`, `"2"`, `true` geçersiz), 0–8.
- Arama paydası: D = 1 − Σ `deductions[i].rate` − max(`brackets[j].rate`) − `stamp_rate` (kesin). D ≤ 0 ise girdi geçersizdir. Bu, oranların birleşiminin 1'e ulaştığı ya da aştığı durumdur: arama üst sınırı tanımlanamaz ve netin (yuvarlamadan önce bile) brütle artacağı garanti edilemez; beceri bu durumda brüt aramaz. D > 0 iken yuvarlamasız net brütle kesin artandır (eğimi en az D'dir).
- Bütün istek alanları, D kuralı ve adlar satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır; eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`id_column`, `net_column`, `prior_base_column`) tabloda bulunur ve birbirinden farklıdır.
- Yeni sütunlar (`gross_column`, her kesintinin `name` değeri, `base_column`, `cum_base_column`, `income_tax_column`, `stamp_column`, `computed_net_column`) tabloda bulunmaz ve hepsi birbirinden farklıdır.

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre (adı geçmeyen sütunlarda da) JSON dizgisi.
- Kimlik hücresi boş olamaz (`""` geçersiz); kırpılmaz, harf duyarlıdır, yalnız boşluktan oluşan hücre geçerli bir kimliktir. Kimlik yinelenebilir; her satır ötekilerden bağımsız hesaplanır. Kimlik hesaba katılmaz.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boş hücre, boşluk, `+`, virgül, yüzde işareti ve üs gösterimi geçersizdir.
- Hedef net H: ondalık metin, H ≥ 0. H'nin 10^−`decimals` katı olması gerekmez (`decimals` 2 iken `"715.015"` geçerlidir; Örnek 1, N3).
- Önceki kümülatif matrah P: ondalık metin, P ≥ 0 ve değerce 10^−`decimals` katı (`payroll-gross-to-net` ile aynı kural).
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve olduğu gibi kopyalanır.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) ve tam sayılarla yapılır; kayan nokta yoktur. a = 10^−`decimals` (birim), n = kesinti sayısı.

- y(x): x'in `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışı.
- V(x), x ≥ 0: k dilim için alt sınırlar A₁ = 0, Aⱼ = `upto`ⱼ₋₁, üst sınırlar Üⱼ = `upto`ⱼ (son dilimde sonsuz); V(x) = Σⱼ rateⱼ × max(0, min(x, Üⱼ) − Aⱼ), kesin.
- Bordro fonksiyonu: k ≥ 0 tam sayısı için B = k × a brütüyle `payroll-gross-to-net` 0.1.0'ın hesabı aynen uygulanır: her kesinti ayrı ayrı Kᵢ = y(rateᵢ × min(B, ceilingᵢ)) (tavansızda y(rateᵢ × B)); M = B − ΣKᵢ (yuvarlanmış kesintilerden, kesin); KM = P + M; GV = y(V(KM) − V(P)) (fark kesin hesaplanır, bir kez yuvarlanır); DV = y(B × `stamp_rate`); N = B − ΣKᵢ − GV − DV (yuvarlanmış kalemlerden, kesin, ayrıca yuvarlanmaz).
- Kabul: k kabul edilir ⇔ M ≥ 0 ve N ≥ H. M < 0 ise GV, DV ve N hesaplanmaz ve aday kabul edilmez (`payroll-gross-to-net`'te geçersiz olacağı için); bu, satırı geçersiz yapmaz.
- Amaç: brüt, kabul edilen en küçük k'nin k × a değeridir. Hesaplanan net brütle azalmıyorsa aşağıdaki ikiye bölme tam bu değeri bulur.
- İkiye bölme (bağlayıcı işlem):
  1. k = 0 kabul ediliyorsa sonuç k = 0'dır (bu yalnız H = 0 iken olur).
  2. Değilse lo = 0, hi = ⌈(H + (n + 2) × a) / (D × a)⌉ (kesin tavan, tam sayı). Bu hi her zaman kabul edilir: kesintiler en çok Σrate × B, vergi en çok max dilim oranı × M, damga `stamp_rate` × B'dir ve her yuvarlama en çok a/2 ekler; bu yüzden N ≥ D × B − (n/2 + 1) × a > H ve M > 0 olur. (n + 2) × a payı bu yuvarlama payını karşılamak içindir.
  3. hi − lo > 1 oldukça: m = ⌊(lo + hi) / 2⌋; m kabul ediliyorsa hi = m, değilse lo = m.
  4. Sonuç k = hi; brüt = k × a.
- Bulunan k için her zaman: k kabul edilir ve (k = 0 ya da k − 1 kabul edilmez).
- Yuvarlama kaynaklı yerel düşüş: D > 0 iken bile, kalemler ayrı ayrı yuvarlandığından brüt bir birim artınca hesaplanan net bir ya da birkaç birim düşebilir (ör. bir kesinti ve vergi aynı adımda yukarı yuvarlanır). Bu durumda kabul edilen daha küçük bir brüt bulunabilir ve ikiye bölme onu bulmayabilir. Beceri bunu geçersiz saymaz ve geriye tarama yapmaz; bağlayıcı sonuç yukarıdaki ikiye bölmenin sonucudur (Örnek 2: kabul edilen en küçük brüt 66, sonuç 69).
- Hesaplanan net hedefe eşit ya da ondan büyüktür; tam eşitlik garanti değildir (ör. hedefin `decimals`'tan fazla kesir basamağı varsa; Örnek 1, N3). Hesaplanan net `computed_net_column` sütununa yazılır.
- Yazım: brüt ve bütün kalemler `payroll-gross-to-net` ile aynı biçimde, her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz; negatif sıfır yazılmaz. Bulunan brütte bütün değerler ≥ 0'dır.
- Sonuç sınırı: yazılacak herhangi bir değerin (brüt dahil) tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. Aramadaki ara adaylar yazılmaz ve bu sınıra bağlı değildir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla; sonra `gross_column`; sonra kesinti sütunları `deductions` sırasıyla; sonra `base_column`, `cum_base_column`, `income_tax_column`, `stamp_column`, `computed_net_column`.
- Bulunan brüt aynı istekle `payroll-gross-to-net`'e verilirse aynı kalem değerleri çıkar (yeni sütunlar aynı adlarla, aynı değerlerle).
- Satır sırası girdiyle aynıdır; girdi hücreleri bayt bayt değişmeden kopyalanır.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır; istek alanları, D kuralı ve adlar yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, yinelenen JSON anahtarı ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

Örneklerdeki oranlar, tavanlar ve dilimler yalnız örnektir; hiçbir ülkenin ya da yılın gerçek değerlerini yansıtmaz.

### Örnek 1: `payroll-gross-to-net` Örnek 1'in tersi, hedeften büyük net

Girdi:

```json
{"table":{"columns":["calisan","hedef_net","onceki_matrah"],"rows":[["N1","21450","0"],["N2","20675","90000"],["N3","715.015","0"],["N4","0","5000"]]},"id_column":"calisan","net_column":"hedef_net","prior_base_column":"onceki_matrah","deductions":[{"name":"sgk_isci","rate":"0.14","ceiling":"120000"},{"name":"issizlik_isci","rate":"0.01","ceiling":"120000"}],"brackets":[{"upto":"100000","rate":"0.15"},{"upto":"250000","rate":"0.20"},{"upto":null,"rate":"0.27"}],"stamp_rate":"0.0075","gross_column":"brut","base_column":"gv_matrahi","cum_base_column":"kumulatif_matrah","income_tax_column":"gelir_vergisi","stamp_column":"damga_vergisi","computed_net_column":"hesaplanan_net","decimals":2}
```

D = 1 − 0.15 − 0.27 − 0.0075 = 0.5725; a = 0.01; n = 2; D × a = 0.005725.

Hesap:

- N1: hi = ⌈(21450 + 0.04) / 0.005725⌉ = ⌈3746731.004…⌉ = 3746732. Arama k = 3000000'de durur: brüt 30000.00 → kesintiler 4200.00 ve 300.00, matrah 25500.00, vergi 3825.00, damga 225.00, net `21450.00` ≥ 21450 (kabul). k − 1 (29999.99): 4199.9986 → 4200.00, 299.9999 → 300.00, matrah 25499.99, vergi 3824.9985 → 3825.00, damga 224.999925 → 225.00, net 21449.99 < 21450 (kabul değil).
- N2: hi = ⌈20675.04 / 0.005725⌉ = 3611361. Sonuç brüt 30000.00 (dilim geçişli ay; kalemler `payroll-gross-to-net` Örnek 1 C2 ile aynı); 29999.99'da net 20674.99 < 20675.
- N3: hi = ⌈715.055 / 0.005725⌉ = ⌈124900.4…⌉ = 124901. Sonuç brüt 1000.02, net `715.02` > 715.015 (hedeften 0.005 büyük). 1000.01'de: 140.0014 → 140.00, 10.0001 → 10.00, matrah 850.01, vergi 127.5015 → 127.50, damga 7.500075 → 7.50, net 715.01 < 715.015.
- N4: H = 0; k = 0 kabul edilir (bütün kalemler 0, net 0 ≥ 0); brüt `0.00`, kümülatif matrah 5000.00.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["calisan","hedef_net","onceki_matrah","brut","sgk_isci","issizlik_isci","gv_matrahi","kumulatif_matrah","gelir_vergisi","damga_vergisi","hesaplanan_net"],"rows":[["N1","21450","0","30000.00","4200.00","300.00","25500.00","25500.00","3825.00","225.00","21450.00"],["N2","20675","90000","30000.00","4200.00","300.00","25500.00","115500.00","4600.00","225.00","20675.00"],["N3","715.015","0","1000.02","140.00","10.00","850.02","850.02","127.50","7.50","715.02"],["N4","0","5000","0.00","0.00","0.00","0.00","5000.00","0.00","0.00","0.00"]]}}}
```

### Örnek 2: yuvarlama kaynaklı yerel düşüş, adım adım ikiye bölme (`decimals` 0)

Girdi:

```json
{"table":{"columns":["sicil","hedef","onceki"],"rows":[["Y1","48","0"]]},"id_column":"sicil","net_column":"hedef","prior_base_column":"onceki","deductions":[{"name":"k1","rate":"0.14","ceiling":null},{"name":"k2","rate":"0.01","ceiling":null}],"brackets":[{"upto":"100","rate":"0.15"},{"upto":null,"rate":"0.2"}],"stamp_rate":"0.0075","gross_column":"brut","base_column":"matrah","cum_base_column":"kum","income_tax_column":"gv","stamp_column":"dv","computed_net_column":"net","decimals":0}
```

D = 1 − 0.15 − 0.2 − 0.0075 = 0.6425; a = 1; n = 2; hi = ⌈(48 + 4) / 0.6425⌉ = ⌈80.93…⌉ = 81.

Brüt B için kalemler (K₁ = y(0.14B), K₂ = y(0.01B), M, GV = y(V(M)), DV = y(0.0075B), N):

| B | K₁ | K₂ | M | GV | DV | N |
| --- | --- | --- | --- | --- | --- | --- |
| 40 | 5.6 → 6 | 0.4 → 0 | 34 | 5.1 → 5 | 0.3 → 0 | 29 |
| 60 | 8.4 → 8 | 0.6 → 1 | 51 | 7.65 → 8 | 0.45 → 0 | 43 |
| 65 | 9.1 → 9 | 0.65 → 1 | 55 | 8.25 → 8 | 0.4875 → 0 | 47 |
| 66 | 9.24 → 9 | 0.66 → 1 | 56 | 8.4 → 8 | 0.495 → 0 | 48 |
| 67 | 9.38 → 9 | 0.67 → 1 | 57 | 8.55 → 9 | 0.5025 → 1 | 47 |
| 68 | 9.52 → 10 | 0.68 → 1 | 57 | 8.55 → 9 | 0.51 → 1 | 47 |
| 69 | 9.66 → 10 | 0.69 → 1 | 58 | 8.7 → 9 | 0.5175 → 1 | 48 |
| 70 | 9.8 → 10 | 0.7 → 1 | 59 | 8.85 → 9 | 0.525 → 1 | 49 |

Arama: (lo, hi) = (0, 81) → m = 40, N 29 < 48 → lo = 40 → m = 60, 43 → lo = 60 → m = 70, 49 → hi = 70 → m = 65, 47 → lo = 65 → m = 67, 47 → lo = 67 → m = 68, 47 → lo = 68 → m = 69, 48 → hi = 69 → hi − lo = 1, sonuç 69.

Net 66'da 48, 67 ve 68'de 47'dir (yerel düşüş). Kabul edilen en küçük brüt 66 olduğu hâlde bağlayıcı sonuç ikiye bölmenin bulduğu 69'dur.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["sicil","hedef","onceki","brut","k1","k2","matrah","kum","gv","dv","net"],"rows":[["Y1","48","0","69","10","1","58","58","9","1","48"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 2'nin isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["sicil","hedef","onceki","brut","k1","k2","matrah","kum","gv","dv","net"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Kesinti oranları `"0.5"` ve `"0.3"`, tek dilim oranı `"0.2"`, `stamp_rate` `"0"`: D = 0; satır olmasa da.
- Hedef net hücresi `"-1"`, `""` ya da `"1e3"`; önceki matrah `"0.005"` (`decimals` 2).
- Örnek 1'de `gross_column` `"hedef_net"` (tabloda var) ya da `computed_net_column` ile `base_column` aynı ad; bir kesintinin adı `"brut"`.
- `net_column` ile `prior_base_column` aynı ad; `net_column` tabloda yok.
- `deductions` ya da `brackets` yukarıdaki kurallara uymuyor (ör. `ceiling` anahtarı yok, son dilimde `upto` metin); `decimals` `9`.
- Bulunan brütün ya da bir kalemin tam kısmı 32 basamağı aşıyor (ör. D çok küçük ve hedef çok büyük).
