AD = "cnf-sat-check"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Decide whether a propositional formula in conjunctive normal form, given as DIMACS-style integer "
            "clauses over up to 64 variables, is satisfiable and return its lexicographically smallest model with "
            "false before true.")
GOVDE = (
    "Konjonktif normal biçimdeki (CNF) bir önermenin sağlanabilir olup olmadığını bulur, sağlanabilirse sözlük "
    "sırasında en küçük modeli verir. Kaynak: DIMACS CNF gösterimi, Davis–Putnam–Logemann–Loveland (DPLL) "
    "araması; özgün uygulama.\n\n"
    "Girdi: `variables` (1–64 tam sayı; değişkenler 1..n) ve `clauses` (en çok 2000 cümle); ikisi zorunlu, başka "
    "alan yok.\n\n"
    "- Her cümle en çok 64 tam sayıdır; her sabit sıfırdan farklı ve mutlak değeri ≤ n (`3` = x3 doğru, `-3` = x3 "
    "yanlış). Boş cümle olabilir (sağlanamaz). Aynı sabit bir cümlede yinelenebilir. Cümle listesi boş olabilir "
    "(sağlanabilir).\n"
    "- Model sırası: atamalar (x1, x2, …, xn) dizileri olarak, yanlış < doğru olmak üzere sözlük sırasıyla "
    "karşılaştırılır; sonuç bütün cümleleri sağlayan en küçük atamadır (hiç kısıt yoksa hepsi yanlış).\n"
    "- Sonuç `{\"satisfiable\": mantıksal, \"model\": [sabit, ...] ya da null}`; model n öğelidir, i'inci öğe xi "
    "doğruysa `i`, yanlışsa `-i`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
SABIT = {"type": "integer", "minimum": -64, "maximum": 64, "not": {"const": 0}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["variables", "clauses"],
    "description": "Değişken sayısı (1–64) ve en çok 2000 cümle; cümle en çok 64 sıfırdan farklı sabit, |sabit| ≤ n.",
    "properties": {
        "variables": {"type": "integer", "minimum": 1, "maximum": 64},
        "clauses": {"type": "array", "maxItems": 2000, "items": {"type": "array", "maxItems": 64, "items": SABIT}},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["satisfiable", "model"],
    "description": "Sağlanabilirlik ve sözlük sırasında en küçük model (sağlanamazsa null).",
    "properties": {
        "satisfiable": {"type": "boolean"},
        "model": {"oneOf": [{"type": "null"},
                            {"type": "array", "minItems": 1, "maxItems": 64, "items": SABIT}]},
    },
}
BOLUMLER = ["satisfiable", "unsatisfiable"]
SINIRLAR = ["clause-count", "clause-length", "literal-range", "variables-range"]
UCLAR = ["backtrack-first-variable", "duplicate-literal", "empty-clause", "lex-min-model", "tautological-clause",
         "unit-clauses", "unsat-needs-search", "unused-variables"]
KAPSAM = {
    "satisfiable": "Sağlanabilir CNF: sözleşme örneği ve dört cümlelik örnek; model n öğeli.",
    "unsatisfiable": "Sağlanamaz CNF: `[[1],[-1]]` ve iki değişkenin dört atamasını da dışlayan dört cümle; model "
                     "null.",
    "clause-count": "Cümle listesi boş (hepsi yanlış) ve 2000 cümle geçerli; 2001 cümle INVALID_INPUT.",
    "clause-length": "64 sabitli cümle geçerli; 65 sabitli cümle INVALID_INPUT. Boş cümle `empty-clause` içinde.",
    "literal-range": "Mutlak değeri n olan sabit (`n`, `-n`) geçerli; `0`, `n + 1`, `-(n + 1)` INVALID_INPUT.",
    "variables-range": "`variables` 1 ve 64 geçerli; 0, 65, negatif INVALID_INPUT.",
    "backtrack-first-variable": "x1 = yanlış ile çözüm yok, x1 = doğru gerekir; en küçük model sonraki değişkenleri "
                                "yanlış bırakır.",
    "duplicate-literal": "Aynı sabit bir cümlede yinelenir (`[2,2,2]`, `[-1,-1]`).",
    "empty-clause": "Boş cümle sağlanamaz: tek başına ve başka cümlelerle.",
    "lex-min-model": "Yanlış < doğru sözlük sırası: `[[1,2,3]]` → x3 doğru; 0–10 değerlerini dışlayan ikili kodda "
                     "11 (1011); 3 güvercin 3 delik.",
    "tautological-clause": "Hem `x` hem `-x` içeren cümle her atamada sağlanır.",
    "unit-clauses": "Tek sabitli cümleler değişkeni zorlar: `[[3]]`, `[[-3,-1],[3]]`.",
    "unsat-needs-search": "Güvercin yuvası: 5 güvercin 4 delik (20 değişken, 45 cümle) sağlanamaz.",
    "unused-variables": "Cümlelerde geçmeyen değişkenler modelde yanlış.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "variables-zero"
OGRETI = ("Atamalar x1'den xn'e, her değişkende önce yanlış sonra doğru denenerek sözlük sırasında taranır; bütün "
          "cümleleri sağlayan ilk atama modeldir. Bir cümle, içindeki sabitlerden en az biri doğruysa sağlanır; boş "
          "cümle hiçbir atamada sağlanmaz, boş cümle listesi her atamada sağlanır. Arama budanabilir ama sonuç yine "
          "sözlük sırasında en küçük modeldir.")
KAYNAK = ("CNF ve DIMACS sabit gösterimi (pozitif = doğru, negatif = değil). Beklenen sonuçlar beceri koşusundan "
          "önce elle yazıldı: her model için önce sözlük sırasında daha küçük öneklerin bir cümleyi bozduğu "
          "gösterildi, sonra model bütün cümlelere konarak denetlendi; sağlanamazlık durumlarında atamalar "
          "tüketildi ya da güvercin yuvası ilkesi kullanıldı. Aritmetik denetim için karalamada sözleşme "
          "metninden yazılmış ayrı, küçük bir geri izlemeli tarayıcıyla karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Atama (x1, …, xn) 0/1 dizisiyle yazıldı (0 yanlış); model gösterimi i ya da -i. Bir önek, atanmış
değişkenleriyle bir cümlenin bütün sabitlerini yanlış yapıyorsa o önekle başlayan hiçbir atama model değildir.

## satisfiable
Sözleşme örneği n = 3, [[1,2],[-1,3],[-2,-3]]: 00x [1,2]'yi bozar; 010: [1,2] x2 ile, [-1,3] -1 ile, [-2,-3] -3 ile
sağlanır → [-1,2,-3].
n = 4, [[1,2],[-2,3],[-3,-4],[-2,4]]: x1 = 0 → [1,2] x2 = 1 ister → [-2,3] x3 = 1, [-2,4] x4 = 1 → [-3,-4] bozulur;
x1 = 0 önekiyle model yok. 1000: [1,2] x1 ile, [-2,3] ve [-2,4] -2 ile, [-3,-4] -3 ile → [1,-2,-3,-4].

## unsatisfiable
Sözleşme: n = 1, [[1],[-1]] → x1 hem doğru hem yanlış olamaz → false, null.
n = 2, [[1,2],[1,-2],[-1,2],[-1,-2]]: 00 ilkini, 01 ikincisini, 10 üçüncüsünü, 11 dördüncüsünü bozar → false, null.

## clause-count
n = 3, cümle yok → 000 → [-1,-2,-3]. n = 1, cümle yok → [-1]. n = 64, cümle yok → [-1, …, -64].
2000 ayrı cümle: n = 64; a < b çiftleri (a, b) sözlük sırasıyla dizilir (2016 çift), ilk 1999'u [-a,b] (xa → xb)
ve [1]. x1 = 1 zorunlu; ilk 63 çift [-1,b] (b = 2..64) olduğundan x2…x64 = 1 zorunlu; öteki [-a,b] cümleleri b ile
sağlanır → [1, 2, …, 64]. 2001 cümle (ilk 2000 çift ve [1]) → INVALID_INPUT.

## clause-length
n = 64, tek cümle [64, 63, …, 1] (64 sabit): yalnız hepsi 0 atama bozar; sözlük sırasında en küçük diğer atama
0…01 → [-1, …, -63, 64]. 65 sabitli cümle ([1..64] ve 1) → INVALID_INPUT.

## literal-range
n = 3, [[-3,-1],[3]]: 000, 010 [3]'ü bozar; 001: [-3,-1] -1 ile sağlanır → [-1,-2,3] (3 ve -3 = ±n).
n = 1, [[1]] → [1]. n = 64 [64, …, 1] cümlesi `clause-length` içinde. 0, 4 ve -4 (n = 3) → INVALID_INPUT.

## unit-clauses
n = 3, [[3]] → 000 bozar, 001 → [-1,-2,3].

## backtrack-first-variable
Yukarıdaki n = 4 örneği (`satisfiable`): x1 = 0 öneki çelişki, model [1,-2,-3,-4].
n = 2, [[1],[-1,-2]] → x1 = 1, x2 = 0 → [1,-2].

## duplicate-literal
n = 2, [[2,2,2],[-1,-1]] → x1 = 0 ([-1,-1]), 00 [2,2,2]'yi bozar, 01 → [-1,2].

## empty-clause
n = 1, [[]] → boş cümle hiçbir atamada sağlanmaz → false, null. n = 2, [[1],[]] → false, null.

## tautological-clause
n = 2, [[1,-1],[2,-2,1]] → her iki cümle her atamada sağlanır → 00 → [-1,-2].

## unused-variables
n = 5, [[-3],[4]] → x1, x2 0; x3 0; x4 1; x5 0 → [-1,-2,-3,4,-5].

## lex-min-model
n = 3, [[1,2,3]] → 000 bozar, 001 → [-1,-2,3] (önce doğru deneyen arama [1,…] verirdi).
İkili kod (x1 en anlamlı bit, n = 4): v değerini dışlayan cümle, v'de 1 olan bitler için -i, 0 olanlar için i.
Dışlanan 0–10: v0 [1,2,3,4], v1 [1,2,3,-4], v2 [1,2,-3,4], v3 [1,2,-3,-4], v4 [1,-2,3,4], v5 [1,-2,3,-4],
v6 [1,-2,-3,4], v7 [1,-2,-3,-4], v8 [-1,2,3,4], v9 [-1,2,3,-4], v10 [-1,2,-3,4]; girdide sıra v7, v2, v10, v0, v5,
v9, v3, v8, v1, v6, v4. Sözlük sırası ikili sayı sırasıdır; dışlanmayan ilk değer 11 = 1011 → [1,-2,3,4].
3 güvercin 3 delik: p(i,j) = 3(i − 1) + j; her güvercin bir delikte [1,2,3], [4,5,6], [7,8,9]; her delikte en çok bir
güvercin: j = 1: [-1,-4], [-1,-7], [-4,-7]; j = 2: [-2,-5], [-2,-8], [-5,-8]; j = 3: [-3,-6], [-3,-9], [-6,-9].
x1 = x2 = 0 → x3 = 1. x4 = 0 olabilir; x5 = 0 → x6 = 1, [-3,-6] bozulur → x5 = 1; x6 = 0. x7 = 0 → x8 ([-5,-8]) ve
x9 ([-3,-9]) 0 olmalı, [7,8,9] bozulur → x7 = 1; x8 = x9 = 0 → [-1,-2,3,-4,5,-6,7,-8,-9].

## unsat-needs-search
5 güvercin 4 delik: p(i,j) = 4(i − 1) + j (i 1–5, j 1–4, 20 değişken); 5 cümle [p(i,1),…,p(i,4)] ve her delik için
10 çift [-p(i,j), -p(k,j)] (i < k) → 45 cümle. Her güvercin en az bir delikte, her delikte en çok bir güvercin:
5 güvercin 4 deliğe sığmaz (güvercin yuvası ilkesi) → false, null.
'''


def model(*dogru, n):
    return {"satisfiable": True, "model": [i if i in dogru else -i for i in range(1, n + 1)]}


YOK = {"satisfiable": False, "model": None}


def basari(kimlik, case, covers, oracle, n, cumleler, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"variables": n, "clauses": cumleler}, "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def dislama(v):
    return [-(i + 1) if (v >> (3 - i)) & 1 else i + 1 for i in range(4)]


IKILI = [dislama(v) for v in (7, 2, 10, 0, 5, 9, 3, 8, 1, 6, 4)]
assert IKILI[0] == [1, -2, -3, -4] and IKILI[2] == [-1, 2, -3, 4]


def guvercin(g, d):
    p = lambda i, j: d * (i - 1) + j  # noqa: E731
    cumleler = [[p(i, j) for j in range(1, d + 1)] for i in range(1, g + 1)]
    for j in range(1, d + 1):
        for i in range(1, g + 1):
            for k in range(i + 1, g + 1):
                cumleler.append([-p(i, j), -p(k, j)])
    return cumleler


G33 = guvercin(3, 3)
G54 = guvercin(5, 4)
assert len(G33) == 12 and len(G54) == 45
CIFTLER = [[-a, b] for a in range(1, 65) for b in range(a + 1, 65)]
KUME_2000 = CIFTLER[:1999] + [[1]]
KUME_2001 = CIFTLER[:2000] + [[1]]
assert len(CIFTLER) == 2016 and len(KUME_2000) == 2000 and len(KUME_2001) == 2001
TERS_64 = list(range(64, 0, -1))

VEKTORLER = [
    basari("ornek", "typical", ["satisfiable"], "satisfiable", 3, [[1, 2], [-1, 3], [-2, -3]], model(2, n=3)),
    basari("sat-backtrack", "typical", ["backtrack-first-variable", "satisfiable"], "satisfiable", 4,
           [[1, 2], [-2, 3], [-3, -4], [-2, 4]], model(1, n=4)),
    basari("ornek-unsat", "typical", ["unit-clauses", "unsatisfiable"], "unsatisfiable", 1, [[1], [-1]], YOK),
    basari("unsat-all-four", "typical", ["unsatisfiable"], "unsatisfiable", 2, [[1, 2], [1, -2], [-1, 2], [-1, -2]],
           YOK),
    # sınırlar
    basari("no-clauses", "boundary", ["clause-count"], "clause-count", 3, [], model(n=3)),
    basari("variables-1-empty", "boundary", ["clause-count", "variables-range"], "clause-count", 1, [], model(n=1)),
    basari("variables-1-unit", "boundary", ["literal-range", "unit-clauses", "variables-range"], "literal-range", 1,
           [[1]], model(1, n=1)),
    basari("variables-64-empty", "boundary", ["clause-count", "variables-range"], "clause-count", 64, [],
           model(n=64)),
    basari("clause-64-literals", "boundary", ["clause-length", "literal-range", "variables-range"], "clause-length",
           64, [TERS_64], model(64, n=64)),
    basari("clauses-2000", "boundary", ["clause-count", "unit-clauses"], "clause-count", 64, KUME_2000,
           model(*range(1, 65), n=64)),
    basari("literal-plus-minus-n", "boundary", ["literal-range", "unit-clauses"], "literal-range", 3,
           [[-3, -1], [3]], model(3, n=3)),
    # uçlar
    basari("unit-forces-last", "edge", ["unit-clauses"], "unit-clauses", 3, [[3]], model(3, n=3)),
    basari("backtrack-x1-true", "edge", ["backtrack-first-variable", "unit-clauses"], "backtrack-first-variable", 2,
           [[1], [-1, -2]], model(1, n=2)),
    basari("duplicate-literal", "edge", ["duplicate-literal"], "duplicate-literal", 2, [[2, 2, 2], [-1, -1]],
           model(2, n=2)),
    basari("empty-clause-alone", "edge", ["empty-clause"], "empty-clause", 1, [[]], YOK),
    basari("empty-clause-with-unit", "edge", ["empty-clause"], "empty-clause", 2, [[1], []], YOK),
    basari("tautological-clause", "edge", ["tautological-clause"], "tautological-clause", 2, [[1, -1], [2, -2, 1]],
           model(n=2)),
    basari("unused-variables", "edge", ["unused-variables"], "unused-variables", 5, [[-3], [4]], model(4, n=5)),
    basari("lex-min-single-clause", "edge", ["lex-min-model"], "lex-min-model", 3, [[1, 2, 3]], model(3, n=3)),
    basari("lex-min-binary", "edge", ["lex-min-model"], "lex-min-model", 4, IKILI, model(1, 3, 4, n=4)),
    basari("lex-min-pigeon-3-3", "edge", ["lex-min-model"], "lex-min-model", 9, G33, model(3, 5, 7, n=9)),
    basari("pigeonhole-5-4", "edge", ["unsat-needs-search"], "unsat-needs-search", 20, G54, YOK),
    # sözleşmedeki geçersizler
    gecersiz("variables-zero", {"variables": 0, "clauses": []}, ["variables-range"]),
    gecersiz("variables-65", {"variables": 65, "clauses": []}, ["variables-range"]),
    gecersiz("literal-zero", {"variables": 3, "clauses": [[1, 0]]}, ["literal-range"]),
    gecersiz("literal-above-n", {"variables": 3, "clauses": [[1], [4]]}, ["literal-range"]),
    # sınır dışı ve alanlar arası
    gecersiz("literal-below-minus-n", {"variables": 3, "clauses": [[-4, 2]]}, ["literal-range"]),
    gecersiz("variables-negative", {"variables": -1, "clauses": []}, ["variables-range"]),
    gecersiz("clauses-2001", {"variables": 64, "clauses": KUME_2001}, ["clause-count"]),
    gecersiz("clause-65-literals", {"variables": 64, "clauses": [list(range(1, 65)) + [1]]}, ["clause-length"]),
    # şema
    gecersiz("variables-missing", {"clauses": [[1]]}),
    gecersiz("clauses-missing", {"variables": 1}),
    gecersiz("extra-field", {"variables": 1, "clauses": [], "format": "dimacs"}),
    gecersiz("variables-string", {"variables": "3", "clauses": []}),
    gecersiz("variables-fraction", {"variables": 1.5, "clauses": []}),
    gecersiz("variables-bool", {"variables": True, "clauses": []}),
    gecersiz("variables-null", {"variables": None, "clauses": []}),
    gecersiz("clauses-object", {"variables": 2, "clauses": {"1": [1]}}),
    gecersiz("clauses-null", {"variables": 2, "clauses": None}),
    gecersiz("clause-flat", {"variables": 2, "clauses": [1, 2]}),
    gecersiz("clause-nested", {"variables": 2, "clauses": [[[1]]]}),
    gecersiz("literal-string", {"variables": 2, "clauses": [["1"]]}),
    gecersiz("literal-fraction", {"variables": 2, "clauses": [[1.5]]}),
    gecersiz("literal-bool", {"variables": 2, "clauses": [[True]]}),
    gecersiz("literal-null", {"variables": 2, "clauses": [[None]]}),
]
