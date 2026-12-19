# chi-square-test 0.1.0 sözleşmesi

Görev: satırları tek tek gözlemler (ya da sayılı gözlem grupları) olan ortak tablodan iki kategorik değişkenin çapraz tablosunu kurar, Pearson ki-kare bağımsızlık istatistiğini, serbestlik derecesini ve en küçük beklenen frekansı hesaplar ve istatistiği kullanıcının verdiği kritik değerle karşılaştırır. Kaynak: Pearson, K. (1900), Philosophical Magazine, Seri 5, Cilt 50 (kamu malı; atıf bellekten, doğrulanmadı): beklenen frekans = satır toplamı × sütun toplamı / genel toplam, χ² = Σ (G − B)²/B, sd = (r − 1)(c − 1). Formül sayısal olgu olarak verilmiştir; ders kitabı, yazılım belgesi ya da ki-kare tablosu kopyalanmamıştır.

Katalogdan sapma: katalog satırı "p değerini hesaplar" der. p değeri ki-kare dağılımının (gama işlevi) aşkın değerini gerektirdiği için bu beceri p değerini hesaplamaz. Onun yerine kullanıcı, kendi anlamlılık düzeyi ve serbestlik derecesi için kritik değeri istekte ondalık metin olarak verir; beceri yalnız kesin karşılaştırmayı yapar.

Girdi: `{"table": ortak tablo, "row_column": ad, "column_column": ad, "weight_column": ad, "critical_value": ondalık metin, "decimals": 0–8 tam sayı, "significant_label": metin, "not_significant_label": metin}`; `weight_column` isteğe bağlıdır (yoksa her satır 1 gözlemdir), diğer alanlar zorunludur; başka alan yok; verilen sütun adları birbirinden farklıdır.

- Zincir yeri: 079-04'te `csv-table-read` → bu beceri → `table-xlsx-write`.
- Kategori hücreleri (`row_column`, `column_column`): birebir dizgi eşitliği, harf duyarlı (`Evet` ≠ `evet`), kırpma yok; yalnız boşluktan oluşan değer ayrı bir kategoridir; boş hücre (`""`) geçersizdir (eksik veri kapsam dışı).
- Ağırlık hücresi: ondalık metin, tam sayı değerli ve ≥ 0 (`4.0` = 4, `-0` = 0; `2.5`, `-1`, `""` geçersiz). Aynı (satır, sütun) kategori çifti birden çok satırda geçebilir; ağırlıkları toplanır. Ağırlığı 0 olan satır geçerlidir ve hiçbir şey eklemez.
- r = satır değişkeninin farklı kategori sayısı, c = sütun değişkeninin farklı kategori sayısı (tabloda görülen değerler). r < 2 ya da c < 2 geçersizdir (satırsız tablo dahil). Toplam ağırlığı 0 olan kategori geçersizdir (beklenen frekans 0 olurdu). Hiç görülmeyen çiftin gözlenen frekansı 0'dır ve hesaba katılır.
- Hesap (kesin kesir): G_ij gözlenen frekans, R_i satır toplamı, C_j sütun toplamı, T genel toplam; B_ij = R_i·C_j/T; χ² = Σ_i Σ_j (G_ij − B_ij)²/B_ij; sd = (r − 1)(c − 1); en küçük beklenen frekans = min B_ij.
- Karar: kesin (yuvarlanmamış) χ² ile `critical_value` kesin karşılaştırılır; χ² ≥ kritik değer (eşitlik dahil) ise `significant_label`, değilse `not_significant_label` yazılır.
- `critical_value`: ondalık metin ve > 0. `significant_label` ve `not_significant_label`: boş olmayan, birbirinden farklı metinler; hücreye birebir yazılır.
- Yazım: `chi_square` ve `min_expected` kesin değerden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). `df` ondalıksız tam sayı metnidir. Sonuç 32 tam basamağı aşarsa girdi geçersizdir.
- `decimals`: JSON tam sayısı 0–8 (`2.0`, `"2"`, `true` geçersiz).
- Çıkış yeni tablodur, tek satır. Sütunlar sırasıyla sabit adlı: `chi_square`, `df`, `min_expected`, `decision`. Sabit adların girdi tablosunda bulunması sorun değildir.
- Yates süreklilik düzeltmesi, Fisher kesin testi ve küçük beklenen frekans uyarısı yoktur; `min_expected` kullanıcının bu koşulu kendisi değerlendirmesi için yazılır.
- Adlar: birebir dizgi eşitliği, harf duyarlı, kırpma yok; yalnız boşluktan oluşan ad (`" "`) boş sayılmaz. Adı geçen sütunlar tabloda vardır; adı geçmeyen sütunlar (ör. katılımcı kodu) denetlenmez.
- Belirlenimlilik: kayan nokta yok; sonuç kategori sırasına bağlı değildir; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam: tek adım; p değeri, etki büyüklüğü (Cramér V) ve artık analizleri kapsam dışıdır. "Anlamlı" etiketi yalnız mekanik bir karşılaştırmadır; sonuç bilimsel ya da resmî bir sonuç, karar veya tavsiye değildir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Her satır başlık genişliğindedir; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (2×2, ağırlık sütunu, yinelenen çift toplanır, `decimals` 3). G1-Evet 20 + 10 = 30, G1-Hayir 10, G2-Evet 20, G2-Hayir 20. R = 40, 40; C = 50 (Evet), 30 (Hayir); T = 80. B: G1-Evet 25, G1-Hayir 15, G2-Evet 25, G2-Hayir 15. χ² = 25/25 + 25/15 + 25/25 + 25/15 = 16/3 = 5.333… → `5.333`; sd = 1; en küçük B = 15 → `15.000`; 16/3 ≥ 3.841 → `anlamli`.

```json
{"table":{"columns":["grup","cevap","adet"],"rows":[["G1","Evet","20"],["G1","Hayir","10"],["G2","Evet","20"],["G2","Hayir","20"],["G1","Evet","10"]]},"row_column":"grup","column_column":"cevap","weight_column":"adet","critical_value":"3.841","decimals":3,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["chi_square","df","min_expected","decision"],"rows":[["5.333","1","15.000","anlamli"]]}}}
```

Örnek 2 (2×3, ağırlıksız tek tek gözlemler, `decimals` 3). G1: X, X, Y, Z, Z, Z; G2: X, Y, Y, Y, Z, Z. G: G1 = (2, 1, 3), G2 = (1, 3, 2). R = 6, 6; C = 3, 4, 5; T = 12. B her iki satırda (3/2, 2, 5/2). G1 terimleri: (1/2)²/(3/2) = 1/6, (1)²/2 = 1/2, (1/2)²/(5/2) = 1/10; G2 terimleri aynı. χ² = 2·(1/6 + 1/2 + 1/10) = 23/15 = 1.5333… → `1.533`; sd = 2; en küçük B = 3/2 → `1.500`; 23/15 < 5.991 → `anlamli_degil`.

```json
{"table":{"columns":["kod","grup","tercih"],"rows":[["KT-1","G1","X"],["KT-2","G1","X"],["KT-3","G1","Y"],["KT-4","G1","Z"],["KT-6","G1","Z"],["KT-7","G1","Z"],["KT-8","G2","X"],["KT-9","G2","Y"],["KT-11","G2","Y"],["KT-12","G2","Y"],["KT-13","G2","Z"],["KT-14","G2","Z"]]},"row_column":"grup","column_column":"tercih","critical_value":"5.991","decimals":3,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["chi_square","df","min_expected","decision"],"rows":[["1.533","2","1.500","anlamli_degil"]]}}}
```

Örnek 3 (eşitlik dahil karar, `decimals` 2). G = (6, 2; 2, 6); R = C = 8, 8; T = 16; bütün B = 4. χ² = 4·(2²/4) = 4; kritik değer `4` ile eşit → `anlamli`.

```json
{"table":{"columns":["grup","cevap","adet"],"rows":[["G1","Evet","6"],["G1","Hayir","2"],["G2","Evet","2"],["G2","Hayir","6"]]},"row_column":"grup","column_column":"cevap","weight_column":"adet","critical_value":"4","decimals":2,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["chi_square","df","min_expected","decision"],"rows":[["4.00","1","4.00","anlamli"]]}}}
```

Geçersiz örnekler: tek satır kategorisi (r = 1); satırsız tablo; örnek 3'te G2'nin iki satırının ağırlığı `0` (G2 toplamı 0); ağırlık `"2.5"`; boş kategori hücresi; `critical_value` `"0"`; iki etiket aynı; `row_column` ile `column_column` aynı ad; `decimals` 9; fazladan bir alan.
