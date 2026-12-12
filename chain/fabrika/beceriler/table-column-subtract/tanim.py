from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-column-subtract"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Subtract another column or a constant from a decimal column, exactly and without rounding, and append "
            "the difference as a new column of the shared table. Use it for net weights, deltas and offsets.")
GOVDE = (
    "Her satırda `minuend_column` değerinden `subtrahend` değerini çıkarır (`subtrahend.column` aynı satırdaki bir "
    "sütun ya da `subtrahend.constant` sabit ondalık; nesnede tam olarak bir alan) ve sonucu `result_column` adıyla "
    "tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır ve çıkışta `-0` "
    "yazılmaz). Sonuç = eksilen − çıkan, kesin hesaplanır; yuvarlama yoktur. `subtrahend.column` `minuend_column` "
    "ile aynı sütun olabilir.\n\n"
    "Yazım: sonuç, o satırdaki iki işlenenin yazılı kesir basamağı sayısının büyüğü kadar kesir basamağıyla yazılır "
    "(`5.50` − `1` → `4.50`; `3` − `1.0` → `2.0`; `2` − `5` → `-3`). Negatif sıfır yazılmaz (`1.0` − `1.00` → "
    "`0.00`, `-0` − `0` → `0`).\n\n"
    "Önkoşullar: sonuç 32 tam basamağı aşarsa girdi geçersizdir. `subtrahend.constant` satır olmasa da desene "
    "uymalıdır. Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `result_column` tabloda yoktur. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
CIKAN = {
    "description": "Çıkan: tam olarak bir alan, column ya da constant.",
    "oneOf": [
        {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
        {"type": "object", "additionalProperties": False, "required": ["constant"],
         "properties": {"constant": {"type": "string", "pattern": ONDALIK}}},
    ],
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "minuend_column", "subtrahend", "result_column"],
    "description": "Tablo, eksilen sütunu, çıkan (sütun ya da sabit) ve yeni sütunun adı.",
    "properties": {"table": TABLO, "minuend_column": SUTUN_ADI, "subtrahend": CIKAN, "result_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-subtrahend", "constant-subtrahend"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "no-rows"]
UCLAR = ["leading-zeros", "negative-values", "negative-zero", "result-scale", "same-column"]
KAPSAM = {
    "column-subtrahend": "Çıkan aynı satırdaki sütun (net = brüt − dara); satır başına kesir basamağı.",
    "constant-subtrahend": "Çıkan bütün satırlar için aynı sabit (`4.5`); sabitin yazılı kesir basamağı sayılır.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve sabit geçerli; 9 kesir basamağı hücrede ya da sabitte "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı işlenen ve sonuç (kesirli `-N.5` dahil) geçerli; 33 tam basamaklı "
                          "sonuç (`10^32`, `-10^32`, kesirden taşma) ve 33 basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; sabit yine desene uymalı, sütunlar yine var olmalı.",
    "result-scale": "Kesir basamağı iki işlenenin yazılı basamağının büyüğü; sondaki sıfırlar korunur (`1.10` − "
                    "`0.1` → `1.00`, `7` − `0.000` → `7.000`).",
    "negative-zero": "Sıfır sonuç hiçbir zaman `-` ile yazılmaz: `1.0` − `1.00` → `0.00`, `-0` − `0` → `0`, "
                     "`-0.5` − `-0.5` → `0.0`.",
    "negative-values": "Eksi işlenenler: `-2` − `-5` → `3`, `1` − `-1.25` → `2.25`, `-0.5` − `-0.25` → `-0.25`.",
    "same-column": "`subtrahend.column` eksilenle aynı sütun: her satır sıfır, hücrenin kesir basamağıyla.",
    "leading-zeros": "Baştaki sıfırlar desene uyar ve değeri değiştirmez (`05.50` − `1` → `4.50`, `0100` − `001` → "
                     "`99`); hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "column-subtrahend"
ORNEK_GECERSIZ = "minuend-not-decimal"
OGRETI = ("Fark kesin hesaplanır ve yuvarlanmaz; yazımda kesir basamağı, o satırdaki iki işlenenin yazıldığı "
          "basamak sayılarının büyüğüdür. Sıfır sonuç eksi işaretsiz yazılır. 32 tam basamağı aşan bir sonuç ya da "
          "kurala uymayan tek bir hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Ondalık çıkarma ve ölçek kuralı: toplama/çıkarmada sonucun üssü işlenen üslerinin küçüğüdür (General "
          "Decimal Arithmetic Specification, add/subtract; Python `decimal` aynı kuralı izler). Beklenen farklar "
          "beceri koşusundan önce elle, basamak hizalanarak hesaplandı; yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: iki işlenen kesir basamakları hizalanıp çıkarıldı; sonuç, satırdaki iki işlenenin yazılı kesir
basamağı sayısının büyüğü kadar basamakla yazıldı. Sonuç ortak tablo sonucu `{"table": {...}}` biçimindedir; yeni
sütun en sona eklenir, diğer hücreler değişmez. Eksilen ya da çıkan dışında kalan sütunlara bu vektörlerde yalnız
desene uyan değerler (ör. `kod` sütununda `101`) konuldu; bkz. sessiz noktalar.

N = 99999999999999999999999999999999 (32 dokuz).

## column-subtrahend
net = brut − dara. 12.50 − 0.75 = 11.75 (2 basamak). 8 − 0.5 = 7.5 (1). 3 − 1.0 = 2.0 (1). 2 − 5 = -3 (0).
5.50 − 1 = 4.50 (2).

## constant-subtrahend
Sabit 4.5 (1 basamak). 10 − 4.5 = 5.5; 4.5 − 4.5 = 0.0; 3.25 − 4.5 = -1.25 (2 basamak); -2 − 4.5 = -6.5;
100.125 − 4.5 = 95.625 (3 basamak).

## fraction-digits-max
Sütun: 0.00000001 − 0.00000002 = -0.00000001; 1 − 0.12345678 = 0.87654322; 0.99999999 − 0.9 = 0.09999999.
Sabit 0.00000001: 1 → 0.99999999; 0 → -0.00000001; -0.00000001 → -0.00000002.
Hemen dışı: hücre `1.000000001` ve sabit `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N − 0 = N; -N − 0 = -N; 0 − (-N) = N; -N − 0.5 = -N.5 (tam kısmı 32 basamak, geçerli) →
-99999999999999999999999999999999.5; N.5 − (-0.4) = N.9.
Hemen dışı: N − (-1) = 10^32 (33 basamak) → INVALID_INPUT; -N − 1 = -10^32 → INVALID_INPUT; N.5 − (-0.5) =
10^32 (kesirden taşma) → INVALID_INPUT; 33 basamaklı hücre `1` + 32 sıfır desene uymaz → INVALID_INPUT.

## no-rows
columns [a, b], rows []; çıkan sütun b ya da sabit 2.5 → columns [a, b, r], rows []. Satırsızken sabit `1,5`,
bilinmeyen çıkan sütunu `c` → INVALID_INPUT.

## result-scale
1.10 − 0.1 = 1.00 (2); 0.5 − 0.25 = 0.25 (2); 7 − 0.000 = 7.000 (3); 2.5 − 2.5 = 0.0 (1); 10 − 3 = 7 (0);
1.00000000 − 1 = 0.00000000 (8).

## negative-zero
1.0 − 1.00 = 0 → 0.00; -0 − 0 → 0; -0.0 − 0 → 0.0; 0 − -0.00 → 0.00; -0.5 − -0.5 → 0.0; -0 − -0 → 0.

## negative-values
-2.5 − 1 = -3.5; -2 − (-5) = 3; 1 − (-1.25) = 2.25; -0.5 − (-0.25) = -0.25; 0 − 3 = -3.

## same-column
minuend ve subtrahend.column ikisi de `a`: 4.50 → 0.00; -7 → 0; 0.1 → 0.0; -0.000 → 0.000.

## leading-zeros
05.50 − 1 = 4.50 (05.50'nin 2 kesir basamağı); 0100 − 001 = 99; -007.0 − 3 = -10.0; 00.000 − 0 = 0.000.

## Sessiz noktalar (vektör yazılmadı)
- Eksilen ve çıkan dışındaki sütunların hücreleri denetlenir mi.
- Desenin hangi düzenli ifade lehçesiyle uygulandığı (ör. sondaki satır sonu `1\\n`).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C = lambda tablo, eksilen, cikan, sonuc="r": {  # noqa: E731
    "table": tablo, "minuend_column": eksilen, "subtrahend": cikan, "result_column": sonuc}
SUT = lambda ad="b": {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
AB = ["a", "b"]
ABR = ["a", "b", "r"]


def IKI(satirlar, sonuclar):
    """a − b vektörü ve beklenen sonucu."""
    return C(T(AB, satirlar), "a", SUT()), SONUC(ABR, EK(satirlar, sonuclar))


def GECERSIZ(satirlar, cikan=None):
    return C(T(AB, satirlar), "a", SUT() if cikan is None else cikan)


BRUT = [["101", "12.50", "0.75"], ["102", "8", "0.5"], ["103", "3", "1.0"], ["104", "2", "5"],
        ["105", "5.50", "1"]]
SICAKLIK = [["201", "10"], ["202", "4.5"], ["203", "3.25"], ["204", "-2"], ["205", "100.125"]]
KESIR = [["0.00000001", "0.00000002"], ["1", "0.12345678"], ["0.99999999", "0.9"]]
TAM = [[N, "0"], ["-" + N, "0"], ["0", "-" + N], ["-" + N, "0.5"], [N + ".5", "-0.4"]]
OLCEK = [["1.10", "0.1"], ["0.5", "0.25"], ["7", "0.000"], ["2.5", "2.5"], ["10", "3"], ["1.00000000", "1"]]
SIFIR = [["1.0", "1.00"], ["-0", "0"], ["-0.0", "0"], ["0", "-0.00"], ["-0.5", "-0.5"], ["-0", "-0"]]
EKSI = [["-2.5", "1"], ["-2", "-5"], ["1", "-1.25"], ["-0.5", "-0.25"], ["0", "3"]]
AYNI = [["1", "4.50"], ["2", "-7"], ["3", "0.1"], ["4", "-0.000"]]
SIFIRLI = [["05.50", "1"], ["0100", "001"], ["-007.0", "3"], ["00.000", "0"]]


def V(kimlik, durum, kapsam, kehanet, ikili):
    girdi, beklenen = ikili
    return {"id": kimlik, "case": durum, "covers": kapsam, "oracle": kehanet, "input": girdi, "expected": beklenen}


VEKTORLER = [
    {"id": "column-subtrahend", "case": "typical", "covers": ["column-subtrahend"], "oracle": "column-subtrahend",
     "input": C(T(["kod", "brut", "dara"], BRUT), "brut", SUT("dara"), "net"),
     "expected": SONUC(["kod", "brut", "dara", "net"], EK(BRUT, ["11.75", "7.5", "2.0", "-3", "4.50"]))},
    {"id": "constant-subtrahend", "case": "typical", "covers": ["constant-subtrahend"],
     "oracle": "constant-subtrahend",
     "input": C(T(["kod", "olcum"], SICAKLIK), "olcum", SAB("4.5"), "fark"),
     "expected": SONUC(["kod", "olcum", "fark"], EK(SICAKLIK, ["5.5", "0.0", "-1.25", "-6.5", "95.625"]))},
    # sınırlar
    V("fraction-digits-max", "boundary", ["fraction-digits-max"], "fraction-digits-max",
      IKI(KESIR, ["-0.00000001", "0.87654322", "0.09999999"])),
    {"id": "fraction-digits-max-constant", "case": "boundary", "covers": ["constant-subtrahend", "fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": C(T(["a"], [["1"], ["0"], ["-0.00000001"]]), "a", SAB("0.00000001")),
     "expected": SONUC(["a", "r"], [["1", "0.99999999"], ["0", "-0.00000001"], ["-0.00000001", "-0.00000002"]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ([["1", "2"], ["1.000000001", "1"]])},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": GECERSIZ([["1", "2"]], SAB("0.000000001"))},
    V("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max",
      IKI(TAM, [N, "-" + N, N, "-" + N + ".5", N + ".9"])),
    {"id": "integer-digits-over-positive", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ([["1", "1"], [N, "-1"]])},
    {"id": "integer-digits-over-negative", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ([["-" + N, "1"], ["1", "1"]])},
    {"id": "integer-digits-over-fraction-carry", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": GECERSIZ([[N + ".5", "-0.5"]])},
    {"id": "integer-digits-over-cell", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": GECERSIZ([["1" + "0" * 32, "1"]])},
    {"id": "no-rows-column", "case": "boundary", "covers": ["column-subtrahend", "no-rows"], "oracle": "no-rows",
     "input": C(T(AB, []), "a", SUT()), "expected": SONUC(ABR, [])},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["constant-subtrahend", "no-rows"], "oracle": "no-rows",
     "input": C(T(AB, []), "a", SAB("2.5")), "expected": SONUC(ABR, [])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": C(T(AB, []), "a", SAB("1,5"))},
    {"id": "no-rows-unknown-subtrahend", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": C(T(AB, []), "a", SUT("c"))},
    # uçlar
    V("result-scale", "edge", ["result-scale"], "result-scale",
      IKI(OLCEK, ["1.00", "0.25", "7.000", "0.0", "7", "0.00000000"])),
    V("negative-zero", "edge", ["negative-zero"], "negative-zero", IKI(SIFIR, ["0.00", "0", "0.0", "0.00", "0.0", "0"])),
    V("negative-values", "edge", ["negative-values"], "negative-values",
      IKI(EKSI, ["-3.5", "3", "2.25", "-0.25", "-3"])),
    {"id": "same-column", "case": "edge", "covers": ["same-column"], "oracle": "same-column",
     "input": C(T(["kod", "a"], AYNI), "a", SUT("a")),
     "expected": SONUC(["kod", "a", "r"], EK(AYNI, ["0.00", "0", "0.0", "0.000"]))},
    V("leading-zeros", "edge", ["leading-zeros"], "leading-zeros", IKI(SIFIRLI, ["4.50", "99", "-10.0", "0.000"])),
    # önkoşullar ve şema
    {"id": "minuend-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": GECERSIZ([["1", "2"], ["abc", "2"]])},
    {"id": "subtrahend-cell-empty", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["1", "2"], ["1", ""]])},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["1e3", "1"]])},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["1,5", "1"]])},
    {"id": "cell-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["1", "+1"]])},
    {"id": "cell-no-integer-part", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([[".5", "1"]])},
    {"id": "cell-trailing-dot", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["5.", "1"]])},
    {"id": "constant-not-decimal", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["1", "2"]], SAB("abc"))},
    {"id": "constant-number-type", "case": "invalid", "oracle": "sozlesme",
     "input": GECERSIZ([["1", "2"]], {"constant": 2})},
    {"id": "unknown-minuend", "case": "invalid", "oracle": "sozlesme", "input": C(T(AB, [["1", "2"]]), "c", SUT())},
    {"id": "unknown-subtrahend", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(AB, [["1", "2"]]), "a", SUT("c"))},
    {"id": "result-exists", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(AB, [["1", "2"]]), "a", SUT(), "b")},
    {"id": "subtrahend-both", "case": "invalid", "oracle": "sozlesme",
     "input": GECERSIZ([["1", "2"]], {"column": "b", "constant": "2"})},
    {"id": "subtrahend-empty", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["1", "2"]], {})},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ([["1", "2"], ["3"]])},
    {"id": "missing-result-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(AB, [["1", "2"]]), "minuend_column": "a", "subtrahend": SUT()}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**C(T(AB, [["1", "2"]]), "a", SUT()), "decimals": 2}},
]
