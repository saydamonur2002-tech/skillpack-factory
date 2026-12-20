AD = "text-search-bm25"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Rank documents against a query with Okapi BM25 (k1 1.2, b 0.75, non-negative Lucene IDF), splitting "
            "text into runs of Unicode letters and numbers folded with Python casefold, and return the top positive "
            "scores as six-decimal strings, ties in document order.")
GOVDE = (
    "Belge kümesinde sorguya göre Okapi BM25 sıralaması yapar. Kaynak: Robertson ve Zaragoza, \"The Probabilistic "
    "Relevance Framework: BM25 and Beyond\" (2009); IDF biçimi Lucene BM25Similarity ile aynı (eksi değer vermeyen). "
    "Özgün uygulama.\n\n"
    "Girdi: `documents` (`{\"id\": metin, \"text\": metin}` listesi), `query` (metin), `top` (1–100 tam sayı); hepsi "
    "zorunlu, başka alan yok. `documents` 1–500 öğe; `id` 1–100 karakter, benzersiz; `text` boş olabilir.\n\n"
    "Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun "
    "kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil: "
    "`İ` → `i̇`).\n\n"
    "N = belge sayısı; dl = belgenin sözcük sayısı; avgdl = dl ortalaması; q = sorgunun yinelenmesiz sözcükleri "
    "(ilk geçiş sırası); n(t) = t'yi içeren belge sayısı; f(t, d) = t'nin d'deki sayısı. "
    "IDF(t) = ln(1 + (N − n(t) + 0,5) / (n(t) + 0,5)). Puan(d) = Σ_t∈q IDF(t) · f(t,d) · (k1 + 1) / (f(t,d) + k1 · "
    "(1 − b + b · dl / avgdl)), k1 = 1,2, b = 0,75. avgdl 0 ise bütün puanlar 0'dır. Hesap Python `float` (IEEE 754 "
    "çift duyarlık) ve `math.log` ile, toplam q sırasıyla yapılır.\n\n"
    "Sonuç: puanı 0'dan büyük belgeler, puana göre büyükten küçüğe, eşitlikte belge sırası; ilk `top` tanesi. "
    "`score` = `format(puan, \".6f\")`. Çıktı: `results` listesi, her öğe `{\"id\": metin, \"score\": metin}`. "
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["documents", "query", "top"],
    "description": "Belgeler (benzersiz id), sorgu metni ve en çok kaç sonuç verileceği.",
    "properties": {
        "documents": {"type": "array", "minItems": 1, "maxItems": 500, "items": {
            "type": "object", "additionalProperties": False, "required": ["id", "text"],
            "properties": {"id": {"type": "string", "minLength": 1, "maxLength": 100}, "text": {"type": "string"}}}},
        "query": {"type": "string"},
        "top": {"type": "integer", "minimum": 1, "maximum": 100},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["results"],
    "description": "Puanı sıfırdan büyük belgeler, büyükten küçüğe; puan altı ondalıklı metin.",
    "properties": {"results": {"type": "array", "maxItems": 100, "items": {
        "type": "object", "additionalProperties": False, "required": ["id", "score"],
        "properties": {"id": {"type": "string", "minLength": 1, "maxLength": 100},
                       "score": {"type": "string", "pattern": "^[0-9]+\\.[0-9]{6}$"}}}}},
}
BOLUMLER = ["multi-term-query", "no-match", "single-term-query"]
SINIRLAR = ["documents-count", "empty-query", "id-length", "top-range"]
UCLAR = ["avgdl-zero", "casefold", "combining-mark-splits", "empty-document", "letter-number-categories",
         "repeated-query-terms", "term-frequency", "tie-document-order", "token-separators", "top-cut"]
KAPSAM = {
    "single-term-query": "Tek sözcüklü sorgu; sorgu büyük harfle, belge küçük harfle (sözleşme örneği dahil).",
    "multi-term-query": "Birden çok sorgu sözcüğü; puan sözcük katkılarının q sırasıyla toplamı.",
    "no-match": "Hiçbir belgede sorgu sözcüğü yok: sonuç listesi boş.",
    "documents-count": "1 belge (N = 1) ve 500 belge geçerli; 0 ve 501 belge geçersiz.",
    "empty-query": "Boş sorgu ve yalnız noktalamadan oluşan sorgu: q boş, sonuç boş.",
    "id-length": "1 ve 100 karakterlik `id` geçerli; boş ve 101 karakterlik `id` geçersiz.",
    "top-range": "`top` 1 ve 100 geçerli (120 eşleşmeden ilk 100); 0 ve 101 geçersiz.",
    "token-separators": "Kesme işareti, alt çizgi, tire, iki nokta ve ünlem sözcük ayırır; eşleşme bütün sözcükle "
                        "(`kedi` `kedinin` ile eşleşmez).",
    "casefold": "`İSTANBUL` → `i̇stanbul` (`istanbul` ile eşleşmez), `straße` → `strasse`, son sigma `ς` → `σ`.",
    "combining-mark-splits": "Birleşen işaret U+0301 (Mn) L ya da N değildir, sözcüğü böler; `é` (U+00E9) ile "
                             "`e` + U+0301 farklı sözcükler.",
    "letter-number-categories": "Lm (`ʰ`), Lo (`日本語テキスト` tek sözcük), Nd (`٣`, `７`), Nl (`Ⅻ` → `ⅻ`), No (`²`, "
                                "`½`) sözcük karakteridir; `·` (Po) böler.",
    "empty-document": "Boş belge N ve avgdl hesabına girer, sonuçta yer almaz.",
    "avgdl-zero": "Bütün belgeler sözcüksüz (boş ya da yalnız noktalama): avgdl 0, sonuç boş.",
    "repeated-query-terms": "Sorguda yinelenen sözcük bir kez sayılır (q yinelenmesiz).",
    "term-frequency": "Aynı sözcüğün belgede üç kez geçmesi (f = 3), N = 1 iken IDF = ln(4/3).",
    "tie-document-order": "Eşit puanlarda belge sırası (id sırası değil): `z` `a`'dan önce.",
    "top-cut": "Eşleşme sayısı `top`'tan çok: ilk `top` tanesi; eşit puanlı belge kesmenin dışında kalabilir.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "documents-empty"
OGRETI = ("Metin Unicode harf ve rakam dizilerine bölünür, sözcükler casefold ile katlanır. Her belge için sorgunun "
          "yinelenmesiz sözcüklerinde IDF(t) · f · 2,2 / (f + 1,2 · (0,25 + 0,75 · dl / avgdl)) toplanır; "
          "IDF = ln(1 + (N − n + 0,5) / (n + 0,5)). Puanı sıfırdan büyük belgeler büyükten küçüğe, eşitlikte belge "
          "sırasıyla, ilk `top` tanesi altı ondalıkla yazılır.")
KAYNAK = ("Özgün kural (sözleşme). Formül: Robertson ve Zaragoza (2009) BM25, IDF biçimi Lucene BM25Similarity. "
          "Sözcükleme Unicode 15.0.0 genel kategorileri ve Python 3.12 `str.casefold()` ile. Beklenen puanlar beceri "
          "koşusundan önce elle sözcüklenen listelerden 40 basamaklı ondalık aritmetikle hesaplandı ve altı basamağa "
          "yuvarlandı; hiçbir puan altıncı basamağın yuvarlama sınırına 1,8·10⁻⁸'den yakın değil. Ayrıca sözleşme "
          "metninden yazılmış küçük, ayrı bir float karşı hesaplayıcıyla karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Belgeler elle sözcüklendi; puanlar 40 basamaklı ondalık aritmetikle hesaplandı, sonra 6 basamağa yuvarlandı.
k1 = 1,2, b = 0,75, k1 + 1 = 2,2. Gösterim: payda = f + 1,2 · (0,25 + 0,75 · dl / avgdl); terim = IDF · f · 2,2 / payda.
Sıralama: puanı > 0 olanlar büyükten küçüğe, eşitlikte belge sırası.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor; vektöre konmadı):
- `id` uzunluğu ("karakter") kod noktası olarak okundu; yalnız ASCII `id` ile sınandı.
- `id` benzersizliğinin harf duyarlı olup olmadığı (`A` ile `a`) sözleşmede açık değil; yalnız birebir aynı iki
  `id` geçersiz vektöre kondu.
- Sıfırdan büyük olup `0.000000` yazılan çok küçük puan durumu vektöre konmadı.

## single-term-query
Sözleşme örneği: a `kedi süt` → [kedi, süt] (dl 2), b `köpek` → [köpek] (dl 1); sorgu `Kedi` → q [kedi].
N 2, avgdl 1,5, n(kedi) 1, IDF = ln(1 + 1,5/1,5) = ln 2 = 0,693147181. a: payda 1 + 1,2 · (0,25 + 1) = 2,5;
terim 0,693147181 · 2,2 / 2,5 = 0,609969519 → a 0.609970. b 0.
Eşit puan: z `elma`, a `elma`, m `armut`; sorgu `elma`. N 3, avgdl 1, n 2, IDF = ln(1 + 1,5/2,5) = ln 1,6 =
0,470003629; dl 1: payda 2,2, terim = IDF → z 0.470004, a 0.470004 (belge sırası: z, a), m 0.

## multi-term-query
Belgeler: a `Kedi süt içer.` [kedi, süt, içer] (3), b `Köpek kemik sever.` [köpek, kemik, sever] (3),
c `Kedi ve köpek oynar; kedi kazanır.` [kedi, ve, köpek, oynar, kedi, kazanır] (6), d `Kuş uçar.` [kuş, uçar] (2).
N 4, avgdl 14/4 = 3,5. Sorgu `kedi köpek`: n(kedi) 2, n(köpek) 2, IDF ikisi de ln(1 + 2,5/2,5) = ln 2 = 0,693147181.
dl 3: payda (f 1) 1 + 1,2 · (0,25 + 0,75 · 3/3,5) = 2,071428571, terim 0,736170109.
dl 6: kedi f 2 payda 2 + 1,2 · (0,25 + 0,75 · 6/3,5) = 3,842857143, terim 0,693147181 · 4,4 / 3,842857143 =
0,793640638; köpek f 1 payda 2,842857143, terim 0,536405356.
→ c 0,793640638 + 0,536405356 = 1,330045994 → 1.330046; a 0.736170; b 0.736170 (a'dan sonra); d 0.
`top` 10 → c, a, b. `top` 2 → c, a (b eşit puanla kesilir). `top` 1 → c.
Sözcük ayırıcıları: a `Kedi'nin_mama-kabı: 2024!` → [kedi, nin, mama, kabı, 2024] (5), b `kedinin mama` →
[kedinin, mama] (2). Sorgu `kedi NIN 2024 mama` → q [kedi, nin, 2024, mama]. N 2, avgdl 3,5.
n(kedi) = n(nin) = n(2024) = 1 (b'deki `kedinin` `kedi` değil): IDF ln 2; n(mama) 2: IDF ln 1,2 = 0,182321557.
a: payda (dl 5) 1 + 1,2 · (0,25 + 0,75 · 5/3,5) = 2,585714286; üç terim 0,589749535, mama 0,155124418;
toplam 1,924373023 → 1.924373. b: payda (dl 2) 1,814285714; mama 0,182321557 · 2,2 / 1,814285714 = 0,221082833 →
0.221083. → a, b.

## repeated-query-terms
multi-term belgeleri; sorgu `süt kedi süt` → q [süt, kedi]. n(süt) 1: IDF ln(1 + 3,5/1,5) = ln(10/3) = 1,203972804.
a: süt 1,203972804 · 2,2 / 2,071428571 = 1,278702151, kedi 0,736170109; toplam 2,014872260 → 2.014872.
c: kedi (f 2) 0,793640638 → 0.793641. b, d 0. → a, c. (süt iki kez sayılsaydı a farklı olurdu.)

## no-match
multi-term belgeleri; sorgu `balık` → hiçbir belgede yok → results [].

## empty-query
multi-term belgeleri; sorgu `` → q boş → results []. Sorgu `?! — …` → sözcük yok → results [].

## casefold
a `İstanbul` → [i̇stanbul] (i + U+0307), b `istanbul` → [istanbul], c `STRASSE` → [strasse], d `ΣΟΦΟΣ` → [σοφοσ].
Sorgu `İSTANBUL straße σοφος` → q [i̇stanbul, strasse, σοφοσ]. N 4, avgdl 1; her sözcük tek belgede:
IDF ln(1 + 3,5/1,5) = ln(10/3) = 1,203972804; dl 1: payda 2,2, terim = IDF.
→ a 1.203973, c 1.203973, d 1.203973 (belge sırası); b 0 (`istanbul` ≠ `i̇stanbul`).

## combining-mark-splits
a `cafe` + U+0301 + ` bar` → [cafe, bar] (2), b `café` (U+00E9) → [café] (1). Sorgu `cafe café` → q [cafe, café].
N 2, avgdl 1,5; ikisi de n 1, IDF ln 2. a: cafe, payda 2,5 → 0,609969519. b: café, payda 1 + 1,2 · 0,75 = 1,9 →
0,693147181 · 2,2 / 1,9 = 0,802591472. → b 0.802591, a 0.609970.

## letter-number-categories
a `x² ½ Ⅻ` → [x², ½, ⅻ] (3), b `٣·７ ʰ` → [٣, ７, ʰ] (3; `·` U+00B7 Po böler), c `日本語テキスト` → [日本語テキスト] (1).
Sorgu `X² ⅻ ٣ ʰ 日本語テキスト` → q [x², ⅻ, ٣, ʰ, 日本語テキスト]. N 3, avgdl 7/3; her sözcük tek belgede:
IDF ln(1 + 2,5/1,5) = ln(8/3) = 0,980829253. dl 3: payda 1 + 1,2 · (0,25 + 0,75 · 9/7) = 2,457142857,
terim 0,878184331; a ve b ikişer eşleşme: 1,756368662 → 1.756369 (a, sonra b). c: payda 1 + 1,2 · (0,25 + 0,75 · 3/7)
= 1,685714286, terim 1,280065296 → 1.280065. → a, b, c.

## empty-document
a `` (dl 0), b `kedi` (1), c `köpek kedi` (2); sorgu `kedi`. N 3, avgdl 1, n 2, IDF ln 1,6 = 0,470003629.
b: payda 2,2 → 0.470004. c: payda 1 + 1,2 · (0,25 + 1,5) = 3,1 → 0,470003629 · 2,2 / 3,1 = 0,333550963 → 0.333551.
→ b, c.

## avgdl-zero
a ``, b `!!! ...` (sözcük yok); sorgu `kedi` → avgdl 0, bütün puanlar 0 → results [].

## term-frequency
Tek belge a `kedi kedi kedi süt` (dl 4), sorgu `kedi`. N 1, avgdl 4, n 1: IDF ln(1 + 0,5/1,5) = ln(4/3) =
0,287682072. f 3: payda 3 + 1,2 = 4,2; 0,287682072 · 6,6 / 4,2 = 0,452071828 → 0.452072.

## top-range
120 belge `d000`…`d119`, her biri `x`; sorgu `x`, `top` 100. N 120, avgdl 1, n 120:
IDF ln(1 + 0,5/120,5) = ln(121/120,5) = 0,004140793; dl 1: terim = IDF → hepsi 0.004141; belge sırasıyla ilk 100:
d000…d099.

## documents-count
500 belge `d000`…`d499`: ilk 499'u `dolgu`, d499 `hedef`; sorgu `hedef`. N 500, avgdl 1, n 1:
IDF ln(1 + 499,5/1,5) = ln 334 = 5,811140993; terim = IDF → d499 5.811141.

## id-length
`i`×100 `kedi`, `j` `köpek`; sorgu `kedi`. N 2, avgdl 1, n 1, IDF ln 2; payda 2,2, terim = IDF → `i`×100 0.693147.
'''


def basari(kimlik, case, covers, oracle, belgeler, sorgu, top, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"documents": [{"id": i, "text": t} for i, t in belgeler], "query": sorgu, "top": top},
            "expected": {"results": [{"id": i, "score": s} for i, s in sonuc]}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


COK = [("a", "Kedi süt içer."), ("b", "Köpek kemik sever."), ("c", "Kedi ve köpek oynar; kedi kazanır."),
       ("d", "Kuş uçar.")]
X120 = [(f"d{i:03d}", "x") for i in range(120)]
D500 = [(f"d{i:03d}", "dolgu") for i in range(499)] + [("d499", "hedef")]
I100 = "i" * 100
TEK = {"documents": [{"id": "a", "text": "kedi"}], "query": "kedi", "top": 5}

VEKTORLER = [
    basari("ornek", "typical", ["single-term-query"], "single-term-query",
           [("a", "kedi süt"), ("b", "köpek")], "Kedi", 5, [("a", "0.609970")]),
    basari("multi-term", "typical", ["multi-term-query", "tie-document-order"], "multi-term-query",
           COK, "kedi köpek", 10, [("c", "1.330046"), ("a", "0.736170"), ("b", "0.736170")]),
    basari("token-separators", "typical", ["multi-term-query", "token-separators"], "multi-term-query",
           [("a", "Kedi'nin_mama-kabı: 2024!"), ("b", "kedinin mama")], "kedi NIN 2024 mama", 5,
           [("a", "1.924373"), ("b", "0.221083")]),
    basari("no-match", "typical", ["no-match"], "no-match", COK, "balık", 5, []),
    # sınırlar
    basari("top-1", "boundary", ["top-cut", "top-range"], "multi-term-query", COK, "kedi köpek", 1,
           [("c", "1.330046")]),
    basari("top-100", "boundary", ["tie-document-order", "top-cut", "top-range"], "top-range",
           X120, "x", 100, [(f"d{i:03d}", "0.004141") for i in range(100)]),
    basari("single-document", "boundary", ["documents-count", "term-frequency"], "term-frequency",
           [("a", "kedi kedi kedi süt")], "kedi", 5, [("a", "0.452072")]),
    basari("documents-500", "boundary", ["documents-count"], "documents-count", D500, "hedef", 3,
           [("d499", "5.811141")]),
    basari("id-length-1-and-100", "boundary", ["id-length"], "id-length",
           [(I100, "kedi"), ("j", "köpek")], "kedi", 5, [(I100, "0.693147")]),
    basari("empty-query", "boundary", ["empty-query"], "empty-query", COK, "", 5, []),
    basari("punctuation-query", "boundary", ["empty-query", "token-separators"], "empty-query",
           COK, "?! — …", 5, []),
    # uçlar
    basari("top-cut-tie", "edge", ["tie-document-order", "top-cut"], "multi-term-query", COK, "kedi köpek", 2,
           [("c", "1.330046"), ("a", "0.736170")]),
    basari("tie-document-order", "edge", ["tie-document-order"], "single-term-query",
           [("z", "elma"), ("a", "elma"), ("m", "armut")], "elma", 5, [("z", "0.470004"), ("a", "0.470004")]),
    basari("repeated-query-terms", "edge", ["repeated-query-terms"], "repeated-query-terms",
           COK, "süt kedi süt", 5, [("a", "2.014872"), ("c", "0.793641")]),
    basari("casefold", "edge", ["casefold", "tie-document-order"], "casefold",
           [("a", "İstanbul"), ("b", "istanbul"), ("c", "STRASSE"), ("d", "ΣΟΦΟΣ")], "İSTANBUL straße σοφος", 5,
           [("a", "1.203973"), ("c", "1.203973"), ("d", "1.203973")]),
    basari("combining-mark-splits", "edge", ["combining-mark-splits"], "combining-mark-splits",
           [("a", "cafe\u0301 bar"), ("b", "caf\u00e9")], "cafe caf\u00e9", 5,
           [("b", "0.802591"), ("a", "0.609970")]),
    basari("letter-number-categories", "edge", ["letter-number-categories", "tie-document-order"],
           "letter-number-categories",
           [("a", "x\u00b2 \u00bd \u216b"), ("b", "\u0663\u00b7\uff17 \u02b0"), ("c", "日本語テキスト")],
           "X\u00b2 \u217b \u0663 \u02b0 日本語テキスト", 5,
           [("a", "1.756369"), ("b", "1.756369"), ("c", "1.280065")]),
    basari("empty-document", "edge", ["empty-document"], "empty-document",
           [("a", ""), ("b", "kedi"), ("c", "köpek kedi")], "kedi", 5, [("b", "0.470004"), ("c", "0.333551")]),
    basari("avgdl-zero", "edge", ["avgdl-zero", "empty-document"], "avgdl-zero",
           [("a", ""), ("b", "!!! ...")], "kedi", 5, []),
    # sözleşmedeki geçersizler
    gecersiz("documents-empty", {"documents": [], "query": "kedi", "top": 5}, ["documents-count"]),
    gecersiz("duplicate-id", {"documents": [{"id": "a", "text": "kedi"}, {"id": "a", "text": "köpek"}],
                              "query": "kedi", "top": 5}),
    gecersiz("top-0", {**TEK, "top": 0}, ["top-range"]),
    # şema ve alan kuralları
    gecersiz("top-101", {**TEK, "top": 101}, ["top-range"]),
    gecersiz("top-fraction", {**TEK, "top": 1.5}),
    gecersiz("top-string", {**TEK, "top": "5"}),
    gecersiz("top-missing", {"documents": TEK["documents"], "query": "kedi"}),
    gecersiz("documents-501", {"documents": [{"id": f"d{i:03d}", "text": ""} for i in range(501)], "query": "kedi",
                               "top": 5}, ["documents-count"]),
    gecersiz("id-empty", {**TEK, "documents": [{"id": "", "text": "kedi"}]}, ["id-length"]),
    gecersiz("id-101", {**TEK, "documents": [{"id": "i" * 101, "text": "kedi"}]}, ["id-length"]),
    gecersiz("id-number", {**TEK, "documents": [{"id": 1, "text": "kedi"}]}),
    gecersiz("id-missing", {**TEK, "documents": [{"text": "kedi"}]}),
    gecersiz("text-missing", {**TEK, "documents": [{"id": "a"}]}),
    gecersiz("text-null", {**TEK, "documents": [{"id": "a", "text": None}]}),
    gecersiz("document-extra-field", {**TEK, "documents": [{"id": "a", "text": "kedi", "title": "x"}]}),
    gecersiz("document-not-object", {**TEK, "documents": ["kedi"]}),
    gecersiz("documents-not-array", {**TEK, "documents": {"id": "a", "text": "kedi"}}),
    gecersiz("documents-missing", {"query": "kedi", "top": 5}),
    gecersiz("query-missing", {"documents": TEK["documents"], "top": 5}),
    gecersiz("query-not-string", {**TEK, "query": ["kedi"]}),
    gecersiz("extra-field", {**TEK, "k1": 1.5}),
]
