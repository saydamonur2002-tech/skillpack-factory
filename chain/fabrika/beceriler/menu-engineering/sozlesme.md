# menu-engineering 0.1.0 sözleşmesi

Görev: her satırı bir menü kalemi olan tabloda satış adedi ve birim katkı payından kalemleri popülerlik ve kârlılığa göre dört sınıfa (yıldız, at, bulmaca, köpek) ayırır; pay yüzdesi, toplam katkı ve sınıf sütunlarını tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.

Kaynak: yiyecek-içecek yönetiminde yaygın menü mühendisliği sınıflaması (Kasavana ve Smith, 1982; atıf bellekten, doğrulanmadı). Tanım burada kendi sözlerimizle yazılmıştır; ders kitabı, yazılım belgesi ya da sektör raporundan metin veya tablo alınmamıştır; eşikler yalnız sayısal olgu olarak verilir. Kod kopyalama yoktur. Hiçbir çıktı ticari karar ya da tavsiye değildir; sınıf yalnız aşağıdaki iki karşılaştırmanın sonucudur.

Girdi: `{"table": ortak tablo, "quantity_column": ad, "contribution_column": ad, "popularity_factor": ondalık metin, "decimals": 0–8 tam sayı, "labels": {"star": metin, "plowhorse": metin, "puzzle": metin, "dog": metin}, "share_column": ad, "total_contribution_column": ad, "class_column": ad}`; bütün alanlar zorunludur; başka alan yok; `labels` nesnesinde tam olarak bu dört alan vardır, başka alan yok.

- Zincir: önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Katkı payı (birim satış fiyatı − birim maliyet) girdi tablosunda hazır bir sütundur. Fiyat ve maliyet sütunları bu beceriye verilmez; bunlar varsa fark önceki adımda `table-column-subtract` ile çıkarılır. Kip alanı yoktur (standart §3): beceri tek bir yolla, tek katkı sütunuyla çalışır.
- Bir satır = bir menü kalemi. Kalem adı sütunu gerekmez. Kalemler satırla tanınır: aynı adın iki satırda geçmesi denetlenmez ve iki ayrı kalem sayılır (yinelenen kalem birleştirilmez).
- `quantity_column` (adet) ve `contribution_column` (katkı) tabloda vardır ve birbirinden farklıdır. Sütun adları birebir dizgi eşitliğiyle (harf duyarlı, kırpma yok) eşlenir; yalnız boşluktan oluşan ad, tabloda tam o dizgiyle varsa geçerli bir addır.
- `share_column`, `total_contribution_column`, `class_column` boş olmayan dizgilerdir, girdi tablosunda yoktur (adı geçmeyen sütunlar dahil hiçbir sütunla aynı olamaz) ve üçü birbirinden farklıdır. Yalnız boşluktan oluşan yeni ad kabul edilir ve olduğu gibi yazılır.
- Adet hücresi ondalık metin, tam sayı değerli (`12.0` tam sayıdır ve 12 sayılır, `12.4` geçersiz) ve ≥ 0'dır (`-0` sıfır sayılır). Katkı hücresi ondalık metindir ve eksi ya da sıfır olabilir: zararına satılan kalem geçerlidir ve aynı kuralla sınıflanır.
- Adı geçen iki sütunda boş hücre (`""`), baş ya da sondaki boşluk, virgül ayraç geçersizdir (kırpma yok). Adı geçmeyen sütunlar denetlenmez: ortak tablo şeması gereği her hücre JSON dizgisidir, ama içerikleri (boş dizgi, yalnız boşluk dahil) bakılmadan aynen kopyalanır.
- `popularity_factor` (k) ondalık metin ve 0 < k ≤ 1'dir (yaygın değer `0.70`; değer istekte verilir, gömülü değer yoktur). `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8 arasıdır.
- `labels` dört dizgisi boş değildir ve birbirinden farklıdır (birebir dizgi eşitliği, harf duyarlı; `"Yıldız"` ile `"yıldız"` farklıdır). Kırpılmaz; yalnız boşluktan oluşan etiket kabul edilir ve olduğu gibi yazılır. Hiçbir etiket gömülü değildir: `star` = yıldız, `plowhorse` = at, `puzzle` = bulmaca, `dog` = köpek sınıfının istekte verilen yazımıdır.
- `popularity_factor`, `decimals`, `labels`, sütun adları ve yeni sütun adlarına ilişkin kurallar satır olmasa da doğrulanır.

Hesap (bütünü kesin kesirle; kayan nokta yok):

- n = satır sayısı (adedi 0 olan kalemler de sayılır). Q = Σ adet. Satır varsa ve Q = 0 ise girdi geçersizdir.
- Popülerlik: kalemin payı p = adet / Q; eşik P = k / n. p ≥ P ise kalem popülerdir (yüksek), değilse az popülerdir. Eşitlik yüksek sayılır. Kesin karşılaştırma: adet × n ≥ k × Q.
- Kârlılık: eşik C = ağırlıklı ortalama katkı = Σ(adet × katkı) / Q. Katkı ≥ C ise kalem kârlıdır (yüksek), değilse düşüktür. Eşitlik yüksek sayılır. Kesin karşılaştırma: katkı × Q ≥ Σ(adet × katkı).
- Sınıf: popüler ve kârlı → `labels.star`; popüler ve düşük katkılı → `labels.plowhorse`; az popüler ve kârlı → `labels.puzzle`; az popüler ve düşük katkılı → `labels.dog`.
- Karşılaştırmalar yuvarlanmamış kesin değerlerle yapılır; yazılan yuvarlanmış pay ya da toplam katkı sınıfı etkilemez.
- Tek kalemli menü: p = 1 ≥ k = P ve C kalemin kendi katkısıdır (eşit → yüksek); bu yüzden tek kalem her zaman `labels.star` olur, katkısı eksi olsa da.

Çıkış:

- `share_column`: pay **yüzde** olarak, 100 × adet / Q (oran değil; 0–100 arası). `total_contribution_column`: adet × katkı. İkisi de kesin hesaplanır, `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `12.5`→`13`, `-2.125`→`-2.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (`-0.004`, `decimals` 2 → `0.00`). Yuvarlanmış paylar toplamının 100 etmesi için düzeltme yapılmaz.
- `class_column`: ilgili etiketin dizgisi birebir.
- Sütun sırası: girdi sütunları aynen, sonra `share_column`, `total_contribution_column`, `class_column`. Satır sırası girdiyle aynıdır; girdi hücreleri değiştirilmeden kopyalanır.
- Eşikler (P ve C) yazılmaz. Gerekçe: ikisi tablo düzeyinde tek değerdir; her satıra yinelemek "bir satır bir kalem" tablosunu bozar ve başarı yanıtı yalnız tablo sarmalını taşır (ek alan yok). İkisi girdiden yeniden hesaplanabilir: P = k / n, C = Σ(adet × katkı) / Q.
- Yazılan bir değer (yuvarlamadan sonra) 32 tam basamağı aşarsa (pratikte toplam katkı) bütün girdi geçersizdir. Q ve ara toplamlar yazılmadığı için bu sınıra tabi değildir.
- Satırsız tablo: girdi sütunlarına üç yeni sütun adı eklenir, `rows` boş dizidir (Q = 0 kuralı satır yokken uygulanmaz).
- Başarı yanıtı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`; yanıt baytları standardın ortak serileştirmesiyle (§5.2, JCS ve tek LF) yazılır.

Belirlenimlilik: hesap yalnız kesin kesir (Fraction ya da yeterli basamaklı Decimal) ve `half_up` yuvarlamasıyla yapılır; saat, yerel ayar, ortam ya da işletim sistemi sonucu etkilemez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdideki nesne anahtar sırası sonucu değiştirmez.

Elle hesaplanmış örnekler (bütün örneklerde k = `0.70`):

Örnek 1 — dört sınıf, payın eşiğe tam eşit olduğu kalem. n = 4, Q = 110 + 35 + 25 + 30 = 200. P = 0.70 / 4 = 7/40 (yüzde 17.5); popüler ⇔ adet × 4 ≥ 0.70 × 200 = 140 ⇔ adet ≥ 35. Pilav'ın payı 35/200 = 7/40 = P → eşit, popüler. Σ(adet × katkı) = 1320 + 210 + 475 + 120 = 2125; C = 2125/200 = 85/8 (10.625). Mercimek 12 ≥ C, Pilav 6 < C, Kebap 19 ≥ C, Salata 4 < C.

```json
{"table":{"columns":["kalem","adet","katki"],"rows":[["Mercimek","110","12"],["Pilav","35","6"],["Kebap","25","19"],["Salata","30","4"]]},"quantity_column":"adet","contribution_column":"katki","popularity_factor":"0.70","decimals":2,"labels":{"star":"yıldız","plowhorse":"at","puzzle":"bulmaca","dog":"köpek"},"share_column":"pay_yuzde","total_contribution_column":"toplam_katki","class_column":"sinif"}
```
→ çıkış 0:
```json
{"ok":true,"result":{"table":{"columns":["kalem","adet","katki","pay_yuzde","toplam_katki","sinif"],"rows":[["Mercimek","110","12","55.00","1320.00","yıldız"],["Pilav","35","6","17.50","210.00","at"],["Kebap","25","19","12.50","475.00","bulmaca"],["Salata","30","4","15.00","120.00","köpek"]]}}}
```

Örnek 2 — katkının ağırlıklı ortalamaya tam eşit olduğu kalem ve eksi katkılı kalem, `decimals` 1. n = 3, Q = 60. P = 0.70 / 3 = 7/30; popüler ⇔ adet × 3 ≥ 42 ⇔ adet ≥ 14: Ezogelin (30) ve Lahmacun (20) popüler, Ayran (10) değil. Σ(adet × katkı) = 270 + 120 − 30 = 360; C = 360/60 = 6. Lahmacun'un katkısı 6 = C → eşit, kârlı (eşitlik düşük sayılsaydı `at` olurdu). Ayran −3 < C. Paylar: 50, 100/3 = 33.333… → `33.3`, 50/3 = 16.666… → `16.7`.

```json
{"table":{"columns":["kalem","adet","katki"],"rows":[["Ezogelin","30","9"],["Lahmacun","20","6"],["Ayran","10","-3"]]},"quantity_column":"adet","contribution_column":"katki","popularity_factor":"0.70","decimals":1,"labels":{"star":"yıldız","plowhorse":"at","puzzle":"bulmaca","dog":"köpek"},"share_column":"pay_yuzde","total_contribution_column":"toplam_katki","class_column":"sinif"}
```
→ çıkış 0:
```json
{"ok":true,"result":{"table":{"columns":["kalem","adet","katki","pay_yuzde","toplam_katki","sinif"],"rows":[["Ezogelin","30","9","50.0","270.0","yıldız"],["Lahmacun","20","6","33.3","120.0","yıldız"],["Ayran","10","-3","16.7","-30.0","köpek"]]}}}
```

Örnek 3 — tek kalemli menü, eksi katkı, `decimals` 0. n = 1, Q = 12, p = 1 ≥ P = 0.70 → popüler; C = (12 × −2)/12 = −2 = katkı → kârlı → yıldız. Pay `100`, toplam katkı 12 × −2 = `-24`.

```json
{"table":{"columns":["kalem","adet","katki"],"rows":[["Corba","12","-2"]]},"quantity_column":"adet","contribution_column":"katki","popularity_factor":"0.70","decimals":0,"labels":{"star":"yıldız","plowhorse":"at","puzzle":"bulmaca","dog":"köpek"},"share_column":"pay_yuzde","total_contribution_column":"toplam_katki","class_column":"sinif"}
```
→ çıkış 0:
```json
{"ok":true,"result":{"table":{"columns":["kalem","adet","katki","pay_yuzde","toplam_katki","sinif"],"rows":[["Corba","12","-2","100","-24","yıldız"]]}}}
```

Örnek 4 — `half_up` yuvarlama, istekte verilen kısa etiketler, denetlenmeyen sütun (boş ve yalnız boşluklu hücreler aynen kopyalanır), `decimals` 0. n = 2, Q = 8, P = 0.70 / 2 = 7/20 (yüzde 35). MK-12: p = 1/8 (yüzde 12.5) < P → az popüler; MK-14: p = 7/8 (yüzde 87.5) ≥ P → popüler. C = (3 + 14)/8 = 17/8. MK-12: 3 = 24/8 ≥ 17/8 → kârlı → bulmaca (`B`); MK-14: 2 = 16/8 < 17/8 → düşük → at (`A`). Paylar tam yarıda sıfırdan uzağa: 12.5 → `13`, 87.5 → `88` (toplam 101, düzeltilmez).

```json
{"table":{"columns":["kod","adet","katki","not"],"rows":[["MK-12","1","3",""],["MK-14","7","2","  "]]},"quantity_column":"adet","contribution_column":"katki","popularity_factor":"0.70","decimals":0,"labels":{"star":"Y","plowhorse":"A","puzzle":"B","dog":"K"},"share_column":"pay","total_contribution_column":"toplam","class_column":"sinif"}
```
→ çıkış 0:
```json
{"ok":true,"result":{"table":{"columns":["kod","adet","katki","not","pay","toplam","sinif"],"rows":[["MK-12","1","3","","13","3","B"],["MK-14","7","2","  ","88","14","A"]]}}}
```

Örnek 5 — satırsız tablo (diğer alanlar yine doğrulanır):

```json
{"table":{"columns":["kalem","adet","katki"],"rows":[]},"quantity_column":"adet","contribution_column":"katki","popularity_factor":"0.70","decimals":2,"labels":{"star":"yıldız","plowhorse":"at","puzzle":"bulmaca","dog":"köpek"},"share_column":"pay_yuzde","total_contribution_column":"toplam_katki","class_column":"sinif"}
```
→ çıkış 0:
```json
{"ok":true,"result":{"table":{"columns":["kalem","adet","katki","pay_yuzde","toplam_katki","sinif"],"rows":[]}}}
```

Örnek 6 — geçersiz girdiler, her biri çıkış 2 ve `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`:

- Örnek 1'in girdisinde bütün adetler `"0"` (satır var, Q = 0).
- Örnek 5'in girdisinde `"popularity_factor":"0"` ya da `"1.01"` (satırsız tabloda da).
- Örnek 1'in girdisinde Pilav'ın adedi `"35.2"` (tam sayı değil), `"-1"` (eksi) ya da `""` (boş hücre).
- Örnek 1'in girdisinde `"plowhorse":"yıldız"` (iki etiket aynı) ya da `"class_column":"kalem"` (yeni ad tabloda var).
- Örnek 1'in girdisine `"mode":"x"` alanı eklenmiş (fazla alan).

Sınırlar ve geçersiz durumlar (özet):

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); adet, katkı ve `popularity_factor` buna uyar.
- Her satır başlık genişliğindedir; başlık ortak tablo kuralına uyar (boş olmayan, birbirinden farklı adlar).
- Geçersiz: eksik ya da fazla alan, yanlış tür; adı geçen sütun tabloda yok; `quantity_column` = `contribution_column`; yeni sütun adı boş, tabloda var ya da başka yeni adla aynı; etiket boş ya da iki etiket aynı; `labels` içinde eksik ya da fazla alan; k ≤ 0 ya da k > 1; `decimals` 0–8 dışında ya da JSON tam sayısı değil; adet tam sayı değil ya da eksi; desene uymayan adet ya da katkı hücresi; satır varken Q = 0; yazılacak değer 32 tam basamağı aşıyor.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Yinelenen JSON anahtarı alan kuralı değildir: standart gereği `INVALID_JSON` olur (§5.2); boyut sınırı `INPUT_TOO_LARGE`.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
