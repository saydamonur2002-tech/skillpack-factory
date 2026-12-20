from fabrika.sema import SUTUN_ADI, TABLO

AD = "table-markdown-write"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Write the shared table as a GitHub Flavored Markdown table with optional per-column alignment, "
            "escaping backslash and pipe and turning line breaks into <br>, without padding.")
GOVDE = (
    "Ortak tabloyu GitHub Flavored Markdown (GFM) tablo metnine yazar: başlık satırı, hizalama satırı, sonra veri "
    "satırları sırasıyla.\n\n"
    "Girdi: `table` ve `align` (nesne; boş olabilir; anahtarları tabloda bulunan sütun adları, harf duyarlı ve "
    "kırpmasız; değerleri `left`, `center` ya da `right`); ikisi de zorunlu, başka alan yok.\n\n"
    "Her satır `| ` ile başlar, hücreler ` | ` ile ayrılır, ` |` ile biter ve `\\n` ile sonlanır (son satır dahil). "
    "Hizalama satırında her sütun: hizasız `---`, `left` `:---`, `center` `:---:`, `right` `---:`.\n\n"
    "Hücre ve başlık kaçırma: `\\` → `\\\\`, `|` → `\\|`; LF, CR ya da CRLF → `<br>` (CRLF tek `<br>`, LF+CR iki). "
    "Başka değişiklik yoktur: dolgu, sütun genişliği eşitleme, kırpma ya da başka Markdown kaçırma yapılmaz. Boş "
    "hücre `|  |` gibi iki boşlukla görünür. Satırsız tablo yalnız başlık ve hizalama satırını verir. Kurala "
    "uymayan tek bir alan, satır ya da hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "align"],
    "description": "Tablo ve sütun adına göre hizalama (boş nesne olabilir; değer left, center, right).",
    "properties": {
        "table": TABLO,
        "align": {"type": "object", "propertyNames": SUTUN_ADI,
                  "additionalProperties": {"enum": ["left", "center", "right"]}},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["markdown_text"],
                "properties": {"markdown_text": {"type": "string",
                                                 "description": "GFM tablo; her satır LF ile biter."}}}
BOLUMLER = ["aligned", "unaligned"]
SINIRLAR = ["no-rows", "single-column"]
UCLAR = ["backslash-pipe", "empty-cell", "header-escape", "line-breaks", "names-exact", "no-padding", "non-ascii",
         "other-markup-untouched"]
KAPSAM = {
    "aligned": "`left`, `center`, `right` ve hizasız sütunlar birlikte (sözleşme örneği dahil).",
    "unaligned": "`align` boş nesne: bütün sütunlar `---`.",
    "no-rows": "Satırsız tablo yalnız başlık ve hizalama satırı.",
    "single-column": "Tek sütunlu tablo: `| v |`, `| :---: |`, boş hücre `|  |`.",
    "backslash-pipe": "`\\` → `\\\\`, `|` → `\\|`; `\\|` dizisi `\\\\\\|` olur.",
    "empty-cell": "Boş hücre iki boşluk (`|  |`), yalnız boşluk olan hücre üç boşluk.",
    "header-escape": "Başlık adları hücre kuralıyla kaçırılır; `align` anahtarı ham addır.",
    "line-breaks": "LF, CR, CRLF tek `<br>`; LF+CR ve CR+CRLF iki `<br>`.",
    "names-exact": "`align` anahtarı harf duyarlı: `A` ile `a` ayrı sütun; tabloda olmayan ` a` INVALID_INPUT.",
    "no-padding": "Farklı uzunlukta hücreler dolgusuz; baştaki ve sondaki boşluk korunur.",
    "non-ascii": "Türkçe, CJK ve emoji aynen.",
    "other-markup-untouched": "`*`, `` ` ``, `<`, `&`, `<br>`, `---`, `:` gibi karakterler kaçırılmaz.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "align-justify"
OGRETI = ("Tablo GFM satırlarına dolgu yapılmadan yazılır: her hücre `| ` ile ` |` arasında, yalnız ters bölü, dikey "
          "çizgi ve satır sonları değiştirilir. Hizalama yalnız ayraç satırını etkiler; hizası verilmeyen sütun "
          "`---` alır.")
KAYNAK = ("Tablo sözdizimi: GitHub Flavored Markdown Spec 0.29-gfm, Tables (extension) bölümü (başlık satırı, "
          "ayraç satırı ve `:` ile hizalama, hücre içinde `\\|` kaçışı). `\\` kaçırma ve `<br>` dönüşümü sözleşmenin "
          "kuralıdır. Beklenen metinler beceri koşusundan önce elle, hücre hücre yazıldı; karalamada ayrı bir küçük "
          "yazıcıyla karşı sınandı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı: her hücrede önce `\` → `\\`, sonra `|` → `\|`, sonra CRLF, LF, CR sırayla soldan `<br>` olur; satır
`| ` + hücreler ` | ` ile + ` |` + LF. Aşağıda `\n` LF'dir (markdown_text içinde gerçek LF).

Varsayımlar: yok.

## aligned
Sözleşme örneği: `| ad | tutar |\n| --- | ---: |\n| a\|b | 10 |\n| c<br>d |  |\n`.
[a, b, c, d], align {b: left, c: center, d: right}, [[1, 2, 3, 4]] →
`| a | b | c | d |\n| --- | :--- | :---: | ---: |\n| 1 | 2 | 3 | 4 |\n`.

## unaligned
[x, y], align {}, [[1, 2], [3, 4]] → `| x | y |\n| --- | --- |\n| 1 | 2 |\n| 3 | 4 |\n`.

## no-rows
[a, b], rows [], align {b: right} → `| a | b |\n| --- | ---: |\n`.

## single-column
[v], align {v: center}, [[x], [""]] → `| v |\n| :---: |\n| x |\n|  |\n`.

## backslash-pipe
[s], align {}, hücreler `a\b`, `a|b|c`, `\|`, `||` → satırlar `| a\\b |`, `| a\|b\|c |`, `| \\\| |`, `| \|\| |`.

## empty-cell
[a, b], align {}, [["", ""], [" ", "x"]] → `|  |  |` ve `|   | x |`.

## header-escape
Başlıklar [a|b, c\d, e LF f], align {a|b: right}, [[1, 2, 3]] →
`| a\|b | c\\d | e<br>f |\n| ---: | --- | --- |\n| 1 | 2 | 3 |\n`.

## line-breaks
[s], align {}, hücreler a LF b, a CR b, a CRLF b, a LF CR b, LF, a CR CRLF b →
`a<br>b`, `a<br>b`, `a<br>b`, `a<br><br>b`, `<br>`, `a<br><br>b`.

## names-exact
[a, A], align {A: center}, [[1, 2]] → `| a | A |\n| --- | :---: |\n| 1 | 2 |\n`. align {` a`: left} tablo [a]
→ INVALID_INPUT.

## no-padding
[kisa, uzun], align {}, [[` x `, uzun-bir-hucre], [y, z]] → `|  x  | uzun-bir-hucre |` ve `| y | z |`.

## non-ascii
[şehir, not], align {not: left}, [[İstanbul, 日本 😀]] → `| şehir | not |\n| --- | :--- |\n| İstanbul | 日本 😀 |\n`.

## other-markup-untouched
[s], align {}, hücreler `*b*`, `` `c` ``, `<i>&amp;`, `<br>`, `---`, `:` → aynen.
'''

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
MW = lambda tablo, hiza: {"table": tablo, "align": hiza}  # noqa: E731
M = lambda *satirlar: {"markdown_text": "".join(s + "\n" for s in satirlar)}  # noqa: E731
TEK = T(["a"], [["1"]])


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["aligned", "backslash-pipe", "empty-cell", "line-breaks"],
     "oracle": "aligned",
     "input": MW(T(["ad", "tutar"], [["a|b", "10"], ["c\nd", ""]]), {"tutar": "right"}),
     "expected": M("| ad | tutar |", "| --- | ---: |", "| a\\|b | 10 |", "| c<br>d |  |")},
    {"id": "aligned-all", "case": "typical", "covers": ["aligned"], "oracle": "aligned",
     "input": MW(T(["a", "b", "c", "d"], [["1", "2", "3", "4"]]), {"b": "left", "c": "center", "d": "right"}),
     "expected": M("| a | b | c | d |", "| --- | :--- | :---: | ---: |", "| 1 | 2 | 3 | 4 |")},
    {"id": "unaligned", "case": "typical", "covers": ["unaligned"], "oracle": "unaligned",
     "input": MW(T(["x", "y"], [["1", "2"], ["3", "4"]]), {}),
     "expected": M("| x | y |", "| --- | --- |", "| 1 | 2 |", "| 3 | 4 |")},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": MW(T(["a", "b"], []), {"b": "right"}), "expected": M("| a | b |", "| --- | ---: |")},
    gecersiz("no-rows-unknown-align", MW(T(["a", "b"], []), {"c": "left"}), ["no-rows"]),
    {"id": "single-column", "case": "boundary", "covers": ["empty-cell", "single-column"], "oracle": "single-column",
     "input": MW(T(["v"], [["x"], [""]]), {"v": "center"}), "expected": M("| v |", "| :---: |", "| x |", "|  |")},
    # uçlar
    {"id": "backslash-pipe", "case": "edge", "covers": ["backslash-pipe"], "oracle": "backslash-pipe",
     "input": MW(T(["s"], [["a\\b"], ["a|b|c"], ["\\|"], ["||"]]), {}),
     "expected": M("| s |", "| --- |", "| a\\\\b |", "| a\\|b\\|c |", "| \\\\\\| |", "| \\|\\| |")},
    {"id": "empty-cell", "case": "edge", "covers": ["empty-cell"], "oracle": "empty-cell",
     "input": MW(T(["a", "b"], [["", ""], [" ", "x"]]), {}),
     "expected": M("| a | b |", "| --- | --- |", "|  |  |", "|   | x |")},
    {"id": "header-escape", "case": "edge", "covers": ["header-escape"], "oracle": "header-escape",
     "input": MW(T(["a|b", "c\\d", "e\nf"], [["1", "2", "3"]]), {"a|b": "right"}),
     "expected": M("| a\\|b | c\\\\d | e<br>f |", "| ---: | --- | --- |", "| 1 | 2 | 3 |")},
    {"id": "line-breaks", "case": "edge", "covers": ["line-breaks"], "oracle": "line-breaks",
     "input": MW(T(["s"], [["a\nb"], ["a\rb"], ["a\r\nb"], ["a\n\rb"], ["\n"], ["a\r\r\nb"]]), {}),
     "expected": M("| s |", "| --- |", "| a<br>b |", "| a<br>b |", "| a<br>b |", "| a<br><br>b |", "| <br> |",
                   "| a<br><br>b |")},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": MW(T(["a", "A"], [["1", "2"]]), {"A": "center"}),
     "expected": M("| a | A |", "| --- | :---: |", "| 1 | 2 |")},
    gecersiz("align-name-not-trimmed", MW(TEK, {" a": "left"}), ["names-exact"]),
    gecersiz("align-name-case", MW(TEK, {"A": "left"}), ["names-exact"]),
    {"id": "no-padding", "case": "edge", "covers": ["no-padding"], "oracle": "no-padding",
     "input": MW(T(["kisa", "uzun"], [[" x ", "uzun-bir-hucre"], ["y", "z"]]), {}),
     "expected": M("| kisa | uzun |", "| --- | --- |", "|  x  | uzun-bir-hucre |", "| y | z |")},
    {"id": "non-ascii", "case": "edge", "covers": ["non-ascii"], "oracle": "non-ascii",
     "input": MW(T(["şehir", "not"], [["İstanbul", "日本 \U0001F600"]]), {"not": "left"}),
     "expected": M("| şehir | not |", "| --- | :--- |", "| İstanbul | 日本 \U0001F600 |")},
    {"id": "other-markup-untouched", "case": "edge", "covers": ["other-markup-untouched"],
     "oracle": "other-markup-untouched",
     "input": MW(T(["s"], [["*b*"], ["`c`"], ["<i>&amp;"], ["<br>"], ["---"], [":"]]), {}),
     "expected": M("| s |", "| --- |", "| *b* |", "| `c` |", "| <i>&amp; |", "| <br> |", "| --- |", "| : |")},
    # sözleşmedeki geçersizler
    gecersiz("align-justify", MW(T(["a", "b"], [["1", "2"]]), {"b": "justify"})),
    gecersiz("align-unknown-column", MW(TEK, {"z": "left"})),
    gecersiz("align-value-case", MW(TEK, {"a": "Left"})),
    gecersiz("align-value-number", MW(TEK, {"a": 1})),
    gecersiz("align-not-object", MW(TEK, ["a"])),
    gecersiz("align-null", MW(TEK, None)),
    gecersiz("table-row-width", MW(T(["a", "b"], [["1", "2"], ["3"]]), {})),
    gecersiz("table-cell-not-string", MW(T(["a"], [[True]]), {})),
    gecersiz("table-duplicate-columns", MW(T(["a", "a"], [["1", "2"]]), {})),
    gecersiz("table-no-columns", MW(T([], []), {})),
    gecersiz("missing-align", {"table": TEK}),
    gecersiz("missing-table", {"align": {}}),
    gecersiz("extra-field", {**MW(TEK, {}), "pad": True}),
]
