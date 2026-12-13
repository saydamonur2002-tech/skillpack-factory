# npv-irr-calc 0.1.0 sözleşmesi

Görev: bir projenin dönem nakit akışları tablosu ve verilen iskonto oranından net bugünkü değeri (NBD), iç verim oranını (İVO) ve basit geri ödeme süresini hesaplayıp tek satırlık özet tablo olarak yazar. Kaynak: NIST Handbook 135, "Life-Cycle Costing Manual for the Federal Energy Management Program" (Fuller ve Petersen, 1995) ve OMB Circular A-94 (ABD hükümeti belgeleri, kamu malı): bugünkü değer iskontosu, net bugünkü değer, iç verim oranı ve basit geri ödeme tanımları; İVO'nun tekliği için Descartes işaret kuralı (matematik). Kod alınmaz; yalnız aşağıdaki tanım ve yöntem uygulanır.

Girdi: `{"table": ortak tablo, "period_column": ad, "cash_flow_column": ad, "rate": ondalık metin, "decimals": 0–8 tam sayı}`; başka alan yok; beş alan da zorunlu; iki sütun adı birbirinden farklıdır.

Sonuç: `{"table": {"columns": ["npv", "irr", "payback_period"], "rows": [[npv, irr, payback_period]]}}`; her zaman tam bir satır. Çıkış yeni tablodur: bu sabit adların girdi tablosunda bulunması sorun değildir; girdi tablosunun diğer sütunları çıkışa aktarılmaz.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır, kırpma ve Unicode normalleştirmesi yoktur; yalnız boşluktan oluşan ad geçerli bir addır ve tabloda tam o adla varsa kullanılır. Adı geçen iki sütun tabloda olmalıdır. Adı geçmeyen sütunların hücreleri denetlenmez.
- Bir satır = bir dönem. Tablo en az 1, en çok 500 satırdır; satırsız tablo ve 500'den çok satır geçersizdir (dönem 0 olmadan NBD tanımlanmaz; üst sınır kesin kesirli İVO aramasının 10 s içinde bitmesi içindir).
- Dönem hücresi ondalık metin ve tam sayı değerlidir (`3.0` tam sayıdır ve 3 sayılır, `3.5` geçersiz; `-0` sıfırdır). Dönemler tablo sırasıyla tam olarak 0, 1, 2, …, n−1 olmalıdır (n satır sayısı): ilk satır 0, her satır öncekinden tam 1 büyük. Bozuk sıra (`0,2,1`), eksik dönem (`0,1,3`), yinelenen dönem (`0,1,1`), 0'dan başlamama ya da negatif dönem girdiyi geçersiz yapar. Beceri sıralama ya da boşluk doldurma yapmaz; gerekirse zincirde önce tablo düzeltilir.
- Nakit akışı hücresi ondalık metindir (desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`, nokta ayraç, `-0` sıfırdır); eksi çıkış (yatırım, gider), artı giriştir; sıfır serbesttir. Dönem t akışı dönem t'nin sonunda, dönem 0 akışı başlangıçta (t = 0) kabul edilir. Boş hücre (`""`) iki sütunda da geçersizdir.
- `rate` dönem başına iskonto oranıdır, kesir olarak (`"0.08"` = %8; yüzde değil), aynı ondalık metin desenine uyar ve r > −1 olmalıdır (`"-1"` ve altı geçersiz). Birim dönüşümü yoktur: dönem aylıksa oran aylık verilir.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz). Üç çıkış değeri de bu basamakla yazılır.

## Hesap

CF_t dönem t nakit akışı (t = 0 … n−1), C_k = CF_0 + … + CF_k kümülatif akış. Bütün hesap kesin kesirle (Fraction) yapılır; Decimal yaklaşığı ya da kayan nokta kullanılmaz.

NBD:

- NBD = Σ CF_t / (1 + r)^t, t = 0 … n−1, kesin kesir. Yazılan `npv`, bu kesrin `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışıdır.

İVO (ρ, kesir olarak; `0.0970` = %9.70):

- Tanım: f(q) = Σ CF_t / (1 + q)^t; İVO, (−1, ∞) aralığında f(ρ) = 0 olan köktür. x = 1/(1+q) ile f, x > 0 için P(x) = Σ CF_t·x^t polinomudur.
- İşaret değişimi: CF_0, CF_1, …, CF_{n−1} dizisinden sıfırlar atılır; kalan ardışık öğeler arasında işaret değişimi sayılır. Tam 1 değişim varsa Descartes kuralına göre (−1, ∞)'da tam bir kök vardır ve İVO hesaplanır. 0 değişim (bütün akışlar aynı işaretli ya da hepsi sıfır; kök yok) ya da 2 ve daha çok değişim (birden çok kök olabilir; tek kök olsa bile) varsa `irr` boş metin `""` olur.
- Karşılaştırma kuralı (kesin): σ, sıfır olmayan son akışın (en büyük t) işaretidir. Tam 1 değişimde f, ρ'nun solunda σ işaretli, sağında ters işaretlidir. Dolayısıyla q > −1 rasyoneli için: f(q) = 0 ise q = ρ; f(q) ≠ 0 ve işareti σ ise q < ρ; aksi halde q > ρ. "q ≤ ρ" sınaması K(q) ile, "q < ρ" sınaması L(q) ile gösterilir.
- Öneri (bağlayıcı değil, sonucu değiştirmez): q = a/b (b > 0) için f(q)'nun işareti, tam sayı toplamı Σ c_t·(a+b)^(n−1−t)·b^t'nin işaretidir (c_t = CF_t·10^8); Horner benzeri adımlarla ve kesir sadeleştirmeden hesaplanabilir.
- Yazılan `irr`, ρ'nun `decimals` basamağına `half_up` yuvarlanmışıdır ve aşağıdaki kesin ikiye bölme yöntemiyle bulunur (s = 10^(−decimals); bölme tam sayı aralığında yapılır, her sınama yukarıdaki kesin karşılaştırmadır):
  1. K(0) doğruysa (ρ ≥ 0): U = 10^(32 + decimals). K((U − ½)·s) doğruysa yuvarlanmış İVO 32 tam basamağı aşar → bütün girdi geçersizdir. Değilse lo = 0, hi = U. hi − lo > 1 oldukça: mid = ⌊(lo + hi)/2⌋; K((mid − ½)·s) doğruysa lo = mid, değilse hi = mid. Sonuç m = lo, İVO = m·s ((m − ½)s ≤ ρ < (m + ½)s; tam yarıda yukarı).
  2. K(0) yanlışsa (ρ < 0): lo = −10^decimals − 1, hi = 0 (G(m) := L((m + ½)·s) yanlış, yani ρ ≤ (m + ½)s; G(0) doğrudur, G(lo) ρ > −1 olduğundan yanlıştır ve hesaplanmaz). hi − lo > 1 oldukça: mid = ⌊(lo + hi)/2⌋ (aşağı yuvarlayan tam bölme, eksi sayılarda da); G(mid) doğruysa hi = mid, değilse lo = mid. Sonuç m = hi, İVO = m·s ((m − ½)s < ρ ≤ (m + ½)s; tam yarıda sıfırdan uzağa). Sınanan her nokta q ≥ −1 + s/2 > −1'dir.
  Yöntem kesin olduğundan sonuç, kök tam bir yarım noktadaysa da (ör. ρ = 0.15, `decimals` 1 → `0.2`) half_up(ρ)'ya eşittir. ρ, −1'e s/2'den yakınsa İVO `-1` (`decimals` basamağıyla) yazılır.

Basit geri ödeme süresi (`payback_period`, dönem cinsinden, iskontosuz):

- k, C_{k−1} < 0 ve C_k ≥ 0 olan en küçük k ≥ 1'dir (kümülatif akışın eksiden ilk kez 0'a ya da artıya geçtiği dönem). Dönem içinde doğrusal aradeğerleme: geri ödeme = (k − 1) + (−C_{k−1}) / CF_k, kesin kesir (CF_k > 0'dır). Yazılan değer `decimals` basamağına `half_up` yuvarlanır.
- Yalnız ilk geçiş sayılır: kümülatif akış sonradan yeniden eksiye düşse de sonuç değişmez.
- Böyle bir k yoksa `payback_period` boş metin `""` olur: kümülatif akış hiç eksi olmuyorsa (geri ödenecek yatırım yok, C_0 ≥ 0 ve hep ≥ 0) ya da eksiye düşüp son döneme kadar 0'a ulaşmıyorsa.

Yazım:

- Dolu her değer tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Negatif sıfır yazılmaz (`-0.00` → `0.00`). Boş hücre yalnız `irr` ve `payback_period` için ve yalnız yukarıdaki durumlarda yazılır; `npv` her zaman doludur.
- Yuvarlanmış `npv` ya da `irr` değerinin tam kısmı 32 basamağı aşarsa (desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` dışı; ör. r −1'e çok yakınken büyük NBD) bütün girdi geçersizdir.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnek 1 (`decimals` 4):

Girdi: `{"table":{"columns":["donem","akis","not"],"rows":[["0","-1000","yatirim"],["1","400",""],["2","400",""],["3","400",""]]},"period_column":"donem","cash_flow_column":"akis","rate":"0.10","decimals":4}`

- NBD = −1000 + 400/1.1 + 400/1.21 + 400/1.331 = −7000/1331 = −5.25920360… → `-5.2592`.
- İşaret değişimi 1 (−, +, +, +). ρ ≈ 0.0970102…: f(0.09695) > 0 (σ = +, q < ρ) ve f(0.09705) < 0 → `0.0970`.
- Kümülatif: −1000, −600, −200, 200 → k = 3; 2 + 200/400 = 2.5 → `2.5000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["npv","irr","payback_period"],"rows":[["-5.2592","0.0970","2.5000"]]}}}`

Örnek 2 (tam yarıdaki kök, `decimals` 1): akışlar `-100`, `115`; `rate` `"0"`.

- NBD = 15 → `15.0`. ρ = 0.15 kesin; f(0.15) = 0, half_up → `0.2`. Geri ödeme = 0 + 100/115 = 0.8695… → `0.9`.

Çıktı satırı: `["15.0","0.2","0.9"]`.

Örnek 3 (birden çok işaret değişimi, `decimals` 2): akışlar `-100`, `230`, `-132`; `rate` `"0.1"`.

- NBD = −100 + 230/1.1 − 132/1.21 = 0 → `0.00`. İşaret değişimi 2 (kökler 0.1 ve 0.2) → `irr` `""`. Kümülatif −100, 130, −2 → ilk geçiş k = 1: 0 + 100/230 = 0.4347… → `0.43`.

Çıktı satırı: `["0.00","","0.43"]`.

Örnek 4 (eksi İVO, geri ödeme yok, `decimals` 4): akışlar `-100`, `10`, `10`; `rate` `"0.08"`.

- NBD = −100 + 10/1.08 + 10/1.1664 = −59900/729 = −82.16735… → `-82.1674`. Tek işaret değişimi; 1+ρ = 1/x, 10x² + 10x − 100 = 0 → x = (−1 + √41)/2 → ρ = −0.62984378… → `-0.6298`. Kümülatif −100, −90, −80, hiç ≥ 0 olmaz → `""`.

Çıktı satırı: `["-82.1674","-0.6298",""]`.

Örnek 5 (geçersiz): dönemler `0,2,1` ya da `0,1,3` ya da `0,1,1` ya da `1,2,3`, dönem `1.5`, akış `""`, `rate` `"-1"`, `rate` `"5%"`, satırsız tablo, 501 satır, `decimals` `2.0` → her biri INVALID_INPUT, çıkış 2.
