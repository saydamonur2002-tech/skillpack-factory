# spc-xbar-r-limits 0.1.0 sözleşmesi

Görev: her satırı bir alt grup olan tabloda, adı verilen ölçüm sütunlarından her alt grubun ortalamasını (x̄) ve açıklığını (R), bütün alt gruplardan X̄ kartı ve R kartı kontrol limitlerini hesaplar ve sonuçları sabit adlı yeni sütunlar olarak tablonun sonuna ekler. Kaynak: NIST/SEMATECH e-Handbook of Statistical Methods, §6.3.2.1 "Shewhart X-bar and R and S Control Charts" (ABD Ticaret Bakanlığı, NIST; ABD hükümeti eseri, kamu malı): X̄ kartı CL = x̄̄, UCL/LCL = x̄̄ ± A2·R̄; R kartı CL = R̄, UCL = D4·R̄, LCL = D3·R̄. Sabitler normal dağılımdan alınan n örneğin açıklık dağılımına (d2, d3) dayanır: A2 = 3/(d2·√n), D3 = max(0, 1 − 3·d3/d2), D4 = 1 + 3·d3/d2. Bölüm numarası ve sabit tablosu bu oturumda ağ olmadığı için kaynakta hane hane doğrulanamadı (aşağıdaki nota bakın); bağlayıcı olan bu sözleşmedeki tablodur.

Girdi: `{"table": ortak tablo, "measurement_columns": [ad, ...], "decimals": 0–8 tam sayı}`; üç alan da zorunludur; başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

Kapsam: yalnız x̄, R ve limit hesabı. Limit dışı alt grupların işaretlenmesi (`low`/`high`/`ok`) bu becerinin işi değildir; zincirde sonraki adım table-threshold-flag'dir (bkz. "Zincir bağlantısı"). S kartı, bireysel (I-MR) kart, run/Nelson kuralları, aşama (faz) ayrımı, limit dışı alt grupları atıp limitleri yeniden hesaplama ve hedef (standart verilmiş) değerlerle limit kapsam dışıdır.

## Girdi değerleri

- `measurement_columns`: JSON dizisi; öğeleri metin; öğe sayısı n, 2 ≤ n ≤ 10; öğeler birbirinden farklı (birebir dizgi eşitliği) ve her biri tabloda var olan bir sütun adı. Alt grup büyüklüğü n bu sayıdır; her satırda n ölçüm vardır (eksik ölçümlü alt grup desteklenmez). Adların dizideki sırası sonucu değiştirmez.
- Ölçüm hücreleri ondalık metindir; negatif değer ve sıfır geçerlidir (sapma ölçümleri). Boş hücre (`""`), boşluklu hücre ve desene uymayan hücre geçersizdir.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8.
- Alt grup sayısı k = satır sayısıdır; k ≥ 2 olmalıdır. k < 2 (satırsız tablo ve tek satırlı tablo dahil) INVALID_INPUT'tur. Not: limit kurmak için yaygın öneri 20–25 alt gruptur; beceri bunu zorlamaz, yalnız k ≥ 2 alt sınırını uygular.
- Satırların anahtarı yoktur: her satır kendi alt grubudur, tablo sırasıyla; aynı değerleri taşıyan iki satır iki ayrı alt gruptur (yinelenen anahtar denetimi yapılmaz, çünkü anahtar sütunu yoktur).

## Sabitler (bağlayıcı, kesin sayı)

| n | A2 | D3 | D4 |
|---|---|---|---|
| 2 | 1.880 | 0 | 3.267 |
| 3 | 1.023 | 0 | 2.574 |
| 4 | 0.729 | 0 | 2.282 |
| 5 | 0.577 | 0 | 2.114 |
| 6 | 0.483 | 0 | 2.004 |
| 7 | 0.419 | 0.076 | 1.924 |
| 8 | 0.373 | 0.136 | 1.864 |
| 9 | 0.337 | 0.184 | 1.816 |
| 10 | 0.308 | 0.223 | 1.777 |

- Bu değerler hesapta tam olarak yazıldığı gibi kesin ondalık sayıdır (A2 = 1.880 tam olarak 1880/1000'dir; yaklaşık değer değildir, d2/d3'ten yeniden türetilmez). n ≤ 6 için D3 tam olarak 0'dır (tablolarda "—" ya da "0" yazılan yer).
- Doğrulama notu: tablo, yaygın SPC tablolarında basılan 3 ondalıklı değerlerdir; kamu malı bir yayındaki tabloyla bu oturumda karşılaştırılamadı. Bu oturumda d2 ve d3 sayısal integralle (normal dağılım açıklığının beklenen değeri ve standart sapması) yeniden hesaplandı ve formüllerden 3 ondalığa yuvarlanan değerler bütün hücrelerde tabloyla uyuştu; iki istisna vardır: D4(n=3) sayısal olarak 2.5746 çıkar (3 ondalıkta 2.575; bazı tablolar 2.575 basar) ve D4(n=5) 2.1145 çıkar (bazı tablolar 2.115 basar). Bu sözleşme yaygın basılı değerleri, 2.574 ve 2.114'ü, bağlayıcı olarak sabitler.

## Hesap

Bütün ara değerler kesin kesirdir (Python `fractions.Fraction` ya da eşdeğeri); kayan nokta, `math` modülü ve sınırlı duyarlıklı ara yuvarlama YASAKTIR. Karekök yoktur.

- Alt grup i (satır i), ölçümler x_i1 … x_in: x̄_i = (x_i1 + … + x_in) / n; R_i = en büyük ölçüm − en küçük ölçüm (sayısal değerle).
- x̄̄ = (x̄_1 + … + x̄_k) / k; R̄ = (R_1 + … + R_k) / k.
- X̄ kartı: `xbar_cl` = x̄̄; `xbar_ucl` = x̄̄ + A2·R̄; `xbar_lcl` = x̄̄ − A2·R̄ (negatif olabilir; kırpılmaz).
- R kartı: `r_cl` = R̄; `r_ucl` = D4·R̄; `r_lcl` = D3·R̄ (n ≤ 6 için 0).
- `xbar_out`: kesin x̄_i > kesin `xbar_ucl` ya da kesin x̄_i < kesin `xbar_lcl` ise `1`, değilse `0`. `r_out`: kesin R_i > kesin `r_ucl` ya da kesin R_i < kesin `r_lcl` ise `1`, değilse `0`. Limite tam eşit değer içeridedir (`0`). Karşılaştırma yuvarlanmamış kesin değerlerle yapılır; yazılı (yuvarlanmış) değerler karar için kullanılmaz.
- R̄ = 0 (her alt grupta bütün ölçümler eşit) geçerlidir: limitler çöker (`xbar_ucl` = `xbar_lcl` = x̄̄, `r_ucl` = `r_lcl` = 0) ve x̄_i ≠ x̄̄ olan her alt grup `xbar_out` = `1` olur. Bu durum reddedilmez.

## Yazım

- `xbar`, `range`, `xbar_cl`, `xbar_ucl`, `xbar_lcl`, `r_cl`, `r_ucl`, `r_lcl`: her biri kendi kesin değerinden doğrudan, tek adımda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `2.5`→`3`, `-2.5`→`-3`, `0.125`→`0.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `decimals` 3 ise sıfır `0.000`). Yuvarlanmış ara değerden yeniden hesap yapılmaz (ör. `xbar_ucl`, yazılı `xbar_cl`'ye yazılı bir sayı eklenerek bulunmaz).
- Negatif sıfır yazılmaz: sıfıra yuvarlanan negatif değer `0`, `0.00` gibi işaretsiz yazılır.
- `xbar_out`, `r_out`: ondalıksız tam sayı metni `1` ya da `0`.
- Yazılacak (yuvarlanmış) bir değer 32 tam basamağı aşarsa (ör. `-9…` ile `9…` 32 basamaklı ölçümlerin açıklığı) girdi geçersizdir (INVALID_INPUT).

## Çıkış

- Girdi sütunları, sırası ve satır sırası aynen korunur; satır sayısı değişmez. Sona sırasıyla bu 10 sabit adlı sütun eklenir: `xbar`, `range`, `xbar_cl`, `xbar_ucl`, `xbar_lcl`, `r_cl`, `r_ucl`, `r_lcl`, `xbar_out`, `r_out`.
- Limit sütunları (`xbar_cl` … `r_lcl`) bütün satırlarda aynı değeri taşır (tek tablo çıkışı için her satıra yinelenir).
- Bu 10 addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `XBAR` farklı bir addır ve sorun değildir).
- Adı `measurement_columns` içinde geçmeyen sütunlar denetlenmez; hücreleri (boş ya da sayısal olmayan dahil) aynen taşınır. Yalnız ortak tablo gereği metin olmaları gerekir.

## Zincir bağlantısı (014-01: csv-table-read → spc-xbar-r-limits → table-threshold-flag → table-xlsx-write)

table-threshold-flag yalnız sabit `lower`/`upper` eşik alır; limitler ise veriden hesaplandığı için sabit değildir. Bu yüzden beceri, limit dışılığı kesin değerlerle önceden `0`/`1` sütununa çevirir ve sabit eşikle işaretlemeyi mümkün kılar: X̄ kartı için table-threshold-flag `{"column": "xbar_out", "upper": "0", "output_column": <ad>}` ile çağrılır; `1` → `high` (limit dışı), `0` → `ok`. R kartı için aynı çağrı `r_out` ile yapılır (ikinci bir table-threshold-flag adımı). İşaretli fark sütunları (x̄ − UCL, LCL − x̄) bilinçli olarak üretilmez: yuvarlanmış fark, limitin çok az dışındaki bir alt grubu `0`'a yuvarlayıp kaçırabilir; `0`/`1` sütunu kesin karşılaştırmadan geldiği için bu kayıp yoktur. `low`/`high`/`ok` etiketinin kendisini bu beceri yazmaz.

## Sınırlar ve geçersiz durumlar

- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve `measurement_columns` içinde de birebir eşleşir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). `+5`, `5.`, `.5`, `1e3`, `1,5`, `" 5"` geçersizdir.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Geçersiz: alanlardan birinin eksikliği ya da fazlası; `measurement_columns` dizi değil, boş, 1 öğeli ya da 10'dan çok öğeli, metin olmayan öğeli, yinelenen öğeli ya da tabloda olmayan adlı; `decimals` aralık ya da tip dışı; k < 2; ölçüm hücresi desene uymuyor; sabit çıkış adlarından biri tabloda var; yazılacak değer 32 tam basamağı aşıyor.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde ve süreçte bayt bayt aynı çıktıyı verir; sonuç saat, yerel ayar, ortam değişkeni ya da girdideki JSON anahtar sırasına bağlı değildir.

## Elle hesaplanmış örnekler

Örnek 1 (n = 2, k = 5, `decimals` 2; bir alt grup X̄ kartında limit dışı; denetlenmeyen bir metin sütunu taşınır):

Girdi: `{"table":{"columns":["alt_grup","o1","o2","not"],"rows":[["S1","10.0","10.2",""],["S2","10.1","10.1","kalibrasyon"],["S3","9.9","10.1",""],["S4","11.0","11.2","takim degisti"],["S5","10.0","10.6",""]]},"measurement_columns":["o1","o2"],"decimals":2}`

- x̄: S1 20.2/2 = 10.1; S2 10.1; S3 10.0; S4 11.1; S5 10.3. R: 0.2, 0, 0.2, 0.2, 0.6.
- x̄̄ = 51.6/5 = 10.32; R̄ = 1.2/5 = 0.24. A2(2) = 1.880 → A2·R̄ = 0.4512.
- `xbar_ucl` = 10.7712 → `10.77`; `xbar_lcl` = 9.8688 → `9.87`. D4(2) = 3.267 → `r_ucl` = 0.78408 → `0.78`; D3(2) = 0 → `r_lcl` = `0.00`.
- S4: 11.1 > 10.7712 → `xbar_out` `1`; diğerleri 9.8688 ile 10.7712 arasında → `0`. Bütün R ≤ 0.78408 ve ≥ 0 → `r_out` `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["alt_grup","o1","o2","not","xbar","range","xbar_cl","xbar_ucl","xbar_lcl","r_cl","r_ucl","r_lcl","xbar_out","r_out"],"rows":[["S1","10.0","10.2","","10.10","0.20","10.32","10.77","9.87","0.24","0.78","0.00","0","0"],["S2","10.1","10.1","kalibrasyon","10.10","0.00","10.32","10.77","9.87","0.24","0.78","0.00","0","0"],["S3","9.9","10.1","","10.00","0.20","10.32","10.77","9.87","0.24","0.78","0.00","0","0"],["S4","11.0","11.2","takim degisti","11.10","0.20","10.32","10.77","9.87","0.24","0.78","0.00","1","0"],["S5","10.0","10.6","","10.30","0.60","10.32","10.77","9.87","0.24","0.78","0.00","0","0"]]}}}`

Örnek 2 (n = 7, D3 > 0, k = 2, `decimals` 4; iki alt grup R kartında, biri üstten biri alttan, limit dışı; sonsuz ondalıklı x̄):

Girdi: `{"table":{"columns":["kod","m1","m2","m3","m4","m5","m6","m7"],"rows":[["A","1","2","3","4","5","6","7"],["B","3","3","3","3","3","3","3.1"]]},"measurement_columns":["m1","m2","m3","m4","m5","m6","m7"],"decimals":4}`

- A: Σ = 28, x̄ = 4, R = 6. B: Σ = 21.1, x̄ = 21.1/7 = 3.0142857142… → `3.0143`, R = 0.1.
- x̄̄ = (4 + 21.1/7)/2 = 49.1/14 = 3.5071428571… → `3.5071`; R̄ = 6.1/2 = 3.05.
- A2(7) = 0.419 → A2·R̄ = 1.27795; `xbar_ucl` = 4.7850928571… → `4.7851`; `xbar_lcl` = 2.2291928571… → `2.2292`. Her iki x̄ içeride → `xbar_out` `0`.
- D4(7) = 1.924 → `r_ucl` = 5.8682; D3(7) = 0.076 → `r_lcl` = 0.2318. A: 6 > 5.8682 → `r_out` `1`; B: 0.1 < 0.2318 → `r_out` `1`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kod","m1","m2","m3","m4","m5","m6","m7","xbar","range","xbar_cl","xbar_ucl","xbar_lcl","r_cl","r_ucl","r_lcl","xbar_out","r_out"],"rows":[["A","1","2","3","4","5","6","7","4.0000","6.0000","3.5071","4.7851","2.2292","3.0500","5.8682","0.2318","0","1"],["B","3","3","3","3","3","3","3.1","3.0143","0.1000","3.5071","4.7851","2.2292","3.0500","5.8682","0.2318","0","1"]]}}}`

Örnek 3 (`decimals` 0, negatif değerler, yarıda sıfırdan uzağa yuvarlama):

Girdi: `{"table":{"columns":["x1","x2"],"rows":[["2","3"],["-3","-2"]]},"measurement_columns":["x2","x1"],"decimals":0}`

- x̄: 2.5 → `3`; −2.5 → `-3`. R: 1, 1. x̄̄ = 0 → `0`; R̄ = 1 → `1`. A2·R̄ = 1.88: `xbar_ucl` `2`, `xbar_lcl` `-2`. `r_ucl` = 3.267 → `3`; `r_lcl` `0`.
- 2.5 > 1.88 ve −2.5 < −1.88 → iki satırda da `xbar_out` `1`; `r_out` `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["x1","x2","xbar","range","xbar_cl","xbar_ucl","xbar_lcl","r_cl","r_ucl","r_lcl","xbar_out","r_out"],"rows":[["2","3","3","1","0","2","-2","1","3","0","1","0"],["-3","-2","-3","1","0","2","-2","1","3","0","1","0"]]}}}`

Örnek 4 (geçersiz, her biri tek başına INVALID_INPUT, çıkış 2): tek satırlı ya da satırsız tablo; `measurement_columns` `["o1"]` ya da 11 ad ya da `["o1","o1"]`; ölçüm hücresi `""` ya da `"10,2"`; tabloda `xbar` adlı sütun var; `decimals` `9` ya da `"2"`; `measurement_columns` içinde `"O1"` (tabloda `o1` varken).
