AD = "rule-forward-chain"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Forward-chain Horn rules over a list of facts: scan the rules in order, add each conclusion whose "
            "conditions are all known, repeat whole passes until a pass adds nothing, and return the known facts in "
            "insertion order with the rule that derived each new one.")
GOVDE = (
    "Olgular ve \"eğer … ise …\" kurallarıyla ileri zincirleme çıkarım yapar. Kaynak: Horn cümleleri üzerinde ileri "
    "zincirleme (Russell ve Norvig, AIMA, 7.5.4); özgün uygulama.\n\n"
    "Girdi: `facts` (olgu listesi) ve `rules` (`{\"if\": [olgu, ...], \"then\": olgu}` listesi); ikisi zorunlu, "
    "başka alan yok.\n\n"
    "Olgu: 1–100 karakterlik metin, birebir karşılaştırılır (harf duyarlı, kırpmasız). `facts` en çok 1000, `rules` "
    "en çok 1000 öğe; bir kuralın `if` listesi en çok 50 olgu ve boş olabilir (koşulsuz kural).\n\n"
    "Başlangıç bilgisi `facts`'ın yinelenmeler atılmış hâlidir (ilk geçiş sırası korunur).\n\n"
    "Çıkarım: kurallar listedeki sırayla taranır; `if` olgularının hepsi o an biliniyorsa ve `then` bilinmiyorsa "
    "`then` bilgiye eklenir (aynı turda sonraki kurallar onu görür). Bir turda hiç olgu eklenmezse durulur; eklenirse "
    "tarama baştan yinelenir.\n\n"
    "Çıktı: `facts` bütün bilinen olgular, ekleniş sırasıyla; `derived` her eklenen olgu için `{\"fact\": olgu, "
    "\"rule\": kuralın 0'dan sıra numarası}`, ekleniş sırasıyla. Kurala uymayan tek bir alan bütün girdiyi "
    "INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.")
OLGU = {"type": "string", "minLength": 1, "maxLength": 100}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["facts", "rules"],
    "description": "Başlangıç olguları ve sıralı kurallar.",
    "properties": {
        "facts": {"type": "array", "maxItems": 1000, "items": OLGU},
        "rules": {"type": "array", "maxItems": 1000, "items": {
            "type": "object", "additionalProperties": False, "required": ["if", "then"],
            "properties": {"if": {"type": "array", "maxItems": 50, "items": OLGU}, "then": OLGU}}},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["facts", "derived"],
    "description": "Bilinen olgular ekleniş sırasıyla ve türetilen olguların kural numaraları.",
    "properties": {
        "facts": {"type": "array", "maxItems": 2000, "items": OLGU},
        "derived": {"type": "array", "maxItems": 1000, "items": {
            "type": "object", "additionalProperties": False, "required": ["fact", "rule"],
            "properties": {"fact": OLGU, "rule": {"type": "integer", "minimum": 0, "maximum": 999}}}},
    },
}
BOLUMLER = ["chained-derivation", "independent-rules", "no-applicable-rule"]
SINIRLAR = ["empty-lists", "fact-length", "facts-count", "if-size", "rules-count"]
UCLAR = ["already-known-then", "case-and-space-exact", "cycle", "duplicate-facts", "full-rescan",
         "repeated-condition", "round-order", "same-round-visibility", "unconditional-rule"]
KAPSAM = {
    "chained-derivation": "Bir kuralın sonucu ötekinin koşulu; çok koşullu kural, birden çok tur (sözleşme örneği).",
    "independent-rules": "Birbirine bağlı olmayan kurallar tek turda; koşulu hiç sağlanmayan kural atlanır.",
    "no-applicable-rule": "Hiçbir kural tetiklenmez: `facts` yinelenmesiz başlangıç bilgisi, `derived` boş.",
    "empty-lists": "`facts` ve `rules` boş: iki boş liste.",
    "fact-length": "1 ve 100 karakterlik olgu (100 `ğ`, 200 bayt) geçerli; boş ve 101 karakterlik olgu "
                   "`facts`, `if` ve `then` içinde geçersiz.",
    "facts-count": "1000 olgu geçerli, 1001 geçersiz.",
    "rules-count": "1000 kural geçerli (tek turda 1000 türetme), 1001 geçersiz.",
    "if-size": "50 koşullu kural geçerli (biri eksikse tetiklenmez), 51 koşul geçersiz.",
    "round-order": "Kurallar ters sırada: her tur bir olgu ekler, `derived` kural numaraları 2, 1, 0.",
    "same-round-visibility": "Aynı turda eklenen olguyu sonraki kural görür: tur sonu anlık görüntüsüyle "
                             "farklı sıra çıkar.",
    "full-rescan": "Ekleme olunca tarama tur bitince baştan yinelenir (eklemeden hemen sonra değil).",
    "unconditional-rule": "Boş `if` ilk turda tetiklenir; sonucu zaten biliniyorsa eklenmez.",
    "duplicate-facts": "Yinelenen başlangıç olguları ilk geçiş sırasıyla bir kez yazılır.",
    "already-known-then": "Aynı sonucu veren ikinci kural eklemez; sonucu sonradan bilinen kural yeniden eklemez.",
    "case-and-space-exact": "Harf duyarlı ve kırpmasız karşılaştırma: `Yağmur`/`yağmur`, ` ıslak`/`ıslak`, "
                            "`Yağmur `/`Yağmur` farklı olgular.",
    "cycle": "Birbirini doğuran kurallar döngüye girmez; her olgu bir kez eklenir.",
    "repeated-condition": "`if` içinde yinelenen olgu ve sonucu kendi koşulu olan kural.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "fact-empty"
OGRETI = ("Başlangıç olguları yinelenmesiz yazılır. Kurallar listedeki sırayla taranır; koşullarının hepsi biliniyor "
          "ve sonucu bilinmiyorsa sonuç hemen eklenir, aynı turdaki sonraki kurallar onu görür. Tur bir olgu "
          "eklediyse tarama baştan yinelenir, eklemediyse durulur. `derived` her eklenen olguyu ekleyen kuralın "
          "0'dan sıra numarasıyla verir.")
KAYNAK = ("Özgün kural (sözleşme). Yöntem: Horn cümleleri üzerinde ileri zincirleme (Russell ve Norvig, AIMA, 7.5.4). "
          "Beklenen değerler beceri koşusundan önce elle, tur tur izlenerek yazıldı. Ayrıca sözleşme metninden yazılmış "
          "küçük, ayrı bir karşı izleyiciyle karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle, tur tur izlendi. Gösterim: `a→b` = `{"if":["a"],"then":"b"}`, `[]→g` koşulsuz kural; `kN` kural N.
Sonuç `facts` ekleniş sırasıyla, `derived` (olgu, kural) çiftleri ekleniş sırasıyla.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor; vektöre konmadı):
- "Karakter" Unicode kod noktası olarak okundu (Python `len`, JSON Schema `maxLength`). Yalnız Temel Çok Dilli
  Düzlem karakterleriyle sınandı (100 `ğ`); düzlem dışı karakterin sayımı (UTF-16 birimi mi, kod noktası mı) vektöre
  konmadı.
- Kural nesnesinde `if` alanının zorunluluğu sözleşmede açık değil (biçim `{"if": [...], "then": ...}` ve "başka
  alan yok"); şemada iki alan da zorunlu, `if` eksik kural için vektör yok.
- Çıktı `facts` en çok 2000 öğe (1000 başlangıç + 1000 kural) olarak şemaya yazıldı.

## chained-derivation
Sözleşme örneği: `yağmur`; k0 `ıslak→kaygan`, k1 `yağmur→ıslak`, k2 `[]→gün`. Tur 1: k0 atlanır (ıslak yok),
k1 ıslak, k2 gün. Tur 2: k0 kaygan. Tur 3: ekleme yok. → facts [yağmur, ıslak, gün, kaygan],
derived (ıslak,1), (gün,2), (kaygan,0).
Hayvan: `tüyü var`, `süt verir`, `et yer`; k0 `memeli ∧ et yer→etçil`, k1 `tüyü var→memeli`,
k2 `etçil ∧ sarı-kahverengi→çita`. Tur 1: k0 atlanır, k1 memeli, k2 atlanır. Tur 2: k0 etçil, k2 atlanır
(sarı-kahverengi yok). Tur 3: ekleme yok. → facts [tüyü var, süt verir, et yer, memeli, etçil],
derived (memeli,1), (etçil,0).

## independent-rules
`a`, `b`; k0 `a→x`, k1 `b→y`, k2 `c→z`. Tur 1: x, y; k2 atlanır. Tur 2: ekleme yok. → facts [a, b, x, y],
derived (x,0), (y,1).

## no-applicable-rule
`p`, `q`, `p`; k0 `r→s`, k1 `p ∧ r→t`. Başlangıç [p, q]; r hiç bilinmez. → facts [p, q], derived [].

## empty-lists
facts [], rules [] → facts [], derived [].

## fact-length
`a` (1 karakter), `ğ`×100 (100 karakter, 200 bayt); k0 `ğ×100→Z×100`. Tur 1: Z×100. → facts [a, ğ×100, Z×100],
derived (Z×100,0).

## facts-count
`o000`…`o999` (1000 olgu, sıralı); k0 `o999 ∧ o000→son`. → facts [o000…o999, son], derived (son,0).

## rules-count
`k0`; kural i (i = 0…999) `k{i}→k{i+1}`. Tur 1: her kural bir öncekinin sonucunu aynı turda görür, k1…k1000
eklenir. Tur 2: ekleme yok. → facts [k0, k1, …, k1000], derived (k{i+1}, i), i = 0…999.

## if-size
`s0`…`s49`; k0 `s0 ∧ … ∧ s49→hepsi` (50 koşul), k1 `s0 ∧ … ∧ s48 ∧ yok→hiç` (50 koşul, `yok` bilinmez).
→ facts [s0…s49, hepsi], derived (hepsi,0).

## round-order
`a`; k0 `c→d`, k1 `b→c`, k2 `a→b`. Tur 1: b (k2). Tur 2: c (k1). Tur 3: d (k0). Tur 4: ekleme yok.
→ facts [a, b, c, d], derived (b,2), (c,1), (d,0).

## same-round-visibility
`a`; k0 `a→b`, k1 `b→c`, k2 `a→d`. Tur 1: b, sonra k1 b'yi görür ve c ekler, sonra d. → facts [a, b, c, d],
derived (b,0), (c,1), (d,2). (Tur başı anlık görüntüsüyle c ikinci tura kalır ve sıra a, b, d, c olurdu.)

## full-rescan
`a`; k0 `c→d`, k1 `a→b`, k2 `b→c`, k3 `a→e`. Tur 1: k0 atlanır, b, c, e. Tur 2: d (k0). Tur 3: ekleme yok.
→ facts [a, b, c, e, d], derived (b,1), (c,2), (e,3), (d,0). (Her eklemeden hemen sonra baştan başlansaydı d, e'den
önce gelirdi.)

## unconditional-rule
facts []; k0 `[]→gün`, k1 `gün→ışık`, k2 `[]→gün`. Tur 1: gün, ışık; k2 atlanır (gün biliniyor).
→ facts [gün, ışık], derived (gün,0), (ışık,1).
`gün`; k0 `[]→gün` → sonuç biliniyor, eklenmez → facts [gün], derived [].

## duplicate-facts
`b`, `a`, `b`, `c`, `a`; k0 `a→b` (b biliniyor). → facts [b, a, c], derived [].

## already-known-then
`b`; k0 `c→x`, k1 `b→x`, k2 `x→c`. Tur 1: k0 atlanır, x (k1), c (k2). Tur 2: k0'ın koşulu artık var ama x
biliniyor; ekleme yok. → facts [b, x, c], derived (x,1), (c,2).
`a`, `b`; k0 `a→x`, k1 `b→x` → yalnız (x,0). → facts [a, b, x], derived (x,0).

## case-and-space-exact
`Yağmur`, ` ıslak`; k0 `yağmur→A`, k1 `ıslak→B`, k2 `Yağmur→yağmur`, k3 `Yağmur ␠→C`. Tur 1: k0 atlanır,
k1 atlanır (yalnız ` ıslak` var), yağmur (k2), k3 atlanır. Tur 2: A (k0). Tur 3: ekleme yok.
→ facts [Yağmur, ␠ıslak, yağmur, A], derived (yağmur,2), (A,0).

## cycle
`a`; k0 `a→b`, k1 `b→a`, k2 `b→c`, k3 `c→b`. Tur 1: b, k1 atlanır (a biliniyor), c, k3 atlanır. Tur 2: ekleme yok.
→ facts [a, b, c], derived (b,0), (c,2).

## repeated-condition
`a`; k0 `x→x`, k1 `a ∧ a ∧ a→y`. k0 hiç tetiklenmez; y (k1). → facts [a, y], derived (y,1).
'''


def S(facts, derived):
    return {"facts": facts, "derived": [{"fact": f, "rule": r} for f, r in derived]}


def K(kosul, sonuc):
    return {"if": kosul, "then": sonuc}


def basari(kimlik, case, covers, oracle, facts, rules, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"facts": facts, "rules": rules}, "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


G100 = "ğ" * 100
Z100 = "Z" * 100
O1000 = [f"o{i:03d}" for i in range(1000)]
KURAL1000 = [K([f"k{i}"], f"k{i + 1}") for i in range(1000)]
S50 = [f"s{i}" for i in range(50)]

VEKTORLER = [
    basari("ornek", "typical", ["chained-derivation", "round-order", "unconditional-rule"], "chained-derivation",
           ["yağmur"], [K(["ıslak"], "kaygan"), K(["yağmur"], "ıslak"), K([], "gün")],
           S(["yağmur", "ıslak", "gün", "kaygan"], [("ıslak", 1), ("gün", 2), ("kaygan", 0)])),
    basari("animal-chain", "typical", ["chained-derivation"], "chained-derivation",
           ["tüyü var", "süt verir", "et yer"],
           [K(["memeli", "et yer"], "etçil"), K(["tüyü var"], "memeli"), K(["etçil", "sarı-kahverengi"], "çita")],
           S(["tüyü var", "süt verir", "et yer", "memeli", "etçil"], [("memeli", 1), ("etçil", 0)])),
    basari("independent-rules", "typical", ["independent-rules"], "independent-rules",
           ["a", "b"], [K(["a"], "x"), K(["b"], "y"), K(["c"], "z")],
           S(["a", "b", "x", "y"], [("x", 0), ("y", 1)])),
    basari("no-applicable-rule", "typical", ["duplicate-facts", "no-applicable-rule"], "no-applicable-rule",
           ["p", "q", "p"], [K(["r"], "s"), K(["p", "r"], "t")], S(["p", "q"], [])),
    # sınırlar
    basari("empty-lists", "boundary", ["empty-lists"], "empty-lists", [], [], S([], [])),
    basari("fact-length-1-and-100", "boundary", ["fact-length"], "fact-length",
           ["a", G100], [K([G100], Z100)], S(["a", G100, Z100], [(Z100, 0)])),
    basari("facts-1000", "boundary", ["facts-count"], "facts-count",
           O1000, [K(["o999", "o000"], "son")], S(O1000 + ["son"], [("son", 0)])),
    basari("rules-1000", "boundary", ["rules-count", "same-round-visibility"], "rules-count",
           ["k0"], KURAL1000,
           S([f"k{i}" for i in range(1001)], [(f"k{i + 1}", i) for i in range(1000)])),
    basari("if-50", "boundary", ["if-size"], "if-size",
           S50, [K(S50, "hepsi"), K(S50[:49] + ["yok"], "hiç")], S(S50 + ["hepsi"], [("hepsi", 0)])),
    # uçlar
    basari("round-order", "edge", ["round-order"], "round-order",
           ["a"], [K(["c"], "d"), K(["b"], "c"), K(["a"], "b")],
           S(["a", "b", "c", "d"], [("b", 2), ("c", 1), ("d", 0)])),
    basari("same-round-visibility", "edge", ["same-round-visibility"], "same-round-visibility",
           ["a"], [K(["a"], "b"), K(["b"], "c"), K(["a"], "d")],
           S(["a", "b", "c", "d"], [("b", 0), ("c", 1), ("d", 2)])),
    basari("full-rescan", "edge", ["full-rescan"], "full-rescan",
           ["a"], [K(["c"], "d"), K(["a"], "b"), K(["b"], "c"), K(["a"], "e")],
           S(["a", "b", "c", "e", "d"], [("b", 1), ("c", 2), ("e", 3), ("d", 0)])),
    basari("unconditional-rule", "edge", ["empty-lists", "unconditional-rule"], "unconditional-rule",
           [], [K([], "gün"), K(["gün"], "ışık"), K([], "gün")],
           S(["gün", "ışık"], [("gün", 0), ("ışık", 1)])),
    basari("unconditional-known", "edge", ["already-known-then", "unconditional-rule"], "unconditional-rule",
           ["gün"], [K([], "gün")], S(["gün"], [])),
    basari("duplicate-facts", "edge", ["already-known-then", "duplicate-facts"], "duplicate-facts",
           ["b", "a", "b", "c", "a"], [K(["a"], "b")], S(["b", "a", "c"], [])),
    basari("already-known-then", "edge", ["already-known-then"], "already-known-then",
           ["b"], [K(["c"], "x"), K(["b"], "x"), K(["x"], "c")],
           S(["b", "x", "c"], [("x", 1), ("c", 2)])),
    basari("same-then-two-rules", "edge", ["already-known-then"], "already-known-then",
           ["a", "b"], [K(["a"], "x"), K(["b"], "x")], S(["a", "b", "x"], [("x", 0)])),
    basari("case-and-space-exact", "edge", ["case-and-space-exact"], "case-and-space-exact",
           ["Yağmur", " ıslak"], [K(["yağmur"], "A"), K(["ıslak"], "B"), K(["Yağmur"], "yağmur"), K(["Yağmur "], "C")],
           S(["Yağmur", " ıslak", "yağmur", "A"], [("yağmur", 2), ("A", 0)])),
    basari("cycle", "edge", ["cycle"], "cycle",
           ["a"], [K(["a"], "b"), K(["b"], "a"), K(["b"], "c"), K(["c"], "b")],
           S(["a", "b", "c"], [("b", 0), ("c", 2)])),
    basari("repeated-condition", "edge", ["repeated-condition"], "repeated-condition",
           ["a"], [K(["x"], "x"), K(["a", "a", "a"], "y")], S(["a", "y"], [("y", 1)])),
    # sözleşmedeki geçersizler
    gecersiz("fact-empty", {"facts": [""], "rules": []}, ["fact-length"]),
    gecersiz("fact-101", {"facts": ["a" * 101], "rules": []}, ["fact-length"]),
    gecersiz("rule-then-missing", {"facts": ["a"], "rules": [{"if": ["a"]}]}),
    # şema ve alan kuralları
    gecersiz("if-fact-empty", {"facts": ["a"], "rules": [K([""], "b")]}, ["fact-length"]),
    gecersiz("if-fact-101", {"facts": ["a"], "rules": [K(["ğ" * 101], "b")]}, ["fact-length"]),
    gecersiz("then-empty", {"facts": ["a"], "rules": [K(["a"], "")]}, ["fact-length"]),
    gecersiz("then-101", {"facts": ["a"], "rules": [K(["a"], "b" * 101)]}, ["fact-length"]),
    gecersiz("facts-1001", {"facts": [f"o{i:04d}" for i in range(1001)], "rules": []}, ["facts-count"]),
    gecersiz("rules-1001", {"facts": [], "rules": [K([], f"r{i}") for i in range(1001)]}, ["rules-count"]),
    gecersiz("if-51", {"facts": [], "rules": [K([f"s{i}" for i in range(51)], "x")]}, ["if-size"]),
    gecersiz("facts-missing", {"rules": []}),
    gecersiz("rules-missing", {"facts": ["a"]}),
    gecersiz("extra-field", {"facts": [], "rules": [], "mode": "forward"}),
    gecersiz("rule-extra-field", {"facts": [], "rules": [{"if": [], "then": "a", "weight": 1}]}),
    gecersiz("facts-not-array", {"facts": "a", "rules": []}),
    gecersiz("facts-null", {"facts": None, "rules": []}),
    gecersiz("fact-number", {"facts": [1], "rules": []}),
    gecersiz("rules-not-array", {"facts": [], "rules": {"if": [], "then": "a"}}),
    gecersiz("rule-not-object", {"facts": [], "rules": ["a→b"]}),
    gecersiz("if-not-array", {"facts": ["a"], "rules": [{"if": "a", "then": "b"}]}),
    gecersiz("then-not-string", {"facts": ["a"], "rules": [{"if": ["a"], "then": ["b"]}]}),
]
