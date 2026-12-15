# fire-weather-index 0.1.0 sözleşmesi

Görev: tek istasyonun gün sıralı hava tablosundan, verilen başlangıç kodlarıyla başlayarak her gün için Kanada Orman Yangını Hava İndeksi (FWI) sisteminin altı bileşenini (FFMC, DMC, DC, ISI, BUI, FWI) hesaplar ve altı sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: C. E. Van Wagner, "Development and Structure of the Canadian Forest Fire Weather Index System", Canadian Forestry Service, Forestry Technical Report 35, Ottawa, 1987 (Kanada hükümeti yayını, ücretsiz kamuya açık); aynı denklemlerin program anlatımı C. E. Van Wagner ve T. L. Pickett, "Equations and FORTRAN program for the Canadian Forest Fire Weather Index System", Forestry Technical Report 33, 1985. Yalnız denklemler kendi sözlerimizle alınmıştır; FORTRAN programı, gün uzunluğu tabloları ve uygulama bağlamındaki depolar (ör. springboardmentor101v/fire-weather-index) kopyalanmamış, kod alınmamıştır. Bu oturumda ağ olmadığından denklemler kaynak belgeyle yeniden karşılaştırılamadı; bağlayıcı olan bu sözleşmedeki denklemler, dallanma koşulları ve işlem sırasıdır.

Girdi: `{"table": ortak tablo, "temperature_column": ad, "rh_column": ad, "wind_column": ad, "rain_column": ad, "dmc_day_length_column": ad, "dc_day_length_column": ad, "ffmc0": ondalık metin, "dmc0": ondalık metin, "dc0": ondalık metin, "decimals": 0–8 tam sayı}`; on bir alanın hepsi zorunludur (varsayılan değer yoktur); başka alan yok; altı sütun adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir istasyonun ardışık günlük öğlen gözlemlerinden günlük FFMC, DMC, DC, ISI, BUI ve FWI. Tablonun her satırı bir gündür; satır sırası gün sırasıdır. Beceri sıralamaz, tarih okumaz, eksik günü sezmez ya da doldurmaz. Birden çok istasyon varsa tablo zincirde istasyona göre bölünür ve her istasyon ayrı çağrılır (gruplama yoktur).
- Gün uzunluğu değerleri beceriye gömülmez: DMC'nin etkin gün uzunluğu Le ve DC'nin gün uzunluğu düzeltmesi Lf her satırda sütun olarak verilir. Ay ve enleme göre değer seçmek (ör. table-join ile bir aylık tablodan eklemek) kullanıcının işidir.
- Başlangıç kodları (`ffmc0`, `dmc0`, `dc0`) beceriye gömülmez; yaygın kullanılan başlangıç değerleri için de varsayılan yoktur.
- Kapsam dışı: günlük şiddet derecesi (DSR), saatlik ya da yarım saatlik FFMC, kış sonrası DC başlangıç ayarı (overwintering), sezon başlatma/durdurma kuralları (kar örtüsü vb.), Le/Lf'nin enlemden hesaplanması, yangın davranışı tahmin sistemi (FBP) ve tehlike sınıflarına ayırma (gerekirse zincirde table-bucketize ya da table-threshold-flag ile).
- Van Wagner (1987) denklemlerinin sonraki bazı program sürümlerinde (ör. DMC yağış adımında exp(5.6348 − P/43.43) yerine 20 + 280/exp(0.023·P) yaklaşık biçimi) küçük biçim farkları vardır; bu sözleşme aşağıdaki biçimi bağlar, başka programlarla son basamaklarda fark doğabilir.

## Birimler (bağlayıcı)

- T: öğlen (yerel standart saat) hava sıcaklığı, °C. RH: öğlen bağıl nemi, yüzde, 0–100 arası sayı (`45` = %45; `0.45` %0.45 olarak okunur, beceri bunu sezmez). W: öğlen 10 m rüzgâr hızı, km/saat (m/s verilirse sonuç yanlış çıkar). r: önceki günün öğleninden bu günün öğlenine 24 saatlik yağış, mm. Le: saat benzeri etkin gün uzunluğu çarpanı (DMC). Lf: DC gün uzunluğu düzeltmesi.
- Çıktılar birimsiz kod ve indekslerdir. Beceri birim dönüşümü yapmaz ve birimi denetleyemez.

## Girdi değerleri

- T (`temperature_column`): ondalık metin, −60 ≤ T ≤ 60 (iki uç dahil).
- RH (`rh_column`): ondalık metin, 0 ≤ RH ≤ 100 (iki uç dahil).
- W (`wind_column`): ondalık metin, W ≥ 0; üst sınır yoktur (yalnız 32 tam basamak ve taşma kuralı).
- r (`rain_column`): ondalık metin, r ≥ 0; üst sınır yoktur.
- Le (`dmc_day_length_column`): ondalık metin, Le ≥ 0; üst sınır yoktur.
- Lf (`dc_day_length_column`): ondalık metin, işareti serbesttir (kış aylarında eksidir); sınır yoktur.
- `ffmc0`: JSON metni olarak ondalık metin (`{"ffmc0": 85}` geçersiz), 0 ≤ ffmc0 ≤ 101 (iki uç dahil).
- `dmc0`: JSON metni olarak ondalık metin, dmc0 ≥ 0. `dc0`: JSON metni olarak ondalık metin, dc0 ≥ 0. Üst sınır yoktur.
- `-0` sıfırdır ve sıfırın geçerli olduğu her yerde geçerlidir (W, r, Le, `dmc0`, `dc0`, `ffmc0` için `-0` geçerli ve 0'dır).
- Üç başlangıç kodu sabittir (sütundan verilemez) ve satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); altı çıkış sütununun hepsine aynı değer uygulanır; satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Kayan nokta, `math` modülü, `power` ve `**` ile kesirli üs YASAKTIR. Girdi metinleri kesin Decimal'e çevrilir (çevirme yuvarlamaz). Python `decimal` bağlamı K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Bütün sabitler aşağıda yazıldığı biçimde kesin Decimal metinleridir (ör. `147.2`, `59.5`, `0.000001`, `49300000`). Her adım tam olarak yazıldığı sırayla ve K'de (K.add, K.subtract, K.multiply, K.divide, K.minus, K.sqrt, K.ln, K.exp) yapılır; iç içe yazılmış işlem içten dışa yapılır, işlenen sırası yazıldığı gibidir. Karşılaştırmalar (`>`, `≤` vb.) Decimal değerlerinin kesin sayısal karşılaştırmasıdır.

Yardımcı işlemler:
- L10 = K.ln(10) bir kez hesaplanır (= `2.3025850929940456840179914546843642076011014886288`).
- Üs(x, p), p yazılı kesirli sabit: x = 0 ise sonuç 0'dır (K.ln çağrılmaz); x > 0 ise K.exp(K.multiply(p, K.ln(x))). Bu sözleşmede x hiçbir zaman eksi olmaz. x = 1 ise sonuç kesin 1'dir.
- On(k) = 10^(−k): g = K.multiply(k, L10); sonuç K.exp(K.minus(g)).
- Kök(x) = K.sqrt(x) (x ≥ 0; Kök(0) = 0).
- Kuvvet 2 ve 8 kesin çarpmayla: x² = K.multiply(x, x); x⁸ için x2 = K.multiply(x, x), x4 = K.multiply(x2, x2), x8 = K.multiply(x4, x4).
- Nem dönüşümü Nem(F) (FFMC'den ince ölü örtü nemi): K.divide(K.multiply(147.2, K.subtract(101, F)), K.add(59.5, F)).

Gün döngüsü: önceki günün değerleri Fö, Pö, Dö olarak tutulur. İlk satırdan önce Fö = `ffmc0`, Pö = `dmc0`, Dö = `dc0` (kesin Decimal). Her satırda (tablo sırasıyla) önce FFMC, DMC ve DC birbirinden bağımsız hesaplanır, sonra ISI (FFMC'den), BUI (DMC ve DC'den), FWI (ISI ve BUI'den). Ertesi güne taşınan Fö, Pö, Dö bu günün **50 basamaklı hesap değerleridir** (sınırlamalar uygulanmış, `decimals`'a yuvarlanmamış); yuvarlanmış çıkış değeri hiçbir zaman taşınmaz.

### FFMC (ince ölü örtü nem kodu; Van Wagner 1987 Eş. 1–10)

1. mo = Nem(Fö).
2. Yağış: r > `0.5` ise (r = 0.5 yağışsız sayılır):
   - rf = K.subtract(r, 0.5)
   - a1 = K.subtract(251, mo); a2 = K.divide(100, a1); a3 = K.exp(K.minus(a2))
   - a4 = K.divide(6.93, rf); a5 = K.exp(K.minus(a4)); a6 = K.subtract(1, a5)
   - a7 = K.multiply(42.5, rf); a8 = K.multiply(a7, a3); a9 = K.multiply(a8, a6)
   - mo ≤ 150 ise: mr = K.add(mo, a9).
   - mo > 150 ise: s1 = K.subtract(mo, 150); s2 = K.multiply(s1, s1); s3 = K.multiply(0.0015, s2); s4 = K.multiply(s3, Kök(rf)); mr = K.add(K.add(mo, a9), s4).
   - mr > 250 ise mr = 250 (250'ye eşitse değişmez). Sonra mo = mr.
   - r ≤ 0.5 ise mo değişmez.
3. Kuruma dengesi Ed:
   - e1 = Üs(RH, 0.679); e2 = K.multiply(0.942, e1)
   - e3 = K.subtract(RH, 100); e4 = K.divide(e3, 10); e5 = K.exp(e4); e6 = K.multiply(11, e5)
   - e7 = K.subtract(21.1, T); e8 = K.multiply(0.18, e7); e9 = K.multiply(0.115, RH); e10 = K.exp(K.minus(e9)); e11 = K.subtract(1, e10); C = K.multiply(e8, e11)
   - Ed = K.add(K.add(e2, e6), C)
4. Ortak çarpanlar: t1 = K.multiply(0.0365, T); t2 = K.exp(t1); t3 = K.multiply(0.581, t2); sw = Kök(W).
   Hız işlevi Hız(h), h ∈ [0, 1] için: h17 = Üs(h, 1.7); h8 = h'nin sekizinci kuvveti (yukarıdaki üç çarpma); k1 = K.multiply(0.424, K.subtract(1, h17)); k2 = K.multiply(K.multiply(0.0694, sw), K.subtract(1, h8)); Hız(h) = K.add(k1, k2).
5. Dallanma (mo, 2. adımdan sonraki değerdir):
   - mo > Ed (kuruma): h = K.divide(RH, 100); ko = Hız(h); kd = K.multiply(ko, t3); x1 = K.subtract(mo, Ed); x2 = On(kd); x3 = K.multiply(x1, x2); m = K.add(Ed, x3).
   - mo < Ed: ıslanma dengesi Ew hesaplanır: w1 = Üs(RH, 0.753); w2 = K.multiply(0.618, w1); w3 = K.multiply(10, e5); Ew = K.add(K.add(w2, w3), C).
     - mo < Ew (ıslanma): h' = K.divide(K.subtract(100, RH), 100); kl = Hız(h'); kw = K.multiply(kl, t3); y1 = K.subtract(Ew, mo); y2 = On(kw); y3 = K.multiply(y1, y2); m = K.subtract(Ew, y3).
     - mo ≥ Ew: m = mo.
   - mo = Ed: m = mo (Ew hesaplanmaz).
6. f1 = K.subtract(250, m); f2 = K.multiply(59.5, f1); f3 = K.add(147.2, m); F = K.divide(f2, f3).
7. F > 101 ise F = 101; F < 0 ise F = 0 (uçlara eşitlik değişmez). Bu F günün FFMC değeridir ve ertesi günün Fö'sü olur.

Notlar: Fö ∈ [0, 101] olduğundan mo ∈ [0, 249.86…] ve a1 ≥ 1'dir. Sıcak ve çok kuru havada Ed ve dolayısıyla m eksi olabilir (ör. T = 60, RH = 5); f3 yine pozitiftir ve 7. adım F'yi 101'de keser. RH = 100 iken kurumada h = 1, Hız = 0, On(0) = 1 ve m = mo çıkar (kuruma olmaz).

### DMC (duff nem kodu; Eş. 11–17)

1. Yağış: r > `1.5` ise (r = 1.5 yağışsız sayılır):
   - re = K.subtract(K.multiply(0.92, r), 1.27)  (r > 1.5 olduğundan re > 0)
   - q1 = K.divide(Pö, 43.43); q2 = K.subtract(5.6348, q1); q3 = K.exp(q2); Mo = K.add(20, q3)
   - b: Pö ≤ 33 ise b = K.divide(100, K.add(0.5, K.multiply(0.3, Pö))); 33 < Pö ≤ 65 ise b = K.subtract(14, K.multiply(1.3, K.ln(Pö))); Pö > 65 ise b = K.subtract(K.multiply(6.2, K.ln(Pö)), 17.2). (Pö = 33 ilk, Pö = 65 ikinci dala gider.)
   - u1 = K.multiply(1000, re); u2 = K.multiply(b, re); u3 = K.add(48.77, u2); u4 = K.divide(u1, u3); Mr = K.add(Mo, u4)
   - v1 = K.subtract(Mr, 20); v2 = K.ln(v1); v3 = K.multiply(43.43, v2); Pr = K.subtract(244.72, v3)
   - Pr < 0 ise Pr = 0. Sonra Pö = Pr.
   - r ≤ 1.5 ise Pö değişmez.
2. Kuruma: Tk = T < −1.1 ise −1.1, değilse T (T = −1.1 değişmez). k1 = K.add(Tk, 1.1); k2 = K.subtract(100, RH); k3 = K.multiply(1.894, k1); k4 = K.multiply(k3, k2); k5 = K.multiply(k4, Le); Kd = K.multiply(k5, 0.000001).
3. P = K.add(Pö, K.multiply(100, Kd)). Bu P günün DMC değeridir ve ertesi günün Pö'sü olur. (Kd ≥ 0 ve Pö ≥ 0 olduğundan P ≥ 0'dır; ayrıca kesme yoktur.)

### DC (kuraklık kodu; Eş. 18–23)

1. Yağış: r > `2.8` ise (r = 2.8 yağışsız sayılır):
   - rd = K.subtract(K.multiply(0.83, r), 1.27)
   - o1 = K.divide(Dö, 400); o2 = K.exp(K.minus(o1)); Qo = K.multiply(800, o2)
   - Qr = K.add(Qo, K.multiply(3.937, rd))
   - z1 = K.divide(800, Qr); z2 = K.ln(z1); Dr = K.multiply(400, z2)
   - Dr < 0 ise Dr = 0. Sonra Dö = Dr.
   - r ≤ 2.8 ise Dö değişmez.
2. Kuruma: Tc = T < −2.8 ise −2.8, değilse T. V = K.add(K.multiply(0.36, K.add(Tc, 2.8)), Lf); V < 0 ise V = 0.
3. D = K.add(Dö, K.multiply(0.5, V)). Bu D günün DC değeridir ve ertesi günün Dö'sü olur.

### ISI (ilk yayılma indeksi; Eş. 24–26)

1. mf = Nem(F) (bu günün 7. adımdan sonraki F'si; F = 101 ise mf = 0).
2. fW = K.exp(K.multiply(0.05039, W)).
3. g1 = K.exp(K.minus(K.multiply(0.1386, mf))); g2 = K.multiply(91.9, g1); g3 = Üs(mf, 5.31); g4 = K.divide(g3, 49300000); g5 = K.add(1, g4); fF = K.multiply(g2, g5).
4. R = K.multiply(K.multiply(0.208, fW), fF). Bu R günün ISI değeridir.

### BUI (birikim indeksi; Eş. 27)

1. P = 0 ise U = 0 (P = D = 0 durumundaki 0/0'ı önler; D > 0 iken de birinci dalın sonucuyla aynıdır).
2. Değilse c = K.multiply(0.4, D).
   - P ≤ c ise: U = K.divide(K.multiply(K.multiply(0.8, P), D), K.add(P, c)).
   - P > c ise: y1 = K.multiply(0.8, D); y2 = K.add(P, c); y3 = K.divide(y1, y2); y4 = K.subtract(1, y3); y5 = K.multiply(0.0114, P); y6 = Üs(y5, 1.7); y7 = K.add(0.92, y6); y8 = K.multiply(y4, y7); U = K.subtract(P, y8).
3. U < 0 ise U = 0. Bu U günün BUI değeridir.

### FWI (yangın hava indeksi; Eş. 28–30)

1. U ≤ 80 ise fD = K.add(K.multiply(0.626, Üs(U, 0.809)), 2); U > 80 ise fD = K.divide(1000, K.add(25, K.multiply(108.64, K.exp(K.minus(K.multiply(0.023, U)))))).
2. B = K.multiply(K.multiply(0.1, R), fD).
3. B > 1 ise: j1 = K.ln(B); j2 = K.multiply(0.434, j1); j3 = Üs(j2, 0.647); j4 = K.multiply(2.72, j3); S = K.exp(j4). B ≤ 1 ise S = B (B = 1 ise S = 1). Bu S günün FWI değeridir.

### Yuvarlama, yazım ve sınır

- F, P, D, R, U, S ayrı ayrı `decimals` kesir basamağına `half_up` ile yuvarlanır (`quantize`, ROUND_HALF_UP; yuvarlamayı kendisi bozmayacak yeterli duyarlıklı bir bağlamda, ör. prec=100). `half_up` yalnız bu son adımda ve 50 basamaklı değerlere uygulanır, matematiksel kesin değere değil.
- Her zaman tam `decimals` kesir basamağı yazılır (`decimals` 0 ise nokta yazılmaz). Altı değer de ≥ 0'dır; yuvarlanınca sıfır kalan değer `0`, `0.00` gibi yazılır; `-0` ya da `0E-…` biçimi yazılmaz.
- `ln`, `exp` ve `sqrt` Python `decimal`'de doğru yuvarlanır (ROUND_HALF_EVEN); öteki adımlar da K'nin tanımlı yuvarlamasıyla yapıldığından bütün değerler her platformda bayt bayt aynıdır. Başka işlem sırası (ör. 10^(−k)'yi `power` ile, Ed'yi farklı gruplayarak, √W'yi Üs(W, 0.5) ile, yuvarlanmış değeri taşıyarak) farklı sonuç verebilir ve bu sözleşmeye aykırıdır.
- 32 tam basamak sınırı: herhangi bir günün yuvarlanmış altı değerinden birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. W = 1500 ile ISI ≈ 2.3 × 10^33) bütün girdi geçersizdir. K'de doğan `InvalidOperation` ya da `Overflow` (ör. W = 100000000 ile fW taşar) ve son `quantize` adımında doğan `InvalidOperation` da INVALID_INPUT'tur. Alt taşma tuzak değildir (çok büyük kd ile On(kd) sıfıra iner ve geçerlidir).

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`17.0` yine `17.0`), ardından sabit adlı altı sütun bu sırayla: `ffmc`, `dmc`, `dc`, `isi`, `bui`, `fwi`. Satır sayısı ve sırası değişmez; her satırın değerleri o günün değerleridir.
- Bu altı addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `FFMC` ya da `Fwi` farklı addır ve sorun değildir).
- Satırlar bağımsız değildir: her gün bir önceki satırın değerlerinden hesaplanır. Aynı tarihli ya da birebir aynı satırlar ayrı ardışık günler olarak işlenir; tarih sütunu (varsa) denetlenmez, anahtar teklik denetimi yoktur.
- Satırsız tablo: yalnız altı sütun adı eklenir, `rows` boş kalır. Başlangıç kodları, `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`T` ile `t` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen altı sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler ve üç başlangıç kodu buna uyar. Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 17"`), `+17`, `.5`, `17.`, `17,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; eksik güne varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan (hangi satırda olursa olsun) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler adımların 50 basamaklı sonuçlarıdır)

Örnek 1 (üç gün, `decimals` 2; 1. gün yağışsız kuruma; 2. gün FFMC ve DMC yağışı, DC yağışı yok; 3. gün üç kodda yağış):

Girdi: `{"table":{"columns":["tarih","sicaklik","nem","ruzgar","yagis","Le","Lf"],"rows":[["2026-04-13","17","42","25","0","12.8","0.9"],["2026-04-14","20","21","25","2.4","12.8","0.9"],["2026-04-15","5","90","10","8","12.8","0.9"]]},"temperature_column":"sicaklik","rh_column":"nem","wind_column":"ruzgar","rain_column":"yagis","dmc_day_length_column":"Le","dc_day_length_column":"Lf","ffmc0":"85","dmc0":"6","dc0":"15","decimals":2}`

Hesap:
- 1. gün: mo = `16.298961937716262975778546712802768166089965397924`; yağış yok; Ed = `12.684336354649730396033092846062303178304774667248`; mo > Ed → ko = `0.67363767177188739569826365695165620454955393204917`, kd = `0.72791760748579510138843619273914173183896402179461`, m = `13.360646201361487888630883389060943182798149310620`; F = `87.692980092774430676850383093378849925803608809192` → `87.69`. Kd = `0.02545051136`; P = `8.54505113600` → `8.55`. V = 8.028; D = 19.0140 → `19.01`. mf = `13.307654543776433702371973503456896564164104883469`; fW = `3.5245402421537820882476913857201844556847184419520`; fF = `14.805069390333840770678996415908780605532962561365`; R = `10.853661073655042676420593385045170088729159185601` → `10.85`. P > 0.4D → U = `8.4904265358371850391117047340607927224771454325704` → `8.49`. fD = `5.5324685636240889318857692676426800858180247688293`; B = `6.0047538690227000860227841535708156875543670268214`; S = `10.096371392382347403179302480597921713579960647410` → `10.10`.
- 2. gün (Fö, Pö, Dö 1. günün 50 basamaklı değerleridir): mo = `13.307654543776433702371973503456896564164104883469`; rf = 1.9; a9 = `51.637123921805964505164185609187986931894941846088`; mo ≤ 150 → mr = `64.944778465582398207536159112644883496059046729557`; Ed = `7.6289223516041506186079005932210396381194945994197`; kuruma: kd = `0.89352893313935937184743368066111433346406878998583`, m = `14.952880444048774991829341768908494019730539980607`; F = `86.247642195938413335280210597527358718414668962629` → `86.25`. DMC yağışı: re = 0.938; Mo = `249.99220712758046938996901659656075192940410052290`; Pö ≤ 33 → b = `32.642239021361064502752301673736080806114434326648`; Mr = `261.80753230489059781596010727452067876753228030719`; Pr = `6.36998908919496951927004823891186365590370336953`; Kd = `0.04041099008`; P = `10.41108809719496951927004823891186365590370336953` → `10.41`. DC: r = 2.4 ≤ 2.8 yağışsız; V = 9.108; D = 23.5680 → `23.57`. mf = `14.899363283273618626476228426528748140874603119561`; R = `8.8375743849077905530504528698108945976866514744739` → `8.84`. U = `10.364136209703974445696080775551399594678568115618` → `10.36`. fD = `6.1508842295975532817342467910963508446832922298018`; B = `5.4358896912024626108265386158857576265598193024774`; S = `9.2838792845465897279312156969790043729385757861023` → `9.28`.
- 3. gün: mo = `14.899363283273618626476228426528748140874603119561`; rf = 7.5; mr = `140.75556034573669347994305322733054288721134240338`; Ed = `26.942351026014995356680508183822016421333725880558`; kuruma: kd = `0.13564491115330003192952999385126718312354791009534`, m = `110.22370143490576456778537026193629875612645687855`; F = `32.307397175415614657981834748047585462447193951286` → `32.31`. DMC: re = 6.09; Mo = `240.31952594780587381525681353494917994628260265819`; b = `27.598948633293514116459710010894605256293339018078`; Mr = `268.40376612057523076801733558557836203501871003000`; Pr = `5.20113913727515710183655374984410541800151140545`; Kd = `0.00147883520`; P = `5.34902265727515710183655374984410541800151140545` → `5.35`. DC yağışı: rd = 5.37; Qo = `754.22575097229954336766766935924343843390670396896`; Qr = `775.36744097229954336766766935924343843390670396896`; Dr = `12.509877315640859422956535433880012981889527883347`; V = 3.708; D = `14.363877315640859422956535433880012981889527883347` → `14.36`. R = `0.010490046247974505435185038371206483543886018234809` → `0.01`. U = `5.5402006848992994610415970080652698549776107011334` → `5.54`. B = `0.0047214053151956124012488778135416004104797357543226` ≤ 1 → S = B → `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["tarih","sicaklik","nem","ruzgar","yagis","Le","Lf","ffmc","dmc","dc","isi","bui","fwi"],"rows":[["2026-04-13","17","42","25","0","12.8","0.9","87.69","8.55","19.01","10.85","8.49","10.10"],["2026-04-14","20","21","25","2.4","12.8","0.9","86.25","10.41","23.57","8.84","10.36","9.28"],["2026-04-15","5","90","10","8","12.8","0.9","32.31","5.35","14.36","0.01","5.54","0.00"]]}}}`, çıkış 0.

(Kaba denetim: aynı girdi `decimals` 1 ile ilk iki günde `87.7, 8.5, 19.0, 10.9, 8.5, 10.1` ve `86.2, 10.4, 23.6, 8.8, 10.4, 9.3` verir; bunlar yaygın yayımlanmış örnek koşunun ilk iki günüyle uyumludur. Bu uyum bellekten yapılmış bir denetimdir, bağlayıcı değildir. Taşıma kuralı denetimi: 2. gün yuvarlanmış 1. gün değerleri `87.7`, `8.5`, `19.0` taşınarak hesaplansaydı `dmc` `10.37`, `dc` `23.55`, `bui` `10.33` çıkardı; doğru sonuç yukarıdakidir.)

Örnek 2 (iki gün, `decimals` 3; mo > 150 ile yağış dalı, DMC'de 33 < Pö ≤ 65 dalı, iki sıcaklık kesmesi, RH = 100 ile kuruma olmaması, W = 0, DC yağışında Dr < 0 → 0, V < 0 → 0, D = 0 iken BUI'nin ikinci dalı):

Girdi: `{"table":{"columns":["gun","T","H","W","r","Le","Lf"],"rows":[["1","-5","100","0","5","6.5","-1.6"],["2","12","60","15","0","9","1.5"]]},"temperature_column":"T","rh_column":"H","wind_column":"W","rain_column":"r","dmc_day_length_column":"Le","dc_day_length_column":"Lf","ffmc0":"10","dmc0":"40","dc0":"0","decimals":3}`

Hesap:
- 1. gün: mo = `192.73669064748201438848920863309352517985611510791`; rf = 4.5; a9 = `27.003108029594354917902895035645923489212238663450`; mo > 150 → s4 = `5.8116478956346608679855778598871240017930926466729`, mr = `225.55144657271103017437768152862657267086144641803`; Ed = `37.178774727064211947352955675300292845487124705384`; mo > Ed, h = 1 → ko = 0, kd = 0, On(0) = 1 → m = mo; F = `3.9025708479442044444004865985089213400183308167917` → `3.903`. DMC: re = 3.33; Mo = `131.47247118429098190241270147333906563171614987457`; 33 < 40 ≤ 65 → b = `9.2044567096518828062918075931190674531222677154459`; Mr = `173.40101241664684052929872783005973887068356024626`; Pr = `26.13440012319055463299938702422741006493786231815`; T = −5 < −1.1 → Tk = −1.1, Kd = 0; P = Pr → `26.134`. DC: rd = 2.88; Qo = 800; Qr = 811.33856; z2 < 0 → Dr = 0; T < −2.8 → Tc = −2.8, V = −1.6 < 0 → V = 0; D = 0 → `0.000`. mf = `225.42842317010001584570046428879128501581254447069`; fW = 1; fF = `1.5692419810171701363345080238221522125999306488989E-7`; R = `3.2640233205157138835757766895500766022078557497097E-8` → `0.000`. P > 0, c = 0, P > c → y3 = 0, y4 = 1, U = `25.086756372101450281474174246753309034939298720372` → `25.087`. fD = `10.486428246936670961835995440566835861002705900440`; B = `3.4227946346916009218665953511471221905209909377751E-8` ≤ 1 → S = B → `0.000`.
- 2. gün: mo = `225.42842317010001584570046428879128501581254447069`; Ed = `17.022849441095604635151360201972891228926381571001`; kuruma: kd = `0.45947964064557270294686721040301080747162822279188`, m = `89.371375737251561965268691370507743378357733007065`; F = `40.399659992037581178496475478558933114987488409328` → `40.400`. Kd = `0.0089321040`; P = `27.02761052319055463299938702422741006493786231815` → `27.028`. V = 6.828; D = 3.4140 → `3.414`. R = `0.079749318572782137875842713843900470920562342152131` → `0.080`. U = `26.073958871360938033637763717203724556517281566237` → `26.074`. fD = `10.755597264700952188996907767054251161821289204234`; B = `0.085775155270318040643008805660767081196857384560890` → S = B → `0.086`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","T","H","W","r","Le","Lf","ffmc","dmc","dc","isi","bui","fwi"],"rows":[["1","-5","100","0","5","6.5","-1.6","3.903","26.134","0.000","0.000","25.087","0.000"],["2","12","60","15","0","9","1.5","40.400","27.028","3.414","0.080","26.074","0.086"]]}}}`, çıkış 0.

Örnek 3 (iki gün, `decimals` 2; F > 101 kesmesi ve mf = 0, RH = 0, U > 80 ile fD'nin ikinci dalı, B > 1; 2. gün mo = 0 iken yağış, DMC'de Pö > 65 dalı, DC yağışı):

Girdi: `{"table":{"columns":["gun","T","RH","W","r","Le","Lf"],"rows":[["1","35","0","60","0","13.9","6.4"],["2","30","15","40","3","13.9","6.4"]]},"temperature_column":"T","rh_column":"RH","wind_column":"W","rain_column":"r","dmc_day_length_column":"Le","dc_day_length_column":"Lf","ffmc0":"99","dmc0":"150","dc0":"500","decimals":2}`

Hesap:
- 1. gün: mo = `1.8574132492113564668769716088328075709779179810726`; RH = 0 → e1 = 0, e11 = 0, C = 0; Ed = `0.00049939922738733336689150667116605671261709897753222`; kuruma: h = 0 → h17 = 0, h8 = 0; ko = `0.96157008845358946366288203748979706598360953269447`, kd = `2.0043256222328196377375030400635738653052769088633`, m = `0.018884505019122602353733672739215304295632357305422`; F = 101.03… > 101 → F = 101 → `101.00`. Kd = `0.09503902600`; P = `159.50390260000` → `159.50`. V = 20.008; D = 510.0040 → `510.00`. mf = 0 → g1 = 1, g3 = 0, fF = 91.9; fW = `20.561080649930927047228126229941966611056144211461`; R = `393.02916883955965669317507851058668016366040783092` → `393.03`. c = 204.0016; P ≤ c → U = `179.02920920814781635715464407388038257443423911460` → `179.03`. U > 80 → fD = `37.356758825986290878194811482202079415670960421566`; B = `1468.2295871917276298377684561284002986651748971039` > 1 → S = `308.47646838346124159992644477534665342922522571424` → `308.48`.
- 2. gün: Fö = 101 → mo = 0; rf = 2.5; mo ≤ 150 → mr = a9 = `66.874026739990460050036281115428486557652095319095`; Ed = `4.6096961773576239517525453615261722313354701816486`; kuruma: kd = `1.4693814104481777854276674787347754611308335660848`, m = `6.7224938639924005929749939730621219794879032695682`; F = `94.040911446527956963904669579617001791290539563611` → `94.04`. DMC: re = 1.49; Mo = `27.114490220918140212970697646749093988573251478222`; Pö > 65 → b = `14.246824015750444297410854836401876554526421526405`; Mr = `48.400883304325911424673997376338405044927927526975`; Pr = `99.38496867502700016928362616220226628107919264668`; Kd = `0.06959436710`; P = `106.34440538502700016928362616220226628107919264668` → `106.34`. DC: rd = 1.22; Qo = `223.54253914055729302935244486717659351061631336468`; Qr = `228.34567914055729302935244486717659351061631336468`; Dr = `501.50044412271267407835599488484608092930575239212`; V = 18.208; D = `510.60444412271267407835599488484608092930575239212` → `510.60`. R = `56.932704183752515549037954533890410699045145232369` → `56.93`. U = `139.86436992586574855476997601362733928102274792543` → `139.86`. fD = `34.066583029698348606524047074771314665139878547453`; B = `193.95026941810596183712843533700847444323767966721`; S = `103.97727352767504125669400041521290839342710574289` → `103.98`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","T","RH","W","r","Le","Lf","ffmc","dmc","dc","isi","bui","fwi"],"rows":[["1","35","0","60","0","13.9","6.4","101.00","159.50","510.00","393.03","179.03","308.48"],["2","30","15","40","3","13.9","6.4","94.04","106.34","510.60","56.93","139.86","103.98"]]}}}`, çıkış 0.

Örnek 4 (tek gün, `decimals` 0; ıslanma dalı ve RH = 100 ile h' = 0, P = 0 ile BUI = 0):

Girdi: `{"table":{"columns":["T","RH","W","r","Le","Lf"],"rows":[["-5","100","0","0","6.5","-1.6"]]},"temperature_column":"T","rh_column":"RH","wind_column":"W","rain_column":"r","dmc_day_length_column":"Le","dc_day_length_column":"Lf","ffmc0":"95","dmc0":"0","dc0":"0","decimals":0}`

Hesap: mo = `5.7165048543689320388349514563106796116504854368932`; Ed = `37.178774727064211947352955675300292845487124705384`; mo < Ed → Ew = `34.512696834264051467231263236254209988704107739864`; mo < Ew → h' = 0, kl = 0.424, kw = `0.20525003792388064107558290089085421477180502333820`, m = `16.561846650343210212487568674756962556308406647729`; F = `84.815666215348392870195722370390571482177969505892` → `85`. Kd = 0 → P = 0 → `0`. V = 0 → D = 0 → `0`. mf = `16.507798464137557321254931684917874473005149157405`; fW = 1; fF = `9.8782173031174215422211494289570027410224212578982`; R = `2.0546691990484236807819990812230565701326636216428` → `2`. P = 0 → U = 0 → `0`. fD = 2; B = `0.41093383980968473615639981624461131402653272432856` ≤ 1 → S = B → `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["T","RH","W","r","Le","Lf","ffmc","dmc","dc","isi","bui","fwi"],"rows":[["-5","100","0","0","6.5","-1.6","85","0","0","2","0","0"]]}}}`, çıkış 0.

Örnek 5 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["tarih","sicaklik","nem","ruzgar","yagis","Le","Lf","ffmc","dmc","dc","isi","bui","fwi"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `ffmc0` `"101.01"`, `dmc0` `"-1"`, `dc0` `15` (JSON sayısı) ya da `decimals` `9` INVALID_INPUT verir.

Örnek 6 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): T `"60.01"` ya da `"-60.5"`; RH `"100.01"` ya da `"-1"`; W `"-0.1"`; r `"-0.1"`; Le `"-0.1"`; herhangi bir günde adı geçen sütunda `""`, `" 17"`, `"17,5"`, `"1e2"`; `ffmc0` `"-0.1"` ya da `"101.5"`; `dmc0` ya da `dc0` `"-0.01"`; başlangıç kodlarından biri eksik; başlangıç kodu JSON sayısı (`85`); iki parametreye aynı sütun adı (ör. `dmc_day_length_column` ile `dc_day_length_column` aynı); adı geçen sütun tabloda yok; tabloda `ffmc`, `dmc`, `dc`, `isi`, `bui` ya da `fwi` adlı sütun var; `decimals` `-1`, `2.0` ya da `"2"`; fazladan alan (ör. `"dsr_column":"dsr"` ya da `"month_column":"ay"`); Örnek 1'in 1. gününde W `"1500"` (ISI'nin tam kısmı 34 basamak, 32 tam basamağı aşar) ya da W `"100000000"` (fW taşar).

Sınır değerleri (geçerlidir, yukarıdaki dallara göre gider): r = `0.5`, `1.5`, `2.8` yağışsız sayılır; mo = 150 birinci yağış formülüne, Pö = 33 ve Pö = 65 alt dallara, P = c ve U = 80 birinci dallara gider; mo = Ed ve mo = Ew'de m = mo; B = 1'de S = 1; T = −1.1 ve T = −2.8 kesmeyle aynı sonucu verir; RH = 0 ve RH = 100, W = 0, `ffmc0` = 0 ve 101 geçerlidir.
