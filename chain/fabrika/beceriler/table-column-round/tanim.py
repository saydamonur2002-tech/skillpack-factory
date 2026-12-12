from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-column-round"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Round every cell of one or more named decimal columns of the shared table half-up to a fixed number "
            "of decimals in place, written with exactly that many fraction digits; other columns stay untouched.")
GOVDE = (
    "Adı verilen bir ya da daha çok sayı sütununun her hücresini `decimals` kesir basamağına `half_up` ile "
    "yuvarlayıp aynı hücreye yazar; diğer sütunlar, sütun sırası ve satır sırası değişmez. Yuvarlama kuralı "
    "sabittir; kural seçme alanı yoktur.\n\n"
    "Girdi: `table`, `columns` (en az 1 öğe, tabloda bulunan, birbirinden farklı adlar; sıra sonucu etkilemez) ve "
    "`decimals` (JSON tam sayısı, 0–8; satır olmasa da doğrulanır); başka alan yok.\n\n"
    "Seçili hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; boş hücre, "
    "`+1`, `1.`, `.5`, `1e3`, boşluklu metin geçersiz). Hesap kesindir: tam yarıda mutlak değerce yukarı "
    "(`1.005` → `1.01`, `-2.675` → `-2.68`, `2.5` → `3`, `-2.5` → `-3`), yarıdan küçükse atılır. Sonuç her zaman "
    "tam `decimals` kesir basamağıyla yazılır (`3` → `3.00`; `decimals` 0 ise nokta yok); sıfır sonuçta işaret "
    "yazılmaz (`-0.004` → `0.00`). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Satırsız tablo: adlar ve `decimals` doğrulanır, girdiyle aynı tablo döner. Sütun adları harf duyarlı, "
    "kırpmasız birebir karşılaştırılır; yalnız boşluktan oluşan ad tabloda varsa geçerlidir. Seçilmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "columns", "decimals"],
    "description": "Tablo, yuvarlanacak sütun adları (en az bir, yinelenmeyen) ve kesir basamağı (0–8).",
    "properties": {
        "table": TABLO,
        "columns": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-column", "single-column"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows"]
UCLAR = ["column-order", "half-up-tie", "names-exact", "negative-zero", "not-a-tie", "unselected-untouched",
         "zero-padding"]
KAPSAM = {
    "multi-column": "İki sütun birlikte yuvarlanır (sözleşme örneği 1).",
    "single-column": "Tek sütun; `decimals` 0 ve 2 (sözleşme örneği 2, fiyat sütunu).",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"`, `true` INVALID_INPUT (satırsız "
                      "tabloda da).",
    "fraction-digits-max": "8 kesir basamaklı hücre geçerli (7 basamağa yuvarlanır, 8'de aynen yazılır); 9 kesir "
                           "basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; yuvarlamayla 10^32 ya da -10^32 (33 basamak) "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo girdiyle aynı döner; bilinmeyen sütun adı ve aralık dışı `decimals` yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda mutlak değerce yukarı: `1.005` → `1.01`, `-1.005` → `-1.01`, `0.05` → `0.1`, "
                   "`-9.95` → `-10.0`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler en yakına: `1.00499999` → `1.00`, `1.00500001` → "
                 "`1.01`, `0.49999999` → `0`.",
    "negative-zero": "Sıfıra yuvarlanan negatifler ve `-0`, `-0.00` işaretsiz yazılır (`0.00`, `0`).",
    "zero-padding": "Eksik kesir basamakları sıfırla tamamlanır: `3` → `3.000`, `1.5` → `1.500`, `-7` → `-7.000`.",
    "unselected-untouched": "Seçilmeyen sütunlarda `abc`, boş ve sayı olan hücreler aynen kalır.",
    "column-order": "`columns` listesindeki sıra çıkış sütun sırasını değiştirmez.",
    "names-exact": "Ad harf duyarlı ve kırpmasız: `A` ≠ `a`, ` a` ≠ `a`; yalnız boşluktan oluşan ` ` geçerli ad.",
}
ORNEK_GECERLI = "ornek-two-columns"
ORNEK_GECERSIZ = "columns-duplicate"
OGRETI = ("Her seçili hücre kesin ondalık değeriyle bir kez yuvarlanır; tam yarıda sayı sıfırdan uzaklaşır, işaret "
          "korunur, sıfıra inen sonuç işaretsiz yazılır. Yazım her zaman tam `decimals` kesir basamağıdır. Seçilmeyen "
          "sütunlara hiç bakılmaz; seçili sütundaki tek bozuk hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Yuvarlama kipi: General Decimal Arithmetic Specification (M. F. Cowlishaw, kamuya açık belirtim), "
          "`round-half-up`: atılan kısım birimin yarısına eşit ya da büyükse katsayı mutlak değerce bir artırılır. "
          "Beklenen değerler beceri koşusundan önce elle, atılan basamakların yarıyla karşılaştırılmasıyla "
          "hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile yarım farkı karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: `decimals` basamağından sonra atılan kısım, son tutulan basamağın biriminin yarısıyla
karşılaştırılır; eşit ya da büyükse mutlak değer bir birim artırılır (işaret korunur), küçükse atılır. Sonuç tam
`decimals` kesir basamağıyla yazılır; sıfır sonuçta işaret yazılmaz. N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar: yok (her vektör sözleşmede açık yazılı bir kurala dayanır).

## multi-column
Sözleşme örneği 1, `columns` [b, a], `decimals` 2. a: 1.005 → 1.01; -2.675 → -2.68; 3 → 3.00.
b: 0.004 → 0.00; -0.005 → tam yarı → -0.01; -0.004 → -0.00 → `0.00`. `ad` dokunulmaz; çıkış sırası ad, a, b.

## single-column
Sözleşme örneği 2, `decimals` 0: 2.5 → 3; -2.5 → -3; 0.49999999 → 0; -0.5 → -1; 10 → 10.
Fiyat, `decimals` 2: 12.345 → tam yarı → 12.35; 7.1 → 7.10; 0.999 → 1.00 (0.009 ≥ 0.005); 100 → 100.00;
-3.14159 → -3.14 (0.00159 < 0.005). `urun` ve `adet` (x, boş) dokunulmaz.

## decimals-range
`decimals` 8: 1 → 1.00000000; 0.12345678 → 0.12345678; -0.00000001 → -0.00000001; 2.5 → 2.50000000.
`decimals` 0: tek-sütun örneği ve negative-zero-integer. `decimals` 9, -1, `"2"`, `true` → INVALID_INPUT.

## fraction-digits-max
`decimals` 7: 0.12345675 → atılan 0.00000005 tam yarı → 0.1234568; 0.12345674 → 0.1234567; -0.12345675 →
-0.1234568; 0.99999995 → 1.0000000; 0.99999994 → 0.9999999. Hücre 0.123456789 (9 kesir) → INVALID_INPUT.

## integer-digits-max
`decimals` 0: N.4 → N; -N.49999999 → -N; N → N; N.49999999 → N.
N.5 → N + 1 = 10^32 (33 basamak) → INVALID_INPUT; -N.5 → -10^32 → INVALID_INPUT; `decimals` 2 ile N.995 →
10^32 → INVALID_INPUT.

## no-rows
columns [a, b], rows [], `columns` [b], `decimals` 3 → aynı tablo. Bilinmeyen `c` ya da `decimals` 9 →
INVALID_INPUT.

## half-up-tie
`decimals` 2: 1.005 → 1.01; -1.005 → -1.01; 2.675 → 2.68; 0.125 → 0.13; -0.125 → -0.13; 1.015 → 1.02.
`decimals` 1: 0.05 → 0.1; -0.05 → -0.1; 0.25 → 0.3; 0.35 → 0.4; -9.95 → -10.0.

## not-a-tie
`decimals` 2: 1.00499999 → 1.00; 1.00500001 → 1.01; -2.67499999 → -2.67; -2.67500001 → -2.68;
0.49999999 → 0.50 (atılan 0.00999999 ≥ 0.005).

## negative-zero
`decimals` 2: -0.004 → `0.00`; -0 → `0.00`; -0.00 → `0.00`; -0.00499999 → `0.00`; -0.005 → tam yarı → `-0.01`.
`decimals` 0: -0 → `0`; -0.4 → `0`; -0.49999999 → `0`; 0.0 → `0`; -0.5 → `-1`.

## zero-padding
`decimals` 3: 3 → 3.000; 1.5 → 1.500; 0 → 0.000; -7 → -7.000; 12.3456 → 12.346 (atılan 0.0006 ≥ 0.0005).

## unselected-untouched
`columns` [deger], `decimals` 1: 1.25 → 1.3; 2.35 → 2.4; -0.05 → -0.1. `ad` (boş, `y z`) ve `not` (`abc`, boş,
`1.23456`) aynen kalır.

## column-order
Tablo [x, y, z], `columns` [z, x], `decimals` 1: x 1.11 → 1.1, -1.15 → -1.2; z 2.25 → 2.3, 0.04 → 0.0.
y (a, b) aynen; çıkış sırası x, y, z.

## names-exact
Tablo [` `, A, a], `columns` [` `, a], `decimals` 0: ` ` 1.5 → 2, -0.5 → -1; a 3.5 → 4, 0 → 0; `A` (2.5, x)
seçilmediği için aynen. Tablo [A] iken `columns` [a]; tablo [a] iken [` a`] → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
RD = lambda tablo, sutunlar, ondalik: {"table": tablo, "columns": sutunlar, "decimals": ondalik}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
V = ["v"]
TEKV = lambda degerler: [[d] for d in degerler]  # noqa: E731
N = "9" * 32
GECERLI_TEK = T(V, [["1.5"]])
VEKTORLER = [
    {"id": "ornek-two-columns", "case": "typical",
     "covers": ["column-order", "half-up-tie", "multi-column", "negative-zero", "zero-padding"],
     "oracle": "multi-column",
     "input": RD(T(["ad", "a", "b"], [["x", "1.005", "0.004"], ["y", "-2.675", "-0.005"], ["z", "3", "-0.004"]]),
                 ["b", "a"], 2),
     "expected": SONUC(["ad", "a", "b"], [["x", "1.01", "0.00"], ["y", "-2.68", "-0.01"], ["z", "3.00", "0.00"]])},
    {"id": "ornek-decimals-zero", "case": "typical", "covers": ["decimals-range", "not-a-tie", "single-column"],
     "oracle": "single-column",
     "input": RD(T(V, TEKV(["2.5", "-2.5", "0.49999999", "-0.5", "10"])), V, 0),
     "expected": SONUC(V, TEKV(["3", "-3", "0", "-1", "10"]))},
    {"id": "single-column-prices", "case": "typical", "covers": ["single-column", "unselected-untouched"],
     "oracle": "single-column",
     "input": RD(T(["urun", "fiyat", "adet"], [["A", "12.345", "3"], ["B", "7.1", "x"], ["C", "0.999", ""],
                                              ["D", "100", "1.5"], ["E", "-3.14159", "2"]]), ["fiyat"], 2),
     "expected": SONUC(["urun", "fiyat", "adet"], [["A", "12.35", "3"], ["B", "7.10", "x"], ["C", "1.00", ""],
                                                  ["D", "100.00", "1.5"], ["E", "-3.14", "2"]])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range",
     "input": RD(T(V, TEKV(["1", "0.12345678", "-0.00000001", "2.5"])), V, 8),
     "expected": SONUC(V, TEKV(["1.00000000", "0.12345678", "-0.00000001", "2.50000000"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RD(GECERLI_TEK, V, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RD(GECERLI_TEK, V, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RD(GECERLI_TEK, V, "2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RD(GECERLI_TEK, V, True)},
    {"id": "fraction-digits-seven", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max",
     "input": RD(T(V, TEKV(["0.12345675", "0.12345674", "-0.12345675", "0.99999995", "0.99999994"])), V, 7),
     "expected": SONUC(V, TEKV(["0.1234568", "0.1234567", "-0.1234568", "1.0000000", "0.9999999"]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": RD(T(V, TEKV(["1", "0.123456789"])), V, 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": RD(T(V, TEKV([N + ".4", "-" + N + ".49999999", N, N + ".49999999"])), V, 0),
     "expected": SONUC(V, TEKV([N, "-" + N, N, N]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": RD(T(V, TEKV([N + ".5"])), V, 0)},
    {"id": "integer-digits-over-negative", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": RD(T(V, TEKV(["1", "-" + N + ".5"])), V, 0)},
    {"id": "integer-digits-over-decimals-two", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": RD(T(V, TEKV([N + ".995"])), V, 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": RD(T(["a", "b"], []), ["b"], 3), "expected": SONUC(["a", "b"], [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": RD(T(["a", "b"], []), ["c"], 3)},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": RD(T(["a", "b"], []), ["b"], 9)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": RD(T(V, TEKV(["1.005", "-1.005", "2.675", "0.125", "-0.125", "1.015"])), V, 2),
     "expected": SONUC(V, TEKV(["1.01", "-1.01", "2.68", "0.13", "-0.13", "1.02"]))},
    {"id": "half-up-tie-one-decimal", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": RD(T(V, TEKV(["0.05", "-0.05", "0.25", "0.35", "-9.95"])), V, 1),
     "expected": SONUC(V, TEKV(["0.1", "-0.1", "0.3", "0.4", "-10.0"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": RD(T(V, TEKV(["1.00499999", "1.00500001", "-2.67499999", "-2.67500001", "0.49999999"])), V, 2),
     "expected": SONUC(V, TEKV(["1.00", "1.01", "-2.67", "-2.68", "0.50"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": RD(T(V, TEKV(["-0.004", "-0", "-0.00", "-0.00499999", "-0.005"])), V, 2),
     "expected": SONUC(V, TEKV(["0.00", "0.00", "0.00", "0.00", "-0.01"]))},
    {"id": "negative-zero-integer", "case": "edge", "covers": ["decimals-range", "negative-zero"],
     "oracle": "negative-zero",
     "input": RD(T(V, TEKV(["-0", "-0.4", "-0.49999999", "0.0", "-0.5"])), V, 0),
     "expected": SONUC(V, TEKV(["0", "0", "0", "0", "-1"]))},
    {"id": "zero-padding", "case": "edge", "covers": ["zero-padding"], "oracle": "zero-padding",
     "input": RD(T(V, TEKV(["3", "1.5", "0", "-7", "12.3456"])), V, 3),
     "expected": SONUC(V, TEKV(["3.000", "1.500", "0.000", "-7.000", "12.346"]))},
    {"id": "unselected-untouched", "case": "edge", "covers": ["unselected-untouched"],
     "oracle": "unselected-untouched",
     "input": RD(T(["ad", "deger", "not"], [["x", "1.25", "abc"], ["", "2.35", ""], ["y z", "-0.05", "1.23456"]]),
                 ["deger"], 1),
     "expected": SONUC(["ad", "deger", "not"], [["x", "1.3", "abc"], ["", "2.4", ""], ["y z", "-0.1", "1.23456"]])},
    {"id": "column-order", "case": "edge", "covers": ["column-order"], "oracle": "column-order",
     "input": RD(T(["x", "y", "z"], [["1.11", "a", "2.25"], ["-1.15", "b", "0.04"]]), ["z", "x"], 1),
     "expected": SONUC(["x", "y", "z"], [["1.1", "a", "2.3"], ["-1.2", "b", "0.0"]])},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": RD(T([" ", "A", "a"], [["1.5", "2.5", "3.5"], ["-0.5", "x", "0"]]), [" ", "a"], 0),
     "expected": SONUC([" ", "A", "a"], [["2", "2.5", "4"], ["-1", "x", "0"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": RD(T(["A"], [["1.5"]]), ["a"], 0)},
    {"id": "name-not-trimmed", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": RD(T(["a"], [["1.5"]]), [" a"], 0)},
    # önkoşullar ve şema
    {"id": "columns-empty", "case": "invalid", "oracle": "sozlesme", "input": RD(GECERLI_TEK, [], 2)},
    {"id": "columns-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": RD(T(["a", "b"], [["1.5", "2.5"]]), ["a", "a"], 2)},
    {"id": "selected-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": RD(T(V, TEKV(["1.5", "abc"])), V, 2)},
    {"id": "selected-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": RD(T(V, TEKV(["1.5", ""])), V, 2)},
    {"id": "selected-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": RD(T(V, TEKV(["+1"])), V, 2)},
    {"id": "selected-leading-dot", "case": "invalid", "oracle": "sozlesme", "input": RD(T(V, TEKV([".5"])), V, 2)},
    {"id": "selected-trailing-dot", "case": "invalid", "oracle": "sozlesme", "input": RD(T(V, TEKV(["1."])), V, 2)},
    {"id": "selected-exponent", "case": "invalid", "oracle": "sozlesme", "input": RD(T(V, TEKV(["1e3"])), V, 2)},
    {"id": "selected-space", "case": "invalid", "oracle": "sozlesme", "input": RD(T(V, TEKV([" 1"])), V, 2)},
    {"id": "extra-field-rounding", "case": "invalid", "oracle": "sozlesme",
     "input": {**RD(GECERLI_TEK, V, 2), "rounding": "half_up"}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GECERLI_TEK, "columns": V}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": RD(T(["a", "b"], [["1.5", "2"], ["3"]]), ["a"], 2)},
]
