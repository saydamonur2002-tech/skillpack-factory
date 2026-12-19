# normality-test 0.1.0 sözleşmesi

Görev: bir sayı sütununun değerlerinin, grup başına, ortalaması ve standart sapması örneklemden kestirilen normal dağılıma uyumunu Anderson-Darling testiyle sınar; A², küçük örneklem düzeltmeli A*² ve yaklaşık p-değerini yazar. Kaynak: T. W. Anderson, D. A. Darling (1952, 1954) A² istatistiği; NIST/SEMATECH e-Handbook of Statistical Methods, Bölüm 1.3.5.14 "Anderson-Darling Test" (ABD hükümeti, NIST yayını, kamu malı) istatistiğin tanımı; düzeltme A*² = A²·(1 + 0.75/n + 2.25/n²) ve parçalı p-değeri yaklaşımı R. B. D'Agostino, M. A. Stephens (ed.), "Goodness-of-Fit Techniques", Marcel Dekker, 1986 (ortalama ve varyansın kestirildiği durum; telifli kitap, tablo kopyalanmamış, yalnız yaygın yayımlanmış dört formül ve katsayıları kullanılmıştır). Normal dağılım fonksiyonu için erf/erfc tanımları, erf'in pozitif terimli serisi ve erfc'nin sürekli kesri: M. Abramowitz, I. A. Stegun, "Handbook of Mathematical Functions", NBS Applied Mathematics Series 55 (1964), Bölüm 7 ve 26 (ABD hükümeti yayını, kamu malı). Ağ erişimi olmadığından NIST bölüm numarası, Abramowitz-Stegun formül numaraları ve D'Agostino-Stephens katsayıları kaynaktan doğrulanamamıştır; katsayılar aşağıda yazıldığı biçimiyle bu sözleşme için bağlayıcıdır. Φ'nin aşağıdaki sayısal yolu (eşik, terim sayısı, durma kuralı) bu sözleşmenin kararıdır. Kod kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "value_column": ad, "group_column": ad, "alpha": ondalık metin, "decimals": 0–8 tam sayı}`. Zorunlu: `table`, `value_column`, `decimals`. İsteğe bağlı: `group_column` (yoksa bütün tablo tek gruptur), `alpha` (yoksa karar sütunu yazılmaz). İsteğe bağlı alanın değeri `null` olamaz. Başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: Anderson-Darling normallik testi (ortalama ve standart sapma örneklemden kestirilir; "durum 3"). Shapiro-Wilk, Kolmogorov-Smirnov, Lilliefors, Ryan-Joiner, bilinen μ/σ ile test (durum 0), başka dağılımlara (Weibull, üstel, lognormal) uyum testi, kritik değer tablosu ve olasılık grafiği KAPSAM DIŞIDIR. Veri dönüşümü (log, Box-Cox) yapılmaz.
- `alpha` verilirse karar sütunu aynı testin sonucudur (ayrı bir işlem değildir); eşik işaretleme genel olarak table-threshold-flag'in işidir.

## Girdi değerleri

- Bir satır = bir gözlem. Değer (`value_column`): ondalık metin; negatif ve sıfır geçerlidir. Aynı değerin birden çok satırda geçmesi olağandır (her satır ayrı gözlemdir).
- Grup başına gözlem sayısı 8 ≤ n ≤ 5000. Alt sınır, küçük örneklem düzeltmesinin ve p yaklaşımının yaygın önerilen kullanım aralığına dayanan sözleşme kararıdır; üst sınır süre sınırı ve |z| ≤ (n − 1)/√n ≈ 70.7 güvencesi içindir. n < 8 ya da n > 5000 olan tek bir grup bütün girdiyi geçersiz yapar.
- Bir grubun bütün değerleri sayısal değerce eşitse (`5`, `5.0`, `05` eşittir) s = 0 olur, z tanımsızdır: girdi geçersizdir.
- `alpha`: JSON metni olarak ondalık metin (`0.05`; `{"alpha": 0.05}` geçersiz), 0 < alpha < 1 (`0`, `1`, `-0.05` geçersiz). `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz). İkisi de satır olmasa da doğrulanır.

## Hesap yolu (grup başına; bağlayıcıdır)

Python `decimal` bağlamı C = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Girdi metinleri `Decimal(metin)` ya da kesin kesir (Fraction) olarak kesin çevrilir; tam sayılar `Decimal(tam sayı)` ile kesindir. Aşağıdaki her işlem C'nin doğru yuvarlanmış işlemidir (`C.add`, `C.subtract`, `C.multiply`, `C.divide`, `C.minus`, `C.sqrt`, `C.exp`, `C.ln`; Python `decimal`'de `exp`, `ln`, `sqrt` doğru yuvarlanır). `copy_abs` ve `scaleb` kesindir. Kayan nokta, `math` modülü ve `power`/`**` YASAKTIR. Adımların sırası ve işlenenleri değiştirilemez (toplama sırası ve döngü durma kuralı dahil). π yerine şu 50 basamaklı sabit kullanılır: SQRTPI = `Decimal("1.7724538509055160272981674833411451827975494561224")` (√π'nin 50 anlamlı basamağa doğru yuvarlanmış değeri). `R2 = C.sqrt(Decimal(2))` = 1.4142135623730950488016887242096980785696718753769.

1. Grubun değerleri sayısal değerce artan sıralanır: x_1 ≤ … ≤ x_n (eşit değerlerin kendi arasındaki sırası sonucu değiştirmez).
2. Kesin kesirler: μ = Σx / n; V = Σ(x − μ)² / (n − 1). `v = C.divide(Decimal(V.pay), Decimal(V.payda))`; `s = C.sqrt(v)`.
3. Her i için: D_i = x_i − μ (kesin kesir); `d_i = C.divide(Decimal(D_i.pay), Decimal(D_i.payda))`; `z_i = C.divide(d_i, s)`. (Bölmeler doğru yuvarlandığından kesir sadeleştirilmiş olsun olmasın sonuç aynıdır.)
4. erfc(w), w ≥ 0 için:
   - w < 3 ise (pozitif terimli seri, erf(w) = (2/√π)·e^(−w²)·Σ_{k≥0} 2^k·w^(2k+1) / (1·3·5···(2k+1))): `q = C.multiply(Decimal(2), C.multiply(w, w))`; `t = w`; `S = w`; k = 1'den başlayarak: `t = C.divide(C.multiply(t, q), Decimal(2k + 1))`; `Y = C.add(S, t)`; Y = S (sayısal eşitlik) ise döngü biter (Y kullanılmaz), değilse `S = Y`, k bir artar ve tekrarlanır. Ardından `g = C.exp(C.minus(C.multiply(w, w)))`; `erf = C.multiply(C.divide(C.multiply(Decimal(2), g), SQRTPI), S)`; `erfc = C.subtract(Decimal(1), erf)`. (w = 0 ise döngü ilk adımda biter ve erfc = 1'dir.)
   - w ≥ 3 ise (sürekli kesir, erfc(w) = e^(−w²) / (√π · K), K = w + (1/2)/(w + (2/2)/(w + (3/2)/(w + …)))): `t = w`; j = 500, 499, …, 1 sırasıyla: `t = C.add(w, C.divide(Decimal(5j).scaleb(-1), t))` (pay j/2 kesindir); sonra `erfc = C.divide(C.exp(C.minus(C.multiply(w, w))), C.multiply(SQRTPI, t))`. Terim sayısı sabit 500'dür (w = 3'te kesir yaklaşık 400 terimde 50 basamağa yakınsar).
5. ln Φ(t), herhangi bir 50 basamaklı t için: `w = C.divide(t.copy_abs(), R2)`; `H = C.divide(erfc(w), Decimal(2))` (H = Φ(−|t|)); t ≤ 0 ise `L(t) = C.ln(H)`, t > 0 ise `L(t) = C.ln(C.subtract(Decimal(1), H))`. 1 − Φ(t) asla çıkarmayla hesaplanmaz; Φ(−t) olarak aynı fonksiyondan alınır. H her zaman > 0'dır (alt kuyruk erfc'den doğrudan gelir, |z| ≤ 70.7 için e^(−w²) Emin içinde temsil edilir) ve 1 − H ≥ 1/2'dir; bu yüzden ln(0) oluşmaz. 1 − H 50 basamakta 1'e yuvarlanırsa L = 0'dır (geçerli).
6. `T = Decimal(0)`; i = 1, 2, …, n sırasıyla: `T = C.add(T, C.multiply(Decimal(2i − 1), C.add(L(z_i), L(C.minus(z_(n+1−i))))))`.
7. A² = `C.subtract(C.minus(Decimal(n)), C.divide(T, Decimal(n)))` (A² = −n − T/n).
8. A*² = `C.divide(C.multiply(A², Decimal(4n² + 3n + 9)), Decimal(4n²))` (1 + 0.75/n + 2.25/n² = (4n² + 3n + 9)/(4n²), pay ve payda kesin tam sayılardır).
9. p-değeri, a = A*² (50 basamaklı) ve `aa = C.multiply(a, a)`; e = `C.add(C.add(b0, C.multiply(b1, a)), C.multiply(b2, aa))`, katsayılar `Decimal("...")` ile kesin:

   | Aralık | b0 | b1 | b2 | p |
   | --- | --- | --- | --- | --- |
   | a ≥ 10 | — | — | — | p = 0 (kesin) |
   | 0.6 ≤ a < 10 | 1.2937 | −5.709 | 0.0186 | `C.exp(e)` |
   | 0.34 ≤ a < 0.6 | 0.9177 | −4.279 | −1.38 | `C.exp(e)` |
   | 0.2 ≤ a < 0.34 | −8.318 | 42.796 | −59.938 | `C.subtract(Decimal(1), C.exp(e))` |
   | a < 0.2 | −13.436 | 101.14 | −223.73 | `C.subtract(Decimal(1), C.exp(e))` |

   Yani p = exp(1.2937 − 5.709·a + 0.0186·a²) (a ≥ 0.6); exp(0.9177 − 4.279·a − 1.38·a²) (0.34 ≤ a < 0.6); 1 − exp(−8.318 + 42.796·a − 59.938·a²) (0.2 ≤ a < 0.34); 1 − exp(−13.436 + 101.14·a − 223.73·a²) (a < 0.2). Aralık sınırları alt uçta dahildir ve 50 basamaklı a ile karşılaştırılır. a ≥ 10 kesimi sözleşme kararıdır: ilk formül a ≈ 153.5'ten sonra yeniden artar; a = 10'da formül p ≈ 3.7·10⁻²⁴ verdiğinden 8 kesir basamağında sonuç değişmez. Bu katsayılarla p her aralıkta 0 ile 1 arasında kalır. A² matematiksel olarak pozitiftir.
10. Karar (yalnız `alpha` verilmişse): 50 basamaklı p > alpha ise `yes` (normallik reddedilmez), değilse (p ≤ alpha) `no`. Yuvarlanmış p ile karşılaştırma yapılmaz.

- Yazım (yalnız son adım): `mean` kesin μ'dan, `stdev` 50 basamaklı s'den, `a2`, `a2_star`, `p_value` 50 basamaklı değerlerden ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) tek adımda yuvarlanır; yuvarlama en az 100 basamaklı bir bağlamda `quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)` ile (μ için kesin kesrin kendisi üzerinden) yapılır. Her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz); üs gösterimi yazılmaz; negatif sıfır yazılmaz. Çok küçük p `0.0000` yazılır (geçerlidir). `n` ondalıksız tam sayı metnidir.
- Bağlam tuzaklarından biri oluşursa ya da yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir (INVALID_INPUT).

## Çıkış

- Çıkış yeni tablodur. Sütunlar: `group_column` (verilmişse), `n`, `mean`, `stdev`, `a2`, `a2_star`, `p_value`, `normal` (yalnız `alpha` verilmişse; değer `yes` ya da `no`). Satırlar: grup başına bir satır, gruplar ilk görüldükleri sırayla; `group_column` yoksa tek satır. Girdi tablosundaki diğer sütunlar çıkışa geçmez ve hücreleri denetlenmez.
- Sabit adların (`n`, `mean`, `stdev`, `a2`, `a2_star`, `p_value`, `normal`) girdi tablosunda bulunması sorun değildir, ama `group_column` bu yedi addan biriyse (`alpha` verilmiş olsun olmasın) girdi geçersizdir.
- Grup anahtarı birebir dizgi eşitliğidir (harf duyarlı, kırpmasız: `A`, `a`, `A ` üç ayrı gruptur); boş hücre (`""`) ve yalnız boşluk (`" "`) geçerli ve birbirinden farklı grup adlarıdır. Aynı anahtarın dağınık satırlarda geçmesi olağandır; satırlar o grupta toplanır.
- Satırsız tablo: satırsız sonuç (yalnız başlık; `group_column` ve `alpha` durumuna göre sütunlar). n sınırı satırsız tabloda doğmaz; `alpha`, `decimals`, sütun varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- `value_column` ile `group_column` tabloda vardır (satır olmasa da) ve birbirinden farklıdır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); değer hücreleri ve `alpha` buna uyar. Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+5`, `.5`, `5.`, `5,2`, `1e3`, `NaN` geçersizdir; eksik değer atlanmaz, varsayılan değer yoktur.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da tek bir geçersiz grup (n sınır dışı, bütün değerler eşit) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Değerler yukarıdaki adımlarla, C bağlamında 50 anlamlı basamakla hesaplanmıştır (A² değerleri kayan noktalı bağımsız bir hesapla 15 basamağa kadar örtüşür).

Örnek 1 (grup yok, `alpha` 0.05, `decimals` 4; n = 10; seri kolu):

Girdi: `{"table":{"columns":["parca","cap"],"rows":[["P1","9.8"],["P2","10.1"],["P3","10.0"],["P4","9.9"],["P5","10.3"],["P6","10.2"],["P7","9.7"],["P8","10.0"],["P9","10.4"],["P10","9.6"]]},"value_column":"cap","alpha":"0.05","decimals":4}`

- μ = 100/10 = 10; V = 0.6/9 = 1/15; s = 0.25819888974716112567861769331882664072219478035277.
- Sıralı değerler ve z: 9.6 → −1.5491933384829667540717061599129598443331686821167; 9.7 → −1.1618950038622250655537796199347198832498765115875; 9.8 → −0.77459666924148337703585307995647992216658434105833; 9.9 → −0.38729833462074168851792653997823996108329217052916; 10.0 (iki kez) → 0; 10.1, 10.2, 10.3, 10.4 → aynı mutlak değerlerle pozitif.
- L(z) (z artan sırayla): −2.8023450810404447828251831417424186316122761816598; −2.0985097221764734941552363623568412728187970751576; −1.5173647249478674537891846347412072312554274634410; −1.0519166617921748577449247533388307610431611857112; −0.69314718055994530941723212145817656807550013436026 (iki kez); −0.42965690282443739199144470015417530298325803773655; −0.24755025273921461865705179133223958657444376757560; −0.13083680731496032193871830765123823278790229270348; −0.062585895610070594613812567360858061575821124282877. Veri μ çevresinde simetrik olduğundan L(−z_(n+1−i)) = L(z_i).
- T = −101.24641876960980974632227817393910231978377410613.
- A² = 0.124641876960980974632227817393910231978377410613 → `0.1246`.
- A*² = 0.13679445996467661965887002958981647959626920814777 (a < 0.2) → `0.1368`.
- e = −3.7872061216719725119256861090757209823007280559263; p = 1 − exp(e) = 0.97734118051649279279412471621260292501523749816694 → `0.9773`; p > 0.05 → `yes`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["n","mean","stdev","a2","a2_star","p_value","normal"],"rows":[["10","10.0000","0.2582","0.1246","0.1368","0.9773","yes"]]}}}`

Örnek 2 (iki grup, dağınık satırlar, `alpha` yok, `decimals` 3; H1 çarpık):

Girdi: `{"table":{"columns":["hat","olcum"],"rows":[["H1","12"],["H2","20.5"],["H1","1"],["H2","19.8"],["H1","2"],["H2","20.1"],["H1","1"],["H2","20.9"],["H1","5"],["H2","19.6"],["H1","3"],["H2","20.3"],["H1","1"],["H2","20.0"],["H1","2"],["H2","19.9"],["H2","20.2"]]},"value_column":"olcum","group_column":"hat","decimals":3}`

- H1 (n = 8; sıralı 1, 1, 1, 2, 2, 3, 5, 12): μ = 27/8 = 3.375; V = 783/56; s = 3.7392703642746745282927737450773430324616670790518 → `3.739`. En büyük z = 2.3065997266215425251154657967718476177253961675376 (w ≈ 1.63 < 3, seri), L(−z) = −4.5527131906512207257813454378013818027369217574461. T = −72.356706122782853223471764009214718773858542037066; A² = 1.0445882653478566529339705011518398467323177546332 → `1.045`; A*² = 1.1792422214278537996012401360659442019751555901914 (a ≥ 0.6) → `1.179`; e = −5.4127284548991726936230069833815722311644594770844; p = 0.0044594561720658157924745560180960239126527667383053 → `0.004`.
- H2 (n = 9): μ = 1813/90 = 20.1444… → `20.144`; V = 11/72; s = 0.39086797998528579621380250946203885671568569611765 → `0.391`; T = −82.528349819245307703304015132768249124028944176891; A² = 0.1698166465828119670337794591964721248921049085434 → `0.170`; A*² = 0.188685162869791074481977176884969027657894342826 (a < 0.2) → `0.189`; e = −2.3176383767964937326476545428831298778341605190043; p = 0.90149405495084942179289976670499574147255510018486 → `0.901`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["hat","n","mean","stdev","a2","a2_star","p_value"],"rows":[["H1","8","3.375","3.739","1.045","1.179","0.004"],["H2","9","20.144","0.391","0.170","0.189","0.901"]]}}}`

Örnek 3 (a ≥ 10 kesimi; grup yok, `alpha` 0.05, `decimals` 4): değer sütununda 29 kez `0` ve bir kez `1` (n = 30). μ = 1/30; V = 1/30; s = 0.18257418583505537115232326093360071131758156499933; z(0) = −0.18257418583505537115232326093360071131758156499932, z(1) = 5.2946513892166057634173745670744206282098653849805 (sürekli kesir; L(−z) = −16.635243983116680538647555487966258147597049053730). T = −1232.7022169607886726910001982483387887036822296225; A² = 11.090073898692955756366673274944626290122740987417 → `11.0901`; A*² = 11.395050930907012039666756790005603513101116364571 ≥ 10 → p = 0 → `0.0000`; `no`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["n","mean","stdev","a2","a2_star","p_value","normal"],"rows":[["30","0.0333","0.1826","11.0901","11.3951","0.0000","no"]]}}}`

Örnek 4 (satırsız tablo, grup ve `alpha` var): `{"table":{"columns":["g","x"],"rows":[]},"value_column":"x","group_column":"g","alpha":"0.05","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["g","n","mean","stdev","a2","a2_star","p_value","normal"],"rows":[]}}}`.

Örnek 5 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): 7 satırlı grup; 5001 satırlı grup; bir grubun değerleri `"5"`, `"5.0"`, … (hepsi eşit); değer `""`, `" 5"`, `"5,2"` ya da `"NaN"`; `alpha` `"0"`, `"1"`, `"0,05"` ya da `0.05` (JSON sayısı); `decimals` `9` ya da `"4"`; `group_column` `"p_value"` ya da `"normal"`; `value_column` ile `group_column` aynı ad; `value_column` tabloda yok (satırsız tabloda da); fazla alan (ör. `"method"`).
