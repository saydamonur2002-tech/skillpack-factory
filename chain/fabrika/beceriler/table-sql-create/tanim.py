from fabrika.sema import TABLO

AD = "table-sql-create"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Turn the shared table into SQLite CREATE TABLE and INSERT statements, inferring INTEGER, REAL or TEXT "
            "per column, double-quoting names and single-quoting text values with doubling, empty cells as NULL.")
GOVDE = (
    "Ortak tabloyu SQLite için `CREATE TABLE` ve `INSERT` deyimlerine çevirir. Kaynak: SQLite SQL sözdizimi "
    "(CREATE TABLE, INSERT, tırnaklı ad ve dizgi kuralı, sqlite.org/lang.html); özgün uygulama.\n\n"
    "Girdi: `table` (ortak tablo) ve `table_name` (1–128 karakter, NUL içeremez); ikisi zorunlu, başka alan yok. "
    "Ortak tablo: başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre metin; en çok "
    "1000 satır.\n\n"
    "Sütun türü: boş olmayan bütün hücreleri `-?[0-9]{1,18}` ise `INTEGER`; değilse ve hepsi "
    "`-?[0-9]{1,18}(\\.[0-9]{1,18})?` ise `REAL`; değilse ya da bütün hücreleri boşsa `TEXT`.\n\n"
    "Ad yazımı: `\"` içinde, içteki `\"` ikilenir. Değer yazımı: boş hücre `NULL`; `INTEGER` ve `REAL` "
    "sütunlarında hücre metni olduğu gibi; `TEXT` sütununda `'` içinde, içteki `'` ikilenir.\n\n"
    "Metin: ilk satır `CREATE TABLE \"ad\" (\"c1\" TÜR, \"c2\" TÜR);`, sonra her veri satırı için "
    "`INSERT INTO \"ad\" (\"c1\", \"c2\") VALUES (d1, d2);`; her satır LF ile biter.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
TABLO_1000 = {**TABLO, "properties": {**TABLO["properties"],
                                      "rows": {**TABLO["properties"]["rows"], "maxItems": 1000}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "table_name"],
    "description": "Ortak tablo (en çok 1000 satır) ve tablo adı (1–128 karakter, NUL yok).",
    "properties": {
        "table": TABLO_1000,
        "table_name": {"type": "string", "minLength": 1, "maxLength": 128, "pattern": "^[^\\u0000]*$"},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["sql"],
                "properties": {"sql": {"type": "string", "minLength": 1,
                                       "description": "CREATE TABLE satırı ve her veri satırı için bir INSERT; "
                                                      "her satır LF ile biter."}}}
BOLUMLER = ["integer-column", "real-column", "text-column"]
SINIRLAR = ["digit-limit", "no-rows", "row-count", "table-name-length"]
UCLAR = ["all-empty-column", "empty-cells", "leading-zeros", "line-breaks", "non-ascii-digits", "number-like-text",
         "quote-doubling", "unicode-names"]
KAPSAM = {
    "integer-column": "Bütün dolu hücreleri `-?[0-9]{1,18}` olan sütun `INTEGER`; değer olduğu gibi (sözleşme "
                      "örneği dahil).",
    "real-column": "Tam sayı ve ondalık karışık sütun `REAL`; değerler olduğu gibi (`3`, `2.50`).",
    "text-column": "Bir hücresi sayı biçiminde olmayan sütun `TEXT`; sayı biçimli hücre de tırnaklanır (`'12'`).",
    "digit-limit": "18 tam / 18 kesir basamağı `INTEGER`/`REAL`; 19 tam ya da 19 kesir basamağı `TEXT`.",
    "no-rows": "Satırsız tablo: yalnız `CREATE TABLE`, bütün sütunlar `TEXT`.",
    "row-count": "1000 satır geçerli; 1001 satır INVALID_INPUT.",
    "table-name-length": "1 ve 128 karakterlik ad geçerli; boş ve 129 karakter INVALID_INPUT.",
    "all-empty-column": "Bütün hücreleri boş sütun `TEXT`, değerleri `NULL`.",
    "empty-cells": "Boş hücre her türde `NULL` (`TEXT`'te de `''` değil); yalnız boşluk olan hücre boş değildir, "
                   "sütunu `TEXT` yapar.",
    "leading-zeros": "`007`, `-0`, `00.50`, `-0.0` sayı biçimine uyar; değiştirilmeden yazılır.",
    "line-breaks": "`TEXT` değerindeki LF olduğu gibi yazılır; sonunda LF olan `5\\n` sayı biçimine uymaz.",
    "non-ascii-digits": "Arap-Hint rakamı, tam genişlik rakam ve üst simge `[0-9]` değildir: sütun `TEXT`.",
    "number-like-text": "`+1`, `1.`, `.5`, `-.5`, `1e5`, ` 1`, `1 `, `1,5`, `--1`, `-`, `0x1F` sayı biçimine "
                        "uymaz: sütun `TEXT`.",
    "quote-doubling": "Tablo ve sütun adındaki `\"` ikilenir, `'` olduğu gibi; değerdeki `'` ikilenir (`''` → "
                      "`''''''`), `\"` olduğu gibi.",
    "unicode-names": "Türkçe ve simge içeren ad ve değerler aynen.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "name-empty"
OGRETI = ("Her sütunun türü yalnız dolu hücrelerinden çıkarılır: hepsi en çok 18 basamaklı tam sayıysa INTEGER, "
          "en çok 18 kesir basamaklı ondalık da varsa REAL, öteki her durumda (ya da hiç dolu hücre yoksa) TEXT. "
          "Adlar çift tırnakla, TEXT değerleri tek tırnakla yazılır ve içteki aynı tırnak ikilenir; sayılar ve NULL "
          "tırnaksızdır.")
KAYNAK = ("SQLite SQL sözdizimi (sqlite.org/lang.html: CREATE TABLE, INSERT, `\"` ile tırnaklı tanımlayıcı ve `'` "
          "ile dizgi, tırnak ikileme). Tür çıkarımı ve yazım biçimi sözleşmenin kuralıdır. Beklenen metinler beceri "
          "koşusundan önce elle, hücre hücre yazıldı; karalamada sözleşme metninden ayrı küçük bir yazıcıyla karşı "
          "sınandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı. Her sütun için dolu hücreler `-?[0-9]{1,18}` (bütün hücre) ile denetlendi; uymayan varsa
`-?[0-9]{1,18}(\.[0-9]{1,18})?` ile; o da uymazsa ya da dolu hücre yoksa TEXT. Aşağıda satırlar LF ile biter;
`⏎` değer içindeki gerçek LF'dir.

Varsayımlar (sözleşmenin söylediğinin dışına çıkılmadı):
- Desenler hücrenin tamamına uygulanır (`5⏎` uymaz).
- Satırsız tabloda dolu hücre yoktur: "bütün hücreleri boşsa TEXT" kuralıyla bütün sütunlar TEXT.

## integer-column
Sözleşme örneği: `CREATE TABLE "urun" ("id" INTEGER, "fiyat" REAL, "ad" TEXT);`,
`INSERT INTO "urun" ("id", "fiyat", "ad") VALUES (1, 9.5, 'O''Neil');`,
`INSERT INTO "urun" ("id", "fiyat", "ad") VALUES (2, NULL, 'x');`.
[a, b], [[1, -2], [30, 0]], ad `t` → iki INTEGER; `VALUES (1, -2);`, `VALUES (30, 0);`.

## real-column
[x], [[3], [2.50], [-0.125]], ad `olcum`: `3` tam, ötekiler ondalık → REAL; `VALUES (3);`, `VALUES (2.50);`,
`VALUES (-0.125);`.

## text-column
[ad, kod], [[Ankara, 12], [x y, A1]], ad `sehir`: `Ankara` ve `A1` sayı değil → iki TEXT;
`VALUES ('Ankara', '12');`, `VALUES ('x y', 'A1');`.

## digit-limit
18 basamak: `123456789012345678` (18), `-999999999999999999` (18) → INTEGER; `0.123456789012345678` (18 kesir),
`-1.5` → REAL; `123456789012345678.123456789012345678` ve `1` → REAL.
19 basamak: `1234567890123456789` (19 tam), `0.1234567890123456789` (19 kesir), `1234567890123456789.5`
(19 tam), `-1234567890123456789` → hepsinin sütunu TEXT, aynı sütundaki `1`, `2.5`, `3`, `-1` de tırnaklı.

## no-rows
[a, b], rows [], ad `bos` → `CREATE TABLE "bos" ("a" TEXT, "b" TEXT);` ve başka satır yok.

## row-count
[n], 999 satır `1` ve son satır boş, ad `t` → INTEGER; 999 kez `INSERT INTO "t" ("n") VALUES (1);`, sonra
`INSERT INTO "t" ("n") VALUES (NULL);` (toplam 1001 satır metin). 1001 veri satırı INVALID_INPUT.

## table-name-length
Ad `a` (1 karakter): [v], [[-7]] → `CREATE TABLE "a" ("v" INTEGER);`, `INSERT INTO "a" ("v") VALUES (-7);`.
Ad 128 kez `n`: [a], [[1]] → aynı biçim, ad 128 `n`. Boş ad ve 129 `n` INVALID_INPUT.

## all-empty-column
[n, bos], [[1, ""], [2, ""]], ad `t` → n INTEGER, bos TEXT; `VALUES (1, NULL);`, `VALUES (2, NULL);`.

## empty-cells
[i, s, w], [["", "", 5], [4, b, " "]], ad `e`: i dolu hücre `4` → INTEGER; s → TEXT; w `" "` sayı değil → TEXT.
`VALUES (NULL, NULL, '5');`, `VALUES (4, 'b', ' ');`.

## leading-zeros
[a, b], [[007, 00.50], [-0, -0.0]], ad `z` → a INTEGER, b REAL; `VALUES (007, 00.50);`, `VALUES (-0, -0.0);`.

## line-breaks
[s, n], [[a⏎b, 5⏎], [x, 6]], ad `lb` → iki TEXT; `VALUES ('a⏎b', '5⏎');`, `VALUES ('x', '6');`.

## non-ascii-digits
[a, b, c], [[1, 2, 3], [١٢, １２, ²]], ad `u` → üç TEXT; `VALUES ('1', '2', '3');`, `VALUES ('١٢', '１２', '²');`.

## number-like-text
11 sütun p…z, ilk satır hep `7`, ikinci satır `+1`, `1.`, `.5`, `-.5`, `1e5`, ` 1`, `1 `, `1,5`, `--1`, `-`,
`0x1F` → hepsi TEXT, ad `n`.

## quote-doubling
Ad `a"b` → `"a""b"`; sütunlar `say"ı` → `"say""ı"`, `it's` → `"it's"`. [[1, O'Neil], [2, ''], [3, "q"]] →
INTEGER, TEXT; `VALUES (1, 'O''Neil');`, `VALUES (2, '''''');`, `VALUES (3, '"q"');`.

## unicode-names
Ad `ürün tablosu`, sütunlar `fiyat (₺)`, `şehir`, [[12.5, İstanbul]] →
`CREATE TABLE "ürün tablosu" ("fiyat (₺)" REAL, "şehir" TEXT);`,
`INSERT INTO "ürün tablosu" ("fiyat (₺)", "şehir") VALUES (12.5, 'İstanbul');`.
'''

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SC = lambda tablo, ad: {"table": tablo, "table_name": ad}  # noqa: E731
Q = lambda *satirlar: {"sql": "".join(s + "\n" for s in satirlar)}  # noqa: E731
TEK = T(["a"], [["1"]])
N128 = "n" * 128
N_SUT = ["p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
N_DEG = ["+1", "1.", ".5", "-.5", "1e5", " 1", "1 ", "1,5", "--1", "-", "0x1F"]
N_INS = 'INSERT INTO "n" ("p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z") VALUES '


def basari(kimlik, case, covers, oracle, girdi, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": beklenen}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["empty-cells", "integer-column", "quote-doubling", "real-column", "text-column"],
           "integer-column",
           SC(T(["id", "fiyat", "ad"], [["1", "9.5", "O'Neil"], ["2", "", "x"]]), "urun"),
           Q('CREATE TABLE "urun" ("id" INTEGER, "fiyat" REAL, "ad" TEXT);',
             'INSERT INTO "urun" ("id", "fiyat", "ad") VALUES (1, 9.5, \'O\'\'Neil\');',
             'INSERT INTO "urun" ("id", "fiyat", "ad") VALUES (2, NULL, \'x\');')),
    basari("integer-column", "typical", ["integer-column"], "integer-column",
           SC(T(["a", "b"], [["1", "-2"], ["30", "0"]]), "t"),
           Q('CREATE TABLE "t" ("a" INTEGER, "b" INTEGER);',
             'INSERT INTO "t" ("a", "b") VALUES (1, -2);',
             'INSERT INTO "t" ("a", "b") VALUES (30, 0);')),
    basari("real-column", "typical", ["real-column"], "real-column",
           SC(T(["x"], [["3"], ["2.50"], ["-0.125"]]), "olcum"),
           Q('CREATE TABLE "olcum" ("x" REAL);',
             'INSERT INTO "olcum" ("x") VALUES (3);',
             'INSERT INTO "olcum" ("x") VALUES (2.50);',
             'INSERT INTO "olcum" ("x") VALUES (-0.125);')),
    basari("text-column", "typical", ["text-column"], "text-column",
           SC(T(["ad", "kod"], [["Ankara", "12"], ["x y", "A1"]]), "sehir"),
           Q('CREATE TABLE "sehir" ("ad" TEXT, "kod" TEXT);',
             'INSERT INTO "sehir" ("ad", "kod") VALUES (\'Ankara\', \'12\');',
             'INSERT INTO "sehir" ("ad", "kod") VALUES (\'x y\', \'A1\');')),
    # sınırlar
    basari("digits-18", "boundary", ["digit-limit"], "digit-limit",
           SC(T(["a", "b", "c"], [["123456789012345678", "0.123456789012345678",
                                   "123456789012345678.123456789012345678"],
                                  ["-999999999999999999", "-1.5", "1"]]), "d"),
           Q('CREATE TABLE "d" ("a" INTEGER, "b" REAL, "c" REAL);',
             'INSERT INTO "d" ("a", "b", "c") VALUES (123456789012345678, 0.123456789012345678, '
             '123456789012345678.123456789012345678);',
             'INSERT INTO "d" ("a", "b", "c") VALUES (-999999999999999999, -1.5, 1);')),
    basari("digits-19", "boundary", ["digit-limit"], "digit-limit",
           SC(T(["a", "b", "c", "e"], [["1234567890123456789", "0.1234567890123456789", "1234567890123456789.5",
                                        "-1234567890123456789"],
                                       ["1", "2.5", "3", "-1"]]), "d"),
           Q('CREATE TABLE "d" ("a" TEXT, "b" TEXT, "c" TEXT, "e" TEXT);',
             'INSERT INTO "d" ("a", "b", "c", "e") VALUES (\'1234567890123456789\', \'0.1234567890123456789\', '
             '\'1234567890123456789.5\', \'-1234567890123456789\');',
             'INSERT INTO "d" ("a", "b", "c", "e") VALUES (\'1\', \'2.5\', \'3\', \'-1\');')),
    basari("no-rows", "boundary", ["no-rows"], "no-rows", SC(T(["a", "b"], []), "bos"),
           Q('CREATE TABLE "bos" ("a" TEXT, "b" TEXT);')),
    basari("rows-1000", "boundary", ["empty-cells", "row-count"], "row-count",
           SC(T(["n"], [["1"] for _ in range(999)] + [[""]]), "t"),
           Q('CREATE TABLE "t" ("n" INTEGER);', *(['INSERT INTO "t" ("n") VALUES (1);'] * 999),
             'INSERT INTO "t" ("n") VALUES (NULL);')),
    gecersiz("rows-1001", SC(T(["n"], [["1"] for _ in range(1001)]), "t"), ["row-count"]),
    basari("name-one-char", "boundary", ["table-name-length"], "table-name-length", SC(T(["v"], [["-7"]]), "a"),
           Q('CREATE TABLE "a" ("v" INTEGER);', 'INSERT INTO "a" ("v") VALUES (-7);')),
    basari("name-128", "boundary", ["table-name-length"], "table-name-length", SC(TEK, N128),
           Q(f'CREATE TABLE "{N128}" ("a" INTEGER);', f'INSERT INTO "{N128}" ("a") VALUES (1);')),
    gecersiz("name-129", SC(TEK, "n" * 129), ["table-name-length"]),
    # uçlar
    basari("all-empty-column", "edge", ["all-empty-column"], "all-empty-column",
           SC(T(["n", "bos"], [["1", ""], ["2", ""]]), "t"),
           Q('CREATE TABLE "t" ("n" INTEGER, "bos" TEXT);',
             'INSERT INTO "t" ("n", "bos") VALUES (1, NULL);',
             'INSERT INTO "t" ("n", "bos") VALUES (2, NULL);')),
    basari("empty-cells", "edge", ["empty-cells"], "empty-cells",
           SC(T(["i", "s", "w"], [["", "", "5"], ["4", "b", " "]]), "e"),
           Q('CREATE TABLE "e" ("i" INTEGER, "s" TEXT, "w" TEXT);',
             'INSERT INTO "e" ("i", "s", "w") VALUES (NULL, NULL, \'5\');',
             'INSERT INTO "e" ("i", "s", "w") VALUES (4, \'b\', \' \');')),
    basari("leading-zeros", "edge", ["leading-zeros"], "leading-zeros",
           SC(T(["a", "b"], [["007", "00.50"], ["-0", "-0.0"]]), "z"),
           Q('CREATE TABLE "z" ("a" INTEGER, "b" REAL);',
             'INSERT INTO "z" ("a", "b") VALUES (007, 00.50);',
             'INSERT INTO "z" ("a", "b") VALUES (-0, -0.0);')),
    basari("line-breaks", "edge", ["line-breaks"], "line-breaks",
           SC(T(["s", "n"], [["a\nb", "5\n"], ["x", "6"]]), "lb"),
           Q('CREATE TABLE "lb" ("s" TEXT, "n" TEXT);',
             'INSERT INTO "lb" ("s", "n") VALUES (\'a\nb\', \'5\n\');',
             'INSERT INTO "lb" ("s", "n") VALUES (\'x\', \'6\');')),
    basari("non-ascii-digits", "edge", ["non-ascii-digits"], "non-ascii-digits",
           SC(T(["a", "b", "c"], [["1", "2", "3"], ["\u0661\u0662", "\uff11\uff12", "\u00b2"]]), "u"),
           Q('CREATE TABLE "u" ("a" TEXT, "b" TEXT, "c" TEXT);',
             'INSERT INTO "u" ("a", "b", "c") VALUES (\'1\', \'2\', \'3\');',
             'INSERT INTO "u" ("a", "b", "c") VALUES (\'\u0661\u0662\', \'\uff11\uff12\', \'\u00b2\');')),
    basari("number-like-text", "edge", ["number-like-text"], "number-like-text",
           SC(T(N_SUT, [["7"] * 11, N_DEG]), "n"),
           Q('CREATE TABLE "n" ("p" TEXT, "q" TEXT, "r" TEXT, "s" TEXT, "t" TEXT, "u" TEXT, "v" TEXT, "w" TEXT, '
             '"x" TEXT, "y" TEXT, "z" TEXT);',
             N_INS + "('7', '7', '7', '7', '7', '7', '7', '7', '7', '7', '7');",
             N_INS + "('+1', '1.', '.5', '-.5', '1e5', ' 1', '1 ', '1,5', '--1', '-', '0x1F');")),
    basari("quote-doubling", "edge", ["quote-doubling"], "quote-doubling",
           SC(T(['say"ı', "it's"], [["1", "O'Neil"], ["2", "''"], ["3", '"q"']]), 'a"b'),
           Q('CREATE TABLE "a""b" ("say""ı" INTEGER, "it\'s" TEXT);',
             'INSERT INTO "a""b" ("say""ı", "it\'s") VALUES (1, \'O\'\'Neil\');',
             'INSERT INTO "a""b" ("say""ı", "it\'s") VALUES (2, \'\'\'\'\'\');',
             'INSERT INTO "a""b" ("say""ı", "it\'s") VALUES (3, \'"q"\');')),
    basari("unicode-names", "edge", ["unicode-names"], "unicode-names",
           SC(T(["fiyat (₺)", "şehir"], [["12.5", "İstanbul"]]), "ürün tablosu"),
           Q('CREATE TABLE "ürün tablosu" ("fiyat (₺)" REAL, "şehir" TEXT);',
             'INSERT INTO "ürün tablosu" ("fiyat (₺)", "şehir") VALUES (12.5, \'İstanbul\');')),
    # sözleşmedeki geçersizler
    gecersiz("name-empty", SC(TEK, ""), ["table-name-length"]),
    gecersiz("row-short", SC(T(["a", "b"], [["1", "2"], ["3"]]), "t")),
    gecersiz("duplicate-column", SC(T(["a", "a"], [["1", "2"]]), "t")),
    # şema ve alan kuralları
    gecersiz("row-long", SC(T(["a"], [["1", "2"]]), "t")),
    gecersiz("name-nul", SC(TEK, "a\u0000b")),
    gecersiz("name-number", SC(TEK, 5)),
    gecersiz("name-null", SC(TEK, None)),
    gecersiz("cell-number", SC(T(["a"], [[1]]), "t")),
    gecersiz("cell-null", SC(T(["a"], [[None]]), "t")),
    gecersiz("column-empty-name", SC(T([""], [["1"]]), "t")),
    gecersiz("column-not-string", SC(T([1], [["1"]]), "t")),
    gecersiz("columns-empty", SC(T([], []), "t")),
    gecersiz("rows-not-array", SC({"columns": ["a"], "rows": "1"}, "t")),
    gecersiz("table-not-object", SC([["a"]], "t")),
    gecersiz("table-extra-field", SC({"columns": ["a"], "rows": [], "name": "x"}, "t")),
    gecersiz("missing-table", {"table_name": "t"}),
    gecersiz("missing-table-name", {"table": TEK}),
    gecersiz("extra-field", {**SC(TEK, "t"), "dialect": "sqlite"}),
]
