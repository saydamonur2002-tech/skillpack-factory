AD = "text-normalize"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Normalize a text with chosen rules in a fixed order: Unicode NFC or NFKC, tab expansion, collapsing "
            "runs of spaces, trimming trailing spaces and tabs, unifying line endings and the final line break.")
GOVDE = (
    "Metni seçilen kurallarla, sabit sırayla normalleştirir. Kaynak: Unicode Standard Annex #15 (NFC, NFKC).\n\n"
    "Girdi: `text` (metin), `unicode` (`none`, `NFC`, `NFKC`), `line_endings` (`keep`, `lf`, `crlf`), "
    "`tabs_to_spaces` (0–16 tam sayı), `collapse_spaces` (mantıksal), `trim_trailing` (mantıksal), `final_newline` "
    "(`keep`, `ensure`, `strip`); hepsi zorunlu, başka alan yok.\n\n"
    "Satır bölme: satır sonu LF, CRLF ya da CR'dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil "
    "değildir; metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz.\n\n"
    "İşlem sırası: 1) `unicode`: `none` değiştirmez, `NFC`/`NFKC` metnin tamamına Unicode 15.0.0 normalleştirmesi "
    "uygular. 2) Metin satırlara bölünür; her satır kendi satır sonunu (LF, CRLF, CR ya da yok) taşır. "
    "3) `tabs_to_spaces` n > 0 ise her U+0009, sütunu bir sonraki n katına götürecek kadar U+0020 olur (sütun satır "
    "başından kod noktasıyla 0'dan; Python `str.expandtabs(n)`); 0 ise sekmeye dokunulmaz. 4) `collapse_spaces` "
    "doğruysa iki ya da daha çok ardışık U+0020 tek U+0020 olur; başka boşluk karakterine dokunulmaz. "
    "5) `trim_trailing` doğruysa satır sonundaki U+0020 ve U+0009 silinir. 6) Satırlar birleştirilir: `keep` her "
    "satırın kendi satır sonunu korur, `lf` var olan her satır sonunu LF, `crlf` CRLF yapar. 7) `final_newline`: "
    "`keep` dokunmaz; `ensure` sonuç boş değilse ve CR ya da LF ile bitmiyorsa bir satır sonu ekler (`lf` → LF, "
    "`crlf` → CRLF, `keep` → metindeki ilk satır sonu, hiç yoksa LF); `strip` sondaki bütün CR ve LF karakterlerini "
    "siler. Boş metin boş kalır.\n\n"
    "Çıktı `{\"text\": metin}`. Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["text", "unicode", "line_endings", "tabs_to_spaces", "collapse_spaces", "trim_trailing",
                 "final_newline"],
    "description": "Metin ve yedi normalleştirme seçeneği; hepsi zorunlu.",
    "properties": {
        "text": {"type": "string"},
        "unicode": {"enum": ["none", "NFC", "NFKC"]},
        "line_endings": {"enum": ["keep", "lf", "crlf"]},
        "tabs_to_spaces": {"type": "integer", "minimum": 0, "maximum": 16},
        "collapse_spaces": {"type": "boolean"},
        "trim_trailing": {"type": "boolean"},
        "final_newline": {"enum": ["keep", "ensure", "strip"]},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["text"],
                "properties": {"text": {"type": "string", "description": "Normalleştirilmiş metin."}}}
BOLUMLER = ["collapse", "endings-crlf", "endings-lf", "final-ensure", "final-strip", "identity", "tabs-expand",
            "trim", "unicode-nfc", "unicode-nfkc"]
SINIRLAR = ["empty-text", "newlines-only", "tabs-range"]
UCLAR = ["ensure-already-ends", "ensure-keep-first-break", "ensure-keep-no-break", "ensure-empty-after-trim",
         "lf-cr-pair", "nfc-reorder", "nfkc-space-then-collapse", "other-whitespace-untouched", "step-order",
         "strip-only-cr-lf", "tab-columns-codepoints"]
KAPSAM = {
    "identity": "Bütün seçenekler kapalı (`none`, `keep`, 0, yanlış, yanlış, `keep`): metin aynen.",
    "unicode-nfc": "NFC: `e`+U+0301 → U+00E9, U+212B → U+00C5, U+2126 → U+03A9; uyumluluk eşlemeli U+FB01, U+2460, "
                   "U+FF21, U+00B2 değişmez.",
    "unicode-nfkc": "NFKC: aynı metinde U+FB01 → `fi`, U+2460 → `1`, U+FF21 → `A`, U+00B2 → `2`, U+00A0 → U+0020 "
                    "(sözleşme örneği dahil).",
    "endings-lf": "`lf`: CRLF, CR ve LF satır sonları LF olur; satır sonu olmayan son satıra eklenmez.",
    "endings-crlf": "`crlf`: bütün satır sonları CRLF olur.",
    "tabs-expand": "n = 8 ve n = 4 ile sekme sütunu bir sonraki n katına götürür (sözleşme örneği dahil).",
    "collapse": "İki ya da daha çok ardışık U+0020 tek olur, satır başı dahil; sekme ve U+00A0 araya girerse ayrı "
                "dizilerdir.",
    "trim": "Satır sonundaki U+0020 ve U+0009 silinir, her satır sonu türünde ve son satırda; U+00A0 kalır.",
    "final-ensure": "`ensure` ile `lf` → LF, `crlf` → CRLF eklenir.",
    "final-strip": "`strip` sondaki bütün CR ve LF karakterlerini siler (`a\\n\\n` → `a`, karışık diziler).",
    "empty-text": "Boş metin bütün seçenekler açıkken de boş kalır.",
    "tabs-range": "`tabs_to_spaces` 1 ve 16 geçerli; 17, -1, 2.5 ve `\"4\"` INVALID_INPUT.",
    "newlines-only": "Yalnız satır sonlarından oluşan metin: `strip` boş metin verir, `ensure` dokunmaz, `crlf` "
                     "dönüştürür.",
    "lf-cr-pair": "LF+CR iki satır sonu, CR+CRLF iki satır sonu: araya boş satır girer.",
    "ensure-keep-first-break": "`keep` + `ensure`: eklenen satır sonu metindeki ilk satır sonudur (CRLF ya da CR).",
    "ensure-keep-no-break": "`keep` + `ensure`, metinde hiç satır sonu yok: LF eklenir.",
    "ensure-already-ends": "Metin CR ile bitiyorsa `keep` + `ensure` ekleme yapmaz; `lf` önce CR'yi LF yapar.",
    "ensure-empty-after-trim": "Kırpma sonucu boş kalan metne `ensure` satır sonu eklemez.",
    "step-order": "Sekme açma → daraltma → kırpma → birleştirme → son satır sonu sırası; kırpılan son satır "
                  "`ensure` kararını değiştirir.",
    "nfkc-space-then-collapse": "NFKC'nin U+3000 ve U+2003'ten ürettiği U+0020 sonraki adımlarda daraltılır ve "
                                "kırpılır.",
    "other-whitespace-untouched": "U+00A0, U+3000, U+2028, U+000B daraltılmaz ve kırpılmaz; U+2028 ve U+000B satır "
                                  "bölmez.",
    "nfc-reorder": "NFC kanonik sıralama: `q`+U+0307+U+0323 → `q`+U+0323+U+0307; `a`+U+0307+U+0323 → U+1EA1+U+0307.",
    "strip-only-cr-lf": "`strip` U+2028'i ve satır sonundaki boşluğu silmez, yalnız CR ve LF.",
    "tab-columns-codepoints": "Sütun kod noktasıyla sayılır: `e`+U+0301 2, emoji 1, CJK karakter 1 sütun.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "tabs-17"
OGRETI = ("Adımlar sabit sırayla uygulanır: önce Unicode normalleştirmesi, sonra satır satır sekme açma, U+0020 "
          "dizilerini daraltma ve sondaki boşluk ile sekmeyi kırpma, sonra satır sonlarını birleştirme ve en son "
          "metnin sonundaki satır sonu kuralı. Sekme sütunu satır başından kod noktasıyla sayılır.")
KAYNAK = ("Unicode Standard Annex #15 (Unicode Normalization Forms), Unicode 15.0.0: NFC kanonik ayrıştırma, kanonik "
          "sıralama ve kanonik birleştirme; NFKC uyumluluk ayrıştırması. Beklenen değerler beceri koşusundan önce elle, "
          "UnicodeData.txt ayrıştırma eşlemeleri ve birleşme sınıflarıyla (U+0323 ccc 220, U+0307 ccc 230) adım adım "
          "yazıldı; sekme ve satır işlemleri sözleşmenin adımlarına göre karakter karakter. Aritmetik denetim için ayrı, "
          "küçük bir karşı uygulamayla karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı, sözleşmenin yedi adımı sırayla. Gösterim: `\n` LF, `\r` CR, `\t` sekme, ␠ U+0020, `\uXXXX` kod
noktası. Seçenek sırası (unicode, line_endings, tabs_to_spaces, collapse_spaces, trim_trailing, final_newline);
belirtilmeyen seçenekler kapalıdır: (none, keep, 0, false, false, keep).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- 7. adımdaki "metindeki ilk satır sonu" 6. adımdan sonraki metnin (keep ile özgün satır sonlarının) ilkidir.
- `ensure` için "sonuç boş değilse" 6. adımdan sonraki metne bakar; kırpma sonucu boş kalan metne ekleme yapılmaz.
- Satır içinde kalan U+000B, U+000C, U+0085, U+2028, U+2029 satır sonu değildir (sözleşme satır sonunu yalnız LF,
  CRLF, CR sayar); sekme sütunu bunlarda sıfırlanmaz.
- NFKC hiçbir karakterden CR ya da LF üretmez; satır bölme 1. adımdan sonra yapılır.

## identity
`␠␠a\t\tb␠␠\r\nX\u00a0␠\rlast␠␠`, bütün seçenekler kapalı → aynen.

## unicode-nfc
`e\u0301␠\u212b␠\u2126␠\ufb01␠\u2460␠\uff21␠x\u00b2`, NFC: e + U+0301 kanonik birleşir → U+00E9; U+212B ANGSTROM SIGN
tekil kanonik ayrıştırma → U+00C5; U+2126 OHM SIGN → U+03A9; U+FB01, U+2460, U+FF21, U+00B2 yalnız uyumluluk
eşlemeli → değişmez. → `\u00e9␠\u00c5␠\u03a9␠\ufb01␠\u2460␠\uff21␠x\u00b2`.

## unicode-nfkc
Aynı metin, NFKC: ayrıca U+FB01 → `fi`, U+2460 <circle> → `1`, U+FF21 <wide> → `A`, U+00B2 <super> → `2`.
→ `\u00e9␠\u00c5␠\u03a9␠fi␠1␠A␠x2`.
Sözleşme örneği: `a\t␠b␠␠\r\nc\u00a0\n`, (NFKC, lf, 4, true, true, keep): U+00A0 <noBreak> → ␠; satırlar `a\t␠b␠␠`
(CRLF), `c␠` (LF); `a` sütun 1'de sekme → sütun 4'e 3 ␠ → `a␠␠␠␠b␠␠`; daraltma `a␠b␠`, `c␠`; kırpma `a␠b`, `c`;
LF → `a␠b\nc\n`.

## endings-lf
`a\r\nb\rc\nd`, lf → `a\nb\nc\nd` (son satırın satır sonu yok, eklenmez).

## endings-crlf
`a\r\nb\rc\nd\n`, crlf → `a\r\nb\r\nc\r\nd\r\n`.

## tabs-expand
`\tx\nab\tc\nabcdefgh\ti`, n = 8: sütun 0 → 8 (8 ␠); sütun 2 → 8 (6 ␠); sütun 8 → 16 (8 ␠).
→ `␠×8 x\nab␠×6 c\nabcdefgh␠×8 i`.

## collapse
`␠␠a␠␠␠b␠\t␠␠c␠␠\nx\u00a0\u00a0y␠␠z`, collapse: ␠ dizileri 2 → 1, 3 → 1, 1, (sekme), 2 → 1, 2 → 1; U+00A0 dokunulmaz.
→ `␠a␠b␠\t␠c␠\nx\u00a0\u00a0y␠z`.

## trim
`a␠\t␠\n␠b\t\r\n\t\r␠c\u00a0␠\n␠\t`, trim: satırlar `a␠\t␠` → `a`; `␠b\t` → `␠b`; `\t` → ``; `␠c\u00a0␠` →
`␠c\u00a0`; son satır `␠\t` → ``. Satır sonları korunur → `a\n␠b\r\n\r␠c\u00a0\n`.

## final-ensure
`a\r\nb`, (lf, ensure) → `a\nb` + LF → `a\nb\n`. `a\nb`, (crlf, ensure) → `a\r\nb` + CRLF → `a\r\nb\r\n`.

## final-strip
`a\n\n`, strip → `a` (sözleşme). `x\n\r\n\r`, strip → `x`.

## empty-text
``, (NFKC, crlf, 4, true, true, ensure) → ``. ``, strip → ``.

## tabs-range
n = 1: `a\tb\t\tc` → her sekme bir ␠ → `a␠b␠␠c`. n = 16: `\tx\nabc\td` → 16 ␠ + x; sütun 3 → 16 (13 ␠) + d.
Hemen dışı: 17 ve -1 aralık dışı; 2.5 tam sayı değil; `"4"` metin → INVALID_INPUT.

## newlines-only
`\n\r\n\r`, strip → ``. `\r\n`, ensure → aynen `\r\n`. `\n\r`, crlf → iki satır sonu → `\r\n\r\n`.

## lf-cr-pair
`a\n\rb\r\r\nc`, lf: satır sonları LF, CR, CR, CRLF → satırlar a, ``, b, ``, c → `a\n\nb\n\nc`.

## ensure-keep-first-break
`a\r\nb\nc`, ensure → ilk satır sonu CRLF → `a\r\nb\nc\r\n`. `x\ry`, ensure → `x\ry\r`.

## ensure-keep-no-break
`abc`, ensure → `abc\n`.

## ensure-already-ends
`a\r`, (keep, ensure) → CR ile bitiyor → `a\r`. `a\r`, (lf, ensure) → `a\n`, LF ile bitiyor → `a\n`.

## ensure-empty-after-trim
`␠␠\t`, (lf, trim, ensure) → tek satır kırpılır → `` → boş kalır.

## step-order
`a\tb\nc␠\t␠\n␠`, (none, keep, 4, true, true, ensure): satır 1 `a\tb` → `a␠␠␠b` → `a␠b`; satır 2 `c␠\t␠`: c sütun 0,
␠ sütun 1, sekme sütun 2 → 4 (2 ␠), ␠ → `c␠␠␠␠` → daraltma `c␠` → kırpma `c`; satır 3 `␠` → ``. Birleştirme
`a␠b\nc\n` + `` → LF ile bitiyor → ekleme yok → `a␠b\nc\n`.

## nfkc-space-then-collapse
`a\u3000\u2003b\u3000`, (NFKC, collapse, trim): U+3000 <wide> → ␠, U+2003 <compat> → ␠ → `a␠␠b␠` → `a␠b␠` → `a␠b`.

## other-whitespace-untouched
`a\u00a0\u00a0b\u3000␠␠\u2028x␠\u000b\ny\u00a0␠\t`, (none, collapse, trim): satır 1 tek satırdır (U+2028, U+000B satır
bölmez); ␠␠ → ␠; satır U+000B ile bittiği için kırpılmaz. Satır 2 `y\u00a0␠\t` → `y\u00a0`.
→ `a\u00a0\u00a0b\u3000␠\u2028x␠\u000b\ny\u00a0`.

## nfc-reorder
`q\u0307\u0323`, NFC: ccc(U+0323) = 220 < ccc(U+0307) = 230 → sıralama `q\u0323\u0307`; q için birleşik yok.
`a\u0307\u0323`, NFC: sıralama `a\u0323\u0307` → a + U+0323 → U+1EA1; U+1EA1 + U+0307 birleşik yok → `\u1ea1\u0307`.

## strip-only-cr-lf
`a\u2028\n`, strip → `a\u2028`. `b␠\r\n`, strip (trim yok) → `b␠`.

## tab-columns-codepoints
`e\u0301\tx\n😀\ty\n日本\tz`, (none, keep, 4): `e\u0301` 2 sütun → 2 ␠; emoji 1 sütun → 3 ␠; `日本` 2 sütun → 2 ␠.
→ `e\u0301␠␠x\n😀␠␠␠y\n日本␠␠z`. Aynı ilk satır NFC ile: U+00E9 1 sütun → 3 ␠ → `\u00e9␠␠␠x`.
'''


def N(text, unicode="none", le="keep", tabs=0, col=False, trim=False, fin="keep"):
    return {"text": text, "unicode": unicode, "line_endings": le, "tabs_to_spaces": tabs, "collapse_spaces": col,
            "trim_trailing": trim, "final_newline": fin}


def basari(kimlik, case, covers, oracle, girdi, metin):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi,
            "expected": {"text": metin}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


UNI = "e\u0301 \u212b \u2126 \ufb01 \u2460 \uff21 x\u00b2"
GECERLI = N("a")
VEKTORLER = [
    basari("ornek", "typical", ["collapse", "endings-lf", "tabs-expand", "trim", "unicode-nfkc"], "unicode-nfkc",
           N("a\t b  \r\nc\u00a0\n", "NFKC", "lf", 4, True, True, "keep"), "a b\nc\n"),
    basari("identity", "typical", ["identity"], "identity", N("  a\t\tb  \r\nX\u00a0 \rlast  "),
           "  a\t\tb  \r\nX\u00a0 \rlast  "),
    basari("unicode-nfc", "typical", ["unicode-nfc"], "unicode-nfc", N(UNI, "NFC"),
           "\u00e9 \u00c5 \u03a9 \ufb01 \u2460 \uff21 x\u00b2"),
    basari("unicode-nfkc", "typical", ["unicode-nfkc"], "unicode-nfkc", N(UNI, "NFKC"), "\u00e9 \u00c5 \u03a9 fi 1 A x2"),
    basari("endings-lf", "typical", ["endings-lf"], "endings-lf", N("a\r\nb\rc\nd", le="lf"), "a\nb\nc\nd"),
    basari("endings-crlf", "typical", ["endings-crlf"], "endings-crlf", N("a\r\nb\rc\nd\n", le="crlf"),
           "a\r\nb\r\nc\r\nd\r\n"),
    basari("tabs-expand", "typical", ["tabs-expand"], "tabs-expand", N("\tx\nab\tc\nabcdefgh\ti", tabs=8),
           " " * 8 + "x\nab" + " " * 6 + "c\nabcdefgh" + " " * 8 + "i"),
    basari("collapse", "typical", ["collapse"], "collapse", N("  a   b \t  c  \nx\u00a0\u00a0y  z", col=True),
           " a b \t c \nx\u00a0\u00a0y z"),
    basari("trim", "typical", ["trim"], "trim", N("a \t \n b\t\r\n\t\r c\u00a0 \n \t", trim=True),
           "a\n b\r\n\r c\u00a0\n"),
    basari("final-ensure-lf", "typical", ["endings-lf", "final-ensure"], "final-ensure",
           N("a\r\nb", le="lf", fin="ensure"), "a\nb\n"),
    basari("final-ensure-crlf", "typical", ["endings-crlf", "final-ensure"], "final-ensure",
           N("a\nb", le="crlf", fin="ensure"), "a\r\nb\r\n"),
    basari("final-strip-contract", "typical", ["final-strip"], "final-strip", N("a\n\n", fin="strip"), "a"),
    basari("final-strip-mixed", "typical", ["final-strip"], "final-strip", N("x\n\r\n\r", fin="strip"),
           "x"),
    # sınırlar
    basari("empty-all-on", "boundary", ["empty-text"], "empty-text", N("", "NFKC", "crlf", 4, True, True, "ensure"), ""),
    basari("empty-strip", "boundary", ["empty-text"], "empty-text", N("", fin="strip"), ""),
    basari("tabs-1", "boundary", ["tabs-range"], "tabs-range", N("a\tb\t\tc", tabs=1), "a b  c"),
    basari("tabs-16", "boundary", ["tabs-range"], "tabs-range", N("\tx\nabc\td", tabs=16),
           " " * 16 + "x\nabc" + " " * 13 + "d"),
    gecersiz("tabs-17", N("a\tb", tabs=17), ["tabs-range"]),
    gecersiz("tabs-negative", N("a\tb", tabs=-1), ["tabs-range"]),
    gecersiz("tabs-fraction", N("a\tb", tabs=2.5), ["tabs-range"]),
    gecersiz("tabs-string", N("a\tb", tabs="4"), ["tabs-range"]),
    basari("newlines-only-strip", "boundary", ["final-strip", "newlines-only"], "newlines-only",
           N("\n\r\n\r", fin="strip"), ""),
    basari("newlines-only-ensure", "boundary", ["newlines-only"], "newlines-only", N("\r\n", fin="ensure"), "\r\n"),
    basari("newlines-only-crlf", "boundary", ["newlines-only"], "newlines-only", N("\n\r", le="crlf"), "\r\n\r\n"),
    # uçlar
    basari("lf-cr-pair", "edge", ["lf-cr-pair"], "lf-cr-pair", N("a\n\rb\r\r\nc", le="lf"), "a\n\nb\n\nc"),
    basari("ensure-keep-crlf-first", "edge", ["ensure-keep-first-break"], "ensure-keep-first-break",
           N("a\r\nb\nc", fin="ensure"), "a\r\nb\nc\r\n"),
    basari("ensure-keep-cr-first", "edge", ["ensure-keep-first-break"], "ensure-keep-first-break",
           N("x\ry", fin="ensure"), "x\ry\r"),
    basari("ensure-keep-no-break", "edge", ["ensure-keep-no-break"], "ensure-keep-no-break", N("abc", fin="ensure"),
           "abc\n"),
    basari("ensure-ends-cr-keep", "edge", ["ensure-already-ends"], "ensure-already-ends", N("a\r", fin="ensure"), "a\r"),
    basari("ensure-ends-cr-lf", "edge", ["ensure-already-ends", "endings-lf"], "ensure-already-ends",
           N("a\r", le="lf", fin="ensure"), "a\n"),
    basari("ensure-empty-after-trim", "edge", ["ensure-empty-after-trim"], "ensure-empty-after-trim",
           N("  \t", le="lf", trim=True, fin="ensure"), ""),
    basari("step-order", "edge", ["step-order"], "step-order",
           N("a\tb\nc \t \n ", tabs=4, col=True, trim=True, fin="ensure"), "a b\nc\n"),
    basari("nfkc-space-then-collapse", "edge", ["nfkc-space-then-collapse"], "nfkc-space-then-collapse",
           N("a\u3000\u2003b\u3000", "NFKC", col=True, trim=True), "a b"),
    basari("other-whitespace-untouched", "edge", ["other-whitespace-untouched"], "other-whitespace-untouched",
           N("a\u00a0\u00a0b\u3000  \u2028x \u000b\ny\u00a0 \t", col=True, trim=True),
           "a\u00a0\u00a0b\u3000 \u2028x \u000b\ny\u00a0"),
    basari("nfc-reorder", "edge", ["nfc-reorder"], "nfc-reorder", N("q\u0307\u0323\na\u0307\u0323", "NFC"),
           "q\u0323\u0307\n\u1ea1\u0307"),
    basari("strip-only-cr-lf", "edge", ["strip-only-cr-lf"], "strip-only-cr-lf", N("a\u2028\n", fin="strip"),
           "a\u2028"),
    basari("strip-keeps-space", "edge", ["strip-only-cr-lf"], "strip-only-cr-lf", N("b \r\n", fin="strip"), "b "),
    basari("tab-columns-codepoints", "edge", ["tab-columns-codepoints"], "tab-columns-codepoints",
           N("e\u0301\tx\n\U0001F600\ty\n日本\tz", tabs=4), "e\u0301  x\n\U0001F600   y\n日本  z"),
    basari("tab-after-nfc", "edge", ["tab-columns-codepoints", "unicode-nfc"], "tab-columns-codepoints",
           N("e\u0301\tx", "NFC", tabs=4), "\u00e9   x"),
    # sözleşmedeki geçersizler ve şema
    gecersiz("unicode-nfd", N("a", "NFD")),
    gecersiz("unicode-lowercase", N("a", "nfc")),
    gecersiz("collapse-string", N("a", col="true")),
    gecersiz("trim-null", N("a", trim=None)),
    gecersiz("line-endings-cr", N("a", le="cr")),
    gecersiz("final-newline-add", N("a", fin="add")),
    gecersiz("text-number", N(5)),
    gecersiz("text-null", N(None)),
    gecersiz("missing-final-newline", {k: v for k, v in GECERLI.items() if k != "final_newline"}),
    gecersiz("missing-text", {k: v for k, v in GECERLI.items() if k != "text"}),
    gecersiz("extra-field", {**GECERLI, "lowercase": True}),
]
