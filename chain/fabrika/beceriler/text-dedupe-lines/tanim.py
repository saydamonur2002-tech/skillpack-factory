AD = "text-dedupe-lines"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Remove duplicate lines from a text, keeping the first or the last occurrence of each key in original order; "
            "keys may ignore case (casefold) and surrounding or repeated whitespace; line ends become LF.")
GOVDE = (
    "Yinelenen satırları atar, kalanları özgün sıralarında verir.\n\n"
    "Girdi: `text` (metin), `keep` (`first` ya da `last`), `ignore_case` (mantıksal), `ignore_whitespace` "
    "(mantıksal); dördü de zorunlu, başka alan yok.\n\n"
    "Satır bölme: satır sonu LF, CRLF ya da CR'dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil "
    "değildir. Metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz: `\"\"` 0 satır, `\"a\"` 1, "
    "`\"a\\n\"` 1, `\"a\\nb\"` 2, `\"\\n\"` 1 (boş satır), `\"\\n\\n\"` 2. Başka karakterler (U+0085, U+2028, "
    "U+2029, VT, FF, U+001C–U+001E dahil) satır bölmez.\n\n"
    "Boşluk karakteri: U+0009–U+000D, U+001C–U+001F, U+0020, U+0085, U+00A0, U+1680, U+2000–U+200A, U+2028, "
    "U+2029, U+202F, U+205F, U+3000 (Python 3.12 `str.isspace()` kümesi).\n\n"
    "Her satırın anahtarı: önce `ignore_whitespace` doğruysa baştaki ve sondaki boşluk karakterleri silinir, "
    "içteki her boşluk karakteri dizisi tek U+0020 olur; sonra `ignore_case` doğruysa Python 3.12 `str.casefold()` "
    "uygulanır (yerel ayara bağlı değildir: `I` → `i`, `İ` → i + U+0307, `ı` değişmez). İkisi de yanlışsa anahtar "
    "satırın kendisidir.\n\n"
    "Aynı anahtarlı satırlardan `first` ilkini, `last` sonuncusunu tutar. Tutulan satırlar metindeki sıralarıyla, "
    "özgün halleriyle (anahtar değil) yazılır. Boş satırlar da satırdır ve aynı kurala girer.\n\n"
    "Çıktı metni: tutulan satırlar LF ile birleştirilir; girdi bir satır sonuyla bitiyorsa ve en az bir satır "
    "tutulduysa sona LF eklenir. Satır sonları LF'ye döner. Sonuç `text` ve `removed` (atılan satır sayısı).\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Unicode işlemleri Python "
    "3.12 (Unicode 15.0.0) sürümüne göredir; yerel ayar, saat ve ortam kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["text", "keep", "ignore_case", "ignore_whitespace"],
    "description": "Metin, tutulacak kopya (first/last) ve anahtar seçenekleri; dördü zorunlu.",
    "properties": {
        "text": {"type": "string"},
        "keep": {"enum": ["first", "last"]},
        "ignore_case": {"type": "boolean"},
        "ignore_whitespace": {"type": "boolean"},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "removed"],
    "properties": {
        "text": {"type": "string", "description": "Tutulan satırlar LF ile; girdi satır sonuyla bitiyorsa sonda LF."},
        "removed": {"type": "integer", "minimum": 0, "description": "Atılan satır sayısı."},
    },
}
BOLUMLER = ["exact-keys", "ignore-both", "ignore-case", "ignore-whitespace", "keep-first", "keep-last"]
SINIRLAR = ["all-duplicates", "empty-text", "no-duplicates", "only-line-ends", "single-line"]
UCLAR = ["casefold-special", "empty-lines", "lf-cr-two-breaks", "line-endings", "non-break-separators",
         "original-form-kept", "trailing-line-end", "whitespace-only-lines", "whitespace-set"]
KAPSAM = {
    "exact-keys": "İki seçenek de yanlış: anahtar satırın kendisi; `A`, ` a`, `a ` ayrı satırlardır.",
    "ignore-case": "Yalnız `ignore_case`: casefold anahtarı, boşluklar korunur.",
    "ignore-whitespace": "Yalnız `ignore_whitespace`: kırpma ve iç boşluk dizisini tek boşluğa indirme, harf korunur.",
    "ignore-both": "İki seçenek birlikte (sözleşme örneği dahil): önce boşluk, sonra casefold.",
    "keep-first": "`keep` `first`: her anahtarın ilk satırı kalır.",
    "keep-last": "`keep` `last`: her anahtarın son satırı kalır, sonuç yine metin sırasıyla.",
    "empty-text": "Boş metin 0 satırdır: sonuç boş metin, `removed` 0, sona LF eklenmez.",
    "only-line-ends": "Yalnız satır sonlarından oluşan metin: `\\n` 1 boş satır, `\\n\\n` 2, üç CRLF 3; sonuç `\\n`.",
    "single-line": "Tek satır: satır sonsuz `tek` aynen; `tek` + CRLF → `tek` + LF.",
    "no-duplicates": "Yinelenen yok: metin aynen (satır sonu LF), `removed` 0.",
    "all-duplicates": "Bütün satırlar aynı: tek satır kalır, `removed` satır sayısı − 1.",
    "line-endings": "LF, CRLF ve CR karışık: hepsi satır sonu, çıktıda LF.",
    "lf-cr-two-breaks": "LF+CR iki satır sonudur (arada boş satır); CR+CRLF de iki.",
    "trailing-line-end": "Sondaki satır sonu boş satır başlatmaz; çıktı da LF ile biter. Satır sonsuz girdi LF'siz biter.",
    "empty-lines": "Boş satırlar yinelenen satır gibi atılır; `first` ve `last` farklı konumu tutar.",
    "whitespace-only-lines": "`ignore_whitespace` ile yalnız boşluktan oluşan satırın anahtarı boş metindir, boş "
                             "satırla aynıdır.",
    "non-break-separators": "U+2028, U+0085, VT, FF, U+001C satır bölmez; boşluk sayılmadıkça satırlar ayrıdır.",
    "whitespace-set": "Sözleşmedeki 27 satır içi boşluk karakteri tek U+0020'ye iner; U+200B, U+FEFF, U+180E boşluk "
                      "değildir.",
    "casefold-special": "`İ` → i + U+0307, `ı` değişmez, `ß` → `ss`, `Σ`/`ς` → `σ`, Kelvin işareti → `k`.",
    "original-form-kept": "Sonuçta anahtar değil tutulan satırın özgün hali yazılır (harf ve boşluklar dahil).",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "keep-all"
OGRETI = ("Metin LF, CRLF ve CR satır sonlarından bölünür; sondaki satır sonu yeni satır açmaz. Her satıra bir "
          "anahtar verilir: istenirse boşluklar kırpılıp tek boşluğa indirilir, istenirse casefold uygulanır. Aynı "
          "anahtarlı satırlardan ilki ya da sonuncusu kalır; kalanlar özgün halleriyle, metin sırasıyla LF ile "
          "birleştirilir ve girdi satır sonuyla bittiyse sona LF eklenir.")
KAYNAK = ("Kurallar sözleşmenin metnidir: satır bölme (LF, CRLF, CR), Python 3.12 `str.isspace()` boşluk kümesi ve "
          "Python 3.12 `str.casefold()` (Unicode 15.0.0 CaseFolding.txt, tam katlama). Beklenen değerler beceri "
          "koşusundan önce elle, satır satır anahtar yazılarak hesaplandı; ayrıca test tasarımcısının kendi küçük "
          "karşı-sınama betiğiyle (beceri kodu değil) karşılaştırıldı.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: metin LF, CRLF, CR'den satırlara bölündü (sondaki satır sonu yeni satır açmaz), her satırın
anahtarı yazıldı, `first` için ilk, `last` için son görülen anahtar işaretlendi, tutulanlar metin sırasıyla LF ile
birleştirildi; girdi satır sonuyla bitiyorsa sona LF eklendi. `removed` = satır sayısı − tutulan. Aşağıda `\n` LF,
`\r` CR, `·` U+0020'dir; `[...]` satır listesi, `<...>` anahtar listesidir.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Satır sonu olarak yalnız LF, CRLF, CR sayıldı; U+0085, U+2028, U+2029, VT, FF, U+001C–U+001E satır içinde
  kalır (Python `str.splitlines()` bunları böler; sözleşme bölmez). Bunlar boşluk kümesinde olduğundan
  `ignore_whitespace` ile tek U+0020'ye iner.
- CR boşluk kümesindedir ama satır sonu olduğundan satır içinde bulunamaz.

## ignore-both
Sözleşme örneği `Elma\nelma\n·armut\nElma\narmut\n`, iki seçenek doğru: [Elma, elma, ·armut, Elma, armut] →
<elma, elma, armut, elma, armut>. `first`: 1. ve 3. satır → `Elma\n·armut\n`, removed 3.
`last`: elma son 4., armut son 5. → `Elma\narmut\n`, removed 3.
`··Merhaba···Dünya\nmerhaba dünya\nMERHABA\tDÜNYA··\nmerhaba\n`, `first`: <merhaba·dünya ×3, merhaba> →
1. ve 4. satır → `··Merhaba···Dünya\nmerhaba\n`, removed 2.

## exact-keys
`a\nb\na\nA\n·a\na·\nb`, iki seçenek yanlış: [a, b, a, A, ·a, a·, b], anahtarlar aynı.
`first`: a(1), b(2), A(4), ·a(5), a·(6) → `a\nb\nA\n·a\na·`, removed 2 (girdi satır sonsuz biter, sonda LF yok).
`last`: a son 3., b son 7. → sıra a(3), A(4), ·a(5), a·(6), b(7) → `a\nA\n·a\na·\nb`, removed 2.

## ignore-case
`Apple\nAPPLE\napple pie\nApple Pie\n·apple`, yalnız casefold: <apple, apple, apple·pie, apple·pie, ·apple>.
`first` → `Apple\napple pie\n·apple`, removed 2.

## ignore-whitespace
`a·b\n·a··b·\nA·b\na\tb\nab`, yalnız boşluk: <a·b, a·b, A·b, a·b, ab>. `last`: a·b son 4. →
A·b(3), a\tb(4), ab(5) → `A·b\na\tb\nab`, removed 2.

## empty-text
`""` → 0 satır → `""`, removed 0 (`first` ve `last` aynı).

## only-line-ends
`\n` → [""] → `\n`, removed 0. `\n\n` → ["", ""] → `\n`, removed 1. `\r\n\r\n\r\n` → üç boş satır → `\n`, removed 2.

## single-line
`tek` → `tek`, removed 0. `tek\r\n` → [tek], satır sonuyla biter → `tek\n`, removed 0.

## no-duplicates
`a\nb\nc\n` → `a\nb\nc\n`, removed 0.

## all-duplicates
`x\nx\nx\nx`, `last` → son x(4) → `x`, removed 3.

## line-endings
`a\r\nb\rc\nd`, iki seçenek yanlış → [a, b, c, d] → `a\nb\nc\nd`, removed 0.
`a\r\na\ra\n` → [a, a, a], satır sonuyla biter → `a\n`, removed 2.

## lf-cr-two-breaks
`a\n\rb` → [a, "", b] → `a\n\nb`, removed 0. `a\r\r\n` → [a, ""] (CR, sonra CRLF) → `a\n` + `` + `\n` = `a\n\n`,
removed 0. `x\n\rx` `first` → [x, "", x] → x(1), ""(2) → `x\n`, removed 1 (son LF boş satırın ayracıdır; girdi
satır sonuyla bitmez).

## trailing-line-end
Sözleşme örneği ve `tek\r\n`, `a\r\na\ra\n`: satır sonuyla biten girdi LF ile biter. `exact-keys`, `line-endings`:
satır sonsuz biten girdi LF'siz biter.

## empty-lines
`a\n\nb\n\nc\n`, iki seçenek yanlış: [a, "", b, "", c]. `first` → a, ""(2), b, c → `a\n\nb\nc\n`, removed 1.
`last` → a, b, ""(4), c → `a\nb\n\nc\n`, removed 1.

## whitespace-only-lines
`·\n\t\n\u3000\n\nx`, yalnız boşluk: <"", "", "", "", x> → `first`: ·(1), x(5) → `·\nx`, removed 3.

## non-break-separators
`a\u2028b\na\x85b\na\x0bb\na\x0cb\na\x1cb`: 5 satır (yalnız LF böler).
İki seçenek yanlış → 5 ayrı anahtar → metin aynen, removed 0.
Yalnız boşluk, `first` → hepsi <a·b> → `a\u2028b`, removed 4.

## whitespace-set
Satırlar sırasıyla: `a` + c + `b` (c sözleşmedeki 27 satır içi boşluk karakteri: U+0020, U+0009, U+000B, U+000C,
U+001C–U+001F, U+0085, U+00A0, U+1680, U+2000–U+200A, U+2028, U+2029, U+202F, U+205F, U+3000), sonra `a\u200bb`,
`a\ufeffb`, `a\u180eb`, sonra `\u2003a·\t\u3000·b\u00a0` (31 satır, satır sonsuz biter). Yalnız boşluk, `first`:
ilk 27 satır ve son satır <a·b>; diğer üçü ayrı → `a·b\na\u200bb\na\ufeffb\na\u180eb`, removed 27.

## casefold-special
`İstanbul\nistanbul\nISTANBUL\nıstanbul\ni\u0307stanbul`, yalnız casefold: <i\u0307stanbul, istanbul, istanbul,
ıstanbul, i\u0307stanbul> → `first`: 1, 2, 4 → `İstanbul\nistanbul\nıstanbul`, removed 2.
`Straße\nSTRASSE\nstrasse\nΣΑΣ\nσας\n\u212a\nk`, yalnız casefold, `last`: <strasse ×3, σασ ×2, k ×2> →
strasse(3), σας(5), k(7) → `strasse\nσας\nk`, removed 4.

## original-form-kept
Sözleşme örneği `last`: anahtar elma, armut ama yazılan `Elma`, `armut` (4. ve 5. satırın kendisi);
`ignore-whitespace`: yazılan `a\tb` (anahtarı a·b); `··Merhaba···Dünya` boşluklarıyla kalır.

## keep-first
`ignore-both`, `exact-keys`, `ignore-case`, `casefold-special` vektörlerinde `first` hesabı.

## keep-last
`ignore-both` (sözleşme `last`), `exact-keys` `last`, `ignore-whitespace`, `all-duplicates`, `casefold-special`
ikinci vektörde `last` hesabı.
'''

D = lambda text, keep="first", ic=False, iw=False: {  # noqa: E731
    "text": text, "keep": keep, "ignore_case": ic, "ignore_whitespace": iw}
R = lambda text, removed: {"text": text, "removed": removed}  # noqa: E731
ORNEK = "Elma\nelma\n armut\nElma\narmut\n"
EXACT = "a\nb\na\nA\n a\na \nb"
WS_ICI = [" ", "\t", "\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x1f", "\x85", "\xa0", "\u1680",
          "\u2000", "\u2001", "\u2002", "\u2003", "\u2004", "\u2005", "\u2006", "\u2007", "\u2008", "\u2009", "\u200a",
          "\u2028", "\u2029", "\u202f", "\u205f", "\u3000"]
WS_METIN = "\n".join(["a" + c + "b" for c in WS_ICI] + ["a\u200bb", "a\ufeffb", "a\u180eb", "\u2003a \t\u3000 b\xa0"])
AYRAC = "a\u2028b\na\x85b\na\x0bb\na\x0cb\na\x1cb"
GECERLI = D("a\na")


def gecersiz(kimlik, girdi):
    return {"id": kimlik, "case": "invalid", "covers": [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["ignore-both", "keep-first", "trailing-line-end"],
     "oracle": "ignore-both", "input": D(ORNEK, "first", True, True), "expected": R("Elma\n armut\n", 3)},
    {"id": "ornek-last", "case": "typical", "covers": ["ignore-both", "keep-last", "original-form-kept"],
     "oracle": "ignore-both", "input": D(ORNEK, "last", True, True), "expected": R("Elma\narmut\n", 3)},
    {"id": "ignore-both-spaces", "case": "typical", "covers": ["ignore-both", "keep-first", "original-form-kept"],
     "oracle": "ignore-both",
     "input": D("  Merhaba   Dünya\nmerhaba dünya\nMERHABA\tDÜNYA  \nmerhaba\n", "first", True, True),
     "expected": R("  Merhaba   Dünya\nmerhaba\n", 2)},
    {"id": "exact-keys-first", "case": "typical", "covers": ["exact-keys", "keep-first", "trailing-line-end"],
     "oracle": "exact-keys", "input": D(EXACT, "first"), "expected": R("a\nb\nA\n a\na ", 2)},
    {"id": "exact-keys-last", "case": "typical", "covers": ["exact-keys", "keep-last"], "oracle": "exact-keys",
     "input": D(EXACT, "last"), "expected": R("a\nA\n a\na \nb", 2)},
    {"id": "ignore-case", "case": "typical", "covers": ["ignore-case", "keep-first"], "oracle": "ignore-case",
     "input": D("Apple\nAPPLE\napple pie\nApple Pie\n apple", "first", True, False),
     "expected": R("Apple\napple pie\n apple", 2)},
    {"id": "ignore-whitespace", "case": "typical", "covers": ["ignore-whitespace", "keep-last", "original-form-kept"],
     "oracle": "ignore-whitespace", "input": D("a b\n a  b \nA b\na\tb\nab", "last", False, True),
     "expected": R("A b\na\tb\nab", 2)},
    # sınırlar
    {"id": "empty-text", "case": "boundary", "covers": ["empty-text"], "oracle": "empty-text",
     "input": D("", "first", True, True), "expected": R("", 0)},
    {"id": "empty-text-last", "case": "boundary", "covers": ["empty-text"], "oracle": "empty-text",
     "input": D("", "last"), "expected": R("", 0)},
    {"id": "only-lf", "case": "boundary", "covers": ["only-line-ends"], "oracle": "only-line-ends",
     "input": D("\n"), "expected": R("\n", 0)},
    {"id": "only-two-lf", "case": "boundary", "covers": ["empty-lines", "only-line-ends"], "oracle": "only-line-ends",
     "input": D("\n\n"), "expected": R("\n", 1)},
    {"id": "only-three-crlf", "case": "boundary", "covers": ["line-endings", "only-line-ends"],
     "oracle": "only-line-ends", "input": D("\r\n\r\n\r\n", "last"), "expected": R("\n", 2)},
    {"id": "single-line", "case": "boundary", "covers": ["single-line"], "oracle": "single-line",
     "input": D("tek"), "expected": R("tek", 0)},
    {"id": "single-line-crlf", "case": "boundary", "covers": ["single-line", "trailing-line-end"],
     "oracle": "single-line", "input": D("tek\r\n", "last", True, True), "expected": R("tek\n", 0)},
    {"id": "no-duplicates", "case": "boundary", "covers": ["no-duplicates"], "oracle": "no-duplicates",
     "input": D("a\nb\nc\n", "first", True, True), "expected": R("a\nb\nc\n", 0)},
    {"id": "all-duplicates", "case": "boundary", "covers": ["all-duplicates", "keep-last"], "oracle": "all-duplicates",
     "input": D("x\nx\nx\nx", "last"), "expected": R("x", 3)},
    # uçlar
    {"id": "line-endings-mixed", "case": "edge", "covers": ["line-endings"], "oracle": "line-endings",
     "input": D("a\r\nb\rc\nd"), "expected": R("a\nb\nc\nd", 0)},
    {"id": "line-endings-duplicates", "case": "edge", "covers": ["line-endings", "trailing-line-end"],
     "oracle": "line-endings", "input": D("a\r\na\ra\n"), "expected": R("a\n", 2)},
    {"id": "lf-cr", "case": "edge", "covers": ["lf-cr-two-breaks"], "oracle": "lf-cr-two-breaks",
     "input": D("a\n\rb"), "expected": R("a\n\nb", 0)},
    {"id": "cr-crlf", "case": "edge", "covers": ["lf-cr-two-breaks", "trailing-line-end"],
     "oracle": "lf-cr-two-breaks", "input": D("a\r\r\n"), "expected": R("a\n\n", 0)},
    {"id": "lf-cr-duplicate", "case": "edge", "covers": ["empty-lines", "lf-cr-two-breaks"],
     "oracle": "lf-cr-two-breaks", "input": D("x\n\rx"), "expected": R("x\n", 1)},
    {"id": "empty-lines-first", "case": "edge", "covers": ["empty-lines"], "oracle": "empty-lines",
     "input": D("a\n\nb\n\nc\n"), "expected": R("a\n\nb\nc\n", 1)},
    {"id": "empty-lines-last", "case": "edge", "covers": ["empty-lines", "keep-last"], "oracle": "empty-lines",
     "input": D("a\n\nb\n\nc\n", "last"), "expected": R("a\nb\n\nc\n", 1)},
    {"id": "whitespace-only-lines", "case": "edge", "covers": ["whitespace-only-lines"],
     "oracle": "whitespace-only-lines", "input": D(" \n\t\n\u3000\n\nx", "first", False, True),
     "expected": R(" \nx", 3)},
    {"id": "non-break-separators-exact", "case": "edge", "covers": ["non-break-separators"],
     "oracle": "non-break-separators", "input": D(AYRAC), "expected": R(AYRAC, 0)},
    {"id": "non-break-separators-ws", "case": "edge", "covers": ["non-break-separators", "whitespace-set"],
     "oracle": "non-break-separators", "input": D(AYRAC, "first", False, True), "expected": R("a\u2028b", 4)},
    {"id": "whitespace-set", "case": "edge", "covers": ["whitespace-set"], "oracle": "whitespace-set",
     "input": D(WS_METIN, "first", False, True), "expected": R("a b\na\u200bb\na\ufeffb\na\u180eb", 27)},
    {"id": "casefold-dotted-i", "case": "edge", "covers": ["casefold-special"], "oracle": "casefold-special",
     "input": D("İstanbul\nistanbul\nISTANBUL\nıstanbul\ni\u0307stanbul", "first", True, False),
     "expected": R("İstanbul\nistanbul\nıstanbul", 2)},
    {"id": "casefold-sharp-s-sigma", "case": "edge", "covers": ["casefold-special", "keep-last"],
     "oracle": "casefold-special",
     "input": D("Straße\nSTRASSE\nstrasse\nΣΑΣ\nσας\n\u212a\nk", "last", True, False),
     "expected": R("strasse\nσας\nk", 4)},
    # sözleşmedeki geçersizler
    gecersiz("keep-all", D("a\na", "all")),
    gecersiz("ignore-case-int", D("a\na", "first", 1, False)),
    # şema ve alan kuralları
    gecersiz("ignore-whitespace-int", D("a\na", "first", False, 0)),
    gecersiz("ignore-case-string", D("a\na", "first", "true", False)),
    gecersiz("ignore-whitespace-null", D("a\na", "first", False, None)),
    gecersiz("keep-case", D("a\na", "First")),
    gecersiz("keep-null", D("a\na", None)),
    gecersiz("keep-bool", D("a\na", True)),
    gecersiz("text-number", D(5)),
    gecersiz("text-null", D(None)),
    gecersiz("text-array", D(["a", "a"])),
    gecersiz("missing-text", {"keep": "first", "ignore_case": False, "ignore_whitespace": False}),
    gecersiz("missing-keep", {"text": "a", "ignore_case": False, "ignore_whitespace": False}),
    gecersiz("missing-ignore-case", {"text": "a", "keep": "first", "ignore_whitespace": False}),
    gecersiz("missing-ignore-whitespace", {"text": "a", "keep": "first", "ignore_case": False}),
    gecersiz("extra-field", {**GECERLI, "sort": False}),
]
