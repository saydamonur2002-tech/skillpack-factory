AD = "glossary-replace"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Replace glossary terms in a text by scanning left to right and taking the longest matching source at "
            "each position, optionally ignoring case code point by code point and requiring whole-word boundaries.")
GOVDE = (
    "Metindeki terimleri sözlükteki karşılıklarıyla değiştirir (terim sözlüğüyle çeviri ya da düzeltme). Kaynak: en "
    "sol en uzun eşleşmeyle sözlük değiştirme; özgün uygulama.\n\n"
    "Girdi: `text` (metin), `glossary` (dizi: `{\"source\": metin, \"target\": metin}`), `ignore_case` ve "
    "`whole_word` (mantıksal); hepsi zorunlu, başka alan yok. `glossary` 1–500 öğe; `source` 1–100 kod noktası; "
    "`target` 0–200 kod noktası; aynı `source` (karşılaştırma kuralına göre) iki kez geçemez.\n\n"
    "Karşılaştırma kod noktası kod noktasıdır; `ignore_case` doğruysa her kod noktası c, `c.lower()` tek kod "
    "noktasıysa ona, değilse kendisine eşlenerek karşılaştırılır (keyword-in-context ile aynı kural).\n\n"
    "`whole_word` doğruysa eşleşmenin hemen öncesi ve hemen sonrası (varsa) Unicode genel kategorisi L ya da N olan "
    "karakter ya da `_` olamaz.\n\n"
    "Tarama soldan sağa: her konumda bu konumda başlayan ve kurallara uyan girdiler arasından `source`'u en uzun "
    "olan, eşitlikte listede önce gelen seçilir; `target` yazılır ve tarama eşleşmenin sonundan sürer. Uyan yoksa "
    "karakter olduğu gibi yazılır ve bir sonraki konuma geçilir. Yazılan `target` yeniden taranmaz. `replacements` "
    "yapılan değiştirme sayısıdır.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz. Unicode işlemleri Python 3.12 (Unicode 15.0.0) sürümüne göredir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "glossary", "ignore_case", "whole_word"],
    "description": "Metin, terim sözlüğü (1–500; source 1–100, target 0–200 kod noktası) ve iki eşleşme seçeneği.",
    "properties": {
        "text": {"type": "string"},
        "glossary": {"type": "array", "minItems": 1, "maxItems": 500, "items": {
            "type": "object", "additionalProperties": False, "required": ["source", "target"],
            "properties": {"source": {"type": "string", "minLength": 1, "maxLength": 100},
                           "target": {"type": "string", "maxLength": 200}}}},
        "ignore_case": {"type": "boolean"},
        "whole_word": {"type": "boolean"},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "replacements"],
    "description": "Değiştirilmiş metin ve yapılan değiştirme sayısı.",
    "properties": {"text": {"type": "string"}, "replacements": {"type": "integer", "minimum": 0}},
}
BOLUMLER = ["exact-substring", "exact-whole-word", "ignore-case-substring", "ignore-case-whole-word"]
SINIRLAR = ["empty-text", "glossary-size", "source-length", "target-length"]
UCLAR = ["boundary-on-original-text", "combining-mark-boundary", "dotted-capital-i", "duplicate-source-rule",
         "empty-target", "leftmost-before-longest", "longest-at-position", "longest-fails-whole-word", "no-rescan",
         "non-overlap", "single-code-point-rule", "whole-word-boundaries"]
KAPSAM = {
    "exact-substring": "`ignore_case` ve `whole_word` yanlış: yalnız aynı kod noktaları, sözcük içinde de.",
    "exact-whole-word": "Harf duyarlı ve tam sözcük: `Fatura` ve `faturalar` değişmez.",
    "ignore-case-substring": "Harf duyarsız, sözcük içinde de: `Fatura` ve `faturalar` içindeki `fatura` değişir.",
    "ignore-case-whole-word": "Harf duyarsız ve tam sözcük; `-` öncesi sınır sayılır (sözleşme örneği).",
    "empty-text": "Boş metin: `\"\"`, 0.",
    "glossary-size": "1 ve 500 girdi geçerli; boş dizi ve 501 girdi INVALID_INPUT.",
    "source-length": "1 kod noktası ve 100 kod noktası (100 emoji) geçerli; boş ve 101 INVALID_INPUT.",
    "target-length": "Boş ve 200 kod noktalı target geçerli; 201 INVALID_INPUT.",
    "boundary-on-original-text": "Sınır özgün metne bakılır, yazılan target'a değil: `--` içinde `-` → `x` iki kez.",
    "combining-mark-boundary": "Birleşen işaret (U+0301, Mn) L/N değildir: ardından gelse de tam sözcük sayılır.",
    "dotted-capital-i": "`İ` küçük harfi iki kod noktası: `İstanbul` kaynağı `istanbul` ile eşleşmez, "
                        "`İSTANBUL` ile eşleşir.",
    "duplicate-source-rule": "Yineleme karşılaştırma kuralıyla: harf duyarlıda `Fatura`/`fatura` geçerli, harf "
                             "duyarsızda INVALID_INPUT; `İ`/`i` harf duyarsızda da ayrı; Kelvin `K`/`k` aynı.",
    "empty-target": "Boş target silme yapar ve sayılır.",
    "leftmost-before-longest": "Önce en sol konum: sonraki konumdaki daha uzun kaynak beklenmez.",
    "longest-at-position": "Aynı konumda en uzun kaynak, listedeki sırası ne olursa olsun.",
    "longest-fails-whole-word": "En uzun kaynak sınır kuralına uymazsa uyan daha kısa kaynak seçilir; hiçbiri "
                                "uymazsa değişmez.",
    "no-rescan": "Yazılan target yeniden taranmaz: `a→b`, `b→a` takası; `x→xx`; target ile metnin birleşimi "
                 "yeni eşleşme yapmaz.",
    "non-overlap": "Eşleşmeler örtüşmez: `aaaa`/`aa` 2, `aaa`/`aa` 1.",
    "single-code-point-rule": "`I`→`i`, Kelvin `K`→`k`, `Σ`→`σ` (`ς` değil), `ẞ`→`ß` (`SS` değil); `ı` ve `İ` "
                              "kendileri kalır.",
    "whole-word-boundaries": "`_`, rakam (Arap-Hint dahil) ve harf sınır değildir; `(`, `)`, `.`, boşluk, metin "
                             "başı ve sonu sınırdır.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "source-empty"
OGRETI = ("Metin soldan sağa taranır. Her konumda o konumda başlayıp kurallara uyan kaynaklardan en uzunu seçilir, "
          "karşılığı yazılır ve tarama eşleşmenin sonundan sürer; uyan yoksa karakter aynen yazılır. Harf "
          "duyarsızlıkta her kod noktası, küçük harfi tek kod noktasıysa ona eşlenir. Tam sözcükte eşleşmenin iki "
          "yanındaki özgün karakter harf, rakam ya da alt çizgi olamaz.")
KAYNAK = ("Özgün kural (sözleşme): en sol en uzun eşleşmeyle sözlük değiştirme. Harf eşlemesi Python 3.12 "
          "`str.lower()` (Unicode 15.0.0), sınır kümesi genel kategori L* ve N* ile `_`. Beklenen değerler beceri "
          "koşusundan önce elle, metin kod noktası kod noktası taranarak yazıldı; karalamada sözleşme metninden ayrı "
          "küçük bir karşı betikle karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle tarandı. Gösterim: metin → sonuç metni, değiştirme sayısı. `c.lower()` değerleri Unicode 15.0.0
(Python 3.12) tablosundan: `İ` → `i̇` (iki kod noktası, eşlenmez), `I` → `i`, U+212A → `k`, `Σ` → `σ`,
`ς` → `ς`, U+1E9E → `ß`, `ı` → `ı`.

Notlar:
- "Eşitlikte listede önce gelen" kuralına vektör yazılamadı: aynı konumda aynı uzunlukta eşleşen iki kaynak
  karşılaştırma kuralına göre aynıdır ve yineleme kuralı bunu zaten reddeder.
- Sınır kuralı özgün metindeki komşu karaktere uygulanır (eşleşme özgün metindedir).

## ignore-case-whole-word
Sözleşme örneği: `Fatura ve faturalar, e-fatura.` → `invoice ve invoices, e-invoice.`, 3.

## exact-substring
`Fatura ve faturalar` [fatura → invoice], ikisi yanlış → `Fatura ve invoicelar`, 1.

## ignore-case-substring
Aynı metin, ignore_case → `invoice ve invoicelar`, 2.

## exact-whole-word
`fatura Fatura faturalar` [fatura → invoice], whole_word → `invoice Fatura faturalar`, 1.

## empty-text
`` → ``, 0.

## glossary-size
Tek girdi: `kedi` [kedi → cat] → `cat`, 1. 500 girdi w000…w499 → 0…499 (`w123` → `123`);
`w123 w499 w000` → `123 499 0`, 3.

## source-length
1 kod noktası: `a-b` [a → x] → `x-b`, 1. 100 emoji (U+1F600) kaynak, metin 101 emoji → `ok` + bir emoji, 1.

## target-length
200 kez `z` target: `a` → 200 `z`, 1. Boş target: empty-target.

## empty-target
`Gönderin lütfen, lütfen.` [` lütfen` → ``] → `Gönderin,.`, 2.

## longest-at-position
[a → 1, ab → 2, abc → 3], `abcab a` → konum 0 `abc` → 3; konum 3 `ab` → 2; boşluk; konum 6 `a` → 1 →
`32 1`, 3. [abc → 3, a → 1], `ab` → `abc` sığmaz, `a` → `1b`, 1.

## leftmost-before-longest
[bcd → Y, ab → X], `xabcd` → `x`; konum 1 `ab` → X; konum 3 `cd` → `xXcd`, 1.

## longest-fails-whole-word
[fatura → F, fatura-l → G], whole_word, `fatura-lar faturalar`: konum 0 `fatura-l` sonrası `a` → olmaz;
`fatura` sonrası `-` → F. `faturalar`: `fatura` sonrası `l` → olmaz → `F-lar faturalar`, 1.

## whole-word-boundaries
[kod → K], whole_word, `kod _kod kod_ 3kod kod3 (kod). ٣kod kod٣ ékod kod` →
baş (sonrası boşluk) K; `_kod` öncesi `_`; `kod_` sonrası `_`; `3kod`, `kod3`, `٣kod`, `kod٣` rakam (Nd);
`(kod)` K; `ékod` öncesi `é` (Ll); son K → `K _kod kod_ 3kod kod3 (K). ٣kod kod٣ ékod K`, 3.

## combining-mark-boundary
[kod → K], whole_word, `kod` + U+0301 + ` akod` + U+0301 → ilki sonrası U+0301 (Mn) → K + U+0301; `akod`
öncesi `a` → değişmez → `K` U+0301 ` akod` U+0301, 1.

## boundary-on-original-text
[- → x], whole_word, `--` → konum 0 sonrası `-` (sınır) → x; konum 1 öncesi özgün `-` → x → `xx`, 2.

## no-rescan
[a → b, b → a], `abba` → `baab`, 4. [x → xx], `xx` → `xxxx`, 2. [c → a, ab → Z], `cb ab` → `c` → a; `b`
kalır; boşluk; `ab` → Z → `ab Z`, 2.

## non-overlap
[aa → X], `aaaa a` → `XX a`, 2; `aaa` → `Xa`, 1.

## single-code-point-rule
[i → [i], k → [k], σ → [s], ß → [ss]], ignore_case, `İ I ı i K k K Σ ς σ ẞ SS ß` (ilk K U+212A) →
`İ [i] ı [i] [k] [k] [k] [s] ς [s] [ss] SS [ss]`, 9.

## dotted-capital-i
[İstanbul → IST], ignore_case, `İstanbul istanbul İSTANBUL` → `IST istanbul IST`, 2.

## duplicate-source-rule
Harf duyarlı [Fatura → Invoice, fatura → invoice], `Fatura fatura` → `Invoice invoice`, 2.
Harf duyarsız [İ → A, i → B], `İiI` → `ABB`, 3. Harf duyarsız `Fatura`/`fatura` ve U+212A/`k` INVALID_INPUT.
'''

GR = lambda metin, sozluk, harf, sozcuk: {"text": metin, "glossary": sozluk, "ignore_case": harf,  # noqa: E731
                                          "whole_word": sozcuk}
G = lambda *ciftler: [{"source": s, "target": t} for s, t in ciftler]  # noqa: E731
S = lambda metin, sayi: {"text": metin, "replacements": sayi}  # noqa: E731
G500 = [{"source": f"w{i:03d}", "target": str(i)} for i in range(500)]
EMOJI = "\U0001F600"
KELVIN = "\u212a"


def basari(kimlik, case, covers, oracle, girdi, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": beklenen}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["ignore-case-whole-word", "longest-at-position", "whole-word-boundaries"],
           "ignore-case-whole-word",
           GR("Fatura ve faturalar, e-fatura.", G(("fatura", "invoice"), ("faturalar", "invoices")), True, True),
           S("invoice ve invoices, e-invoice.", 3)),
    basari("exact-substring", "typical", ["exact-substring"], "exact-substring",
           GR("Fatura ve faturalar", G(("fatura", "invoice")), False, False), S("Fatura ve invoicelar", 1)),
    basari("ignore-case-substring", "typical", ["ignore-case-substring"], "ignore-case-substring",
           GR("Fatura ve faturalar", G(("fatura", "invoice")), True, False), S("invoice ve invoicelar", 2)),
    basari("exact-whole-word", "typical", ["exact-whole-word"], "exact-whole-word",
           GR("fatura Fatura faturalar", G(("fatura", "invoice")), False, True), S("invoice Fatura faturalar", 1)),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", GR("", G(("a", "b")), True, True), S("", 0)),
    basari("one-entry", "boundary", ["glossary-size"], "glossary-size", GR("kedi", G(("kedi", "cat")), False, True),
           S("cat", 1)),
    basari("entries-500", "boundary", ["glossary-size"], "glossary-size",
           GR("w123 w499 w000", G500, False, False), S("123 499 0", 3)),
    gecersiz("entries-501", GR("w000", G500 + G(("w500", "500")), False, False), ["glossary-size"]),
    gecersiz("glossary-empty", GR("a", [], False, False), ["glossary-size"]),
    basari("source-one-code-point", "boundary", ["source-length"], "source-length",
           GR("a-b", G(("a", "x")), False, False), S("x-b", 1)),
    basari("source-100-code-points", "boundary", ["source-length"], "source-length",
           GR(EMOJI * 101, G((EMOJI * 100, "ok")), False, False), S("ok" + EMOJI, 1)),
    gecersiz("source-101", GR("a", G(("a" * 101, "x")), False, False), ["source-length"]),
    basari("target-200", "boundary", ["target-length"], "target-length",
           GR("a", G(("a", "z" * 200)), False, False), S("z" * 200, 1)),
    gecersiz("target-201", GR("a", G(("a", "z" * 201)), False, False), ["target-length"]),
    # uçlar
    basari("empty-target", "edge", ["empty-target", "target-length"], "empty-target",
           GR("Gönderin lütfen, lütfen.", G((" lütfen", "")), False, False), S("Gönderin,.", 2)),
    basari("longest-at-position", "edge", ["longest-at-position"], "longest-at-position",
           GR("abcab a", G(("a", "1"), ("ab", "2"), ("abc", "3")), False, False), S("32 1", 3)),
    basari("longest-does-not-fit", "edge", ["longest-at-position"], "longest-at-position",
           GR("ab", G(("abc", "3"), ("a", "1")), False, False), S("1b", 1)),
    basari("leftmost-before-longest", "edge", ["leftmost-before-longest"], "leftmost-before-longest",
           GR("xabcd", G(("bcd", "Y"), ("ab", "X")), False, False), S("xXcd", 1)),
    basari("longest-fails-whole-word", "edge", ["longest-fails-whole-word"], "longest-fails-whole-word",
           GR("fatura-lar faturalar", G(("fatura", "F"), ("fatura-l", "G")), False, True), S("F-lar faturalar", 1)),
    basari("whole-word-boundaries", "edge", ["whole-word-boundaries"], "whole-word-boundaries",
           GR("kod _kod kod_ 3kod kod3 (kod). \u0663kod kod\u0663 \u00e9kod kod", G(("kod", "K")), False, True),
           S("K _kod kod_ 3kod kod3 (K). \u0663kod kod\u0663 \u00e9kod K", 3)),
    basari("combining-mark-boundary", "edge", ["combining-mark-boundary"], "combining-mark-boundary",
           GR("kod\u0301 akod\u0301", G(("kod", "K")), False, True), S("K\u0301 akod\u0301", 1)),
    basari("boundary-on-original-text", "edge", ["boundary-on-original-text"], "boundary-on-original-text",
           GR("--", G(("-", "x")), False, True), S("xx", 2)),
    basari("swap-no-rescan", "edge", ["no-rescan"], "no-rescan",
           GR("abba", G(("a", "b"), ("b", "a")), False, False), S("baab", 4)),
    basari("grow-no-rescan", "edge", ["no-rescan"], "no-rescan", GR("xx", G(("x", "xx")), False, False),
           S("xxxx", 2)),
    basari("join-no-rescan", "edge", ["no-rescan"], "no-rescan",
           GR("cb ab", G(("c", "a"), ("ab", "Z")), False, False), S("ab Z", 2)),
    basari("non-overlap-even", "edge", ["non-overlap"], "non-overlap", GR("aaaa a", G(("aa", "X")), False, False),
           S("XX a", 2)),
    basari("non-overlap-odd", "edge", ["non-overlap"], "non-overlap", GR("aaa", G(("aa", "X")), False, False),
           S("Xa", 1)),
    basari("single-code-point-rule", "edge", ["single-code-point-rule"], "single-code-point-rule",
           GR(f"İ I ı i {KELVIN} k K Σ ς σ \u1e9e SS ß", G(("i", "[i]"), ("k", "[k]"), ("σ", "[s]"), ("ß", "[ss]")),
              True, False),
           S("İ [i] ı [i] [k] [k] [k] [s] ς [s] [ss] SS [ss]", 9)),
    basari("dotted-capital-i", "edge", ["dotted-capital-i"], "dotted-capital-i",
           GR("İstanbul istanbul İSTANBUL", G(("İstanbul", "IST")), True, False), S("IST istanbul IST", 2)),
    basari("case-distinct-sources", "edge", ["duplicate-source-rule"], "duplicate-source-rule",
           GR("Fatura fatura", G(("Fatura", "Invoice"), ("fatura", "invoice")), False, False),
           S("Invoice invoice", 2)),
    basari("dotted-i-not-duplicate", "edge", ["duplicate-source-rule", "dotted-capital-i"], "duplicate-source-rule",
           GR("İiI", G(("İ", "A"), ("i", "B")), True, False), S("ABB", 3)),
    gecersiz("duplicate-ignoring-case", GR("a", G(("Fatura", "x"), ("fatura", "y")), True, False),
             ["duplicate-source-rule"]),
    gecersiz("duplicate-kelvin", GR("a", G((KELVIN, "x"), ("k", "y")), True, False), ["duplicate-source-rule"]),
    # sözleşmedeki geçersizler
    gecersiz("source-empty", GR("a", G(("", "x")), False, False), ["source-length"]),
    gecersiz("duplicate-source", GR("a", G(("a", "x"), ("a", "y")), False, False), ["duplicate-source-rule"]),
    gecersiz("whole-word-missing", {"text": "a", "glossary": G(("a", "x")), "ignore_case": False}),
    # şema ve alan kuralları
    gecersiz("ignore-case-missing", {"text": "a", "glossary": G(("a", "x")), "whole_word": False}),
    gecersiz("ignore-case-string", GR("a", G(("a", "x")), "true", False)),
    gecersiz("whole-word-number", GR("a", G(("a", "x")), False, 1)),
    gecersiz("target-missing", GR("a", [{"source": "a"}], False, False)),
    gecersiz("target-null", GR("a", [{"source": "a", "target": None}], False, False)),
    gecersiz("source-not-string", GR("a", [{"source": 1, "target": "x"}], False, False)),
    gecersiz("entry-extra-field", GR("a", [{"source": "a", "target": "x", "note": ""}], False, False)),
    gecersiz("glossary-not-array", GR("a", {"source": "a", "target": "x"}, False, False)),
    gecersiz("text-null", GR(None, G(("a", "x")), False, False)),
    gecersiz("missing-text", {"glossary": G(("a", "x")), "ignore_case": False, "whole_word": False}),
    gecersiz("extra-field", {**GR("a", G(("a", "x")), False, False), "mode": "longest"}),
]
