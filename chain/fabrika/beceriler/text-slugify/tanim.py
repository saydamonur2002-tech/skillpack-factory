AD = "text-slugify"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Turn a text into an ASCII URL slug: fixed transliteration table, Unicode NFKD, drop non-ASCII, lowercase, "
            "collapse every run of other characters into one '-' or '_' separator, trim, optional length cut.")
GOVDE = (
    "Metinden URL'de kullanılabilir ASCII kısa ad (slug) üretir.\n\n"
    "Girdi: `text` (metin), `separator` (`-` ya da `_`), `max_length` (0–256 tam sayı; 0 sınırsız); üçü de "
    "zorunlu, başka alan yok.\n\n"
    "İşlem sırası: 1. Tablo: ı→i, İ→i, ß→ss, ẞ→ss, æ→ae, Æ→ae, œ→oe, Œ→oe, ø→o, Ø→o, đ→d, Đ→d, ł→l, Ł→l, þ→th, "
    "Þ→th, ð→d, Ð→d. 2. Unicode 15.0.0 NFKD ayrıştırması (ç → c + U+0327, ² → 2, ﬁ → fi). 3. ASCII olmayan "
    "(U+007F üstü) bütün karakterler silinir. 4. A–Z küçük harfe (a–z) döner. 5. a–z ve 0–9 dışındaki her "
    "kesintisiz karakter dizisi tek `separator` olur. 6. Baştaki ve sondaki `separator` silinir. 7. `max_length` > 0 "
    "ve sonuç daha uzunsa ilk `max_length` karakter alınır, sonra sondaki `separator` silinir.\n\n"
    "Sonuç boş olabilir (`!!` → boş metin). Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi "
    "sonuç yoktur. Unicode işlemleri Python 3.12 (Unicode 15.0.0) sürümüne göredir; yerel ayar, saat ve ortam "
    "kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "separator", "max_length"],
    "description": "Metin, ayırıcı (- ya da _) ve en çok uzunluk (0 sınırsız, 0–256).",
    "properties": {
        "text": {"type": "string"},
        "separator": {"enum": ["-", "_"]},
        "max_length": {"type": "integer", "minimum": 0, "maximum": 256},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["slug"],
    "properties": {"slug": {"type": "string", "pattern": "^([a-z0-9]+(-[a-z0-9]+)*|[a-z0-9]+(_[a-z0-9]+)*)?$",
                            "description": "a–z, 0–9 ve tek tür ayırıcı; boş olabilir."}},
}
BOLUMLER = ["ascii-text", "compatibility-forms", "latin-diacritics", "transliteration-table",
            "underscore-separator"]
SINIRLAR = ["empty-result", "max-length-range", "truncate-exact", "truncate-separator"]
UCLAR = ["ascii-controls", "combining-marks", "compat-spaces", "non-ascii-deleted", "separator-in-text",
         "table-before-nfkd"]
KAPSAM = {
    "ascii-text": "Yalnız ASCII metin: büyük harf küçülür, noktalama ve boşluk dizileri tek ayırıcı.",
    "latin-diacritics": "Aksanlı Latin harfler (Türkçe dahil) NFKD ile taban harfe iner (sözleşme örneği dahil).",
    "transliteration-table": "Tablonun 18 karakteri (ß, ẞ, æ, Æ, œ, Œ, ø, Ø, đ, Đ, ł, Ł, þ, Þ, ð, Ð, ı, İ).",
    "compatibility-forms": "NFKD uyumluluk biçimleri: ﬁ, ², ①, Ⅻ, tam genişlik, ㎏, ™, alt simge, ½ (U+2044 silinir).",
    "underscore-separator": "`separator` `_`: metindeki `-` de `_` olur.",
    "empty-result": "Boş sonuç: `!!`, boş metin, yalnız ASCII dışı metin, yalnız ayırıcı (max_length ile de).",
    "max-length-range": "`max_length` 0 sınırsız (299 karakterlik slug kesilmez), 1 ve 256 geçerli; −1 ve 257 "
                        "INVALID_INPUT.",
    "truncate-exact": "Slug `max_length`'e eşit ya da kısa: değişmez; bir eksik: son karakter kesilir.",
    "truncate-separator": "Kesim ayırıcıda biterse o ayırıcı silinir (sözleşme örneği 6 → `cagri`).",
    "non-ascii-deleted": "Ayrışmayan ASCII dışı karakter (CJK, emoji, —, €, →) ayırıcı olmadan silinir: `a日b` → `ab`.",
    "compat-spaces": "NFKD'si U+0020 olan boşluklar (U+00A0, U+2003, U+3000, U+202F) ayırıcı olur; U+200B silinir.",
    "table-before-nfkd": "Tablo NFKD'den önce: U+1D6A4 NFKD ile `ı` olur ama tablo geçmiştir, silinir.",
    "separator-in-text": "Metindeki `-` ve `_` dizileri ve uçlardaki ayırıcılar tek ayırıcıya iner ya da silinir.",
    "ascii-controls": "U+007F ve ASCII denetim karakterleri (TAB, LF, U+0001) silinmez, ayırıcı olur.",
    "combining-marks": "Birleşik ve ayrışık yazılmış aksan aynı sonucu verir; tek başına birleşen işaret silinir.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "separator-dot"
OGRETI = ("Önce sabit tablo uygulanır (ı, İ, ß, æ, œ, ø, đ, ł, þ, ð ve büyükleri), sonra NFKD ile harfler taban "
          "harf ve işaretlere ayrılır; ASCII dışında kalan her şey silinir. ASCII büyük harfler küçülür, harf ve "
          "rakam dışındaki her dizi tek ayırıcı olur, uçlardaki ayırıcı atılır; uzunluk sınırı varsa kesilir ve "
          "sondaki ayırıcı yine atılır.")
KAYNAK = ("Kurallar sözleşmenin metnidir; NFKD için Unicode 15.0.0 UnicodeData.txt ayrışım eşlemeleri (Python 3.12 "
          "`unicodedata` 15.0.0 ile aynı). Beklenen değerler beceri koşusundan önce elle, karakter karakter yedi adım "
          "izlenerek yazıldı; ayrıca test tasarımcısının kendi küçük karşı-sınama betiğiyle (beceri kodu değil) "
          "karşılaştırıldı.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her girdi için sözleşmenin yedi adımı sırayla uygulandı (tablo, NFKD, U+007F üstünü silme, A–Z
küçültme, a–z0–9 dışı dizileri tek ayırıcı yapma, uçları kırpma, kesme ve sondaki ayırıcıyı silme). Aşağıda `·`
U+0020'dir. U = `abcdefghi·` (10 karakter), uzun metin U×30 (300 karakter).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- "ASCII olmayan (U+007F üstü)": U+007F (DEL) ve U+0000–U+001F ASCII sayıldı, silinmez; 5. adımda ayırıcı olur.
- Ayrışmayan ASCII dışı noktalama ve boşluklar (—, U+200B, U+2044) 3. adımda silindiği için ayırıcı üretmez; yalnız
  NFKD'si ASCII boşluk ya da noktalama olanlar (U+00A0, U+2003, U+3000, U+202F) ayırıcı olur.

## latin-diacritics
Sözleşme örneği `Çağrı·Ödemesi:·%50·İndirim!`, `-`, 0: tablo ı→i, İ→i; NFKD Ç→C+◌̧, ğ→g+◌̆, Ö→O+◌̈; işaretler silinir →
`Cagri·Odemesi:·%50·indirim!` → küçük → `cagri·odemesi:·%50·indirim!` → `:·%` ve `·`, `!` diziler →
`cagri-odemesi-50-indirim-` → `cagri-odemesi-50-indirim`.
`Crème·brûlée·à·la·façon·de·São·Paulo` → è, û, é, à, ç, ã taban harfe → `creme-brulee-a-la-facon-de-sao-paulo`.
`Şişli'de·Güneşli·Öğle·Yemeği` → Ş→S, ş→s, ü→u, Ö→O, ğ→g; `'` ayırıcı → `sisli-de-gunesli-ogle-yemegi`.

## truncate-exact
Sözleşme örneği `max_length` 12: `cagri-odemesi-50-indirim` (24) → ilk 12 `cagri-odemes`, sonda ayırıcı yok.
`abc·def` → `abc-def` (7): 7 → `abc-def`; 8 → `abc-def` (daha uzun değil); 6 → `abc-de`.

## truncate-separator
Sözleşme örneği 6: ilk 6 `cagri-` → `cagri`. `abc·def`, 4: `abc-` → `abc`.
U×30, 250: ilk 250 karakter 25 × `abcdefghi-` → sondaki `-` silinir → 249 karakter `abcdefghi` + 24 × `-abcdefghi`.

## ascii-text
`Hello,·World!·2024·Report` → `hello-world-2024-report`.
`ABC123xyz·0099` → `abc123xyz-0099` (öncü sıfırlar rakamdır, korunur).

## transliteration-table
`ß·ẞ·æ·Æ·œ·Œ·ø·Ø·đ·Đ·ł·Ł·þ·Þ·ð·Ð·ı·İ` → tablo → `ss·ss·ae·ae·oe·oe·o·o·d·d·l·l·th·th·d·d·i·i` →
`ss-ss-ae-ae-oe-oe-o-o-d-d-l-l-th-th-d-d-i-i`.
`Straße·Łódź·Ærø·Þórsmörk·Đakovo` → tablo ß→ss, Ł→l, Æ→ae, ø→o, Þ→th, Đ→d; NFKD ó, ź, ö → o, z, o →
`strasse-lodz-aero-thorsmork-dakovo`.

## compatibility-forms
`ﬁle·²·①·Ⅻ·Ａｂｃ·㎏·™·H₂O` → NFKD `file·2·1·XII·Abc·kg·TM·H2O` → `file-2-1-xii-abc-kg-tm-h2o`.
`x½y` → NFKD `x1⁄2y` (U+2044 kesir çizgisi) → U+2044 silinir → `x12y`.

## underscore-separator
`Rapor·-·2024·/·Q1·(taslak)`, `_` → `rapor_2024_q1_taslak`.
`a-b_c`, `_` → `-` ve `_` a–z0–9 dışı → `a_b_c`.

## empty-result
`!!` → `-` → kırpma → `` (sözleşme). `` → ``. `日本語·😀`, `_` → silme sonrası `·` → `_` → ``.
`---___`, `-`, 5 → tek ayırıcı → kırpma → ``.

## max-length-range
U×30, 0 → `abcdefghi` + 29 × `-abcdefghi` (299 karakter, kesilmez). U×30, 256 → ilk 256: 25 × `abcdefghi-` ve
`abcdef` (sonda ayırıcı yok). `abc·def`, 1 → `a`. `max_length` 257 ve −1 → INVALID_INPUT.

## non-ascii-deleted
`a日b·c—d·e😀f·g€h` → 日, —, 😀, € ayrışmaz, silinir → `ab·cd·ef·gh` → `ab-cd-ef-gh`. `x→y` → `xy`.

## compat-spaces
`a\u00a0b\u2003c\u3000d\u202fe·f\u200bg` → NFKD U+00A0, U+2003, U+3000, U+202F → U+0020; U+200B ayrışmaz →
silinir → `a·b·c·d·e·fg` → `a-b-c-d-e-fg`.

## table-before-nfkd
`ı·İ·\U0001D6A4` → tablo `i·i·\U0001D6A4` → NFKD U+1D6A4 → `ı` (U+0131) → silinir → `i·i·` → `i-i-` → `i-i`.

## separator-in-text
`--a--b__c--`, `-` → `-a-b-c-` → `a-b-c`; aynı metin `_` → `a_b_c`.

## ascii-controls
`A\x7fB\tC\nD\x01E` → U+007F, TAB, LF, U+0001 ASCII, silinmez → küçük → her biri ayırıcı → `a-b-c-d-e`.

## combining-marks
`été·e\u0301te\u0301·\u0301` → NFKD é → e+U+0301; U+0301 silinir → `ete·ete·` → `ete-ete`.
'''

S = lambda text, sep="-", m=0: {"text": text, "separator": sep, "max_length": m}  # noqa: E731
G = lambda slug: {"slug": slug}  # noqa: E731
ORNEK = "Çağrı Ödemesi: %50 İndirim!"
UZUN = "abcdefghi " * 30
GECERLI = S("a b")


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["latin-diacritics", "transliteration-table"],
     "oracle": "latin-diacritics", "input": S(ORNEK), "expected": G("cagri-odemesi-50-indirim")},
    {"id": "latin-french-portuguese", "case": "typical", "covers": ["latin-diacritics"], "oracle": "latin-diacritics",
     "input": S("Crème brûlée à la façon de São Paulo"), "expected": G("creme-brulee-a-la-facon-de-sao-paulo")},
    {"id": "latin-turkish", "case": "typical", "covers": ["latin-diacritics"], "oracle": "latin-diacritics",
     "input": S("Şişli'de Güneşli Öğle Yemeği"), "expected": G("sisli-de-gunesli-ogle-yemegi")},
    {"id": "ascii-text", "case": "typical", "covers": ["ascii-text"], "oracle": "ascii-text",
     "input": S("Hello, World! 2024 Report"), "expected": G("hello-world-2024-report")},
    {"id": "ascii-digits", "case": "typical", "covers": ["ascii-text"], "oracle": "ascii-text",
     "input": S("ABC123xyz 0099"), "expected": G("abc123xyz-0099")},
    {"id": "table-all", "case": "typical", "covers": ["transliteration-table"], "oracle": "transliteration-table",
     "input": S("ß ẞ æ Æ œ Œ ø Ø đ Đ ł Ł þ Þ ð Ð ı İ"),
     "expected": G("ss-ss-ae-ae-oe-oe-o-o-d-d-l-l-th-th-d-d-i-i")},
    {"id": "table-words", "case": "typical", "covers": ["latin-diacritics", "transliteration-table"],
     "oracle": "transliteration-table", "input": S("Straße Łódź Ærø Þórsmörk Đakovo"),
     "expected": G("strasse-lodz-aero-thorsmork-dakovo")},
    {"id": "compatibility-forms", "case": "typical", "covers": ["compatibility-forms"],
     "oracle": "compatibility-forms", "input": S("ﬁle ² ① Ⅻ Ａｂｃ ㎏ ™ H₂O"),
     "expected": G("file-2-1-xii-abc-kg-tm-h2o")},
    {"id": "compatibility-fraction", "case": "typical", "covers": ["compatibility-forms"],
     "oracle": "compatibility-forms", "input": S("x½y"), "expected": G("x12y")},
    {"id": "underscore-separator", "case": "typical", "covers": ["underscore-separator"],
     "oracle": "underscore-separator", "input": S("Rapor - 2024 / Q1 (taslak)", "_"),
     "expected": G("rapor_2024_q1_taslak")},
    {"id": "underscore-dash-in-text", "case": "typical", "covers": ["separator-in-text", "underscore-separator"],
     "oracle": "underscore-separator", "input": S("a-b_c", "_"), "expected": G("a_b_c")},
    # sınırlar
    {"id": "empty-bang", "case": "boundary", "covers": ["empty-result"], "oracle": "empty-result",
     "input": S("!!"), "expected": G("")},
    {"id": "empty-text", "case": "boundary", "covers": ["empty-result"], "oracle": "empty-result",
     "input": S("", "_", 10), "expected": G("")},
    {"id": "empty-non-ascii", "case": "boundary", "covers": ["empty-result", "non-ascii-deleted"],
     "oracle": "empty-result", "input": S("日本語 😀", "_"), "expected": G("")},
    {"id": "empty-separators", "case": "boundary", "covers": ["empty-result", "separator-in-text"],
     "oracle": "empty-result", "input": S("---___", "-", 5), "expected": G("")},
    {"id": "max-length-zero-long", "case": "boundary", "covers": ["max-length-range"], "oracle": "max-length-range",
     "input": S(UZUN), "expected": G("-".join(["abcdefghi"] * 30))},
    {"id": "max-length-256", "case": "boundary", "covers": ["max-length-range"], "oracle": "max-length-range",
     "input": S(UZUN, "-", 256), "expected": G("abcdefghi-" * 25 + "abcdef")},
    {"id": "max-length-one", "case": "boundary", "covers": ["max-length-range"], "oracle": "max-length-range",
     "input": S("abc def", "-", 1), "expected": G("a")},
    gecersiz("max-length-257", S("abc def", "-", 257), ["max-length-range"]),
    gecersiz("max-length-negative", S("abc def", "-", -1), ["max-length-range"]),
    {"id": "ornek-12", "case": "boundary", "covers": ["truncate-exact"], "oracle": "truncate-exact",
     "input": S(ORNEK, "-", 12), "expected": G("cagri-odemes")},
    {"id": "truncate-equal", "case": "boundary", "covers": ["truncate-exact"], "oracle": "truncate-exact",
     "input": S("abc def", "-", 7), "expected": G("abc-def")},
    {"id": "truncate-longer-limit", "case": "boundary", "covers": ["truncate-exact"], "oracle": "truncate-exact",
     "input": S("abc def", "-", 8), "expected": G("abc-def")},
    {"id": "truncate-one-less", "case": "boundary", "covers": ["truncate-exact"], "oracle": "truncate-exact",
     "input": S("abc def", "-", 6), "expected": G("abc-de")},
    {"id": "ornek-6", "case": "boundary", "covers": ["truncate-separator"], "oracle": "truncate-separator",
     "input": S(ORNEK, "-", 6), "expected": G("cagri")},
    {"id": "truncate-at-separator", "case": "boundary", "covers": ["truncate-separator"],
     "oracle": "truncate-separator", "input": S("abc def", "-", 4), "expected": G("abc")},
    {"id": "truncate-long-at-separator", "case": "boundary", "covers": ["truncate-separator"],
     "oracle": "truncate-separator", "input": S(UZUN, "_", 250), "expected": G("_".join(["abcdefghi"] * 25))},
    # uçlar
    {"id": "non-ascii-deleted", "case": "edge", "covers": ["non-ascii-deleted"], "oracle": "non-ascii-deleted",
     "input": S("a日b c—d e😀f g€h"), "expected": G("ab-cd-ef-gh")},
    {"id": "non-ascii-arrow", "case": "edge", "covers": ["non-ascii-deleted"], "oracle": "non-ascii-deleted",
     "input": S("x→y", "_"), "expected": G("xy")},
    {"id": "compat-spaces", "case": "edge", "covers": ["compat-spaces"], "oracle": "compat-spaces",
     "input": S("a\u00a0b\u2003c\u3000d\u202fe f\u200bg"), "expected": G("a-b-c-d-e-fg")},
    {"id": "table-before-nfkd", "case": "edge", "covers": ["table-before-nfkd"], "oracle": "table-before-nfkd",
     "input": S("ı İ \U0001D6A4"), "expected": G("i-i")},
    {"id": "separator-runs-dash", "case": "edge", "covers": ["separator-in-text"], "oracle": "separator-in-text",
     "input": S("--a--b__c--"), "expected": G("a-b-c")},
    {"id": "separator-runs-underscore", "case": "edge", "covers": ["separator-in-text"], "oracle": "separator-in-text",
     "input": S("--a--b__c--", "_"), "expected": G("a_b_c")},
    {"id": "ascii-controls", "case": "edge", "covers": ["ascii-controls"], "oracle": "ascii-controls",
     "input": S("A\x7fB\tC\nD\x01E"), "expected": G("a-b-c-d-e")},
    {"id": "combining-marks", "case": "edge", "covers": ["combining-marks"], "oracle": "combining-marks",
     "input": S("été e\u0301te\u0301 \u0301"), "expected": G("ete-ete")},
    # sözleşmedeki geçersizler
    gecersiz("separator-dot", S("a b", ".")),
    # şema ve alan kuralları
    gecersiz("separator-empty", S("a b", "")),
    gecersiz("separator-space", S("a b", " ")),
    gecersiz("separator-double", S("a b", "--")),
    gecersiz("separator-null", S("a b", None)),
    gecersiz("max-length-decimal", S("a b", "-", 2.5)),
    gecersiz("max-length-string", S("a b", "-", "12")),
    gecersiz("max-length-bool", S("a b", "-", True)),
    gecersiz("max-length-null", S("a b", "-", None)),
    gecersiz("text-number", S(5)),
    gecersiz("text-null", S(None)),
    gecersiz("missing-text", {"separator": "-", "max_length": 0}),
    gecersiz("missing-separator", {"text": "a b", "max_length": 0}),
    gecersiz("missing-max-length", {"text": "a b", "separator": "-"}),
    gecersiz("extra-field", {**GECERLI, "lowercase": True}),
]
