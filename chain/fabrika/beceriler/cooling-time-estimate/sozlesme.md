# cooling-time-estimate 0.1.0 sözleşmesi

Görev: her satırda et kalınlığı, ısıl yayınım ve eriyik, kalıp, çıkarma sıcaklıklarından levha biçimli parçanın soğuma süresini (saniye) tek boyutlu iletim formülüyle hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: J. Fourier, "Théorie analytique de la chaleur", 1822 (kamu malı): yüzey sıcaklığı ani olarak sabitlenen sonsuz levhada ısı iletim denkleminin Fourier serisi çözümü. Kalınlığı s olan levhanın orta düzlem sıcaklığı için serinin ilk terimi (Te − Tw)/(Tm − Tw) = (4/π)·exp(−π²·a·t/s²) verir; t için çözülünce enjeksiyon kalıplamada yaygın yayımlanmış formül çıkar: t = s²/(π²·a)·ln((4/π)·(Tm − Tw)/(Te − Tw)). Yalnız formül alınmıştır; uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "thickness": P, "diffusivity": P, "melt_temp": P, "mold_temp": P, "eject_temp": P, "output_column": ad, "decimals": 0–8 tam sayı}`; burada P = `{"column": ad} | {"constant": ondalık metin}`; hepsi zorunludur; her P nesnesinde tam olarak bir alan (`column` ya da `constant`); başka alan yok.

## Kapsam

- Tek işlev: bir satırın parametrelerinden tek soğuma süresi. Model: sonsuz levha, tek boyutlu iletim, iki yüzey kalıp sıcaklığında, ölçüt orta düzlem (en sıcak nokta) sıcaklığının Te'ye inmesi, serinin yalnız ilk terimi. Ortalama sıcaklık ölçütü (8/π² katsayılı formül), silindir/çubuk geometrisi, kalıp içi ısı direnci ve çok terimli seri kapsam dışıdır.
- Malzeme verisi (a, Tm, Te) sağlanmaz; gerekirse önce table-join ile satıra eklenir. Birim dönüşümü yoktur.

## Girdi değerleri ve birimler

- `thickness` s: et kalınlığı (tam kalınlık, yarı kalınlık değil), mm; > 0.
- `diffusivity` a: ısıl yayınım, mm²/s; > 0.
- `melt_temp` Tm, `mold_temp` Tw, `eject_temp` Te: °C; ondalık metin, eksi olabilir. Mutlak sıfır denetimi yapılmaz (formül yalnız farkları kullanır).
- Sıcaklık sırası her satırda kesin olarak Tw < Te < Tm olmalıdır. Te = Tm, Te > Tm, Te = Tw, Te < Tw ya da Tm ≤ Tw olan satır geçersizdir.
- Sonuç birimi saniyedir (mm² / (mm²/s)).
- `constant` değerleri satır olmasa da doğrulanır: desen, s > 0, a > 0 ve sıcaklık sırası ilişkilerinden (Tw < Te, Te < Tm, Tw < Tm) iki tarafı da sabit olan her biri. Ör. `mold_temp` `{"constant":"80"}` ile `melt_temp` `{"constant":"60"}` satırsız tabloda da INVALID_INPUT verir; bir tarafı sütun olan ilişki yalnız satırlarda denetlenir. `column` değerleri her satırda ayrı doğrulanır ve satırdan satıra farklı olabilir.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz); satır olmasa da doğrulanır.

## ln içi ve sıfır/eksi süre

- ln içi q = (4/π)·(Tm − Tw)/(Te − Tw). Formül q ≤ 1 iken sıfır ya da eksi süre verir. Bu yalnız Tw < Te < Tm sırası bozulduğunda olabilir; sıra bozuk satır zaten geçersizdir (INVALID_INPUT). Geçerli satırda (Tm − Tw)/(Te − Tw) > 1 olduğundan q > 4/π > 1, ln q > 0.24 ve kesin t > 0'dır. Sıfır ya da eksi süre hiçbir zaman hesaplanmaz, kırpılıp `0` yapılmaz. Sıra denetimi hesaptan önce yapılır; geçersiz satır için ln ya da bölme hiç çalıştırılmaz.
- Yuvarlanmış sonucun sıfır olması ayrı durumdur: kesin t > 0 ama yarım birimden küçükse (ör. çok ince et) `0`, `0.00` gibi yazılır; bu geçerli sonuçtur. `-0` yazılmaz.

## Hesap yolu (bağlayıcıdır)

Kayan nokta ve `**` üs alma kullanılmaz. s, a, Tm, Tw, Te metinden kesin Decimal'e çevrilir. π sabiti 50 anlamlı basamaklı ondalıktır:

PI = `3.1415926535897932384626433832795028841971693993751`

Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Her adım tam olarak bu sırayla, bu bağlamda yapılır:

1. d1 = K.subtract(Tm, Tw)
2. d2 = K.subtract(Te, Tw)
3. n = K.multiply(Decimal(4), d1)
4. m = K.multiply(PI, d2)
5. q = K.divide(n, m)
6. L = K.ln(q)
7. p = K.multiply(PI, PI)
8. w = K.multiply(p, a)
9. s2 = K.multiply(s, s)
10. f = K.divide(s2, w)
11. T50 = K.multiply(f, L)
12. T = T50, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır; yuvarlama yeterli duyarlıklı bir bağlamda (ör. prec=100) `quantize` ile yapılır, yalnız bu son adımda `half_up` kullanılır.

`ln` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da bağlamın tanımlı yuvarlamasıyla yapıldığından T50 her platformda bayt bayt aynıdır. `half_up` matematiksel kesin değere değil T50'ye uygulanır; başka işlem sırası ya da başka π yazımı son basamakta farklı T50 verebilir ve bu sözleşmeye aykırıdır.

- 32 tam basamak sınırı: yuvarlanmış T 32 tam basamağı aşarsa (≥ 10^32) girdi geçersizdir. Emin/Emax geniş olduğundan geçerli aralıktaki girdilerle `Overflow` oluşmaz; oluşursa da INVALID_INPUT'tur. Alt taşma tuzak değildir.
- Yazım: her zaman tam `decimals` kesir basamağı (`decimals` 0 ise nokta yazılmaz).

## Çıkış

- `{"table": ortak tablo}`; sütunlar: girdi sütunları aynı sırayla, sonra `output_column`. Satırlar girdi sırasıyla; diğer hücreler birebir korunur.
- Satırsız tablo: yalnız sütun adı eklenir, satır yoktur.

## Adlar, hücreler ve ortak kurallar

- Adlar boş olmayan JSON dizgileridir; kırpma yapılmaz, harf duyarlıdır (`Tm` ile `tm` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve tabloda birebir aranır.
- `column` olarak verilen adlar tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez); `output_column` tabloda yoktur.
- Boş hücre (`""`) ya da boşluk içeren hücre adı geçen sütunlarda ondalık desene uymadığı için geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız ortak tablo şemasındaki "her hücre JSON dizgisi" kuralı uygulanır) ve aynen taşınır.
- Anahtar teklik denetimi yoktur: aynı parça adının birden çok satırda geçmesi serbesttir; satırlar bağımsız hesaplanır. Girdi JSON'unda yinelenen anahtar standart gereği `INVALID_JSON` hatasıdır (bu becerinin kuralı değildir).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; başta/sonda boşluk, `+`, üs gösterimi, virgül geçersiz; `-0` sıfırdır); hücreler ve `constant` değerleri buna uyar.
- Her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnekler (elle hesaplı; ara değerler adımların 50 basamaklı sonuçlarıdır)

1. Bütün parametreler sabit, `decimals` 2. Girdi: `{"table":{"columns":["part"],"rows":[["A1"]]},"thickness":{"constant":"2"},"diffusivity":{"constant":"0.1"},"melt_temp":{"constant":"230"},"mold_temp":{"constant":"40"},"eject_temp":{"constant":"90"},"output_column":"t_cool","decimals":2}`.
   Hesap: d1 = 190, d2 = 50; q = 760/(50π) = `4.8383102699936182073740664065244366058475732305097`; L = ln q = `1.5765655420028305300993049902249603222154833628358`; f = 4/(0.1π²) = `4.0528473456935108577551785283891055561743509868899`; T50 = `6.3895794722180230177395517592520848371168364422854` → `6.39`. (Kaba denetim: 4/0.98696 ≈ 4.0528; ln 4.8383 ≈ 1.5766; çarpım ≈ 6.390 s.)
   Çıktı: `{"ok":true,"result":{"table":{"columns":["part","t_cool"],"rows":[["A1","6.39"]]}}}`, çıkış 0.
2. Kalınlık ve sıcaklıklar sütundan, yayınım sabit, `decimals` 1. Girdi: `{"table":{"columns":["part","s","Tm","Tw","Te"],"rows":[["B1","1.5","240","30","100"],["B2","3","240","30","100"],["B3","2.5","260","60","120"]]},"thickness":{"column":"s"},"diffusivity":{"constant":"0.08"},"melt_temp":{"column":"Tm"},"mold_temp":{"column":"Tw"},"eject_temp":{"column":"Te"},"output_column":"t","decimals":1}`. (B3 için a da 0.08'dir.)
   Hesap: B1: d1 = 210, d2 = 70, q = 840/(70π) = 12/π = `3.8197186342054880584532103209403446888270314977709`, L = `1.3401767639386001360862821284858201291511960136279`, f = 2.25/(0.08π²) = `2.8496582899407498218591099027735898441850905376569`, T50 = `3.8190458253435992167897583490126409338533035876295` → `3.8`. B2: aynı q ve L; f = 9/(0.08π²) = `11.398633159762999287436439611094359376740362150628`, T50 = `15.276183301374396867159033396050563735413214350519` → `15.3` (kalınlık iki katı → süre dört katı). B3: d1 = 200, d2 = 60, q = 800/(60π) = `4.2441318157838756205035670232670496542522572197454`, L = `1.4455372795964264373137831093251329274573163866112`, f = 6.25/(0.08π²) = `7.9157174720576383940530830632599717894030292712693`, T50 = `11.442464700612100305947226239746813607454478056370` → `11.4`.
   Çıktı: `{"ok":true,"result":{"table":{"columns":["part","s","Tm","Tw","Te","t"],"rows":[["B1","1.5","240","30","100","3.8"],["B2","3","240","30","100","15.3"],["B3","2.5","260","60","120","11.4"]]}}}`, çıkış 0.
3. Satırsız: örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["part","t_cool"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `thickness` `{"constant":"0"}` ya da `eject_temp` `{"constant":"230"}` (Te = Tm, ikisi de sabit) INVALID_INPUT verir.
4. Sıfıra yuvarlanan sonuç: örnek 1'de `thickness` `{"constant":"0.00000001"}` → T50 = `1.5973948680545057544348879398130212092792091105714E-16` → `0.00`, çıkış 0 (geçerli).
5. Geçersiz (her biri INVALID_INPUT, çıkış 2): Te = Tm (`90`, `90`, Tw `40`: q = 4/π, formül pozitif ama anlamsız süre verirdi; sıra kuralıyla reddedilir); Te = Tw (d2 = 0, bölme yapılmaz); Te < Tw ya da Te > Tm (q ≤ 1 ya da anlamsız); s ya da a hücresi `"0"`, `"-2"`, `""`, `" 2"`, `"2,5"`; P nesnesinde iki alan (`{"column":"s","constant":"2"}`) ya da hiç alan yok; aynı sütun hem `melt_temp` hem `eject_temp` için verilmiş; `output_column` tabloda zaten var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan; s = `10000000000000000`, a = `0.00000001` gibi yuvarlanmış T ≥ 10^32 veren satır.
