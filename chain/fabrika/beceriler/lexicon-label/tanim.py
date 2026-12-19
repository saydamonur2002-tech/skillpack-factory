AD = "lexicon-label"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Label a text with the lexicon label whose terms occur most often, splitting words on Unicode letter and "
            "number runs with casefold; ties go to the label first in code point order, all-zero scores to the default.")
GOVDE = (
    "Metni etiket sözlüğüne göre en çok terim geçen etiketle sınıflandırır. Kaynak: sözlük tabanlı sınıflandırma "
    "(terim sayımı); özgün uygulama.\n\n"
    "Girdi: `text` (metin), `lexicon` (nesne: etiket → terim listesi), `default` (metin); hepsi zorunlu, başka alan "
    "yok. `lexicon` 1–50 etiket; etiket ve `default` 1–100 karakter; her etiket 1–200 terim; terim 1–100 karakter ve "
    "en az bir sözcük içerir.\n\n"
    "Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun "
    "kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil: "
    "`İ` → `i̇`, `I` → `i`). Metin ve her terim aynı kuralla sözcüklenir.\n\n"
    "Bir terimin geçişi: terimin sözcük dizisinin metnin sözcük dizisinde art arda geçtiği her konum (aynı terimin "
    "geçişleri örtüşebilir; `a a` terimi `a a a` içinde 2 kez). Etiket puanı, etiketin terimlerinin bütün "
    "geçişlerinin toplamıdır (aynı terim etikette iki kez yazılmışsa iki kez sayılır).\n\n"
    "Sonuç etiketi: puanı en büyük etiket; eşitlikte Unicode kod noktası sırasında önce gelen; en büyük puan 0 ise "
    "`default`. `scores` bütün etiketleri kod noktası sırasıyla verir.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
METIN_100 = {"type": "string", "minLength": 1, "maxLength": 100}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "lexicon", "default"],
    "description": "Metin, etiket sözlüğü (1–50 etiket, her biri 1–200 terim, en az bir sözcük) ve varsayılan etiket.",
    "properties": {
        "text": {"type": "string"},
        "lexicon": {"type": "object", "minProperties": 1, "maxProperties": 50, "propertyNames": METIN_100,
                    "additionalProperties": {"type": "array", "minItems": 1, "maxItems": 200, "items": METIN_100}},
        "default": METIN_100,
    },
}
PUAN = {"type": "object", "additionalProperties": False, "required": ["label", "score"],
        "properties": {"label": METIN_100, "score": {"type": "integer", "minimum": 0}}}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["label", "scores"],
    "description": "Seçilen etiket (ya da default) ve bütün etiketlerin puanları, etiket kod noktası sırasıyla.",
    "properties": {"label": METIN_100, "scores": {"type": "array", "minItems": 1, "items": PUAN}},
}
BOLUMLER = ["clear-winner", "no-match"]
SINIRLAR = ["default-length", "empty-text", "label-count", "label-length", "term-count", "term-length"]
UCLAR = ["casefold", "duplicate-term", "multi-word-term", "overlapping-occurrences", "tie-astral",
         "tie-code-point-order", "word-boundaries"]
KAPSAM = {
    "clear-winner": "Tek etiket en yüksek puanlı; büyük harfli `FATURA` sayılır, `ödeme` `ödemesi` ile eşleşmez "
                    "(sözleşme örneği).",
    "no-match": "Hiçbir terim geçmez: `label` default, bütün puanlar 0.",
    "default-length": "100 karakterlik default geçerli ve aynen döner; boş ve 101 karakter INVALID_INPUT.",
    "empty-text": "Boş metin ve yalnız noktalama içeren metin: sözcük yok, default.",
    "label-count": "1 ve 50 etiket geçerli (`scores` 50 öğe); boş sözlük ve 51 etiket INVALID_INPUT.",
    "label-length": "100 karakterlik etiket geçerli; boş ve 101 karakterlik etiket INVALID_INPUT.",
    "term-count": "1 ve 200 terimli etiket geçerli; boş liste ve 201 terim INVALID_INPUT.",
    "term-length": "100 karakterlik terim geçerli; boş ve 101 karakterlik terim INVALID_INPUT.",
    "casefold": "`Straße`/`STRASSE` → `strasse`; `İSTANBUL` → `i̇stanbul` yalnız `İstanbul` terimiyle, "
                "`Istanbul` `ISTANBUL` terimiyle; `ΣΟΦΟΣ` ile `σοφος` aynı; `ﬁnal` → `final`; `ılık` ≠ `ILIK`.",
    "duplicate-term": "Etikette iki kez yazılan terim iki kez sayılır (bu yüzden kazanan değişir).",
    "multi-word-term": "Çok sözcüklü terim sözcük sözcük art arda aranır; aradaki noktalama ve `_` ayırıcıdır; "
                       "`yapamıyorumdur` `yapamıyorum` değildir.",
    "overlapping-occurrences": "Örtüşen geçişler sayılır: `a a a a` içinde `a a` 3, `a a a` 2 kez.",
    "tie-astral": "Eşitlikte kod noktası sırası: U+FF21 (`Ａ`) U+1F600'den (`😀`) önce gelir (UTF-16 sırası değil).",
    "tie-code-point-order": "Eşitlikte kod noktası sırası, yerel alfabe değil: `Zeytin` < `deniz` < `çay`.",
    "word-boundaries": "`_` ve birleşen işaret (U+0301) sözcük böler; `3D`, `x²` tek sözcük; `ödeme` "
                       "`ödemesi` ile eşleşmez; hazır `café` ayrık `cafe`+U+0301 ile eşleşmez.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "lexicon-empty"
OGRETI = ("Metin ve terimler harf ya da rakam dizilerine bölünür, her parça casefold ile küçültülür. Bir terim, "
          "sözcükleri metinde art arda geçtiği her konumda bir kez sayılır; geçişler örtüşebilir. Etiketin puanı "
          "terimlerinin geçiş toplamıdır; en yüksek puanlı etiket, eşitlikte kod noktası sırasında önce gelen seçilir, "
          "hiçbir terim geçmezse default döner.")
KAYNAK = ("Özgün kural (sözleşme): sözlük tabanlı sınıflandırma, terim sayımı. Harf/rakam kümesi Unicode 15.0.0 "
          "genel kategorisi L* ve N*; küçültme Python 3.12 `str.casefold()` (Unicode CaseFolding.txt, tam eşleme). "
          "Beklenen değerler beceri koşusundan önce elle, sözcük sözcük sayılarak yazıldı; karalamada sözleşme "
          "metninden ayrı küçük bir karşı betikle karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle sayıldı. Gösterim: sözcük dizisi [..], sonra etiket puanları; `scores` etiket kod noktası sırasıyla.
Genel kategori ve casefold değerleri Unicode 15.0.0 tablolarından okundu: `_` Pc, U+0301 Mn, `²` No, `ﬁ` Ll.

Varsayımlar: karakter uzunlukları kod noktasıyla sayılır (şemada `minLength`/`maxLength`); sınır vektörleri
yalnız ASCII kullanır.

## clear-winner
Sözleşme örneği: [fatura, ödemesi, gecikti, fatura, tekrar]; muhasebe 2 (fatura 2, ödeme 0), destek 1 → muhasebe.

## no-match
`Bugün hava güzel` → [bugün, hava, güzel]; ekonomi 0, spor 0 → default `diğer`.

## multi-word-term
`Giriş yapamıyorum, giriş... yapamıyorum! giriş_yapamıyorum giriş yapamıyorumdur` →
[giriş, yapamıyorum, giriş, yapamıyorum, giriş, yapamıyorum, giriş, yapamıyorumdur]; terim `giriş-yapamıyorum` →
[giriş, yapamıyorum]; geçiş 0, 2, 4 → hesap 3; fatura 0 → hesap.

## overlapping-occurrences
`a a a a b` → [a, a, a, a, b]; x: `a a` konum 0, 1, 2 → 3; y: `a a a` konum 0, 1 → 2 → x.

## duplicate-term
`kargo geldi kargo` → lojistik [kargo, kargo]: 2 + 2 = 4; satis [kargo, geldi]: 2 + 1 = 3 → lojistik.

## casefold
`STRASSE und Straße; İSTANBUL, Istanbul; ΣΟΦΟΣ σοφος ﬁnal ılık` →
[strasse, und, strasse, i̇stanbul, istanbul, σοφοσ, σοφοσ, final, ılık].
de [straße → strasse] 2; el [ΣΟΦΟΣ → σοφοσ] 2; en [ISTANBUL → istanbul 1, final 1] 2; tr [İstanbul → i̇stanbul] 1;
zz [ILIK → ilik] 0. En büyük 2: de, el, en; kod noktası sırasında `de` → de.

## tie-code-point-order
`çay deniz zeytin`: çay 1, deniz 1, Zeytin (terim zeytin) 1. Sıra U+005A `Z` < U+0064 `d` < U+00E7 `ç` →
Zeytin; scores Zeytin, deniz, çay.

## tie-astral
`kedi köpek`: `😀` (U+1F600, terim kedi) 1, `Ａ` (U+FF21, terim köpek) 1. Kod noktası FF21 < 1F600 → `Ａ`;
scores Ａ, 😀.

## word-boundaries
`ödemesi ödeme_planı 3D-yazıcı x² cafe` + U+0301 → [ödemesi, ödeme, planı, 3d, yazıcı, x², cafe].
a [ödeme planı 1, ödeme 1] 2; b [3D yazıcı → 3d yazıcı] 1; c [café, hazır é] 0; d [cafe] 1; e [x²] 1 → a.

## empty-text
`` → sözcük yok → default `boş`, a 0. `?!… --- ¿¡` → sözcük yok → default.

## label-count
Tek etiket: `a` → x [a] 1 → x. 50 etiket l00…l49, l<nn> terimi w<nn>; `w07 w07 w49` → l07 2, l49 1, öteki 0 → l07.

## label-length
Etiket 100 `e`, terim `kedi`; `kedi` → 1 → etiket 100 `e`; öteki etiket `b` (terim köpek) 0.

## term-count
Etiket t: 200 terim t000…t199; `t150 t199 t000x` → t150 1, t199 1 (`t000x` ayrı sözcük) → 2; etiket u [t150] 1 → t.

## term-length
Terim 100 `a`; metin aynı sözcük ve `b` → x 1 → x.

## default-length
Default 100 `d`; `merhaba` eşleşmez → label 100 `d`, x 0.
'''

LX = lambda metin, sozluk, varsayilan: {"text": metin, "lexicon": sozluk, "default": varsayilan}  # noqa: E731
R = lambda etiket, *puanlar: {"label": etiket, "scores": [{"label": e, "score": p} for e, p in puanlar]}  # noqa: E731
L50 = {f"l{i:02d}": [f"w{i:02d}"] for i in range(50)}
T200 = [f"t{i:03d}" for i in range(200)]


def basari(kimlik, case, covers, oracle, girdi, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": beklenen}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["clear-winner"], "clear-winner",
           LX("Fatura ödemesi gecikti, FATURA tekrar",
              {"muhasebe": ["fatura", "ödeme"], "destek": ["gecikti", "hata"]}, "diğer"),
           R("muhasebe", ("destek", 1), ("muhasebe", 2))),
    basari("no-match", "typical", ["no-match"], "no-match",
           LX("Bugün hava güzel", {"spor": ["maç", "gol"], "ekonomi": ["faiz"]}, "diğer"),
           R("diğer", ("ekonomi", 0), ("spor", 0))),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", LX("", {"a": ["b"]}, "boş"), R("boş", ("a", 0))),
    basari("punctuation-only-text", "boundary", ["empty-text"], "empty-text",
           LX("?!… --- ¿¡", {"a": ["b"]}, "boş"), R("boş", ("a", 0))),
    basari("one-label", "boundary", ["label-count"], "label-count", LX("a", {"x": ["a"]}, "d"), R("x", ("x", 1))),
    basari("fifty-labels", "boundary", ["label-count"], "label-count", LX("w07 w07 w49", L50, "d"),
           R("l07", *[(f"l{i:02d}", 2 if i == 7 else 1 if i == 49 else 0) for i in range(50)])),
    gecersiz("fifty-one-labels", LX("w00", {**L50, "l50": ["w50"]}, "d"), ["label-count"]),
    basari("label-100", "boundary", ["label-length"], "label-length",
           LX("kedi", {"e" * 100: ["kedi"], "b": ["köpek"]}, "d"), R("e" * 100, ("b", 0), ("e" * 100, 1))),
    gecersiz("label-101", LX("kedi", {"e" * 101: ["kedi"]}, "d"), ["label-length"]),
    gecersiz("label-empty", LX("kedi", {"": ["kedi"]}, "d"), ["label-length"]),
    basari("terms-200", "boundary", ["term-count"], "term-count",
           LX("t150 t199 t000x", {"t": T200, "u": ["t150"]}, "d"), R("t", ("t", 2), ("u", 1))),
    gecersiz("terms-201", LX("t150", {"t": T200 + ["t200"]}, "d"), ["term-count"]),
    gecersiz("terms-empty", LX("a", {"x": []}, "d"), ["term-count"]),
    basari("term-100", "boundary", ["term-length"], "term-length",
           LX("a" * 100 + " b", {"x": ["a" * 100]}, "d"), R("x", ("x", 1))),
    gecersiz("term-101", LX("a" * 101, {"x": ["a" * 101]}, "d"), ["term-length"]),
    gecersiz("term-empty", LX("a", {"x": [""]}, "d"), ["term-length"]),
    basari("default-100", "boundary", ["default-length"], "default-length",
           LX("merhaba", {"x": ["selam"]}, "d" * 100), R("d" * 100, ("x", 0))),
    gecersiz("default-101", LX("merhaba", {"x": ["selam"]}, "d" * 101), ["default-length"]),
    # uçlar
    basari("multi-word-term", "edge", ["multi-word-term"], "multi-word-term",
           LX("Giriş yapamıyorum, giriş... yapamıyorum! giriş_yapamıyorum giriş yapamıyorumdur",
              {"hesap": ["giriş-yapamıyorum"], "fatura": ["fatura"]}, "genel"),
           R("hesap", ("fatura", 0), ("hesap", 3))),
    basari("overlapping-occurrences", "edge", ["overlapping-occurrences"], "overlapping-occurrences",
           LX("a a a a b", {"x": ["a a"], "y": ["a a a"]}, "d"), R("x", ("x", 3), ("y", 2))),
    basari("duplicate-term", "edge", ["duplicate-term"], "duplicate-term",
           LX("kargo geldi kargo", {"lojistik": ["kargo", "kargo"], "satis": ["kargo", "geldi"]}, "d"),
           R("lojistik", ("lojistik", 4), ("satis", 3))),
    basari("casefold", "edge", ["casefold"], "casefold",
           LX("STRASSE und Straße; İSTANBUL, Istanbul; ΣΟΦΟΣ σοφος \ufb01nal ılık",
              {"de": ["straße"], "tr": ["İstanbul"], "en": ["ISTANBUL", "final"], "el": ["ΣΟΦΟΣ"], "zz": ["ILIK"]},
              "d"),
           R("de", ("de", 2), ("el", 2), ("en", 2), ("tr", 1), ("zz", 0))),
    basari("tie-code-point-order", "edge", ["tie-code-point-order"], "tie-code-point-order",
           LX("çay deniz zeytin", {"çay": ["çay"], "deniz": ["deniz"], "Zeytin": ["zeytin"]}, "d"),
           R("Zeytin", ("Zeytin", 1), ("deniz", 1), ("çay", 1))),
    basari("tie-astral", "edge", ["tie-astral"], "tie-astral",
           LX("kedi köpek", {"\U0001F600": ["kedi"], "\uff21": ["köpek"]}, "d"),
           R("\uff21", ("\uff21", 1), ("\U0001F600", 1))),
    basari("word-boundaries", "edge", ["word-boundaries"], "word-boundaries",
           LX("ödemesi ödeme_planı 3D-yazıcı x\u00b2 cafe\u0301",
              {"a": ["ödeme planı", "ödeme"], "b": ["3D yazıcı"], "c": ["caf\u00e9"], "d": ["cafe"], "e": ["x\u00b2"]},
              "d"),
           R("a", ("a", 2), ("b", 1), ("c", 0), ("d", 1), ("e", 1))),
    # sözleşmedeki geçersizler
    gecersiz("lexicon-empty", LX("a", {}, "d"), ["label-count"]),
    gecersiz("term-no-word", LX("a", {"x": ["..."]}, "d")),
    gecersiz("default-empty", LX("a", {"x": ["a"]}, ""), ["default-length"]),
    # şema ve alan kuralları
    gecersiz("term-underscore-only", LX("a", {"x": ["a", "_"]}, "d")),
    gecersiz("term-combining-only", LX("a", {"x": ["\u0301"]}, "d")),
    gecersiz("term-space-only", LX("a", {"x": [" "]}, "d")),
    gecersiz("term-not-string", LX("a", {"x": [1]}, "d")),
    gecersiz("terms-not-array", LX("a", {"x": "a"}, "d")),
    gecersiz("lexicon-not-object", LX("a", [["x", "a"]], "d")),
    gecersiz("text-number", LX(5, {"x": ["a"]}, "d")),
    gecersiz("default-null", LX("a", {"x": ["a"]}, None)),
    gecersiz("missing-text", {"lexicon": {"x": ["a"]}, "default": "d"}),
    gecersiz("missing-lexicon", {"text": "a", "default": "d"}),
    gecersiz("missing-default", {"text": "a", "lexicon": {"x": ["a"]}}),
    gecersiz("extra-field", {**LX("a", {"x": ["a"]}, "d"), "lang": "tr"}),
]
