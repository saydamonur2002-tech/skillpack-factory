from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "metallurgical-recovery"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute concentrate mass yield and metallurgical recovery percentages per row from feed, concentrate and "
            "tailing grades with the two-product formula, exactly, and append them to the shared table.")
GOVDE = (
    "Her satırda besleme (f), konsantre (c) ve artık (t) tenörlerinden iki ürün formülüyle konsantre kütle "
    "verimini ve metalurjik kazanımı yüzde olarak hesaplar ve `concentrate_yield_pct`, `recovery_pct` adıyla "
    "tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez. Kaynak: kütle korunumu F = C + T ve "
    "metal korunumu f·F = c·C + t·T'den C/F = (f − t)/(c − t), R = c(f − t) / (f(c − t)).\n\n"
    "Girdi: `table`, `feed_grade`, `concentrate_grade`, `tailing_grade` (her biri `{\"column\": ad}` ya da "
    "`{\"constant\": ondalık metin}`, tam olarak bir anahtar) ve `decimals` (0–8 tam sayı); başka alan yoktur. Aynı "
    "sütun birden çok alana verilebilir.\n\n"
    "- Tenörler aynı birimdedir (% ya da g/t); birim dönüşümü ve üst sınır denetimi yoktur. Çıkışlar yüzdedir.\n"
    "- Geçerlilik (satır başına): 0 ≤ t < f < c kesin. c = t, f = t, f = c, f < t, f > c, negatif tenör ve f = 0 "
    "geçersizdir. Sabitler satır olmasa da yalnız t ≥ 0, f > 0, c > 0 kurallarıyla denetlenir; alanlar arası "
    "kurallar satırsız tabloda denetlenmez.\n"
    "- `concentrate_yield_pct` = (f − t) / (c − t) × 100; `recovery_pct` = c × (f − t) / (f × (c − t)) × 100; kesin "
    "kesir aritmetiği, ara yuvarlama yok.\n"
    "- Her değer `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) ile bir kez yuvarlanır ve tam "
    "`decimals` basamakla yazılır (`decimals` 0 ise nokta yok). Çok küçük değer `0.00` yazılabilir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); boş, yalnız boşluk, "
    "virgüllü, `%` ya da `+` işaretli hücre geçersizdir. Adı geçmeyen sütunlar denetlenmez.\n"
    "- Sütun adları birebir eşleşir (harf duyarlı, kırpma yok). Çıkış adları tabloda bulunursa girdi geçersizdir.\n"
    "- Satırsız tablo: yalnız iki sütun adı eklenir; `column` sütunları yine tabloda olmalı, sabitler ve "
    "`decimals` yine doğrulanır.\n\n"
    "Önkoşullar: her satır başlık genişliğinde, bütün hücreler JSON metni, başlıklar boş olmayan ve benzersiz. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
KAYNAK_SEMASI = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "feed_grade", "concentrate_grade", "tailing_grade", "decimals"],
    "description": "Tablo, besleme, konsantre ve artık tenörü kaynakları (sütun ya da sabit) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "feed_grade": KAYNAK_SEMASI, "concentrate_grade": KAYNAK_SEMASI,
        "tailing_grade": KAYNAK_SEMASI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-sources", "constant-sources", "mixed-sources"]
SINIRLAR = ["decimals-range", "feed-equals-concentrate", "feed-equals-tailing", "fraction-digits-max",
            "grade-order", "integer-digits-max", "no-rows", "tailing-zero"]
UCLAR = ["column-name-exact", "decimal-forms", "duplicate-rows", "grade-above-100", "half-up-tie",
         "rounds-to-zero", "same-column", "unreferenced-cells"]
KAPSAM = {
    "column-sources": "Üç tenör de sütundan: Cu, Au, Zn satırları, 2 kesir basamağı.",
    "constant-sources": "Üç tenör de sabit: her satır aynı sonucu alır; `decimals` 0.",
    "mixed-sources": "Besleme sütundan, konsantre ve artık sabit; `decimals` 3.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "tailing-zero": "t = 0 ve t = `-0` geçerli (kazanım tam 100); t = -0.00000001 INVALID_INPUT.",
    "feed-equals-tailing": "f = t INVALID_INPUT; hemen içi f = t + 0.00000001 geçerli, çok küçük değerler.",
    "feed-equals-concentrate": "f = c ve c = t INVALID_INPUT; hemen içi f = c − 0.00000001 geçerli, kazanım "
                               "yuvarlamayla 100.00000000.",
    "grade-order": "f < t ve f > c INVALID_INPUT, geçerli satırdan sonra gelse de; f = 0 sabiti satırsız tabloda da "
                   "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre geçerli; 9 kesir basamağı hücrede ya da sabitte INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı konsantre tenörü geçerli; 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki ad eklenir; alanlar arası kural ve aynı sütun denetlenmez; sabit f = 0, "
               "bilinmeyen sütun ve `decimals` 9 INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 3.125 → 3.13, 22.5 → 23, 12.5 → 13, 62.5 → 63.",
    "rounds-to-zero": "f = t + 0.00000001, `decimals` 2: iki değer de `0.00` yazılır ve geçerlidir.",
    "grade-above-100": "c = 150: % için 100 üstü değer denetlenmez.",
    "decimal-forms": "`02.50`, `25.000`, `0.30`, `085` sayısal değeriyle; hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı hesaplanır, tekilleştirilmez.",
    "unreferenced-cells": "Adı geçmeyen sütunlarda boş, `abc`, yalnız boşluk hücreler denetlenmez, kopyalanır.",
    "column-name-exact": "`Feed` ile `feed` farklı; `\" \"` geçerli ad; `feed ` tabloda yoksa INVALID_INPUT.",
    "same-column": "Aynı sütun besleme ve artığa verilirse satırda f = t olur: INVALID_INPUT.",
}
ORNEK_GECERLI = "column-sources"
ORNEK_GECERSIZ = "feed-equals-tailing"
OGRETI = ("İki ürün formülü kütle ve metal korunumundan çıkar: verim (f − t)/(c − t), kazanım c(f − t)/(f(c − t)), "
          "ikisi de yüzde. Hesap kesin kesirle yapılır ve her çıkış yalnız sonda bir kez `half_up` ile yuvarlanır. "
          "Satırda 0 ≤ t < f < c kesin sağlanmazsa bütün girdi geçersizdir.")
KAYNAK = ("İki ürün formülü: cevher hazırlamada kamu malı tanım (kütle korunumu F = C + T ve metal korunumu "
          "f·F = c·C + t·T'den türetilir); telifli tablo ya da kod kullanılmadı. Beklenen değerler beceri "
          "koşusundan önce elle kesir hesabıyla bulundu; yalnız aritmetik denetimi için ayrı bir küçük "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: verim Y = (f − t)/(c − t) × 100, kazanım R = c(f − t)/(f(c − t)) × 100, kesin kesir; sonra
`decimals` basamağında kalan kısım yarıyla karşılaştırılır, tam yarıda sıfırdan uzağa (`half_up`).

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}`; iki sütun sırasıyla en sona eklenir.
- t = 0 sözleşmenin geçerlilik kuralına (0 ≤ t) göre geçerlidir; formül bu durumda R = c·f/(f·c) × 100 = tam 100
  verir. Sözleşmedeki "geçerli girdide iki değer de 100'den küçüktür" cümlesi t = 0 için doğru değildir; vektör
  geçerlilik kuralına ve formüle göre `100.00` bekler.
- Kesin değeri 100'ün hemen altında olan kazanım genel yuvarlama kuralıyla `100.00000000` yazılır.
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2` olur ve
  girdi geçerli hâle gelir. `"2"` ve `true` vektörü vardır.

## column-sources
Cu: Y = 2.2/24.7 × 100 = 8.906882… → 8.91; R = 25 × 2.2/(2.5 × 24.7) × 100 = 55/61.75 × 100 = 89.068825… → 89.07.
Au: Y = 3.85/84.65 × 100 = 4.548139… → 4.55; R = 327.25/355.53 × 100 = 92.045678… → 92.05.
Zn (6, 50, 1): Y = 5/49 × 100 = 10.204081… → 10.20; R = 250/294 × 100 = 85.034013… → 85.03.

## constant-sources
f 4, c 10, t 2, decimals 0: Y = 2/8 × 100 = 25 → 25; R = 20/32 × 100 = 62.5 → tam yarı → 63. İki satır aynı.

## mixed-sources
c 20, t 0.5 sabit, decimals 3. f 1: Y = 0.5/19.5 × 100 = 2.564102… → 2.564; R = 10/19.5 × 100 = 51.282051… →
51.282. f 2: Y = 1.5/19.5 × 100 = 7.692307… → 7.692; R = 30/39 × 100 = 76.923076… → 76.923.
f 10: Y = 9.5/19.5 × 100 = 48.717948… → 48.718; R = 190/195 × 100 = 97.435897… → 97.436.

## decimals-range
decimals 8, f 1, c 20, t 0.5: Y = 100/39 = 2.56410256|41… → 2.56410256; R = 2000/39 = 51.28205128|20… →
51.28205128. decimals 0 constant-sources ve half-up-tie-integer vektörlerinde. decimals 9 ve -1 → INVALID_INPUT.

## tailing-zero
t 0, f 2.5, c 25: Y = 2.5/25 × 100 = 10 → 10.00; R = 25 × 2.5/(2.5 × 25) × 100 = 100 → 100.00.
t `-0` (= 0), f 1, c 8: Y = 12.5 → 12.50; R = 100 → 100.00.
t -0.00000001 (ilk satır geçerli) → negatif tenör → INVALID_INPUT.

## feed-equals-tailing
f = t = 0.3 (c 25) → INVALID_INPUT.
f 0.30000001, c 25, t 0.3, decimals 8: Y = 0.00000001/24.7 × 100 = 0.0000000404858… → 0.00000004;
R = 25 × 0.00000001/(0.30000001 × 24.7) × 100 = 0.0000033738190… → 0.00000337.

## feed-equals-concentrate
f = c = 25 (t 0.3) → INVALID_INPUT. c = t = 0.3 (f 2.5) → INVALID_INPUT.
f 24.99999999, c 25, t 0.3, decimals 8: Y = 24.69999999/24.7 × 100 = 100 − 0.000001/24.7 = 99.99999995951… →
99.99999996; R = (24.69999999/24.7) × (25/24.99999999) × 100 ≈ 100 × (1 − 4.0486e-10 + 4.0000e-10) =
99.9999999995142… → 8. basamaktan sonra 95… ≥ yarı → 100.00000000.

## grade-order
Her vektörde ilk satır Cu (2.5, 25, 0.3) geçerli; ikinci satır: f 0.2 < t 0.3; f 30 > c 25 → ikisi de
INVALID_INPUT. f = 0: satırsız tabloda sabit f `0` → INVALID_INPUT (no-rows).

## fraction-digits-max
8 kesir basamaklı hücre (0.30000001, 24.99999999) geçerli: yukarıda. f `2.500000001` hücresi ve c sabiti
`25.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
c = 8·10^31 (32 basamak), f 4, t 2, decimals 2: Y = 2/(8·10^31 − 2) × 100 ≈ 2.5·10^-30 → 0.00;
R = 8·10^31 × 2/(4 × (8·10^31 − 2)) × 100 = 50 × 8·10^31/(8·10^31 − 2) = 50.000…00125 → 50.00.
c = 10^32 (33 basamak) → desen dışı → INVALID_INPUT.

## no-rows
Cu parametreleri, rows [] → columns + [concentrate_yield_pct, recovery_pct], rows [].
Sabitler f 5, c 3, t 1 (f > c) satırsız → alanlar arası kural denetlenmez → geçerli, rows [].
feed_grade ve tailing_grade aynı sütun `g`, satırsız → geçerli, rows [].
Satırsız: sabit f `0` (f > 0 değil) → INVALID_INPUT; bilinmeyen sütun `x` → INVALID_INPUT; decimals 9 →
INVALID_INPUT.

## half-up-tie
decimals 2, f 1.25, c 9, t 1: Y = 0.25/8 × 100 = 3.125 → tam yarı → 3.13; R = 9 × 0.25/(1.25 × 8) × 100 = 22.5 →
22.50.
decimals 0: (1.25, 9, 1) → Y 3.125 → 3, R 22.5 → 23; (4, 10, 2) → 25, 62.5 → 63; (1.5, 5, 1) → Y = 0.5/4 × 100 =
12.5 → 13, R = 2.5/6 × 100 = 41.666… → 42; (2, 4, 1) → Y = 1/3 × 100 = 33.333… → 33, R = 4/6 × 100 = 66.666… → 67.

## rounds-to-zero
f 0.30000001, c 25, t 0.3, decimals 2: Y = 0.0000000404… → 0.00; R = 0.0000033738… → 0.00 (geçerli sonuç).

## grade-above-100
f 50, c 150, t 10: Y = 40/140 × 100 = 28.571428… → 28.57; R = 150 × 40/(50 × 140) × 100 = 85.714285… → 85.71.

## decimal-forms
`02.50`, `25.000`, `0.30` = Cu → 8.91, 89.07; `4.20`, `085`, `0.350` = Au → 4.55, 92.05. Hücreler değişmez.

## duplicate-rows ve unreferenced-cells
Üç Cu satırı (2.5, 25, 0.3), not sütununda ``, `abc`, ` ` → her biri 8.91, 89.07; not hücreleri olduğu gibi.

## column-name-exact
Sütunlar `Feed`, `feed`, ` `, `t`: feed_grade `feed`, concentrate_grade ` `, tailing_grade `t`; `Feed` hücresi
`x` denetlenmez. (2.5, 25, 0.3) → 8.91, 89.07. feed_grade `feed ` (sonda boşluk) tabloda yok → INVALID_INPUT.

## same-column
feed_grade ve tailing_grade aynı sütun `g` (satırda f = t = 2.5), c 25 → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731


def M(tablo, f=SUT("f"), c=SUT("c"), t=SUT("t"), ondalik=2):
    return {"table": tablo, "feed_grade": f, "concentrate_grade": c, "tailing_grade": t, "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + ["concentrate_yield_pct", "recovery_pct"], satirlar)}


MFCT = ["metal", "f", "c", "t"]
CU = ["Cu", "2.5", "25", "0.3"]
AU = ["Au", "4.2", "85", "0.35"]
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
BUYUK_C = "8" + "0" * 31
CIFT = lambda satir: M(T(MFCT, [CU, satir]))  # noqa: E731
DUPL = [["Cu", "", "2.5", "25", "0.3"], ["Cu", "abc", "2.5", "25", "0.3"], ["Cu", " ", "2.5", "25", "0.3"]]
YARI0 = [["a", "1.25", "9", "1"], ["b", "4", "10", "2"], ["c", "1.5", "5", "1"], ["d", "2", "4", "1"]]
VEKTORLER = [
    {"id": "column-sources", "case": "typical", "covers": ["column-sources"], "oracle": "column-sources",
     "input": M(T(MFCT, [CU, AU, ["Zn", "6", "50", "1"]])),
     "expected": SONUC(MFCT, EK([CU, AU, ["Zn", "6", "50", "1"]],
                                [("8.91", "89.07"), ("4.55", "92.05"), ("10.20", "85.03")]))},
    {"id": "constant-sources", "case": "typical", "covers": ["constant-sources", "decimals-range", "half-up-tie"],
     "oracle": "constant-sources",
     "input": M(T(["shift"], [["A"], ["B"]]), SAB("4"), SAB("10"), SAB("2"), 0),
     "expected": SONUC(["shift"], [["A", "25", "63"], ["B", "25", "63"]])},
    {"id": "mixed-sources", "case": "typical", "covers": ["mixed-sources"], "oracle": "mixed-sources",
     "input": M(T(["id", "f"], [["1", "1"], ["2", "2"], ["3", "10"]]), SUT("f"), SAB("20"), SAB("0.5"), 3),
     "expected": SONUC(["id", "f"], [["1", "1", "2.564", "51.282"], ["2", "2", "7.692", "76.923"],
                                     ["3", "10", "48.718", "97.436"]])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": M(T(["id"], [["1"]]), SAB("1"), SAB("20"), SAB("0.5"), 8),
     "expected": SONUC(["id"], [["1", "2.56410256", "51.28205128"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": M(T(MFCT, [CU]), ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": M(T(MFCT, [CU]), ondalik=-1)},
    {"id": "tailing-zero", "case": "boundary", "covers": ["tailing-zero"], "oracle": "tailing-zero",
     "input": M(T(MFCT, [["Cu", "2.5", "25", "0"], ["Pb", "1", "8", "-0"]])),
     "expected": SONUC(MFCT, [["Cu", "2.5", "25", "0", "10.00", "100.00"], ["Pb", "1", "8", "-0", "12.50", "100.00"]])},
    {"id": "tailing-negative", "case": "invalid", "covers": ["tailing-zero"], "oracle": "sozlesme",
     "input": CIFT(["Pb", "2.5", "25", "-0.00000001"])},
    {"id": "feed-equals-tailing", "case": "invalid", "covers": ["feed-equals-tailing"], "oracle": "sozlesme",
     "input": CIFT(["Pb", "0.3", "25", "0.3"])},
    {"id": "feed-just-above-tailing", "case": "boundary", "covers": ["feed-equals-tailing", "fraction-digits-max"],
     "oracle": "feed-equals-tailing",
     "input": M(T(MFCT, [["Cu", "0.30000001", "25", "0.3"]]), ondalik=8),
     "expected": SONUC(MFCT, [["Cu", "0.30000001", "25", "0.3", "0.00000004", "0.00000337"]])},
    {"id": "feed-equals-concentrate", "case": "invalid", "covers": ["feed-equals-concentrate"], "oracle": "sozlesme",
     "input": CIFT(["Pb", "25", "25", "0.3"])},
    {"id": "concentrate-equals-tailing", "case": "invalid", "covers": ["feed-equals-concentrate"],
     "oracle": "sozlesme", "input": CIFT(["Pb", "2.5", "0.3", "0.3"])},
    {"id": "feed-just-below-concentrate", "case": "boundary",
     "covers": ["feed-equals-concentrate", "fraction-digits-max"], "oracle": "feed-equals-concentrate",
     "input": M(T(MFCT, [["Cu", "24.99999999", "25", "0.3"]]), ondalik=8),
     "expected": SONUC(MFCT, [["Cu", "24.99999999", "25", "0.3", "99.99999996", "100.00000000"]])},
    {"id": "feed-below-tailing", "case": "invalid", "covers": ["grade-order"], "oracle": "sozlesme",
     "input": CIFT(["Pb", "0.2", "25", "0.3"])},
    {"id": "feed-above-concentrate", "case": "invalid", "covers": ["grade-order"], "oracle": "sozlesme",
     "input": CIFT(["Pb", "30", "25", "0.3"])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": CIFT(["Pb", "2.500000001", "25", "0.3"])},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": M(T(MFCT, [CU]), c=SAB("25.000000001"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": M(T(MFCT, [["X", "4", BUYUK_C, "2"]])),
     "expected": SONUC(MFCT, [["X", "4", BUYUK_C, "2", "0.00", "50.00"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": M(T(MFCT, [["X", "4", "1" + "0" * 32, "2"]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": M(T(MFCT, [])), "expected": SONUC(MFCT, [])},
    {"id": "no-rows-cross-rule-unchecked", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": M(T(["id"], []), SAB("5"), SAB("3"), SAB("1")), "expected": SONUC(["id"], [])},
    {"id": "no-rows-same-column", "case": "boundary", "covers": ["no-rows", "same-column"], "oracle": "no-rows",
     "input": M(T(["g", "c"], []), SUT("g"), SUT("c"), SUT("g")), "expected": SONUC(["g", "c"], [])},
    {"id": "no-rows-feed-zero-constant", "case": "invalid", "covers": ["grade-order", "no-rows"],
     "oracle": "sozlesme",
     "input": M(T(["id"], []), SAB("0"), SAB("10"), SAB("0"))},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": M(T(MFCT, []), f=SUT("x"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": M(T(MFCT, [["a", "1.25", "9", "1"]])),
     "expected": SONUC(MFCT, [["a", "1.25", "9", "1", "3.13", "22.50"]])},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie", "input": M(T(MFCT, YARI0), ondalik=0),
     "expected": SONUC(MFCT, EK(YARI0, [("3", "23"), ("25", "63"), ("13", "42"), ("33", "67")]))},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": M(T(MFCT, [["Cu", "0.30000001", "25", "0.3"]])),
     "expected": SONUC(MFCT, [["Cu", "0.30000001", "25", "0.3", "0.00", "0.00"]])},
    {"id": "grade-above-100", "case": "edge", "covers": ["grade-above-100"], "oracle": "grade-above-100",
     "input": M(T(MFCT, [["Sn", "50", "150", "10"]])),
     "expected": SONUC(MFCT, [["Sn", "50", "150", "10", "28.57", "85.71"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": M(T(MFCT, [["Cu", "02.50", "25.000", "0.30"], ["Au", "4.20", "085", "0.350"]])),
     "expected": SONUC(MFCT, [["Cu", "02.50", "25.000", "0.30", "8.91", "89.07"],
                              ["Au", "4.20", "085", "0.350", "4.55", "92.05"]])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows", "unreferenced-cells"],
     "oracle": "duplicate-rows", "input": M(T(["metal", "not", "f", "c", "t"], DUPL)),
     "expected": SONUC(["metal", "not", "f", "c", "t"], EK(DUPL, [("8.91", "89.07")] * 3))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": M(T(["Feed", "feed", " ", "t"], [["x", "2.5", "25", "0.3"]]), SUT("feed"), SUT(" "), SUT("t")),
     "expected": SONUC(["Feed", "feed", " ", "t"], [["x", "2.5", "25", "0.3", "8.91", "89.07"]])},
    {"id": "column-name-not-trimmed", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": M(T(["Feed", "feed", " ", "t"], [["x", "2.5", "25", "0.3"]]), SUT("feed "), SUT(" "), SUT("t"))},
    {"id": "same-column-in-rows", "case": "invalid", "covers": ["same-column"], "oracle": "sozlesme",
     "input": M(T(["g", "c"], [["2.5", "25"]]), SUT("g"), SUT("c"), SUT("g"))},
    # şema ve hücre kuralları
    {"id": "percent-cell", "case": "invalid", "oracle": "sozlesme", "input": CIFT(["Pb", "2.5%", "25", "0.3"])},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": CIFT(["Pb", "2.5", "", "0.3"])},
    {"id": "constant-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": M(T(MFCT, [CU]), t={"constant": 0.3})},
    {"id": "result-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": M(T(MFCT + ["recovery_pct"], [CU + ["x"]]))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in M(T(MFCT, [CU])).items() if k != "tailing_grade"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**M(T(MFCT, [CU])), "unit": "%"}},
    {"id": "decimals-string", "case": "invalid", "oracle": "sozlesme", "input": M(T(MFCT, [CU]), ondalik="2")},
]
