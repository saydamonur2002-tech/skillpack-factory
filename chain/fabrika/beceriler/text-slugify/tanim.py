AD = "text-slugify"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Turn a text into a URL slug: fixed transliteration table, Unicode NFKD, drop combining marks after "
            "ASCII letters, NFC, lowercase A-Z only, keep a-z, 0-9 and non-ASCII letters, marks and digits as they "
            "are, collapse every other run into one '-' or '_' separator, trim, optional code point length cut.")
GOVDE = (
    "Metinden URL'de kullanılabilir kısa ad (slug) üretir. Latin harflerin işaretleri atılır; ASCII'ye "
    "çevrilemeyen harf ve rakamlar silinmez, olduğu gibi aktarılır.\n\n"
    "Girdi: `text` (metin), `separator` (`-` ya da `_`), `max_length` (0–256 tam sayı; 0 sınırsız); üçü de "
    "zorunlu, başka alan yok.\n\n"
    "İşlem sırası: 1. Tablo: ı→i, İ→i, ß→ss, ẞ→ss, æ→ae, Æ→ae, œ→oe, Œ→oe, ø→o, Ø→o, đ→d, Đ→d, ł→l, Ł→l, þ→th, "
    "Þ→th, ð→d, Ð→d. 2. Unicode 15.0.0 NFKD ayrıştırması (ç → c + U+0327, ² → 2, ﬁ → fi). 3. Bir ASCII harfin "
    "(A–Z, a–z) hemen ardından gelen genel kategorisi Mn (birleşen işaret) olan karakterler silinir; silinen "
    "işaretten sonra gelen Mn de silinir (ç → c, ǘ → u). Başka Mn karakterine dokunulmaz. 4. Kalan metne Unicode "
    "15.0.0 NFC birleştirmesi uygulanır (ASCII dışı yazı birleşik biçimine döner). 5. A–Z küçük harfe (a–z) döner; "
    "başka harfin büyük/küçüklüğü değişmez. 6. Tutulan karakterler: a–z, 0–9 ve U+007F üstündeki genel kategorisi "
    "L (harf), M (işaret) ya da N (rakam/sayı) olan karakterler. Tutulmayan karakterlerin (ASCII noktalama, boşluk "
    "ve denetim karakterleri; ASCII dışı noktalama, simge, boşluk ve biçim karakterleri) her kesintisiz dizisi tek "
    "`separator` olur (`a—b` → `a-b`, `a` U+200B `b` → `a-b`). 7. Baştaki ve sondaki `separator` silinir. "
    "8. `max_length` > 0 ve sonuç daha uzunsa (kod noktasıyla) ilk `max_length` karakter alınır, sonra sondaki "
    "`separator` silinir.\n\n"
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
_K = r"[a-z0-9\u{80}-\u{10FFFF}]"
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["slug"],
    "properties": {"slug": {"type": "string", "pattern": f"^({_K}+(-{_K}+)*|{_K}+(_{_K}+)*)?$",
                            "description": "a–z, 0–9, U+007F üstü harf, işaret ve rakamlar ve tek tür ayırıcı; "
                                           "ASCII büyük harf ve ASCII noktalama yok; boş olabilir. Desen U+007F "
                                           "üstünde genel kategoriyi denetlemez."}},
}
BOLUMLER = ["ascii-text", "compatibility-forms", "latin-diacritics", "non-ascii-digits", "non-latin-scripts",
            "transliteration-table", "underscore-separator"]
SINIRLAR = ["empty-result", "max-length-range", "truncate-code-points", "truncate-exact", "truncate-separator"]
UCLAR = ["ascii-controls", "case-preserved", "combining-marks", "compat-spaces", "format-chars", "marks-elsewhere",
         "nfc-compose", "non-ascii-separators", "separator-in-text", "table-before-nfkd"]
KAPSAM = {
    "ascii-text": "Yalnız ASCII metin: büyük harf küçülür, noktalama ve boşluk dizileri tek ayırıcı.",
    "latin-diacritics": "Aksanlı Latin harfler (Türkçe, Fransızca, Vietnamca) NFKD ve işaret silmeyle taban harfe "
                        "iner (sözleşme örnekleri dahil).",
    "transliteration-table": "Tablonun 18 karakteri (ß, ẞ, æ, Æ, œ, Œ, ø, Ø, đ, Đ, ł, Ł, þ, Þ, ð, Ð, ı, İ).",
    "compatibility-forms": "NFKD uyumluluk biçimleri: ﬁ, ², ①, Ⅻ, tam genişlik, ㎏, ™, alt simge; ½ içindeki U+2044 "
                           "ayırıcı olur; Arapça bağlı biçim ﻻ iki harfe ayrılır, NFC geri birleştirmez.",
    "underscore-separator": "`separator` `_`: metindeki `-` de `_` olur.",
    "non-latin-scripts": "Kiril, Yunan, CJK, Hangul, kana, Arapça, İbranice ve Devanagari harfleri (işaretleriyle) "
                         "olduğu gibi kalır; sözleşmenin `Москва_日本_olcu` örneği.",
    "non-ascii-digits": "ASCII dışı rakamlar (Arapça-Hint, Farsça, Devanagari) olduğu gibi kalır.",
    "empty-result": "Boş sonuç: `!!`, boş metin, yalnız ayırıcı, yalnız ASCII dışı noktalama, yalnız biçim "
                    "karakteri ve emoji.",
    "max-length-range": "`max_length` 0 sınırsız (299 karakterlik slug kesilmez), 1 ve 256 geçerli; −1 ve 257 "
                        "INVALID_INPUT.",
    "truncate-exact": "Slug `max_length`'e eşit ya da kısa: değişmez; bir eksik: son karakter kesilir (ASCII dışı "
                      "slug'da da kod noktasıyla).",
    "truncate-separator": "Kesim ayırıcıda biterse o ayırıcı silinir (sözleşme örneği 6 → `cagri`).",
    "truncate-code-points": "Kesim bayt ya da UTF-16 birimiyle değil kod noktasıyla: Kiril, CJK, U+20000 üstü harf; "
                            "NFC'den sonra sayılır (Hangul, ayrışık й); taban harfle işaretini ayırabilir.",
    "combining-marks": "ASCII harf ardındaki Mn ve onu izleyen Mn zinciri silinir; birleşik ve ayrışık yazım aynı "
                       "sonucu verir; Mn olmayan işaret (Me) silinmez.",
    "marks-elsewhere": "ASCII harf dışındaki karakterin (Kiril, Arapça, İbranice, Devanagari harfi, ASCII rakam, "
                       "boşluk) ardındaki Mn kalır: `e`+U+0308 → `e`, Kiril `е`+U+0308 → `ё`.",
    "nfc-compose": "NFC ASCII dışı yazıyı birleştirir: yarım genişlik kana + ﾞ → ガ, ayrışık Hangul jamo → 한; "
                   "birleştirme dışlaması olan क़ (U+0958) ayrışık kalır.",
    "non-ascii-separators": "ASCII dışı noktalama, simge, emoji, C1 denetim ve özel kullanım karakteri ayırıcı olur.",
    "format-chars": "Biçim karakterleri (U+200B, U+200C, U+200D, U+00AD, U+2060, U+FEFF) ayırıcı olur.",
    "case-preserved": "Yalnız A–Z küçülür: büyük Kiril, Yunan ve Ŋ değişmez; NFKD ile ASCII'ye inen büyük harf küçülür.",
    "compat-spaces": "NFKD'si U+0020 olan boşluklar (U+00A0, U+2003, U+3000, U+202F) ayırıcı olur.",
    "table-before-nfkd": "Tablo NFKD'den önce: U+1D6A4 NFKD ile `ı` olur ama tablo geçmiştir, `ı` kalır; ø ve "
                         "ardındaki ayrışık işaret `o` olur.",
    "separator-in-text": "Metindeki `-` ve `_` dizileri ve uçlardaki ayırıcılar tek ayırıcıya iner ya da silinir.",
    "ascii-controls": "U+007F ve ASCII denetim karakterleri (TAB, LF, U+0001) ayırıcı olur.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "separator-dot"
OGRETI = ("Önce sabit tablo uygulanır (ı, İ, ß, æ, œ, ø, đ, ł, þ, ð ve büyükleri), sonra NFKD ile harfler taban "
          "harf ve işaretlere ayrılır; yalnız ASCII harfin ardındaki birleşen işaretler (Mn) atılır, başka yazının "
          "işaretleri kalır ve NFC ile yeniden birleşir. Yalnız A–Z küçülür. a–z, 0–9 ve ASCII dışı harf, işaret ve "
          "rakamlar tutulur; geri kalan her dizi (noktalama, simge, boşluk, denetim ve biçim karakterleri) tek "
          "ayırıcı olur, uçlardaki ayırıcı atılır; uzunluk sınırı varsa kod noktasıyla kesilir ve sondaki ayırıcı "
          "yine atılır.")
KAYNAK = ("Kurallar sözleşmenin metnidir (usta kararı 2026-12-19 sonrası hali). Unicode 15.0.0 UnicodeData.txt "
          "genel kategori ve ayrışım eşlemeleri, CompositionExclusions.txt (Python 3.12 `unicodedata` 15.0.0 ile "
          "aynı). Beklenen değerler beceri koşusundan önce elle, karakter karakter sekiz adım izlenerek yazıldı; "
          "ayrıca test tasarımcısının sözleşme metninden yazdığı küçük karşı-sınama betiğiyle (beceri kodu değil) "
          "karşılaştırıldı.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her girdi için sözleşmenin sekiz adımı sırayla uygulandı (1 tablo, 2 NFKD, 3 ASCII harf ardındaki
Mn zincirini silme, 4 NFC, 5 A–Z küçültme, 6 tutulmayan dizileri tek ayırıcı yapma, 7 uçları kırpma, 8 kod
noktasıyla kesme ve sondaki ayırıcıyı silme). Aşağıda `·` U+0020'dir; `\uXXXX` bir kod noktasıdır. U =
`abcdefghi·` (10 karakter), uzun metin U×30 (300 karakter). "Tutulur" = 6. adımda a–z, 0–9 ya da U+007F üstü
genel kategori L, M, N.

Notlar: U+007F ve U+0000–U+001F ASCII denetim karakteridir, tutulmaz, ayırıcı olur. Genel kategoriler Unicode
15.0.0'a göredir: ー (U+30FC) Lm; ि ी (U+093F, U+0940) Mc; ् (U+094D), ़ (U+093C), ゙ (U+3099), Arapça harekeler
(U+064B, U+064E, U+0652) ve İbranice noktalar (U+05B8, U+05B9, U+05C1) Mn; U+20DD Me; U+2044 Sm; U+00B7, U+3001,
U+3002 Po; U+200B, U+200C, U+200D, U+00AD, U+2060, U+FEFF Cf; U+0085 Cc; U+E000 Co.

## latin-diacritics
Sözleşme örneği `Çağrı·Ödemesi:·%50·İndirim!`, `-`, 0: tablo ı→i, İ→i; NFKD Ç→C+U+0327, ğ→g+U+0306, Ö→O+U+0308;
işaretler ASCII harf ardında, silinir → `Cagri·Odemesi:·%50·indirim!` → NFC değiştirmez → küçük →
`cagri·odemesi:·%50·indirim!` → `:·%`, `·`, `!` diziler → `cagri-odemesi-50-indirim-` → `cagri-odemesi-50-indirim`.
`Crème·brûlée·à·la·façon·de·São·Paulo` → è, û, é, à, ç, ã taban harfe → `creme-brulee-a-la-facon-de-sao-paulo`.
`Şişli'de·Güneşli·Öğle·Yemeği` → Ş→S, ş→s, ü→u, Ö→O, ğ→g; `'` ayırıcı → `sisli-de-gunesli-ogle-yemegi`.
`Tiếng·Việt·Nam` → ế = e+U+0302+U+0301, ệ = e+U+0323+U+0302: ikinci işaret silinen işaretin ardında, o da silinir →
`tieng-viet-nam`.

## non-latin-scripts
Sözleşme örneği `Москва·—·日本·Ölçü`, `_`, 0: Kiril ve 日本 ayrışmaz, tutulur; `·—·` tek dizi → `_`; Ö, ç, ü → o, c, u
→ `Москва_日本_olcu`.
`Привет,·мир!·Ёлка·и·йогурт` → NFKD Ё→Е+U+0308, й→и+U+0306; işaret Kiril harf ardında, kalır; NFC Ё, й geri gelir;
П, Ё büyük kalır → `Привет-мир-Ёлка-и-йогурт`.
`Αθήνα·και·Ελλάδα` → ή→η+U+0301, ά→α+U+0301 kalır, NFC geri birleştirir → `Αθήνα-και-Ελλάδα`.
`東京タワー·2024年` → hepsi Lo/Lm, `2024` ile 年 arasında tutulmayan yok → `東京タワー-2024年`.
`中文·한국어·ガイド` → 한국어 NFKD'de jamoya ayrılır, NFC'de geri birleşir; ガ→カ+U+3099, ド→ト+U+3099 → NFC ガ, ド
→ `中文-한국어-ガイド`.
`\u0645\u064e\u0631\u0652\u062d\u064e\u0628\u064b\u0627·بالعالم·/·שלום` → harekeler (Mn) Arapça harf ardında,
kalır; NFC değiştirmez; `·/·` tek ayırıcı → `\u0645\u064e\u0631\u0652\u062d\u064e\u0628\u064b\u0627-بالعالم-שלום`.
`हिन्दी·भाषा` → ि ी Mc, ् Mn (न ardında) kalır → `हिन्दी-भाषा`.

## non-ascii-digits
`Rapor·٢٠٢٤·/·۱۴۰۳·/·२०८१` → U+0660–U+0669, U+06F0–U+06F9, U+0966–U+096F Nd, ayrışmaz, tutulur →
`rapor-٢٠٢٤-۱۴۰۳-२०८१`. `12٣` → `12٣`.

## transliteration-table
`ß·ẞ·æ·Æ·œ·Œ·ø·Ø·đ·Đ·ł·Ł·þ·Þ·ð·Ð·ı·İ` → tablo → `ss·ss·ae·ae·oe·oe·o·o·d·d·l·l·th·th·d·d·i·i` →
`ss-ss-ae-ae-oe-oe-o-o-d-d-l-l-th-th-d-d-i-i`.
`Straße·Łódź·Ærø·Þórsmörk·Đakovo` → tablo ß→ss, Ł→l, Æ→ae, ø→o, Þ→th, Đ→d; ó, ź, ö → o, z, o →
`strasse-lodz-aero-thorsmork-dakovo`.

## compatibility-forms
`ﬁle·²·①·Ⅻ·Ａｂｃ·㎏·™·H₂O` → NFKD `file·2·1·XII·Abc·kg·TM·H2O` → `file-2-1-xii-abc-kg-tm-h2o`.
`x½y` → NFKD `x1⁄2y`; U+2044 kesir çizgisi Sm, tutulmaz → `x1-2y`.
`ﻻ` (U+FEFB) → NFKD `\u0644\u0627`; NFC uyumluluk ayrışımını geri birleştirmez → `\u0644\u0627`.

## underscore-separator
`Rapor·-·2024·/·Q1·(taslak)`, `_` → `rapor_2024_q1_taslak`.
`a-b_c`, `_` → `-` ve `_` tutulmaz → `a_b_c`.

## ascii-text
`Hello,·World!·2024·Report` → `hello-world-2024-report`.
`ABC123xyz·0099` → `abc123xyz-0099` (öncü sıfırlar rakamdır, korunur).

## empty-result
`!!` → `-` → kırpma → `` (sözleşme). `` (`_`, 10) → ``. `---___`, `-`, 5 → tek ayırıcı → ``.
`—·«…»·¿?·、`, `_` → … NFKD `...`; hepsi tutulmaz → ``. `\u200b😀\u200d🎉` → Cf ve So → ``.

## max-length-range
U×30, 0 → `abcdefghi` + 29 × `-abcdefghi` (299 karakter, kesilmez). U×30, 256 → ilk 256: 25 × `abcdefghi-` ve
`abcdef` (sonda ayırıcı yok). `abc·def`, 1 → `a`. `max_length` 257 ve −1 → INVALID_INPUT.

## truncate-exact
Sözleşme örneği 12: `cagri-odemesi-50-indirim` (24) → ilk 12 `cagri-odemes`.
`abc·def` → `abc-def` (7): 7 → `abc-def`; 8 → `abc-def`; 6 → `abc-de`.
`Москва` (6 kod noktası, 12 bayt): 6 → `Москва`; 5 → `Москв`.

## truncate-separator
Sözleşme örneği 6: ilk 6 `cagri-` → `cagri`. `abc·def`, 4: `abc-` → `abc`.
U×30, `_`, 250: ilk 250 karakter 25 × `abcdefghi_` → sondaki `_` silinir → `abcdefghi` + 24 × `_abcdefghi`.
`Москва·Сити`, 7 → `Москва-Сити` (11) → ilk 7 `Москва-` → `Москва`.

## truncate-code-points
`Москва`, 3 → `Мос`. `日本語テキスト`, 2 → `日本`. `\U00020000\U00020001\U00020002` (Lo), 2 →
`\U00020000\U00020001`.
`한국어`, 2 → NFC'den sonra 3 kod noktası → `한국`. `и\u0306и\u0306и\u0306` (6 kod noktası), 2 → NFC `ййй` → `йй`.
`क़ख` (U+0958, U+0916) → NFKD/NFC `\u0915\u093c\u0916` (3): 2 → `\u0915\u093c`; 1 → `\u0915`.

## combining-marks
`été·e\u0301te\u0301·ǘ·a\u0301\u0327\u0308b` → é → e+U+0301 silinir; ǘ → u+U+0308+U+0301 ikisi de silinir;
a ardındaki üç Mn zincir halinde silinir → `ete·ete·u·ab` → `ete-ete-u-ab`.
`a\u20dd` → U+20DD Me, Mn değil, silinmez; M tutulur → `a\u20dd`.

## marks-elsewhere
`ab·\u0301` → U+0301 boşluk ardında, silinmez, tutulur → `ab-\u0301`.
`e\u0308·\u0435\u0308` → Latin e ardındaki U+0308 silinir; Kiril е ardındaki kalır, NFC `ё` (U+0451) → `e-ё`.
`1\u0301·x` → ASCII rakam harf değil, U+0301 kalır → `1\u0301-x`.
`\u05e9\u05b8\u05c1\u05dc\u05d5\u05b9\u05dd` (שָׁלוֹם) → noktalar İbranice harf ardında kalır; NFC aynı → aynı metin.

## nfc-compose
`ｶﾞｲﾄﾞ` (U+FF76 U+FF9E U+FF72 U+FF84 U+FF9E) → NFKD `\u30ab\u3099\u30a4\u30c8\u3099`; U+3099 kana ardında kalır →
NFC `\u30ac\u30a4\u30c9` (ガイド).
`\u1112\u1161\u11ab\u1100\u116e\u11a8` (ayrışık jamo) → NFC `한국`.
`क़` (U+0958) → NFKD `\u0915\u093c`; U+093C क ardında kalır; U+0958 birleştirme dışlaması, NFC birleştirmez →
`\u0915\u093c`.

## non-ascii-separators
`a—b€c😀d©e→f«g»h、i·j` (· burada U+00B7) → Pd, Sc, So, So, Sm, Pi, Pf, Po, Po tutulmaz → `a-b-c-d-e-f-g-h-i-j`.
`日本。中国、韓国`, `_` → `日本_中国_韓国`. `a\u0085b\ue000c` → Cc, Co → `a-b-c`.

## format-chars
`a\u200bb` → `a-b` (sözleşme). `a`, U+200C, `b`, U+200D, `c`, U+00AD, `d`, U+2060, `e`, U+FEFF, `f` → `a-b-c-d-e-f`.

## case-preserved
`ПРИВЕТ·ΑΘΗΝΑ·Ŋ·ÉCOLE` → Kiril, Yunan büyük harf ve Ŋ (U+014A, ayrışmaz) değişmez; É → E+U+0301 → E → e →
`ПРИВЕТ-ΑΘΗΝΑ-Ŋ-ecole`.

## compat-spaces
`a\u00a0b\u2003c\u3000d\u202fe·f\u200bg` → NFKD U+00A0, U+2003, U+3000, U+202F → U+0020; U+200B Cf → hepsi ayırıcı
→ `a-b-c-d-e-f-g`.

## table-before-nfkd
`ı·İ·\U0001D6A4` → tablo `i·i·\U0001D6A4` → NFKD U+1D6A4 → `ı` (U+0131); tablo geçti; Ll, tutulur → `i-i-ı`.
`ø\u0301·Ø\u0308` → tablo o, o; işaret ASCII harf ardında silinir → `o-o`.

## separator-in-text
`--a--b__c--`, `-` → `a-b-c`; `_` → `a_b_c`.

## ascii-controls
`A\x7fB\tC\nD\x01E` → U+007F, TAB, LF, U+0001 tutulmaz → küçük → `a-b-c-d-e`.
'''

S = lambda text, sep="-", m=0: {"text": text, "separator": sep, "max_length": m}  # noqa: E731
G = lambda slug: {"slug": slug}  # noqa: E731
ORNEK = "Çağrı Ödemesi: %50 İndirim!"
ORNEK_KARISIK = "Москва — 日本 Ölçü"
UZUN = "abcdefghi " * 30
GECERLI = S("a b")
ARAPCA = "\u0645\u064e\u0631\u0652\u062d\u064e\u0628\u064b\u0627"
IBRANICE = "\u05e9\u05b8\u05c1\u05dc\u05d5\u05b9\u05dd"


def v(kimlik, case, covers, oracle, girdi, slug):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": G(slug)}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    # tipik
    v("ornek", "typical", ["latin-diacritics", "transliteration-table"], "latin-diacritics", S(ORNEK),
      "cagri-odemesi-50-indirim"),
    v("latin-french-portuguese", "typical", ["latin-diacritics"], "latin-diacritics",
      S("Crème brûlée à la façon de São Paulo"), "creme-brulee-a-la-facon-de-sao-paulo"),
    v("latin-turkish", "typical", ["latin-diacritics"], "latin-diacritics", S("Şişli'de Güneşli Öğle Yemeği"),
      "sisli-de-gunesli-ogle-yemegi"),
    v("latin-vietnamese", "typical", ["combining-marks", "latin-diacritics"], "latin-diacritics",
      S("Tiếng Việt Nam"), "tieng-viet-nam"),
    v("ornek-karisik", "typical", ["latin-diacritics", "non-latin-scripts", "non-ascii-separators",
                                   "underscore-separator"], "non-latin-scripts", S(ORNEK_KARISIK, "_"),
      "Москва_日本_olcu"),
    v("cyrillic", "typical", ["case-preserved", "marks-elsewhere", "nfc-compose", "non-latin-scripts"],
      "non-latin-scripts", S("Привет, мир! Ёлка и йогурт"), "Привет-мир-Ёлка-и-йогурт"),
    v("greek", "typical", ["marks-elsewhere", "nfc-compose", "non-latin-scripts"], "non-latin-scripts",
      S("Αθήνα και Ελλάδα"), "Αθήνα-και-Ελλάδα"),
    v("cjk-japanese", "typical", ["non-latin-scripts"], "non-latin-scripts", S("東京タワー 2024年"),
      "東京タワー-2024年"),
    v("cjk-hangul-kana", "typical", ["nfc-compose", "non-latin-scripts"], "non-latin-scripts",
      S("中文 한국어 ガイド"), "中文-한국어-ガイド"),
    v("arabic-hebrew", "typical", ["marks-elsewhere", "non-latin-scripts"], "non-latin-scripts",
      S(ARAPCA + " بالعالم / שלום"), ARAPCA + "-بالعالم-שלום"),
    v("devanagari", "typical", ["marks-elsewhere", "non-latin-scripts"], "non-latin-scripts", S("हिन्दी भाषा"),
      "हिन्दी-भाषा"),
    v("non-ascii-digits", "typical", ["non-ascii-digits"], "non-ascii-digits", S("Rapor ٢٠٢٤ / ۱۴۰۳ / २०८१"),
      "rapor-٢٠٢٤-۱۴۰۳-२०८१"),
    v("non-ascii-digits-mixed", "typical", ["non-ascii-digits"], "non-ascii-digits", S("12٣"), "12٣"),
    v("ascii-text", "typical", ["ascii-text"], "ascii-text", S("Hello, World! 2024 Report"),
      "hello-world-2024-report"),
    v("ascii-digits", "typical", ["ascii-text"], "ascii-text", S("ABC123xyz 0099"), "abc123xyz-0099"),
    v("table-all", "typical", ["transliteration-table"], "transliteration-table",
      S("ß ẞ æ Æ œ Œ ø Ø đ Đ ł Ł þ Þ ð Ð ı İ"), "ss-ss-ae-ae-oe-oe-o-o-d-d-l-l-th-th-d-d-i-i"),
    v("table-words", "typical", ["latin-diacritics", "transliteration-table"], "transliteration-table",
      S("Straße Łódź Ærø Þórsmörk Đakovo"), "strasse-lodz-aero-thorsmork-dakovo"),
    v("compatibility-forms", "typical", ["compatibility-forms"], "compatibility-forms",
      S("ﬁle ² ① Ⅻ Ａｂｃ ㎏ ™ H₂O"), "file-2-1-xii-abc-kg-tm-h2o"),
    v("compatibility-fraction", "typical", ["compatibility-forms", "non-ascii-separators"], "compatibility-forms",
      S("x½y"), "x1-2y"),
    v("compatibility-arabic-ligature", "typical", ["compatibility-forms", "nfc-compose"], "compatibility-forms",
      S("\ufefb"), "\u0644\u0627"),
    v("underscore-separator", "typical", ["underscore-separator"], "underscore-separator",
      S("Rapor - 2024 / Q1 (taslak)", "_"), "rapor_2024_q1_taslak"),
    v("underscore-dash-in-text", "typical", ["separator-in-text", "underscore-separator"], "underscore-separator",
      S("a-b_c", "_"), "a_b_c"),
    # sınırlar
    v("empty-bang", "boundary", ["empty-result"], "empty-result", S("!!"), ""),
    v("empty-text", "boundary", ["empty-result"], "empty-result", S("", "_", 10), ""),
    v("empty-separators", "boundary", ["empty-result", "separator-in-text"], "empty-result", S("---___", "-", 5), ""),
    v("empty-non-ascii-punct", "boundary", ["empty-result", "non-ascii-separators"], "empty-result",
      S("— «…» ¿? 、", "_"), ""),
    v("empty-format-emoji", "boundary", ["empty-result", "format-chars", "non-ascii-separators"], "empty-result",
      S("\u200b😀\u200d🎉"), ""),
    v("max-length-zero-long", "boundary", ["max-length-range"], "max-length-range", S(UZUN),
      "-".join(["abcdefghi"] * 30)),
    v("max-length-256", "boundary", ["max-length-range"], "max-length-range", S(UZUN, "-", 256),
      "abcdefghi-" * 25 + "abcdef"),
    v("max-length-one", "boundary", ["max-length-range"], "max-length-range", S("abc def", "-", 1), "a"),
    gecersiz("max-length-257", S("abc def", "-", 257), ["max-length-range"]),
    gecersiz("max-length-negative", S("abc def", "-", -1), ["max-length-range"]),
    v("ornek-12", "boundary", ["truncate-exact"], "truncate-exact", S(ORNEK, "-", 12), "cagri-odemes"),
    v("truncate-equal", "boundary", ["truncate-exact"], "truncate-exact", S("abc def", "-", 7), "abc-def"),
    v("truncate-longer-limit", "boundary", ["truncate-exact"], "truncate-exact", S("abc def", "-", 8), "abc-def"),
    v("truncate-one-less", "boundary", ["truncate-exact"], "truncate-exact", S("abc def", "-", 6), "abc-de"),
    v("truncate-cyrillic-equal", "boundary", ["truncate-code-points", "truncate-exact"], "truncate-exact",
      S("Москва", "-", 6), "Москва"),
    v("truncate-cyrillic-one-less", "boundary", ["truncate-code-points", "truncate-exact"], "truncate-exact",
      S("Москва", "-", 5), "Москв"),
    v("ornek-6", "boundary", ["truncate-separator"], "truncate-separator", S(ORNEK, "-", 6), "cagri"),
    v("truncate-at-separator", "boundary", ["truncate-separator"], "truncate-separator", S("abc def", "-", 4), "abc"),
    v("truncate-long-at-separator", "boundary", ["truncate-separator"], "truncate-separator", S(UZUN, "_", 250),
      "_".join(["abcdefghi"] * 25)),
    v("truncate-cyrillic-separator", "boundary", ["truncate-code-points", "truncate-separator"],
      "truncate-separator", S("Москва Сити", "-", 7), "Москва"),
    v("truncate-cyrillic", "boundary", ["truncate-code-points"], "truncate-code-points", S("Москва", "-", 3), "Мос"),
    v("truncate-cjk", "boundary", ["truncate-code-points"], "truncate-code-points", S("日本語テキスト", "-", 2), "日本"),
    v("truncate-astral", "boundary", ["truncate-code-points"], "truncate-code-points",
      S("\U00020000\U00020001\U00020002", "-", 2), "\U00020000\U00020001"),
    v("truncate-hangul-nfc", "boundary", ["nfc-compose", "truncate-code-points"], "truncate-code-points",
      S("한국어", "-", 2), "한국"),
    v("truncate-decomposed-nfc", "boundary", ["nfc-compose", "truncate-code-points"], "truncate-code-points",
      S("и\u0306и\u0306и\u0306", "-", 2), "йй"),
    v("truncate-keeps-mark", "boundary", ["nfc-compose", "truncate-code-points"], "truncate-code-points",
      S("\u0958\u0916", "-", 2), "\u0915\u093c"),
    v("truncate-splits-mark", "boundary", ["truncate-code-points"], "truncate-code-points",
      S("\u0958\u0916", "-", 1), "\u0915"),
    # uçlar
    v("combining-marks", "edge", ["combining-marks"], "combining-marks",
      S("été e\u0301te\u0301 ǘ a\u0301\u0327\u0308b"), "ete-ete-u-ab"),
    v("combining-enclosing", "edge", ["combining-marks"], "combining-marks", S("a\u20dd"), "a\u20dd"),
    v("mark-after-space", "edge", ["marks-elsewhere"], "marks-elsewhere", S("ab \u0301"), "ab-\u0301"),
    v("mark-latin-vs-cyrillic", "edge", ["combining-marks", "marks-elsewhere", "nfc-compose"], "marks-elsewhere",
      S("e\u0308 \u0435\u0308"), "e-\u0451"),
    v("mark-after-digit", "edge", ["marks-elsewhere"], "marks-elsewhere", S("1\u0301 x"), "1\u0301-x"),
    v("mark-hebrew", "edge", ["marks-elsewhere"], "marks-elsewhere", S(IBRANICE), IBRANICE),
    v("nfc-halfwidth-kana", "edge", ["compatibility-forms", "nfc-compose"], "nfc-compose",
      S("\uff76\uff9e\uff72\uff84\uff9e"), "\u30ac\u30a4\u30c9"),
    v("nfc-jamo", "edge", ["nfc-compose"], "nfc-compose", S("\u1112\u1161\u11ab\u1100\u116e\u11a8"), "한국"),
    v("nfc-exclusion", "edge", ["marks-elsewhere", "nfc-compose"], "nfc-compose", S("\u0958"), "\u0915\u093c"),
    v("non-ascii-separators", "edge", ["non-ascii-separators"], "non-ascii-separators",
      S("a—b€c😀d©e→f«g»h、i\u00b7j"), "a-b-c-d-e-f-g-h-i-j"),
    v("non-ascii-separators-cjk", "edge", ["non-ascii-separators", "underscore-separator"], "non-ascii-separators",
      S("日本。中国、韓国", "_"), "日本_中国_韓国"),
    v("non-ascii-c1-private", "edge", ["non-ascii-separators"], "non-ascii-separators", S("a\u0085b\ue000c"),
      "a-b-c"),
    v("format-zwsp", "edge", ["format-chars"], "format-chars", S("a\u200bb"), "a-b"),
    v("format-chars", "edge", ["format-chars"], "format-chars", S("a\u200cb\u200dc\u00add\u2060e\ufeff" + "f"),
      "a-b-c-d-e-f"),
    v("case-preserved", "edge", ["case-preserved"], "case-preserved", S("ПРИВЕТ ΑΘΗΝΑ Ŋ ÉCOLE"),
      "ПРИВЕТ-ΑΘΗΝΑ-Ŋ-ecole"),
    v("compat-spaces", "edge", ["compat-spaces", "format-chars"], "compat-spaces",
      S("a\u00a0b\u2003c\u3000d\u202fe f\u200bg"), "a-b-c-d-e-f-g"),
    v("table-before-nfkd", "edge", ["table-before-nfkd"], "table-before-nfkd", S("ı İ \U0001D6A4"), "i-i-ı"),
    v("table-then-mark", "edge", ["combining-marks", "table-before-nfkd"], "table-before-nfkd",
      S("ø\u0301 Ø\u0308"), "o-o"),
    v("separator-runs-dash", "edge", ["separator-in-text"], "separator-in-text", S("--a--b__c--"), "a-b-c"),
    v("separator-runs-underscore", "edge", ["separator-in-text"], "separator-in-text", S("--a--b__c--", "_"),
      "a_b_c"),
    v("ascii-controls", "edge", ["ascii-controls"], "ascii-controls", S("A\x7fB\tC\nD\x01E"), "a-b-c-d-e"),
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
