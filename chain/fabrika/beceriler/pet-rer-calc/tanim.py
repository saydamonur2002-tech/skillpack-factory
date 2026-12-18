from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pet-rer-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute resting energy requirement RER = 70 x weight^0.75 kcal/day and daily energy RER x factor per "
            "row in exact integer arithmetic, half-up rounded, and append both as new columns. Arithmetic only, "
            "not veterinary advice.")
GOVDE = (
    "**Kapsam (bağlayıcı):** Bu beceri veteriner tanısı, tedavi, diyet reçetesi ya da klinik karar değildir; "
    "yalnız verilen sayılara formülü uygular. Katsayının seçimi ve sonucun yorumu kullanıcıya aittir. Katsayı "
    "tablosu becerinin içinde yoktur; katsayı her satırda `factor_column` hücresinden gelir. Tür, yaşam evresi, "
    "kısırlaştırma ya da etkinlik bilgisi okunmaz; türe göre ayrım yoktur. Doğrusal yaklaşım (30 × kilo + 70) "
    "kapsam dışıdır. Kilo kilogramdır, sonuç kcal/gündür; birim dönüşümü yoktur.\n\n"
    "Her satırda RER = 70 × kilo^0.75 ve günlük enerji E = RER × katsayı hesaplanır; iki değer `rer_column` ve "
    "`energy_column` adlarıyla, bu sırayla tablonun sonuna eklenir. Girdi sütunları, hücreleri ve satır sırası "
    "değişmez; satırlar arasında anahtar yoktur, her satır kendi başına hesaplanır.\n\n"
    "Girdi: `table`, `weight_column`, `factor_column`, `rer_column`, `energy_column`, `decimals` (0–8 JSON tam "
    "sayısı); beş alan da zorunludur, başka alan yoktur. `weight_column` ve `factor_column` tabloda bulunur ve "
    "birbirinden farklıdır; `rer_column` ve `energy_column` tabloda yoktur ve birbirinden farklıdır. Dört ad boş "
    "olamaz ve yalnız boşluk karakterlerinden (U+0020, U+0009, U+000A, U+000D) oluşamaz; ad eşleşmesi birebir "
    "dizgi eşitliğidir (harf duyarlı, kırpma ve Unicode normalleştirmesi yok).\n\n"
    "Hücreler: her hücre JSON dizgisidir. Kilo ve katsayı hücreleri `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` desenine "
    "uyar (nokta ayraç; `+`, üs, virgül, boşluk yok; baştaki sıfırlar değeri değiştirmez). 0 < kilo ≤ 1000 ve "
    "0 < katsayı ≤ 10. Diğer sütunların hücreleri içerikçe denetlenmez ve olduğu gibi kopyalanır.\n\n"
    "Hesap: kilo ve katsayı kesin kesir olarak okunur; kayan nokta ve Decimal kuvvet ya da kök kullanılmaz. "
    "Sonuç, kesin değerin `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmış "
    "hâlidir: Y = S × kilo^(3/4), Y^4 = S^4 × kilo^3 kesin kesirdir; k = ⌊Y⌋ en büyük k^4 ≤ Y^4 tam sayısıdır; "
    "(2k + 1)^4 ≤ 16 × Y^4 ise k + 1, değilse k yazılır (S = 70 × 10^d ya da 70 × katsayı × 10^d). E yuvarlanmış "
    "RER'den değil kesin RER'den yuvarlanır. Sonuç tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise "
    "nokta yok); 0 sonucu geçerlidir.\n\n"
    "Satırsız tablo: satırsız sonuç, sütunlara yalnız iki yeni ad eklenir; `decimals` ve ad kuralları yine "
    "denetlenir. Kurala uymayan tek bir hücre ya da alan, başlık genişliğinde olmayan satır ya da dizgi olmayan "
    "hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "factor_column", "rer_column", "energy_column", "decimals"],
    "description": "Tablo, kilo ve katsayı sütunlarının adları, eklenecek RER ve günlük enerji sütunlarının "
                   "adları ve kesir basamağı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "factor_column": SUTUN_ADI, "rer_column": SUTUN_ADI,
        "energy_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["exact-power", "irrational-power"]
SINIRLAR = ["decimals-range", "factor-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "weight-range", "zero-result"]
UCLAR = ["decimal-forms", "duplicate-rows", "energy-from-exact-rer", "half-up-tie", "name-matching", "not-a-tie",
         "untouched-columns"]
KAPSAM = {
    "irrational-power": "Kilo^0.75 irrasyonel (2.5, 4, 7.5, 10, 30 kg): kesin değer yuvarlanır; tür sütunu "
                        "okunmaz.",
    "exact-power": "Kilo tam dördüncü kuvvet (1, 16, 81, 625, 0.0016): kilo^0.75 tam ve sonda sıfırlar yazılır "
                   "(`70.00`, `8750.00`).",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "weight-range": "Kilo 1000, `1000.00000000` ve en küçük pozitif `0.00000001` geçerli; `1000.00000001`, `0`, "
                    "`-0` INVALID_INPUT.",
    "factor-range": "Katsayı 10, `10.00000000` ve `0.00000001` geçerli; `10.00000001` ve `0` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı kilo ve katsayı kesin hesaplanır; 9 kesir basamaklı kilo "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 karakterlik tam kısımlı (baştaki sıfırlarla) kilo ve katsayı geçerli; 33 "
                          "karakterlik kilo INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki yeni ad eklenir; satırsızken `decimals` 9 ve yalnız boşluk ad "
               "INVALID_INPUT.",
    "zero-result": "Kilo `0.0001`, `decimals` 0: RER 0.07 → `0` geçerli; aynı satırda katsayı 10 ile E 0.7 → `1`.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: 8.75 → `9`, 10.5 → `11`, 17.5 → `18`, 472.5 → `473`.",
    "not-a-tie": "Yarıya çok yakın irrasyoneller: 1346.49997… → `1346`, 759.50002… → `760`, 545.49955… → `545`, "
                 "571.2499993… → `571.2`.",
    "energy-from-exact-rer": "E kesin RER'den: 12.5 kg × 1.6 → `745` (465 × 1.6 = 744 değil), 2 kg × 1.6 → `188` "
                             "(118 × 1.6 = 188.8 → 189 değil), 5.0625 kg × 2 → `473` (236 × 2 = 472 değil).",
    "decimal-forms": "`007`, `4.0`, `016.000`, `01.2`, `1.20`, `1.80` sayısal değeriyle hesaplanır; hücreler "
                     "olduğu gibi kalır.",
    "name-matching": "Adlar birebir: `kilo` ile `Kilo` ayrı sütun, başında boşluk olan ad geçerli ve birebir "
                     "eşlenir, U+00A0 tanımdaki boşluklardan değildir; büyük harf farkı olan yeni ad geçerli.",
    "untouched-columns": "Tür, not ve kod sütunlarındaki boş, boşluklu ve sayı olmayan hücreler denetlenmez, "
                         "aynen kopyalanır.",
    "duplicate-rows": "Aynı hayvan kodu iki satırda: her satır ayrı hesaplanır, birleştirilmez.",
}
ORNEK_GECERLI = "irrational-power"
ORNEK_GECERSIZ = "weight-zero"
OGRETI = ("RER = 70 × kilo^0.75 genelde irrasyoneldir; doğru yuvarlama için kuvvet hesaplanmaz, aday değerin "
          "dördüncü kuvveti 70^4 × kilo^3 ile tam sayı olarak karşılaştırılır. Günlük enerji kesin RER × katsayıdan "
          "bir kez yuvarlanır, yuvarlanmış RER'den değil. Tam yarı sıfırdan uzağa gider. Sınır dışı tek bir kilo "
          "ya da katsayı bütün girdiyi geçersiz kılar.")
KAYNAK = ("Formül: veteriner beslenmesinde yaygın RER = 70 × BW^0.75 (BW kg; Kleiber metabolik vücut ağırlığı "
          "yaklaşımı); sözleşmede olduğu gibi atıf bellekten, doğrulanmadı; yalnız formül ve 70, 0.75 sayıları "
          "olgu olarak kullanıldı. Beklenen değerler beceri koşusundan önce elle, kuvvetlerin tam olduğu "
          "satırlarda doğrudan, irrasyonel satırlarda k^4 ≤ 70^4 × 10^(4d) × kilo^3 < (k+1)^4 ve yarı sınaması "
          "(2k+1)^4 ≤ 16 × X ile bulundu; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile ayrı "
          "bir tam sayı dördüncü kök hesabı ve 50 basamaklı Decimal yaklaşığı karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. RER = 70 × w^(3/4), E = 70 × f × w^(3/4) (kesin RER × f). Her değer d = `decimals` kesir
basamağına `half_up` yuvarlandı: Y = S × w^(3/4) (S = 70 × 10^d ya da 70 × f × 10^d), X = Y^4 = S^4 × w^3;
k^4 ≤ X < (k+1)^4 ile k, (2k+1)^4 ≤ 16X ise N = k+1, değilse N = k; yazım N / 10^d, tam d kesir basamağı.
Yaklaşık değerler (…) yalnız okuma kolaylığı içindir; karar tam sayı karşılaştırmasıyla verildi ve ayrı bir
`fractions.Fraction` dördüncü kök hesabıyla denetlendi. Sütun sırası: girdi sütunları, rer_column,
energy_column.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunlar için vektör yazılmadı):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Tablo sütun adı (istekte geçmeyen) yalnız boşluktan oluşabilir mi: sözleşme yalnız "boş olmayan, farklı"
  diyor; yalnız boşluklu dört ad kuralı istekteki adlar içindir. Vektör yok.
- Doğrulama sırası ve hangi kuralın önce uygulandığı: hata zarfı tek olduğundan sonucu değiştirmez.
- `decimals` için `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2` olur ve
  girdi geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı. Yerine `"2"` (metin) vektörü var.
- JSON nesnesinde yinelenen anahtar `INVALID_JSON`'dur (standart §5.2); vektör nesnesiyle ifade edilemez.

## irrational-power
d = 1. Tür sütunu okunmaz.
P-012 kedi 4 kg, f 1.2: RER 197.98989… → `198.0`; E 237.58787… → `237.6`.
P-031 kopek 10 kg, f 1.6: RER 393.63892… → `393.6`; E 629.82228… → `629.8`.
P-040 kedi 2.5 kg, f 1.4: RER 139.17237… → `139.2`; E 194.84132… → `194.8`.
P-055 kopek 30 kg, f 1.8: RER 897.30271… → `897.3`; E 1615.14488… → `1615.1`.
P-061 kopek 7.5 kg, f 3: RER 317.24441… → `317.2`; E 951.73325… → `951.7`.
Hiçbiri yarıya yakın değil (kesilen kısım yarıdan en az 0.03 uzak).

## exact-power
d = 2. 1^(3/4) = 1 → RER 70 → `70.00`; f 1 → `70.00`.
16 = 2^4 → 8 → RER 560 → `560.00`; f 1.8 → 1008 → `1008.00`.
81 = 3^4 → 27 → RER 1890 → `1890.00`; f 3 → 5670 → `5670.00`.
625 = 5^4 → 125 → RER 8750 → `8750.00`; f 0.8 → 7000 → `7000.00`.
0.0016 = 0.2^4 → 0.008 → RER 0.56 → `0.56`; f 1.6 → 0.896 → `0.90`.

## decimals-range
d = 0: 10 kg f 1.6 → 393.63… → `394`, 629.82… → `630`; 1 kg f 1.6 → 70 → `70`, 112 → `112` (nokta yok).
d = 8: 2 kg f 1.6 → RER 117.72549813|55… → `117.72549814`; E 188.36079701|68… → `188.36079702`;
1 kg f 1.6 → `70.00000000`, `112.00000000`.
d = 9, d = -1 ve d = "2" (metin) → INVALID_INPUT.

## weight-range
d = 8. 1000 kg f 10: 1000^(3/4) = 10^2.25 = 177.82794100… → RER 12447.95587027|24… → `12447.95587027`;
E 124479.55870272|45… → `124479.55870272` (sözleşmedeki en büyük sonuç ≈ 124480).
`1000.00000000` kg f 1 → aynı RER `12447.95587027`, E `12447.95587027`.
`0.00000001` kg = 10^-8 → w^(3/4) = 10^-6 tam → RER 0.00007 → `0.00007000`; f 10 → 0.0007 → `0.00070000`.
Hemen dışı: kilo `1000.00000001`, `0`, `-0` → INVALID_INPUT.

## factor-range
d = 2, 16 kg (RER 560): f 10 → 5600 → `5600.00`; f `10.00000000` → `5600.00`.
d = 8, 1 kg: f `0.00000001` → E 70 × 10^-8 = 0.0000007 → `0.00000070`; RER `70.00000000`.
Hemen dışı: katsayı `10.00000001` ve `0` → INVALID_INPUT.

## fraction-digits-max
d = 8, kilo `2.12345678`, f `1.12345678`: RER 123.13474333|90… → `123.13474334`; E 138.33656225|78… →
`138.33656226`. Kilo `2.123456789` (9 kesir basamağı) → desene uymaz → INVALID_INPUT.

## integer-digits-max
d = 2. Kilo hücresi 30 sıfır + `16` (32 tam basamak) = 16, katsayı 31 sıfır + `2` = 2: RER 560 → `560.00`;
E 1120 → `1120.00`. Kilo 31 sıfır + `16` (33 tam basamak) → INVALID_INPUT.

## no-rows
columns [hayvan, kilo, katsayi], rows [] → columns [hayvan, kilo, katsayi, rer, enerji], rows [].
Satırsızken `decimals` 9 → INVALID_INPUT; satırsızken `rer_column` sekme+satır sonu (yalnız boşluk) →
INVALID_INPUT.

## zero-result
d = 0. 0.0001 = 0.1^4 → w^(3/4) = 0.001 → RER 0.07 → `0`; f 1.2 → E 0.084 → `0`; f 10 → E 0.7 → `1`.

## half-up-tie
d = 0. 0.0625 = 0.5^4 → 0.125 → RER 8.75 → `9`; f 2 → E 17.5 → tam yarı → `18`; f 1.2 → E 10.5 → tam yarı →
`11` (`half_even` 10 verirdi). 5.0625 = 1.5^4 → 3.375 → RER 236.25 → `236`; f 2 → E 472.5 → 945^4 = 16X, eşit →
`473` (yuvarlanmış RER'den 236 × 2 = 472 ve `half_even` 472 yanlış).

## not-a-tie
d = 0, f 1 (E = RER).
51.54 kg: RER 1346.49997807… ; k = 1346, 2693^4 × 10^6 > 16 × 70^4 × 5154^3 → `1346`.
24.02 kg: RER 759.50002468… ; k = 759, 1519^4 × 10^6 ≤ 16 × 70^4 × 2402^3 → `760`.
15.45 kg: RER 545.49955775… ; k = 545, 1091^4 × 10^6 > 16 × 70^4 × 1545^3 → `545`.
Ayrı vektör, d = 1: 16.43 kg f 1.4: RER 571.24999935… → `571.2` (6 anlamlı basamaklı yaklaşık hesap 571.250 →
571.3 verirdi); E 799.74999910… → `799.7`.

## energy-from-exact-rer
d = 0. 12.5 kg f 1.6: RER 465.35089… → `465`; E 744.56142… → `745` (465 × 1.6 = 744 yanlış).
2 kg f 1.6: RER 117.72549… → `118`; E 188.36079… → `188` (118 × 1.6 = 188.8 → 189 yanlış).

## decimal-forms
d = 2. `007` = 7, `1.20` = 1.2: RER 301.24619… → `301.25`; E 361.49543… → `361.50`.
`4.0` = 4, `01.2` = 1.2: `197.99`, `237.59`. `016.000` = 16, `1.80` = 1.8: `560.00`, `1008.00`. Hücreler aynen.

## name-matching
Tablo sütunları `Kilo`, `kilo`, ` katsayi` (başında boşluk). weight_column `kilo` (küçük harfli sütun; `Kilo`
sütunundaki `abc` denetlenmez), factor_column ` katsayi`, rer_column `Rer`, energy_column `rer` (harf farkı,
iki ayrı yeni ad). d = 0: 16 kg f 2 → `560`, `1120`; 1 kg f 1.5 → `70`, `105`.
Ayrı vektör: rer_column U+00A0 (bölünmez boşluk; sözleşmedeki dört boşluk karakterinden değil, yalnız boşluk
sayılmaz) → geçerli ad. 1 kg f 1, d = 0 → `70`, `70`.

## untouched-columns ve duplicate-rows
d = 1. Sütunlar kod, tur, not, kilo, katsayi. not hücreleri boş, üç boşluk, `n/a`, `-`; tur `?` ve boş —
denetlenmez, aynen kopyalanır. P-090 iki kez (4 kg f 1.2) → iki satırda da `198.0`, `237.6`.
10 kg f 1.6 → `393.6`, `629.8`; 16 kg f 1.8 → `560.0`, `1008.0`.

## Geçersiz girdiler (INVALID_INPUT, çıkış 2)
Kilo `0`, `-0`, `1000.00000001`, ` 4` (baştaki boşluk), `2.123456789`, 33 basamaklı tam kısım; katsayı
`10.00000001`, `0`; `decimals` 9, -1, `"2"`; diğer sütunda sayı (JSON 5) olan hücre; başlıktan kısa satır;
rer_column = energy_column; rer_column tabloda var; weight_column = factor_column; weight_column `Kilo` iken
tabloda yalnız `kilo`; eksik `decimals`; fazladan `mode` alanı.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def RER(tablo, ondalik, kilo="kilo", katsayi="katsayi", rer="rer", enerji="enerji"):
    return {"table": tablo, "weight_column": kilo, "factor_column": katsayi, "rer_column": rer,
            "energy_column": enerji, "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
HK = ["hayvan", "kilo", "katsayi"]
HKS = HK + ["rer", "enerji"]
KK = ["kilo", "katsayi"]
KKS = KK + ["rer", "enerji"]

IRR = [["P-012", "kedi", "4", "1.2"], ["P-031", "kopek", "10", "1.6"], ["P-040", "kedi", "2.5", "1.4"],
       ["P-055", "kopek", "30", "1.8"], ["P-061", "kopek", "7.5", "3"]]
TAM = [["A1", "1", "1"], ["A2", "16", "1.8"], ["A3", "81", "3"], ["A4", "625", "0.8"], ["A5", "0.0016", "1.6"]]
D0 = [["10", "1.6"], ["1", "1.6"]]
D8 = [["2", "1.6"], ["1", "1.6"]]
WMAX = [["1000", "10"], ["1000.00000000", "1"], ["0.00000001", "10"]]
FMAX = [["16", "10"], ["16", "10.00000000"]]
FMIN = [["1", "0.00000001"]]
FRAC = [["2.12345678", "1.12345678"]]
INT32 = [["0" * 30 + "16", "0" * 31 + "2"]]
SIFIR = [["0.0001", "1.2"], ["0.0001", "10"]]
YARI = [["0.0625", "2"], ["0.0625", "1.2"], ["5.0625", "2"]]
YAKIN = [["51.54", "1"], ["24.02", "1"], ["15.45", "1"]]
KESIN = [["12.5", "1.6"], ["2", "1.6"]]
BICIM = [["007", "1.20"], ["4.0", "01.2"], ["016.000", "1.80"]]
ADLAR = ["Kilo", "kilo", " katsayi"]
AD_SATIR = [["abc", "16", "2"], ["", "1", "1.5"]]
DOKUNMA_S = ["kod", "tur", "not", "kilo", "katsayi"]
DOKUNMA = [["P-090", "kedi", "", "4", "1.2"], ["P-090", "kedi", "   ", "4", "1.2"], ["P-091", "?", "n/a", "10", "1.6"],
           ["P-092", "", "-", "16", "1.8"]]

VEKTORLER = [
    # bölümler
    {"id": "irrational-power", "case": "typical", "covers": ["irrational-power"], "oracle": "irrational-power",
     "input": RER(T(["hayvan", "tur", "kilo", "katsayi"], IRR), 1, rer="rer_kcal", enerji="gunluk_kcal"),
     "expected": SONUC(["hayvan", "tur", "kilo", "katsayi", "rer_kcal", "gunluk_kcal"],
                       EK(IRR, [("198.0", "237.6"), ("393.6", "629.8"), ("139.2", "194.8"), ("897.3", "1615.1"),
                                ("317.2", "951.7")]))},
    {"id": "exact-power", "case": "typical", "covers": ["exact-power"], "oracle": "exact-power",
     "input": RER(T(HK, TAM), 2),
     "expected": SONUC(HKS, EK(TAM, [("70.00", "70.00"), ("560.00", "1008.00"), ("1890.00", "5670.00"),
                                     ("8750.00", "7000.00"), ("0.56", "0.90")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": RER(T(KK, D0), 0), "expected": SONUC(KKS, EK(D0, [("394", "630"), ("70", "112")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": RER(T(KK, D8), 8),
     "expected": SONUC(KKS, EK(D8, [("117.72549814", "188.36079702"), ("70.00000000", "112.00000000")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"]]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"]]), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"]]), "2")},
    {"id": "weight-max-min", "case": "boundary", "covers": ["weight-range"], "oracle": "weight-range",
     "input": RER(T(KK, WMAX), 8),
     "expected": SONUC(KKS, EK(WMAX, [("12447.95587027", "124479.55870272"), ("12447.95587027", "12447.95587027"),
                                      ("0.00007000", "0.00070000")]))},
    {"id": "weight-over", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"], ["1000.00000001", "1"]]), 2)},
    {"id": "weight-zero", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"], ["0", "1.2"]]), 2)},
    {"id": "weight-negative-zero", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["-0", "1.2"]]), 2)},
    {"id": "factor-max", "case": "boundary", "covers": ["factor-range"], "oracle": "factor-range",
     "input": RER(T(KK, FMAX), 2), "expected": SONUC(KKS, EK(FMAX, [("560.00", "5600.00"), ("560.00", "5600.00")]))},
    {"id": "factor-min", "case": "boundary", "covers": ["factor-range"], "oracle": "factor-range",
     "input": RER(T(KK, FMIN), 8), "expected": SONUC(KKS, EK(FMIN, [("70.00000000", "0.00000070")]))},
    {"id": "factor-over", "case": "invalid", "covers": ["factor-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"], ["16", "10.00000001"]]), 2)},
    {"id": "factor-zero", "case": "invalid", "covers": ["factor-range"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "0"]]), 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": RER(T(KK, FRAC), 8),
     "expected": SONUC(KKS, EK(FRAC, [("123.13474334", "138.33656226")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": RER(T(KK, [["2.123456789", "1.6"]]), 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["decimal-forms", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": RER(T(KK, INT32), 2),
     "expected": SONUC(KKS, EK(INT32, [("560.00", "1120.00")]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": RER(T(KK, [["0" * 31 + "16", "2"]]), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": RER(T(HK, []), 1), "expected": SONUC(HKS, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": RER(T(HK, []), 9)},
    {"id": "no-rows-blank-name", "case": "invalid", "covers": ["name-matching", "no-rows"], "oracle": "sozlesme",
     "input": RER(T(HK, []), 1, rer="\t\n")},
    {"id": "zero-result", "case": "boundary", "covers": ["zero-result"], "oracle": "zero-result",
     "input": RER(T(KK, SIFIR), 0), "expected": SONUC(KKS, EK(SIFIR, [("0", "0"), ("0", "1")]))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["energy-from-exact-rer", "half-up-tie"], "oracle": "half-up-tie",
     "input": RER(T(KK, YARI), 0), "expected": SONUC(KKS, EK(YARI, [("9", "18"), ("9", "11"), ("236", "473")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": RER(T(KK, YAKIN), 0),
     "expected": SONUC(KKS, EK(YAKIN, [("1346", "1346"), ("760", "760"), ("545", "545")]))},
    {"id": "not-a-tie-one-decimal", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": RER(T(KK, [["16.43", "1.4"]]), 1), "expected": SONUC(KKS, [["16.43", "1.4", "571.2", "799.7"]])},
    {"id": "energy-from-exact-rer", "case": "edge", "covers": ["energy-from-exact-rer"],
     "oracle": "energy-from-exact-rer", "input": RER(T(KK, KESIN), 0),
     "expected": SONUC(KKS, EK(KESIN, [("465", "745"), ("118", "188")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": RER(T(KK, BICIM), 2),
     "expected": SONUC(KKS, EK(BICIM, [("301.25", "361.50"), ("197.99", "237.59"), ("560.00", "1008.00")]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "untouched-columns"],
     "oracle": "name-matching", "input": RER(T(ADLAR, AD_SATIR), 0, "kilo", " katsayi", "Rer", "rer"),
     "expected": SONUC(ADLAR + ["Rer", "rer"], EK(AD_SATIR, [("560", "1120"), ("70", "105")]))},
    {"id": "name-nbsp", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": RER(T(KK, [["1", "1"]]), 0, rer="\u00a0"),
     "expected": SONUC(["kilo", "katsayi", "\u00a0", "enerji"], [["1", "1", "70", "70"]])},
    {"id": "untouched-columns", "case": "edge", "covers": ["duplicate-rows", "untouched-columns"],
     "oracle": "untouched-columns", "input": RER(T(DOKUNMA_S, DOKUNMA), 1),
     "expected": SONUC(DOKUNMA_S + ["rer", "enerji"],
                       EK(DOKUNMA, [("198.0", "237.6"), ("198.0", "237.6"), ("393.6", "629.8"),
                                    ("560.0", "1008.0")]))},
    # önkoşullar ve şema
    {"id": "weight-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": RER(T(KK, [[" 4", "1.2"]]), 2)},
    {"id": "non-string-cell", "case": "invalid", "covers": ["untouched-columns"], "oracle": "sozlesme",
     "input": RER(T(HK, [["P-012", "4", "1.2"], [5, "10", "1.6"]]), 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": RER(T(HK, [["P-012", "4", "1.2"], ["P-031", "10"]]), 2)},
    {"id": "rer-equals-energy", "case": "invalid", "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"]]), 2, rer="kcal", enerji="kcal")},
    {"id": "rer-exists", "case": "invalid", "oracle": "sozlesme",
     "input": RER(T(["kilo", "katsayi", "rer"], [["4", "1.2", ""]]), 2)},
    {"id": "weight-equals-factor", "case": "invalid", "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "4"]]), 2, katsayi="kilo")},
    {"id": "weight-case-mismatch", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": RER(T(KK, [["4", "1.2"]]), 2, kilo="Kilo")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in RER(T(KK, [["4", "1.2"]]), 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**RER(T(KK, [["4", "1.2"]]), 2), "mode": "linear"}},
]
