from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "fire-weather-index"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the six daily Canadian Forest Fire Weather Index codes (FFMC, DMC, DC, ISI, BUI, FWI) for one "
            "station from day-ordered noon weather rows and given start codes, and append them as new table columns.")
GOVDE = """Görev: tek istasyonun gün sıralı hava tablosundan, verilen başlangıç kodlarıyla başlayarak her gün için Kanada Orman Yangını Hava İndeksi (FWI) sisteminin altı bileşenini (FFMC, DMC, DC, ISI, BUI, FWI) hesaplar ve altı sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: C. E. Van Wagner, "Development and Structure of the Canadian Forest Fire Weather Index System", Canadian Forestry Service, Forestry Technical Report 35, Ottawa, 1987 (Kanada hükümeti yayını, ücretsiz kamuya açık); aynı denklemlerin program anlatımı C. E. Van Wagner ve T. L. Pickett, "Equations and FORTRAN program for the Canadian Forest Fire Weather Index System", Forestry Technical Report 33, 1985. Yalnız denklemler kendi sözlerimizle alınmıştır; FORTRAN programı, gün uzunluğu tabloları ve uygulama bağlamındaki depolar (ör. springboardmentor101v/fire-weather-index) kopyalanmamış, kod alınmamıştır. Bu oturumda ağ olmadığından denklemler kaynak belgeyle yeniden karşılaştırılamadı; bağlayıcı olan bu sözleşmedeki denklemler, dallanma koşulları ve işlem sırasıdır.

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
- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hücreler ve üç başlangıç kodu buna uyar. Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 17"`), `+17`, `.5`, `17.`, `17,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; eksik güne varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan (hangi satırda olursa olsun) bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: sabit bağlam ve sabit işlem sırası; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.
"""
KOD = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "temperature_column", "rh_column", "wind_column", "rain_column", "dmc_day_length_column",
                 "dc_day_length_column", "ffmc0", "dmc0", "dc0", "decimals"],
    "description": ("Gün sıralı hava tablosu, sıcaklık, bağıl nem, rüzgâr, yağış, DMC gün uzunluğu (Le) ve DC gün "
                    "uzunluğu düzeltmesi (Lf) sütunlarının adları, üç başlangıç kodu ve kesir basamağı."),
    "properties": {
        "table": TABLO,
        "temperature_column": SUTUN_ADI, "rh_column": SUTUN_ADI, "wind_column": SUTUN_ADI,
        "rain_column": SUTUN_ADI, "dmc_day_length_column": SUTUN_ADI, "dc_day_length_column": SUTUN_ADI,
        "ffmc0": KOD, "dmc0": KOD, "dc0": KOD,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["dry-spell", "rain-and-dry-days"]
SINIRLAR = ["bui-fd-split", "decimals-range", "dmc-rain-branches", "ffmc-rain-150", "fraction-digits-max",
            "integer-digits-max", "no-rows", "nonnegative-inputs", "rain-thresholds", "rh-range", "start-code-range",
            "temperature-clamps", "temperature-range"]
UCLAR = ["between-equilibria", "bui-negative-clamp", "carry-unrounded", "code-clamps-zero", "decimal-forms",
         "duplicate-rows", "ffmc-clamps", "fwi-small-b", "name-matching", "negative-zero", "unchecked-columns",
         "underflow-not-error", "wetting-branch"]
KAPSAM = {
    "rain-and-dry-days": ("Sözleşmenin Örnek 1'i: üç gün, `decimals` 2; 1. gün yağışsız kuruma, 2. gün FFMC ve DMC "
                          "yağışı (DC yağışsız), 3. gün üç kodda yağış."),
    "dry-spell": ("Dört yağışsız yaz günü, `decimals` 1; sıcaklık sütununun adı tek boşluk, ilk iki satır birebir "
                  "aynı, `FFMC` ve `not` adlı denetlenmeyen sütunlarda boş ve sayı olmayan hücreler."),
    "temperature-range": "T = −60 ve T = `060.00` geçerli; `60.01` ve `-60.01` INVALID_INPUT.",
    "rh-range": "RH = 0 ve RH = `100.0` geçerli; `100.01` ve `-0.01` INVALID_INPUT.",
    "nonnegative-inputs": ("W, r, Le için 0 ve `-0` geçerli; her birinde `-0.00000001` (hemen dışı) "
                           "INVALID_INPUT."),
    "start-code-range": ("`ffmc0` 0 ve 101, `dmc0` ve `dc0` 0 geçerli; `ffmc0` `101.00000001` ve `-0.00000001`, "
                         "`dmc0` ve `dc0` `-0.00000001`, JSON sayısı olarak `ffmc0` INVALID_INPUT."),
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve −1 INVALID_INPUT.",
    "rain-thresholds": ("r = 0.5, 1.5, 2.8 ilgili kodda yağışsız; hemen üstü 0.50000001, 1.50000001, 2.80000001 "
                        "yağış dalına girer."),
    "ffmc-rain-150": "`ffmc0` 20 ile mo ≈ 149.977 ≤ 150 birinci, `ffmc0` 19.99 ile mo ≈ 150.015 > 150 ikinci formül.",
    "dmc-rain-branches": ("Yağışlı günde Pö = 33 birinci, 33.00000001 ikinci; Pö = 65 ikinci, 65.00000001 üçüncü b "
                          "dalı."),
    "bui-fd-split": ("P = c = 80 ile BUI birinci dalı ve U = 80 ile fD birinci dalı; P = 80.0000001 ile BUI ikinci "
                     "dalı ve U > 80 ile fD ikinci dalı."),
    "temperature-clamps": ("T = −1.1 ve −2.8 kesmeyle aynı; hemen üstü −1.09999999 (Kd > 0) ve −2.799 (V > 0) "
                           "kesilmez; Le = 100000 (üst sınır yok)."),
    "integer-digits-max": ("32 tam basamaklı `dmc`, `dc` ve `isi` (W = 1430) geçerli; `decimals` 1 ile `dmc`'nin "
                           "10^32'ye yuvarlanması, W = 1500 ile 34 basamaklı ISI ve W = 100000000 ile fW taşması "
                           "INVALID_INPUT."),
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli; 9 kesir basamaklı Le hücresi INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı sütun adı eklenir; satırsızken `ffmc0` `101.01` INVALID_INPUT.",
    "carry-unrounded": ("Örnek 1 `decimals` 1 ile: ertesi güne yuvarlanmamış 50 basamaklı değerler taşınır "
                        "(2. gün `10.4`, `23.6`, `10.4`)."),
    "ffmc-clamps": ("F > 101 → 101 ve mf = 0 (RH = 0 ya da T = 60, RH = 5 ile Ed < 0); mr > 250 → 250 ve RH = 100 ile m = 250, "
                    "F = 0."),
    "code-clamps-zero": "Pr < 0 → 0, Dr < 0 → 0, V < 0 → 0; P = 0 ile U = 0, D = 0 iken BUI ikinci dalı.",
    "between-equilibria": "Ew ≤ mo < Ed: m = mo (dört gün art arda ve kuru dönemin 4. günü).",
    "wetting-branch": "mo < Ew ıslanma dalı; RH = 100 ile h' = 0 (Örnek 4) ve RH = 0 ile kw = 0, m = 0.",
    "negative-zero": "W, r, Le, Lf hücrelerinde `-0`, `-0.0`; Kd = −0 yine P = Pö verir; çıkışta `-0` yok.",
    "decimal-forms": "`060.00`, `100.0`, `-0.0` gibi yazımlar sayısal değeriyle işlenir, hücreler aynen kalır.",
    "duplicate-rows": "Birebir aynı iki satır (aynı tarih) iki ayrı ardışık gün olarak işlenir.",
    "name-matching": "Tek boşluk sütun adı olduğu gibi eşlenir; `FFMC` adlı girdi sütunu `ffmc` ile çakışmaz.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş ve sayı olmayan hücreler denetlenmez, aynen taşınır.",
    "bui-negative-clamp": "Çok büyük P ve küçük D/P ile BUI ikinci dalı eksi çıkar → U = 0, fD = 2.",
    "underflow-not-error": "r = 0.50000001 ile rf = 10^−8, exp(−6.93·10^8) alt taşmayla sıfıra iner ve geçerlidir.",
    "fwi-small-b": "B ≤ 1 ise S = B (ör. 3·10^−8 düzeyinde B `0.000` yazılır).",
}
ORNEK_GECERLI = "rain-and-dry-days"
ORNEK_GECERSIZ = "temperature-above"
OGRETI = ("Her gün FFMC, DMC ve DC önceki günün yuvarlanmamış değerlerinden bağımsız hesaplanır; ISI FFMC ve "
          "rüzgârdan, BUI DMC ve DC'den, FWI ISI ve BUI'den türetilir. Bütün adımlar 50 basamaklı sabit Decimal "
          "bağlamında, sözleşmede yazılan sırayla yapılır; yalnız yazımda `decimals` basamağına yarımda yukarı "
          "yuvarlanır ve yuvarlanmış değer ertesi güne taşınmaz. Kesmeler (F ∈ [0, 101], mr ≤ 250, Pr, Dr, V, "
          "U ≥ 0) ve dallanma eşikleri (0.5, 1.5, 2.8 mm; 150; 33; 65; P = c; U = 80; B = 1) sonucun yönünü "
          "belirler.")
KAYNAK = ("Denklemler: C. E. Van Wagner, Development and Structure of the Canadian Forest Fire Weather Index System, "
          "Forestry Technical Report 35, Canadian Forestry Service, Ottawa, 1987; program anlatımı Van Wagner ve "
          "Pickett, Forestry Technical Report 33, 1985. Bağlayıcı olan sözleşmedeki adımlar, dallanmalar ve işlem "
          "sırasıdır. Beklenen sonuçlar beceri koşusundan önce sözleşmenin adımları elle izlenerek hesaplandı; "
          "50 basamaklı ln, exp ve karekök değerleri yalnız aritmetik denetimi için Python `decimal` ile aynı "
          "bağlamda adım adım bulundu (beceri kodu değil). Bu adım izlemesi sözleşmedeki dört elle hesaplanmış "
          "örneğin bütün 50 basamaklı ara değerlerini ve çıktılarını aynen verdi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Sözleşmedeki adımlar her gün için elle izlendi: K = 50 basamak, ROUND_HALF_EVEN; ln, exp, karekök doğru
yuvarlanmış 50 basamak. Aşağıda her vektörün dallanma kararları ve önemli ara değerler (kısaltılmış, `…`) ve
yazılan değerler var. Sütun sırası her zaman girdi sütunları + `ffmc, dmc, dc, isi, bui, fwi`. Ertesi güne 50
basamaklı değerler taşınır. Sözleşmenin Örnek 1–5'inin girdi değerleri vektör olarak kullanıldı (Örnek 2–4'te
sütun adları farklı) ve sözleşmedeki sonuçların aynısı çıktı.

Notlar:
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` `2` olur ve
  girdi geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız burada not edilir.
- Sözleşmenin adını verdiği bazı eşitlik sınırları (mo = 150, mo = Ed, mo = Ew, mr = 250, B = 1) en çok 8 kesir
  basamaklı girdilerle tam olarak elde edilemez (örn. Nem(F) = 150 için F = 29711/1486 sonlu ondalık değildir);
  bunların iki yanı sınandı, eşitliğin kendisi sınanamadı.
- F < 0 kesmesi erişilemez: Ew en çok ≈ 45 olduğundan m hiçbir zaman 250'yi aşmaz; F = 0 ise mr > 250 → 250 ve
  RH = 100 ile sınandı.

## rain-and-dry-days
- 1. gün: mo 16.29896193771626…; Ed 12.68433635464973…; mo > Ed kuruma; m 13.36064620136148…; F 87.69298009277443…; Kd 0.02545051136; V 8.028; mf 13.30765454377643…, fW 3.52454024215378…; P > c (BUI 2. dal); fD dalı 1, B 6.00475386902270… > 1; 50 basamak: 87.692980092774…, 8.54505113600, 19.0140, 10.853661073655…, 8.490426535837…, 10.096371392382…. Yazım: 87.69, 8.55, 19.01, 10.85, 8.49, 10.10.
- 2. gün: mo 13.30765454377643…; yağış (<=150) mr 64.94477846558239…; Ed 7.62892235160415…; mo > Ed kuruma; m 14.95288044404877…; F 86.24764219593841…; DMC yağışı b dalı 1, Pr 6.36998908919496…; Kd 0.04041099008; V 9.108; mf 14.89936328327361…, fW 3.52454024215378…; P > c (BUI 2. dal); fD dalı 1, B 5.43588969120246… > 1; 50 basamak: 86.247642195938…, 10.411088097194…, 23.5680, 8.837574384907…, 10.364136209703…, 9.283879284546…. Yazım: 86.25, 10.41, 23.57, 8.84, 10.36, 9.28.
- 3. gün: mo 14.89936328327361…; yağış (<=150) mr 140.75556034573669…; Ed 26.94235102601499…; mo > Ed kuruma; m 110.22370143490576…; F 32.30739717541561…; DMC yağışı b dalı 1, Pr 5.20113913727515…; Kd 0.00147883520; DC yağışı Dr 12.50987731564085…; V 3.708; mf 110.13874096069586…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 0.00472140531519… ≤ 1 → S = B; 50 basamak: 32.307397175415…, 5.349022657275…, 14.363877315640…, 0.010490046247…, 5.540200684899…, 0.004721405315…. Yazım: 32.31, 5.35, 14.36, 0.01, 5.54, 0.00.

## dry-spell
- 1. gün: mo 16.29896193771626…; Ed 10.99823843145345…; mo > Ed kuruma; m 11.87718049583418…; F 89.06562032553057…; Kd 0.03770495652; V 15.328; mf 11.82467844332090…, fW 2.02477786855322…; P > c (BUI 2. dal); fD dalı 1, B 4.51403600957541… > 1; 50 basamak: 89.065620325530…, 9.77049565200, 22.6640, 7.591867592945…, 9.735169989158…, 7.899553591261…. Yazım: 89.1, 9.8, 22.7, 7.6, 9.7, 7.9.
- 2. gün: mo 11.82467844332090…; Ed 10.99823843145345…; mo > Ed kuruma; m 11.13527498679526…; F 89.76174853942662…; Kd 0.03770495652; V 15.328; mf 11.08301779380157…, fW 2.02477786855322…; P > c (BUI 2. dal); fD dalı 1, B 5.98744156905263… > 1; 50 basamak: 89.761748539426…, 13.54099130400, 30.3280, 8.389339696912…, 13.488177286987…, 10.072065839734…. Yazım: 89.8, 13.5, 30.3, 8.4, 13.5, 10.1.
- 3. gün: mo 11.08301779380157…; Ed 8.81485531471855…; mo > Ed kuruma; m 9.06337275442147…; F 91.74081595974186…; Kd 0.04809869820; V 16.408; mf 9.01179937490416…, fW 2.47693027217505…; P > c (BUI 2. dal); fD dalı 1, B 11.65716020150009… > 1; 50 basamak: 91.740815959741…, 18.35086112400, 38.5320, 13.610601755203…, 18.264714885261…, 17.023772018300…. Yazım: 91.7, 18.4, 38.5, 13.6, 18.3, 17.0.
- 4. gün: mo 9.01179937490416…; Ed 10.03494721808491…; Ew 8.49053809223261…; Ew ≤ mo < Ed, m = mo; m 9.01179937490416…; F 91.79074816736774…; Kd 0.04295184790; V 16.048; mf 8.96024301673630…, fW 1.83066630192904…; P > c (BUI 2. dal); fD dalı 1, B 9.91225880620086… > 1; 50 basamak: 91.790748167367…, 22.64604591400, 46.5560, 10.130831429509…, 22.546591535952…, 15.060409429869…. Yazım: 91.8, 22.6, 46.6, 10.1, 22.5, 15.1.

## input-range-edges
- 1. gün: mo 16.29896193771626…; Ed 28.04253519082194…; Ew 26.37636040884029…; mo < Ew ıslanma; m 17.04275141910117…; F 84.39310819382359…; Kd 0.0000000000; V -1.600 < 0 → 0; mf 16.98854451442097…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 2.27629117234750… > 1; 50 basamak: 84.393108193823…, 10.0000000000, 50.0, 3.210926792622…, 13.333333333333…, 4.042239783440…. Yazım: 84.3931, 10.0000, 50.0000, 3.2109, 13.3333, 4.0422.
- 2. gün: mo 16.98854451442097…; Ed -0.25147158416502…; mo > Ed kuruma; m -0.24873192510306…; F 101.32474353303790… > 101 → 101; Kd 0.15391212200; V 28.6080; mf 0, fW 2.73956733226848…; P ≤ c (BUI 1. dal); fD dalı 1, B 55.58503083169105… > 1; 50 basamak: 101, 25.39121220000, 64.30400, 52.367377469778…, 25.555338304141…, 49.291058588453…. Yazım: 101.0000, 25.3912, 64.3040, 52.3674, 25.5553, 49.2911.
- 3. gün: mo 0; Ed 0.00049939922738…; Ew 0.00045399929762…; mo < Ew ıslanma; m 0.00000000000000…; F 101.05298913043478… > 101 → 101; Kd 0.0479560800; V 11.208; mf 0, fW 1.65516383849711…; P > c (BUI 2. dal); fD dalı 1, B 37.47962170039812… > 1; 50 basamak: 101, 30.18682020000, 69.90800, 31.638787805639…, 30.145403513270…, 38.316938160056…. Yazım: 101.0000, 30.1868, 69.9080, 31.6388, 30.1454, 38.3169.
- 4. gün: mo 0; Ed 32.67882031248540…; Ew 30.01274241968524…; mo < Ew ıslanma; m 24.98313878602967…; F 77.75734219172876…; Kd 0.00000000000; V 11.208; mf 24.92631122492839…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 1.81250410293833… > 1; 50 basamak: 77.757342191728…, 30.18682020000, 75.51200, 1.528324982132…, 30.195807423525…, 3.103095745965…. Yazım: 77.7573, 30.1868, 75.5120, 1.5283, 30.1958, 3.1031.
- 5. gün: mo 24.92631122492839…; Ed 14.58550273157482…; mo > Ed kuruma; m 19.83035688547633…; F 81.99164523550734…; Kd 0.0000000000; V 6.408; mf 19.77522995563523…, fW 1; P ≤ c (BUI 1. dal); fD dalı 1, B 1.71237244487729… > 1; 50 basamak: 81.991645235507…, 30.18682020000, 78.71600, 1.424040929492…, 30.822917709274…, 2.889701611610…. Yazım: 81.9916, 30.1868, 78.7160, 1.4240, 30.8229, 2.8897.
- 6. gün: mo 19.77522995563523…; Ed 14.58550273157482…; mo > Ed kuruma; m 17.21773041534093…; F 84.23997220554562…; Kd -0.0000000000; V 6.408; mf 17.16346576035098…, fW 1; P ≤ c (BUI 1. dal); fD dalı 1, B 2.31510537329966… > 1; 50 basamak: 84.239972205545…, 30.18682020000, 81.92000, 1.900316779545…, 31.424495254569…, 4.117757178891…. Yazım: 84.2400, 30.1868, 81.9200, 1.9003, 31.4245, 4.1178.

## rain-at-thresholds
- 1. gün: mo 15.17525773195876…; Ed 13.09036664982989…; mo > Ed kuruma; m 13.56419890619633…; F 87.50661068071355…; Kd 0.0238757640; V 11.488; mf 13.51114006779524…, fW 2.02477786855322…; P ≤ c (BUI 1. dal); fD dalı 1, B 8.89554854672155… > 1; 50 basamak: 87.506610680713…, 27.3875764000, 205.7440, 6.071244276554…, 41.098202720064…, 13.854040359089…. Yazım: 87.50661068, 27.38757640, 205.74400000, 6.07124428, 41.09820272, 13.85404036.
- 2. gün: mo 13.51114006779524…; yağış (<=150) mr 41.37841933063116…; Ed 13.09036664982989…; mo > Ed kuruma; m 19.51937963034021…; F 82.25556586403651…; Kd 0.0238757640; V 11.488; mf 19.46435533586220…, fW 2.02477786855322…; P ≤ c (BUI 1. dal); fD dalı 1, B 4.58023451602601… > 1; 50 basamak: 82.255565864036…, 29.7751528000, 211.4880, 2.977768641630…, 44.046991977916…, 8.002076601825…. Yazım: 82.25556586, 29.77515280, 211.48800000, 2.97776864, 44.04699198, 8.00207660.
- 3. gün: mo 19.46435533586220…; yağış (<=150) mr 79.81211531631103…; Ed 13.09036664982989…; mo > Ed kuruma; m 28.25418839109385…; F 75.19840883661483…; DMC yağışı b dalı 1, Pr 23.78689031088358…; Kd 0.0238757640; V 11.488; mf 28.19628124825995…, fW 2.02477786855322…; P ≤ c (BUI 1. dal); fD dalı 1, B 2.26382300225523… > 1; 50 basamak: 75.198408836614…, 26.174466710883…, 217.2320, 1.568246046501…, 40.230435689775…, 4.017891511777…. Yazım: 75.19840884, 26.17446671, 217.23200000, 1.56824605, 40.23043569, 4.01789151.

## rain-above-thresholds
- 1. gün: mo 15.17525773195876…; yağış (<=150) mr 15.17525801007675…; Ed 13.09036664982989…; mo > Ed kuruma; m 13.56419896940408…; F 87.50661062291488…; Kd 0.0238757640; V 11.488; mf 13.51114013098213…, fW 2.02477786855322…; P ≤ c (BUI 1. dal); fD dalı 1, B 8.89554847324826… > 1; 50 basamak: 87.506610622914…, 27.3875764000, 205.7440, 6.071244226408…, 41.098202720064…, 13.854040270046…. Yazım: 87.50661062, 27.38757640, 205.74400000, 6.07124423, 41.09820272, 13.85404027.
- 2. gün: mo 13.51114013098213…; yağış (<=150) mr 41.37841966747826…; Ed 13.09036664982989…; mo > Ed kuruma; m 19.51937970689530…; F 82.25556579894444…; DMC yağışı b dalı 1, Pr 26.75220745078229…; Kd 0.0238757640; V 11.488; mf 19.46435541239202…, fW 2.02477786855322…; P ≤ c (BUI 1. dal); fD dalı 1, B 4.52899229273799… > 1; 50 basamak: 82.255565798944…, 29.139783850782…, 211.4880, 2.977768617786…, 43.347891024415…, 7.922762108226…. Yazım: 82.25556580, 29.13978385, 211.48800000, 2.97776862, 43.34789102, 7.92276211.
- 3. gün: mo 19.46435541239202…; yağış (<=150) mr 79.81211560574961…; Ed 13.09036664982989…; mo > Ed kuruma; m 28.25418845687442…; F 75.19840878611425…; DMC yağışı b dalı 1, Pr 23.25792747090515…; Kd 0.0238757640; DC yağışı Dr 207.98296747704957…; V 11.488; mf 28.19628131401882…, fW 2.02477786855322…; P ≤ c (BUI 1. dal); fD dalı 1, B 2.23336613491048… > 1; 50 basamak: 75.198408786114…, 25.645503870905…, 213.726967477049…, 1.568246042004…, 39.455236299502…, 3.958226874711…. Yazım: 75.19840879, 25.64550387, 213.72696748, 1.56824604, 39.45523630, 3.95822687.

## mo-below-150-dmc-33
- 1. gün: mo 149.97735849056603…; yağış (<=150) mr 212.20398809615283…; Ed 16.48339364522729…; mo > Ed kuruma; m 83.73441799909189…; F 42.83814519623893…; DMC yağışı b dalı 1, Pr 19.58184749693588…; Kd 0.0134170960; DC yağışı Dr 139.51269026622239…; V 11.408; mf 83.65820008459829…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 0.11510279896537… ≤ 1 → S = B; 50 basamak: 42.838145196238…, 20.923557096935…, 145.216690266222…, 0.095842859498…, 30.765125852904…, 0.115102798965…. Yazım: 42.8381, 20.9236, 145.2167, 0.0958, 30.7651, 0.1151.

## mo-above-150-dmc-33-above
- 1. gün: mo 150.01474399295508…; yağış (>150) mr 212.21857497283630…; Ed 16.48339364522729…; mo > Ed kuruma; m 83.73943015635535…; F 42.83592411654965…; DMC yağışı b dalı 2, Pr 19.49322511583432…; Kd 0.0134170960; DC yağışı Dr 139.51269026622239…; V 11.408; mf 83.66321058764245…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 0.11481744463521… ≤ 1 → S = B; 50 basamak: 42.835924116549…, 20.834934715834…, 145.216690266222…, 0.095806694967…, 30.669219544013…, 0.114817444635…. Yazım: 42.8359, 20.8349, 145.2167, 0.0958, 30.6692, 0.1148.

## ffmc0-max-dmc-65
- 1. gün: mo 0; yağış (<=150) mr 112.42133899525584…; Ed 16.48339364522729…; mo > Ed kuruma; m 49.44837169107233…; F 60.68101038297555…; DMC yağışı b dalı 2, Pr 39.57711250221187…; Kd 0.0134170960; DC yağışı Dr 139.51269026622239…; V 11.408; mf 49.38346959068938…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 1.15465215544944… > 1; 50 basamak: 60.681010382975…, 40.918822102211…, 145.216690266222…, 0.706279161967…, 48.014270098412…, 1.571377754500…. Yazım: 60.6810, 40.9188, 145.2167, 0.7063, 48.0143, 1.5714.

## dmc-65-above
- 1. gün: mo 22.15913978494623…; yağış (<=150) mr 130.32602246076816…; Ed 16.48339364522729…; mo > Ed kuruma; m 55.60055157365142…; F 57.03518600720874…; DMC yağışı b dalı 3, Pr 39.68025637720211…; Kd 0.0134170960; DC yağışı Dr 139.51269026622239…; V 11.408; mf 55.53361899931703…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 0.89880035256591… ≤ 1 → S = B; 50 basamak: 57.035186007208…, 41.021965977202…, 145.216690266222…, 0.549203376609…, 48.085204294434…, 0.898800352565…. Yazım: 57.0352, 41.0220, 145.2167, 0.5492, 48.0852, 0.8988.

## bui-fd-at
- 1. gün: mo 12.97355932203389…; Ed 18.17404472070739…; Ew 16.50786993872573…; mo < Ew ıslanma; m 14.70247385212803…; F 86.47306290443296…; Kd 0.0000000000; V 0.000; mf 14.64903933589056…, fW 2.73956733226848…; P ≤ c (BUI 1. dal); fD dalı 1, B 16.79664104790424… > 1; 50 basamak: 86.473062904432…, 80.0000000000, 200.0000, 7.091458860343…, 80.00000, 22.212484795561…. Yazım: 86.47306290, 80.00000000, 200.00000000, 7.09145886, 80.00000000, 22.21248480.

## bui-fd-above
- 1. gün: mo 12.97355932203389…; Ed 18.17404472070739…; Ew 16.50786993872573…; mo < Ew ıslanma; m 14.70247385212803…; F 86.47306290443296…; Kd 0.0000000000; V 0.000; mf 14.64903933589056…, fW 2.73956733226848…; P > c (BUI 2. dal); fD dalı 2, B 16.78295883286669… > 1; 50 basamak: 86.473062904432…, 80.0000001000, 200.0000, 7.091458860343…, 80.000000098890…, 22.199616192766…. Yazım: 86.47306290, 80.00000010, 200.00000000, 7.09145886, 80.00000010, 22.19961619.

## temperature-clamps
- 1. gün: mo 16.29896193771626…; Ed 17.47427903282654…; Ew 15.80810425084488…; Ew ≤ mo < Ed, m = mo; m 16.29896193771626…; F 85.04770672490857…; Kd 0.0000000000; V 0.612; mf 16.24500051434450…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 2.49184166484233… > 1; 50 basamak: 85.047706724908…, 10.0000000000, 50.3060, 3.510839610668…, 13.360422808275…, 4.456497408084…. Yazım: 85.04770672, 10.00000000, 50.30600000, 3.51083961, 13.36042281, 4.45649741.
- 2. gün: mo 16.24500051434450…; Ed 17.47427903103227…; Ew 15.80810424905061…; Ew ≤ mo < Ed, m = mo; m 16.24500051434450…; F 85.09542920020885…; Kd 9.470000000E-8; V 0.6120000036; mf 16.19105690047549…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 2.51120342454743… > 1; 50 basamak: 85.095429200208…, 10.000009470000…, 50.61200000180, 3.533988838936…, 13.387301508475…, 4.493119734912…. Yazım: 85.09542920, 10.00000947, 50.61200000, 3.53398884, 13.38730151, 4.49311973.
- 3. gün: mo 16.19105690047549…; Ed 17.77930510190281…; Ew 16.11313031992115…; Ew ≤ mo < Ed, m = mo; m 16.19105690047549…; F 85.14316743110083…; Kd 0.0000000000; V 0.000; mf 16.13713109023135…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 2.52778648275731… > 1; 50 basamak: 85.143167431100…, 10.000009470000…, 50.61200000180, 3.557325993568…, 13.387301508475…, 4.524412731042…. Yazım: 85.14316743, 10.00000947, 50.61200000, 3.55732599, 13.38730151, 4.52441273.
- 4. gün: mo 16.13713109023135…; Ed 17.77912567480335…; Ew 16.11295089282169…; Ew ≤ mo < Ed, m = mo; m 16.13713109023135…; F 85.19092142278623…; Kd 0.0000000000; V 0.00036; mf 16.08322307773616…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 2.54450572485657… > 1; 50 basamak: 85.190921422786…, 10.000009470000…, 50.61218000180, 3.580852350602…, 13.387317250499…, 4.555894722802…. Yazım: 85.19092142, 10.00000947, 50.61218000, 3.58085235, 13.38731725, 4.55589472.

## integer-digits-max
- 1. gün: mo 16.29896193771626…; Ed 20.07976561768271…; Ew 18.36407426631404…; mo < Ew ıslanma; m 18.28763027283993…; F 83.31067389167120…; Kd 0.0000000000; V -1.000 < 0 → 0; mf 18.23301250662228…, fW 19690715105103697668669761459075.05357797566684…; P > c (BUI 2. dal); fD dalı 1, B 6618658926856998416679546449351.19197717588575… > 1; 50 basamak: 83.310673891671…, 99999999999999999999999999999999.9900000000, 80000000000000000000000000000000.0, 33093294634284992083397732246755.959885879428…, 0, 70854133270.871019262228…. Yazım: 83.31, 99999999999999999999999999999999.99, 80000000000000000000000000000000.00, 33093294634284992083397732246755.96, 0.00, 70854133270.87.

## decimals-zero
- 1. gün: mo 5.71650485436893…; Ed 37.17877472706421…; Ew 34.51269683426405…; mo < Ew ıslanma; m 16.56184665034321…; F 84.81566621534839…; Kd 0.00000000000; V -1.600 < 0 → 0; mf 16.50779846413755…, fW 1; P = 0 → U = 0; fD dalı 1, B 0.41093383980968… ≤ 1 → S = B; 50 basamak: 84.815666215348…, 0.00000000000, 0.0, 2.054669199048…, 0, 0.410933839809…. Yazım: 85, 0, 0, 2, 0, 0.

## carry-unrounded
- 1. gün: mo 16.29896193771626…; Ed 12.68433635464973…; mo > Ed kuruma; m 13.36064620136148…; F 87.69298009277443…; Kd 0.02545051136; V 8.028; mf 13.30765454377643…, fW 3.52454024215378…; P > c (BUI 2. dal); fD dalı 1, B 6.00475386902270… > 1; 50 basamak: 87.692980092774…, 8.54505113600, 19.0140, 10.853661073655…, 8.490426535837…, 10.096371392382…. Yazım: 87.7, 8.5, 19.0, 10.9, 8.5, 10.1.
- 2. gün: mo 13.30765454377643…; yağış (<=150) mr 64.94477846558239…; Ed 7.62892235160415…; mo > Ed kuruma; m 14.95288044404877…; F 86.24764219593841…; DMC yağışı b dalı 1, Pr 6.36998908919496…; Kd 0.04041099008; V 9.108; mf 14.89936328327361…, fW 3.52454024215378…; P > c (BUI 2. dal); fD dalı 1, B 5.43588969120246… > 1; 50 basamak: 86.247642195938…, 10.411088097194…, 23.5680, 8.837574384907…, 10.364136209703…, 9.283879284546…. Yazım: 86.2, 10.4, 23.6, 8.8, 10.4, 9.3.
- 3. gün: mo 14.89936328327361…; yağış (<=150) mr 140.75556034573669…; Ed 26.94235102601499…; mo > Ed kuruma; m 110.22370143490576…; F 32.30739717541561…; DMC yağışı b dalı 1, Pr 5.20113913727515…; Kd 0.00147883520; DC yağışı Dr 12.50987731564085…; V 3.708; mf 110.13874096069586…, fW 1.65516383849711…; P ≤ c (BUI 1. dal); fD dalı 1, B 0.00472140531519… ≤ 1 → S = B; 50 basamak: 32.307397175415…, 5.349022657275…, 14.363877315640…, 0.010490046247…, 5.540200684899…, 0.004721405315…. Yazım: 32.3, 5.3, 14.4, 0.0, 5.5, 0.0.

## hot-dry-clamp
- 1. gün: mo 1.85741324921135…; Ed 0.00049939922738…; mo > Ed kuruma; m 0.01888450501912…; F 101.03239419290850… > 101 → 101; Kd 0.09503902600; V 20.008; mf 0, fW 20.56108064993092…; P ≤ c (BUI 1. dal); fD dalı 2, B 1468.22958719172762… > 1; 50 basamak: 101, 159.50390260000, 510.0040, 393.029168839559…, 179.029209208147…, 308.476468383461…. Yazım: 101.00, 159.50, 510.00, 393.03, 179.03, 308.48.
- 2. gün: mo 0; yağış (<=150) mr 66.87402673999046…; Ed 4.60969617735762…; mo > Ed kuruma; m 6.72249386399240…; F 94.04091144652795…; DMC yağışı b dalı 3, Pr 99.38496867502700…; Kd 0.06959436710; DC yağışı Dr 501.50044412271267…; V 18.208; mf 6.67169307137944…, fW 7.50522916803267…; P ≤ c (BUI 1. dal); fD dalı 2, B 193.95026941810596… > 1; 50 basamak: 94.040911446527…, 106.344405385027…, 510.604444122712…, 56.932704183752…, 139.864369925865…, 103.977273527675…. Yazım: 94.04, 106.34, 510.60, 56.93, 139.86, 103.98.

## start-min-saturated
- 1. gün: mo 249.86890756302521…; yağış (>150) mr 295.98087582980754… > 250 → 250; Ed 34.47880207831692…; mo > Ed kuruma; m 250.00000000000000…; F 0.0; DMC yağışı b dalı 1, Pr -0.74531238468701… < 0 → 0; Kd 0.0000000000; DC yağışı Dr -13.60455475742918… < 0 → 0; V 6.608; mf 249.86890756302521…, fW 1.28653170909119…; P = 0 → U = 0; fD dalı 1, B 4.90258737529221… ≤ 1 → S = B; 50 basamak: 0.0, 0.0000000000, 3.3040, 2.451293687646…, 0, 4.902587375292…. Yazım: 0.0000, 0.0000, 3.3040, 0.0000, 0.0000, 0.0000.
- 2. gün: mo 249.86890756302521…; Ed 34.47880207831692…; mo > Ed kuruma; m 249.86890756302521…; F 0.01964394555058…; Kd 0.0000000000; V 6.608; mf 249.73785839197950…, fW 1.28653170909119…; P = 0 → U = 0; fD dalı 1, B 4.97856086744946… ≤ 1 → S = B; 50 basamak: 0.019643945550…, 0.0000000000, 6.6080, 2.489280433724…, 0, 4.978560867449…. Yazım: 0.0196, 0.0000, 6.6080, 0.0000, 0.0000, 0.0000.

## cold-wet-clamps
- 1. gün: mo 192.73669064748201…; yağış (>150) mr 225.55144657271103…; Ed 37.17877472706421…; mo > Ed kuruma; m 225.55144657271103…; F 3.90257084794420…; DMC yağışı b dalı 2, Pr 26.13440012319055…; Kd 0.00000000000; DC yağışı Dr -5.62947970454040… < 0 → 0; V -1.600 < 0 → 0; mf 225.42842317010001…, fW 1; P > c (BUI 2. dal); fD dalı 1, B 3.42279463469160… ≤ 1 → S = B; 50 basamak: 3.902570847944…, 26.134400123190…, 0.0, 3.264023320515…, 25.086756372101…, 3.422794634691…. Yazım: 3.903, 26.134, 0.000, 0.000, 25.087, 0.000.
- 2. gün: mo 225.42842317010001…; Ed 17.02284944109560…; mo > Ed kuruma; m 89.37137573725156…; F 40.39965999203758…; Kd 0.0089321040; V 6.828; mf 89.29329739343515…, fW 2.12942076196762…; P > c (BUI 2. dal); fD dalı 1, B 0.08577515527031… ≤ 1 → S = B; 50 basamak: 40.399659992037…, 27.027610523190…, 3.4140, 0.079749318572…, 26.073958871360…, 0.085775155270…. Yazım: 40.400, 27.028, 3.414, 0.080, 26.074, 0.086.

## no-rows
Örnek 5: Örnek 1'in `rows` alanı boş → 13 sütun (`tarih` … `Lf`, `ffmc`, `dmc`, `dc`, `isi`, `bui`, `fwi`),
`rows` boş.

## Geçersiz vektörler (sözleşme)
- `temperature-above` T `60.01` (3. gün), `temperature-below` T `-60.01` (2. gün): −60 ≤ T ≤ 60 dışı.
- `rh-above` RH `100.01`, `rh-below` RH `-0.01`: 0 ≤ RH ≤ 100 dışı.
- `wind-negative`, `rain-negative`, `le-negative`: `-0.00000001` < 0.
- `ffmc0-above` `101.00000001`, `ffmc0-below` `-0.00000001`, `dmc0-negative`, `dc0-negative` `-0.00000001`.
- `start-code-number`: `ffmc0` JSON sayısı 85.
- `decimals-nine` 9, `decimals-negative` −1.
- `isi-over-32`: Örnek 1, 1. gün W `1500`: fW = exp(75.585) ≈ 6.7·10^32, ISI ≈ 2.3·10^33 (34 tam basamak).
- `wind-exp-overflow`: W `100000000`: exp(5039000), Emax 999999'u aşar → Overflow.
- `integer-digits-over-by-rounding`: `integer-digits-max` girdisi `decimals` 1 ile: P = 32 dokuz + `.99` →
  `half_up` 1 basamağa 10^32 (33 basamak).
- `fraction-nine-digits`: 2. gün Le `12.800000001` (9 kesir basamağı) desene uymaz.
- `no-rows-bad-start`: satırsız tabloda `ffmc0` `101.01` > 101.
- `same-column-twice`: `dmc_day_length_column` ve `dc_day_length_column` ikisi de `Le`.
- `output-column-exists`: girdi tablosunda `isi` adlı sütun var.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CIKIS = ["ffmc", "dmc", "dc", "isi", "bui", "fwi"]
G = ["gun", "T", "RH", "W", "r", "Le", "Lf"]
BAS = ["tarih", "sicaklik", "nem", "ruzgar", "yagis", "Le", "Lf"]
ADLAR_G = {"temperature_column": "T", "rh_column": "RH", "wind_column": "W", "rain_column": "r",
           "dmc_day_length_column": "Le", "dc_day_length_column": "Lf"}
ADLAR_BAS = {"temperature_column": "sicaklik", "rh_column": "nem", "wind_column": "ruzgar", "rain_column": "yagis",
             "dmc_day_length_column": "Le", "dc_day_length_column": "Lf"}


def FW(sutunlar, satirlar, ffmc0, dmc0, dc0, ondalik, adlar=None):
    return {"table": T(sutunlar, satirlar), **(adlar or ADLAR_G), "ffmc0": ffmc0, "dmc0": dmc0, "dc0": dc0,
            "decimals": ondalik}


def GUNLER(satirlar):
    return [[str(i)] + s for i, s in enumerate(satirlar, 1)]


def SONUC(sutunlar, satirlar, ciktilar):
    return {"table": T(sutunlar + CIKIS, [s + c for s, c in zip(satirlar, ciktilar)])}


def V(kimlik, durum, kapsam, satirlar, ffmc0, dmc0, dc0, ondalik, cikti):
    s = GUNLER(satirlar)
    return {"id": kimlik, "case": durum, "covers": kapsam, "oracle": kimlik,
            "input": FW(G, s, ffmc0, dmc0, dc0, ondalik), "expected": SONUC(G, s, cikti)}


def X(kimlik, kapsam, girdi):
    return {"id": kimlik, "case": "invalid", "covers": kapsam, "oracle": "sozlesme", "input": girdi}


N = "9" * 32
O1 = [["2026-04-13", "17", "42", "25", "0", "12.8", "0.9"], ["2026-04-14", "20", "21", "25", "2.4", "12.8", "0.9"],
      ["2026-04-15", "5", "90", "10", "8", "12.8", "0.9"]]


def O1D(gun, sutun, deger, **alan):
    satirlar = [list(s) for s in O1]
    if gun:
        satirlar[gun - 1][BAS.index(sutun)] = deger
    return {**FW(BAS, satirlar, "85", "6", "15", 2, ADLAR_BAS), **alan}


KURU_S = ["tarih", " ", "nem", "ruzgar", "yagis", "Le", "Lf", "FFMC", "not"]
KURU = [["2026-07-01", "22", "38", "14", "0", "13.9", "6.4", "x", ""],
        ["2026-07-01", "22", "38", "14", "0", "13.9", "6.4", "x", ""],
        ["2026-07-03", "25", "30", "18", "0", "13.9", "6.4", "", "abc"],
        ["2026-07-04", "24", "35", "12", "0", "13.9", "6.4", "-", "n/a"]]
KURU_A = {**ADLAR_BAS, "temperature_column": " "}
SINIR_S = [["-60", "50", "10", "0", "10", "-1.6"], ["060.00", "5", "20", "0", "14", "6"],
           ["20", "0", "10", "0", "12", "3"], ["20", "100.0", "10", "0", "12", "3"],
           ["15", "50", "0", "0", "0", "0"], ["15", "50", "-0", "-0.0", "-0", "-0"]]
ESIK = lambda r1, r2, r3: [["18", "45", "14", r1, "12", "4"], ["18", "45", "14", r2, "12", "4"],  # noqa: E731
                           ["18", "45", "14", r3, "12", "4"]]
YAGIS6 = [["15", "60", "10", "6", "11", "5"]]
SOGUK = [["-5", "50", "20", "0", "12", "0"]]
KESME = [["-1.1", "50", "10", "0", "100000", "0"], ["-1.09999999", "50", "10", "0", "100000", "0"],
         ["-2.8", "50", "10", "0", "100000", "0"], ["-2.799", "50", "10", "0", "100000", "0"]]
BUYUK = [["-5", "60", "1430", "0", "9", "-1"]]
O2 = [["-5", "100", "0", "5", "6.5", "-1.6"], ["12", "60", "15", "0", "9", "1.5"]]
O3 = [["35", "0", "60", "0", "13.9", "6.4"], ["30", "15", "40", "3", "13.9", "6.4"]]
O4 = [["-5", "100", "0", "0", "6.5", "-1.6"]]
DOYGUN = [["10", "100", "5", "10", "8", "2"], ["10", "100", "5", "0", "8", "2"]]

VEKTORLER = [
    # tipik
    {"id": "rain-and-dry-days", "case": "typical", "covers": ["rain-and-dry-days"], "oracle": "rain-and-dry-days",
     "input": FW(BAS, O1, "85", "6", "15", 2, ADLAR_BAS),
     "expected": SONUC(BAS, O1, [["87.69", "8.55", "19.01", "10.85", "8.49", "10.10"], ["86.25", "10.41", "23.57", "8.84", "10.36", "9.28"], ["32.31", "5.35", "14.36", "0.01", "5.54", "0.00"]])},
    {"id": "dry-spell", "case": "typical",
     "covers": ["between-equilibria", "dry-spell", "duplicate-rows", "name-matching", "unchecked-columns"],
     "oracle": "dry-spell", "input": FW(KURU_S, KURU, "85", "6", "15", 1, KURU_A),
     "expected": SONUC(KURU_S, KURU, [["89.1", "9.8", "22.7", "7.6", "9.7", "7.9"], ["89.8", "13.5", "30.3", "8.4", "13.5", "10.1"], ["91.7", "18.4", "38.5", "13.6", "18.3", "17.0"], ["91.8", "22.6", "46.6", "10.1", "22.5", "15.1"]])},
    # sınırlar
    V("input-range-edges", "boundary",
      ["decimal-forms", "ffmc-clamps", "negative-zero", "nonnegative-inputs", "rh-range", "temperature-range",
       "wetting-branch"], SINIR_S, "85", "10", "50", 4, [["84.3931", "10.0000", "50.0000", "3.2109", "13.3333", "4.0422"], ["101.0000", "25.3912", "64.3040", "52.3674", "25.5553", "49.2911"], ["101.0000", "30.1868", "69.9080", "31.6388", "30.1454", "38.3169"], ["77.7573", "30.1868", "75.5120", "1.5283", "30.1958", "3.1031"], ["81.9916", "30.1868", "78.7160", "1.4240", "30.8229", "2.8897"], ["84.2400", "30.1868", "81.9200", "1.9003", "31.4245", "4.1178"]]),
    V("rain-at-thresholds", "boundary", ["decimals-range", "rain-thresholds"], ESIK("0.5", "1.5", "2.8"),
      "86", "25", "200", 8, [["87.50661068", "27.38757640", "205.74400000", "6.07124428", "41.09820272", "13.85404036"], ["82.25556586", "29.77515280", "211.48800000", "2.97776864", "44.04699198", "8.00207660"], ["75.19840884", "26.17446671", "217.23200000", "1.56824605", "40.23043569", "4.01789151"]]),
    V("rain-above-thresholds", "boundary", ["fraction-digits-max", "rain-thresholds", "underflow-not-error"],
      ESIK("0.50000001", "1.50000001", "2.80000001"), "86", "25", "200", 8, [["87.50661062", "27.38757640", "205.74400000", "6.07124423", "41.09820272", "13.85404027"], ["82.25556580", "29.13978385", "211.48800000", "2.97776862", "43.34789102", "7.92276211"], ["75.19840879", "25.64550387", "213.72696748", "1.56824604", "39.45523630", "3.95822687"]]),
    V("mo-below-150-dmc-33", "boundary", ["dmc-rain-branches", "ffmc-rain-150"], YAGIS6, "20", "33", "150", 4,
      [["42.8381", "20.9236", "145.2167", "0.0958", "30.7651", "0.1151"]]),
    V("mo-above-150-dmc-33-above", "boundary", ["dmc-rain-branches", "ffmc-rain-150"], YAGIS6, "19.99",
      "33.00000001", "150", 4, [["42.8359", "20.8349", "145.2167", "0.0958", "30.6692", "0.1148"]]),
    V("ffmc0-max-dmc-65", "boundary", ["dmc-rain-branches", "start-code-range"], YAGIS6, "101", "65", "150", 4,
      [["60.6810", "40.9188", "145.2167", "0.7063", "48.0143", "1.5714"]]),
    V("dmc-65-above", "boundary", ["dmc-rain-branches"], YAGIS6, "80", "65.00000001", "150", 4,
      [["57.0352", "41.0220", "145.2167", "0.5492", "48.0852", "0.8988"]]),
    V("bui-fd-at", "boundary", ["bui-fd-split", "wetting-branch"], SOGUK, "88", "80", "200", 8, [["86.47306290", "80.00000000", "200.00000000", "7.09145886", "80.00000000", "22.21248480"]]),
    V("bui-fd-above", "boundary", ["bui-fd-split"], SOGUK, "88", "80.0000001", "200", 8, [["86.47306290", "80.00000010", "200.00000000", "7.09145886", "80.00000010", "22.19961619"]]),
    V("temperature-clamps", "boundary", ["between-equilibria", "temperature-clamps"], KESME, "85", "10", "50", 8,
      [["85.04770672", "10.00000000", "50.30600000", "3.51083961", "13.36042281", "4.45649741"], ["85.09542920", "10.00000947", "50.61200000", "3.53398884", "13.38730151", "4.49311973"], ["85.14316743", "10.00000947", "50.61200000", "3.55732599", "13.38730151", "4.52441273"], ["85.19092142", "10.00000947", "50.61218000", "3.58085235", "13.38731725", "4.55589472"]]),
    V("integer-digits-max", "boundary", ["bui-negative-clamp", "integer-digits-max"], BUYUK, "85", N + ".99",
      "8" + "0" * 31, 2, [["83.31", "99999999999999999999999999999999.99", "80000000000000000000000000000000.00", "33093294634284992083397732246755.96", "0.00", "70854133270.87"]]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": FW(BAS, [], "85", "6", "15", 2, ADLAR_BAS), "expected": SONUC(BAS, [], [])},
    V("decimals-zero", "boundary", ["decimals-range", "fwi-small-b", "wetting-branch"], O4, "95", "0", "0", 0,
      [["85", "0", "0", "2", "0", "0"]]),
    V("start-min-saturated", "boundary", ["code-clamps-zero", "ffmc-clamps", "start-code-range"], DOYGUN, "0", "0",
      "0", 4, [["0.0000", "0.0000", "3.3040", "0.0000", "0.0000", "0.0000"], ["0.0196", "0.0000", "6.6080", "0.0000", "0.0000", "0.0000"]]),
    # uçlar
    {"id": "carry-unrounded", "case": "edge", "covers": ["carry-unrounded"], "oracle": "carry-unrounded",
     "input": FW(BAS, O1, "85", "6", "15", 1, ADLAR_BAS),
     "expected": SONUC(BAS, O1, [["87.7", "8.5", "19.0", "10.9", "8.5", "10.1"], ["86.2", "10.4", "23.6", "8.8", "10.4", "9.3"], ["32.3", "5.3", "14.4", "0.0", "5.5", "0.0"]])},
    V("hot-dry-clamp", "edge", ["ffmc-clamps"], O3, "99", "150", "500", 2, [["101.00", "159.50", "510.00", "393.03", "179.03", "308.48"], ["94.04", "106.34", "510.60", "56.93", "139.86", "103.98"]]),
    V("cold-wet-clamps", "edge", ["code-clamps-zero", "fwi-small-b"], O2, "10", "40", "0", 3,
      [["3.903", "26.134", "0.000", "0.000", "25.087", "0.000"], ["40.400", "27.028", "3.414", "0.080", "26.074", "0.086"]]),
    # geçersiz (sözleşme)
    X("temperature-above", ["temperature-range"], O1D(3, "sicaklik", "60.01")),
    X("temperature-below", ["temperature-range"], O1D(2, "sicaklik", "-60.01")),
    X("rh-above", ["rh-range"], O1D(1, "nem", "100.01")),
    X("rh-below", ["rh-range"], O1D(3, "nem", "-0.01")),
    X("wind-negative", ["nonnegative-inputs"], O1D(2, "ruzgar", "-0.00000001")),
    X("rain-negative", ["nonnegative-inputs"], O1D(1, "yagis", "-0.00000001")),
    X("le-negative", ["nonnegative-inputs"], O1D(3, "Le", "-0.00000001")),
    X("ffmc0-above", ["start-code-range"], O1D(0, "", "", ffmc0="101.00000001")),
    X("ffmc0-below", ["start-code-range"], O1D(0, "", "", ffmc0="-0.00000001")),
    X("dmc0-negative", ["start-code-range"], O1D(0, "", "", dmc0="-0.00000001")),
    X("dc0-negative", ["start-code-range"], O1D(0, "", "", dc0="-0.00000001")),
    X("start-code-number", ["start-code-range"], O1D(0, "", "", ffmc0=85)),
    X("decimals-nine", ["decimals-range"], O1D(0, "", "", decimals=9)),
    X("decimals-negative", ["decimals-range"], O1D(0, "", "", decimals=-1)),
    X("isi-over-32", ["integer-digits-max"], O1D(1, "ruzgar", "1500")),
    X("wind-exp-overflow", ["integer-digits-max"], O1D(1, "ruzgar", "100000000")),
    X("integer-digits-over-by-rounding", ["integer-digits-max"],
      FW(G, GUNLER(BUYUK), "85", N + ".99", "8" + "0" * 31, 1)),
    X("fraction-nine-digits", ["fraction-digits-max"], O1D(2, "Le", "12.800000001")),
    X("no-rows-bad-start", ["no-rows", "start-code-range"], FW(BAS, [], "101.01", "6", "15", 2, ADLAR_BAS)),
    X("same-column-twice", [], O1D(0, "", "", dc_day_length_column="Le")),
    X("output-column-exists", [], FW(G + ["isi"], [r + ["yuksek"] for r in GUNLER(O4)], "95", "0", "0", 0)),
]
