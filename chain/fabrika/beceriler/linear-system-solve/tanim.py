from fabrika.sema import SUTUN_ADI, TABLO

AD = "linear-system-solve"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Solve a square system of up to ten linear equations given as rows of the shared table by exact "
            "rational Gaussian elimination and return whether the solution is unique, absent or infinite, with "
            "the rounded values of a unique solution.")
GOVDE = (
    "Her satırı bir doğrusal denklem olan tablodaki n bilinmeyenli n denklemlik sistemi kesin rasyonel Gauss yok "
    "etmesiyle çözer; çözüm durumunu ve değerlerini yeni bir tablo olarak verir. Kaynak: Gauss yok etmesi (kesin "
    "kesirlerle; sonuç seçimden bağımsızdır).\n\n"
    "Girdi: `table`, `variables` (1–10 öğeli, birbirinden farklı, tabloda bulunan sütun adları), "
    "`constant_column`, `decimals` (JSON tam sayısı, 0–8; `2.0`, `\"2\"`, `true` geçersiz) ve `rounding` (`half_up` ya da `half_even`); beşi de "
    "zorunlu, başka alan yok.\n\n"
    "- Her satır: `Σ katsayı(değişken) · değişken = sabit`. `constant_column` `variables` içinde olmamalıdır. "
    "Satır sayısı `variables` sayısına eşit olmalıdır (kare sistem); satırsız tablo geçersizdir.\n"
    "- `variables` ve `constant_column` dışındaki sütunlar yok sayılır. Kullanılan her hücre ondalık metindir "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır).\n"
    "- Sonuç `{\"status\", \"table\"}`; tablo sütunları `variable`, `value`. `unique`: satırlar `variables` "
    "sırasıyla `[ad, değer]`, değer kesin kesirden yuvarlanır. `none` (çelişkili) ve `infinite` (sonsuz çözüm): "
    "`rows` boş.\n"
    "- Yuvarlama: `half_up` tam yarıda sıfırdan uzağa (`0.125` → `0.13`, `-0.125` → `-0.13`), `half_even` tam "
    "yarıda son basamak çift (`0.125` → `0.12`, `0.135` → `0.14`). Sonuç tam `decimals` kesir basamağıyla "
    "yazılır (`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır. Yuvarlanmış bir değerin tam "
    "kısmı 32 basamağı aşarsa bütün girdi geçersizdir.\n\n"
    "Önkoşullar: başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni; adlar "
    "harf duyarlı, kırpmasız karşılaştırılır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "variables", "constant_column", "decimals", "rounding"],
    "description": "Denklem tablosu, değişken sütunları (1–10), sabit sütunu, kesir basamağı ve yuvarlama kuralı.",
    "properties": {
        "table": TABLO,
        "variables": {"type": "array", "minItems": 1, "maxItems": 10, "uniqueItems": True, "items": SUTUN_ADI},
        "constant_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "rounding": {"enum": ["half_up", "half_even"]},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["status", "table"],
    "properties": {
        "status": {"enum": ["unique", "none", "infinite"]},
        "table": {"type": "object", "additionalProperties": False, "required": ["columns", "rows"],
                  "properties": {
                      "columns": {"const": ["variable", "value"]},
                      "rows": {"type": "array", "maxItems": 10,
                               "items": {"type": "array", "minItems": 2, "maxItems": 2,
                                         "prefixItems": [SUTUN_ADI,
                                                         {"type": "string",
                                                          "pattern": "^-?[0-9]{1,32}(\\.[0-9]{1,8})?$"}]}}}},
    },
}
BOLUMLER = ["infinite", "none", "unique"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "square-system", "variables-count"]
UCLAR = ["decimal-forms", "half-even-tie", "half-up-tie", "inconsistent-and-dependent", "negative-zero",
         "not-a-tie", "pivot-swap", "unused-columns-ignored", "variable-order"]
KAPSAM = {
    "infinite": "Bağımlı denklemler (x + y = 1, 2x + 2y = 2; 3 bilinmeyenli rank 2): `infinite`, satır yok.",
    "none": "Çelişkili denklemler (x + y = 1, x + y = 2): `none`, satır yok.",
    "unique": "Tek çözüm: 2 ve 3 bilinmeyenli tam ve ondalık katsayılı sistemler (sözleşme örneği).",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, `\"2\"`, `true` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı katsayı ve sabit geçerli; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı değer geçerli; bölmeyle ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "square-system": "1×1 ve 10×10 kare sistem geçerli; satır sayısı değişken sayısından farklıysa ya da satır "
                     "yoksa INVALID_INPUT.",
    "variables-count": "1 ve 10 değişken geçerli; 0 ve 11 değişken INVALID_INPUT. Tek değişkende 0x = 0 "
                       "`infinite`, 0x = 3 `none`.",
    "decimal-forms": "`02.0`, `-0`, `05.00`, `-0.50`, `0.0`, `1.000` sayısal değerleriyle okunur.",
    "half-even-tie": "`half_even` tam yarıda çifte: 1/8 → `0.12`, 5/8 → `0.62`, 2.5 → `2`, 3.5 → `4`.",
    "half-up-tie": "`half_up` tam yarıda sıfırdan uzağa: 1/8 → `0.13`, 5/8 → `0.63`, 2.5 → `3`, -0.5 → `-1`.",
    "inconsistent-and-dependent": "Hem bağımlı hem çelişkili denklem içeren sistem `none` döner, `infinite` değil.",
    "negative-zero": "Sıfıra yuvarlanan negatif değer ve `-0` sonuç işaretsiz yazılır (`0.00`, `0`).",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (0.12499999, 0.12500001, 1/3, 2/3, 1/7) en yakına.",
    "pivot-swap": "İlk satırın ilk katsayısı sıfır olan sistem (satır değişimi gerektirir) doğru çözülür.",
    "unused-columns-ignored": "`variables` ve `constant_column` dışındaki `abc`, boş, `1e3` hücreleri denetlenmez.",
    "variable-order": "Çıkış satırları tablo sütun sırasına değil `variables` sırasına göredir.",
}
ORNEK_GECERLI = "ornek-unique"
ORNEK_GECERSIZ = "rows-more-than-variables"
OGRETI = ("Sistem kesin kesirlerle çözülür; ara yuvarlama ve kayan nokta yoktur. Önce çözümün türü belirlenir: "
          "katsayı matrisi tam ranklıysa `unique`, değilse çelişki varsa `none`, yoksa `infinite`. Yalnız tek "
          "çözümde değerler sonda bir kez `decimals` basamağına yuvarlanır ve `variables` sırasıyla yazılır.")
KAYNAK = ("Doğrusal cebir: kare sistem det ≠ 0 ise tek çözümlüdür (Cramer kuralı); det = 0 ise genişletilmiş "
          "matrisin rankı katsayı matrisininkinden büyükse çözüm yok, eşitse sonsuz çözüm vardır "
          "(Rouché–Capelli). Beklenen değerler beceri koşusundan önce elle, yerine koyma ve Cramer kuralıyla "
          "hesaplandı, her çözüm denklemlere geri konarak denetlendi. Yalnız aritmetik denetimi için ayrı bir "
          "karalama betiğinde `fractions.Fraction` ile determinant ve rank karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: 2 bilinmeyende Cramer kuralı (x = Dx / D, y = Dy / D), 3 ve daha çok bilinmeyende yerine koyma;
tek çözüm denklemlere geri konarak denetlendi. D = 0 ise genişletilmiş matrisin rankına bakıldı. Yuvarlama
kesin kesirden, kesilen kısmın yarıyla karşılaştırılmasıyla.

Varsayımlar (sözleşme açıkça söylemiyor):
- `constant_column` tabloda bulunmalıdır; bulunmazsa girdi geçersizdir.
- Hem çelişkili hem bağımlı sistem (ör. iki eşdeğer denklem ve 0 = 5) çözümsüzdür: `none`.
- Sonuç tablosunun başlığı `none` ve `infinite` durumunda da `["variable", "value"]`dır.
- `2.0` gibi tam değerli kayan sayı `decimals` olarak JCS (RFC 8785) yazımında `2` olduğundan vektör olarak
  konmadı.

## unique
Sözleşme örneği: 2x + y = 5, x − y = 1; D = 2·(−1) − 1·1 = −3, Dx = 5·(−1) − 1·1 = −6, Dy = 2·1 − 5·1 = −3 →
x = 2, y = 1; `decimals` 2 → 2.00, 1.00.
3 bilinmeyen: x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2 → x = 1, y = 2, z = 3 (1 + 2 + 3 = 6; 2 − 2 + 3 = 3;
1 + 4 − 3 = 2); `decimals` 0, half_even → 1, 2, 3.
Ondalık katsayı: 0.5x + 0.25y = 1, 0.1x − 0.2y = 0.3 → (×4) 2x + y = 4, (×10) x − 2y = 3 → 5x = 11 →
x = 2.2, y = −0.4; `decimals` 3 → 2.200, -0.400.

## none
x + y = 1, x + y = 2 (sözleşme): D = 0, ikinci − birinci 0 = 1 → `none`, rows [].

## infinite
x + y = 1, 2x + 2y = 2 (sözleşme): ikinci = 2 · birinci → `infinite`.
x + y + z = 1, 2x + 2y + 2z = 2, x − y = 0: ilk iki satır orantılı, rank 2 < 3, çelişki yok → `infinite`.

## variables-count
1 değişken: 3x = 1 → 1/3 = 0.3333|33… → `decimals` 4, half_up → 0.3333 (sözleşme). 0x = 0 → `infinite`;
0x = 3 → `none`.
10 değişken x1…x10: i. denklem x1 + … + xi = i² (satırlar karışık sırada: i = 10, 1, 9, 2, 8, 3, 7, 4, 6, 5) →
xi = i² − (i − 1)² = 2i − 1 → 1, 3, 5, 7, 9, 11, 13, 15, 17, 19 (`decimals` 0). 0 ve 11 değişken →
INVALID_INPUT.

## square-system
Kare sistemin sınırı: 1 değişken 1 satır (3x = 1 → 0.3333) ve 10 değişken 10 satır (variables-count bölümü)
geçerli. 2 değişken 3 satır (sözleşme) ve satırsız tablo → INVALID_INPUT.

## decimals-range
`decimals` 8, half_even: 7x = 1 → 1/7 = 0.14285714|2857… → 0.14285714; 3y = 2 → 0.66666666|66… → 0.66666667.
`decimals` 0, half_up: 2x = 5 → 2.5 → 3; 2y = −1 → −0.5 → -1. `decimals` 9, `"2"`, `true` → INVALID_INPUT.

## fraction-digits-max
0.00000001x = 0.00000003 → x = 3; 0.12345678y = 0.12345678 → y = 1; `decimals` 2 → 3.00, 1.00. Hücre
`0.123456789` → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). x = N, y = N.4; `decimals` 0, half_up → N, N (0.4 < 0.5).
0.1x = N → x = 10N (33 basamak) → INVALID_INPUT. x = N.5, `decimals` 0, half_even → N tek → N + 1 = 10^32
(33 basamak) → INVALID_INPUT.

## half-up-tie
3x + y = 1, x + 3y = 2: D = 9 − 1 = 8, Dx = 3 − 2 = 1, Dy = 6 − 1 = 5 → x = 1/8 = 0.125, y = 5/8 = 0.625
(3/8 + 5/8 = 1; 1/8 + 15/8 = 2). `decimals` 2, half_up → 0.13, 0.63.

## half-even-tie
Aynı sistem, half_even → 0.12 (2 çift), 0.62 (2 çift).
`decimals` 0, half_even: 2x = −1 → −0.5 → −0 → `0`; 2y = 5 → 2.5 → 2; 2z = 7 → 3.5 → 4.

## negative-zero
`decimals` 2, half_up: 1000x = −1 → −0.001 → `0.00`; 5y = −0 → 0 → `0.00`; −3z = 0.003 → −0.001 → `0.00`.
`decimals` 0, half_even: 2x = −1 → `0` (half-even-tie vektörü).

## not-a-tie
`decimals` 2, half_even: 100000000x = 12499999 → 0.12499999 → 0.12; 100000000y = 12500001 → 0.12500001 →
0.13; 3z = −2 → −0.666… → -0.67.

## pivot-swap
0x + 0y + z = 3, 0x + y + z = 5, x + y + z = 6 → z = 3, y = 2, x = 1; `decimals` 1 → 1.0, 2.0, 3.0.

## inconsistent-and-dependent
x + y + z = 1, 2x + 2y + 2z = 2, 0x + 0y + 0z = 5: ilk ikisi bağımlı, üçüncüsü 0 = 5 çelişkisi → `none`.

## unused-columns-ignored
Tablo [not, x, c, y, bos]: x + y = 3, x − y = 1 → x = 2, y = 1; `decimals` 0 → 2, 1. `not` (abc, boş) ve
`bos` (1e3, x) denetlenmez.

## variable-order
Sözleşme örneği, `variables` [y, x] → satırlar [y, 1.00], [x, 2.00].

## decimal-forms
`02.0`x + `-0`y = `05.00` → 2x = 5 → x = 2.5; `0.0`x + `1.000`y = `-0.50` → y = −0.5; `decimals` 1 → 2.5,
-0.5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
LS = lambda tablo, degiskenler, ondalik, kural, sabit="c": {  # noqa: E731
    "table": tablo, "variables": degiskenler, "constant_column": sabit, "decimals": ondalik, "rounding": kural}
SONUC = lambda durum, satirlar=(): {  # noqa: E731
    "status": durum, "table": {"columns": ["variable", "value"], "rows": list(satirlar)}}
XY = ["x", "y"]
XYC = ["x", "y", "c"]
XYZ = ["x", "y", "z"]
XYZC = ["x", "y", "z", "c"]
X = ["x"]
XC = ["x", "c"]
N = "9" * 32
ORNEK = T(XYC, [["2", "1", "5"], ["1", "-1", "1"]])
YARI = T(XYC, [["3", "1", "1"], ["1", "3", "2"]])
ON = ["x%d" % i for i in range(1, 11)]
ON_SATIR = [["1" if j <= i else "0" for j in range(1, 11)] + [str(i * i)] for i in (10, 1, 9, 2, 8, 3, 7, 4, 6, 5)]
ONBIR = ["x%d" % i for i in range(1, 12)]
ONBIR_SATIR = [["1" if j == i else "0" for j in range(1, 12)] + ["1"] for i in range(1, 12)]
VEKTORLER = [
    {"id": "ornek-unique", "case": "typical", "covers": ["unique"], "oracle": "unique",
     "input": LS(ORNEK, XY, 2, "half_up"), "expected": SONUC("unique", [["x", "2.00"], ["y", "1.00"]])},
    {"id": "unique-three", "case": "typical", "covers": ["unique"], "oracle": "unique",
     "input": LS(T(XYZC, [["1", "1", "1", "6"], ["2", "-1", "1", "3"], ["1", "2", "-1", "2"]]), XYZ, 0, "half_even"),
     "expected": SONUC("unique", [["x", "1"], ["y", "2"], ["z", "3"]])},
    {"id": "unique-decimal-coefficients", "case": "typical", "covers": ["decimal-forms", "unique"],
     "oracle": "unique",
     "input": LS(T(XYC, [["0.5", "0.25", "1"], ["0.1", "-0.2", "0.3"]]), XY, 3, "half_up"),
     "expected": SONUC("unique", [["x", "2.200"], ["y", "-0.400"]])},
    {"id": "none-contract", "case": "typical", "covers": ["none"], "oracle": "none",
     "input": LS(T(XYC, [["1", "1", "1"], ["1", "1", "2"]]), XY, 2, "half_up"), "expected": SONUC("none")},
    {"id": "infinite-contract", "case": "typical", "covers": ["infinite"], "oracle": "infinite",
     "input": LS(T(XYC, [["1", "1", "1"], ["2", "2", "2"]]), XY, 2, "half_up"), "expected": SONUC("infinite")},
    {"id": "infinite-three", "case": "typical", "covers": ["infinite"], "oracle": "infinite",
     "input": LS(T(XYZC, [["1", "1", "1", "1"], ["2", "2", "2", "2"], ["1", "-1", "0", "0"]]), XYZ, 2, "half_even"),
     "expected": SONUC("infinite")},
    # sınırlar
    {"id": "variables-one", "case": "boundary",
     "covers": ["not-a-tie", "square-system", "unique", "variables-count"],
     "oracle": "variables-count",
     "input": LS(T(XC, [["3", "1"]]), X, 4, "half_up"), "expected": SONUC("unique", [["x", "0.3333"]])},
    {"id": "variables-one-infinite", "case": "boundary", "covers": ["infinite", "variables-count"],
     "oracle": "variables-count",
     "input": LS(T(XC, [["0", "0"]]), X, 2, "half_up"), "expected": SONUC("infinite")},
    {"id": "variables-one-none", "case": "boundary", "covers": ["none", "variables-count"],
     "oracle": "variables-count",
     "input": LS(T(XC, [["0", "3"]]), X, 2, "half_up"), "expected": SONUC("none")},
    {"id": "variables-ten", "case": "boundary", "covers": ["square-system", "variable-order", "variables-count"],
     "oracle": "variables-count",
     "input": LS(T(ON + ["c"], ON_SATIR), ON, 0, "half_up"),
     "expected": SONUC("unique", [["x%d" % i, str(2 * i - 1)] for i in range(1, 11)])},
    {"id": "variables-eleven", "case": "invalid", "covers": ["variables-count"], "oracle": "sozlesme",
     "input": LS(T(ONBIR + ["c"], ONBIR_SATIR), ONBIR, 0, "half_up")},
    {"id": "variables-empty", "case": "invalid", "covers": ["variables-count"], "oracle": "sozlesme",
     "input": LS(ORNEK, [], 2, "half_up")},
    {"id": "rows-more-than-variables", "case": "invalid", "covers": ["square-system"], "oracle": "sozlesme",
     "input": LS(T(XYC, [["2", "1", "5"], ["1", "-1", "1"], ["1", "1", "3"]]), XY, 2, "half_up")},
    {"id": "no-rows", "case": "invalid", "covers": ["square-system"], "oracle": "sozlesme",
     "input": LS(T(XC, []), X, 2, "half_up")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "not-a-tie"],
     "oracle": "decimals-range",
     "input": LS(T(XYC, [["7", "0", "1"], ["0", "3", "2"]]), XY, 8, "half_even"),
     "expected": SONUC("unique", [["x", "0.14285714"], ["y", "0.66666667"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": LS(T(XYC, [["2", "0", "5"], ["0", "2", "-1"]]), XY, 0, "half_up"),
     "expected": SONUC("unique", [["x", "3"], ["y", "-1"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": LS(ORNEK, XY, 9, "half_up")},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": LS(ORNEK, XY, "2", "half_up")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": LS(ORNEK, XY, True, "half_up")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": LS(T(XYC, [["0.00000001", "0", "0.00000003"], ["0", "0.12345678", "0.12345678"]]), XY, 2, "half_up"),
     "expected": SONUC("unique", [["x", "3.00"], ["y", "1.00"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": LS(T(XC, [["0.123456789", "1"]]), X, 2, "half_up")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": LS(T(XYC, [["1", "0", N], ["0", "1", N + ".4"]]), XY, 0, "half_up"),
     "expected": SONUC("unique", [["x", N], ["y", N]])},
    {"id": "integer-digits-over-division", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": LS(T(XC, [["0.1", N]]), X, 0, "half_up")},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["half-even-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": LS(T(XC, [["1", N + ".5"]]), X, 0, "half_even")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "unique"], "oracle": "half-up-tie",
     "input": LS(YARI, XY, 2, "half_up"), "expected": SONUC("unique", [["x", "0.13"], ["y", "0.63"]])},
    {"id": "half-even-tie", "case": "edge", "covers": ["half-even-tie", "unique"], "oracle": "half-even-tie",
     "input": LS(YARI, XY, 2, "half_even"), "expected": SONUC("unique", [["x", "0.12"], ["y", "0.62"]])},
    {"id": "half-even-tie-integer", "case": "edge", "covers": ["decimals-range", "half-even-tie", "negative-zero"],
     "oracle": "half-even-tie",
     "input": LS(T(XYZC, [["2", "0", "0", "-1"], ["0", "2", "0", "5"], ["0", "0", "2", "7"]]), XYZ, 0, "half_even"),
     "expected": SONUC("unique", [["x", "0"], ["y", "2"], ["z", "4"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": LS(T(XYZC, [["1000", "0", "0", "-1"], ["0", "5", "0", "-0"], ["0", "0", "-3", "0.003"]]), XYZ, 2,
                 "half_up"),
     "expected": SONUC("unique", [["x", "0.00"], ["y", "0.00"], ["z", "0.00"]])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": LS(T(XYZC, [["100000000", "0", "0", "12499999"], ["0", "100000000", "0", "12500001"],
                          ["0", "0", "3", "-2"]]), XYZ, 2, "half_even"),
     "expected": SONUC("unique", [["x", "0.12"], ["y", "0.13"], ["z", "-0.67"]])},
    {"id": "pivot-swap", "case": "edge", "covers": ["pivot-swap"], "oracle": "pivot-swap",
     "input": LS(T(XYZC, [["0", "0", "1", "3"], ["0", "1", "1", "5"], ["1", "1", "1", "6"]]), XYZ, 1, "half_up"),
     "expected": SONUC("unique", [["x", "1.0"], ["y", "2.0"], ["z", "3.0"]])},
    {"id": "inconsistent-and-dependent", "case": "edge", "covers": ["inconsistent-and-dependent", "none"],
     "oracle": "inconsistent-and-dependent",
     "input": LS(T(XYZC, [["1", "1", "1", "1"], ["2", "2", "2", "2"], ["0", "0", "0", "5"]]), XYZ, 2, "half_up"),
     "expected": SONUC("none")},
    {"id": "unused-columns-ignored", "case": "edge", "covers": ["unused-columns-ignored"],
     "oracle": "unused-columns-ignored",
     "input": LS(T(["not", "x", "c", "y", "bos"], [["abc", "1", "3", "1", "1e3"], ["", "1", "1", "-1", "x"]]), XY,
                 0, "half_up"),
     "expected": SONUC("unique", [["x", "2"], ["y", "1"]])},
    {"id": "variable-order", "case": "edge", "covers": ["variable-order"], "oracle": "variable-order",
     "input": LS(ORNEK, ["y", "x"], 2, "half_up"), "expected": SONUC("unique", [["y", "1.00"], ["x", "2.00"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": LS(T(XYC, [["02.0", "-0", "05.00"], ["0.0", "1.000", "-0.50"]]), XY, 1, "half_up"),
     "expected": SONUC("unique", [["x", "2.5"], ["y", "-0.5"]])},
    # önkoşullar ve şema
    {"id": "cell-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": LS(T(XYC, [["2", "1", "5"], ["a", "-1", "1"]]), XY, 2, "half_up")},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": LS(T(XYC, [["2", "1", ""], ["1", "-1", "1"]]), XY, 2, "half_up")},
    {"id": "constant-in-variables", "case": "invalid", "oracle": "sozlesme",
     "input": LS(ORNEK, XY, 2, "half_up", "x")},
    {"id": "variable-not-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": LS(ORNEK, ["x", "z"], 2, "half_up")},
    {"id": "constant-not-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": LS(ORNEK, XY, 2, "half_up", "d")},
    {"id": "variables-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": LS(T(XYC, [["1", "1", "1"], ["1", "-1", "0"]]), ["x", "x"], 2, "half_up")},
    {"id": "bad-rounding", "case": "invalid", "oracle": "sozlesme", "input": LS(ORNEK, XY, 2, "half_down")},
    {"id": "missing-rounding", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": ORNEK, "variables": XY, "constant_column": "c", "decimals": 2}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**LS(ORNEK, XY, 2, "half_up"), "method": "gauss"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": LS(T(XYC, [["2", "1", "5"], ["1", "-1"]]), XY, 2, "half_up")},
]
