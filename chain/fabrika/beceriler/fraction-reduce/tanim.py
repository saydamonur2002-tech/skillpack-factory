from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "fraction-reduce"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Reduce the p/q fraction in a named column of the shared table to lowest terms, with a positive "
            "denominator and the sign on the numerator, and append it as a new column.")
GOVDE = (
    "Her satırda `fraction_column` hücresindeki `p/q` kesrini en sade biçimine indirip `result_column` adıyla "
    "tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `fraction_column`, `result_column`; üçü de zorunlu, başka alan yok. `result_column` tabloda "
    "bulunmamalıdır.\n\n"
    "Hücre deseni `^-?[0-9]{1,32}/-?[0-9]{1,32}$` (boşluk yok, `+` yok, nokta yok). Payda sıfırsa (`0`, `-0`, "
    "`000`) girdi geçersizdir. `-0/5` ve öncü sıfırlı yazımlar (`007/014`) geçerlidir.\n\n"
    "Sonuç her zaman `p/q` biçimindedir: q > 0, ebob(|p|, q) = 1, işaret yalnız payda yazılır, öncü sıfır yazılmaz. "
    "Payda negatifse iki işaret birleştirilir (`3/-6` → `-1/2`, `-3/-6` → `1/2`). Sıfır `0/1` yazılır "
    "(`-0/5` → `0/1`). Payda 1 olsa da `/1` yazılır (`6/3` → `2/1`).\n\n"
    "Satırsız tablo: adlar doğrulanır, yeni sütun adı eklenir. Sütun adları harf duyarlı, kırpmasız birebir "
    "karşılaştırılır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "fraction_column", "result_column"],
    "description": "Tablo, kesir sütununun adı ve eklenecek sade kesir sütununun adı.",
    "properties": {"table": TABLO, "fraction_column": SUTUN_ADI, "result_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["irreducible", "negative", "reducible"]
SINIRLAR = ["digits-max", "no-rows", "zero-denominator"]
UCLAR = ["double-negative", "integer-result", "leading-zeros", "names-exact", "negative-zero",
         "unused-columns-untouched", "zero-numerator"]
KAPSAM = {
    "irreducible": "Zaten sade kesirler aynen yazılır (`22/7`, `35/64`, `-5/7`).",
    "negative": "Payda ya da paydada tek eksi: sonuçta işaret payda (`3/-6` → `-1/2`, `14/-49` → `-2/7`).",
    "reducible": "Ortak böleni olan pozitif kesirler EBOB'a bölünür (`6/8` → `3/4`, `1071/462` → `51/22`).",
    "digits-max": "Pay ve payda 32 basamakta geçerli (işaretli ve öncü sıfırlı yazım da); 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; ad kuralları yine denetlenir.",
    "zero-denominator": "Payda `0`, `-0`, `000` INVALID_INPUT; hemen yanı payda `1` ve `-1` geçerli.",
    "double-negative": "İki eksi birleşir, sonuç pozitif (`-3/-6` → `1/2`, `-1/-1` → `1/1`).",
    "integer-result": "Tam sayıya inen kesirde `/1` yazılır (`6/3` → `2/1`, `12/-4` → `-3/1`).",
    "leading-zeros": "Öncü sıfırlı pay ve payda değeriyle sadeleşir; sonuç öncü sıfırsız (`007/014` → `1/2`).",
    "negative-zero": "`-0/5`, `-0/-5`, `-000/7` → `0/1` (işaretsiz).",
    "zero-numerator": "Pay sıfırsa paydadan bağımsız olarak `0/1` (`0/9`, `0/-3`, `000/5`).",
    "unused-columns-untouched": "Kullanılmayan sütunlardaki `abc`, `1/0`, boş hücreler denetlenmez, aynen kalır.",
    "names-exact": "Ad harf duyarlı ve kırpmasız: `K` ≠ `k`; tabloda olmayan `k ` yeni sütun adı olarak geçerli.",
}
ORNEK_GECERLI = "ornek-contract"
ORNEK_GECERSIZ = "zero-denominator"
OGRETI = ("Pay ve paydanın mutlak değerlerinin EBOB'u Öklid algoritmasıyla bulunur, ikisi de ona bölünür. İşaret "
          "paydadan paya taşınır: iki eksi artı olur, tek eksi payda yazılır. Sıfır kesir her zaman `0/1`, tam sayıya "
          "inen kesir `n/1` yazılır. Payda sıfırsa, tek bir satırda bile olsa, bütün girdi geçersizdir.")
KAYNAK = ("Kesrin en sade biçimi: pay ve paydanın Öklid algoritmasıyla bulunan en büyük ortak bölene bölünmesi "
          "(Öklid, Elemanlar VII.2). Beklenen değerler beceri koşusundan önce elle, Öklid bölme adımları ve asal "
          "çarpanlarla hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: g = ebob(|p|, |q|) Öklid adımlarıyla; |p|/g ve |q|/g; işaret, p ile q'nun işaretleri farklıysa ve
pay sıfır değilse eksi. Sıfır pay `0/1`. Sonuç öncü sıfırsız. N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- Hücre deseni yalnız `fraction_column` hücrelerine uygulanır; kullanılmayan sütunlar denetlenmez.
- 32 basamak sınırı her iki taraftaki rakam sayısına (işaret hariç, öncü sıfırlar dahil) uygulanır: 33 sıfır
  payda da desene uymaz.
- Desen ECMA-262 anlamıyla eşlenir: sondaki satır sonu (`1/2` + LF) geçersizdir. `[0-9]` yalnız ASCII
  rakamlarıdır: Arap-Hint rakamları geçersizdir.

## reducible
Sözleşme örneği: 6/8 → ebob 2 → 3/4. 12/36 → ebob 12 → 1/3. 17/1 → 17/1. 0/9 → 0/1. -10/4 → ebob 2 → -5/2.
3/-6 → ebob 3, payda eksi → -1/2.
100/75: 100 = 75 + 25, 75 = 3·25 → 25 → 4/3. 1071/462: 1071 = 2·462 + 147, 462 = 3·147 + 21, 147 = 7·21 → 21;
1071/21 = 51, 462/21 = 22 → 51/22. 270/192: ebob 6 → 45/32. 36/48: ebob 12 → 3/4.

## negative
-10/4 → -5/2. 3/-6 → -1/2. -1071/462 → -51/22. 14/-49 → ebob 7 → -2/7. -9/12 → ebob 3 → -3/4. -15/25 → -3/5.

## irreducible
3/4, 35/64 (5·7 ve 2^6), 22/7, 1/99, -5/7 aynen; 17/1 → 17/1.

## digits-max
N/N → 1/1. N/3 → N'nin rakam toplamı 288, 3'e bölünür → 33…3 (32 üç)/1. N/(N − 1): ardışık sayılar aralarında
asal → aynen N/99…98. 31 sıfır ve `6` / 31 sıfır ve `8` → 3/4. -N/-3 → 33…3/1. 10^31/(2·10^31) → 1/2.
Hemen dışı: 33 basamaklı pay (`1` ve 32 sıfır)/1 → INVALID_INPUT;
1/(32 sıfır ve `1`, 33 basamak) → INVALID_INPUT; `-` ve 33 dokuz / 7 → INVALID_INPUT.

## no-rows
columns [k], rows [] → columns [k, s], rows []. Satırsızken tabloda olan `result_column` ya da bilinmeyen
`fraction_column` → INVALID_INPUT.

## zero-denominator
1/0, 0/0, 5/-0, 3/000 (ikinci satırda, ilk satır geçerli) → INVALID_INPUT.
Hemen yanı: 7/1 → 7/1; 7/-1 → -7/1; 0/-1 → 0/1; 1/-1 → -1/1.

## double-negative
-3/-6 → 1/2. -8/-12 → ebob 4 → 2/3. -1/-1 → 1/1. -7/-3 → 7/3.

## integer-result
6/3 → 2/1. -12/4 → -3/1. 12/-4 → -3/1. 5/5 → 1/1. 0/7 → 0/1.

## zero-numerator
0/9 → 0/1. 0/1 → 0/1. 000/5 → 0/1. 0/-3 → 0/1.

## negative-zero
-0/5 → 0/1. -0/-5 → 0/1. -000/7 → 0/1. -0/1 → 0/1.

## leading-zeros
007/014 → 7/14 → 1/2. 0100/0010 → 100/10 → 10/1. 000012/18 → 2/3. -006/008 → -3/4. 05/-0015 → -1/3.
Girdi hücreleri olduğu gibi kalır.

## unused-columns-untouched
Tablo [ad, k, not]: ad (`abc`, boş), not (`1/0`, `x`) aynen. 6/8 → 3/4; -9/12 → -3/4.

## names-exact
Tablo [K, k]; `fraction_column` `k`, `result_column` `k ` (sonda boşluk; tabloda yok). k = 36/48 → 3/4; K = `1/0`
kullanılmadığı için denetlenmez. `fraction_column` `k ` → tabloda yok → INVALID_INPUT. `result_column` `K` →
tabloda var → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
R = lambda tablo, kesir="k", sonuc="s": {"table": tablo, "fraction_column": kesir, "result_column": sonuc}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
K = ["k"]
KS = ["k", "s"]
TEK = lambda degerler: [[d] for d in degerler]  # noqa: E731
EK = lambda degerler, sonuclar: [[d, s] for d, s in zip(degerler, sonuclar)]  # noqa: E731
N = "9" * 32
GECERLI = T(K, [["6/8"]])
ORNEK = ["6/8", "-10/4", "3/-6", "0/9", "17/1", "12/36"]
SADE = ["100/75", "1071/462", "270/192", "36/48"]
EKSI = ["-10/4", "3/-6", "-1071/462", "14/-49", "-9/12", "-15/25"]
ZATEN = ["3/4", "35/64", "22/7", "1/99", "-5/7", "17/1"]
BASAMAK = [N + "/" + N, N + "/3", N + "/" + "9" * 31 + "8", "0" * 31 + "6/" + "0" * 31 + "8", "-" + N + "/-3",
           "1" + "0" * 31 + "/2" + "0" * 31]
YAN = ["7/1", "7/-1", "0/-1", "1/-1"]
CIFT = ["-3/-6", "-8/-12", "-1/-1", "-7/-3"]
TAM = ["6/3", "-12/4", "12/-4", "5/5", "0/7"]
SIFIRP = ["0/9", "0/1", "000/5", "0/-3"]
EKSISIFIR = ["-0/5", "-0/-5", "-000/7", "-0/1"]
ONCU = ["007/014", "0100/0010", "000012/18", "-006/008", "05/-0015"]
GECERSIZ_HUCRE = lambda hucre: R(T(K, [["6/8"], [hucre]]))  # noqa: E731
VEKTORLER = [
    {"id": "ornek-contract", "case": "typical",
     "covers": ["integer-result", "negative", "reducible", "zero-numerator"], "oracle": "reducible",
     "input": R(T(K, TEK(ORNEK)), sonuc="sade"),
     "expected": SONUC(["k", "sade"], EK(ORNEK, ["3/4", "-5/2", "-1/2", "0/1", "17/1", "1/3"]))},
    {"id": "reducible", "case": "typical", "covers": ["reducible"], "oracle": "reducible", "input": R(T(K, TEK(SADE))),
     "expected": SONUC(KS, EK(SADE, ["4/3", "51/22", "45/32", "3/4"]))},
    {"id": "negative", "case": "typical", "covers": ["negative"], "oracle": "negative", "input": R(T(K, TEK(EKSI))),
     "expected": SONUC(KS, EK(EKSI, ["-5/2", "-1/2", "-51/22", "-2/7", "-3/4", "-3/5"]))},
    {"id": "irreducible", "case": "typical", "covers": ["integer-result", "irreducible", "negative"],
     "oracle": "irreducible", "input": R(T(K, TEK(ZATEN))),
     "expected": SONUC(KS, EK(ZATEN, ["3/4", "35/64", "22/7", "1/99", "-5/7", "17/1"]))},
    # sınırlar
    {"id": "digits-max", "case": "boundary", "covers": ["digits-max", "double-negative", "leading-zeros"],
     "oracle": "digits-max", "input": R(T(K, TEK(BASAMAK))),
     "expected": SONUC(KS, EK(BASAMAK, ["1/1", "3" * 32 + "/1", N + "/" + "9" * 31 + "8", "3/4", "3" * 32 + "/1",
                                        "1/2"]))},
    {"id": "numerator-digits-over", "case": "invalid", "covers": ["digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("1" + "0" * 32 + "/1")},
    {"id": "denominator-digits-over", "case": "invalid", "covers": ["digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("1/" + "0" * 32 + "1")},
    {"id": "negative-digits-over", "case": "invalid", "covers": ["digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("-" + "9" * 33 + "/7")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": R(T(K, [])),
     "expected": SONUC(KS, [])},
    {"id": "no-rows-result-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": R(T(K, []), sonuc="k")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": R(T(K, []), kesir="x")},
    {"id": "denominator-one", "case": "boundary", "covers": ["integer-result", "zero-denominator", "zero-numerator"],
     "oracle": "zero-denominator", "input": R(T(K, TEK(YAN))),
     "expected": SONUC(KS, EK(YAN, ["7/1", "-7/1", "0/1", "-1/1"]))},
    {"id": "zero-denominator", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": R(T(K, TEK(["1/0"])))},
    {"id": "zero-over-zero", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("0/0")},
    {"id": "zero-denominator-negative", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("5/-0")},
    {"id": "zero-denominator-padded", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("3/000")},
    # uçlar
    {"id": "double-negative", "case": "edge", "covers": ["double-negative"], "oracle": "double-negative",
     "input": R(T(K, TEK(CIFT))), "expected": SONUC(KS, EK(CIFT, ["1/2", "2/3", "1/1", "7/3"]))},
    {"id": "integer-result", "case": "edge", "covers": ["integer-result", "zero-numerator"], "oracle": "integer-result",
     "input": R(T(K, TEK(TAM))), "expected": SONUC(KS, EK(TAM, ["2/1", "-3/1", "-3/1", "1/1", "0/1"]))},
    {"id": "zero-numerator", "case": "edge", "covers": ["zero-numerator"], "oracle": "zero-numerator",
     "input": R(T(K, TEK(SIFIRP))), "expected": SONUC(KS, EK(SIFIRP, ["0/1", "0/1", "0/1", "0/1"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": R(T(K, TEK(EKSISIFIR))), "expected": SONUC(KS, EK(EKSISIFIR, ["0/1", "0/1", "0/1", "0/1"]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": R(T(K, TEK(ONCU))), "expected": SONUC(KS, EK(ONCU, ["1/2", "10/1", "2/3", "-3/4", "-1/3"]))},
    {"id": "unused-columns-untouched", "case": "edge", "covers": ["unused-columns-untouched"],
     "oracle": "unused-columns-untouched",
     "input": R(T(["ad", "k", "not"], [["abc", "6/8", "1/0"], ["", "-9/12", "x"]])),
     "expected": SONUC(["ad", "k", "not", "s"], [["abc", "6/8", "1/0", "3/4"], ["", "-9/12", "x", "-3/4"]])},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": R(T(["K", "k"], [["1/0", "36/48"]]), kesir="k", sonuc="k "),
     "expected": SONUC(["K", "k", "k "], [["1/0", "36/48", "3/4"]])},
    {"id": "name-not-trimmed", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": R(T(["K", "k"], [["1/2", "36/48"]]), kesir="k ")},
    {"id": "result-case-exists", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": R(T(["K", "k"], [["1/2", "36/48"]]), sonuc="K")},
    # önkoşullar ve şema
    {"id": "cell-decimal", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1.5/2")},
    {"id": "cell-space", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1 /2")},
    {"id": "cell-integer-only", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("3")},
    {"id": "cell-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("+1/2")},
    {"id": "cell-plus-denominator", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1/+2")},
    {"id": "cell-double-minus", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("--1/2")},
    {"id": "cell-two-slashes", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1/2/3")},
    {"id": "cell-missing-denominator", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1/")},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("")},
    {"id": "cell-trailing-newline", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1/2\n")},
    {"id": "cell-non-ascii-digits", "case": "invalid", "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("\u0661/\u0662")},
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme", "input": R(T(K, [[3]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": R(T(["k", "x"], [["6/8", "a"], ["1/2"]]))},
    {"id": "missing-result-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GECERLI, "fraction_column": "k"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**R(GECERLI), "decimals": 2}},
    {"id": "empty-result-name", "case": "invalid", "oracle": "sozlesme", "input": R(GECERLI, sonuc="")},
]
