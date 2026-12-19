AD = "keyword-in-context"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("List every non-overlapping occurrence of a keyword in a text with up to a given number of code points of "
            "left and right context (KWIC index), optionally ignoring case code point by code point.")
GOVDE = (
    "Anahtar sözcüğün metindeki her geçişini sağındaki ve solundaki bağlamla verir (KWIC dizini). Kaynak: "
    "H. P. Luhn (1960) KWIC; özgün uygulama.\n\n"
    "Girdi: `text` (metin), `keyword` (1–100 kod noktası), `window` (0–200 tam sayı), `ignore_case` (mantıksal); "
    "dördü de zorunlu, başka alan yok.\n\n"
    "Eşleşme: metin soldan sağa taranır; her konumda anahtar sözcük kadar kod noktası anahtarla karşılaştırılır; "
    "eşleşirse kaydedilir ve tarama eşleşmenin sonundan sürer (örtüşmesiz).\n\n"
    "`ignore_case` doğruysa her kod noktası c, `c.lower()` tek kod noktasıysa ona, değilse kendisine eşlenerek "
    "karşılaştırılır (Python 3.12, yerel ayarsız: `I` ile `i` eşleşir, `İ` yalnız `İ` ile).\n\n"
    "`left`: eşleşmeden önceki en çok `window` kod noktası; `right`: sonraki en çok `window` kod noktası; `match`: "
    "metindeki özgün hâli; `start`: eşleşmenin 0'dan kod noktası konumu. Çıktı `hits` dizisi, geçişler metindeki "
    "sırayla.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "keyword", "window", "ignore_case"],
    "description": "Metin, anahtar sözcük (1–100 kod noktası), bağlam genişliği (0–200) ve harf duyarsızlığı.",
    "properties": {
        "text": {"type": "string"},
        "keyword": {"type": "string", "minLength": 1, "maxLength": 100},
        "window": {"type": "integer", "minimum": 0, "maximum": 200},
        "ignore_case": {"type": "boolean"},
    },
}
HIT = {
    "type": "object", "additionalProperties": False, "required": ["left", "match", "right", "start"],
    "properties": {"left": {"type": "string"}, "match": {"type": "string", "minLength": 1},
                   "right": {"type": "string"}, "start": {"type": "integer", "minimum": 0}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["hits"],
    "description": "Geçişler metindeki sırayla; her biri sol bağlam, özgün eşleşme, sağ bağlam ve başlangıç konumu.",
    "properties": {"hits": {"type": "array", "items": HIT}},
}
BOLUMLER = ["case-insensitive", "case-sensitive", "multiple-hits", "no-hit"]
SINIRLAR = ["empty-text", "keyword-length", "text-edges", "window-max", "window-truncated", "window-zero"]
UCLAR = ["combining-and-astral", "context-crosses-hits", "dotted-capital-i", "line-breaks-in-context", "non-overlap",
         "single-code-point-rule", "whitespace-keyword", "whole-text-match"]
KAPSAM = {
    "case-insensitive": "`ignore_case` doğru: `Ana` ve `ana` eşleşir, `match` özgün hâliyle (sözleşme örneği).",
    "case-sensitive": "`ignore_case` yanlış: yalnız kod noktası kod noktasına eş geçiş eşleşir.",
    "multiple-hits": "Bir metinde üç geçiş; önek olarak geçen (`kediler`) de eşleşir.",
    "no-hit": "Geçiş yok: `hits` boş dizi.",
    "empty-text": "Boş metin ve anahtardan kısa metin: `hits` boş dizi.",
    "keyword-length": "1 ve 100 kod noktalı anahtar geçerli (100 emojiyle de); 0 ve 101 INVALID_INPUT.",
    "text-edges": "Metnin başındaki ve sonundaki geçiş: bağlam metin sınırında kesilir.",
    "window-max": "`window` 200: 200 kod noktası sol ve sağ bağlam; 201 ve −1 INVALID_INPUT.",
    "window-truncated": "Bağlam `window` kadar ya da metnin bittiği yere kadar: 3 ve 4 aynı sonucu verir.",
    "window-zero": "`window` 0: `left` ve `right` boş.",
    "non-overlap": "`aaaa`/`aa` 0 ve 2; `aaa`/`aa` yalnız 0; `ababa`/`aba` yalnız 0; harf duyarsız `AaAa`.",
    "dotted-capital-i": "`İ` yalnız `İ` ile; `I` ile `i` eşleşir; `ı` yalnız `ı` ile; `İstanbul` `istanbul` "
                        "ile eşleşmez.",
    "single-code-point-rule": "`c.lower()` tek kod noktası olanlar eşlenir: Kelvin işareti `k` ile, `Σ` `σ` ile "
                              "(`ς` değil), `Ǆ` `ǅ` `ǆ` birbiriyle, `ẞ` `ß` ile (`ss` değil).",
    "combining-and-astral": "Konumlar kod noktasıyla: birleşen işaret ve emoji birer kod noktası; ayrık `e`+U+0301 "
                            "içindeki `e` eşleşir, hazır `é` eşleşmez.",
    "line-breaks-in-context": "Bağlam satır sonunu da içerir.",
    "context-crosses-hits": "Bir geçişin bağlamı komşu geçişi de içerir.",
    "whitespace-keyword": "Boşluk da anahtar olabilir; ardışık boşluklar ayrı geçiş.",
    "whole-text-match": "Anahtar metnin tamamı: bağlamlar boş.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "keyword-empty"
OGRETI = ("Metin soldan sağa taranır; her konumda anahtarın uzunluğu kadar kod noktası anahtarla karşılaştırılır. "
          "Eşleşme kaydedilince tarama eşleşmenin sonundan sürer, bu yüzden geçişler örtüşmez. Harf duyarsızlıkta her "
          "kod noktası, küçük harfi tek kod noktasıysa ona eşlenir; `İ` küçük harfi iki kod noktası olduğu için "
          "kendisi kalır. Sol ve sağ bağlam en çok `window` kod noktasıdır ve metin sınırında kesilir.")
KAYNAK = ("Özgün kural (sözleşme); KWIC dizini H. P. Luhn (1960). Harf eşlemesi Python 3.12 `str.lower()` "
          "(Unicode 15.0.0) küçük harf eşlemesidir; tek kod noktalı olmayan tek eşleme U+0130 (`İ` → `i̇`). Beklenen "
          "değerler beceri koşusundan önce elle, metin kod noktası kod noktası numaralanarak yazıldı. Aritmetik denetim "
          "için sözleşme metninden ayrı, küçük bir karşı betikle karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Konumlar 0'dan sayılan kod noktası konumlarıdır. Gösterim: (start, left, match, right).
`␠` boşluk, `\n` LF. w = `window`, ic = `ignore_case`. Tarama: konum i'de text[i:i+n] anahtarla karşılaştırılır
(n anahtar uzunluğu); eşleşirse i += n, değilse i += 1. left = text[max(0, s−w):s], right = text[s+n:s+n+w].

Varsayımlar ve notlar: yok. Geçiş yoksa `hits` boş dizidir (sözleşme her geçişi listeler; geçişsizlik bir alan
kuralı ihlali değildir).

## case-insensitive
Sözleşme örneği: `Ana kara ve anakara.` (20 kod noktası: A0 n1 a2 ␠3 k4 a5 r6 a7 ␠8 v9 e10 ␠11 a12 n13 a14 k15
a16 r17 a18 .19), anahtar `ana`, w 3, ic doğru. i=0 `Ana` → eşleşir, i=3; 3–11 arasında `ana` yok (5'te `ara`);
i=12 `ana` → eşleşir, i=15; 15 `kar`, 16 `ara`, 17 `ra.` hayır. → (0, ``, `Ana`, `␠ka`), (12, `ve␠`, `ana`, `kar`).

## case-sensitive
Aynı metin, ic yanlış: 0'daki `Ana` ≠ `ana`. → yalnız (12, `ve␠`, `ana`, `kar`).

## multiple-hits
`kedi, köpek ve kedi; kediler` (28 kod noktası: kedi 0–3, `,`4, ␠5, köpek 6–10, ␠11, ve 12–13, ␠14, kedi 15–18,
`;`19, ␠20, kediler 21–27), anahtar `kedi`, w 2, ic yanlış. → (0, ``, `kedi`, `,␠`), (15, `e␠`, `kedi`, `;␠`),
(21, `;␠`, `kedi`, `le`).

## no-hit
`Merhaba dünya`, anahtar `selam`, w 5, ic doğru → `hits` [].

## empty-text
`` ve anahtar `a` → []. `ab` ve anahtar `abc` (metinden uzun) → [].

## keyword-length
1 kod noktası: window-zero vektöründe `b`. 100 kod noktası: anahtar `ab`×50, metin `<` + `ab`×50 + `>` (102),
w 1, ic yanlış → (1, `<`, `ab`×50, `>`). 100 emoji: metin U+1F600×101, anahtar U+1F600×100, w 1 → 0'da eşleşir,
i=100, 100+100 > 101 → tarama biter: (0, ``, U+1F600×100, U+1F600). 0 kod noktası (`""`) ve 101 kod noktası (`a`×101)
INVALID_INPUT.

## text-edges
`kelime ortada kelime` (20: kelime 0–5, ␠6, ortada 7–12, ␠13, kelime 14–19), anahtar `kelime`, w 10, ic yanlış →
(0, ``, `kelime`, text[6:16] = `␠ortada␠ke`), (14, text[4:14] = `me␠ortada␠`, `kelime`, ``).

## window-max
`x`×250 + `ANAHTAR` + `y`×250, anahtar `anahtar`, w 200, ic doğru → (250, `x`×200, `ANAHTAR`, `y`×200).
w 201 ve w −1 INVALID_INPUT.

## window-truncated
`abcXYZdef`, anahtar `XYZ`, ic yanlış: w 3 → (3, `abc`, `XYZ`, `def`); w 4 → text[0:3] ve text[6:10] yine
`abc`, `def` → (3, `abc`, `XYZ`, `def`).

## window-zero
`abcabc`, anahtar `b`, w 0, ic yanlış → (1, ``, `b`, ``), (4, ``, `b`, ``).

## non-overlap
`aaaa`/`aa`, w 1 → i=0 eşleşir, i=2 eşleşir → (0, ``, `aa`, `a`), (2, `a`, `aa`, ``).
`aaa`/`aa`, w 0 → i=0 eşleşir, i=2'de tek kod noktası kalır → (0, ``, `aa`, ``).
`ababa`/`aba`, w 2 → i=0 eşleşir, i=3 `ba` kısa → (0, ``, `aba`, `ba`).
`AaAa`/`aa`, w 0, ic doğru → (0, ``, `Aa`, ``), (2, ``, `Aa`, ``).

## dotted-capital-i
Eşleme: `İ`.lower() iki kod noktası → `İ` kalır; `I` → `i`; `i` → `i`; `ı` → `ı`.
`İiIı`, w 1, ic doğru: anahtar `i` → (1, `İ`, `i`, `I`), (2, `i`, `I`, `ı`). Anahtar `I` (ic doğru) → aynı iki
geçiş. Anahtar `İ` → (0, ``, `İ`, `i`). Anahtar `ı` → (3, `I`, `ı`, ``). Anahtar `I`, ic yanlış → (2, `i`, `I`, `ı`).
`İstanbul istanbul ISTANBUL` (İstanbul 0–7, ␠8, istanbul 9–16, ␠17, ISTANBUL 18–25), anahtar `istanbul`, w 0,
ic doğru → 0'da `İ` ≠ `i`; (9, ``, `istanbul`, ``), (18, ``, `ISTANBUL`, ``).

## single-code-point-rule
`5K␠5k␠5K` (ilk K U+212A KELVIN SIGN; 5 0, U+212A 1, ␠2, 5 3, k 4, ␠5, 5 6, K 7), anahtar `k`, w 1: ic doğru →
U+212A.lower() = `k`: (1, `5`, U+212A, `␠`), (4, `5`, `k`, `␠`), (7, `5`, `K`, ``). ic yanlış → yalnız (4, `5`, `k`, `␠`).
`Σσς`, anahtar `σ`, w 0, ic doğru → `Σ` → `σ`, `ς` → `ς`: (0, ``, `Σ`, ``), (1, ``, `σ`, ``).
`Ǆǅǆ` (U+01C4, U+01C5, U+01C6), anahtar `ǅ`, w 0, ic doğru → üçü de U+01C6'ya eşlenir: 0, 1, 2.
`STRAẞE strasse` (S0 T1 R2 A3 ẞ4 E5 ␠6 strasse 7–13), anahtar `ß`, w 0, ic doğru → U+1E9E.lower() = `ß`:
(4, ``, `ẞ`, ``); `ss` iki kod noktası, eşleşmez.

## combining-and-astral
`e` U+0301 ␠ U+1F600 `kod` U+1F600 (e0, U+0301 1, ␠2, U+1F600 3, k4 o5 d6, U+1F600 7), anahtar `kod`, w 2,
ic yanlış → (4, text[2:4] = ␠ U+1F600, `kod`, text[7:9] = U+1F600).
`cafe` U+0301 ␠ `caf` U+00E9 ␠ `cafe` (c0 a1 f2 e3 U+0301 4 ␠5 c6 a7 f8 U+00E9 9 ␠10 c11 a12 f13 e14), anahtar `e`,
w 1, ic yanlış → (3, `f`, `e`, U+0301), (14, `f`, `e`, ``); 9'daki hazır `é` eşleşmez.

## line-breaks-in-context
`satır bir\nanahtar\nson` (satır 0–4, ␠5, bir 6–8, \n9, anahtar 10–16, \n17, son 18–20), anahtar `anahtar`, w 4,
ic yanlış → (10, `bir\n`, `anahtar`, `\nson`).

## context-crosses-hits
`ab ab` (a0 b1 ␠2 a3 b4), anahtar `ab`, w 3 → (0, ``, `ab`, `␠ab`), (3, `ab␠`, `ab`, ``).

## whitespace-keyword
`a␠␠b`, anahtar `␠`, w 1 → (1, `a`, `␠`, `␠`), (2, `␠`, `␠`, `b`).

## whole-text-match
`Ana`, anahtar `ana`, w 5, ic doğru → (0, ``, `Ana`, ``).
'''


def H(start, left, match, right):
    return {"left": left, "match": match, "right": right, "start": start}


def basari(kimlik, case, covers, oracle, text, keyword, window, ignore_case, hits):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"text": text, "keyword": keyword, "window": window, "ignore_case": ignore_case},
            "expected": {"hits": hits}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def G(**degisen):
    girdi = {"text": "Ana kara ve anakara.", "keyword": "ana", "window": 3, "ignore_case": True}
    for anahtar, deger in degisen.items():
        if deger is SIL:
            del girdi[anahtar]
        else:
            girdi[anahtar] = deger
    return girdi


SIL = object()
SMILE = "\U0001F600"
ORNEK_METIN = "Ana kara ve anakara."
TR_I = "\u0130iI\u0131"

VEKTORLER = [
    basari("ornek", "typical", ["case-insensitive"], "case-insensitive", ORNEK_METIN, "ana", 3, True,
           [H(0, "", "Ana", " ka"), H(12, "ve ", "ana", "kar")]),
    basari("case-sensitive", "typical", ["case-sensitive"], "case-sensitive", ORNEK_METIN, "ana", 3, False,
           [H(12, "ve ", "ana", "kar")]),
    basari("multiple-hits", "typical", ["multiple-hits"], "multiple-hits", "kedi, köpek ve kedi; kediler", "kedi", 2,
           False, [H(0, "", "kedi", ", "), H(15, "e ", "kedi", "; "), H(21, "; ", "kedi", "le")]),
    basari("no-hit", "typical", ["no-hit"], "no-hit", "Merhaba dünya", "selam", 5, True, []),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", "", "a", 5, False, []),
    basari("keyword-longer-than-text", "boundary", ["empty-text", "keyword-length"], "empty-text", "ab", "abc", 1,
           False, []),
    basari("keyword-100", "boundary", ["keyword-length"], "keyword-length", "<" + "ab" * 50 + ">", "ab" * 50, 1,
           False, [H(1, "<", "ab" * 50, ">")]),
    basari("keyword-100-astral", "boundary", ["combining-and-astral", "keyword-length", "non-overlap"],
           "keyword-length", SMILE * 101, SMILE * 100, 1, False, [H(0, "", SMILE * 100, SMILE)]),
    basari("text-edges", "boundary", ["text-edges"], "text-edges", "kelime ortada kelime", "kelime", 10, False,
           [H(0, "", "kelime", " ortada ke"), H(14, "me ortada ", "kelime", "")]),
    basari("window-200", "boundary", ["case-insensitive", "window-max"], "window-max",
           "x" * 250 + "ANAHTAR" + "y" * 250, "anahtar", 200, True, [H(250, "x" * 200, "ANAHTAR", "y" * 200)]),
    basari("window-exact", "boundary", ["window-truncated"], "window-truncated", "abcXYZdef", "XYZ", 3, False,
           [H(3, "abc", "XYZ", "def")]),
    basari("window-beyond-text", "boundary", ["window-truncated"], "window-truncated", "abcXYZdef", "XYZ", 4, False,
           [H(3, "abc", "XYZ", "def")]),
    basari("window-zero", "boundary", ["keyword-length", "window-zero"], "window-zero", "abcabc", "b", 0, False,
           [H(1, "", "b", ""), H(4, "", "b", "")]),
    # uçlar
    basari("non-overlap-even", "edge", ["non-overlap"], "non-overlap", "aaaa", "aa", 1, False,
           [H(0, "", "aa", "a"), H(2, "a", "aa", "")]),
    basari("non-overlap-odd", "edge", ["non-overlap"], "non-overlap", "aaa", "aa", 0, False, [H(0, "", "aa", "")]),
    basari("non-overlap-ababa", "edge", ["non-overlap"], "non-overlap", "ababa", "aba", 2, False,
           [H(0, "", "aba", "ba")]),
    basari("non-overlap-case", "edge", ["non-overlap"], "non-overlap", "AaAa", "aa", 0, True,
           [H(0, "", "Aa", ""), H(2, "", "Aa", "")]),
    basari("i-lower-keyword", "edge", ["dotted-capital-i"], "dotted-capital-i", TR_I, "i", 1, True,
           [H(1, "\u0130", "i", "I"), H(2, "i", "I", "\u0131")]),
    basari("i-upper-keyword", "edge", ["dotted-capital-i"], "dotted-capital-i", TR_I, "I", 1, True,
           [H(1, "\u0130", "i", "I"), H(2, "i", "I", "\u0131")]),
    basari("dotted-capital-keyword", "edge", ["dotted-capital-i"], "dotted-capital-i", TR_I, "\u0130", 1, True,
           [H(0, "", "\u0130", "i")]),
    basari("dotless-keyword", "edge", ["dotted-capital-i"], "dotted-capital-i", TR_I, "\u0131", 1, True,
           [H(3, "I", "\u0131", "")]),
    basari("i-upper-case-sensitive", "edge", ["case-sensitive", "dotted-capital-i"], "dotted-capital-i", TR_I, "I",
           1, False, [H(2, "i", "I", "\u0131")]),
    basari("istanbul", "edge", ["dotted-capital-i"], "dotted-capital-i", "\u0130stanbul istanbul ISTANBUL",
           "istanbul", 0, True, [H(9, "", "istanbul", ""), H(18, "", "ISTANBUL", "")]),
    basari("kelvin-sign", "edge", ["single-code-point-rule"], "single-code-point-rule", "5\u212a 5k 5K", "k", 1,
           True, [H(1, "5", "\u212a", " "), H(4, "5", "k", " "), H(7, "5", "K", "")]),
    basari("kelvin-sign-case-sensitive", "edge", ["case-sensitive", "single-code-point-rule"],
           "single-code-point-rule", "5\u212a 5k 5K", "k", 1, False, [H(4, "5", "k", " ")]),
    basari("sigma", "edge", ["single-code-point-rule"], "single-code-point-rule", "\u03a3\u03c3\u03c2", "\u03c3", 0,
           True, [H(0, "", "\u03a3", ""), H(1, "", "\u03c3", "")]),
    basari("digraph-dz", "edge", ["single-code-point-rule"], "single-code-point-rule", "\u01c4\u01c5\u01c6", "\u01c5",
           0, True, [H(0, "", "\u01c4", ""), H(1, "", "\u01c5", ""), H(2, "", "\u01c6", "")]),
    basari("capital-sharp-s", "edge", ["single-code-point-rule"], "single-code-point-rule", "STRA\u1e9eE strasse",
           "\u00df", 0, True, [H(4, "", "\u1e9e", "")]),
    basari("astral-positions", "edge", ["combining-and-astral"], "combining-and-astral",
           "e\u0301 " + SMILE + "kod" + SMILE, "kod", 2, False, [H(4, " " + SMILE, "kod", SMILE)]),
    basari("combining-mark", "edge", ["combining-and-astral"], "combining-and-astral", "cafe\u0301 caf\u00e9 cafe",
           "e", 1, False, [H(3, "f", "e", "\u0301"), H(14, "f", "e", "")]),
    basari("line-breaks", "edge", ["line-breaks-in-context"], "line-breaks-in-context", "satır bir\nanahtar\nson",
           "anahtar", 4, False, [H(10, "bir\n", "anahtar", "\nson")]),
    basari("context-crosses-hits", "edge", ["context-crosses-hits"], "context-crosses-hits", "ab ab", "ab", 3, False,
           [H(0, "", "ab", " ab"), H(3, "ab ", "ab", "")]),
    basari("whitespace-keyword", "edge", ["whitespace-keyword"], "whitespace-keyword", "a  b", " ", 1, False,
           [H(1, "a", " ", " "), H(2, " ", " ", "b")]),
    basari("whole-text-match", "edge", ["text-edges", "whole-text-match"], "whole-text-match", "Ana", "ana", 5, True,
           [H(0, "", "Ana", "")]),
    # sözleşmedeki geçersizler
    gecersiz("keyword-empty", G(keyword=""), ["keyword-length"]),
    gecersiz("window-201", G(window=201), ["window-max"]),
    gecersiz("ignore-case-string", G(ignore_case="evet")),
    # şema ve aralık
    gecersiz("keyword-101", G(text="a" * 101, keyword="a" * 101), ["keyword-length"]),
    gecersiz("window-negative", G(window=-1), ["window-zero"]),
    gecersiz("window-fraction", G(window=2.5)),
    gecersiz("window-string", G(window="3")),
    gecersiz("window-bool", G(window=True)),
    gecersiz("window-null", G(window=None)),
    gecersiz("text-number", G(text=5)),
    gecersiz("text-null", G(text=None)),
    gecersiz("keyword-number", G(keyword=5)),
    gecersiz("keyword-array", G(keyword=["ana"])),
    gecersiz("ignore-case-number", G(ignore_case=1)),
    gecersiz("ignore-case-null", G(ignore_case=None)),
    gecersiz("text-missing", G(text=SIL)),
    gecersiz("keyword-missing", G(keyword=SIL)),
    gecersiz("window-missing", G(window=SIL)),
    gecersiz("ignore-case-missing", G(ignore_case=SIL)),
    gecersiz("extra-field", G(lang="tr")),
    gecersiz("empty-object", {}),
]
