from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-sort-rows"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Sort the rows of the shared table by one or more columns, as text by Unicode code point or as exact "
            "decimals, ascending or descending, with a stable order for ties. Use it to rank or order report rows.")
GOVDE = (
    "Tablonun satırlarını `keys` listesindeki sütunlara göre sıralar. Sütunlar, sütun sırası ve hücre değerleri "
    "değişmez; yalnız satırların sırası değişir.\n\n"
    "Her anahtar `{\"column\": ad, \"order\": \"asc\"|\"desc\", \"type\": \"text\"|\"decimal\"}` biçimindedir. Öncelik "
    "`keys` sırasıyladır: ilk anahtar eşitse ikinciye bakılır.\n\n"
    "- `text`: Unicode kod noktası sırası, yerel ayar yok (`B` < `a` < `ç`).\n"
    "- `decimal`: sayısal değer (`2` < `10`, `-1` < `0`, `1.0` = `1`). Hücre ondalık metin desenine "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) uymazsa girdi INVALID_INPUT olur.\n\n"
    "Kararlılık: bütün anahtarlarda eşit satırlar girdideki sıralarını korur; `desc` için de.\n\n"
    "Önkoşullar: `keys` en az bir öğe; aynı sütun iki kez geçmez; kullanılan sütunlar tabloda vardır. Satırsız "
    "tablo satırsız döner.")
ANAHTAR = {
    "type": "object", "additionalProperties": False, "required": ["column", "order", "type"],
    "properties": {"column": SUTUN_ADI, "order": {"enum": ["asc", "desc"]}, "type": {"enum": ["text", "decimal"]}},
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "keys"],
    "description": "Tablo ve öncelik sırasıyla sıralama anahtarları.",
    "properties": {"table": TABLO, "keys": {"type": "array", "minItems": 1, "items": ANAHTAR}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["decimal-key", "multi-key", "text-key"]
SINIRLAR = ["decimal-fraction-digits-max", "decimal-integer-digits-max", "no-rows"]
UCLAR = ["astral-codepoint", "codepoint-order", "equal-decimal-forms", "stable-desc", "text-numerals"]
KAPSAM = {
    "text-key": "Tek metin anahtarı, artan; büyük harf küçükten, ASCII aksanlıdan önce. Anahtar dışı sütun ondalık değil.",
    "decimal-key": "Tek ondalık anahtarı, azalan; eksi, sıfır, kesirli ve çok basamaklı değerler.",
    "multi-key": "Metin artan, sonra ondalık azalan; ilk anahtarda eşit satırlar ikinciyle, ikisinde de eşitler girdi sırasıyla.",
    "no-rows": "Satırsız tablo satırsız döner.",
    "decimal-integer-digits-max": "32 tam basamaklı değerler kesin karşılaştırılır; 33 basamak INVALID_INPUT.",
    "decimal-fraction-digits-max": "8 kesir basamaklı değerler kesin karşılaştırılır; 9 kesir basamağı INVALID_INPUT.",
    "codepoint-order": "Boş metin, baştaki boşluk, önek ve Türkçe harfler (I, i, İ, ı, Ç, Ş, ş) kod noktasıyla sıralanır.",
    "astral-codepoint": "U+FFFF üstündeki karakter U+FF03'ten sonra gelir (UTF-16 birim sırası değil).",
    "text-numerals": "`text` türünde rakamlar metin gibi sıralanır: `10` < `100` < `2` < `9`.",
    "equal-decimal-forms": "`-0`, `0`, `0.0` eşit; `1.0`, `1`, `1.00` eşit; eşitler girdi sırasını korur.",
    "stable-desc": "Azalan sıralamada eşit anahtarlı satırlar ters çevrilmez, girdi sırasını korur.",
}
ORNEK_GECERLI = "multi-key"
ORNEK_GECERSIZ = "duplicate-key-column"
OGRETI = ("Satırlar anahtar öncelik sırasıyla karşılaştırılır; metin kod noktasıyla, ondalık kesin sayısal "
          "değeriyle. Eşitler girdideki sırasında kalır, azalan sıralamada da. Ondalık anahtar sütununda desene "
          "uymayan tek hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Kod noktası sırası: Unicode Standardı (karakterlerin skaler değerleri); beklenen sıralar beceri koşusundan "
          "önce elle, kod noktası değerleri yazılarak kuruldu. Ondalık karşılaştırma kesin sayısal değerledir. "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle sıralandı. Kod noktaları onaltılık yazıldı. Eşit anahtarlı satırlar girdi sırasında kalır.

## text-key
Anahtar ad, text, asc. Girdi sırası (kod, ad): 1 ç (E7), 2 a (61), 3 B (42), 4 Z (5A), 5 b (62).
Kod noktası sırası: B 42 < Z 5A < a 61 < b 62 < ç E7 → kod 3, 4, 2, 5, 1. Yerel ayarlı (tr) sıra a, b, B, ç, Z
olurdu; beklenen o değildir. miktar sütunu (`-`, `x`, `?`, `5`, `7`) anahtar değildir, ondalık denetimine girmez.

## decimal-key
Anahtar miktar, decimal, desc. Girdi: a 2, b 10, c -1, d 0, e 3.5, f -12.25.
Sayısal azalan: 10 > 3.5 > 2 > 0 > -1 > -12.25 → b, e, a, d, c, f. (Metin sırası olsaydı 3.5 > 2 > 10 … olurdu.)

## multi-key
Anahtarlar: hat text asc, adet decimal desc. Girdi: r1 (H2, 5), r2 (H1, 3), r3 (H2, 12), r4 (H1, 3), r5 (H1, 20).
H1 (48 31) < H2 (48 32). H1 içinde adet azalan: r5 20, sonra r2 3 ve r4 3 eşit → girdi sırası r2, r4.
H2 içinde: r3 12 > r1 5. Sonuç: r5, r2, r4, r3, r1.

## no-rows
columns [kod, miktar], rows []; anahtar miktar decimal asc.

## decimal-integer-digits-max
Anahtar v, decimal, asc. a = 32 dokuz (10^32 − 1), b = 31 dokuz ve 8 (10^32 − 2), c = −(10^32 − 1).
Artan: c < b < a → c, b, a. a ile b yalnız 32. basamakta ayrılır; 64 bit kayan noktada ikisi de 1e32 olur ve
kararlı sıra a, b'yi korurdu; kesin karşılaştırma b'yi önce koyar.
33 basamaklı 100000000000000000000000000000000 desene uymaz → INVALID_INPUT.

## decimal-fraction-digits-max
Anahtar v, decimal, asc. Girdi: a 1.00000002, b 1.00000001, c 1. Artan: 1 < 1.00000001 < 1.00000002 → c, b, a.
1.000000001 (9 kesir basamağı) desene uymaz → INVALID_INPUT.

## codepoint-order
Anahtar ad, text, asc. Değerler ve kod noktaları: "" (boş, en küçük), " a" (20 61), "I" (49), "i" (69), "s" (73),
"sa" (73 61; "s" öneki olduğundan "s"den sonra), "Ç" (C7), "İ" (130), "ı" (131), "Ş" (15E), "ş" (15F).
Girdi sırası (kod): 1 ı, 2 Ş, 3 i, 4 "", 5 ş, 6 " a", 7 İ, 8 Ç, 9 I, 10 sa, 11 s.
Sonuç (kod): 4 "", 6 " a", 9 I, 3 i, 11 s, 10 sa, 8 Ç, 7 İ, 1 ı, 2 Ş, 5 ş.

## astral-codepoint
Anahtar ad, text, asc. Girdi: 1 😀 (U+1F600), 2 ＃ (U+FF03), 3 a (U+0061).
Kod noktası: 61 < FF03 < 1F600 → 3, 2, 1. (UTF-16 birimleriyle karşılaştırma D83D < FF03 olduğundan 😀'yi
＃'ten önce koyardı; beklenen o değildir.) UTF-8 bayt sırası kod noktası sırasıyla aynıdır.

## text-numerals
Anahtar n, text, asc. Girdi: 9, 10, 2, 100. Kod noktası: "10" < "100" ("10" öneki) < "2" < "9".
Sonuç: 10, 100, 2, 9.

## equal-decimal-forms
Anahtar v, decimal, asc. Girdi (kod, v): 1 "1.0", 2 "-0", 3 "1", 4 "0", 5 "1.00", 6 "0.0".
Sayısal değerler: 1, 0, 1, 0, 1, 0. Sıfırlar girdi sırasıyla 2, 4, 6; birler 1, 3, 5. Sonuç: 2, 4, 6, 1, 3, 5.
Varsayım: `-0` sayısal değeri 0'dır, `0` ile eşittir (sözleşme "sayısal değer" der).

## stable-desc
Anahtar hat, text, desc. Girdi: (H1, a), (H2, b), (H1, c), (H2, d), (H1, e).
H2 > H1. H2 grubu girdi sırasıyla b, d; H1 grubu a, c, e. Sonuç: (H2, b), (H2, d), (H1, a), (H1, c), (H1, e).
Artan sıralayıp ters çevirmek d, b, e, c, a verirdi; beklenen o değildir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
K = lambda sutun, yon="asc", tur="text": {"column": sutun, "order": yon, "type": tur}  # noqa: E731
SIRALA = lambda tablo, *anahtarlar: {"table": tablo, "keys": list(anahtarlar)}  # noqa: E731
SONUC = lambda tablo: {"table": tablo}  # noqa: E731
KV = ["k", "v"]
DOKUZ32 = "9" * 32
DOKUZ31_8 = "9" * 31 + "8"
CP_GIRDI = [["1", "ı"], ["2", "Ş"], ["3", "i"], ["4", ""], ["5", "ş"], ["6", " a"], ["7", "İ"], ["8", "Ç"],
            ["9", "I"], ["10", "sa"], ["11", "s"]]
CP_SONUC = [["4", ""], ["6", " a"], ["9", "I"], ["3", "i"], ["11", "s"], ["10", "sa"], ["8", "Ç"], ["7", "İ"],
            ["1", "ı"], ["2", "Ş"], ["5", "ş"]]
VEKTORLER = [
    {"id": "text-key", "case": "typical", "covers": ["text-key"], "oracle": "text-key",
     "input": SIRALA(T(["kod", "ad", "miktar"], [["1", "ç", "5"], ["2", "a", "x"], ["3", "B", "-"], ["4", "Z", "7"],
                                                 ["5", "b", "?"]]), K("ad")),
     "expected": SONUC(T(["kod", "ad", "miktar"], [["3", "B", "-"], ["4", "Z", "7"], ["2", "a", "x"], ["5", "b", "?"],
                                                   ["1", "ç", "5"]]))},
    {"id": "decimal-key", "case": "typical", "covers": ["decimal-key"], "oracle": "decimal-key",
     "input": SIRALA(T(["kod", "miktar"], [["a", "2"], ["b", "10"], ["c", "-1"], ["d", "0"], ["e", "3.5"],
                                           ["f", "-12.25"]]), K("miktar", "desc", "decimal")),
     "expected": SONUC(T(["kod", "miktar"], [["b", "10"], ["e", "3.5"], ["a", "2"], ["d", "0"], ["c", "-1"],
                                             ["f", "-12.25"]]))},
    {"id": "multi-key", "case": "typical", "covers": ["multi-key"], "oracle": "multi-key",
     "input": SIRALA(T(["hat", "adet", "kayit"], [["H2", "5", "r1"], ["H1", "3", "r2"], ["H2", "12", "r3"],
                                                  ["H1", "3", "r4"], ["H1", "20", "r5"]]),
                     K("hat"), K("adet", "desc", "decimal")),
     "expected": SONUC(T(["hat", "adet", "kayit"], [["H1", "20", "r5"], ["H1", "3", "r2"], ["H1", "3", "r4"],
                                                    ["H2", "12", "r3"], ["H2", "5", "r1"]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SIRALA(T(["kod", "miktar"], []), K("miktar", "asc", "decimal")),
     "expected": SONUC(T(["kod", "miktar"], []))},
    {"id": "decimal-integer-digits-max", "case": "boundary", "covers": ["decimal-integer-digits-max"],
     "oracle": "decimal-integer-digits-max",
     "input": SIRALA(T(KV, [["a", DOKUZ32], ["b", DOKUZ31_8], ["c", "-" + DOKUZ32]]), K("v", "asc", "decimal")),
     "expected": SONUC(T(KV, [["c", "-" + DOKUZ32], ["b", DOKUZ31_8], ["a", DOKUZ32]]))},
    {"id": "decimal-integer-digits-over", "case": "invalid", "covers": ["decimal-integer-digits-max"],
     "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "1" + "0" * 32], ["b", "1"]]), K("v", "asc", "decimal"))},
    {"id": "decimal-fraction-digits-max", "case": "boundary", "covers": ["decimal-fraction-digits-max"],
     "oracle": "decimal-fraction-digits-max",
     "input": SIRALA(T(KV, [["a", "1.00000002"], ["b", "1.00000001"], ["c", "1"]]), K("v", "asc", "decimal")),
     "expected": SONUC(T(KV, [["c", "1"], ["b", "1.00000001"], ["a", "1.00000002"]]))},
    {"id": "decimal-fraction-digits-over", "case": "invalid", "covers": ["decimal-fraction-digits-max"],
     "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "1.000000001"], ["b", "1"]]), K("v", "asc", "decimal"))},
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order"], "oracle": "codepoint-order",
     "input": SIRALA(T(["kod", "ad"], CP_GIRDI), K("ad")), "expected": SONUC(T(["kod", "ad"], CP_SONUC))},
    {"id": "astral-codepoint", "case": "edge", "covers": ["astral-codepoint"], "oracle": "astral-codepoint",
     "input": SIRALA(T(["kod", "ad"], [["1", "\U0001F600"], ["2", "＃"], ["3", "a"]]), K("ad")),
     "expected": SONUC(T(["kod", "ad"], [["3", "a"], ["2", "＃"], ["1", "\U0001F600"]]))},
    {"id": "text-numerals", "case": "edge", "covers": ["text-numerals"], "oracle": "text-numerals",
     "input": SIRALA(T(["n"], [["9"], ["10"], ["2"], ["100"]]), K("n")),
     "expected": SONUC(T(["n"], [["10"], ["100"], ["2"], ["9"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": SIRALA(T(["kod", "v"], [["1", "1.0"], ["2", "-0"], ["3", "1"], ["4", "0"], ["5", "1.00"],
                                      ["6", "0.0"]]), K("v", "asc", "decimal")),
     "expected": SONUC(T(["kod", "v"], [["2", "-0"], ["4", "0"], ["6", "0.0"], ["1", "1.0"], ["3", "1"],
                                        ["5", "1.00"]]))},
    {"id": "stable-desc", "case": "edge", "covers": ["stable-desc"], "oracle": "stable-desc",
     "input": SIRALA(T(["hat", "not"], [["H1", "a"], ["H2", "b"], ["H1", "c"], ["H2", "d"], ["H1", "e"]]),
                     K("hat", "desc")),
     "expected": SONUC(T(["hat", "not"], [["H2", "b"], ["H2", "d"], ["H1", "a"], ["H1", "c"], ["H1", "e"]]))},
    {"id": "duplicate-key-column", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "1"]]), K("v", "asc", "decimal"), K("v", "desc", "text"))},
    {"id": "empty-keys", "case": "invalid", "oracle": "sozlesme", "input": SIRALA(T(KV, [["a", "1"]]))},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": SIRALA(T(KV, []), K("w"))},
    {"id": "unknown-second-key", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "1"], ["b", "2"]]), K("k"), K("yok", "asc", "decimal"))},
    {"id": "not-decimal-comma", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "1"], ["b", "1,5"]]), K("v", "asc", "decimal"))},
    {"id": "not-decimal-plus", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "+1"], ["b", "2"]]), K("v", "desc", "decimal"))},
    {"id": "not-decimal-empty", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "1"], ["b", ""]]), K("v", "asc", "decimal"))},
    {"id": "not-decimal-single-row", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "abc"]]), K("v", "asc", "decimal"))},
    {"id": "not-decimal-second-key", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "x"], ["b", "1"]]), K("k"), K("v", "asc", "decimal"))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, [["a", "1"], ["b"]]), K("k"))},
    {"id": "bad-order", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, []), {"column": "k", "order": "ascending", "type": "text"})},
    {"id": "bad-type", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, []), {"column": "v", "order": "asc", "type": "number"})},
    {"id": "key-missing-type", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, []), {"column": "k", "order": "asc"})},
    {"id": "key-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": SIRALA(T(KV, []), {**K("k"), "nulls": "last"})},
    {"id": "keys-not-array", "case": "invalid", "oracle": "sozlesme", "input": {"table": T(KV, []), "keys": "k"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**SIRALA(T(KV, []), K("k")), "stable": True}},
]
