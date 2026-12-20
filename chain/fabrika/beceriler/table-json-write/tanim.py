from fabrika.sema import SUTUN_ADI, TABLO

AD = "table-json-write"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Write the shared table as one compact JSON text, an array with one object per row in column order, "
            "where named decimal columns become JSON numbers spelled exactly as in the cell and all other cells "
            "become JSON strings.")
GOVDE = (
    "Ortak tabloyu JSON metnine yazar: her satır bir nesne, nesneler tek bir dizide. Anahtarlar tablo sütun "
    "sırasıyla yazılır; satır sırası tablo satır sırasıdır.\n\n"
    "Girdi: `table` ve `number_columns` (boş olabilir; öğeleri tabloda bulunan, birbirinden farklı adlar; harf "
    "duyarlı, kırpmasız); ikisi de zorunlu, başka alan yok.\n\n"
    "`number_columns` sütunlarının her hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; boş hücre, "
    "`+1`, `1.`, `.5`, `1e3`, boşluklu metin geçersiz) ve JSON sayısı olarak hücredeki yazımla aynen yazılır "
    "(`1.50` → `1.50`, `-0` → `-0`). Öteki hücreler JSON metni olarak yazılır (`\"12\"` metin kalır).\n\n"
    "Metin yazımı: `\"` → `\\\"`, `\\` → `\\\\`, U+0008 → `\\b`, U+000C → `\\f`, U+000A → `\\n`, U+000D → `\\r`, "
    "U+0009 → `\\t`, öteki U+0000–U+001F → `\\u00XX` (küçük harf onaltılık); başka hiçbir karakter kaçırılmaz "
    "(ASCII dışı, `/`, U+007F, U+2028 aynen UTF-8). Sütun adları da aynı kuralla yazılır.\n\n"
    "Biçim: boşluksuz tek satır, `[` + nesneler `,` ile + `]`; nesne `{` + `\"ad\":değer` çiftleri `,` ile + `}`; "
    "sonda satır sonu yok. Satırsız tablo `[]` verir (adlar yine doğrulanır). Kurala uymayan tek bir alan, satır "
    "ya da hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "number_columns"],
    "description": "Tablo ve JSON sayısı olarak yazılacak ondalık sütunların adları (boş olabilir, yinelenmeyen).",
    "properties": {
        "table": TABLO,
        "number_columns": {"type": "array", "uniqueItems": True, "items": SUTUN_ADI},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["json_text"],
                "properties": {"json_text": {"type": "string",
                                             "description": "Tek satır JSON dizisi; sonda satır sonu yok."}}}
BOLUMLER = ["number-columns", "text-only"]
SINIRLAR = ["decimal-digits-max", "no-rows", "single-column"]
UCLAR = ["column-order", "control-escapes", "names-escaped", "names-exact", "non-ascii-raw", "number-as-written",
         "numeric-text-quoted", "quote-backslash", "unescaped-specials"]
KAPSAM = {
    "number-columns": "Bir ya da iki sayı sütunu, kalanlar metin (sözleşme örneği dahil).",
    "text-only": "`number_columns` boş: bütün hücreler JSON metni.",
    "decimal-digits-max": "32 tam ve 8 kesir basamaklı hücre sayı olarak geçerli; 33 tam ya da 9 kesir "
                          "basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo `[]`; `number_columns` dolu olsa da. Tabloda olmayan ad yine INVALID_INPUT.",
    "single-column": "Tek sütun, tek satır: `[{\"v\":\"x\"}]`.",
    "column-order": "Anahtar sırası tablo sütun sırasıdır, alfabetik değildir.",
    "control-escapes": "U+0000, U+0001, U+0008, U+0009, U+000A, U+000B, U+000C, U+000D, U+001F kaçışları "
                       "(kısa biçim ya da küçük harfli `\\u00XX`).",
    "names-escaped": "Sütun adlarındaki `\"`, `\\`, LF ve ASCII dışı karakter hücre kuralıyla yazılır.",
    "names-exact": "`number_columns` adı harf duyarlı: `N` seçilince `n` metin kalır; `a` yerine ` a` "
                   "INVALID_INPUT.",
    "non-ascii-raw": "Türkçe, CJK ve emoji `\\u` kaçışı olmadan UTF-8 yazılır.",
    "number-as-written": "Sayı hücreleri yazımıyla: `-0`, `-0.00`, `0.0`, `1.50`, `100` yeniden biçimlenmez.",
    "numeric-text-quoted": "Sayı sütunu olmayan `12`, `true`, `null`, boş hücre JSON metni olarak tırnaklı.",
    "quote-backslash": "`\"` ve `\\` kaçırılır.",
    "unescaped-specials": "`/`, U+007F, U+2028, U+2029 kaçırılmaz.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "number-cell-text"
OGRETI = ("Tablo, satır başına bir nesne olan tek satırlık bir JSON dizisine yazılır; anahtar sırası sütun "
          "sırasıdır. Yalnız adı verilen sütunlar sayı olur ve hücredeki yazım hiç değiştirilmeden konur; geri kalan "
          "her hücre metindir. Kaçırma en azdır: yalnız tırnak, ters bölü ve denetim karakterleri.")
KAYNAK = ("JSON yazımı: RFC 8259 (The JavaScript Object Notation (JSON) Data Interchange Format), §6 sayı "
          "dilbilgisi ve §7 metin kaçışları; kaçış seçimi sözleşmedeki en az kaçış kuralıdır (RFC 8785 JCS §3.2.2.2 "
          "ile aynı). Beklenen metinler beceri koşusundan önce elle, karakter karakter yazıldı; karalamada ayrıca "
          "standart kütüphane `json.dumps(ensure_ascii=False)` metin yazımıyla karşı sınandı. Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r"""# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı: her satır `{` + sütun sırasıyla `"ad":değer` + `}`; sayı sütunu hücresi tırnaksız ve yazımıyla,
öteki hücre tırnaklı ve en az kaçışla. Aşağıda `json_text` değerleri JSON metninin kendisi olarak verilir.

Varsayımlar: yok. Sözleşmede açık olmayan nokta (`007` gibi baştaki sıfırlı ondalık metin sayı sütununda) için
vektör yok.

## number-columns
Sözleşme örneği: `[{"ad":"a\"b","n":1.50},{"ad":"ç","n":-0}]`.
Tablo [urun, fiyat, adet, kod], number_columns [fiyat, adet]:
`[{"urun":"vida","fiyat":12.50,"adet":3,"kod":"007"},{"urun":"somun","fiyat":-0.25,"adet":10,"kod":"x"}]`.

## text-only
Tablo [a, b], rows [[1, true], ["", null]], number_columns [] → `[{"a":"1","b":"true"},{"a":"","b":"null"}]`.

## decimal-digits-max
N = 32 dokuz. n hücreleri N.12345678, -N, -0.00000001 → `[{"n":N.12345678},{"n":-N},{"n":-0.00000001}]`.
33 tam basamak ve 0.123456789 → INVALID_INPUT.

## no-rows
Tablo [a, b], rows [], number_columns [a] → `[]`; number_columns [c] → INVALID_INPUT.

## single-column
Tablo [v], rows [[x]], number_columns [] → `[{"v":"x"}]`.

## column-order
Tablo [z, a, m], rows [[1, 2, 3]], number_columns [m] → `[{"z":"1","a":"2","m":3}]`.

## control-escapes
Hücre U+0000 U+0001 U+0008 U+0009 U+000A U+000B U+000C U+000D U+001F →
`[{"s":"\u0000\u0001\b\t\n\u000b\f\r\u001f"}]`.

## names-escaped
Sütunlar [`a"b`, `c\d`, `e` LF `f`, `ğ`], tek satır [1, 2, 3, 4], number_columns [`c\d`] →
`[{"a\"b":"1","c\\d":2,"e\nf":"3","ğ":"4"}]`.

## names-exact
Tablo [n, N], rows [[1, 2]], number_columns [N] → `[{"n":"1","N":2}]`. number_columns [` a`] tablo [a] →
INVALID_INPUT.

## non-ascii-raw
Hücreler ç, 日本, 😀 → `[{"a":"ç","b":"日本","c":"😀"}]` (UTF-8, kaçışsız).

## number-as-written
n hücreleri -0, -0.00, 0.0, 1.50, 100 →
`[{"n":-0},{"n":-0.00},{"n":0.0},{"n":1.50},{"n":100}]`.

## numeric-text-quoted
Metin text-only vektöründe: `"1"`, `"true"`, `""`, `"null"` tırnaklı.

## quote-backslash
Hücre `a"b\c` ve `\"` → `[{"s":"a\"b\\c"},{"s":"\\\""}]`.

## unescaped-specials
Hücre `/` U+007F U+2028 U+2029 → `[{"s":"/` + U+007F + U+2028 + U+2029 + `"}]` (kaçışsız).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
JW = lambda tablo, sayilar: {"table": tablo, "number_columns": sayilar}  # noqa: E731
J = lambda metin: {"json_text": metin}  # noqa: E731
N = "9" * 32
TEK = T(["n"], [["1"]])


def gecersiz(kimlik, tablo, sayilar, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": JW(tablo, sayilar)}


VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["non-ascii-raw", "number-as-written", "number-columns",
                                                   "quote-backslash"],
     "oracle": "number-columns",
     "input": JW(T(["ad", "n"], [["a\"b", "1.50"], ["ç", "-0"]]), ["n"]),
     "expected": J('[{"ad":"a\\"b","n":1.50},{"ad":"ç","n":-0}]')},
    {"id": "two-number-columns", "case": "typical", "covers": ["number-columns", "numeric-text-quoted"],
     "oracle": "number-columns",
     "input": JW(T(["urun", "fiyat", "adet", "kod"], [["vida", "12.50", "3", "007"], ["somun", "-0.25", "10", "x"]]),
                 ["fiyat", "adet"]),
     "expected": J('[{"urun":"vida","fiyat":12.50,"adet":3,"kod":"007"},'
                   '{"urun":"somun","fiyat":-0.25,"adet":10,"kod":"x"}]')},
    {"id": "text-only", "case": "typical", "covers": ["numeric-text-quoted", "text-only"], "oracle": "text-only",
     "input": JW(T(["a", "b"], [["1", "true"], ["", "null"]]), []),
     "expected": J('[{"a":"1","b":"true"},{"a":"","b":"null"}]')},
    # sınırlar
    {"id": "decimal-digits-max", "case": "boundary", "covers": ["decimal-digits-max"], "oracle": "decimal-digits-max",
     "input": JW(T(["n"], [[N + ".12345678"], ["-" + N], ["-0.00000001"]]), ["n"]),
     "expected": J('[{"n":' + N + '.12345678},{"n":-' + N + '},{"n":-0.00000001}]')},
    gecersiz("integer-digits-33", T(["n"], [["1" + N]]), ["n"], ["decimal-digits-max"]),
    gecersiz("fraction-digits-9", T(["n"], [["0.123456789"]]), ["n"], ["decimal-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": JW(T(["a", "b"], []), ["a"]), "expected": J("[]")},
    gecersiz("no-rows-unknown-name", T(["a", "b"], []), ["c"], ["no-rows"]),
    {"id": "single-column", "case": "boundary", "covers": ["single-column"], "oracle": "single-column",
     "input": JW(T(["v"], [["x"]]), []), "expected": J('[{"v":"x"}]')},
    # uçlar
    {"id": "column-order", "case": "edge", "covers": ["column-order"], "oracle": "column-order",
     "input": JW(T(["z", "a", "m"], [["1", "2", "3"]]), ["m"]), "expected": J('[{"z":"1","a":"2","m":3}]')},
    {"id": "control-escapes", "case": "edge", "covers": ["control-escapes"], "oracle": "control-escapes",
     "input": JW(T(["s"], [["\x00\x01\x08\x09\x0a\x0b\x0c\x0d\x1f"]]), []),
     "expected": J('[{"s":"\\u0000\\u0001\\b\\t\\n\\u000b\\f\\r\\u001f"}]')},
    {"id": "names-escaped", "case": "edge", "covers": ["names-escaped"], "oracle": "names-escaped",
     "input": JW(T(["a\"b", "c\\d", "e\nf", "ğ"], [["1", "2", "3", "4"]]), ["c\\d"]),
     "expected": J('[{"a\\"b":"1","c\\\\d":2,"e\\nf":"3","ğ":"4"}]')},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": JW(T(["n", "N"], [["1", "2"]]), ["N"]), "expected": J('[{"n":"1","N":2}]')},
    gecersiz("name-not-trimmed", T(["a"], [["1"]]), [" a"], ["names-exact"]),
    {"id": "non-ascii-raw", "case": "edge", "covers": ["non-ascii-raw"], "oracle": "non-ascii-raw",
     "input": JW(T(["a", "b", "c"], [["ç", "日本", "\U0001F600"]]), []),
     "expected": J('[{"a":"ç","b":"日本","c":"\U0001F600"}]')},
    {"id": "number-as-written", "case": "edge", "covers": ["number-as-written"], "oracle": "number-as-written",
     "input": JW(T(["n"], [["-0"], ["-0.00"], ["0.0"], ["1.50"], ["100"]]), ["n"]),
     "expected": J('[{"n":-0},{"n":-0.00},{"n":0.0},{"n":1.50},{"n":100}]')},
    {"id": "quote-backslash", "case": "edge", "covers": ["quote-backslash"], "oracle": "quote-backslash",
     "input": JW(T(["s"], [["a\"b\\c"], ["\\\""]]), []),
     "expected": J('[{"s":"a\\"b\\\\c"},{"s":"\\\\\\""}]')},
    {"id": "unescaped-specials", "case": "edge", "covers": ["unescaped-specials"], "oracle": "unescaped-specials",
     "input": JW(T(["s"], [["/\x7f\u2028\u2029"]]), []),
     "expected": J('[{"s":"/\x7f\u2028\u2029"}]')},
    # sözleşmedeki geçersizler
    gecersiz("number-cell-text", T(["ad", "n"], [["a", "abc"]]), ["n"]),
    gecersiz("number-cell-empty", T(["n"], [["1"], [""]]), ["n"]),
    gecersiz("number-cell-plus", T(["n"], [["+1"]]), ["n"]),
    gecersiz("number-cell-trailing-dot", T(["n"], [["1."]]), ["n"]),
    gecersiz("number-cell-leading-dot", T(["n"], [[".5"]]), ["n"]),
    gecersiz("number-cell-exponent", T(["n"], [["1e3"]]), ["n"]),
    gecersiz("number-cell-space", T(["n"], [[" 1"]]), ["n"]),
    gecersiz("number-column-unknown", TEK, ["m"]),
    gecersiz("number-column-duplicate", TEK, ["n", "n"]),
    gecersiz("number-column-empty-name", TEK, [""]),
    gecersiz("table-row-width", T(["a", "b"], [["1", "2"], ["3"]]), []),
    gecersiz("table-cell-not-string", T(["a"], [[1]]), []),
    gecersiz("table-duplicate-columns", T(["a", "a"], [["1", "2"]]), []),
    gecersiz("table-no-columns", T([], []), []),
    {"id": "number-columns-not-array", "case": "invalid", "oracle": "sozlesme", "input": JW(TEK, "n")},
    {"id": "missing-number-columns", "case": "invalid", "oracle": "sozlesme", "input": {"table": TEK}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**JW(TEK, []), "indent": 2}},
]
