AD = "text-stats"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count the code points, UTF-8 bytes, lines, blank lines, words and the longest line length of a text, "
            "splitting lines on LF, CRLF or CR and words on Unicode whitespace.")
GOVDE = (
    "Metnin sayısal özetini verir: kod noktası sayısı, UTF-8 bayt uzunluğu, satır sayısı, boş satır sayısı, sözcük "
    "sayısı ve en uzun satırın uzunluğu.\n\n"
    "Girdi: `text` (metin, boş olabilir); zorunlu, başka alan yok.\n\n"
    "Satır bölme: satır sonu LF, CRLF ya da CR'dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil "
    "değildir. Metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz: `\"\"` 0 satır, `\"a\"` 1, "
    "`\"a\\n\"` 1, `\"a\\nb\"` 2, `\"\\n\"` 1 (boş satır), `\"\\n\\n\"` 2.\n\n"
    "Boşluk karakteri: U+0009–U+000D, U+001C–U+001F, U+0020, U+0085, U+00A0, U+1680, U+2000–U+200A, U+2028, "
    "U+2029, U+202F, U+205F, U+3000 (Python 3.12 `str.isspace()` kümesi). Bunlardan yalnız LF ve CR satır böler.\n\n"
    "`characters`: kod noktası sayısı (satır sonları dahil). `bytes_utf8`: UTF-8 bayt uzunluğu. `lines`: satır "
    "sayısı. `blank_lines`: boş ya da yalnız boşluk karakterinden oluşan satır sayısı. `words`: boşluk karakteri "
    "olmayan karakterlerin en uzun kesintisiz dizileri; noktalama sözcüğe dahildir (`\"a,b c\"` 2 sözcük). "
    "`longest_line`: en uzun satırın kod noktası sayısı (satır sonu hariç); satır yoksa 0. Hepsi tam sayı. "
    "Unicode işlemleri Python 3.12 sürümüne (Unicode 15.0.0) göredir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text"],
    "description": "Özetlenecek metin; boş olabilir.",
    "properties": {"text": {"type": "string"}},
}
SAYI = {"type": "integer", "minimum": 0}
ALANLAR = ["characters", "bytes_utf8", "lines", "blank_lines", "words", "longest_line"]
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ALANLAR,
    "description": "Altı negatif olmayan tam sayı.",
    "properties": {k: SAYI for k in ALANLAR},
}
BOLUMLER = ["ascii-prose", "mixed-line-endings", "multibyte"]
SINIRLAR = ["empty-text", "final-line-break"]
UCLAR = ["combining-and-astral", "invisible-non-whitespace", "lf-cr-pair", "longest-line", "punctuation-words",
         "unicode-whitespace", "vertical-whitespace-not-break", "whitespace-only-lines"]
KAPSAM = {
    "ascii-prose": "Yalnız ASCII, LF ile biten iki satırlık düz metin: karakter = bayt.",
    "mixed-line-endings": "LF, CRLF ve CR aynı metinde; her biri bir satır sonu (sözleşme örneği dahil).",
    "multibyte": "Türkçe (2 bayt), CJK (3 bayt) ve emoji (4 bayt) karakterler: kod noktası ile bayt sayısı ayrışır.",
    "empty-text": "Boş metin: bütün sayılar 0; tek boşluklu metin 1 satır, 1 boş satır, 0 sözcük.",
    "final-line-break": "Sondaki satır sonu yeni satır başlatmaz: `a`, `a\\n`, `ab\\r\\n`, `ab\\r` 1 satır; `\\n` 1, "
                        "`\\n\\n` 2 boş satır; `a\\n ` 2 satır.",
    "lf-cr-pair": "LF+CR iki satır sonu, CR+LF bir: `a\\n\\rb` 3 satır, `\\r\\n\\r` 2, `x\\r\\r\\ny` 3.",
    "whitespace-only-lines": "Yalnız boşluk, sekme, U+3000 olan satır boş sayılır; U+00A0 ve harf olan satır sayılmaz.",
    "unicode-whitespace": "U+00A0, U+2000, U+2003, U+200A, U+202F, U+205F, U+3000, U+1680, U+001F sözcük ayırır.",
    "vertical-whitespace-not-break": "U+000B, U+000C, U+0085, U+2028, U+2029, U+001C boşluktur ama satır bölmez; "
                                     "yalnız bunlardan oluşan satır boştur.",
    "invisible-non-whitespace": "U+200B, U+FEFF, U+180E, U+2060, U+0000, U+007F boşluk değildir: sözcük ayırmaz, "
                                "sözcük sayılır, satırı boş yapmaz.",
    "punctuation-words": "Noktalama sözcüğe dahil: `a,b c` 2 sözcük; `--`, `¿qué?`, `(x).` birer sözcük.",
    "combining-and-astral": "Birleşen işaret ayrı kod noktası (`e` + U+0301 = 2); ZWJ emoji dizisi 5 kod noktası, "
                            "18 bayt.",
    "longest-line": "En uzun satır sondaki satır değil; CRLF uzunluğa girmez, sekme 1 kod noktası.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "text-number"
OGRETI = ("Metin LF, CRLF ya da CR ile satırlara bölünür; sondaki satır sonundan sonra yeni satır başlamaz. Karakter "
          "kod noktasıyla, bayt UTF-8 ile sayılır. Sözcük, Python 3.12 boşluk kümesinde olmayan karakterlerin en uzun "
          "dizisidir; satır bölme ise yalnız LF ve CR ile yapılır, öteki dikey boşluklar satır bölmez.")
KAYNAK = ("Özgün kural (sözleşme). Boşluk kümesi Python 3.12 `str.isspace()` kümesi (Unicode 15.0.0 White_Space ile "
          "U+001C–U+001F). Beklenen değerler beceri koşusundan önce elle, satır satır sayılarak yazıldı; bayt sayıları "
          "UTF-8 kodlama tablosundan (U+0080–U+07FF 2, U+0800–U+FFFF 3, üstü 4 bayt). Aritmetik denetim için ayrı, "
          "küçük bir karşı sayıcıyla karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle sayıldı. Gösterim: sonuç sırası (characters, bytes_utf8, lines, blank_lines, words, longest_line).
UTF-8 bayt: U+0000–U+007F 1, U+0080–U+07FF 2, U+0800–U+FFFF 3, U+10000 üstü 4. `\n` LF, `\r` CR.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Boşluk kümesindeki U+000B, U+000C, U+001C–U+001F, U+0085, U+2028, U+2029 satır bölmez (sözleşme satır sonunu
  yalnız LF, CRLF, CR sayar); Python `str.splitlines` bunları böldüğü için ayrı uç olarak sınandı.
- U+180E, U+200B, U+2060, U+FEFF Python 3.12'de boşluk değildir (sözleşmedeki küme onları içermez).

## ascii-prose
`The quick brown fox\njumps over the lazy dog.\n`: satırlar 19 ve 24; 19+1+24+1 = 45 karakter, 45 bayt; 2 satır,
0 boş; 4 + 5 = 9 sözcük; en uzun 24. → (45, 45, 2, 0, 9, 24).

## mixed-line-endings
Sözleşme örneği: `Merhaba dünya\n\n  iki  kelime\r\nson` → satırlar `Merhaba dünya` (13), `` (0),
`  iki  kelime` (13), `son` (3); karakter 13+1+1+13+2+3 = 33; `ü` 2 bayt → 34; 4 satır, 1 boş; sözcük
Merhaba, dünya, iki, kelime, son = 5; en uzun 13. → (33, 34, 4, 1, 5, 13).
`a\nbb\r\nccc\rdddd` → satırlar a, bb, ccc, dddd; 1+1+2+2+3+1+4 = 14 karakter ve bayt; 4 satır, 0 boş, 4 sözcük,
en uzun 4. → (14, 14, 4, 0, 4, 4).

## multibyte
`çğış ÖÜ\n日本語 テキスト\n😀 ok`: satır 1 yedi kod noktası (ç ğ ı ş boşluk Ö Ü), 6·2 + 1 = 13 bayt; satır 2 sekiz
kod noktası (3 + 1 + 4), 7·3 + 1 = 22 bayt; satır 3 dört kod noktası, 4 + 1 + 2 = 7 bayt. Karakter 7+1+8+1+4 = 21,
bayt 13+1+22+1+7 = 44, 3 satır, 0 boş, 2+2+2 = 6 sözcük, en uzun 8. → (21, 44, 3, 0, 6, 8).

## empty-text
`` → (0, 0, 0, 0, 0, 0). ` ` (tek U+0020) → bir satır, yalnız boşluk → (1, 1, 1, 1, 0, 1).

## final-line-break
`a` → (1, 1, 1, 0, 1, 1). `a\n` → (2, 2, 1, 0, 1, 1). `\n` → bir boş satır (1, 1, 1, 1, 0, 0).
`\n\n` → (2, 2, 2, 2, 0, 0). `ab\r\n` → (4, 4, 1, 0, 1, 2). `ab\r` → (3, 3, 1, 0, 1, 2).
`a\n ` → satırlar `a`, ` ` → (3, 3, 2, 1, 1, 1).

## lf-cr-pair
`a\n\rb` → LF, CR: satırlar a, ``, b → (4, 4, 3, 1, 2, 1).
`\r\n\r` → CRLF, CR: iki boş satır → (3, 3, 2, 2, 0, 0).
`x\r\r\ny` → CR, CRLF: satırlar x, ``, y → (5, 5, 3, 1, 2, 1).

## whitespace-only-lines
`` ␠\t␠\n\u3000\n\u00a0x\n `` → satırlar `␠\t␠` (3, boş), `\u3000` (1, boş), `\u00a0x` (2, boş değil).
Karakter 3+1+1+1+2+1 = 9; bayt 3+1+3+1+(2+1)+1 = 12; 3 satır, 2 boş, 1 sözcük (x), en uzun 3. → (9, 12, 3, 2, 1, 3).

## unicode-whitespace
`a` U+00A0 `b` U+2003 `c` U+202F `d` U+205F `e` U+3000 `f` U+1680 `g` U+001F `h` U+2000 `i` U+200A `j`:
10 harf + 9 ayraç = 19 kod noktası; bayt 10 + 2 (U+00A0) + 7·3 + 1 (U+001F) = 34; 1 satır, 0 boş, 10 sözcük,
en uzun 19. → (19, 34, 1, 0, 10, 19).

## vertical-whitespace-not-break
`a` U+000B `b` U+000C `c` U+0085 `d` U+2028 `e` U+2029 `f` U+001C `g` LF U+2028 U+0085:
satır 1 on üç kod noktası (7 harf + 6 ayraç, hiçbiri satır bölmez), bayt 7 + 1 + 1 + 2 + 3 + 3 + 1 = 18;
satır 2 U+2028 U+0085 (2 kod noktası, 3 + 2 = 5 bayt, yalnız boşluk → boş). Karakter 13+1+2 = 16, bayt 18+1+5 = 24,
2 satır, 1 boş, 7 sözcük, en uzun 13. → (16, 24, 2, 1, 7, 13).

## invisible-non-whitespace
`a` U+200B `b` ␠ U+FEFF ␠ U+180E ␠ U+2060 LF U+200B U+0000 U+007F: satır 1 dokuz kod noktası, sözcükler
`a\u200bb`, U+FEFF, U+180E, U+2060 (4); bayt 1+3+1+1+3+1+3+1+3 = 17. Satır 2 üç kod noktası, tek sözcük, boş değil,
bayt 3+1+1 = 5. Karakter 9+1+3 = 13, bayt 17+1+5 = 23, 2 satır, 0 boş, 5 sözcük, en uzun 9. → (13, 23, 2, 0, 5, 9).

## punctuation-words
`a,b c` → (5, 5, 1, 0, 2, 5) (sözleşme). `a,b c -- ¿qué? (x).` → sözcükler `a,b`, `c`, `--`, `¿qué?`, `(x).` = 5;
3+1+1+1+2+1+5+1+4 = 19 kod noktası; `¿` ve `é` ikişer bayt → 21. → (19, 21, 1, 0, 5, 19).

## combining-and-astral
`e` U+0301 ␠ `caf` U+00E9 LF U+1F468 U+200D U+1F469 U+200D U+1F467: satır 1 yedi kod noktası, bayt 1+2+1+3+2 = 9,
2 sözcük; satır 2 beş kod noktası (U+200D boşluk değil → 1 sözcük), bayt 4+3+4+3+4 = 18.
Karakter 7+1+5 = 13, bayt 9+1+18 = 28, 2 satır, 0 boş, 3 sözcük, en uzun 7. → (13, 28, 2, 0, 3, 7).

## longest-line
`abc\r\n\tabcdefgh\r\nab` → satırlar abc (3), `\tabcdefgh` (9), ab (2); karakter 3+2+9+2+2 = 18, bayt 18, 3 satır,
0 boş, 3 sözcük, en uzun 9. → (18, 18, 3, 0, 3, 9).
'''


def S(characters, bytes_utf8, lines, blank_lines, words, longest_line):
    return {"characters": characters, "bytes_utf8": bytes_utf8, "lines": lines, "blank_lines": blank_lines,
            "words": words, "longest_line": longest_line}


def basari(kimlik, case, covers, oracle, metin, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"text": metin},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["mixed-line-endings", "multibyte", "whitespace-only-lines"], "mixed-line-endings",
           "Merhaba dünya\n\n  iki  kelime\r\nson", S(33, 34, 4, 1, 5, 13)),
    basari("ascii-prose", "typical", ["ascii-prose"], "ascii-prose",
           "The quick brown fox\njumps over the lazy dog.\n", S(45, 45, 2, 0, 9, 24)),
    basari("mixed-line-endings", "typical", ["mixed-line-endings"], "mixed-line-endings",
           "a\nbb\r\nccc\rdddd", S(14, 14, 4, 0, 4, 4)),
    basari("multibyte", "typical", ["multibyte"], "multibyte",
           "çğış ÖÜ\n日本語 テキスト\n\U0001F600 ok", S(21, 44, 3, 0, 6, 8)),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", "", S(0, 0, 0, 0, 0, 0)),
    basari("single-space", "boundary", ["empty-text", "whitespace-only-lines"], "empty-text", " ",
           S(1, 1, 1, 1, 0, 1)),
    basari("one-char-no-break", "boundary", ["final-line-break"], "final-line-break", "a", S(1, 1, 1, 0, 1, 1)),
    basari("trailing-lf", "boundary", ["final-line-break"], "final-line-break", "a\n", S(2, 2, 1, 0, 1, 1)),
    basari("only-lf", "boundary", ["final-line-break"], "final-line-break", "\n", S(1, 1, 1, 1, 0, 0)),
    basari("two-lf", "boundary", ["final-line-break"], "final-line-break", "\n\n", S(2, 2, 2, 2, 0, 0)),
    basari("trailing-crlf", "boundary", ["final-line-break"], "final-line-break", "ab\r\n", S(4, 4, 1, 0, 1, 2)),
    basari("trailing-cr", "boundary", ["final-line-break"], "final-line-break", "ab\r", S(3, 3, 1, 0, 1, 2)),
    basari("lf-then-space", "boundary", ["final-line-break", "whitespace-only-lines"], "final-line-break", "a\n ",
           S(3, 3, 2, 1, 1, 1)),
    # uçlar
    basari("lf-cr-pair", "edge", ["lf-cr-pair"], "lf-cr-pair", "a\n\rb", S(4, 4, 3, 1, 2, 1)),
    basari("crlf-then-cr", "edge", ["lf-cr-pair"], "lf-cr-pair", "\r\n\r", S(3, 3, 2, 2, 0, 0)),
    basari("cr-then-crlf", "edge", ["lf-cr-pair"], "lf-cr-pair", "x\r\r\ny", S(5, 5, 3, 1, 2, 1)),
    basari("whitespace-only-lines", "edge", ["whitespace-only-lines"], "whitespace-only-lines",
           " \t \n\u3000\n\u00a0x\n", S(9, 12, 3, 2, 1, 3)),
    basari("unicode-whitespace", "edge", ["unicode-whitespace"], "unicode-whitespace",
           "a\u00a0b\u2003c\u202fd\u205fe\u3000f\u1680g\u001fh\u2000i\u200aj", S(19, 34, 1, 0, 10, 19)),
    basari("vertical-whitespace-not-break", "edge", ["vertical-whitespace-not-break", "whitespace-only-lines"],
           "vertical-whitespace-not-break", "a\u000bb\u000cc\u0085d\u2028e\u2029f\u001cg\n\u2028\u0085",
           S(16, 24, 2, 1, 7, 13)),
    basari("invisible-non-whitespace", "edge", ["invisible-non-whitespace"], "invisible-non-whitespace",
           "a\u200bb \ufeff \u180e \u2060\n\u200b\u0000\u007f", S(13, 23, 2, 0, 5, 9)),
    basari("punctuation-contract", "edge", ["punctuation-words"], "punctuation-words", "a,b c", S(5, 5, 1, 0, 2, 5)),
    basari("punctuation-words", "edge", ["multibyte", "punctuation-words"], "punctuation-words",
           "a,b c -- ¿qué? (x).", S(19, 21, 1, 0, 5, 19)),
    basari("combining-and-astral", "edge", ["combining-and-astral"], "combining-and-astral",
           "e\u0301 caf\u00e9\n\U0001F468\u200d\U0001F469\u200d\U0001F467", S(13, 28, 2, 0, 3, 7)),
    basari("longest-line", "edge", ["longest-line"], "longest-line", "abc\r\n\tabcdefgh\r\nab", S(18, 18, 3, 0, 3, 9)),
    # sözleşmedeki geçersizler ve şema
    gecersiz("text-number", {"text": 5}),
    gecersiz("text-missing", {}),
    gecersiz("text-null", {"text": None}),
    gecersiz("text-bool", {"text": True}),
    gecersiz("text-array", {"text": ["a"]}),
    gecersiz("text-object", {"text": {"a": "b"}}),
    gecersiz("extra-field", {"text": "a", "lang": "tr"}),
]
