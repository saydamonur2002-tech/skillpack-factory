from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-column-divide"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Divide a decimal column by another column or by a nonzero constant, exactly, and append the quotient "
            "rounded half-up or half-even as a new column of the shared table. Use it for yields, rates and ratios.")
GOVDE = (
    "Her satırda `numerator_column` değerini `denominator` ile böler (`denominator.column` aynı satırdaki başka "
    "bir sütun ya da `denominator.constant` sabit ondalık) ve sonucu `result_column` adıyla tablonun sonuna ekler. "
    "Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Birimler: değerler birimsiz ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). "
    "Bölüm kesin hesaplanır, sonra `decimals` (0–8) kesir basamağına yuvarlanır ve tam o kadar kesir basamağıyla "
    "yazılır. `half_up`: tam yarıda sıfırdan uzağa (`0.125` → `0.13`, `-0.125` → `-0.13`); `half_even`: tam "
    "yarıda son basamağı çift olana. `-0` yazılmaz, `0` yazılır.\n\n"
    "Önkoşullar: payda sıfırsa (`0`, `0.0`, `-0`) girdi geçersizdir; sabit payda satır olmasa da desene uymalı ve "
    "sıfır olmamalıdır. Sonuç 32 tam basamağı aşarsa girdi geçersizdir. Kullanılan sütunlar tabloda var; "
    "`result_column` tabloda yok; her satır başlık genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "numerator_column", "denominator", "result_column", "decimals", "rounding"],
    "description": "Tablo, pay sütunu, payda (sütun ya da sabit), yeni sütun adı, kesir basamağı ve yuvarlama kuralı.",
    "properties": {
        "table": TABLO, "numerator_column": SUTUN_ADI, "result_column": SUTUN_ADI,
        "denominator": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "rounding": {"enum": ["half_up", "half_even"]},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-denominator", "constant-denominator"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "zero-denominator"]
UCLAR = ["equal-decimal-forms", "half-even-tie", "half-up-tie", "negative-values", "negative-zero", "not-a-tie"]
KAPSAM = {
    "column-denominator": "Payda aynı satırdaki sütun (verim = çıktı / girdi); diğer sütunlar denetlenmez.",
    "constant-denominator": "Payda bütün satırlar için aynı sabit (gram / 1000).",
    "decimals-range": "`decimals` 0 (ondalık noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "zero-denominator": "Sütunda `0` ya da `-0` payda, sabit `0` ya da `-0.0` INVALID_INPUT; hemen yanındaki "
                        "`0.00000001` geçerli.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; bölmeyle ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre kesin bölünür; 9 kesir basamağı hücrede ya da sabitte "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; sabit payda yine desene uymalı ve sıfır olmamalı.",
    "half-up-tie": "`half_up` tam yarıda sıfırdan uzağa: `0.125` → `0.13`, `-0.125` → `-0.13`, `2.5` → `3`.",
    "half-even-tie": "`half_even` tam yarıda çifte: `0.125` → `0.12`, `0.135` → `0.14`, `2.5` → `2`, `-0.5` → `0`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan bölümler (`0.12499999`, `0.12500001`, 1/3, 2/3) en yakına.",
    "negative-zero": "Sıfıra yuvarlanan negatif bölüm ve `-0` pay `0.00` yazılır, `-0.00` değil.",
    "negative-values": "Eksi pay ya da eksi payda: işaret kuralı, `half_up` sıfırdan uzağa.",
    "equal-decimal-forms": "`05.50`, `002.0`, `0100`, `-0.0` gibi yazımlar sayısal değeriyle bölünür; hücreler "
                           "olduğu gibi kalır.",
}
ORNEK_GECERLI = "column-denominator"
ORNEK_GECERSIZ = "zero-denominator-cell"
OGRETI = ("Bölüm kesin kesir olarak hesaplanır ve yalnız sonda bir kez istenen kesir basamağına yuvarlanır; ara "
          "yuvarlama ve kayan nokta yoktur. Sıfır payda, tek bir satırda bile olsa, bütün girdiyi geçersiz kılar. "
          "Sonuç her zaman tam `decimals` kesir basamağıyla yazılır.")
KAYNAK = ("Yuvarlama kuralları: IEEE 754-2008 roundTiesToAway (`half_up` burada sıfırdan uzağa) ve "
          "roundTiesToEven (`half_even`) tanımları, ondalık basamağa uygulanmış. Beklenen bölümler beceri "
          "koşusundan önce elle uzun bölmeyle hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` "
          "ile kesin bölüm ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin bölüm (kesir ya da uzun bölme), sonra `decimals` basamağındaki kalan, kesilen kısmın
yarıyla karşılaştırılmasıyla yuvarlanır. Tam yarıda `half_up` sıfırdan uzağa, `half_even` son basamağı çift olana.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- "Sonuç 32 tam basamağı aşarsa" yuvarlanmış, yazılacak değere uygulanır: 32 tam basamaklı bölüm yuvarlamayla
  10^32 olursa (33 basamak) girdi geçersizdir.
- Desen yalnız pay ve payda hücrelerine ve sabite uygulanır; diğer sütunlardaki hücreler denetlenmez.
- `decimals` JSON tam sayısıdır; `"2"` gibi metin şemaya uymaz.
- Payda sütunundaki sıfır, hangi satırda olursa olsun, bütün girdiyi geçersiz kılar.

## column-denominator
verim = cikti / girdi, 4 kesir, half_up. not sütunundaki `abc`, boş, `x`, `-` denetlenmez.
H1 2300/2400 = 23/24 = 0.958333… → 5. basamak 3 → 0.9583.
H2 1520/1600 = 0.95 → 0.9500. H3 2/3 = 0.666666… → 0.6667. H4 1/8 = 0.125 → 0.1250 (yuvarlama yok).

## constant-denominator
kg = gram / 1000, 3 kesir, half_even. 1500 → 1.500; 250 → 0.250; 1 → 0.001; -2500 → -2.500; 333 → 0.333.

## decimals-range
decimals 0, half_up: 9/3 = 3 → `3`; 10/3 = 3.333… → `3`; 20/3 = 6.666… → `7`; -20/3 = -6.666… → `-7`.
Ondalık nokta yazılmaz.
decimals 8, half_even: 1/7 = 0.14285714|2857… → 0.14285714; 2/7 = 0.28571428|5714… → 0.28571429;
1/3 = 0.33333333|33… → 0.33333333; 10/4 = 2.5 → 2.50000000.
decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT.

## zero-denominator
Payda sütununda 3. satır `0` (ilk iki satır geçerli) → INVALID_INPUT. `-0` → INVALID_INPUT. Sabit `0` ve `-0.0` →
INVALID_INPUT. Hemen yanı: sabit 0.00000001, decimals 0, half_up: 1 / 0.00000001 = 100000000;
-0.5 / 0.00000001 = -50000000; 0.00000001 / 0.00000001 = 1.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). Sabit 1, decimals 0, half_up: N → N; N.4 → N (0.4 < 0.5);
-N → -N. N / 0.1 = 10N = 33 basamak → INVALID_INPUT. N.5 / 1 = N.5 → half_up → N + 1 = 10^32 (33 basamak) →
INVALID_INPUT (varsayım: sınır yazılan değere uygulanır).

## fraction-digits-max
decimals 8, half_even, payda sütunu: 0.00000001 / 0.00000003 = 1/3 → 0.33333333; 0.00000002 / 0.00000003 = 2/3 →
0.66666667; 0.00000001 / 3 = 0.0000000033… → 0.00000000.
Pay `1.000000001` (9 kesir basamağı) → INVALID_INPUT. Sabit `1.000000001` → INVALID_INPUT.

## no-rows
columns [a, b], rows []; payda sütunu b ya da sabit 4 → columns [a, b, r], rows []. Satırsızken sabit `0`, `abc`,
bilinmeyen payda sütunu → INVALID_INPUT.

## half-up-tie
decimals 2, half_up: 1/8 = 0.125 → 0.13; -1/8 → -0.13; 1/-8 → -0.13; 27/200 = 0.135 → 0.14; -27/200 → -0.14.
decimals 0, half_up: 5/2 = 2.5 → 3; -5/2 → -3; 7/2 = 3.5 → 4; 1/2 → 1; -1/2 → -1.

## half-even-tie
decimals 2, half_even: 0.125 → 0.12 (2 çift); -0.125 → -0.12; 1/-8 → -0.12; 0.135 → 0.14 (3 tek, 4'e);
-0.135 → -0.14.
decimals 0, half_even: 2.5 → 2; -2.5 → -2; 3.5 → 4; 1.5 → 2; 0.5 → 0; -0.5 → -0 → `0`.

## not-a-tie
decimals 2, half_even, payda 1: 0.12499999 → 0.12 (yarının altında); 0.12500001 → 0.13 (yarının üstünde);
1/3 → 0.33; 2/3 → 0.67; -2/3 → -0.67.

## negative-zero
decimals 2, half_up: -1/300 = -0.00333… → -0.00 → `0.00`; -0 / 5 = 0 → `0.00`; 0 / -5 = 0 → `0.00`;
-0.004 / 1 → `0.00`; -0.005 / 1 tam yarı → sıfırdan uzağa → `-0.01`.
decimals 2, half_even: -1/200 = -0.005 tam yarı → çift 0 → `0.00`; -0.0051 / 1 → `-0.01`.

## negative-values
decimals 1, half_up: 10/-4 = -2.5 → -2.5; -10/-4 = 2.5 → 2.5; -7/2 = -3.5 → -3.5; -1/3 = -0.333… → -0.3;
-2/3 = -0.666… → -0.7.

## equal-decimal-forms
decimals 2, half_up: `05.50` / `002.0` = 5.5 / 2 = 2.75 → 2.75; `1.00000000` / `1` → 1.00; `-0.0` / `7` → 0.00;
`100` / `0100` → 1.00. Pay ve payda hücreleri olduğu gibi kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, pay, payda, ondalik, kural, sonuc="r": {  # noqa: E731
    "table": tablo, "numerator_column": pay, "denominator": payda, "result_column": sonuc,
    "decimals": ondalik, "rounding": kural}
SUT = lambda ad="b": {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
AB = ["a", "b"]
ABR = ["a", "b", "r"]
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
ONDALIK_SIFIR = [["9", "3"], ["10", "3"], ["20", "3"], ["-20", "3"]]
ONDALIK_SEKIZ = [["1", "7"], ["2", "7"], ["1", "3"], ["10", "4"]]
YARI2 = [["1", "8"], ["-1", "8"], ["1", "-8"], ["27", "200"], ["-27", "200"]]
YARI0 = [["5", "2"], ["-5", "2"], ["7", "2"], ["1", "2"], ["-1", "2"], ["3", "2"]]
VERIM = [["H1", "2400", "2300", "abc"], ["H2", "1600", "1520", ""], ["H3", "3", "2", "x"], ["H4", "8", "1", "-"]]
GRAM = [["A", "1500"], ["B", "250"], ["C", "1"], ["D", "-2500"], ["E", "333"]]
VEKTORLER = [
    {"id": "column-denominator", "case": "typical", "covers": ["column-denominator"], "oracle": "column-denominator",
     "input": B(T(["hat", "girdi", "cikti", "not"], VERIM), "cikti", SUT("girdi"), 4, "half_up", "verim"),
     "expected": SONUC(["hat", "girdi", "cikti", "not", "verim"],
                       EK(VERIM, ["0.9583", "0.9500", "0.6667", "0.1250"]))},
    {"id": "constant-denominator", "case": "typical", "covers": ["constant-denominator"],
     "oracle": "constant-denominator",
     "input": B(T(["urun", "gram"], GRAM), "gram", SAB("1000"), 3, "half_even", "kg"),
     "expected": SONUC(["urun", "gram", "kg"], EK(GRAM, ["1.500", "0.250", "0.001", "-2.500", "0.333"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(AB, ONDALIK_SIFIR), "a", SUT(), 0, "half_up"),
     "expected": SONUC(ABR, EK(ONDALIK_SIFIR, ["3", "3", "7", "-7"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(AB, ONDALIK_SEKIZ), "a", SUT(), 8, "half_even"),
     "expected": SONUC(ABR, EK(ONDALIK_SEKIZ, ["0.14285714", "0.28571429", "0.33333333", "2.50000000"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(AB, [["1", "3"]]), "a", SUT(), 9, "half_up")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(AB, [["1", "3"]]), "a", SUT(), -1, "half_up")},
    {"id": "zero-denominator-cell", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"], ["3", "4"], ["5", "0"]]), "a", SUT(), 2, "half_up")},
    {"id": "zero-denominator-cell-negative", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": B(T(AB, [["1", "-0"], ["3", "4"]]), "a", SUT(), 2, "half_up")},
    {"id": "zero-denominator-constant", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), "a", SAB("0"), 2, "half_up")},
    {"id": "zero-denominator-constant-negative", "case": "invalid", "covers": ["zero-denominator"],
     "oracle": "sozlesme", "input": B(T(AB, [["1", "2"]]), "a", SAB("-0.0"), 2, "half_even")},
    {"id": "tiny-denominator", "case": "boundary", "covers": ["zero-denominator"], "oracle": "zero-denominator",
     "input": B(T(["a"], [["1"], ["-0.5"], ["0.00000001"]]), "a", SAB("0.00000001"), 0, "half_up"),
     "expected": SONUC(["a", "r"], [["1", "100000000"], ["-0.5", "-50000000"], ["0.00000001", "1"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(["a"], [[N], [N + ".4"], ["-" + N]]), "a", SAB("1"), 0, "half_up"),
     "expected": SONUC(["a", "r"], [[N, N], [N + ".4", N], ["-" + N, "-" + N]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(["a"], [[N]]), "a", SAB("0.1"), 0, "half_up")},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(["a"], [[N + ".5"]]), "a", SAB("1"), 0, "half_up")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(T(AB, [["0.00000001", "0.00000003"], ["0.00000002", "0.00000003"], ["0.00000001", "3"]]),
                "a", SUT(), 8, "half_even"),
     "expected": SONUC(ABR, [["0.00000001", "0.00000003", "0.33333333"], ["0.00000002", "0.00000003", "0.66666667"],
                             ["0.00000001", "3", "0.00000000"]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(AB, [["1.000000001", "3"]]), "a", SUT(), 8, "half_even")},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": B(T(AB, [["1", "3"]]), "a", SAB("1.000000001"), 8, "half_even")},
    {"id": "no-rows-column", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(AB, []), "a", SUT(), 2, "half_up"), "expected": SONUC(ABR, [])},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(AB, []), "a", SAB("4"), 2, "half_even"), "expected": SONUC(ABR, [])},
    {"id": "no-rows-zero-constant", "case": "invalid", "covers": ["no-rows", "zero-denominator"],
     "oracle": "sozlesme", "input": B(T(AB, []), "a", SAB("0"), 2, "half_up")},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(AB, []), "a", SAB("abc"), 2, "half_up")},
    {"id": "no-rows-unknown-denominator", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(AB, []), "a", SUT("c"), 2, "half_up")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(AB, YARI2), "a", SUT(), 2, "half_up"),
     "expected": SONUC(ABR, EK(YARI2, ["0.13", "-0.13", "-0.13", "0.14", "-0.14"]))},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie", "input": B(T(AB, YARI0[:5]), "a", SUT(), 0, "half_up"),
     "expected": SONUC(ABR, EK(YARI0[:5], ["3", "-3", "4", "1", "-1"]))},
    {"id": "half-even-tie", "case": "edge", "covers": ["half-even-tie"], "oracle": "half-even-tie",
     "input": B(T(AB, YARI2), "a", SUT(), 2, "half_even"),
     "expected": SONUC(ABR, EK(YARI2, ["0.12", "-0.12", "-0.12", "0.14", "-0.14"]))},
    {"id": "half-even-tie-integer", "case": "edge", "covers": ["half-even-tie", "negative-zero"],
     "oracle": "half-even-tie", "input": B(T(AB, YARI0), "a", SUT(), 0, "half_even"),
     "expected": SONUC(ABR, EK(YARI0, ["2", "-2", "4", "0", "0", "2"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(AB, [["0.12499999", "1"], ["0.12500001", "1"], ["1", "3"], ["2", "3"], ["-2", "3"]]),
                "a", SUT(), 2, "half_even"),
     "expected": SONUC(ABR, [["0.12499999", "1", "0.12"], ["0.12500001", "1", "0.13"], ["1", "3", "0.33"],
                             ["2", "3", "0.67"], ["-2", "3", "-0.67"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(AB, [["-1", "300"], ["-0", "5"], ["0", "-5"], ["-0.004", "1"], ["-0.005", "1"]]),
                "a", SUT(), 2, "half_up"),
     "expected": SONUC(ABR, [["-1", "300", "0.00"], ["-0", "5", "0.00"], ["0", "-5", "0.00"],
                             ["-0.004", "1", "0.00"], ["-0.005", "1", "-0.01"]])},
    {"id": "negative-zero-half-even", "case": "edge", "covers": ["half-even-tie", "negative-zero"],
     "oracle": "negative-zero",
     "input": B(T(AB, [["-1", "200"], ["-0.0051", "1"]]), "a", SUT(), 2, "half_even"),
     "expected": SONUC(ABR, [["-1", "200", "0.00"], ["-0.0051", "1", "-0.01"]])},
    {"id": "negative-values", "case": "edge", "covers": ["negative-values"], "oracle": "negative-values",
     "input": B(T(AB, [["10", "-4"], ["-10", "-4"], ["-7", "2"], ["-1", "3"], ["-2", "3"]]), "a", SUT(), 1,
                "half_up"),
     "expected": SONUC(ABR, [["10", "-4", "-2.5"], ["-10", "-4", "2.5"], ["-7", "2", "-3.5"], ["-1", "3", "-0.3"],
                             ["-2", "3", "-0.7"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(AB, [["05.50", "002.0"], ["1.00000000", "1"], ["-0.0", "7"], ["100", "0100"]]), "a", SUT(), 2,
                "half_up"),
     "expected": SONUC(ABR, [["05.50", "002.0", "2.75"], ["1.00000000", "1", "1.00"], ["-0.0", "7", "0.00"],
                             ["100", "0100", "1.00"]])},
    # önkoşullar ve şema
    {"id": "numerator-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"], ["abc", "2"]]), "a", SUT(), 2, "half_up")},
    {"id": "denominator-cell-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "1e3"]]), "a", SUT(), 2, "half_up")},
    {"id": "unknown-numerator", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), "c", SUT(), 2, "half_up")},
    {"id": "result-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), "a", SUT(), 2, "half_up", "b")},
    {"id": "denominator-both", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), "a", {"column": "b", "constant": "2"}, 2, "half_up")},
    {"id": "bad-rounding", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), "a", SUT(), 2, "half_down")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"], ["3"]]), "a", SUT(), 2, "half_up")},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(AB, []), "a", SUT(), 2, "half_up"), "on_zero": "skip"}},
]
