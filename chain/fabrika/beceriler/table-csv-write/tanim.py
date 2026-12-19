from fabrika.sema import TABLO

AD = "table-csv-write"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Write the shared table as CSV text with an explicit delimiter and line ending, header row first, "
            "quoting only the fields that need it; the reverse of csv-table-read.")
GOVDE = (
    "Ortak tabloyu CSV metnine yazar (csv-table-read'in tersi): ilk satır başlık adları, ardından satırlar "
    "sırasıyla. Her satır seçilen satır sonuyla biter, son satır dahil.\n\n"
    "Girdi: `table`, `delimiter` (`,`, `;` ya da sekme) ve `line_ending` (`lf` ya da `crlf`); üçü de zorunlu, "
    "başka alan yok.\n\n"
    "Bir alan (başlık adı da) şu durumlarda çift tırnak içine alınır: ayracı, `\"`, LF ya da CR içeriyorsa; boşsa "
    "ve tablo tek sütunluysa (boş satırla karışmasın diye); başında ya da sonunda boşluk (U+0020) ya da sekme "
    "varsa. Tırnak içinde `\"` iki kez yazılır; alan içindeki LF ve CR aynen kalır. Öteki alanlar aynen yazılır "
    "(seçilmemiş ayraçlar, ortadaki boşluk, U+00A0 gibi başka boşluklar ve ASCII dışı karakterler tırnaksız).\n\n"
    "BOM yazılmaz. Satırsız tablo yalnız başlık satırını verir. Kurala uymayan tek bir alan, satır ya da hücre "
    "bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "delimiter", "line_ending"],
    "description": "Tablo, açık ayraç (`,`, `;`, sekme) ve satır sonu (`lf`, `crlf`).",
    "properties": {
        "table": TABLO,
        "delimiter": {"enum": [",", ";", "\t"]},
        "line_ending": {"enum": ["lf", "crlf"]},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["csv_text"],
                "properties": {"csv_text": {"type": "string",
                                            "description": "Başlık + satırlar; her satır seçilen satır sonuyla biter."}}}
BOLUMLER = ["comma", "crlf", "lf", "semicolon", "tab"]
SINIRLAR = ["no-rows", "single-column"]
UCLAR = ["cr-lf-in-field", "delimiter-in-field", "empty-field", "foreign-delimiter", "header-quoting",
         "inner-space-tab", "leading-trailing-space", "non-ascii", "other-whitespace", "quote-in-field"]
KAPSAM = {
    "comma": "Virgül ayraç (sözleşme örneği 1 dahil).",
    "crlf": "CRLF satır sonu; son satır da CRLF ile biter.",
    "lf": "LF satır sonu; son satır da LF ile biter.",
    "semicolon": "Noktalı virgül ayraç (sözleşme örneği 2 dahil).",
    "tab": "Sekme ayraç.",
    "no-rows": "Satırsız tablo yalnız başlık satırı ve satır sonu verir (çok ve tek sütun).",
    "single-column": "Tek sütunda boş alan `\"\"` yazılır; hemen dışı iki sütunda boş alan tırnaksızdır.",
    "cr-lf-in-field": "LF, CR ya da CRLF içeren alan tırnaklanır, içerik aynen kalır (satır sonu seçiminden "
                      "bağımsız).",
    "delimiter-in-field": "Seçili ayracı içeren alan tırnaklanır.",
    "empty-field": "Çok sütunlu tabloda boş alan hiçbir şey yazmaz (`c,`).",
    "foreign-delimiter": "Seçilmemiş ayraç karakteri (`;` ayraçta `,`, sekme ayraçta `;`) tırnaklatmaz.",
    "header-quoting": "Başlık adları da aynı tırnak kuralıyla yazılır.",
    "inner-space-tab": "Ortadaki boşluk ya da (ayraç değilken) sekme tırnaklatmaz.",
    "leading-trailing-space": "Başta ya da sonda U+0020 ya da sekme olan alan tırnaklanır; yalnız boşluk da.",
    "non-ascii": "ASCII dışı karakterler UTF-8, tırnaksız.",
    "other-whitespace": "U+00A0, U+2003, U+3000 boşluk sayılmaz, tırnaklatmaz.",
    "quote-in-field": "`\"` içeren alan tırnaklanır, `\"` iki kez yazılır.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "delimiter-pipe"
OGRETI = ("CSV yazımı RFC 4180 tırnak kuralını izler ve yalnız gerektiğinde tırnaklar: ayraç, tırnak, satır sonu "
          "karakteri, baştaki ya da sondaki boşluk/sekme, ve tek sütunlu tabloda boş alan. Ayraç ve satır sonu "
          "tahmin edilmez, girdide verilir; son satır da satır sonuyla biter.")
KAYNAK = ("CSV biçimi: RFC 4180 (Common Format and MIME Type for Comma-Separated Values (CSV) Files), §2 kural 1–7 "
          "(satır sonu, başlık, tırnaklı alan, `\"\"` kaçışı); ayraç ve satır sonu seçimi ile boşluk ve tek sütun "
          "tırnak kuralları sözleşmenin eklemesidir. Beklenen metinler beceri koşusundan önce elle, alan alan "
          "yazıldı; karalamada standart kütüphane `csv` modülüyle geri okunarak karşı sınandı. Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı: her alan tırnak koşullarıyla (ayraç, `"`, LF, CR; tek sütunda boş; başta/sonda U+0020 ya da sekme)
denetlendi; koşul varsa `"` + içerik (`"` → `""`) + `"`, yoksa içerik aynen. Satırlar seçilen ayraçla birleşir,
her satır seçilen satır sonuyla biter. Aşağıda `\n` LF, `\r` CR, `\t` sekmedir.

Varsayımlar: yok. Sözleşmede açık olmayan nokta (U+FEFF ile başlayan ilk başlık adı) için vektör yok.

## comma
Sözleşme örneği 1: `ad,not\n"a,b","x""y"\nc,\n`.

## crlf
[hat, tarih, dk], [[H1, 2026-12-01, 480]], `,`, crlf → `hat,tarih,dk\r\nH1,2026-12-01,480\r\n`.

## lf
Sözleşme örneği 1 ve semicolon vektörü LF ile biter.

## semicolon
Sözleşme örneği 2: [v], [[""]], `;`, crlf → `v\r\n""\r\n`.
[urun, miktar], [[A, 2,5], [B, 10]], `;`, lf → `urun;miktar\nA;2,5\nB;10\n`.

## tab
[kod, ad], [[01, vida], [a;b, x,y]], sekme, lf → `kod\tad\n01\tvida\na;b\tx,y\n`.
[a, b], [[a\tb, c]], sekme, crlf → `a\tb\r\n"a\tb"\tc\r\n`.

## no-rows
[a, b], rows [], `,`, lf → `a,b\n`. [v], rows [], `;`, crlf → `v\r\n`.

## single-column
[v], [[""], [a], [" "], [x"y]], `,`, lf → `v\n""\na\n" "\n"x""y"\n`.
Hemen dışı: [a, b], [["", ""], ["", x]], `,`, lf → `a,b\n,\n,x\n`.

## cr-lf-in-field
[a, b, c], [[a\nb, c\rd, e\r\nf]], `,`, crlf → `a,b,c\r\n"a\nb","c\rd","e\r\nf"\r\n`.

## delimiter-in-field
Sözleşme örneği 1: `a,b` → `"a,b"`.

## empty-field
Sözleşme örneği 1: `c,`.

## foreign-delimiter
semicolon ve tab vektörleri: `2,5`, `a;b`, `x,y` tırnaksız.

## header-quoting
Başlık [a,b, q", ` s`, ok], [[1, 2, 3, 4]], `,`, lf → `"a,b","q"""," s",ok\n1,2,3,4\n`.

## inner-space-tab
[s], [[a b], [x\ty]], `;`, lf → `s\na b\nx\ty\n`.

## leading-trailing-space
[s], [[` a`], [`b `], [\tc], [d\t], [` `]], `;`, lf → `s\n" a"\n"b "\n"\tc"\n"d\t"\n" "\n`.

## non-ascii
[şehir, not], [[İstanbul, 日本 😀]], `,`, lf → `şehir,not\nİstanbul,日本 😀\n`.

## other-whitespace
[s], [[U+00A0 x], [x U+3000], [U+2003]], `,`, lf → aynı metinler tırnaksız.

## quote-in-field
Sözleşme örneği 1: `x"y` → `"x""y"`. [s], [[`"`], [`""`]], `,`, lf → `s\n""""\n""""""\n`.
'''

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CW = lambda tablo, ayrac, son: {"table": tablo, "delimiter": ayrac, "line_ending": son}  # noqa: E731
C = lambda metin: {"csv_text": metin}  # noqa: E731
TEK = T(["a"], [["1"]])


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["comma", "delimiter-in-field", "empty-field", "lf",
                                                   "quote-in-field"],
     "oracle": "comma",
     "input": CW(T(["ad", "not"], [["a,b", "x\"y"], ["c", ""]]), ",", "lf"),
     "expected": C('ad,not\n"a,b","x""y"\nc,\n')},
    {"id": "ornek-single-column", "case": "typical", "covers": ["crlf", "semicolon", "single-column"],
     "oracle": "semicolon",
     "input": CW(T(["v"], [[""]]), ";", "crlf"), "expected": C('v\r\n""\r\n')},
    {"id": "comma-crlf", "case": "typical", "covers": ["comma", "crlf"], "oracle": "crlf",
     "input": CW(T(["hat", "tarih", "dk"], [["H1", "2026-12-01", "480"]]), ",", "crlf"),
     "expected": C("hat,tarih,dk\r\nH1,2026-12-01,480\r\n")},
    {"id": "semicolon-lf", "case": "typical", "covers": ["foreign-delimiter", "lf", "semicolon"],
     "oracle": "semicolon",
     "input": CW(T(["urun", "miktar"], [["A", "2,5"], ["B", "10"]]), ";", "lf"),
     "expected": C("urun;miktar\nA;2,5\nB;10\n")},
    {"id": "tab-lf", "case": "typical", "covers": ["foreign-delimiter", "lf", "tab"], "oracle": "tab",
     "input": CW(T(["kod", "ad"], [["01", "vida"], ["a;b", "x,y"]]), "\t", "lf"),
     "expected": C("kod\tad\n01\tvida\na;b\tx,y\n")},
    {"id": "tab-in-field", "case": "typical", "covers": ["crlf", "delimiter-in-field", "tab"], "oracle": "tab",
     "input": CW(T(["a", "b"], [["a\tb", "c"]]), "\t", "crlf"),
     "expected": C('a\tb\r\n"a\tb"\tc\r\n')},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CW(T(["a", "b"], []), ",", "lf"), "expected": C("a,b\n")},
    {"id": "no-rows-single-column", "case": "boundary", "covers": ["no-rows", "single-column"], "oracle": "no-rows",
     "input": CW(T(["v"], []), ";", "crlf"), "expected": C("v\r\n")},
    {"id": "single-column", "case": "boundary", "covers": ["quote-in-field", "single-column"],
     "oracle": "single-column",
     "input": CW(T(["v"], [[""], ["a"], [" "], ["x\"y"]]), ",", "lf"),
     "expected": C('v\n""\na\n" "\n"x""y"\n')},
    {"id": "two-columns-empty", "case": "boundary", "covers": ["empty-field", "single-column"],
     "oracle": "single-column",
     "input": CW(T(["a", "b"], [["", ""], ["", "x"]]), ",", "lf"), "expected": C("a,b\n,\n,x\n")},
    # uçlar
    {"id": "cr-lf-in-field", "case": "edge", "covers": ["cr-lf-in-field"], "oracle": "cr-lf-in-field",
     "input": CW(T(["a", "b", "c"], [["a\nb", "c\rd", "e\r\nf"]]), ",", "crlf"),
     "expected": C('a,b,c\r\n"a\nb","c\rd","e\r\nf"\r\n')},
    {"id": "header-quoting", "case": "edge", "covers": ["header-quoting"], "oracle": "header-quoting",
     "input": CW(T(["a,b", "q\"", " s", "ok"], [["1", "2", "3", "4"]]), ",", "lf"),
     "expected": C('"a,b","q"""," s",ok\n1,2,3,4\n')},
    {"id": "inner-space-tab", "case": "edge", "covers": ["inner-space-tab"], "oracle": "inner-space-tab",
     "input": CW(T(["s"], [["a b"], ["x\ty"]]), ";", "lf"), "expected": C("s\na b\nx\ty\n")},
    {"id": "leading-trailing-space", "case": "edge", "covers": ["leading-trailing-space"],
     "oracle": "leading-trailing-space",
     "input": CW(T(["s"], [[" a"], ["b "], ["\tc"], ["d\t"], [" "]]), ";", "lf"),
     "expected": C('s\n" a"\n"b "\n"\tc"\n"d\t"\n" "\n')},
    {"id": "non-ascii", "case": "edge", "covers": ["non-ascii"], "oracle": "non-ascii",
     "input": CW(T(["şehir", "not"], [["İstanbul", "日本 \U0001F600"]]), ",", "lf"),
     "expected": C("şehir,not\nİstanbul,日本 \U0001F600\n")},
    {"id": "other-whitespace", "case": "edge", "covers": ["other-whitespace"], "oracle": "other-whitespace",
     "input": CW(T(["s"], [["\u00a0x"], ["x\u3000"], ["\u2003"]]), ",", "lf"),
     "expected": C("s\n\u00a0x\nx\u3000\n\u2003\n")},
    {"id": "quote-only", "case": "edge", "covers": ["quote-in-field"], "oracle": "quote-in-field",
     "input": CW(T(["s"], [["\""], ["\"\""]]), ",", "lf"), "expected": C('s\n""""\n""""""\n')},
    # sözleşmedeki geçersizler
    gecersiz("delimiter-pipe", CW(TEK, "|", "lf")),
    gecersiz("delimiter-empty", CW(TEK, "", "lf")),
    gecersiz("delimiter-two-chars", CW(TEK, ",,", "lf")),
    gecersiz("line-ending-cr", CW(TEK, ",", "cr")),
    gecersiz("line-ending-upper", CW(TEK, ",", "CRLF")),
    gecersiz("line-ending-literal", CW(TEK, ",", "\n")),
    gecersiz("table-row-width", CW(T(["a", "b"], [["1", "2"], ["3"]]), ",", "lf")),
    gecersiz("table-cell-not-string", CW(T(["a"], [[None]]), ",", "lf")),
    gecersiz("table-duplicate-columns", CW(T(["a", "a"], [["1", "2"]]), ",", "lf")),
    gecersiz("table-empty-column-name", CW(T(["", "b"], [["1", "2"]]), ",", "lf")),
    gecersiz("table-no-columns", CW(T([], []), ",", "lf")),
    gecersiz("missing-line-ending", {"table": TEK, "delimiter": ","}),
    gecersiz("missing-table", {"delimiter": ",", "line_ending": "lf"}),
    gecersiz("extra-field", {**CW(TEK, ",", "lf"), "quote_all": False}),
]
