# ab-test-proportions 0.1.0 sözleşmesi

Görev: grup başına bir satır taşıyan ortak tablodan istekte adı verilen kontrol ve deney gruplarının dönüşüm oranlarını, iki oran z istatistiğini, oran farkının güven aralığını ve z'nin kullanıcının verdiği kritik değerle karşılaştırmasını tek satırlık yeni bir tablo olarak döndürür. Kaynak: iki oranın karşılaştırılması için normal yaklaşımlı z testi ve fark için Wald güven aralığı; kamu malı eşdeğer olarak ABD hükümeti eseri NIST/SEMATECH e-Handbook of Statistical Methods, iki oranın karşılaştırılması bölümü (atıf bellekten, bölüm numarası doğrulanmadı). Formüller sayısal olgu olarak verilmiştir; kitap, yazılım belgesi, istatistik tablosu ya da kod kopyalanmamıştır.

Katalogdan sapma: katalog satırı "p değerini hesaplar" der. p değeri standart normal dağılımın (hata işlevi) aşkın değerini gerektirdiği için bu beceri p değerini hesaplamaz (079-04 chi-square-test ile aynı karar). Onun yerine kullanıcı, kendi anlamlılık düzeyi için kritik değeri istekte ondalık metin olarak verir (ör. iki yönlü %5 için `"1.96"`); beceri yalnız kesin karşılaştırmayı yapar ve ters normal dağılım hesaplamaz.

Girdi: `{"table": ortak tablo, "group_column": ad, "trials_column": ad, "conversions_column": ad, "control_group": metin, "treatment_group": metin, "critical_value": ondalık metin, "decimals": 0–8 tam sayı, "significant_label": metin, "not_significant_label": metin}`; on alanın hepsi zorunludur; başka alan yok (`mode`, `action` gibi kip alanı yoktur). Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

- Zincir yeri: 095-03'te `csv-table-read` → bu beceri → `table-xlsx-write`. Tek adım: grupları sayma ya da toplama (`table-group-sum`), örneklem büyüklüğü planlama, ardışık izleme, çoklu karşılaştırma düzeltmesi ve p değeri kapsam dışıdır.
- Bir satır = bir grup. `trials_column` gruptaki deneme sayısı (n, ör. ziyaretçi), `conversions_column` dönüşüm sayısıdır (x).

## Tablo ve hücreler

- Ortak tablo `{"columns": [...], "rows": [[...], ...]}`, yalnız bu iki alan; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinler; her satır başlık genişliğinde; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- Adlar: sütun adları ve grup adları birebir dizgi eşitliğiyle eşleşir; harf duyarlı (`Kontrol` ≠ `kontrol`), kırpma ve Unicode normalleştirmesi yok. Yalnız boşluktan oluşan ad (`" "`) boş sayılmaz ve geçerli bir addır. Boş ad (`""`) geçersizdir.
- `group_column`, `trials_column`, `conversions_column` tabloda vardır ve üçü birbirinden farklıdır. Adı geçmeyen sütunlar (ör. kampanya kodu) denetlenmez ve hesaba girmez.
- Bütün satırlar denetlenir, yalnız iki grup hesaba girer: her satırda grup hücresi boş olmayan metindir ve grup adları tabloda birbirinden farklıdır (yinelenen grup adı, kullanılmayan bir grupta bile, geçersizdir); deneme ve dönüşüm hücreleri ondalık metin, tam sayı değerli ve ≥ 0'dır (`120.0` = 120, `-0` = 0; `12.5`, `-3`, `""`, `" 12"` geçersiz); her satırda deneme > 0 ve dönüşüm ≤ deneme.
- `control_group` ve `treatment_group`: boş olmayan, birbirinden farklı metinler; her biri tabloda tam bir kez geçer (grup adları benzersiz olduğundan "en az bir kez" yeterlidir; hiç geçmeyen ad geçersizdir). Tabloda başka gruplar (ör. üçüncü bir varyant) bulunabilir; denetlenir ama kullanılmaz.
- Satırsız tablo: adı verilen gruplar bulunamayacağı için geçersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Parametreler

- `critical_value` (c): ondalık metin ve > 0 (`"0"`, `"-0"`, `"-1.96"` geçersiz; JSON sayısı `1.96` geçersiz, metin olmalıdır).
- `decimals`: JSON tam sayı yazımı 0–8 (`2.0`, `"2"`, `true` geçersiz); bütün sayısal çıkış sütunlarına uygulanır.
- `significant_label` ve `not_significant_label`: boş olmayan, birbirinden farklı metinler; hücreye birebir yazılır (kırpma yok).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler ve `critical_value` buna uyar.

## Hesap (kesin kesir, kayan nokta yok)

- Kontrol grubu 1, deney grubu 2'dir: n1, x1 kontrolün; n2, x2 deneyin deneme ve dönüşüm sayısı.
- p1 = x1/n1, p2 = x2/n2, fark D = p2 − p1 (deney eksi kontrol).
- Birleşik oran p = (x1 + x2)/(n1 + n2); V = p(1 − p)(1/n1 + 1/n2); z = D/√V.
- Paydanın sıfır olması: p = 0 (iki grupta da hiç dönüşüm yok) ya da p = 1 (iki grupta da her deneme dönüşüm) ise V = 0 ve z tanımsızdır (0/0); bu durumda girdi geçersizdir (INVALID_INPUT). Başka her durumda V > 0'dır.
- Güven aralığı (birleşik olmayan Wald aralığı): W = p1(1 − p1)/n1 + p2(1 − p2)/n2; alt sınır L = D − c·√W, üst sınır U = D + c·√W. Aralık [−1, 1] aralığına kırpılmaz. W = 0 olabilir (her iki oran 0 ya da 1, ör. p1 = 0, p2 = 1); o zaman L = U = D ve girdi geçerlidir.
- Karar (iki yönlü): |z| ≥ c ise `significant_label`, değilse `not_significant_label`. Karşılaştırma kesin yapılır: c > 0 olduğundan |z| ≥ c ⇔ D² ≥ c²·V (iki kesin kesir; eşitlik dahil, yani |z| tam olarak c ise anlamlı). Yuvarlanmış z ile karşılaştırma yapılmaz: yazılan z kritik değerle aynı görünse de karar kesin değere göredir (örnek 4).

## Yazım ve karekök kuralı

- Her sayısal çıkış, ilgili büyüklüğün kesin gerçek değerinin `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanmışıdır; ara yuvarlama yoktur (L ve U, yuvarlanmış D ile yuvarlanmış pay toplanarak bulunmaz). Her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz (`-0.004`, `decimals` 2 → `0.00`).
- p1, p2, D kesin kesirdir, doğrudan yuvarlanır.
- z, L ve U karekök içerir. Kayan nokta, Decimal karekökü, kuvvet ya da logaritma kullanılmaz; karekök tam sayı karekökü (`math.isqrt`) ile kesin yuvarlanır. Aşağıdaki hesap yolu bağlayıcı değildir ama yukarıdaki kuralla aynı sonucu verir. F = 10^decimals.
  - z: X = D²/V (kesin kesir); Y = ⌊4·X·F²⌋ (kesin tam kısım); N = ⌊(isqrt(Y) + 1)/2⌋; |z| yazımı N·10^−decimals, işaret D'nin işaretidir (D = 0 ise z = 0).
  - L ve U genel biçim x = D + s·√Q, Q = c²·W ≥ 0, alt sınırda s = −1, üstte s = +1. Önce x'in işareti σ kesin bulunur: D² > Q ise σ = D'nin işareti; D² < Q ise σ = s; D² = Q ise D ile s aynı yöndeyse σ = D'nin işareti, değilse (ya da D = Q = 0 ise) x = 0. Sonra |x| = E + t·√Q, E = σ·D, t = σ·s. E·F + 1/2 = a/q en sade kesir (q > 0) ve T = Q·F²·q² olsun. t = +1 ise N = ⌊(a + isqrt(⌊T⌋))/q⌋; t = −1 ise N = ⌊(a − r)/q⌋, r = ⌈√T⌉ (k = ⌈T⌉; k = 0 ise r = 0, değilse r = isqrt(k − 1) + 1). Yazılan değer σ·N·10^−decimals.
- Tam yarı durumu: karekök rasyonel olabilir (ör. z tam olarak 2.25). Hesap yolunda hiçbir yaklaşım olmadığından tam yarıdaki değer de kesin bilinir ve `half_up` ile sıfırdan uzağa yuvarlanır (`2.25`, `decimals` 1 → `2.3`; `-2.25` → `-2.3`). Bu yol ⌊√y⌋ = isqrt(⌊y⌋) eşitliğine dayanır ve kökün rasyonel olup olmadığını ayrıca sınamayı gerektirmez.
- Sonuç 32 tam basamağı aşarsa (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$` dışına çıkarsa, ör. çok büyük `critical_value` ile L ya da U) girdi geçersizdir.

## Çıkış

- Çıkış yeni tablodur, tek satır. Sütunlar sırasıyla sabit adlı: `p_control`, `p_treatment`, `difference`, `z`, `ci_lower`, `ci_upper`, `decision`. Sabit adların girdi tablosunda bulunması sorun değildir.
- Belirlenimlilik: kayan nokta yok; sonuç tablodaki satır sırasına bağlı değildir; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
- Kapsam notu: "anlamlı" etiketi yalnız mekanik bir karşılaştırmadır. Hiçbir çıktı reklam bütçesi kararı, istatistik danışmanlığı, denetlenmiş kampanya raporu ya da yatırım tavsiyesi değildir; normal yaklaşımın küçük örneklemlerde geçerliliği, tek yönlü test seçimi ve kritik değerin doğruluğu kullanıcının sorumluluğundadır.
- Yinelenen JSON anahtarı bu sözleşmenin konusu değildir: ortak çağrı katmanında bozuk JSON olarak reddedilir; beceri ona dayanan bir davranış tanımlamaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (anlamlı; üçüncü grup denetlenir ama kullanılmaz; `decimals` 2). Kontrol A: n1 = 200, x1 = 20; deney B: n2 = 200, x2 = 40. p1 = 1/10 → `0.10`, p2 = 1/5 → `0.20`, D = 1/10 → `0.10`. p = 60/400 = 3/20; V = (3/20)(17/20)(2/200) = 51/40000. X = D²/V = (1/100)/(51/40000) = 400/51; Y = ⌊4·(400/51)·10^4⌋ = ⌊16000000/51⌋ = 313725; isqrt = 560 (560² = 313600 ≤ 313725 < 561² = 314721); N = ⌊561/2⌋ = 280 → `2.80` (kesin z ≈ 2.80056). Karar: D² = 1/100 ile c²·V = 3.8416·51/40000 ≈ 0.0049 → D² büyük → `anlamli`. W = (1/10)(9/10)/200 + (1/5)(4/5)/200 = 1/800; Q = 3.8416/800 = 2401/500000; D² = 5000/500000 > Q, iki sınır da pozitif (σ = +1). E·F + 1/2 = 10 + 1/2 = 21/2 (a = 21, q = 2); T = Q·10^4·4 = 4802/25 = 192.08. Alt (t = −1): k = 193, r = isqrt(192) + 1 = 14 (13² = 169, 14² = 196); N = ⌊(21 − 14)/2⌋ = 3 → `0.03`. Üst (t = +1): isqrt(192) = 13; N = ⌊34/2⌋ = 17 → `0.17` (kesin sınırlar ≈ 0.03070 ve 0.16930).

```json
{"table":{"columns":["grup","ziyaret","donusum","kampanya"],"rows":[["A","200","20","KMP-7"],["B","200","40","KMP-7"],["C","100","9","KMP-8"]]},"group_column":"grup","trials_column":"ziyaret","conversions_column":"donusum","control_group":"A","treatment_group":"B","critical_value":"1.96","decimals":2,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["p_control","p_treatment","difference","z","ci_lower","ci_upper","decision"],"rows":[["0.10","0.20","0.10","2.80","0.03","0.17","anlamli"]]}}}
```

Örnek 2 (anlamsız; alt sınır negatif; `decimals` 2). n1 = n2 = 400, x1 = 40, x2 = 48. p1 = 1/10 → `0.10`, p2 = 3/25 → `0.12`, D = 1/50 → `0.02`. p = 88/800 = 11/100; V = (11/100)(89/100)(2/400) = 979/2000000. X = (1/2500)/(979/2000000) = 800/979; Y = ⌊32000000/979⌋ = 32686; isqrt = 180 (180² = 32400, 181² = 32761); N = 90 → `0.90`. X = 800/979 < 3.8416 → `anlamli_degil`. W = (9/100 + 66/625)/400 = 489/1000000; Q = 3.8416·489/1000000 = 1174089/625000000; D² = 250000/625000000 < Q. Alt: σ = −1, E = −1/50, t = +1; E·F + 1/2 = −2 + 1/2 = −3/2 (a = −3, q = 2); T = Q·10^4·4 = 1174089/15625 = 75.141696; isqrt(75) = 8; N = ⌊(−3 + 8)/2⌋ = 2 → `-0.02`. Üst: σ = +1, E = 1/50, t = +1; a = 5, q = 2; N = ⌊(5 + 8)/2⌋ = 6 → `0.06` (kesin sınırlar ≈ −0.02334 ve 0.06334).

```json
{"table":{"columns":["grup","ziyaret","donusum"],"rows":[["kontrol","400","40"],["yeni","400","48"]]},"group_column":"grup","trials_column":"ziyaret","conversions_column":"donusum","control_group":"kontrol","treatment_group":"yeni","critical_value":"1.96","decimals":2,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["p_control","p_treatment","difference","z","ci_lower","ci_upper","decision"],"rows":[["0.10","0.12","0.02","0.90","-0.02","0.06","anlamli_degil"]]}}}
```

Örnek 3 (eşit oranlar; grup sırası tabloda ters; `decimals` 2). Kontrol K: n1 = 300, x1 = 30; deney T: n2 = 500, x2 = 50. p1 = p2 = 1/10, D = 0 → `0.00`, z = 0 → `0.00` (negatif sıfır yok), karar `anlamli_degil`. p = 1/10, V = W = (9/100)(1/300 + 1/500) = 3/6250; Q = 3.8416·3/6250 = 7203/3906250. D = 0 < Q olduğundan alt sınırda σ = −1, üstte σ = +1; ikisinde de E = 0, t = +1, a/q = 1/2; T = Q·10^4·4 = 230496/3125 = 73.75872; isqrt(73) = 8; N = ⌊9/2⌋ = 4 → `-0.04` ve `0.04` (kesin ±0.04294…).

```json
{"table":{"columns":["grup","ziyaret","donusum"],"rows":[["T","500","50"],["K","300","30.0"]]},"group_column":"grup","trials_column":"ziyaret","conversions_column":"donusum","control_group":"K","treatment_group":"T","critical_value":"1.96","decimals":2,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["p_control","p_treatment","difference","z","ci_lower","ci_upper","decision"],"rows":[["0.10","0.10","0.00","0.00","-0.04","0.04","anlamli_degil"]]}}}
```

Örnek 4 (z kritik değere çok yakın; örnek 1'in tablosu, `critical_value` `"2.8006"`). Kesin z² = 400/51 ≈ 7.843137; c² = 2.8006² = 7.84336036; z² < c² → `anlamli_degil`, oysa yazılan z `2.80` ve kesin z ≈ 2.80056 kritik değerden yalnız ≈ 0.00004 küçüktür. Sınırlar c ile genişler: kesin ≈ 0.000984 ve 0.199016 → `0.00`, `0.20`. Aynı tablo `critical_value` `"2.8005"` ile: c² = 7.84280025 < 400/51 → `anlamli` (sınırlar yine `0.00`, `0.20`).

```json
{"table":{"columns":["grup","ziyaret","donusum","kampanya"],"rows":[["A","200","20","KMP-7"],["B","200","40","KMP-7"],["C","100","9","KMP-8"]]},"group_column":"grup","trials_column":"ziyaret","conversions_column":"donusum","control_group":"A","treatment_group":"B","critical_value":"2.8006","decimals":2,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["p_control","p_treatment","difference","z","ci_lower","ci_upper","decision"],"rows":[["0.10","0.20","0.10","2.80","0.00","0.20","anlamli_degil"]]}}}
```

Örnek 5 (rasyonel kök, tam yarı ve eşitlik dahil karar; `decimals` 1). n1 = n2 = 36, x1 = 1, x2 = 7. p1 = 1/36 ≈ 0.0278 → `0.0`, p2 = 7/36 ≈ 0.194 → `0.2`, D = 1/6 → `0.2`. p = 8/72 = 1/9; V = (1/9)(8/9)(2/36) = 4/729; X = (1/36)/(4/729) = 81/16, yani kesin z = 9/4 = 2.25. Y = ⌊4·(81/16)·100⌋ = 2025; isqrt = 45; N = ⌊46/2⌋ = 23 → `2.3` (tam yarı, sıfırdan uzağa). Karar: z² = 81/16 = c² (c = 2.25) → eşitlik dahil `anlamli`. W = (35 + 203)/36³ = 119/23328; Q = (81/16)·119/23328 = 119/4608; D² = 128/4608 > Q, σ = +1. E·F + 1/2 = 10/6 + 1/2 = 13/6 (a = 13, q = 6); T = Q·100·36 = 2975/32 = 92.96875. Alt: k = 93, r = isqrt(92) + 1 = 10; N = ⌊3/6⌋ = 0 → `0.0`. Üst: isqrt(92) = 9; N = ⌊22/6⌋ = 3 → `0.3` (kesin sınırlar ≈ 0.006 ve 0.327).

```json
{"table":{"columns":["grup","ziyaret","donusum"],"rows":[["A","36","1"],["B","36","7"]]},"group_column":"grup","trials_column":"ziyaret","conversions_column":"donusum","control_group":"A","treatment_group":"B","critical_value":"2.25","decimals":1,"significant_label":"anlamli","not_significant_label":"anlamli_degil"}
```
```json
{"ok":true,"result":{"table":{"columns":["p_control","p_treatment","difference","z","ci_lower","ci_upper","decision"],"rows":[["0.0","0.2","0.2","2.3","0.0","0.3","anlamli"]]}}}
```

Kısa sınır notları: n1 = n2 = 10, x1 = 0, x2 = 10, `decimals` 2: p = 1/2, V = 1/20, X = 20, Y = 800000, isqrt = 894, N = 447 → z `4.47`; W = 0, sınırlar `1.00`, `1.00`; `critical_value` `"1.96"` ile `anlamli`. Kontrol ve deney yer değiştirirse D, z, L, U işaret değiştirir (`-1.00`, `-4.47`, `-1.00`, `-1.00`).

Geçersiz örnekler: iki grupta da dönüşüm `"0"` (p = 0, V = 0); iki grupta da dönüşüm = deneme (p = 1); dönüşüm > deneme; deneme `"0"`; deneme `"12.5"`; boş grup hücresi; kullanılmayan bir grupta bile yinelenen grup adı; `treatment_group` tabloda yok; `control_group` ile `treatment_group` aynı; satırsız tablo; `critical_value` `"0"`; iki etiket aynı; iki sütun adı aynı; `decimals` 9; fazladan bir alan (ör. `"mode"`).
