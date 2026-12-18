from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "sharpe-ratio"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute count, exact mean, sample standard deviation (n-1), annualized volatility and annualized Sharpe "
            "ratio of a period return column, rounded half-up, as a one-row table. Use it for return risk summaries.")
GOVDE = (
    "Bir dönem getirisi sütunundan (`return_column`) gözlem sayısını, aritmetik ortalamayı, örneklem standart "
    "sapmasını (payda n − 1), yıllıklandırılmış oynaklığı ve yıllıklandırılmış Sharpe oranını hesaplar; sonuç "
    "tek satırlık yeni bir tablodur. Kaynak: Sharpe oranının genel tanımı (W. F. Sharpe, 1966, ödül/oynaklık "
    "oranı) ve NIST/SEMATECH e-Handbook 1.3.5.6 (örneklem standart sapması). Yıllıklandırma √p ile çarpmadır "
    "(sözleşmenin kendi seçimi). Yatırım tavsiyesi değildir; yalnız aritmetik hesaptır.\n\n"
    "Girdi: `table`, `return_column`, `risk_free_rate`, `periods_per_year`, `count_column`, `mean_column`, "
    "`stdev_column`, `annual_volatility_column`, `sharpe_column`, `decimals`; on alan da zorunlu, başka alan yok. "
    "Getiriler kesirdir (`0.0123` = %1,23), bütün dönemler aynı uzunluktadır; `risk_free_rate` aynı dönem "
    "uzunluğunda dönemlik orandır (eksi olabilir, çevrim yapılmaz). `periods_per_year` JSON tam sayısı, 1–366; "
    "`decimals` JSON tam sayısı, 0–8.\n\n"
    "Kurallar: getiri hücreleri ve `risk_free_rate` ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta "
    "ayraç; baştaki sıfırlar geçerli; `-0` sıfırdır); boş hücre, `+5`, `5.`, `.5`, `1e3`, `%2`, virgül geçersizdir; "
    "getiri aralığı denetlenmez (−1'den küçük de kabul). `return_column` tabloda vardır (adlar birebir dizgi, harf "
    "duyarlı, kırpma yok). Beş çıkış adı boş olmayan ve birbirinden farklı metinlerdir; girdi tablosunda "
    "bulunmaları sorun değildir. Tablo en az 2 satırdır. Bütün getiriler sayısal değerce eşitse (sd = 0) girdi "
    "geçersizdir. Adı geçmeyen sütunlar denetlenmez ve çıkışa aktarılmaz.\n\n"
    "Hesap: μ = Σx/n, V = Σ(x − μ)²/(n − 1) kesin kesirle; sd = √V, yıllık oynaklık = √(V × p), Sharpe = "
    "(μ − rf) × √p / sd, işaret e = μ − rf'den. Her değer kesin tanımından tek adımda `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır; karekökler N = en büyük tam sayı, (2N − 1)² ≤ 4 × X × 10^(2d) kuralıyla. Kayan "
    "nokta yok. `count` ondalıksız; diğer dördü tam `decimals` kesir basamağıyla (0 ise nokta yok); `-0` yazılmaz. "
    "Yazılacak bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir. Kurala uymayan tek bir hücre ya da alan "
    "bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "return_column", "risk_free_rate", "periods_per_year", "count_column", "mean_column",
                 "stdev_column", "annual_volatility_column", "sharpe_column", "decimals"],
    "description": "Tablo, getiri sütunu, dönemlik risksiz oran, yılda dönem sayısı, beş çıkış sütun adı ve kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "return_column": SUTUN_ADI,
        "risk_free_rate": {"type": "string", "pattern": ONDALIK},
        "periods_per_year": {"type": "integer", "minimum": 1, "maximum": 366},
        "count_column": SUTUN_ADI, "mean_column": SUTUN_ADI, "stdev_column": SUTUN_ADI,
        "annual_volatility_column": SUTUN_ADI, "sharpe_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["negative-excess", "positive-excess"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "periods-range", "rows-min",
            "zero-stdev"]
UCLAR = ["equal-decimal-forms", "half-up-tie", "leveraged-loss", "name-exact-match", "names-overlap",
         "negative-sharpe-away-from-zero", "negative-zero", "no-intermediate-rounding", "rounded-stdev-zero",
         "row-order", "unchecked-columns", "zero-excess"]
KAPSAM = {
    "positive-excess": "Ortalama risksiz oranın üstünde: Sharpe artı (aylık seri, p 12).",
    "negative-excess": "Ortalama risksiz oranın altında: Sharpe eksi (haftalık seri, p 52).",
    "rows-min": "2 satır geçerli (n − 1 = 1); tek satır ve satırsız tablo INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yazılmaz) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "periods-range": "`periods_per_year` 1 ve 366 geçerli; 0 ve 367 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı getiriler kesin kullanılır; 9 kesir basamaklı getiri INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı oynaklık ve Sharpe geçerli; 33 basamaklı oynaklık ya da Sharpe "
                          "INVALID_INPUT.",
    "zero-stdev": "Sayısal değerce eşit getiriler (`0.02`, `0.020`, `0.02`) INVALID_INPUT; "
                  "0.00000001 farklı iki getiri geçerli.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: Sharpe 1.25 → `1.3`, ortalama ve sd 0.25 → `0.3`, ortalama "
                   "-0.125 → `-0.13`, ortalama 0.020000005 → `0.02000001`.",
    "negative-sharpe-away-from-zero": "Eksi Sharpe tam yarıda sıfırdan uzağa: -1.25 → `-1.3`; tam -2 → `-2.00`.",
    "zero-excess": "μ = rf ise Sharpe sıfır, eksi işaretsiz.",
    "negative-zero": "Sıfıra yuvarlanan eksi ortalama (-0.00001) ve eksi Sharpe (-0.0007) `0.00` yazılır.",
    "equal-decimal-forms": "`0.010`, `00.03`, `-0.020`, `0.0600`, `0.0040` yazımları sayısal değerleriyle "
                           "kullanılır.",
    "row-order": "Satır sırası sonucu değiştirmez.",
    "names-overlap": "Çıkış adları girdi tablosunda bulunabilir; getiri sütununun adı `mean_column` ile aynı "
                     "olabilir.",
    "name-exact-match": "Yalnız boşluktan oluşan ad (`\" \"`) geçerli getiri sütunudur; `r` ve `R` ayrı sütundur; "
                        "harf farkıyla yazılmış getiri sütunu adı INVALID_INPUT.",
    "leveraged-loss": "−1'den küçük getiri (-1.5) ve eksi risksiz oran kabul edilir.",
    "no-intermediate-rounding": "Sharpe kesin μ ve V'den yuvarlanır: `4.08`; yuvarlanmış ortalama ve sd'den "
                                "türetilseydi 3.46 olurdu.",
    "rounded-stdev-zero": "sd > 0 ama yuvarlanmış sd ve oynaklık `0.00`; Sharpe kesin değerden hesaplanır.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `dusus`, `x` hücreleri denetlenmez ve çıkışa girmez.",
}
ORNEK_GECERLI = "positive-excess"
ORNEK_GECERSIZ = "rows-one"
OGRETI = ("Ortalama ve örneklem varyansı kesin kesirle hesaplanır; standart sapma, yıllık oynaklık ve Sharpe "
          "oranı karekökün tam sayı kuralıyla, her biri kendi kesin tanımından yalnız bir kez yarımda sıfırdan "
          "uzağa yuvarlanır. Hiçbir değer başka bir yuvarlanmış değerden türetilmez. En az iki satır gerekir; "
          "bütün getiriler eşitse Sharpe tanımsızdır ve girdi geçersizdir.")
KAYNAK = ("Tanımlar: Sharpe oranının genel tanımı (W. F. Sharpe, 1966; formül kamuya açık genel bilgi) ve "
          "NIST/SEMATECH e-Handbook of Statistical Methods 1.3.5.6 (örneklem standart sapması, payda N − 1; ABD "
          "hükümeti eseri, kamu malı). Beklenen değerler beceri koşusundan önce elle hesaplandı (kesirli ortalama, "
          "kesin varyans, karekökün kare karşılaştırmasıyla yuvarlanması); yalnız aritmetik denetimi için "
          "`fractions` ile kesin μ, V, e ve iki ayrı yol (tam sayı karekökü `math.isqrt` ile sözleşme kuralı, "
          "120 basamaklı `decimal` karekökü) karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Adımlar: μ = Σx/n kesin kesir; V = Σ(x − μ)²/(n − 1) kesin; sd = √V, oynaklık = √(V × p),
|Sharpe| = √(e² × p / V), e = μ − rf. Her karekök için N, (2N − 1)² ≤ 4 × X × 10^(2d) koşulunu sağlayan en büyük
tam sayıdır (√X'in d basamağa `half_up` yuvarlanmışı); pratikte √X'in d+1'inci basamağına bakılır, tam yarıya
yakın durumlarda kare karşılaştırmasıyla doğrulanır. Sharpe işareti e'den; sonuç 0 ise eksi yazılmaz.
Sonuç tablosu sütunları: count, mean, stdev, annual_volatility, sharpe adlarıyla (vektörde verilen adlar),
tek satır.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sözleşme `-1` ya da `"2"` gibi `decimals` değerleri için açık; `2.0` için de "geçersiz" diyor, ancak
  vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi geçerli hâle gelir. Bu yüzden `decimals` 2.0 ve
  `periods_per_year` 12.0 vektörü yazılmadı (yalnız bu not).
- Getiri sütununun adı bir çıkış adıyla aynı olabilir: sözleşme "beş çıkış adının girdi tablosunda bulunması
  sorun değildir" diyor; getiri sütunu girdi tablosundadır, bu yüzden `return_column` = `mean_column` geçerli
  sayıldı.

## positive-excess
Aylık getiriler 0.01, 0.03, -0.02, 0.06; rf 0.004; p 12; d 4. `not` sütunundaki `dusus` ve boş denetlenmez.
n = 4; μ = 0.08/4 = 0.02 → `0.0200`.
Sapmalar -0.01, 0.01, -0.04, 0.04; kareler 0.0001 + 0.0001 + 0.0016 + 0.0016 = 0.0034; V = 0.0034/3 = 17/15000
= 0.00113333…
sd = √0.00113333… = 0.033665… (0.0336² = 0.00112896 < V < 0.00113569 = 0.0337²; 0.03365² = 0.0011323225 < V)
→ `0.0337`.
Oynaklık = √(12 × 17/15000) = √0.0136 = 0.116619… (0.11665² = 0.0136072… > 0.0136) → `0.1166`.
e = 0.016; Sharpe² = 0.000256 × 12 / (17/15000) = 46.08/17 = 2.710588…; √ = 1.646386… (1.64635² = 2.7104683 <
2.710588) → `1.6464`.
Satır ["4", "0.0200", "0.0337", "0.1166", "1.6464"].

## negative-excess
Haftalık getiriler 0.01, -0.02, 0.005, -0.015, 0; rf 0.001; p 52; d 4.
n = 5; Σ = -0.02; μ = -0.004 → `-0.0040`.
Sapmalar 0.014, -0.016, 0.009, -0.011, 0.004; kareler 0.000196 + 0.000256 + 0.000081 + 0.000121 + 0.000016 =
0.00067; V = 0.00067/4 = 0.0001675.
sd = √0.0001675 = 0.012942… (0.01295² = 0.0001677025 > V; 0.01294² = 0.0001674436 < V; 0.01294² < V <
0.012945² = 0.000167573…) → `0.0129`.
Oynaklık = √(0.0001675 × 52) = √0.00871 = 0.093327… (0.09335² = 0.0087142 > 0.00871; 0.09325² = 0.0086956)
→ `0.0933`.
e = -0.004 - 0.001 = -0.005; Sharpe² = 0.000025 × 52 / 0.0001675 = 0.0013/0.0001675 = 7.761194…;
√ = 2.785892… (2.78585² = 7.760960 < 7.761194 < 2.7859² = 7.761239) → eksi → `-2.7859`.
Satır ["5", "-0.0040", "0.0129", "0.0933", "-2.7859"].

## rows-min
İki satır 0.01, 0.03; rf 0; p 12; d 4. μ = 0.02 → `0.0200`. V = (0.0001 + 0.0001)/1 = 0.0002.
sd = √0.0002 = 0.0141421… → `0.0141`. Oynaklık = √0.0024 = 0.0489897… → `0.0490`.
e = 0.02; Sharpe² = 0.0004 × 12 / 0.0002 = 24; √24 = 4.898979… → `4.8990`.
Satır ["2", "0.0200", "0.0141", "0.0490", "4.8990"].
Tek satır (0.01) ve satırsız tablo → INVALID_INPUT (n − 1 paydası).

## decimals-range
d 0: getiriler 1, 3, -2, 6 (yüzde değil kesir: %100, %300 …); rf 0.4; p 12. Positive-excess serisinin 100 katı.
μ = 2 → `2`. V = (1 + 1 + 16 + 16)/3 = 34/3 = 11.333…; sd = 3.3665… → `3`.
Oynaklık = √(12 × 34/3) = √136 = 11.6619… → `12`. e = 1.6; Sharpe² = 2.56 × 12 / (34/3) = 92.16/34 = 2.7106;
√ = 1.6464 → `2`. Ondalık nokta yazılmaz. Satır ["4", "2", "3", "12", "2"].
d 8: positive-excess girdisi. μ = 0.02 → `0.02000000`. sd = √(17/15000): Y = ⌊4 × 17/15000 × 10^16⌋ =
⌊45333333333333.33…⌋ = 45333333333333; isqrt = 6733003 (6733003² = 45333329398009 ≤ Y < 6733004²
= 45333342864016); N = ⌊6733004/2⌋ = 3366502 → `0.03366502`.
Oynaklık = √0.0136 = 0.116619037… → 9. basamak 7 → `0.11661904`.
Sharpe = √(46.08/17) = 1.646386417… → 9. basamak 7 → `1.64638642`.
Satır ["4", "0.02000000", "0.03366502", "0.11661904", "1.64638642"].
`decimals` 9 ve -1 → INVALID_INPUT.

## periods-range
p 1: yıllık getiriler 0.05, 0.15, 0.10; rf 0.02; d 4. μ = 0.30/3 = 0.1 → `0.1000`.
Sapmalar -0.05, 0.05, 0; V = 0.005/2 = 0.0025; sd = 0.05 → `0.0500`; oynaklık = 0.05 × √1 → `0.0500`.
e = 0.08; Sharpe = 0.08/0.05 = 1.6 → `1.6000`. Satır ["3", "0.1000", "0.0500", "0.0500", "1.6000"].
p 366: günlük getiriler 0.001, -0.002, 0.003; rf 0.0001; d 6. μ = 0.002/3 = 0.000666… → `0.000667`.
Sapmalar 1/3000, -8/3000, 7/3000; kareler toplamı 114/9000000; V = 57/9000000 = 19/3000000 = 0.0000063333…
sd = 0.00251661… → `0.002517`. Oynaklık = √(19 × 366/3000000) = √0.002318 = 0.0481456… → `0.048146`.
e = 0.000666… - 0.0001 = 17/30000; Sharpe² = (289/900000000) × 366 × 3000000/19 = 317322/17100 = 18.55684…;
√ = 4.307765… → `4.307765`. Satır ["3", "0.000667", "0.002517", "0.048146", "4.307765"].
p 0 ve 367 → INVALID_INPUT.

## fraction-digits-max
Getiriler 0.00000001, 0.00000003, 0.00000002; rf 0.00000001; p 12; d 8. μ = 0.00000002 → `0.00000002`.
Sapmalar ∓1e-8, 0; V = 2e-16/2 = 1e-16; sd = 1e-8 → `0.00000001`. Oynaklık = 1e-8 × √12 = 3.464e-8 →
`0.00000003`. e = 1e-8; Sharpe = 1e-8 × √12 / 1e-8 = √12 = 3.4641016151… → `3.46410162`.
Satır ["3", "0.00000002", "0.00000001", "0.00000003", "3.46410162"].
Getiri `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
Oynaklık sınırı: getiriler -A ve A, A = 7 × 10^31 (32 basamak); rf 0; p 1; d 0. μ = 0 → `0`.
V = (A² + A²)/1 = 2A² = 98 × 10^62; sd = √98 × 10^31 = 7√2 × 10^31; √2 = 1.41421356237309504880168872420969807…,
7√2 = 9.89949493661166534161182106946788654…; sd = 98994949366116653416118210694678.865… → yuvarlama →
`98994949366116653416118210694679` (32 basamak); p 1 → oynaklık aynı. e = 0 → Sharpe `0`.
Satır ["2", "0", "98994949366116653416118210694679", "98994949366116653416118210694679", "0"].
A = 8 × 10^31: sd = √128 × 10^31 = 11.3137… × 10^31 = 1.131… × 10^32 → 33 tam basamak → INVALID_INPUT.
Sharpe sınırı: getiriler 10^24 - 1e-8 ve 10^24 + 1e-8 (999999999999999999999999.99999999 ve
1000000000000000000000000.00000001); rf 0; p 1; d 0. μ = 10^24 tam → `1000000000000000000000000` (25 basamak).
Sapmalar ±1e-8; V = 2 × 10^-16; sd = √2 × 10^-8 → `0`; oynaklık → `0` (yuvarlanmış sd 0, sd > 0).
Sharpe = 10^24 / (√2 × 10^-8) = 10^32/√2 = 7.07106781186547524400844362104849039… × 10^31 =
70710678118654752440084436210484.9039… → `70710678118654752440084436210485` (32 basamak).
Aynı yapı μ = 2 × 10^24 ile: Sharpe = √2 × 10^32 = 141421356237309504880168872420969.8… → 33 basamak →
INVALID_INPUT.

## zero-stdev
Getiriler `0.02`, `0.020`, `0.02` sayısal değerce eşit → sd = 0 → INVALID_INPUT.
Hemen dışı: 0.02 ve 0.02000001; rf 0.02; p 12; d 8. μ = 0.020000005 tam yarı → sıfırdan uzağa → `0.02000001`.
Sapmalar ±5e-9; V = 2 × 25e-18 / 1 = 5e-17; sd = 7.0710…e-9 → `0.00000001`. Oynaklık = √(6e-16) =
2.4494…e-8 → `0.00000002`. e = 5e-9; Sharpe² = 25e-18 × 12 / 5e-17 = 6; √6 = 2.449489742… → `2.44948974`.
Satır ["2", "0.02000001", "0.00000001", "0.00000002", "2.44948974"].

## half-up-tie
Getiriler 0, 0.2, 0.4; rf 0.075; p 4; d 1. μ = 0.2 → `0.2`; V = (0.04 + 0 + 0.04)/2 = 0.04; sd = 0.2 → `0.2`;
oynaklık = 0.2 × 2 = 0.4 → `0.4`. e = 0.125; Sharpe = 0.125 × 2 / 0.2 = 1.25 tam yarı. Kare karşılaştırması:
X = 1.5625, 4 × X × 100 = 625; (2 × 13 - 1)² = 625 ≤ 625 → N = 13 → `1.3`.
Satır ["3", "0.2", "0.2", "0.4", "1.3"].
Getiriler 0, 0.25, 0.5; rf 0.25; p 4; d 1 (zero-excess ile birlikte): μ = 0.25 tam yarı → `0.3`;
V = (0.0625 + 0 + 0.0625)/2 = 0.0625; sd = 0.25 tam yarı → (2 × 3 - 1)² = 25 ≤ 4 × 0.0625 × 100 = 25 → `0.3`;
oynaklık = 0.25 × 2 = 0.5 → `0.5`; e = 0 → Sharpe `0.0`. Satır ["3", "0.3", "0.3", "0.5", "0.0"].
Eksi ortalama: getiriler -0.25, 0, -0.125; rf 0; p 4; d 2. μ = -0.375/3 = -0.125 tam yarı → `-0.13`.
Sapmalar -0.125, 0.125, 0; V = 0.03125/2 = 0.015625; sd = 0.125 tam yarı → `0.13`. Oynaklık = √0.0625 = 0.25 →
`0.25`. e = -0.125; Sharpe = -0.125 × 2 / 0.125 = -2 → `-2.00`. Satır ["3", "-0.13", "0.13", "0.25", "-2.00"].

## negative-sharpe-away-from-zero
Getiriler 0, 0.2, 0.4; rf 0.325; p 4; d 1. μ, sd, oynaklık half-up-tie ile aynı (`0.2`, `0.2`, `0.4`).
e = -0.125; |Sharpe| = 1.25, N = 13; e < 0 → `-1.3` (sıfırdan uzağa, -1.2 değil).
Satır ["3", "0.2", "0.2", "0.4", "-1.3"].

## zero-excess
half-up-tie bölümündeki ikinci durum: μ = rf = 0.25, e = 0 → Sharpe `0.0` (eksi işaretsiz).

## negative-zero
Getiriler -0.01001, 0.00999; rf 0; p 1; d 2. μ = -0.00002/2 = -0.00001 → -0.00 → `0.00`.
Sapmalar ∓0.01; V = 0.0002; sd = 0.014142… → `0.01`; oynaklık (p 1) → `0.01`.
e = -0.00001; Sharpe = -0.00001/0.014142 = -0.000707… → -0.00 → `0.00`.
Satır ["2", "0.00", "0.01", "0.01", "0.00"].

## equal-decimal-forms
positive-excess serisi başka yazımlarla ve başka sırayla: `0.0600`, `-0.020`, `0.010`, `00.03`; rf `0.0040`;
p 12; d 4. Değerler 0.06, -0.02, 0.01, 0.03, rf 0.004 → positive-excess ile aynı satır
["4", "0.0200", "0.0337", "0.1166", "1.6464"]. Satır sırası (A4, A3, A1, A2) sonucu değiştirmez.

## names-overlap
Tablo sütunları `mean`, `count`, `sharpe`; getiri sütunu `mean` (= `mean_column`); `count` ve `sharpe`
sütunlarında `x` ve boş denetlenmez. Getiriler 0, 0.2, 0.4; rf 0.075; p 4; d 1 → half-up-tie ile aynı satır
["3", "0.2", "0.2", "0.4", "1.3"]; çıkış sütunları count, mean, stdev, annual_volatility, sharpe.

## name-exact-match
Tablo sütunları `r`, `" "`, `R`; getiri sütunu `" "` (tek boşluk). `r` ve `R` sütunlarında `x` ve boş
denetlenmez. `" "` sütunu 0.05, 0.15, 0.10; rf 0.02; p 1; d 4 → periods-range p 1 ile aynı satır
["3", "0.1000", "0.0500", "0.0500", "1.6000"].
Sütun `Getiri` iken `return_column` `getiri` → tabloda yok → INVALID_INPUT.

## leveraged-loss
Çeyreklik getiriler -1.5, 0.5, 0.2, -0.2; rf -0.01; p 4; d 4. Σ = -1.0; μ = -0.25 → `-0.2500`.
Sapmalar -1.25, 0.75, 0.45, 0.05; kareler 1.5625 + 0.5625 + 0.2025 + 0.0025 = 2.33; V = 2.33/3 = 0.776666…
sd = 0.881287… → `0.8813`. Oynaklık = √(4 × 0.776666…) = √3.106666… = 1.762574… → `1.7626`.
e = -0.25 - (-0.01) = -0.24; Sharpe² = 0.0576 × 4 / 0.776666… = 0.2304 × 3/2.33 = 0.296652…; √ = 0.544658…
→ eksi → `-0.5447`. Satır ["4", "-0.2500", "0.8813", "1.7626", "-0.5447"].

## no-intermediate-rounding
Getiriler 0.004, 0.016; rf 0; p 12; d 2. μ = 0.01 → `0.01`. Sapmalar ∓0.006; V = 0.000072/1 = 0.000072;
sd = 0.0084852… → `0.01`. Oynaklık = √0.000864 = 0.029393… → `0.03`.
Sharpe² = 0.0001 × 12 / 0.000072 = 16.666…; √ = 4.082482… → `4.08`.
Yuvarlanmış değerlerden türetilseydi 0.01 × √12 / 0.01 = 3.46 olurdu; beklenen `4.08`.
Satır ["2", "0.01", "0.01", "0.03", "4.08"].

## rounded-stdev-zero
Getiriler 0.01, 0.0101; rf 0; p 12; d 2. μ = 0.01005 → `0.01` (üçüncü basamak 0).
Sapmalar ∓0.00005; V = 2 × 0.0000000025 / 1 = 0.000000005; sd = 0.0000707… → `0.00`; oynaklık =
√0.00000006 = 0.000244… → `0.00`. Sharpe² = 0.0001010025 × 12 / 0.000000005 = 242406;
492.345² = 242403.6 < 242406 < 492.35² = 242408.5 → `492.35`.
Satır ["2", "0.01", "0.00", "0.00", "492.35"].
Sharpe sınırındaki vektörde de (integer-digits-max) sd ve oynaklık `0` yazılır.

## unchecked-columns
positive-excess girdisinde `ay` ve `not` sütunları (`dusus`, boş) denetlenmez ve çıkışa girmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
ADLAR = {"count_column": "count", "mean_column": "mean", "stdev_column": "stdev",
         "annual_volatility_column": "annual_volatility", "sharpe_column": "sharpe"}
CIKIS = ["count", "mean", "stdev", "annual_volatility", "sharpe"]


def B(tablo, getiri, rf, p, d, **adlar):
    return {"table": tablo, "return_column": getiri, "risk_free_rate": rf, "periods_per_year": p,
            **{**ADLAR, **adlar}, "decimals": d}


def R(getiriler):
    return T(["r"], [[g] for g in getiriler])


SONUC = lambda satir, sutunlar=CIKIS: {"table": T(sutunlar, [satir])}  # noqa: E731
AYLIK = [["A1", "0.01", ""], ["A2", "0.03", ""], ["A3", "-0.02", "dusus"], ["A4", "0.06", ""]]
ORNEK2 = ["0", "0.2", "0.4"]
SATIR1 = ["4", "0.0200", "0.0337", "0.1166", "1.6464"]
SATIR2 = ["3", "0.2", "0.2", "0.4", "1.3"]
YILLIK = ["0.05", "0.15", "0.10"]
SATIR_P1 = ["3", "0.1000", "0.0500", "0.0500", "1.6000"]
A7 = "7" + "0" * 31
A8 = "8" + "0" * 31
SD7 = "98994949366116653416118210694679"
VEKTORLER = [
    {"id": "positive-excess", "case": "typical", "covers": ["positive-excess", "unchecked-columns"],
     "oracle": "positive-excess",
     "input": B(T(["ay", "r", "not"], AYLIK), "r", "0.004", 12, 4, count_column="n", mean_column="ortalama",
                stdev_column="sd", annual_volatility_column="yillik_oynaklik", sharpe_column="sharpe"),
     "expected": SONUC(SATIR1, ["n", "ortalama", "sd", "yillik_oynaklik", "sharpe"])},
    {"id": "negative-excess", "case": "typical", "covers": ["negative-excess"], "oracle": "negative-excess",
     "input": B(R(["0.01", "-0.02", "0.005", "-0.015", "0"]), "r", "0.001", 52, 4),
     "expected": SONUC(["5", "-0.0040", "0.0129", "0.0933", "-2.7859"])},
    # sınırlar
    {"id": "rows-two", "case": "boundary", "covers": ["rows-min"], "oracle": "rows-min",
     "input": B(R(["0.01", "0.03"]), "r", "0", 12, 4),
     "expected": SONUC(["2", "0.0200", "0.0141", "0.0490", "4.8990"])},
    {"id": "rows-one", "case": "invalid", "covers": ["rows-min"], "oracle": "sozlesme",
     "input": B(R(["0.01"]), "r", "0", 12, 4)},
    {"id": "rows-zero", "case": "invalid", "covers": ["rows-min"], "oracle": "sozlesme",
     "input": B(R([]), "r", "0", 12, 4)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(R(["1", "3", "-2", "6"]), "r", "0.4", 12, 0),
     "expected": SONUC(["4", "2", "3", "12", "2"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(R(["0.01", "0.03", "-0.02", "0.06"]), "r", "0.004", 12, 8),
     "expected": SONUC(["4", "0.02000000", "0.03366502", "0.11661904", "1.64638642"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(R(ORNEK2), "r", "0.075", 4, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(R(ORNEK2), "r", "0.075", 4, -1)},
    {"id": "periods-one", "case": "boundary", "covers": ["periods-range"], "oracle": "periods-range",
     "input": B(R(YILLIK), "r", "0.02", 1, 4), "expected": SONUC(SATIR_P1)},
    {"id": "periods-max", "case": "boundary", "covers": ["periods-range"], "oracle": "periods-range",
     "input": B(R(["0.001", "-0.002", "0.003"]), "r", "0.0001", 366, 6),
     "expected": SONUC(["3", "0.000667", "0.002517", "0.048146", "4.307765"])},
    {"id": "periods-zero", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": B(R(ORNEK2), "r", "0.075", 0, 1)},
    {"id": "periods-over", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": B(R(ORNEK2), "r", "0.075", 367, 1)},
    {"id": "fraction-digits-eight", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(R(["0.00000001", "0.00000003", "0.00000002"]), "r", "0.00000001", 12, 8),
     "expected": SONUC(["3", "0.00000002", "0.00000001", "0.00000003", "3.46410162"])},
    {"id": "fraction-digits-nine", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(R(["0.00000001", "0.000000001"]), "r", "0", 12, 8)},
    {"id": "integer-digits-volatility", "case": "boundary", "covers": ["integer-digits-max", "periods-range"],
     "oracle": "integer-digits-max",
     "input": B(R(["-" + A7, A7]), "r", "0", 1, 0), "expected": SONUC(["2", "0", SD7, SD7, "0"])},
    {"id": "integer-digits-volatility-over", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(R(["-" + A8, A8]), "r", "0", 1, 0)},
    {"id": "integer-digits-sharpe", "case": "boundary", "covers": ["integer-digits-max", "rounded-stdev-zero"],
     "oracle": "integer-digits-max",
     "input": B(R(["9" * 24 + ".99999999", "1" + "0" * 24 + ".00000001"]), "r", "0", 1, 0),
     "expected": SONUC(["2", "1" + "0" * 24, "0", "0", "70710678118654752440084436210485"])},
    {"id": "integer-digits-sharpe-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(R(["1" + "9" * 24 + ".99999999", "2" + "0" * 24 + ".00000001"]), "r", "0", 1, 0)},
    {"id": "zero-stdev-equal-forms", "case": "invalid", "covers": ["zero-stdev"], "oracle": "sozlesme",
     "input": B(R(["0.02", "0.020", "0.02"]), "r", "0", 12, 4)},
    {"id": "near-equal-returns", "case": "boundary", "covers": ["half-up-tie", "zero-stdev"],
     "oracle": "zero-stdev", "input": B(R(["0.02", "0.02000001"]), "r", "0.02", 12, 8),
     "expected": SONUC(["2", "0.02000001", "0.00000001", "0.00000002", "2.44948974"])},
    # uçlar
    {"id": "half-up-tie-sharpe", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(R(ORNEK2), "r", "0.075", 4, 1), "expected": SONUC(SATIR2)},
    {"id": "negative-sharpe-tie", "case": "edge", "covers": ["half-up-tie", "negative-sharpe-away-from-zero"],
     "oracle": "negative-sharpe-away-from-zero",
     "input": B(R(ORNEK2), "r", "0.325", 4, 1), "expected": SONUC(["3", "0.2", "0.2", "0.4", "-1.3"])},
    {"id": "tie-mean-stdev-zero-excess", "case": "edge", "covers": ["half-up-tie", "zero-excess"],
     "oracle": "half-up-tie",
     "input": B(R(["0", "0.25", "0.5"]), "r", "0.25", 4, 1), "expected": SONUC(["3", "0.3", "0.3", "0.5", "0.0"])},
    {"id": "negative-mean-tie", "case": "edge", "covers": ["half-up-tie", "negative-sharpe-away-from-zero"],
     "oracle": "half-up-tie",
     "input": B(R(["-0.25", "0", "-0.125"]), "r", "0", 4, 2),
     "expected": SONUC(["3", "-0.13", "0.13", "0.25", "-2.00"])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(R(["-0.01001", "0.00999"]), "r", "0", 1, 2),
     "expected": SONUC(["2", "0.00", "0.01", "0.01", "0.00"])},
    {"id": "equal-forms-reordered", "case": "edge", "covers": ["equal-decimal-forms", "row-order"],
     "oracle": "equal-decimal-forms",
     "input": B(R(["0.0600", "-0.020", "0.010", "00.03"]), "r", "0.0040", 12, 4), "expected": SONUC(SATIR1)},
    {"id": "names-overlap", "case": "edge", "covers": ["names-overlap", "unchecked-columns"],
     "oracle": "names-overlap",
     "input": B(T(["mean", "count", "sharpe"], [["0", "x", ""], ["0.2", "", "x"], ["0.4", "x", "x"]]),
                "mean", "0.075", 4, 1),
     "expected": SONUC(SATIR2)},
    {"id": "name-space", "case": "edge", "covers": ["name-exact-match", "unchecked-columns"],
     "oracle": "name-exact-match",
     "input": B(T(["r", " ", "R"], [["x", "0.05", ""], ["", "0.15", "x"], ["x", "0.10", "x"]]), " ", "0.02", 1, 4),
     "expected": SONUC(SATIR_P1)},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["name-exact-match"], "oracle": "sozlesme",
     "input": B(T(["Getiri"], [["0.01"], ["0.03"]]), "getiri", "0", 12, 4)},
    {"id": "leveraged-loss", "case": "edge", "covers": ["leveraged-loss"], "oracle": "leveraged-loss",
     "input": B(R(["-1.5", "0.5", "0.2", "-0.2"]), "r", "-0.01", 4, 4),
     "expected": SONUC(["4", "-0.2500", "0.8813", "1.7626", "-0.5447"])},
    {"id": "no-intermediate-rounding", "case": "edge", "covers": ["no-intermediate-rounding"],
     "oracle": "no-intermediate-rounding",
     "input": B(R(["0.004", "0.016"]), "r", "0", 12, 2), "expected": SONUC(["2", "0.01", "0.01", "0.03", "4.08"])},
    {"id": "rounded-stdev-zero", "case": "edge", "covers": ["rounded-stdev-zero"], "oracle": "rounded-stdev-zero",
     "input": B(R(["0.01", "0.0101"]), "r", "0", 12, 2),
     "expected": SONUC(["2", "0.01", "0.00", "0.00", "492.35"])},
    # önkoşullar ve şema
    {"id": "return-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(R(["0.01", "", "0.03"]), "r", "0", 12, 4)},
    {"id": "return-cell-leading-dot", "case": "invalid", "oracle": "sozlesme",
     "input": B(R(["0.01", ".5"]), "r", "0", 12, 4)},
    {"id": "risk-free-percent", "case": "invalid", "oracle": "sozlesme",
     "input": B(R(ORNEK2), "r", "%1", 4, 1)},
    {"id": "duplicate-output-name", "case": "invalid", "oracle": "sozlesme",
     "input": B(R(ORNEK2), "r", "0.075", 4, 1, stdev_column="mean")},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(R(ORNEK2), "r", "0.075", 4, 1), "annualize_rf": True}},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["r", "not"], [["0", 1], ["0.2", "x"], ["0.4", "x"]]), "r", "0.075", 4, 1)},
]
