"""KUDÜS: regex-test 0.1.0 test tanımı.

Beklenenler beceri koşusundan önce, Python 3.12 `re` belgesindeki yazılı kurallardan (sözdizimi, `finditer`
sırası, boş eşleşme kuralı, `$`, bayraklar, Unicode sınıfları) elle, konum konum sayılarak yazıldı. Karalamada
ayrıca Python 3.12.3 `re` ile karşılaştırıldı; bu aynı kitaplık olduğundan bağımsız kanıt sayılmaz, yalnız
yazım ve sayım hatası denetimidir. Geçersiz vektörlerin hepsi `sozlesme` oracle'ıdır.
"""

AD = "regex-test"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply a Python 3.12 regular expression with optional ignorecase, multiline and dotall flags to a text "
            "and list every finditer match with code point offsets and numbered groups, null for groups that did not "
            "take part, up to 1000 matches.")
GOVDE = (
    "Düzenli ifadeyi metne uygular ve bütün eşleşmeleri gruplarıyla verir. Kaynak: Python 3.12 `re` modülü "
    "sözdizimi ve davranışı.\n\n"
    "Girdi: `pattern` (1–1000 karakter), `text` (metin), `flags` (`ignorecase`, `multiline`, `dotall`; üçü de "
    "mantıksal ve zorunlu); hepsi zorunlu, başka alan yok.\n\n"
    "Desen Python 3.12 `re.compile(pattern, bayraklar)` ile derlenir (Unicode kipi; `re.IGNORECASE`, "
    "`re.MULTILINE`, `re.DOTALL` yalnız istenirse). Derlenemeyen desen geçersizdir.\n\n"
    "Eşleşmeler `finditer` sırasıyla (soldan sağa, örtüşmesiz, boş eşleşmeler dahil). En çok 1000 eşleşme yazılır; "
    "daha çoksa `truncated` doğrudur. Her eşleşme: `match` eşleşen metin; `start`, `end` kod noktası konumları; "
    "`groups` numaralı grupların listesi (katılmayan grup `null`).\n\n"
    "Süre: aşırı geri izleme yapan desenler künyedeki süre sınırına takılabilir.")
BAYRAK = {"type": "boolean"}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["pattern", "text", "flags"],
    "description": "Python 3.12 re deseni, aranacak metin ve üç bayrak.",
    "properties": {
        "pattern": {"type": "string", "minLength": 1, "maxLength": 1000},
        "text": {"type": "string"},
        "flags": {"type": "object", "additionalProperties": False, "required": ["ignorecase", "multiline", "dotall"],
                  "properties": {"ignorecase": BAYRAK, "multiline": BAYRAK, "dotall": BAYRAK}},
    },
}
SAYI = {"type": "integer", "minimum": 0}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["matches", "truncated"],
    "description": "finditer sırasıyla en çok 1000 eşleşme; konumlar kod noktası.",
    "properties": {
        "matches": {"type": "array", "maxItems": 1000, "items": {
            "type": "object", "additionalProperties": False, "required": ["match", "start", "end", "groups"],
            "properties": {"match": {"type": "string"}, "start": SAYI, "end": SAYI,
                           "groups": {"type": "array", "items": {"type": ["string", "null"]}}}}},
        "truncated": {"type": "boolean"},
    },
}
BOLUMLER = ["capture-groups", "multiple-matches", "no-match"]
SINIRLAR = ["empty-text", "match-limit", "pattern-length"]
UCLAR = ["backreference", "code-point-offsets", "combined-flags", "dollar-final-newline", "dotall",
         "empty-group-vs-null", "empty-match", "ignorecase", "inline-flags", "leftmost-first", "lookaround",
         "multiline", "non-overlapping", "non-participating-group", "repeated-group-last", "unicode-classes"]
KAPSAM = {
    "capture-groups": "Numaralı ve adlı gruplar sırayla, yakalamayan `(?:...)` listede yok; sözleşme örneği.",
    "multiple-matches": "Düz metin deseni birden çok yerde.",
    "no-match": "Eşleşme yoksa boş liste, `truncated` yanlış.",
    "pattern-length": "1 karakterlik (`.`) ve 1000 karakterlik desen; 1001 ve boş desen geçersiz.",
    "match-limit": "Tam 1000 eşleşme `truncated` yanlış; 1001 eşleşmede ilk 1000 ve `truncated` doğru; boş "
                   "eşleşmeler de sayılır.",
    "empty-text": "Boş metinde boş eşleşme ve katılmayan grup.",
    "empty-match": "Boş eşleşmeler listede; boş olmayan eşleşmenin hemen ardından boş eşleşme (Python 3.7+ kuralı); "
                   "`$` iki boş eşleşme.",
    "dollar-final-newline": "`$` bayraksız metin sonunda ve sondaki LF'den hemen önce eşleşir, ortadaki LF'den önce "
                            "eşleşmez.",
    "non-participating-group": "Katılmayan grup `null`; iç içe isteğe bağlı gruplar.",
    "empty-group-vs-null": "Boş dizgiyle katılan grup `\"\"`, katılmayan `null`.",
    "repeated-group-last": "Yinelenen grupta son yakalama kalır.",
    "lookaround": "İleri bakışta yakalanan grup boş eşleşmeyle gelir; geri bakış eşleşmeye girmez.",
    "backreference": "`\\1` geri başvurusu.",
    "ignorecase": "`ignorecase` ASCII ve Türkçe Ç/ç basit büyük-küçük eşlemesi; bayrak kapalıyken eşleşmez.",
    "inline-flags": "Desen başında `(?i)` bayraklar kapalıyken de geçerli; ortada genel bayrak derlenmez.",
    "multiline": "`multiline` ile `^` ve `$` her satırda.",
    "dotall": "`dotall` ile `.` LF'yi de eşler; kapalıyken eşlemez.",
    "combined-flags": "Üç bayrak birlikte.",
    "code-point-offsets": "Konumlar kod noktasıdır (U+1F600 bir konum, UTF-16'daki gibi iki değil).",
    "unicode-classes": "Unicode kipi: `\\d` Arap-Hint ve tam genişlik rakamı, `\\w` ç ve alt çizgi.",
    "non-overlapping": "Eşleşmeler örtüşmez.",
    "leftmost-first": "Seçenekte soldaki dal önce (`a|ab`), tembel ve açgözlü niceleyici.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "unbalanced-paren"
OGRETI = ("Desen Python 3.12 `re` ile derlenir ve `finditer` sırasıyla uygulanır: soldan sağa, örtüşmesiz, boş "
          "eşleşmeler dahil; boş olmayan bir eşleşmenin hemen ardından boş eşleşme gelebilir. Konumlar kod "
          "noktasıdır. Katılmayan grup `null`, boş dizgiyle katılan grup `\"\"`dir. 1000 eşleşmeden sonrası "
          "yazılmaz, `truncated` doğru olur.")
KAYNAK = (
    "Özgün kural (sözleşme): Python 3.12 `re` modülü belgesi (Regular expression syntax; Module contents: finditer, "
    "IGNORECASE, MULTILINE, DOTALL; 3.7 boş eşleşme değişikliği; 3.11 genel satır içi bayrak kuralı). "
    "Doğruluk düzeyi `bagimsiz`: beklenen değerlerin hepsi beceri koşusundan önce bu yazılı kurallardan elle, konum "
    "konum sayılarak yazıldı (standart §7.1, kaynağı gösterilmiş elle hesap). Python `re` kitaplığı beklenen "
    "üretmekte kullanılmadı; yalnız yazımdan sonra yazım/sayım hatası denetimi için Python 3.12.3 `re` ile "
    "karşılaştırıldı ve bu karşılaştırma bağımsız kanıt sayılmaz. Belgede yazılı olmayan, yalnız CPython `sre` "
    "uygulamasının belirlediği davranışlar (Unicode tam büyük-küçük katlama, ör. K/U+212A, ſ/U+017F; yinelenen "
    "dış grupta önceki turda yakalanan iç grubun korunması; aşırı geri izlemede süre) kapsam kimliği yapılmadı.")


def F(i=False, m=False, s=False):
    return {"ignorecase": i, "multiline": m, "dotall": s}


def M(metin, bas, son, *gruplar):
    return {"match": metin, "start": bas, "end": son, "groups": list(gruplar)}


BIN_A = [M("a", i, i + 1) for i in range(1000)]
BIN_BOS = [M("", i, i) for i in range(1000)]

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle sayıldı. Gösterim: (match, start, end, groups). Konumlar kod noktası, 0'dan. Bayraklar: I ignorecase,
M multiline, S dotall; yazılmamışsa hepsi kapalı. `\n` LF.

Kurallar (Python 3.12 re belgesi): finditer soldan sağa, örtüşmesiz; boş eşleşme dahildir ve bir önceki boş
olmayan eşleşmenin bittiği yerde başlayabilir (3.7). `$` metin sonunda ve sondaki LF'den hemen önce; M ile her LF'den
önce. `^` M ile her LF'den sonra. Unicode kipinde `\d` Unicode Nd, `\w` harf, rakam ve `_`. Seçenek soldan sağa denenir.

## capture-groups
`(\d+)-(x)?` / `12- 7-x` (sözleşme) → ("12-", 0, 3, ["12", null]), ("7-x", 4, 7, ["7", "x"]).
`(?P<year>\d{4})-(\d{2})(?:-(\d{2}))?` / `2026-12-19 and 2027-01`: `2026-12-19` 0–10, ` and ` 10–15, `2027-01` 15–22 →
("2026-12-19", 0, 10, ["2026", "12", "19"]), ("2027-01", 15, 22, ["2027", "01", null]); `(?:...)` grup değil.

## multiple-matches
`ab` / `abcab ab` → ("ab", 0, 2), ("ab", 3, 5), ("ab", 6, 8).

## no-match
`z+` / `abc` → [].

## pattern-length
`.` / `ab` → ("a", 0, 1), ("b", 1, 2). `a` × 1000 / `b` + `a` × 1000 → (`a` × 1000, 1, 1001).

## match-limit
`a` / `a` × 1000 → i = 0…999 için ("a", i, i+1), truncated false. `a` / `a` × 1001 → aynı 1000, truncated true.
`b*` / `a` × 1000 → 0…1000 konumlarında 1001 boş eşleşme → i = 0…999 için ("", i, i), truncated true.

## empty-text
`a` / `` → []. `a*` / `` → ("", 0, 0). `(a)?` / `` → ("", 0, 0, [null]).

## empty-match
`x*` / `abxd` → ("", 0, 0), ("", 1, 1), ("x", 2, 3), ("", 3, 3), ("", 4, 4).
`a*` / `baa` → ("", 0, 0), ("aa", 1, 3), ("", 3, 3).
`$` / `a\n` → ("", 1, 1) (sondaki LF'den önce), ("", 2, 2) (son).

## dollar-final-newline
`a$` / `a\n` → ("a", 0, 1). `a$` / `a\na\n` → 1'deki LF son karakter değil → yalnız ("a", 2, 3).

## non-participating-group
`(a)|(b)` / `ab` → ("a", 0, 1, ["a", null]), ("b", 1, 2, [null, "b"]).
`((a)b)?c` / `c abc` → ("c", 0, 1, [null, null]), ("abc", 2, 5, ["ab", "a"]).

## empty-group-vs-null
`(a*)b` / `b` → ("b", 0, 1, [""]). `(a)?(b*)c` / `c` → ("c", 0, 1, [null, ""]).

## repeated-group-last
`(\w)+` / `abc de` → ("abc", 0, 3, ["c"]), ("de", 4, 6, ["e"]).

## lookaround
`(?=(\d\d))` / `123` → ("", 0, 0, ["12"]), ("", 1, 1, ["23"]); 2'de tek rakam kalır.
`(?<=@)\w+` / `a@bc @d` → ("bc", 2, 4), ("d", 6, 7).

## backreference
`(\w)\1` / `aabcc` → ("aa", 0, 2, ["a"]), ("cc", 3, 5, ["c"]).

## ignorecase
`[a-z]+` I / `ABC def` → ("ABC", 0, 3), ("def", 4, 7).
`çay` I / `ÇAY Çay` → ("ÇAY", 0, 3), ("Çay", 4, 7) (Ç U+00C7 ↔ ç U+00E7). Aynısı bayraksız → [].

## inline-flags
`(?i)abc` (bayraklar kapalı) / `xABC` → ("ABC", 1, 4).

## multiline
`^\w` M / `ab\ncd\n` → ("a", 0, 1), ("c", 3, 4). `\w$` M / `ab\ncd` → ("b", 1, 2), ("d", 4, 5); bayraksız → ("d", 4, 5).

## dotall
`a.b` S / `a\nb a-b` → ("a\nb", 0, 3), ("a-b", 4, 7); bayraksız → ("a-b", 4, 7).

## combined-flags
`^a.b$` I M S / `A\nB\na-b` → ("A\nB", 0, 3) (`.` LF'yi eşler, `$` LF'den önce), ("a-b", 4, 7).

## code-point-offsets
`b` / `😀ab😀b` (😀 0, a 1, b 2, 😀 3, b 4) → ("b", 2, 3), ("b", 4, 5).

## unicode-classes
`\d+` / `x٣4 ５` (U+0663, U+FF15 Nd) → ("٣4", 1, 3), ("５", 4, 5).
`\w+` / `çay-su_1` → ("çay", 0, 3), ("su_1", 4, 8).

## non-overlapping
`aa` / `aaaaa` → ("aa", 0, 2), ("aa", 2, 4).

## leftmost-first
`a|ab` / `abab` → ("a", 0, 1), ("a", 2, 3). `<.+?>` / `<a><b>` → ("<a>", 0, 3), ("<b>", 3, 6).
`<.+>` / `<a><b>` → ("<a><b>", 0, 6).
'''


def basari(kimlik, case, covers, oracle, desen, metin, bayrak, eslesmeler, kesik=False):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"pattern": desen, "text": metin, "flags": bayrak},
            "expected": {"matches": eslesmeler, "truncated": kesik}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def G(desen="a", metin="a", bayrak=None):
    return {"pattern": desen, "text": metin, "flags": F() if bayrak is None else bayrak}


VEKTORLER = [
    basari("ornek", "typical", ["capture-groups", "non-participating-group"], "capture-groups", "(\\d+)-(x)?",
           "12- 7-x", F(), [M("12-", 0, 3, "12", None), M("7-x", 4, 7, "7", "x")]),
    basari("named-and-noncapturing", "typical", ["capture-groups", "non-participating-group"], "capture-groups",
           "(?P<year>\\d{4})-(\\d{2})(?:-(\\d{2}))?", "2026-12-19 and 2027-01", F(),
           [M("2026-12-19", 0, 10, "2026", "12", "19"), M("2027-01", 15, 22, "2027", "01", None)]),
    basari("multiple-matches", "typical", ["multiple-matches"], "multiple-matches", "ab", "abcab ab", F(),
           [M("ab", 0, 2), M("ab", 3, 5), M("ab", 6, 8)]),
    basari("no-match", "typical", ["no-match"], "no-match", "z+", "abc", F(), []),
    # sınırlar
    basari("pattern-length-1", "boundary", ["pattern-length"], "pattern-length", ".", "ab", F(),
           [M("a", 0, 1), M("b", 1, 2)]),
    basari("pattern-length-1000", "boundary", ["pattern-length"], "pattern-length", "a" * 1000, "b" + "a" * 1000,
           F(), [M("a" * 1000, 1, 1001)]),
    basari("limit-exact-1000", "boundary", ["match-limit"], "match-limit", "a", "a" * 1000, F(), BIN_A),
    basari("limit-1001", "boundary", ["match-limit"], "match-limit", "a", "a" * 1001, F(), BIN_A, True),
    basari("limit-empty-matches", "boundary", ["empty-match", "match-limit"], "match-limit", "b*", "a" * 1000, F(),
           BIN_BOS, True),
    basari("empty-text-no-match", "boundary", ["empty-text", "no-match"], "empty-text", "a", "", F(), []),
    basari("empty-text-star", "boundary", ["empty-match", "empty-text"], "empty-text", "a*", "", F(), [M("", 0, 0)]),
    basari("empty-text-optional-group", "boundary", ["empty-text", "non-participating-group"], "empty-text", "(a)?",
           "", F(), [M("", 0, 0, None)]),
    # uçlar
    basari("empty-after-nonempty", "edge", ["empty-match"], "empty-match", "x*", "abxd", F(),
           [M("", 0, 0), M("", 1, 1), M("x", 2, 3), M("", 3, 3), M("", 4, 4)]),
    basari("empty-star", "edge", ["empty-match"], "empty-match", "a*", "baa", F(),
           [M("", 0, 0), M("aa", 1, 3), M("", 3, 3)]),
    basari("dollar-empty", "edge", ["dollar-final-newline", "empty-match"], "empty-match", "$", "a\n", F(),
           [M("", 1, 1), M("", 2, 2)]),
    basari("dollar-before-final-lf", "edge", ["dollar-final-newline"], "dollar-final-newline", "a$", "a\n", F(),
           [M("a", 0, 1)]),
    basari("dollar-not-inner-lf", "edge", ["dollar-final-newline"], "dollar-final-newline", "a$", "a\na\n", F(),
           [M("a", 2, 3)]),
    basari("alternative-groups", "edge", ["non-participating-group"], "non-participating-group", "(a)|(b)", "ab", F(),
           [M("a", 0, 1, "a", None), M("b", 1, 2, None, "b")]),
    basari("nested-optional", "edge", ["non-participating-group"], "non-participating-group", "((a)b)?c", "c abc",
           F(), [M("c", 0, 1, None, None), M("abc", 2, 5, "ab", "a")]),
    basari("empty-group", "edge", ["empty-group-vs-null"], "empty-group-vs-null", "(a*)b", "b", F(),
           [M("b", 0, 1, "")]),
    basari("null-and-empty-group", "edge", ["empty-group-vs-null"], "empty-group-vs-null", "(a)?(b*)c", "c", F(),
           [M("c", 0, 1, None, "")]),
    basari("repeated-group", "edge", ["repeated-group-last"], "repeated-group-last", "(\\w)+", "abc de", F(),
           [M("abc", 0, 3, "c"), M("de", 4, 6, "e")]),
    basari("lookahead-group", "edge", ["empty-match", "lookaround"], "lookaround", "(?=(\\d\\d))", "123", F(),
           [M("", 0, 0, "12"), M("", 1, 1, "23")]),
    basari("lookbehind", "edge", ["lookaround"], "lookaround", "(?<=@)\\w+", "a@bc @d", F(),
           [M("bc", 2, 4), M("d", 6, 7)]),
    basari("backreference", "edge", ["backreference"], "backreference", "(\\w)\\1", "aabcc", F(),
           [M("aa", 0, 2, "a"), M("cc", 3, 5, "c")]),
    basari("ignorecase-ascii", "edge", ["ignorecase"], "ignorecase", "[a-z]+", "ABC def", F(i=True),
           [M("ABC", 0, 3), M("def", 4, 7)]),
    basari("ignorecase-turkish", "edge", ["ignorecase"], "ignorecase", "çay", "ÇAY Çay", F(i=True),
           [M("ÇAY", 0, 3), M("Çay", 4, 7)]),
    basari("case-sensitive", "edge", ["ignorecase"], "ignorecase", "çay", "ÇAY Çay", F(), []),
    basari("inline-flag", "edge", ["inline-flags"], "inline-flags", "(?i)abc", "xABC", F(), [M("ABC", 1, 4)]),
    basari("multiline-caret", "edge", ["multiline"], "multiline", "^\\w", "ab\ncd\n", F(m=True),
           [M("a", 0, 1), M("c", 3, 4)]),
    basari("multiline-dollar", "edge", ["multiline"], "multiline", "\\w$", "ab\ncd", F(m=True),
           [M("b", 1, 2), M("d", 4, 5)]),
    basari("dollar-without-multiline", "edge", ["dollar-final-newline", "multiline"], "multiline", "\\w$", "ab\ncd",
           F(), [M("d", 4, 5)]),
    basari("dotall", "edge", ["dotall"], "dotall", "a.b", "a\nb a-b", F(s=True), [M("a\nb", 0, 3), M("a-b", 4, 7)]),
    basari("dot-without-dotall", "edge", ["dotall"], "dotall", "a.b", "a\nb a-b", F(), [M("a-b", 4, 7)]),
    basari("combined-flags", "edge", ["combined-flags"], "combined-flags", "^a.b$", "A\nB\na-b",
           F(i=True, m=True, s=True), [M("A\nB", 0, 3), M("a-b", 4, 7)]),
    basari("code-point-offsets", "edge", ["code-point-offsets"], "code-point-offsets", "b",
           "\U0001F600ab\U0001F600b", F(), [M("b", 2, 3), M("b", 4, 5)]),
    basari("unicode-digits", "edge", ["unicode-classes"], "unicode-classes", "\\d+", "x\u06634 \uff15", F(),
           [M("\u06634", 1, 3), M("\uff15", 4, 5)]),
    basari("unicode-word", "edge", ["unicode-classes"], "unicode-classes", "\\w+", "çay-su_1", F(),
           [M("çay", 0, 3), M("su_1", 4, 8)]),
    basari("non-overlapping", "edge", ["non-overlapping"], "non-overlapping", "aa", "aaaaa", F(),
           [M("aa", 0, 2), M("aa", 2, 4)]),
    basari("alternation-order", "edge", ["leftmost-first"], "leftmost-first", "a|ab", "abab", F(),
           [M("a", 0, 1), M("a", 2, 3)]),
    basari("lazy-quantifier", "edge", ["leftmost-first"], "leftmost-first", "<.+?>", "<a><b>", F(),
           [M("<a>", 0, 3), M("<b>", 3, 6)]),
    basari("greedy-quantifier", "edge", ["leftmost-first"], "leftmost-first", "<.+>", "<a><b>", F(),
           [M("<a><b>", 0, 6)]),
    # sözleşmedeki geçersizler
    gecersiz("unbalanced-paren", G("(")),
    gecersiz("empty-pattern", G(""), ["pattern-length"]),
    gecersiz("missing-flags", {"pattern": "a", "text": "a"}),
    # derlenemeyen desenler
    gecersiz("global-flag-not-at-start", G("a(?i)b"), ["inline-flags"]),
    gecersiz("unknown-escape", G("\\q")),
    gecersiz("bad-range", G("[z-a]")),
    gecersiz("nothing-to-repeat", G("*a")),
    gecersiz("min-over-max", G("a{2,1}")),
    gecersiz("bad-group-name", G("(?P<1>a)")),
    gecersiz("trailing-backslash", G("\\")),
    gecersiz("variable-lookbehind", G("(?<=a+)b"), ["lookaround"]),
    gecersiz("unclosed-class", G("[a")),
    gecersiz("unmatched-close", G("a)")),
    gecersiz("bad-backreference", G("(a)\\2"), ["backreference"]),
    # şema
    gecersiz("pattern-length-1001", G("a" * 1001), ["pattern-length"]),
    gecersiz("pattern-number", G(1)),
    gecersiz("text-number", G(metin=5)),
    gecersiz("text-null", G(metin=None)),
    gecersiz("flags-missing-dotall", G(bayrak={"ignorecase": False, "multiline": False})),
    gecersiz("flags-extra-verbose", G(bayrak={**F(), "verbose": True})),
    gecersiz("flags-value-number", G(bayrak={"ignorecase": 1, "multiline": False, "dotall": False})),
    gecersiz("flags-not-object", G(bayrak=["ignorecase"])),
    gecersiz("missing-pattern", {"text": "a", "flags": F()}),
    gecersiz("missing-text", {"pattern": "a", "flags": F()}),
    gecersiz("extra-field", {**G(), "count": 1}),
]
