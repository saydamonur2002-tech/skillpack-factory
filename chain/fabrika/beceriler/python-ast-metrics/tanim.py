"""KUDÜS: python-ast-metrics 0.1.0 test tanımı.

Beklenenler beceri koşusundan önce, Python 3.12 dil başvurusu (dilbilgisi), `ast` belgesindeki düğüm türleri ve
`tokenize` belgesindeki belirteç türlerinden elle, satır satır ve düğüm düğüm sayılarak yazıldı. Karalamada ayrıca
Python 3.12.3 `ast`/`tokenize` ile karşılaştırıldı; bu aynı kitaplık olduğundan bağımsız kanıt sayılmaz, yalnız
sayım hatası denetimidir. Geçersiz vektörlerin hepsi `sozlesme` oracle'ıdır.
"""

AD = "python-ast-metrics"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Measure Python 3.12 source without running it: lines, code and comment lines from tokenize, counts of "
            "functions, classes and imports, McCabe decision points and cyclomatic complexity, and the deepest "
            "nesting of block statements in the AST.")
GOVDE = (
    "Python kaynak kodunun yapısal ölçümlerini çıkarır; kodu çalıştırmaz. Kaynak: Python 3.12 `ast` ve `tokenize` "
    "modülleri (dil başvurusu 3.12); döngüsel karmaşıklık T. J. McCabe (1976) karar noktası sayımı.\n\n"
    "Girdi: `source` (1–50.000 karakter metin); zorunlu, başka alan yok.\n\n"
    "Kaynak `ast.parse(source, mode=\"exec\", feature_version=(3, 12))` ile ayrıştırılır; sözdizimi hatası, NUL "
    "karakteri ya da `tokenize` hatası geçersizdir. Kod hiçbir biçimde çalıştırılmaz veya içe aktarılmaz.\n\n"
    "`lines`: text-stats kuralıyla satır sayısı (LF, CRLF, CR; sondaki satır sonu yeni satır açmaz). `code_lines`: "
    "`tokenize` ile COMMENT, NL, NEWLINE, INDENT, DEDENT, ENCODING ve ENDMARKER dışında bir belirtecin geçtiği ayrı "
    "satır sayısı (çok satırlı belirteç kapsadığı her satırı sayar). `comment_lines`: en az bir COMMENT belirteci "
    "içeren satır sayısı.\n\n"
    "`functions`: FunctionDef ve AsyncFunctionDef düğümü sayısı (iç içe ve sınıf yöntemleri dahil; lambda hariç). "
    "`classes`: ClassDef. `imports`: Import ve ImportFrom düğümü sayısı.\n\n"
    "`decision_points`: If, IfExp, For, AsyncFor, While, ExceptHandler, match_case ve comprehension düğümlerinin "
    "sayısı, comprehension'lardaki her `if` koşulu ile her BoolOp için (değer sayısı − 1) eklenir. "
    "`cyclomatic_complexity` = 1 + `decision_points` (bütün modül için).\n\n"
    "`max_depth`: AST'de gövde içeren deyimlerin (FunctionDef, AsyncFunctionDef, ClassDef, If, For, AsyncFor, While, "
    "With, AsyncWith, Try, TryStar, Match) en derin iç içe geçme sayısı; böyle deyim yoksa 0.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["source"],
    "description": "Ölçülecek Python 3.12 kaynak kodu; çalıştırılmaz.",
    "properties": {"source": {"type": "string", "minLength": 1, "maxLength": 50000}},
}
SAYI = {"type": "integer", "minimum": 0}
ALANLAR = ["lines", "code_lines", "comment_lines", "functions", "classes", "imports", "decision_points",
           "cyclomatic_complexity", "max_depth"]
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ALANLAR,
    "description": "Dokuz negatif olmayan tam sayı; cyclomatic_complexity en az 1.",
    "properties": {**{k: SAYI for k in ALANLAR}, "cyclomatic_complexity": {"type": "integer", "minimum": 1}},
}
BOLUMLER = ["class-methods", "module-mixed", "script-flat"]
SINIRLAR = ["final-line-break", "no-code", "source-length"]
UCLAR = ["boolop-values", "comment-lines", "comprehensions", "continuation-lines", "elif-depth",
         "exception-handlers", "if-elif-chain", "ifexp-lambda", "import-node-count", "loops-else", "match-cases",
         "max-depth", "multiline-string", "nested-definitions", "py312-syntax"]
KAPSAM = {
    "module-mixed": "İçe aktarma, yorum, işlev, If, BoolOp, comprehension ve `if` koşulu (sözleşme örneği).",
    "class-methods": "Sınıf, belge dizgisi, yöntem ve async yöntem, içinde for.",
    "script-flat": "Tanımsız düz betik: iki içe aktarma, IfExp; derinlik 0.",
    "source-length": "1 karakter (`x`) ve 50.000 karakter (10.000 satır `pass`); 50.001 ve boş geçersiz.",
    "no-code": "Yalnız yorum ve boş satır: kod satırı 0, karmaşıklık 1; tek LF.",
    "final-line-break": "Sondaki satır sonları: `x = 1` ve iki boş satır 3 satır; satır sonsuz biten kaynak.",
    "if-elif-chain": "Her elif bir If: karar sayısı; derinlik başka daldan belirlenir.",
    "elif-depth": "AST'de elif önceki If'in orelse'inde: if/elif/elif zinciri derinlik 3.",
    "loops-else": "for-else, while-else (else sayılmaz), async for ve async with.",
    "exception-handlers": "Her except, çıplak except ve except* bir ExceptHandler; try, else, finally sayılmaz; "
                          "except gövdesi düzey açmaz.",
    "match-cases": "Her case (dahil `case _`) bir match_case; koruma (`if`) ve `|` deseni karar değil; case düzey "
                   "açmaz.",
    "comprehensions": "Her `for` bir comprehension, her `if` koşulu ayrıca; liste, sözlük, küme, üreteç, async "
                      "comprehension (AsyncFor değil).",
    "boolop-values": "BoolOp başına değer sayısı − 1; `a and b or c` iç içe iki BoolOp; `not` ve `assert` içinde.",
    "ifexp-lambda": "IfExp lambda içinde ve iç içe; lambda işlev sayılmaz.",
    "multiline-string": "Üç tırnaklı dizgi kapsadığı her satırda kod; içindeki `#` yorum değil.",
    "comment-lines": "Satır içi yorum hem kod hem yorum; girintili ve tek `#` yorum satırı; dizgideki `#` yorum "
                     "değil.",
    "continuation-lines": "Ters bölü ve parantez içi devam satırları kod; parantez içindeki boş satır kod değil.",
    "max-depth": "class → def → with → while → try → if: 6.",
    "import-node-count": "`import a, b, c` bir düğüm; çok satırlı from, göreli from, işlev içi import.",
    "nested-definitions": "İç içe def, class içinde def; lambda sayılmaz; derinlik 4.",
    "py312-syntax": "Python 3.12 sözdizimi: `type` takma adı, tür parametreli def ve class, iç içe aynı tırnaklı "
                    "f-dizgisi.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "syntax-error"
OGRETI = ("Kaynak Python 3.12 dilbilgisiyle ayrıştırılır, çalıştırılmaz. Satır, kod satırı ve yorum satırı "
          "belirteçlerden; işlev, sınıf, içe aktarma ve karar noktaları AST düğümlerinden sayılır. Karmaşıklık "
          "1 + karar noktasıdır. Derinlik, gövdeli deyimlerin AST'deki iç içe geçmesidir; elif bir önceki If'in "
          "içindedir, except ve case düzey açmaz.")
KAYNAK = (
    "Özgün kural (sözleşme): Python 3.12 dil başvurusu (Full Grammar specification), `ast` modülü belgesindeki düğüm "
    "sınıfları (If, IfExp, For, AsyncFor, While, ExceptHandler, match_case, comprehension, BoolOp; elif'in orelse "
    "içinde If olarak durması; except* için TryStar), `tokenize` belgesindeki belirteç türleri; T. J. McCabe, "
    "\"A Complexity Measure\", IEEE TSE SE-2(4), 1976. Doğruluk düzeyi `bagimsiz`: beklenen değerlerin hepsi beceri "
    "koşusundan önce bu yazılı tanımlardan elle, satır satır ve düğüm düğüm sayılarak yazıldı (standart §7.1, kaynağı "
    "gösterilmiş elle hesap). Python `ast`/`tokenize` beklenen üretmekte kullanılmadı; yalnız yazımdan sonra sayım "
    "hatası denetimi için Python 3.12.3 ile karşılaştırıldı ve bu karşılaştırma bağımsız kanıt sayılmaz. Yalnız "
    "CPython ayrıştırıcısının belirlediği, belgede açık olmayan durumlar (CR ve CRLF satır sonlarının tokenize "
    "satırlarına etkisi, çok satırlı f-dizgisi belirteç konumları, `return`/`break` gibi derleyicinin sonradan "
    "reddettiği ama ast.parse'ın kabul ettiği kaynaklar) kapsam kimliği yapılmadı.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle sayıldı. Gösterim: (lines, code_lines, comment_lines, functions, classes, imports, decision_points,
cyclomatic_complexity, max_depth). Kaynaklar satır numarasıyla verilir; `⏎` LF.

## module-mixed
Sözleşme örneği: 1 `import os`, 2 `# not`, 3 `def f(x):`, 4 `if x and x > 1:`, 5 `return [i for i in x if i]`,
6 `return 0` ⏎ → 6 satır; kod 1,3,4,5,6 = 5; yorum 1; işlev 1; import 1; If 1 + BoolOp(2 değer) 1 + comprehension 1 +
`if` 1 = 4; def → if = 2 → (6, 5, 1, 1, 0, 1, 4, 5, 2).

## class-methods
1 `class A:`, 2 `"""Doc."""`, 3 boş, 4 `def m(self):`, 5 `return 1`, 6 boş, 7 `async def n(self):`,
8 `for x in self.y:`, 9 `pass` ⏎ → 9 satır; kod 1,2,4,5,7,8,9 = 7; işlev 2 (def, async def); sınıf 1; For 1;
class → async def → for = 3 → (9, 7, 0, 2, 1, 0, 1, 2, 3).

## script-flat
1 `import sys`, 2 `from os import path, sep`, 3 `x = 1`, 4 `y = x if x else 2`, 5 `print(x, y)` ⏎ →
import 2 düğüm, IfExp 1 → (5, 5, 0, 0, 0, 2, 1, 2, 0).

## source-length
`x` (1 karakter, satır sonu yok) → (1, 1, 0, 0, 0, 0, 0, 1, 0).
`pass⏎` × 10.000 = 50.000 karakter → (10000, 10000, 0, 0, 0, 0, 0, 1, 0).

## no-code
1 `# only`, 2 boş, 3 `   # indented comment` ⏎ → (3, 0, 2, 0, 0, 0, 0, 1, 0).
`⏎` → bir boş satır → (1, 0, 0, 0, 0, 0, 0, 1, 0).

## final-line-break
`x = 1⏎⏎⏎` → satırlar `x = 1`, boş, boş → (3, 1, 0, 0, 0, 0, 0, 1, 0).
`if x:⏎    y` (sonda satır sonu yok) → (2, 2, 0, 0, 0, 0, 1, 2, 1).

## if-elif-chain
1 `if a:`, 2 `pass`, 3 `elif b:`, 4 `pass`, 5 `else:`, 6 `pass`, 7 `def f():`, 8 `for i in r:`, 9 `while i:`,
10 `if i:`, 11 `pass` ⏎ → If 2 (if, elif) + For 1 + While 1 + If 1 = 5; derinlik def → for → while → if = 4 (elif
zinciri AST'de 2, görsel okumada 1; ikisi de 4'ten küçük) → (11, 11, 0, 1, 0, 0, 5, 6, 4).

## elif-depth
1 `if a:`, 2 `pass`, 3 `elif b:`, 4 `pass`, 5 `elif c:`, 6 `pass`, 7 `else:`, 8 `pass` ⏎ → If 3; AST'de
If(a).orelse = [If(b)], If(b).orelse = [If(c)] → derinlik 3 → (8, 8, 0, 0, 0, 0, 3, 4, 3).

## loops-else
1 `for i in r:`, 2 `continue`, 3 `else:`, 4 `pass`, 5 `while x:`, 6 `break`, 7 `else:`, 8 `pass`,
9 `async def g():`, 10 `async for j in k:`, 11 `pass`, 12 `async with m:`, 13 `pass` ⏎ → For, While, AsyncFor = 3;
async def → async for / async with = 2 → (13, 13, 0, 1, 0, 0, 3, 4, 2).

## exception-handlers
1 `try:`, 2 `pass`, 3 `except ValueError:`, 4 `pass`, 5 `except (TypeError, KeyError) as e:`, 6 `if e:`, 7 `pass`,
8 `except:`, 9 `pass`, 10 `else:`, 11 `pass`, 12 `finally:`, 13 `pass`, 14 `try:`, 15 `pass`, 16 `except* OSError:`,
17 `pass`, 18 `except* ValueError:`, 19 `pass` ⏎ → ExceptHandler 3 + If 1 + ExceptHandler 2 = 6; Try → (except
gövdesi) If = 2; TryStar 1 → (19, 19, 0, 0, 0, 0, 6, 7, 2).

## match-cases
1 `match cmd:`, 2 `case 1:`, 3 `pass`, 4 `case [x, y] if x > y:`, 5 `pass`, 6 `case {"k": v} | Point(v=v):`,
7 `pass`, 8 `case _:`, 9 `if v:`, 10 `pass` ⏎ → match_case 4 + If 1 = 5 (koruma Compare, `|` MatchOr);
Match → (case) If = 2 → (10, 10, 0, 0, 0, 0, 5, 6, 2).

## comprehensions
1 `a = [x for x in r if x if x > 1]` → 1 + 2 `if` = 3; 2 `b = {k: v for k, v in d.items() for _ in r}` → 2;
3 `c = {y for y in r}` → 1; 4 `e = (z for z in r if z)` → 2; 5 `async def f():`, 6 `return [w async for w in q]` → 1
(comprehension, is_async) → 9; async def 1 → (6, 6, 0, 1, 0, 0, 9, 10, 1).

## boolop-values
1 `p = a and b and c` → And(3) 2; 2 `q = a and b or c` → Or(And(a,b), c) 1 + And 1 = 2; 3 `r = not (a or b)` → 1;
4 `assert a or b or c or d` → 3 → 8 → (4, 4, 0, 0, 0, 0, 8, 9, 0).

## ifexp-lambda
1 `f = lambda x: x if x else (lambda: 0)()` → IfExp 1; 2 `g = [1 if a else 2 if b else 3]` → iç içe IfExp 2;
liste gösterimi comprehension değil; lambda işlev değil → (2, 2, 0, 0, 0, 0, 3, 4, 0).

## multiline-string
1 `def f():`, 2 `"""Line one.`, 3 boş (dizgi içinde), 4 `# not a comment` (dizgi içinde), 5 `"""`,
6 `s = ` + üç tek tırnak + `a`, 7 `b` + üç tek tırnak, 8 `return s` ⏎ → STRING 2–5 ve 6–7'yi kapsar: kod 8, yorum 0 → (8, 8, 0, 1, 0, 0, 0, 1, 1).

## comment-lines
1 `# top`, 2 `x = 1  # inline`, 3 `s = "# not a comment"`, 4 boş, 5 `def f():`, 6 `    # indented`,
7 `    return x  # tail`, 8 `#` ⏎ → kod 2,3,5,7 = 4; yorum 1,2,6,7,8 = 5 → (8, 4, 5, 1, 0, 0, 0, 1, 1).

## continuation-lines
1 `total = 1 + \`, 2 `    2`, 3 `call(`, 4 `    1,  # one`, 5 boş (parantez içinde, NL), 6 `    2,`, 7 `)` ⏎ →
kod 1,2,3,4,6,7 = 6; yorum 4 → (7, 6, 1, 0, 0, 0, 0, 1, 0).

## max-depth
1 `class C:`, 2 `def m(self):`, 3 `with open(p) as fh:`, 4 `while fh:`, 5 `try:`, 6 `if fh:`, 7 `pass`, 8 `finally:`,
9 `pass` ⏎ → While 1 + If 1 = 2; class → def → with → while → try → if = 6 → (9, 9, 0, 1, 1, 0, 2, 3, 6).

## import-node-count
1 `import a, b, c`, 2 `from d import (e,`, 3 `               f)`, 4 `from . import g`, 5 `import h.i as j`,
6 `def k():`, 7 `    import l` ⏎ → Import, ImportFrom, ImportFrom, Import, Import = 5; 3. satır parantez içinde
kod → (7, 7, 0, 1, 0, 5, 0, 1, 1).

## nested-definitions
1 `def outer():`, 2 `def inner():`, 3 `class K:`, 4 `def m(self):`, 5 `return lambda: 1`, 6 `return K`,
7 `return inner` ⏎ → işlev outer, inner, m = 3; sınıf 1; def → def → class → def = 4 → (7, 7, 0, 3, 1, 0, 0, 1, 4).

## py312-syntax
1 `type Alias[T] = list[T]`, 2 `def first[T](xs: list[T]) -> T:`, 3 `return xs[0]`, 4 `class Box[T]:`, 5 `pass`,
6 `print(f"{"x" if ok else "y"}")` ⏎ → TypeAlias hiçbir sayıma girmez; işlev 1, sınıf 1; f-dizgisindeki IfExp 1;
derinlik 1 → (6, 6, 0, 1, 1, 0, 1, 2, 1).
'''


def S(lines, code, comment, functions, classes, imports, decisions, cc, depth):
    return {"lines": lines, "code_lines": code, "comment_lines": comment, "functions": functions,
            "classes": classes, "imports": imports, "decision_points": decisions, "cyclomatic_complexity": cc,
            "max_depth": depth}


def basari(kimlik, case, covers, oracle, kaynak, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"source": kaynak},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["comprehensions", "module-mixed"], "module-mixed",
           "import os\n# not\ndef f(x):\n    if x and x > 1:\n        return [i for i in x if i]\n    return 0\n",
           S(6, 5, 1, 1, 0, 1, 4, 5, 2)),
    basari("class-methods", "typical", ["class-methods"], "class-methods",
           'class A:\n    """Doc."""\n\n    def m(self):\n        return 1\n\n    async def n(self):\n'
           "        for x in self.y:\n            pass\n", S(9, 7, 0, 2, 1, 0, 1, 2, 3)),
    basari("script-flat", "typical", ["import-node-count", "script-flat"], "script-flat",
           "import sys\nfrom os import path, sep\nx = 1\ny = x if x else 2\nprint(x, y)\n",
           S(5, 5, 0, 0, 0, 2, 1, 2, 0)),
    # sınırlar
    basari("source-length-1", "boundary", ["final-line-break", "source-length"], "source-length", "x",
           S(1, 1, 0, 0, 0, 0, 0, 1, 0)),
    basari("source-length-50000", "boundary", ["source-length"], "source-length", "pass\n" * 10000,
           S(10000, 10000, 0, 0, 0, 0, 0, 1, 0)),
    basari("comments-only", "boundary", ["comment-lines", "no-code"], "no-code", "# only\n\n   # indented comment\n",
           S(3, 0, 2, 0, 0, 0, 0, 1, 0)),
    basari("single-newline", "boundary", ["final-line-break", "no-code"], "no-code", "\n",
           S(1, 0, 0, 0, 0, 0, 0, 1, 0)),
    basari("trailing-blank-lines", "boundary", ["final-line-break"], "final-line-break", "x = 1\n\n\n",
           S(3, 1, 0, 0, 0, 0, 0, 1, 0)),
    basari("no-final-newline", "boundary", ["final-line-break"], "final-line-break", "if x:\n    y",
           S(2, 2, 0, 0, 0, 0, 1, 2, 1)),
    # uçlar
    basari("if-elif-chain", "edge", ["if-elif-chain", "max-depth"], "if-elif-chain",
           "if a:\n    pass\nelif b:\n    pass\nelse:\n    pass\ndef f():\n    for i in r:\n        while i:\n"
           "            if i:\n                pass\n", S(11, 11, 0, 1, 0, 0, 5, 6, 4)),
    basari("elif-depth", "edge", ["elif-depth", "if-elif-chain"], "elif-depth",
           "if a:\n    pass\nelif b:\n    pass\nelif c:\n    pass\nelse:\n    pass\n", S(8, 8, 0, 0, 0, 0, 3, 4, 3)),
    basari("loops-else", "edge", ["loops-else"], "loops-else",
           "for i in r:\n    continue\nelse:\n    pass\nwhile x:\n    break\nelse:\n    pass\nasync def g():\n"
           "    async for j in k:\n        pass\n    async with m:\n        pass\n", S(13, 13, 0, 1, 0, 0, 3, 4, 2)),
    basari("exception-handlers", "edge", ["exception-handlers"], "exception-handlers",
           "try:\n    pass\nexcept ValueError:\n    pass\nexcept (TypeError, KeyError) as e:\n    if e:\n        pass\n"
           "except:\n    pass\nelse:\n    pass\nfinally:\n    pass\ntry:\n    pass\nexcept* OSError:\n    pass\n"
           "except* ValueError:\n    pass\n", S(19, 19, 0, 0, 0, 0, 6, 7, 2)),
    basari("match-cases", "edge", ["match-cases"], "match-cases",
           'match cmd:\n    case 1:\n        pass\n    case [x, y] if x > y:\n        pass\n'
           '    case {"k": v} | Point(v=v):\n        pass\n    case _:\n        if v:\n            pass\n',
           S(10, 10, 0, 0, 0, 0, 5, 6, 2)),
    basari("comprehensions", "edge", ["comprehensions"], "comprehensions",
           "a = [x for x in r if x if x > 1]\nb = {k: v for k, v in d.items() for _ in r}\nc = {y for y in r}\n"
           "e = (z for z in r if z)\nasync def f():\n    return [w async for w in q]\n",
           S(6, 6, 0, 1, 0, 0, 9, 10, 1)),
    basari("boolop-values", "edge", ["boolop-values"], "boolop-values",
           "p = a and b and c\nq = a and b or c\nr = not (a or b)\nassert a or b or c or d\n",
           S(4, 4, 0, 0, 0, 0, 8, 9, 0)),
    basari("ifexp-lambda", "edge", ["ifexp-lambda"], "ifexp-lambda",
           "f = lambda x: x if x else (lambda: 0)()\ng = [1 if a else 2 if b else 3]\n", S(2, 2, 0, 0, 0, 0, 3, 4, 0)),
    basari("multiline-string", "edge", ["multiline-string"], "multiline-string",
           "def f():\n    \"\"\"Line one.\n\n    # not a comment\n    \"\"\"\n    s = '''a\nb'''\n    return s\n",
           S(8, 8, 0, 1, 0, 0, 0, 1, 1)),
    basari("comment-lines", "edge", ["comment-lines"], "comment-lines",
           '# top\nx = 1  # inline\ns = "# not a comment"\n\ndef f():\n    # indented\n    return x  # tail\n#\n',
           S(8, 4, 5, 1, 0, 0, 0, 1, 1)),
    basari("continuation-lines", "edge", ["comment-lines", "continuation-lines"], "continuation-lines",
           "total = 1 + \\\n    2\ncall(\n    1,  # one\n\n    2,\n)\n", S(7, 6, 1, 0, 0, 0, 0, 1, 0)),
    basari("max-depth", "edge", ["max-depth"], "max-depth",
           "class C:\n    def m(self):\n        with open(p) as fh:\n            while fh:\n                try:\n"
           "                    if fh:\n                        pass\n                finally:\n"
           "                    pass\n", S(9, 9, 0, 1, 1, 0, 2, 3, 6)),
    basari("import-node-count", "edge", ["continuation-lines", "import-node-count"], "import-node-count",
           "import a, b, c\nfrom d import (e,\n               f)\nfrom . import g\nimport h.i as j\ndef k():\n"
           "    import l\n", S(7, 7, 0, 1, 0, 5, 0, 1, 1)),
    basari("nested-definitions", "edge", ["max-depth", "nested-definitions"], "nested-definitions",
           "def outer():\n    def inner():\n        class K:\n            def m(self):\n"
           "                return lambda: 1\n        return K\n    return inner\n", S(7, 7, 0, 3, 1, 0, 0, 1, 4)),
    basari("py312-syntax", "edge", ["py312-syntax"], "py312-syntax",
           'type Alias[T] = list[T]\ndef first[T](xs: list[T]) -> T:\n    return xs[0]\nclass Box[T]:\n    pass\n'
           'print(f"{"x" if ok else "y"}")\n', S(6, 6, 0, 1, 1, 0, 1, 2, 1)),
    # sözleşmedeki geçersizler
    gecersiz("syntax-error", {"source": "def f(:\n"}),
    gecersiz("empty-source", {"source": ""}, ["source-length"]),
    # ayrıştırılamayan kaynaklar
    gecersiz("nul-character", {"source": "x = 1\x00\n"}),
    gecersiz("unclosed-paren", {"source": "(1,\n"}),
    gecersiz("unexpected-indent", {"source": "  x = 1\n"}),
    gecersiz("inconsistent-tabs", {"source": "if x:\n\tpass\n        pass\n"}),
    gecersiz("unterminated-string", {"source": "s = '''abc\n"}),
    gecersiz("python2-print", {"source": "print 'x'\n"}),
    gecersiz("invalid-character", {"source": "x = $\n"}),
    gecersiz("python313-type-default", {"source": "def f[T=int](): pass\n"}, ["py312-syntax"]),
    # şema
    gecersiz("source-length-50001", {"source": "pass\n" * 10000 + "\n"}, ["source-length"]),
    gecersiz("source-number", {"source": 1}),
    gecersiz("source-null", {"source": None}),
    gecersiz("source-missing", {}),
    gecersiz("extra-field", {"source": "x", "path": "a.py"}),
]
