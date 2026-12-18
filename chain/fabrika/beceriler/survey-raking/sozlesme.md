# survey-raking 0.1.0 sözleşmesi

Görev: satırları katılımcı olan ortak tabloda örneklem ağırlıklarını, verilen marjinal hedef oranlara yinelemeli oransal uydurmayla (raking) sabit tur sayısı kadar ayarlar ve son ağırlığı tek yeni sütun olarak en sona ekler. Kaynak: Deming, W. E. ve Stephan, F. F. (1940), "On a least squares adjustment of a sampled frequency table when the expected marginal totals are known", Annals of Mathematical Statistics 11 (atıf bellekten, doğrulanmadı); kamu malı eşdeğer olarak ABD hükümeti eseri U.S. Census Bureau ağırlıklandırma (raking ratio estimation) belgeleri (atıf bellekten, doğrulanmadı). Yöntem kendi sözlerimizle tanımlanmıştır; yazılım belgesi ve kod kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "weight_column": ad, "margins": [{"column": ad, "targets": {kategori: ondalık metin, ...}}, ...], "iterations": 1–100 tam sayı, "decimals": 0–8 tam sayı, "output_column": ad}`; `weight_column` isteğe bağlıdır (yoksa her başlangıç ağırlığı 1), diğer alanlar zorunludur; başka alan yok; her marjin nesnesinde tam olarak `column` ve `targets` alanları vardır.

- Zincir yeri: 079-03'te `csv-table-read` → bu beceri → `table-xlsx-write`. Bir satır = bir katılımcı.
- Başlangıç ağırlığı hücresi: ondalık metin ve > 0 (`0`, `-1`, `""` geçersiz).
- `margins`: en az 1 öğe; her `column` tabloda vardır, `weight_column` değildir ve listede bir kez geçer (aynı sütun iki marjinde geçersiz). Liste sırası uygulama sırasıdır.
- `targets`: en az 1 anahtar. Her hedef ondalık metin ve > 0; bir marjindeki hedeflerin kesin toplamı tam olarak 1 olmalıdır (`0.3` + `0.7` geçerli; `0.33` + `0.67` = 1 geçerli; `0.3` + `0.6` geçersiz). Anahtar boş dizgi olamaz. Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Kategori eşleşmesi: marjin sütununun hücresi ile hedef anahtarı birebir dizgi eşitliğiyle eşleşir; harf duyarlı (`Genc` ≠ `genc`), kırpma yok; yalnız boşluktan oluşan değer ayrı bir kategoridir; boş hücre (`""`) geçersizdir. Veride bulunup hedefi olmayan kategori geçersizdir; hedefi olup veride hiç bulunmayan kategori geçersizdir. Bu yüzden satırsız tablo her zaman geçersizdir.
- T0 = başlangıç ağırlıklarının kesin toplamı (ağırlık sütunu yoksa satır sayısı n). Hedef toplamı her adımda sabit T0'dır: toplam ağırlık başlangıç toplamına eşit tutulur, örneklem büyüklüğüne ayrıca ölçeklenmez (ağırlık sütunu yoksa ikisi aynıdır).
- Yöntem: bir tur, `margins` listesindeki marjinlerin sırayla birer kez uygulanmasıdır. Bir marjin uygulanırken her kategori k için W_k = o andaki ağırlıklarla kategorinin kesin toplamı; kategorideki her ağırlık w yerine w·hedef_k·T0/W_k yazılır (çarpan hedef_k·T0/W_k, kesin kesir). Bir marjinin bütün kategorileri aynı (marjin öncesi) ağırlıklardan hesaplanır.
- İç hassasiyet (sabit, parametre değildir): her marjin adımından sonra her ağırlık 8 kesir basamağına `half_up` ile yuvarlanır (8, ortak ondalık metnin en çok kesir basamağıdır; böylece her ara ağırlık da geçerli bir ondalık metindir ve kesirler büyümez). Sonraki adımın W_k toplamları bu yuvarlanmış ağırlıklardan kesin olarak hesaplanır. Yuvarlama yüzünden toplam ve kategori toplamları hedeften 10^−8 mertebesinde sapabilir; düzeltme yapılmaz.
- Bir adımda herhangi bir ağırlık 8 basamakta 0'a yuvarlanırsa girdi geçersizdir (sonraki bölme tanımsız olabileceği için).
- Tur sayısı: tam olarak `iterations` tur dönülür; erken durma yoktur. Yakınsama aranmaz ve garanti edilmez: son turdan sonra yalnız son uygulanan marjin (iç yuvarlama farkı dışında) uyar, öncekiler yaklaşık olabilir.
- `iterations` ve `decimals`: JSON tam sayısı (`2.0`, `"2"`, `true` geçersiz); `iterations` 1–100, `decimals` 0–8.
- Yazım: son 8 basamaklı ağırlık `decimals` kesir basamağına `half_up` ile yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Sonuç 32 tam basamağı aşarsa girdi geçersizdir.
- Sütun sırası: girdi sütunları aynen, sonra `output_column`. Satır sırası ve diğer hücreler değişmez. `output_column` boş değil ve tabloda yoktur.
- Adlar: sütun adları birebir dizgi eşitliğiyle eşleşir; harf duyarlı, kırpma yok; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz. Adı geçmeyen sütunlar (ör. katılımcı kodu) denetlenmez.
- Belirlenimlilik: kayan nokta yok; hesap kesin kesir ve sabit 8 basamaklı `half_up`; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam: tek adım; ağırlık kırpma (trimming), tasarım etkisi ve hedeflerin veri kaynağı kapsam dışıdır. Sonuç bilimsel ya da resmî bir sonuç, karar veya tavsiye değildir; yalnız tanımlanan hesaptır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç); başlangıç ağırlıkları ve hedefler buna uyar.
- Her satır başlık genişliğindedir; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (tek turda tam uyan, iki marjin, `iterations` 1, `decimals` 2). T0 = 4. bolge: W_K = 2, çarpan 0.3·4/2 = 3/5; W_G = 2, çarpan 0.7·4/2 = 7/5 → ağırlıklar 0.6, 0.6, 1.4, 1.4. yas: genc (KT-1, KT-3) W = 2, çarpan 0.4·4/2 = 4/5 → 0.48, 1.12; yasli (KT-2, KT-4) W = 2, çarpan 0.6·4/2 = 6/5 → 0.72, 1.68. Kontrol: K = 1.2 = 0.3·4, G = 2.8, genc = 1.6 = 0.4·4, yasli = 2.4; iki marjin birden tam uyar.

```json
{"table":{"columns":["kod","bolge","yas"],"rows":[["KT-1","K","genc"],["KT-2","K","yasli"],["KT-3","G","genc"],["KT-4","G","yasli"]]},"margins":[{"column":"bolge","targets":{"K":"0.3","G":"0.7"}},{"column":"yas","targets":{"genc":"0.4","yasli":"0.6"}}],"iterations":1,"decimals":2,"output_column":"agirlik"}
```
```json
{"ok":true,"result":{"table":{"columns":["kod","bolge","yas","agirlik"],"rows":[["KT-1","K","genc","0.48"],["KT-2","K","yasli","0.72"],["KT-3","G","genc","1.12"],["KT-4","G","yasli","1.68"]]}}}
```

Örnek 2 (iki marjin, iki tur, iç yuvarlama adım adım, `decimals` 4). Satırlar: KT-1 K genc, KT-2 K yasli, KT-3 G genc, KT-4 G genc, KT-6 G yasli. Hedefler bolge K 0.6, G 0.4; yas genc 0.7, yasli 0.3. T0 = 5; hedef·T0: K 3, G 2, genc 3.5, yasli 1.5. Her satırdaki ağırlıklar KT-1, KT-2, KT-3, KT-4, KT-6 sırasıyla, her adımdan sonra 8 basamağa `half_up`:

1. Tur 1, bolge: W_K = 2, W_G = 3; çarpanlar 3/2 ve 2/3 → 1.50000000, 1.50000000, 0.66666667, 0.66666667, 0.66666667 (2/3 yukarı yuvarlanır).
2. Tur 1, yas: W_genc = 1.5 + 2·0.66666667 = 2.83333334, W_yasli = 1.5 + 0.66666667 = 2.16666667; yeni ağırlık w·3.5/W_genc ya da w·1.5/W_yasli → 1.85294117, 1.03846154, 0.82352941, 0.82352941, 0.46153846.
3. Tur 2, bolge: W_K = 2.89140271, W_G = 2.10859728; yeni ağırlık w·3/W_K ya da w·2/W_G → 1.92253521, 1.07746479, 0.78111588, 0.78111588, 0.43776824.
4. Tur 2, yas: W_genc = 3.48476697, W_yasli = 1.51523303; yeni ağırlık w·3.5/W_genc ya da w·1.5/W_yasli → 1.93093923, 1.06663276, 0.78453039, 0.78453039, 0.43336724.

Son değerler 4 basamağa: `1.9309`, `1.0666`, `0.7845`, `0.7845`, `0.4334`. 8 basamaklı toplam 5.00000001'dir (iç yuvarlama sapması, düzeltilmez). Son adımdan sonra yas yuvarlama farkı dışında uyar (genc 3.50000001, yasli 1.5); bolge K toplamı 2.99757199'dur, 3 değildir: yakınsama garanti edilmez.

```json
{"table":{"columns":["kod","bolge","yas"],"rows":[["KT-1","K","genc"],["KT-2","K","yasli"],["KT-3","G","genc"],["KT-4","G","genc"],["KT-6","G","yasli"]]},"margins":[{"column":"bolge","targets":{"K":"0.6","G":"0.4"}},{"column":"yas","targets":{"genc":"0.7","yasli":"0.3"}}],"iterations":2,"decimals":4,"output_column":"agirlik"}
```
```json
{"ok":true,"result":{"table":{"columns":["kod","bolge","yas","agirlik"],"rows":[["KT-1","K","genc","1.9309"],["KT-2","K","yasli","1.0666"],["KT-3","G","genc","0.7845"],["KT-4","G","genc","0.7845"],["KT-6","G","yasli","0.4334"]]}}}
```

Örnek 3 (başlangıç ağırlık sütunu, tek marjin, `iterations` 2, `decimals` 3). T0 = 2 + 1 + 1 + 4 = 8; hedef·T0: A 3.2, B 4.8. Tur 1: W_A = 3, çarpan 16/15 → 2.13333333, 1.06666667; W_B = 5, çarpan 24/25 → 0.96, 3.84. Tur 2: W_A = 3.2, W_B = 4.8, çarpanlar 1, ağırlıklar değişmez (erken durma olmadan da sonuç aynı). Yazım: `2.133`, `1.067`, `0.960`, `3.840`.

```json
{"table":{"columns":["kod","grup","w0"],"rows":[["KT-1","A","2"],["KT-2","A","1"],["KT-3","B","1"],["KT-4","B","4"]]},"weight_column":"w0","margins":[{"column":"grup","targets":{"A":"0.4","B":"0.6"}}],"iterations":2,"decimals":3,"output_column":"agirlik"}
```
```json
{"ok":true,"result":{"table":{"columns":["kod","grup","w0","agirlik"],"rows":[["KT-1","A","2","2.133"],["KT-2","A","1","1.067"],["KT-3","B","1","0.960"],["KT-4","B","4","3.840"]]}}}
```

Geçersiz örnekler: hedef toplamı 0.9; hedef `"0"`; veride `C` kategorisi var ama hedefi yok; hedefte `C` var ama veride yok; aynı sütun iki marjinde; satırsız tablo; başlangıç ağırlığı `"0"`; `iterations` 0 ya da 101; `decimals` 9; `output_column` tabloda zaten var; marjin nesnesinde fazladan alan; boş kategori hücresi.
