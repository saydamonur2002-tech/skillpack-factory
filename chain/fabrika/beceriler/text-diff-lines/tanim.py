AD = "text-diff-lines"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compare two texts line by line and return the shortest edit script over their longest common "
            "subsequence as equal, delete and insert operations, with deletions before insertions on ties.")
GOVDE = (
    "İki metni satır satır karşılaştırır, en uzun ortak alt dizi (LCS) üzerinden en kısa düzenleme dizisini verir. "
    "Kaynak: Wagner ve Fischer (1974) / Hirschberg (1975) LCS tanımı.\n\n"
    "Girdi: `old` ve `new` (metin); ikisi zorunlu, başka alan yok.\n\n"
    "Satır bölme: satır sonu LF, CRLF ya da CR'dir (CRLF tek satır sonu, LF+CR iki). Satır sonu satıra dahil "
    "değildir; metin bir satır sonuyla bitiyorsa ondan sonra boş satır başlamaz: `\"\"` 0 satır, `\"a\\n\"` 1, "
    "`\"\\n\"` 1 (boş satır). Her taraf en çok 2000 satır; fazlası INVALID_INPUT. Satırlar birebir karşılaştırılır "
    "(harf duyarlı, kırpmasız, normalleştirmesiz); satır sonunun türü karşılaştırmaya girmez.\n\n"
    "Tanım: o eski satırlar (m tane), y yeni satırlar (n tane); L[i][j] = o[i:] ile y[j:] arasındaki LCS uzunluğu "
    "(L[m][j] = L[i][n] = 0). Yürüyüş i = j = 0'dan: ikisi de bitmediyse ve o[i] = y[j] ise `equal` (i, j artar); "
    "değilse L[i+1][j] ≥ L[i][j+1] ise `delete` o[i], yoksa `insert` y[j]. Eski bitince kalan yeniler `insert`, yeni "
    "bitince kalan eskiler `delete`. Eşitlikte silme eklemeden önce gelir.\n\n"
    "Çıktı: `ops` (`op` ve satır sonu olmadan `line`), `unchanged`, `removed`, `added` (işlem türlerinin adedi).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["old", "new"],
    "description": "Eski ve yeni metin; her biri en çok 2000 satır (giriş katmanında denetlenir).",
    "properties": {"old": {"type": "string"}, "new": {"type": "string"}},
}
SAYI = {"type": "integer", "minimum": 0}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["ops", "unchanged", "removed", "added"],
    "properties": {
        "ops": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["op", "line"],
            "properties": {"op": {"enum": ["equal", "delete", "insert"]}, "line": {"type": "string"}}}},
        "unchanged": SAYI, "removed": SAYI, "added": SAYI,
    },
}
BOLUMLER = ["identical", "mixed-edit", "pure-delete", "pure-insert", "replace-all"]
SINIRLAR = ["empty-side", "line-count-max", "trailing-break"]
UCLAR = ["blank-lines", "exact-compare", "lcs-path", "lf-cr-pair", "line-ending-kind-ignored", "tie-delete-first"]
KAPSAM = {
    "mixed-edit": "Eşit, silinen ve eklenen satırlar birlikte (sözleşme örneği).",
    "pure-insert": "Yalnız ekleme: eski satırlar yenide aynı sırayla var.",
    "pure-delete": "Yalnız silme: yeni satırlar eskide aynı sırayla var.",
    "identical": "Aynı satırlar, farklı satır sonu türleriyle: hepsi `equal`.",
    "replace-all": "Ortak satır yok: önce bütün silmeler, sonra bütün eklemeler (sözleşmedeki x, y dahil).",
    "empty-side": "İki taraf boş: boş `ops`; yalnız bir taraf boş: yalnız `insert` ya da yalnız `delete`.",
    "line-count-max": "2000 satır geçerli (sondaki satır sonu sayılmaz; ortak satırsız 2000 × 2000 dahil); 2001 "
                      "satırlı eski ya da yeni INVALID_INPUT.",
    "trailing-break": "`a` ile `a\\n` aynı tek satır; `a\\n\\n` fazladan bir boş satırdır.",
    "tie-delete-first": "L eşitliğinde `delete` önce: `a\\nb` → `b\\na` ve ortak satırsız iki bloklu durum.",
    "line-ending-kind-ignored": "CRLF, CR ve LF ile ayrılmış aynı satırlar eşittir.",
    "exact-compare": "Harf, baştaki ve sondaki boşluk, NFC ile NFD ayrımı korunur: farklı satır sayılır.",
    "lcs-path": "Yinelenen satırlarda (ABCABBA → CBABAC) yürüyüşün seçtiği tek yol elle L tablosuyla.",
    "blank-lines": "Boş satırlar sıradan satır gibi eşleşir, silinir ya da eklenir.",
    "lf-cr-pair": "LF+CR iki satır sonu: araya boş satır girer; CRLF tek satır sonu.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "new-missing"
OGRETI = ("Önce iki metin satırlara bölünür, sonra sondan başa LCS tablosu doldurulur: satırlar eşitse "
          "L[i][j] = 1 + L[i+1][j+1], değilse max(L[i+1][j], L[i][j+1]). Baştan yürünür: eşit satır `equal`, değilse "
          "silme yolunun LCS değeri ekleme yolununkinden küçük değilse `delete`, yoksa `insert`. Böylece eşitlikte "
          "silme her zaman eklemeden önce gelir.")
KAYNAK = ("Wagner, R. A. ve Fischer, M. J. (1974), The String-to-String Correction Problem, JACM 21(1); Hirschberg, "
          "D. S. (1975), A Linear Space Algorithm for Computing Maximal Common Subsequences, CACM 18(6): LCS tanımı. "
          "Yürüyüş ve eşitlik kuralı sözleşmenindir. Beklenen değerler beceri koşusundan önce elle, L tabloları "
          "doldurularak yazıldı; aritmetik denetim için ayrı, küçük bir karşı uygulamayla karşılaştırıldı (beceri kodu "
          "değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: satırlar sözleşmenin kuralıyla bölündü, L[i][j] sondan başa dolduruldu, yürüyüş sözleşmedeki
sırayla yapıldı. Gösterim: `=x` equal x, `-x` delete x, `+x` insert x; sonda (unchanged, removed, added).
`\n` LF, `\r` CR.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- `line` satır sonu olmadan yazılır (sözleşme "satır sonu satıra dahil değildir" der); `equal` satırı iki tarafta
  aynıdır.
- 2000 satır sınırı sözleşmenin satır sayma kuralıyla uygulanır: `x\n` × 2000 2000 satırdır, sonuna `x` eklenince 2001.
- Sözleşmede süre şartı yok; 2000 × 2000 ortak satırsız vektör künyedeki süre ve bellek sınırları içinde sonuç
  bekler (sözleşme 2000 satırı geçerli sayar).

## mixed-edit
Sözleşme örneği: o = [a, b, c], y = [a, c, d]. a = a → `=a`; b ≠ c, L[2][1] = LCS([c], [c, d]) = 1 ≥
L[1][2] = LCS([b, c], [d]) = 0 → `-b`; c = c → `=c`; eski bitti → `+d`. → `=a -b =c +d` (2, 1, 1).

## pure-insert
o = [a, c], y = [a, b, c, d]: `=a`; c ≠ b, L[2][1] = 0 < L[1][2] = LCS([c], [c, d]) = 1 → `+b`; `=c`; eski bitti
→ `+d`. → `=a +b =c +d` (2, 0, 2).

## pure-delete
o = [1, 2, 3, 4], y = [2, 4]: 1 ≠ 2, L[1][0] = LCS([2, 3, 4], [2, 4]) = 2 ≥ L[0][1] = LCS([1, 2, 3, 4], [4]) = 1
→ `-1`; `=2`; 3 ≠ 4, L[3][1] = 1 ≥ L[2][2] = 0 → `-3`; `=4`. → `-1 =2 -3 =4` (2, 2, 0).

## identical
`a\r\nb\rc` ile `a\nb\nc\n`: ikisi de [a, b, c] → `=a =b =c` (3, 0, 0).

## replace-all
Sözleşme: o = [x], y = [y]: L[1][0] = 0 ≥ L[0][1] = 0 → `-x`; eski bitti → `+y` (0, 1, 1).
o = [x, y], y = [p, q]: L tablosu tümüyle 0; her adımda eşitlik → `-x -y`, sonra `+p +q` (0, 2, 2).

## empty-side
`` ile `` → ops [] (0, 0, 0). `` ile `a\nb` → `+a +b` (0, 0, 2). `p\n` ile `` → `-p` (0, 1, 0).

## line-count-max
o = x × 2000 (`x\n` × 2000), y = x × 1999 ve `y` (`x\n` × 1999 + `y`): ilk 1999 adım `=x`; sonra x ≠ y,
L[2000][1999] = 0 ≥ L[1999][2000] = 0 → `-x`; eski bitti → `+y`. → `=x`×1999 `-x +y` (1999, 1, 1).
o = `\n` × 2000 (2000 boş satır), y = `\r\n` × 2000 (2000 boş satır) → `=` (boş) × 2000 (2000, 0, 0).
o = `x\n` × 2000, y = `y\n` × 2000: ortak satır yok, L tümüyle 0; her adımda eşitlik → `-x` × 2000, sonra eski
bitti → `+y` × 2000 (0, 2000, 2000).
Hemen dışı: o = `x\n` × 2000 + `x` (2001 satır) → INVALID_INPUT; y = `\n` × 2001 (2001 boş satır) → INVALID_INPUT.

## trailing-break
`a` ile `a\n` → ikisi de [a] → `=a` (1, 0, 0). `a\n` ile `a\n\n` → [a] ve [a, ``] → `=a +` (boş) (1, 0, 1).

## tie-delete-first
o = [a, b], y = [b, a]: a ≠ b, L[1][0] = LCS([b], [b, a]) = 1 ≥ L[0][1] = LCS([a, b], [a]) = 1 → `-a`; `=b`; eski
bitti → `+a`. → `-a =b +a` (1, 1, 1).

## line-ending-kind-ignored
Bkz. identical; ayrıca line-count-max'taki `\n` × 2000 ile `\r\n` × 2000.

## exact-compare
o = [`Abc`, `␠a`, `b␠`, `\u00e9`], y = [`abc`, `␠a`, `b`, `e\u0301`] (␠ U+0020). Ortak yalnız `␠a`.
Abc ≠ abc: L[1][0] = 1 ≥ L[0][1] = 1 → `-Abc`; `␠a` ≠ abc: L[2][0] = 0 < L[1][1] = 1 → `+abc`; `=␠a`;
`b␠` ≠ `b`: L[3][2] = 0 ≥ L[2][3] = 0 → `-b␠`; `\u00e9` ≠ `b`: L[4][2] = 0 ≥ L[3][3] = 0 → `-\u00e9`; eski bitti →
`+b +e\u0301`. → `-Abc +abc =␠a -b␠ -\u00e9 +b +e\u0301` (1, 3, 3).

## lcs-path
o = [A, B, C, A, B, B, A], y = [C, B, A, B, A, C]. L tablosu (satır i = 0..6, sütun j = 0..5; L[7][*] = L[*][6] = 0):
i=6 [1,1,1,1,1,0]; i=5 [2,2,2,2,1,0]; i=4 [3,3,2,2,1,0]; i=3 [3,3,3,2,1,0]; i=2 [4,3,3,2,1,1]; i=1 [4,4,3,2,1,1];
i=0 [4,4,3,2,2,1]. LCS = 4.
Yürüyüş: (0,0) A≠C, L[1][0]=4 ≥ L[0][1]=4 → `-A`; (1,0) B≠C, 4 ≥ 4 → `-B`; (2,0) `=C`; (3,1) A≠B, L[4][1]=3 ≥
L[3][2]=3 → `-A`; (4,1) `=B`; (5,2) B≠A, L[6][2]=1 < L[5][3]=2 → `+A`; (5,3) `=B`; (6,4) `=A`; eski bitti → `+C`.
→ `-A -B =C -A =B +A =B =A +C` (4, 3, 2).

## blank-lines
o = [a, ``, b], y = [a, b, ``]: `=a`; `` ≠ b, L[2][1] = LCS([b], [b, ``]) = 1 ≥ L[1][2] = LCS([``, b], [``]) = 1 →
`-` (boş); `=b`; eski bitti → `+` (boş). → (2, 1, 1).

## lf-cr-pair
`a\n\rb` → [a, ``, b] (LF, CR); `a\r\nb` → [a, b] (CRLF). `=a`; `` ≠ b, L[2][1] = 1 ≥ L[1][2] = 0 → `-` (boş);
`=b`. → (2, 1, 0).
'''


def O(op, line):
    return {"op": op, "line": line}


def E(line):
    return O("equal", line)


def D(line):
    return O("delete", line)


def I(line):  # noqa: E741, E743
    return O("insert", line)


def R(*ops):
    say = {k: sum(1 for o in ops if o["op"] == k) for k in ("equal", "delete", "insert")}
    return {"ops": list(ops), "unchanged": say["equal"], "removed": say["delete"], "added": say["insert"]}


def basari(kimlik, case, covers, oracle, eski, yeni, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"old": eski, "new": yeni},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["mixed-edit"], "mixed-edit", "a\nb\nc\n", "a\nc\nd\n",
           R(E("a"), D("b"), E("c"), I("d"))),
    basari("pure-insert", "typical", ["pure-insert"], "pure-insert", "a\nc\n", "a\nb\nc\nd\n",
           R(E("a"), I("b"), E("c"), I("d"))),
    basari("pure-delete", "typical", ["pure-delete"], "pure-delete", "1\n2\n3\n4", "2\n4",
           R(D("1"), E("2"), D("3"), E("4"))),
    basari("identical", "typical", ["identical", "line-ending-kind-ignored"], "identical", "a\r\nb\rc", "a\nb\nc\n",
           R(E("a"), E("b"), E("c"))),
    basari("replace-contract", "typical", ["replace-all", "tie-delete-first"], "replace-all", "x", "y",
           R(D("x"), I("y"))),
    basari("replace-block", "typical", ["replace-all", "tie-delete-first"], "replace-all", "x\ny", "p\nq",
           R(D("x"), D("y"), I("p"), I("q"))),
    # sınırlar
    basari("both-empty", "boundary", ["empty-side"], "empty-side", "", "", R()),
    basari("old-empty", "boundary", ["empty-side"], "empty-side", "", "a\nb", R(I("a"), I("b"))),
    basari("new-empty", "boundary", ["empty-side"], "empty-side", "p\n", "", R(D("p"))),
    basari("max-lines", "boundary", ["line-count-max"], "line-count-max", "x\n" * 2000, "x\n" * 1999 + "y",
           R(*([E("x")] * 1999), D("x"), I("y"))),
    basari("max-blank-lines", "boundary", ["blank-lines", "line-count-max", "line-ending-kind-ignored"],
           "line-count-max", "\n" * 2000, "\r\n" * 2000, R(*([E("")] * 2000))),
    basari("max-lines-disjoint", "boundary", ["line-count-max", "replace-all"], "line-count-max",
           "x\n" * 2000, "y\n" * 2000, R(*([D("x")] * 2000), *([I("y")] * 2000))),
    gecersiz("old-2001-lines", {"old": "x\n" * 2000 + "x", "new": "a"}, ["line-count-max"]),
    gecersiz("new-2001-lines", {"old": "", "new": "\n" * 2001}, ["line-count-max"]),
    basari("trailing-break-same", "boundary", ["trailing-break"], "trailing-break", "a", "a\n", R(E("a"))),
    basari("trailing-extra-blank", "boundary", ["blank-lines", "trailing-break"], "trailing-break", "a\n", "a\n\n",
           R(E("a"), I(""))),
    # uçlar
    basari("tie-swap", "edge", ["tie-delete-first"], "tie-delete-first", "a\nb", "b\na", R(D("a"), E("b"), I("a"))),
    basari("exact-compare", "edge", ["exact-compare"], "exact-compare", "Abc\n a\nb \n\u00e9", "abc\n a\nb\ne\u0301",
           R(D("Abc"), I("abc"), E(" a"), D("b "), D("\u00e9"), I("b"), I("e\u0301"))),
    basari("lcs-path", "edge", ["lcs-path"], "lcs-path", "A\nB\nC\nA\nB\nB\nA", "C\nB\nA\nB\nA\nC",
           R(D("A"), D("B"), E("C"), D("A"), E("B"), I("A"), E("B"), E("A"), I("C"))),
    basari("blank-lines", "edge", ["blank-lines"], "blank-lines", "a\n\nb\n", "a\nb\n\n",
           R(E("a"), D(""), E("b"), I(""))),
    basari("lf-cr-pair", "edge", ["lf-cr-pair"], "lf-cr-pair", "a\n\rb", "a\r\nb", R(E("a"), D(""), E("b"))),
    # sözleşmedeki geçersizler ve şema
    gecersiz("new-missing", {"old": "a"}),
    gecersiz("old-missing", {"new": "a"}),
    gecersiz("old-null", {"old": None, "new": "a"}),
    gecersiz("old-number", {"old": 1, "new": "a"}),
    gecersiz("new-array", {"old": "a", "new": ["a"]}),
    gecersiz("extra-field", {"old": "a", "new": "b", "ignore_case": True}),
]
