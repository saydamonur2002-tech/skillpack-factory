AD = "finite-csp-solve"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Solve a finite-domain integer constraint satisfaction problem with eq, neq, lt, le, all_different and "
            "sum_eq constraints by backtracking and return the lexicographically first solution with variables in "
            "code point order and domains ascending, or null.")
GOVDE = (
    "Sonlu tam sayı tanım kümeli kısıt sağlama problemine (CSP) sözlük sırasında ilk çözümü bulur. Kaynak: geri "
    "izlemeli arama (Russell ve Norvig, AIMA, 6. bölüm); özgün uygulama.\n\n"
    "Girdi: `variables` (`{ad: [tam sayı, ...]}`) ve `constraints` (kısıt listesi); ikisi zorunlu, başka alan "
    "yok.\n\n"
    "- Değişken adı `[A-Za-z_][A-Za-z0-9_]*`, 1–30 değişken. Tanım kümesi 1–100 ayrık tam sayı, her biri "
    "−1.000.000..1.000.000.\n"
    "- Kısıtlar (en çok 200, liste boş olabilir): `{\"type\": \"eq\"|\"neq\"|\"lt\"|\"le\", \"a\": ad, \"b\": ad "
    "ya da tam sayı}` (a = b, a ≠ b, a < b, a ≤ b); `{\"type\": \"all_different\", \"vars\": [ad, ...]}` (en az 2 "
    "ayrık ad; değerler birbirinden farklı); `{\"type\": \"sum_eq\", \"vars\": [ad, ...], \"value\": tam sayı}` "
    "(en az 1 ayrık ad; toplam `value`, `value` −10⁹..10⁹). Adlar `variables` içinde olmalıdır; başka alan ya da "
    "tür geçersizdir.\n"
    "- Çözüm sırası: değişkenler adlarının Unicode kod noktası sırasıyla dizilir, her tanım kümesi küçükten "
    "büyüğe; bu dizilişteki değer dizilerinin sözlük sırasında ilk çözümü verilir.\n"
    "- Sonuç `{\"solution\": {ad: tam sayı, ...} ya da null}`; nesne anahtarları JCS sırasıyla yazılır.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
AD_SEMA = {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}
DEGER = {"type": "integer", "minimum": -1000000, "maximum": 1000000}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["variables", "constraints"],
    "description": "1–30 değişken ve tanım kümeleri (1–100 ayrık tam sayı, ±1.000.000); en çok 200 kısıt.",
    "properties": {
        "variables": {"type": "object", "minProperties": 1, "maxProperties": 30, "propertyNames": AD_SEMA,
                      "additionalProperties": {"type": "array", "minItems": 1, "maxItems": 100, "uniqueItems": True,
                                               "items": DEGER}},
        "constraints": {"type": "array", "maxItems": 200, "items": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["type", "a", "b"], "properties": {
                "type": {"enum": ["eq", "neq", "lt", "le"]}, "a": AD_SEMA,
                "b": {"oneOf": [AD_SEMA, {"type": "integer"}]}}},
            {"type": "object", "additionalProperties": False, "required": ["type", "vars"], "properties": {
                "type": {"const": "all_different"}, "vars": {"type": "array", "minItems": 2, "items": AD_SEMA}}},
            {"type": "object", "additionalProperties": False, "required": ["type", "vars", "value"], "properties": {
                "type": {"const": "sum_eq"}, "vars": {"type": "array", "minItems": 1, "items": AD_SEMA},
                "value": {"type": "integer", "minimum": -1000000000, "maximum": 1000000000}}},
        ]}},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["solution"],
    "description": "Sözlük sırasında ilk çözüm (her değişkene bir değer) ya da çözüm yoksa null.",
    "properties": {
        "solution": {"oneOf": [{"type": "null"},
                               {"type": "object", "minProperties": 1, "maxProperties": 30, "propertyNames": AD_SEMA,
                                "additionalProperties": DEGER}]},
    },
}
BOLUMLER = ["binary-relations", "global-constraints", "mixed-constraints", "no-solution"]
SINIRLAR = ["constraint-count", "domain-size", "domain-value-range", "list-arity", "sum-value-range",
            "variable-count"]
UCLAR = ["backtracking", "domain-unsorted", "eq-var-var", "int-operand", "name-code-point-order", "negative-values",
         "strict-vs-nonstrict"]
KAPSAM = {
    "binary-relations": "Yalnız ikili kısıtlar (`eq`, `neq`, `lt`, `le`; değişkenle ve tam sayıyla).",
    "global-constraints": "`all_different` ve `sum_eq` birlikte, sırasız tanım kümeleriyle.",
    "mixed-constraints": "Sözleşme örneği: `all_different`, `lt`, `sum_eq` bir arada.",
    "no-solution": "Çözümsüz: `neq a 1` tek değerli (sözleşme), 4 değişken 3 değer `all_different`, `lt` döngüsü; "
                   "`solution` null.",
    "constraint-count": "Kısıt listesi boş (her değişken en küçük değerini alır) ve 200 kısıt geçerli; 201 kısıt "
                        "INVALID_INPUT.",
    "domain-size": "1 ve 100 değerli tanım kümesi geçerli; boş ve 101 değerli küme INVALID_INPUT.",
    "domain-value-range": "−1.000.000 ve 1.000.000 geçerli; ±1.000.001 INVALID_INPUT.",
    "list-arity": "`all_different` 2 adla, `sum_eq` 1 adla geçerli; `all_different` 1 adla (sözleşme) ve aynı adın "
                  "iki kez yazılmasıyla, `sum_eq` boş listeyle INVALID_INPUT.",
    "sum-value-range": "`value` ±10⁹ geçerli (ulaşılamaz: null); ±(10⁹ + 1) INVALID_INPUT.",
    "variable-count": "1 ve 30 değişken geçerli; 0 ve 31 değişken INVALID_INPUT.",
    "backtracking": "İlk değişkenin küçük değerleri ancak sonraki değişkenlerde çıkmaza girer; arama geri döner.",
    "domain-unsorted": "Tanım kümesi girdide büyükten küçüğe ya da karışık: arama küçükten büyüğe.",
    "eq-var-var": "`eq` iki değişkenle: iki tanım kümesinin ortak en küçük değeri.",
    "int-operand": "`b` tam sayı: `eq q 4`, `lt s -4`, `neq t -1`; tanım kümesinde olmayan `eq` değeri null.",
    "name-code-point-order": "Değişkenler kod noktası sırasıyla aranır: `B` < `_` < `a` < `a0` < `b`.",
    "negative-values": "Negatif değerler ve negatif toplam (`sum_eq` −3).",
    "strict-vs-nonstrict": "Eşit değerlerde `le` sağlanır, `lt` sağlanmaz.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "domain-duplicate"
OGRETI = ("Değişkenler adlarının kod noktası sırasıyla dizilir; her biri tanım kümesinin değerlerini küçükten "
          "büyüğe dener. Bütün kısıtları sağlayan ilk tam atama, bu dizilişte sözlük sırasında ilk çözümdür; bir "
          "kısıtın bütün adları atanmışsa o anda denetlenebilir. Hiçbir atama bütün kısıtları sağlamıyorsa sonuç "
          "null'dır.")
KAYNAK = ("Geri izlemeli arama ve sözlük sırası (Russell ve Norvig, AIMA, 6. bölüm). Beklenen çözümler beceri "
          "koşusundan önce elle yazıldı: değişkenler kod noktası sırasıyla, her değer küçükten büyüğe denenerek "
          "daha küçük öneklerin bir kısıtı bozduğu gösterildi, sonra çözüm bütün kısıtlara konarak denetlendi; "
          "çözümsüzlükte güvercin yuvası ilkesi ya da çelişen eşitsizlikler kullanıldı. Aritmetik denetim için "
          "karalamada sözleşme metninden yazılmış ayrı, küçük bir geri izlemeli çözücüyle karşılaştırıldı (beceri "
          "kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Değişken sırası adların kod noktası sırasıdır (`0`–`9` U+0030–U+0039 < `A`–`Z` U+0041–U+005A <
`_` U+005F < `a`–`z` U+0061–U+007A; önek önce gelir). Her değişken tanım kümesini küçükten büyüğe dener.

Notlar (sözleşmeden çıkan okumalar):
- JSON girdisi kanonik (JCS) baytlarla yazıldığında nesne anahtarları zaten kod noktası sırasında olabilir; ad
  sırası vektörü yine de görünüş sırasıyla değil kod noktasıyla aramayı ister.
- 200 kısıtlık vektörde kısıtlar birbirinden farklıdır (yinelenen kısıtın geçerliliği sınanmadı).

## mixed-constraints
Sözleşme örneği: x [3,1,2] → 1, 2, 3; sıra x, y, z. x = 1: y = 1 `all_different` bozar; y = 2 (1 < 2); z = 1 ve 2
`all_different` bozar; z = 3: x + z = 4 → {x: 1, y: 2, z: 3}.

## no-solution
Sözleşme: a [1], `neq a 1` → tek değer bozar → null.
w, x, y, z [1,2,3], `all_different` [w,x,y,z]: dört farklı değer üç değerden seçilemez (güvercin yuvası) → null.
a, b [1,2], `lt a b` ve `lt b a`: a < b < a olamaz → null.

## binary-relations
p, q, r [1..5]; `neq p 1`, `lt p q`, `le r q`, `neq r p`, `eq q 4`. p = 1 `neq` bozar; p = 2. q = 1, 2 `lt` bozar;
q = 3 `eq` bozar; q = 4. r = 1: 1 ≤ 4, 1 ≠ 2 → {p: 2, q: 4, r: 1}.

## global-constraints
A–E [5,4,3,2,1] (sıralı 1–5); `all_different` [A,B,C,D,E], `sum_eq` [A,B] 9, `lt D C`. A + B = 9 için {4, 5};
A = 1, 2, 3'te B 8, 7, 6 olmalı, kümede yok. A = 4: B = 1..3 toplamı bozar, 4 farklılığı bozar, B = 5. C = 1: D < 1
yok. C = 2: D = 1. E = 1, 2 farklılığı bozar, E = 3 → {A: 4, B: 5, C: 2, D: 1, E: 3}.

## constraint-count
Kısıt yok: m [7,-2,5], k [3] → k = 3, m = -2 → {k: 3, m: -2}. x [0] → {x: 0} (1 değişken, 1 değer).
200 kısıt: a, b [1,2,3]; `neq a k` k = 100..297 (198 kısıt, kümede olmayan değerler, etkisiz), `neq a 1`, `lt a b`.
a = 1 bozar, a = 2; b = 1, 2 `lt` bozar, b = 3 → {a: 2, b: 3}. 201 kısıt (k = 100..298) → INVALID_INPUT.

## variable-count
30 değişken v0…v29; v0–v28 [1000000], v29 [1000000, -1000000]; `sum_eq` 30 ad, value 28000000. v0–v28 toplamı
29 · 10⁶ = 29000000 → v29 = 28000000 − 29000000 = −1000000 (sıralı kümenin ilk değeri) → v29 = -1000000, ötekiler
1000000. 31 değişken ve boş `variables` → INVALID_INPUT.

## domain-size
x [100, 99, …, 1] (100 değer), `sum_eq` [x] 73 → x = 73. 101 değer ve boş küme → INVALID_INPUT.

## domain-value-range
lo [-1000000], hi [1000000], `lt lo hi`: −10⁶ < 10⁶ → {hi: 1000000, lo: -1000000}. 1000001 ve -1000001 →
INVALID_INPUT.

## sum-value-range
x [1000000], `sum_eq` [x] 1000000000 → 10⁶ ≠ 10⁹ → null. x [-1000000], `sum_eq` [x] -1000000000 → null.
1000000001 ve -1000000001 → INVALID_INPUT.

## list-arity
a, b [1,2], `all_different` [b, a] (2 ad): a = 1, b = 1 bozar, b = 2 → {a: 1, b: 2}. `sum_eq` tek adla
`domain-size` içinde. `all_different` [x] (sözleşme), [a, a]; `sum_eq` [] → INVALID_INPUT.

## name-code-point-order
b, a, B, _, a0 [1..5], `all_different` beşi: sıra B, _, a, a0, b → B = 1, _ = 2, a = 3, a0 = 4, b = 5.
(Büyük-küçük harf duyarsız sıralama _, a, a0, b, B verirdi: _ = 1, …, B = 5.)

## strict-vs-nonstrict
x [5], y [5], `le x y`: 5 ≤ 5 → {x: 5, y: 5}. Aynısı `lt x y`: 5 < 5 değil → null.

## negative-values
s [0,-3,-4,-5] (sıralı -5, -4, -3, 0), t [2,-1,0,1] (sıralı -1, 0, 1, 2); `lt s -4`, `neq t -1`, `le s t`.
s = -5 (−5 < −4). t = -1 `neq` bozar; t = 0: −5 ≤ 0 → {s: -5, t: 0}.
u, w [-2..2], `sum_eq` [u, w] -3: u = -2, w = -2 → −4; w = -1 → −3 → {u: -2, w: -1}.

## eq-var-var
m [1,3,5,7], n [2,3,4,7], `eq m n`: m = 1 için n'de 1 yok; m = 3, n = 2 bozar, n = 3 → {m: 3, n: 3}.

## int-operand
x [1,2], `eq x 3` → 3 kümede yok → null. (`eq q 4`, `lt s -4`, `neq t -1` yukarıda.)

## backtracking
a, b, c, d [1,2,3,4]; `all_different` dördü, `sum_eq` [c, d] 3, `lt a b`. c + d = 3 için {c, d} = {1, 2}; a = 1 ya
da 2 iken bu değerlerden biri alınmış olur → çıkmaz. a = 3: b = 1, 2, 3 `lt` ya da farklılığı bozar, b = 4; c = 1,
d = 2 → {a: 3, b: 4, c: 1, d: 2}.
'''


def basari(kimlik, case, covers, oracle, degiskenler, kisitlar, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"variables": degiskenler, "constraints": kisitlar}, "expected": {"solution": sonuc}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def K(tur, a, b):
    return {"type": tur, "a": a, "b": b}


def FARKLI(*adlar):
    return {"type": "all_different", "vars": list(adlar)}


def TOPLAM(adlar, deger):
    return {"type": "sum_eq", "vars": list(adlar), "value": deger}


BIR_BES = [1, 2, 3, 4, 5]
OTUZ = {f"v{i}": [1000000] for i in range(29)}
OTUZ["v29"] = [1000000, -1000000]
OTUZ_COZUM = {f"v{i}": 1000000 for i in range(29)}
OTUZ_COZUM["v29"] = -1000000
OTUZ_BIR = {f"v{i}": [1] for i in range(31)}
YUZ = list(range(100, 0, -1))
IKI_YUZ = [K("neq", "a", k) for k in range(100, 298)] + [K("neq", "a", 1), K("lt", "a", "b")]
IKI_YUZ_BIR = [K("neq", "a", k) for k in range(100, 299)] + [K("neq", "a", 1), K("lt", "a", "b")]
assert len(OTUZ) == 30 and len(YUZ) == 100 and len(IKI_YUZ) == 200 and len(IKI_YUZ_BIR) == 201
X = {"x": [1, 2]}

VEKTORLER = [
    basari("ornek", "typical", ["mixed-constraints"], "mixed-constraints",
           {"x": [3, 1, 2], "y": [1, 2, 3], "z": [1, 2, 3]},
           [FARKLI("x", "y", "z"), K("lt", "x", "y"), TOPLAM(["x", "z"], 4)], {"x": 1, "y": 2, "z": 3}),
    basari("ornek-null", "typical", ["int-operand", "no-solution"], "no-solution", {"a": [1]}, [K("neq", "a", 1)],
           None),
    basari("binary-relations", "typical", ["binary-relations", "int-operand"], "binary-relations",
           {"p": BIR_BES, "q": BIR_BES, "r": BIR_BES},
           [K("neq", "p", 1), K("lt", "p", "q"), K("le", "r", "q"), K("neq", "r", "p"), K("eq", "q", 4)],
           {"p": 2, "q": 4, "r": 1}),
    basari("global-constraints", "typical", ["domain-unsorted", "global-constraints"], "global-constraints",
           {n: [5, 4, 3, 2, 1] for n in "ABCDE"},
           [FARKLI("A", "B", "C", "D", "E"), TOPLAM(["A", "B"], 9), K("lt", "D", "C")],
           {"A": 4, "B": 5, "C": 2, "D": 1, "E": 3}),
    basari("pigeonhole", "typical", ["no-solution"], "no-solution", {n: [1, 2, 3] for n in "wxyz"},
           [FARKLI("w", "x", "y", "z")], None),
    basari("lt-cycle", "typical", ["no-solution"], "no-solution", {"a": [1, 2], "b": [1, 2]},
           [K("lt", "a", "b"), K("lt", "b", "a")], None),
    # sınırlar
    basari("no-constraints", "boundary", ["constraint-count", "domain-unsorted"], "constraint-count",
           {"m": [7, -2, 5], "k": [3]}, [], {"k": 3, "m": -2}),
    basari("single-variable-single-value", "boundary", ["constraint-count", "domain-size", "variable-count"],
           "constraint-count", {"x": [0]}, [], {"x": 0}),
    basari("constraints-200", "boundary", ["constraint-count", "int-operand"], "constraint-count",
           {"a": [1, 2, 3], "b": [1, 2, 3]}, IKI_YUZ, {"a": 2, "b": 3}),
    basari("variables-30", "boundary", ["domain-value-range", "list-arity", "variable-count"], "variable-count",
           OTUZ, [TOPLAM(list(OTUZ), 28000000)], OTUZ_COZUM),
    basari("domain-100", "boundary", ["domain-size", "domain-unsorted", "list-arity"], "domain-size", {"x": YUZ},
           [TOPLAM(["x"], 73)], {"x": 73}),
    basari("domain-value-extremes", "boundary", ["domain-value-range", "negative-values"], "domain-value-range",
           {"lo": [-1000000], "hi": [1000000]}, [K("lt", "lo", "hi")], {"hi": 1000000, "lo": -1000000}),
    basari("sum-value-max", "boundary", ["no-solution", "sum-value-range"], "sum-value-range", {"x": [1000000]},
           [TOPLAM(["x"], 1000000000)], None),
    basari("sum-value-min", "boundary", ["no-solution", "sum-value-range"], "sum-value-range", {"x": [-1000000]},
           [TOPLAM(["x"], -1000000000)], None),
    basari("all-different-two", "boundary", ["list-arity"], "list-arity", {"a": [1, 2], "b": [1, 2]},
           [FARKLI("b", "a")], {"a": 1, "b": 2}),
    # uçlar
    basari("name-code-point-order", "edge", ["name-code-point-order"], "name-code-point-order",
           {"b": BIR_BES, "a": BIR_BES, "B": BIR_BES, "_": BIR_BES, "a0": BIR_BES}, [FARKLI("b", "a", "B", "_", "a0")],
           {"B": 1, "_": 2, "a": 3, "a0": 4, "b": 5}),
    basari("le-equal", "edge", ["strict-vs-nonstrict"], "strict-vs-nonstrict", {"x": [5], "y": [5]},
           [K("le", "x", "y")], {"x": 5, "y": 5}),
    basari("lt-equal", "edge", ["no-solution", "strict-vs-nonstrict"], "strict-vs-nonstrict", {"x": [5], "y": [5]},
           [K("lt", "x", "y")], None),
    basari("negative-int-operands", "edge", ["domain-unsorted", "int-operand", "negative-values"],
           "negative-values", {"s": [0, -3, -4, -5], "t": [2, -1, 0, 1]},
           [K("lt", "s", -4), K("neq", "t", -1), K("le", "s", "t")], {"s": -5, "t": 0}),
    basari("negative-sum", "edge", ["negative-values"], "negative-values", {"u": [-2, -1, 0, 1, 2],
                                                                            "w": [-2, -1, 0, 1, 2]},
           [TOPLAM(["u", "w"], -3)], {"u": -2, "w": -1}),
    basari("eq-var-var", "edge", ["eq-var-var"], "eq-var-var", {"m": [1, 3, 5, 7], "n": [2, 3, 4, 7]},
           [K("eq", "m", "n")], {"m": 3, "n": 3}),
    basari("eq-int-outside-domain", "edge", ["int-operand", "no-solution"], "int-operand", X, [K("eq", "x", 3)],
           None),
    basari("backtracking", "edge", ["backtracking"], "backtracking", {n: [1, 2, 3, 4] for n in "abcd"},
           [FARKLI("a", "b", "c", "d"), TOPLAM(["c", "d"], 3), K("lt", "a", "b")], {"a": 3, "b": 4, "c": 1, "d": 2}),
    # sözleşmedeki geçersizler
    gecersiz("domain-duplicate", {"variables": {"x": [1, 1]}, "constraints": []}),
    gecersiz("unknown-name", {"variables": X, "constraints": [K("lt", "x", "y")]}),
    gecersiz("type-gt", {"variables": {"x": [1, 2], "y": [1, 2]}, "constraints": [K("gt", "x", "y")]}),
    gecersiz("all-different-single", {"variables": X, "constraints": [FARKLI("x")]}, ["list-arity"]),
    # sınır dışı
    gecersiz("variables-31", {"variables": OTUZ_BIR, "constraints": []}, ["variable-count"]),
    gecersiz("variables-empty", {"variables": {}, "constraints": []}, ["variable-count"]),
    gecersiz("domain-empty", {"variables": {"x": []}, "constraints": []}, ["domain-size"]),
    gecersiz("domain-101", {"variables": {"x": list(range(101))}, "constraints": []}, ["domain-size"]),
    gecersiz("domain-value-above", {"variables": {"x": [1000001]}, "constraints": []}, ["domain-value-range"]),
    gecersiz("domain-value-below", {"variables": {"x": [-1000001]}, "constraints": []}, ["domain-value-range"]),
    gecersiz("constraints-201", {"variables": {"a": [1, 2, 3], "b": [1, 2, 3]}, "constraints": IKI_YUZ_BIR},
             ["constraint-count"]),
    gecersiz("sum-value-above", {"variables": X, "constraints": [TOPLAM(["x"], 1000000001)]}, ["sum-value-range"]),
    gecersiz("sum-value-below", {"variables": X, "constraints": [TOPLAM(["x"], -1000000001)]}, ["sum-value-range"]),
    gecersiz("all-different-same-name", {"variables": X, "constraints": [FARKLI("x", "x")]}, ["list-arity"]),
    gecersiz("sum-empty-vars", {"variables": X, "constraints": [TOPLAM([], 0)]}, ["list-arity"]),
    # alanlar arası: bilinmeyen ad
    gecersiz("unknown-a", {"variables": X, "constraints": [K("eq", "y", 1)]}),
    gecersiz("unknown-in-all-different", {"variables": X, "constraints": [FARKLI("x", "y")]}),
    gecersiz("unknown-in-sum", {"variables": X, "constraints": [TOPLAM(["x", "y"], 3)]}),
    gecersiz("unknown-case", {"variables": X, "constraints": [K("eq", "X", 1)]}),
    # ad biçimi
    gecersiz("name-digit-start", {"variables": {"1x": [1]}, "constraints": []}),
    gecersiz("name-hyphen", {"variables": {"x-y": [1]}, "constraints": []}),
    gecersiz("name-non-ascii", {"variables": {"ç": [1]}, "constraints": []}),
    gecersiz("name-empty", {"variables": {"": [1]}, "constraints": []}),
    # tür ve alan
    gecersiz("domain-fraction", {"variables": {"x": [1.5]}, "constraints": []}),
    gecersiz("domain-string", {"variables": {"x": ["1"]}, "constraints": []}),
    gecersiz("domain-bool", {"variables": {"x": [True]}, "constraints": []}),
    gecersiz("domain-not-array", {"variables": {"x": 1}, "constraints": []}),
    gecersiz("b-bool", {"variables": X, "constraints": [K("eq", "x", True)]}),
    gecersiz("b-fraction", {"variables": X, "constraints": [K("eq", "x", 1.5)]}),
    gecersiz("b-null", {"variables": X, "constraints": [K("eq", "x", None)]}),
    gecersiz("a-integer", {"variables": X, "constraints": [K("eq", 1, "x")]}),
    gecersiz("constraint-extra-field", {"variables": X, "constraints": [{"type": "eq", "a": "x", "b": 1, "c": 2}]}),
    gecersiz("constraint-missing-b", {"variables": X, "constraints": [{"type": "eq", "a": "x"}]}),
    gecersiz("constraint-missing-type", {"variables": X, "constraints": [{"a": "x", "b": 1}]}),
    gecersiz("binary-with-vars", {"variables": X, "constraints": [{"type": "neq", "vars": ["x"]}]}),
    gecersiz("all-different-with-a-b", {"variables": {"x": [1], "y": [2]},
                                        "constraints": [{"type": "all_different", "a": "x", "b": "y"}]}),
    gecersiz("sum-missing-value", {"variables": X, "constraints": [{"type": "sum_eq", "vars": ["x"]}]}),
    gecersiz("sum-value-fraction", {"variables": X, "constraints": [TOPLAM(["x"], 1.5)]}),
    gecersiz("constraint-string", {"variables": X, "constraints": ["x < 2"]}),
    gecersiz("variables-missing", {"constraints": []}),
    gecersiz("constraints-missing", {"variables": X}),
    gecersiz("extra-field", {"variables": X, "constraints": [], "order": "asc"}),
    gecersiz("variables-array", {"variables": [["x", [1]]], "constraints": []}),
    gecersiz("constraints-object", {"variables": X, "constraints": {"0": K("eq", "x", 1)}}),
]
