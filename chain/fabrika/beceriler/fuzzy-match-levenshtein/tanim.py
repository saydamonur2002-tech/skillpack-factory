AD = "fuzzy-match-levenshtein"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find the candidates whose code-point Levenshtein distance to a query is at most a limit, with unit-cost "
            "insertion, deletion and substitution, no case folding or normalization, sorted by distance and then "
            "candidate position.")
GOVDE = (
    "Sorguya Levenshtein uzaklığı belli sınırı aşmayan adayları bulur. Kaynak: V. I. Levenshtein (1966) düzenleme "
    "uzaklığı, Wagner–Fischer dinamik programlaması; özgün uygulama.\n\n"
    "Girdi: `query` (metin), `candidates` (metin listesi), `max_distance` (0–100 tam sayı); hepsi zorunlu, başka alan "
    "yok. `query` ve her aday en çok 200 Unicode kod noktası; `candidates` en çok 1000 öğe, boş olabilir. "
    "Karşılaştırma kod noktası düzeyinde, birebir (harf duyarlı, normalleştirmesiz).\n\n"
    "Uzaklık: bir kod noktası ekleme, silme ya da değiştirme 1 maliyet; en küçük toplam.\n\n"
    "Sonuç: uzaklığı `max_distance`'ı aşmayan adaylar, uzaklığa göre küçükten büyüğe, eşitlikte aday sırasıyla. "
    "Yinelenen adayların her biri ayrı satırdır. Çıktı: `matches` listesi, her öğe `{\"candidate\": metin, "
    "\"distance\": n, \"index\": aday sırası (0'dan)}`. Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; "
    "kısmi sonuç yoktur. Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.")
METIN = {"type": "string", "maxLength": 200}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["query", "candidates", "max_distance"],
    "description": "Sorgu, aday listesi ve en büyük uzaklık.",
    "properties": {
        "query": METIN,
        "candidates": {"type": "array", "maxItems": 1000, "items": METIN},
        "max_distance": {"type": "integer", "minimum": 0, "maximum": 100},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["matches"],
    "description": "Sınırı aşmayan adaylar: uzaklık, sonra aday sırası.",
    "properties": {"matches": {"type": "array", "maxItems": 1000, "items": {
        "type": "object", "additionalProperties": False, "required": ["candidate", "distance", "index"],
        "properties": {"candidate": METIN, "distance": {"type": "integer", "minimum": 0, "maximum": 100},
                       "index": {"type": "integer", "minimum": 0, "maximum": 999}}}}},
}
BOLUMLER = ["ascii-words", "no-candidates", "turkish-letters"]
SINIRLAR = ["candidates-count", "distance-equals-max", "empty-strings", "length-200", "max-distance-range"]
UCLAR = ["case-sensitive", "code-point-level", "duplicate-candidates", "no-normalization", "tie-candidate-order",
         "transposition-cost-two"]
KAPSAM = {
    "ascii-words": "Latin harfli sözcükler: değiştirme, ekleme, silme; sınırı aşan aday yazılmaz (sözleşme örneği, "
                   "kitten/sitting 3).",
    "turkish-letters": "`İ`, `I`, `i` üç ayrı kod noktası; Türkçe büyük harfli aday.",
    "no-candidates": "Boş aday listesi: sonuç boş.",
    "candidates-count": "1000 aday geçerli (yalnız sonuncusu eşleşir, `index` 999), 1001 geçersiz.",
    "distance-equals-max": "Uzaklığı tam `max_distance` olan aday yazılır, bir fazlası yazılmaz.",
    "empty-strings": "Boş sorgu ve boş aday: uzaklık öteki metnin kod noktası sayısı; iki boş metin 0.",
    "length-200": "200 kod noktalı sorgu ve aday (ASCII ve 200 emoji, 800 bayt) geçerli; 201 kod noktası geçersiz.",
    "max-distance-range": "`max_distance` 0 (yalnız birebir) ve 100 geçerli; −1, 101, kesirli, metin, mantıksal ve "
                          "boş değer geçersiz.",
    "case-sensitive": "Büyük/küçük harf farkı bir değiştirmedir (`a`/`A`, `İSTANBUL` 7).",
    "code-point-level": "Düzlem dışı karakter (😀, UTF-16'da iki birim, UTF-8'de dört bayt) bir kod noktası: "
                        "😀/😁 1, 😀/`` 1, 😀/😀😀 1.",
    "no-normalization": "`é` (U+00E9) ile `e` + U+0301 farklı: uzaklık 2; `É` bir değiştirme.",
    "transposition-cost-two": "Yer değiştirme iki işlem: `ab`/`ba` 2 (Damerau değil).",
    "tie-candidate-order": "Eşit uzaklıklarda aday sırası; çıktı uzaklığa göre, aday sırasına göre değil.",
    "duplicate-candidates": "Yinelenen adayların her biri kendi `index` değeriyle ayrı satır.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "max-distance-minus-1"
OGRETI = ("Uzaklık, sorguyu adaya çeviren en az kod noktası ekleme, silme ve değiştirme sayısıdır; her işlem 1. "
          "Harf büyüklüğü ve Unicode normalleştirmesi yok sayılmaz. Uzaklığı `max_distance`'ı aşmayan adaylar "
          "uzaklığa, eşitlikte aday sırasına göre yazılır; her satır adayın 0'dan sırasını taşır.")
KAYNAK = ("Özgün kural (sözleşme). Yöntem: V. I. Levenshtein (1966) düzenleme uzaklığı, Wagner–Fischer (1974) dinamik "
          "programlaması. Beklenen uzaklıklar beceri koşusundan önce elle, hizalama yazılarak bulundu; alt sınır "
          "(uzunluk farkı, ortak karakter olmaması) ile doğrulandı. Ayrıca sözleşme metninden yazılmış küçük, ayrı bir "
          "karşı hesaplayıcıyla karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle, hizalama yazılarak. Gösterim: `x→y` değiştirme, `+x` ekleme, `−x` silme. Alt sınır: |uzunluk farkı| ve
eşleşmeyen karakter sayısı. Sıra: uzaklık, sonra aday sırası (index).

Varsayımlar ve notlar: sözleşme bu beceride açık; belirsiz yer görülmedi.

## ascii-words
Sözleşme örneği: sorgu `kitap`; kitab 1 (p→b), kitaplık 3 (+l +ı +k), katip 2 (i→a, a→i), kitap 0; sınır 2 →
kitap (3) 0, kitab (0) 1, katip (2) 2; kitaplık yazılmaz.
Sorgu `kitten`, sınır 3: sitting 3 (k→s, e→i, +g; alt sınır: uzunluk farkı 1 ve iki eşleşmeyen konum),
kitchen 2 (t→c, +h), mitten 1 (k→m), written 2 (k→r, +w önde: w r i t t e n), kitten 0, dog 6 (ortak harf yok,
en uzun 6) yazılmaz. → kitten (4) 0, mitten (2) 1, kitchen (1) 2, written (3) 2, sitting (0) 3.

## turkish-letters
Sorgu `İstanbul` (U+0130), sınır 8: istanbul 1 (İ→i), Istanbul 1 (İ→I), İSTANBUL 7 (yedi küçük harf → büyük;
ortak yalnız İ), İstanbul 0. → İstanbul (3) 0, istanbul (0) 1, Istanbul (1) 1, İSTANBUL (2) 7.
Sınır 0, sorgu `a`, adaylar a, A, b, a → a (0) 0, a (3) 0.

## no-candidates
candidates [] → matches [].

## empty-strings
Sorgu ``, adaylar abc, ``, a, ab, sınır 2: abc 3 yazılmaz, `` 0, a 1, ab 2 → `` (1) 0, a (2) 1, ab (3) 2.
Sorgu `abc`, adaylar ``, abc, sınır 3: `` 3 (üç silme), abc 0 → abc (1) 0, `` (0) 3.

## distance-equals-max
Sorgu `kitap`, adaylar kitaplık, kitapçı, sınır 3: kitaplık 3 (= sınır, yazılır), kitapçı 2 (+ç +ı) →
kitapçı (1) 2, kitaplık (0) 3.

## length-200
Sorgu a×200, adaylar a×100, b×200, a×99, a×200, sınır 100: a×100 100 (100 silme; yazılır), b×200 200, a×99 101
(yazılmaz), a×200 0 → a×200 (3) 0, a×100 (0) 100.
Sorgu 😀×200 (200 kod noktası), adaylar 😀×199 + 😁, 😀×200, sınır 1 → 😀×200 (1) 0, 😀×199😁 (0) 1.

## candidates-count
Sorgu `a`, adaylar b×999 kez (her biri `b`) ve sonda `a` (1000 aday), sınır 0 → a (999) 0.

## code-point-level
Sorgu 😀 (U+1F600), adaylar ``, 😁, 😀😀, e + U+0301, 😀; sınır 1: `` 1, 😁 1, 😀😀 1, e + U+0301 2 (yazılmaz),
😀 0 → 😀 (4) 0, `` (0) 1, 😁 (1) 1, 😀😀 (2) 1.

## no-normalization
Sorgu `é` (U+00E9), adaylar e + U+0301, e, é, É; sınır 2: e + U+0301 2 (é→e, +U+0301), e 1, é 0, É 1 →
é (2) 0, e (1) 1, É (3) 1, e + U+0301 (0) 2.

## transposition-cost-two
Sorgu `ab`, adaylar ba, abc, a, b, ``; sınır 2: ba 2 (a→b, b→a), abc 1, a 1, b 1, `` 2 →
abc (1) 1, a (2) 1, b (3) 1, ba (0) 2, `` (4) 2.
'''


def basari(kimlik, case, covers, oracle, sorgu, adaylar, sinir, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"query": sorgu, "candidates": adaylar, "max_distance": sinir},
            "expected": {"matches": [{"candidate": adaylar[i], "distance": d, "index": i} for i, d in sonuc]}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


E = "\U0001F600"
E2 = "\U0001F601"
TEK = {"query": "kitap", "candidates": ["kitab"], "max_distance": 2}

VEKTORLER = [
    basari("ornek", "typical", ["ascii-words", "distance-equals-max"], "ascii-words",
           "kitap", ["kitab", "kitaplık", "katip", "kitap"], 2, [(3, 0), (0, 1), (2, 2)]),
    basari("kitten", "typical", ["ascii-words", "tie-candidate-order"], "ascii-words",
           "kitten", ["sitting", "kitchen", "mitten", "written", "kitten", "dog"], 3,
           [(4, 0), (2, 1), (1, 2), (3, 2), (0, 3)]),
    basari("turkish-letters", "typical", ["case-sensitive", "tie-candidate-order", "turkish-letters"],
           "turkish-letters", "İstanbul", ["istanbul", "Istanbul", "İSTANBUL", "İstanbul"], 8,
           [(3, 0), (0, 1), (1, 1), (2, 7)]),
    basari("no-candidates", "typical", ["no-candidates"], "no-candidates", "x", [], 5, []),
    # sınırlar
    basari("empty-query", "boundary", ["empty-strings"], "empty-strings", "", ["abc", "", "a", "ab"], 2,
           [(1, 0), (2, 1), (3, 2)]),
    basari("empty-candidate", "boundary", ["distance-equals-max", "empty-strings"], "empty-strings",
           "abc", ["", "abc"], 3, [(1, 0), (0, 3)]),
    basari("max-distance-0", "boundary", ["case-sensitive", "duplicate-candidates", "max-distance-range"],
           "turkish-letters", "a", ["a", "A", "b", "a"], 0, [(0, 0), (3, 0)]),
    basari("distance-equals-max", "boundary", ["distance-equals-max"], "distance-equals-max",
           "kitap", ["kitaplık", "kitapçı"], 3, [(1, 2), (0, 3)]),
    basari("length-200-max-100", "boundary", ["distance-equals-max", "length-200", "max-distance-range"],
           "length-200", "a" * 200, ["a" * 100, "b" * 200, "a" * 99, "a" * 200], 100, [(3, 0), (0, 100)]),
    basari("length-200-astral", "boundary", ["code-point-level", "length-200"], "length-200",
           E * 200, [E * 199 + E2, E * 200], 1, [(1, 0), (0, 1)]),
    basari("candidates-1000", "boundary", ["candidates-count"], "candidates-count",
           "a", ["b"] * 999 + ["a"], 0, [(999, 0)]),
    # uçlar
    basari("code-point-level", "edge", ["code-point-level", "tie-candidate-order"], "code-point-level",
           E, ["", E2, E + E, "e\u0301", E], 1, [(4, 0), (0, 1), (1, 1), (2, 1)]),
    basari("no-normalization", "edge", ["case-sensitive", "no-normalization"], "no-normalization",
           "\u00e9", ["e\u0301", "e", "\u00e9", "\u00c9"], 2, [(2, 0), (1, 1), (3, 1), (0, 2)]),
    basari("transposition-cost-two", "edge", ["tie-candidate-order", "transposition-cost-two"],
           "transposition-cost-two", "ab", ["ba", "abc", "a", "b", ""], 2, [(1, 1), (2, 1), (3, 1), (0, 2), (4, 2)]),
    # sözleşmedeki geçersizler
    gecersiz("max-distance-minus-1", {**TEK, "max_distance": -1}, ["max-distance-range"]),
    gecersiz("max-distance-101", {**TEK, "max_distance": 101}, ["max-distance-range"]),
    gecersiz("candidate-not-string", {**TEK, "candidates": ["kitab", 5]}),
    # şema ve alan kuralları
    gecersiz("max-distance-fraction", {**TEK, "max_distance": 1.5}, ["max-distance-range"]),
    gecersiz("max-distance-string", {**TEK, "max_distance": "2"}, ["max-distance-range"]),
    gecersiz("max-distance-bool", {**TEK, "max_distance": True}, ["max-distance-range"]),
    gecersiz("max-distance-null", {**TEK, "max_distance": None}, ["max-distance-range"]),
    gecersiz("query-201", {**TEK, "query": "a" * 201}, ["length-200"]),
    gecersiz("query-201-astral", {**TEK, "query": E * 201}, ["length-200"]),
    gecersiz("candidate-201", {**TEK, "candidates": ["b" * 201]}, ["length-200"]),
    gecersiz("candidates-1001", {**TEK, "candidates": ["b"] * 1001}, ["candidates-count"]),
    gecersiz("candidates-not-array", {**TEK, "candidates": "kitab"}),
    gecersiz("candidates-null", {**TEK, "candidates": None}),
    gecersiz("query-null", {**TEK, "query": None}),
    gecersiz("query-missing", {"candidates": ["kitab"], "max_distance": 2}),
    gecersiz("candidates-missing", {"query": "kitap", "max_distance": 2}),
    gecersiz("max-distance-missing", {"query": "kitap", "candidates": ["kitab"]}),
    gecersiz("extra-field", {**TEK, "case_sensitive": False}),
]
