AD = "truth-table"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Build the full truth table of a propositional logic expression with the operators not, and, xor, or, "
            "implies and iff, listing every assignment of up to twelve variables in binary order with the result "
            "and the number of true rows.")
GOVDE = (
    "Önermeler mantığı ifadesinin doğruluk tablosunu verir. Kaynak: klasik iki değerli önermeler mantığı (Boole "
    "cebiri); özgün uygulama.\n\n"
    "Girdi: `expression` (metin, 1–1000 karakter); zorunlu, başka alan yok.\n\n"
    "- Sözdizimi: değişken `[a-z][a-z0-9_]*` (ASCII); sabitler `0` ve `1`; işleçler önceliği yüksekten düşüğe: "
    "`!` (değil, önek), `&` (ve), `^` (dışlayan veya), `|` (veya), `->` (gerektirir), `<->` (ancak ve ancak); "
    "parantez `(` `)`. `&`, `^`, `|`, `<->` soldan, `->` sağdan birleşir (`a->b->c` = `a->(b->c)`). Belirteçler "
    "arasında yalnız U+0020 boşluk olabilir. Başka karakter, boş parantez, eksik işlenen ya da dengesiz parantez "
    "geçersizdir.\n"
    "- En çok 12 ayrı değişken; fazlası geçersizdir.\n"
    "- Tablo: sütunlar değişken adları Unicode kod noktası sırasıyla, sonra `result`. Satırlar bütün atamalar; ilk "
    "sütun en anlamlı bit olmak üzere ikili sayı sırasıyla, hepsi 0'dan hepsi 1'e. Hücreler `\"0\"` ya da `\"1\"`. "
    "Değişken yoksa tek `result` sütunlu tek satır.\n"
    "- Sonuç `{\"table\": ortak tablo, \"true_count\": n}`; `true_count` sonucu 1 olan satır sayısıdır.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["expression"],
    "description": "Önermeler mantığı ifadesi, 1–1000 karakter.",
    "properties": {"expression": {"type": "string", "minLength": 1, "maxLength": 1000}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "true_count"],
    "description": "Ortak tablo (değişken sütunları ve result; hücreler 0 ya da 1) ve sonucu 1 olan satır sayısı.",
    "properties": {
        "table": {
            "type": "object", "additionalProperties": False, "required": ["columns", "rows"],
            "properties": {
                "columns": {"type": "array", "minItems": 1, "maxItems": 13, "uniqueItems": True,
                            "items": {"type": "string", "minLength": 1}},
                "rows": {"type": "array", "minItems": 1, "maxItems": 4096,
                         "items": {"type": "array", "minItems": 1, "maxItems": 13,
                                   "items": {"enum": ["0", "1"]}}},
            },
        },
        "true_count": {"type": "integer", "minimum": 0, "maximum": 4096},
    },
}
BOLUMLER = ["constants-only", "mixed-constants", "variables-operators"]
SINIRLAR = ["expression-length", "variable-count"]
UCLAR = ["chained-associative", "deep-nesting", "double-negation", "implication-right-assoc", "parentheses",
         "precedence", "repeated-variable", "row-order-msb", "spacing", "variable-name-forms", "variable-name-order"]
KAPSAM = {
    "constants-only": "Değişkensiz ifade: tek `result` sütunu, tek satır (`1 ^ 1`, `0 <-> 1 -> 0`, "
                      "`!0 -> 0 | 1 & 0`).",
    "mixed-constants": "Sabitler değişkenlerle: sütun yalnız değişkenler için (`a & 1 | 0`, `b -> 0`, `x | 1`, "
                       "`a & 0`, `0 -> a`, `a <-> 1`).",
    "variables-operators": "Değişkenli ifade: sözleşme örneği `a -> !b` ve altı işlecin birlikte kullanıldığı "
                           "üç değişkenli ifade.",
    "expression-length": "1 karakter (`a`, `1`, `0`) ve 1000 karakter geçerli; 1001 karakter ve boş metin "
                         "INVALID_INPUT.",
    "variable-count": "Değişkensiz tek satır; 1 değişken 2 satır; 12 değişken 4096 satır geçerli; 13 değişken "
                      "INVALID_INPUT.",
    "precedence": "Öncelik `!` > `&` > `^` > `|` > `->` > `<->`: her komşu çift ve `!` için yanlış gruplamayla "
                  "farklı tablo veren ifadeler.",
    "implication-right-assoc": "`->` sağdan birleşir: `a -> b -> c` = `a -> (b -> c)`; `0 -> 0 -> 0` = 1.",
    "chained-associative": "Soldan birleşen `^` ve `<->` zincirleri (`a ^ b ^ c`, `a <-> b <-> c`).",
    "parentheses": "Parantez önceliği değiştirir: `(a | b) & c`, `!(a & b)`, `(a -> b) -> c`, `((a))`.",
    "double-negation": "Ardışık değil: `!!a` = a, `! ! !a` = !a, `!(!a)` = a.",
    "deep-nesting": "Derin iç içelik: 999 `!` ile 1000 karakterlik ifade, 499 kat parantez.",
    "repeated-variable": "Yinelenen değişken tek sütun: `a & !a` (hep 0), `a | !a` ve `x -> x` (hep 1).",
    "row-order-msb": "Satır sırası ilk sütun en anlamlı bit: `a & !b & !c` yalnız 5. satırda (100) 1.",
    "spacing": "Boşluksuz (`a->!b`, `a<->b`), çok boşluklu (`p   &   !   q`) ve `!` ile işleneni arasında boşluk.",
    "variable-name-forms": "Rakam ve alt çizgili adlar (`x_1`, `v9z`), 40 karakterlik ad.",
    "variable-name-order": "Sütunlar kod noktası sırasıyla, görünüş sırasıyla değil: `b & a`, `a`, `a1`, `a_`, "
                           "`aa`, `b` (rakam < `_` < harf, önek önce).",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "dangling-and"
OGRETI = ("İfade belirteçlere ayrılır ve öncelik sırasıyla (`!`, `&`, `^`, `|`, `->`, `<->`) gruplanır; `->` sağdan, "
          "ötekiler soldan birleşir. Ayrı değişkenler kod noktası sırasıyla sütun olur; her atama ilk sütun en "
          "anlamlı bit olmak üzere 0'dan 2^n − 1'e ikili sayı sırasıyla bir satırdır ve ifade o atamada "
          "değerlendirilip `result` sütununa yazılır.")
KAYNAK = ("Klasik iki değerli önermeler mantığı: ¬, ∧, ⊕, ∨, →, ↔ işleçlerinin doğruluk tabloları (Boole cebiri). "
          "Beklenen tablolar beceri koşusundan önce elle, satır satır değerlendirilerek yazıldı; satır sırası "
          "ikili sayma kuralından, 12 değişkenli XOR zincirinin sonuç sütunu atamadaki 1 sayısının tek/çift "
          "olmasından türetildi. Aritmetik denetim için karalamada sözleşme metninden yazılmış ayrı, küçük bir "
          "karşı değerlendiriciyle (shunting-yard) karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Gösterim: sütunlar, sonra `result` sütunu satır sırasıyla bit dizisi olarak (satır i, ilk sütun en
anlamlı bit olmak üzere i'nin ikili yazımıdır). Örnek: sütunlar a, b ve `1110` → satırlar (0,0,1), (0,1,1), (1,0,1),
(1,1,0). `true_count` dizideki 1 sayısıdır. Tablolar: ¬0 = 1; a ∧ b yalnız 11'de 1; a ⊕ b 01 ve 10'da 1; a ∨ b
yalnız 00'da 0; a → b yalnız 10'da 0; a ↔ b 00 ve 11'de 1.

Notlar (sözleşmeden çıkan sonuçlar ve okumalar):
- `&`, `^`, `|`, `<->` birleşme özellikli olduğundan soldan birleşme tabloda gözlenemez; yalnız `->` için sağdan
  birleşme ayrıca sınandı.
- "Belirteçler arasında yalnız U+0020 boşluk olabilir" sayısız okundu: araya birden çok U+0020 konabilir.
- `10`, `01`, `1a` ardışık iki işlenen (eksik işleç) olduğundan geçersizdir; `-` ve `<-` tek başına belirteç değildir.

## variables-operators
Sözleşme örneği `a -> !b`: ab 00: 0 → 1 = 1; 01: 0 → 0 = 1; 10: 1 → 1 = 1; 11: 1 → 0 = 0 → a, b `1110`, 3.

`!p & q ^ r | p -> q <-> r` = ((((¬p ∧ q) ⊕ r) ∨ p) → q) ↔ r. pqr: 000: 0, ⊕0 0, ∨0 0, 0 → 0 = 1, 1 ↔ 0 = 0;
001: 0 ⊕ 1 = 1, ∨0 1, 1 → 0 = 0, 0 ↔ 1 = 0; 010: 1 ⊕ 0 = 1, 1 → 1 = 1, 1 ↔ 0 = 0; 011: 1 ⊕ 1 = 0, 0 → 1 = 1,
1 ↔ 1 = 1; 100: ¬p = 0, 0 ∨ 1 = 1, 1 → 0 = 0, 0 ↔ 0 = 1; 101: 1 ∨ 1 = 1, 1 → 0 = 0, 0 ↔ 1 = 0; 110: 0 ∨ 1 = 1,
1 → 1 = 1, 1 ↔ 0 = 0; 111: 1, 1 → 1 = 1, 1 ↔ 1 = 1 → p, q, r `00011001`, 3.

## constants-only
`1 ^ 1` (sözleşme) → sütun result, `0`, 0. `0 <-> 1 -> 0` = 0 ↔ (1 → 0) = 0 ↔ 0 = 1 → `1`, 1.
`!0 -> 0 | 1 & 0` = (¬0) → (0 ∨ (1 ∧ 0)) = 1 → 0 = 0 → `0`, 0.

## mixed-constants
`a & 1 | 0` = (a ∧ 1) ∨ 0 = a → a `01`, 1. `b -> 0` = ¬b → b `10`, 1. `x | 1` → x `11`, 2. `a & 0` → `00`, 0.
`0 -> a` → `11`, 2. `a <-> 1` = a → `01`, 1.

## expression-length
1 karakter: `a` → a `01`, 1; `1` → `1`, 1; `0` → `0`, 0.
1000 karakter: `aa` + 499 kez `&a` (2 + 998) = aa ∧ a; sütunlar a, aa (`a` önek olduğundan önce) → `0001`, 1.
1001 karakter (`aaa` + 499 kez `&a`) ve boş metin → INVALID_INPUT.

## variable-count
12 değişken: `l ^ k ^ j ^ i ^ h ^ g ^ f ^ e ^ d ^ c ^ b ^ a` → sütunlar a…l, result; 4096 satır; sonuç atamadaki 1
sayısı tekse 1 (⊕ zinciri tek/çift denetimi) → satır i'nin sonucu, i'nin ikili yazımındaki 1 sayısının 2'ye
kalanı; 4096 atamanın yarısı tek → 2048. 13 değişken (`a & … & m`) → INVALID_INPUT.

## precedence
`a | b & c` = a ∨ (b ∧ c): 000 0, 001 0, 010 0, 011 1, 1xx 1 → `00011111`, 5 ((a ∨ b) ∧ c olsaydı 100'de 0).
`a ^ b & c` = a ⊕ (b ∧ c): 0xx: b ∧ c → 0001; 1xx: tersi → 1110 → `00011110`, 4.
`a | b ^ c` = a ∨ (b ⊕ c): 0xx: 0110; 1xx: 1111 → `01101111`, 6 ((a ∨ b) ⊕ c olsaydı 111'de 0).
`a | b -> c` = (a ∨ b) → c: 000 1, 001 1, 010 0, 011 1, 100 0, 101 1, 110 0, 111 1 → `11010101`, 5
(a ∨ (b → c) olsaydı 100'de 1).
`a <-> b -> c` = a ↔ (b → c): b → c (bc 00..11) = 1101; a = 0: tersi 0010; a = 1: 1101 → `00101101`, 4.
`a -> b <-> c` = (a → b) ↔ c: a → b (ab) = 1, 1, 0, 1; abc 000: 1 ↔ 0 = 0; 001 1; 010 0; 011 1; 100: 0 ↔ 0 = 1;
101 0; 110 0; 111 1 → `01011001`, 4 (a → (b ↔ c) olsaydı 000'da 1).
`!a & b` = (¬a) ∧ b: 00 0, 01 1, 10 0, 11 0 → `0100`, 1 (¬(a ∧ b) olsaydı 1110).

## implication-right-assoc
`a -> b -> c` = a → (b → c): a = 0: 1111; a = 1: b → c = 1101 → `11111101`, 7 ((a → b) → c olsaydı 000'da 0).
`0 -> 0 -> 0` = 0 → (0 → 0) = 0 → 1 = 1 → `1`, 1 (soldan olsaydı (1) → 0 = 0).

## chained-associative
`a ^ b ^ c` (tek sayıda 1): `01101001`, 4. `a <-> b <-> c` = (a ↔ b) ↔ c: a ↔ b (ab) = 1, 0, 0, 1;
abc 000: 1 ↔ 0 = 0; 001 1; 010: 0 ↔ 0 = 1; 011 0; 100 1; 101 0; 110 0; 111 1 → `01101001`, 4.

## parentheses
`(a | b) & c`: c = 0 satırları 0; c = 1: a ∨ b → 000 0, 001 0, 010 0, 011 1, 100 0, 101 1, 110 0, 111 1 →
`00010101`, 3. `!(a & b)` → `1110`, 3. `((a))` → `01`, 1.
`(a -> b) -> c`: a → b (ab) = 1, 1, 0, 1; → c: 000 0, 001 1, 010 0, 011 1, 100: 0 → 0 = 1, 101 1, 110 0, 111 1 →
`01011101`, 5.

## double-negation
`!!a` → `01`, 1. `! ! !a` → `10`, 1. `!(!a)` → `01`, 1.

## deep-nesting
999 `!` ve `a` (1000 karakter): tek sayıda değil → ¬a → a `10`, 1. 499 `(`, `a`, 499 `)` (999 karakter) → a `01`, 1.

## repeated-variable
`a & !a` → tek sütun a, `00`, 0. `a | !a` → `11`, 2. `x -> x` → `11`, 2.

## row-order-msb
`a & !b & !c`: yalnız a = 1, b = 0, c = 0, yani satır 4 (100) → `00001000`, 1 (en anlamsız bit ilk sütunda olsaydı
satır 1).

## spacing
`a->!b` → sözleşme örneğiyle aynı: a, b `1110`, 3. `a<->b` → `1001`, 2.
`p   &   !   q` = p ∧ ¬q → pq 10'da 1 → `0010`, 1.

## variable-name-forms
`x_1 ^ v9z`: sütunlar v9z, x_1 (`v` U+0076 < `x` U+0078) → `0110`, 2.
`abcdefghijklmnopqrstuvwxyz_0123456789abc | !b` (40 karakterlik ad A): sütunlar A, b (`a` < `b`); A ∨ ¬b →
00 1, 01 0, 10 1, 11 1 → `1011`, 3.

## variable-name-order
`b & a` → sütunlar a, b → `0001`, 1.
`!(b | a_ | aa | a | !a1)` = ¬b ∧ ¬a_ ∧ ¬aa ∧ ¬a ∧ a1. Kod noktası sırası: `a` (önek), `a1` (`1` U+0031), `a_` (U+005F),
`aa` (U+0061), `b` → sütunlar a, a1, a_, aa, b; tek doğru atama 01000 = satır 8 → 32 satırlık dizide yalnız
8. konum 1, 1.
'''


def TT(adlar, bitler):
    k = len(adlar)
    satirlar = [[str((i >> (k - 1 - j)) & 1) for j in range(k)] + [bitler[i]] for i in range(2 ** k)]
    assert len(bitler) == 2 ** k
    return {"table": {"columns": list(adlar) + ["result"], "rows": satirlar}, "true_count": bitler.count("1")}


def basari(kimlik, case, covers, oracle, ifade, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"expression": ifade},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


ON_IKI = "abcdefghijkl"
PARITE = "".join(str(bin(i).count("1") % 2) for i in range(4096))
UZUN_AD = "abcdefghijklmnopqrstuvwxyz_0123456789abc"
assert len(UZUN_AD) == 40
UZUN_1000 = "aa" + "&a" * 499
UZUN_1001 = "aaa" + "&a" * 499
DERIN_DEGIL = "!" * 999 + "a"
DERIN_PARANTEZ = "(" * 499 + "a" + ")" * 499
assert len(UZUN_1000) == 1000 and len(UZUN_1001) == 1001 and len(DERIN_DEGIL) == 1000 and len(DERIN_PARANTEZ) == 999

VEKTORLER = [
    basari("ornek", "typical", ["variables-operators"], "variables-operators", "a -> !b", TT("ab", "1110")),
    basari("all-operators", "typical", ["precedence", "variables-operators"], "variables-operators",
           "!p & q ^ r | p -> q <-> r", TT("pqr", "00011001")),
    basari("ornek-constants", "typical", ["constants-only"], "constants-only", "1 ^ 1", TT("", "0")),
    basari("constants-iff-imp", "typical", ["constants-only", "precedence"], "constants-only", "0 <-> 1 -> 0",
           TT("", "1")),
    basari("constants-all-levels", "typical", ["constants-only", "precedence"], "constants-only",
           "!0 -> 0 | 1 & 0", TT("", "0")),
    basari("mixed-identity", "typical", ["mixed-constants"], "mixed-constants", "a & 1 | 0", TT("a", "01")),
    basari("mixed-imp-zero", "typical", ["mixed-constants"], "mixed-constants", "b -> 0", TT("b", "10")),
    basari("mixed-or-one", "typical", ["mixed-constants"], "mixed-constants", "x | 1", TT("x", "11")),
    basari("mixed-and-zero", "typical", ["mixed-constants"], "mixed-constants", "a & 0", TT("a", "00")),
    basari("mixed-zero-imp", "typical", ["mixed-constants"], "mixed-constants", "0 -> a", TT("a", "11")),
    basari("mixed-iff-one", "typical", ["mixed-constants"], "mixed-constants", "a <-> 1", TT("a", "01")),
    # sınırlar
    basari("length-1-variable", "boundary", ["expression-length", "variable-count"], "expression-length", "a",
           TT("a", "01")),
    basari("length-1-one", "boundary", ["expression-length", "variable-count"], "expression-length", "1",
           TT("", "1")),
    basari("length-1-zero", "boundary", ["expression-length"], "expression-length", "0", TT("", "0")),
    basari("length-1000", "boundary", ["expression-length", "variable-name-order"], "expression-length", UZUN_1000,
           TT(["a", "aa"], "0001")),
    basari("variables-12", "boundary", ["variable-count"], "variable-count", " ^ ".join(reversed(ON_IKI)),
           TT(ON_IKI, PARITE)),
    # uçlar
    basari("prec-and-over-or", "edge", ["precedence"], "precedence", "a | b & c", TT("abc", "00011111")),
    basari("prec-and-over-xor", "edge", ["precedence"], "precedence", "a ^ b & c", TT("abc", "00011110")),
    basari("prec-xor-over-or", "edge", ["precedence"], "precedence", "a | b ^ c", TT("abc", "01101111")),
    basari("prec-or-over-imp", "edge", ["precedence"], "precedence", "a | b -> c", TT("abc", "11010101")),
    basari("prec-imp-over-iff", "edge", ["precedence"], "precedence", "a <-> b -> c", TT("abc", "00101101")),
    basari("prec-imp-over-iff-left", "edge", ["precedence"], "precedence", "a -> b <-> c", TT("abc", "01011001")),
    basari("prec-not-over-and", "edge", ["precedence"], "precedence", "!a & b", TT("ab", "0100")),
    basari("imp-right-assoc", "edge", ["implication-right-assoc"], "implication-right-assoc", "a -> b -> c",
           TT("abc", "11111101")),
    basari("imp-right-assoc-constants", "edge", ["constants-only", "implication-right-assoc"],
           "implication-right-assoc", "0 -> 0 -> 0", TT("", "1")),
    basari("xor-chain", "edge", ["chained-associative"], "chained-associative", "a ^ b ^ c", TT("abc", "01101001")),
    basari("iff-chain", "edge", ["chained-associative"], "chained-associative", "a <-> b <-> c",
           TT("abc", "01101001")),
    basari("paren-or-and", "edge", ["parentheses"], "parentheses", "(a | b) & c", TT("abc", "00010101")),
    basari("paren-not-and", "edge", ["parentheses"], "parentheses", "!(a & b)", TT("ab", "1110")),
    basari("paren-double", "edge", ["parentheses"], "parentheses", "((a))", TT("a", "01")),
    basari("paren-imp-left", "edge", ["parentheses"], "parentheses", "(a -> b) -> c", TT("abc", "01011101")),
    basari("double-not", "edge", ["double-negation"], "double-negation", "!!a", TT("a", "01")),
    basari("triple-not-spaced", "edge", ["double-negation", "spacing"], "double-negation", "! ! !a", TT("a", "10")),
    basari("not-paren-not", "edge", ["double-negation", "parentheses"], "double-negation", "!(!a)", TT("a", "01")),
    basari("deep-not-1000", "edge", ["deep-nesting", "expression-length"], "deep-nesting", DERIN_DEGIL,
           TT("a", "10")),
    basari("deep-paren-499", "edge", ["deep-nesting", "parentheses"], "deep-nesting", DERIN_PARANTEZ, TT("a", "01")),
    basari("contradiction", "edge", ["repeated-variable"], "repeated-variable", "a & !a", TT("a", "00")),
    basari("tautology", "edge", ["repeated-variable"], "repeated-variable", "a | !a", TT("a", "11")),
    basari("self-implication", "edge", ["repeated-variable"], "repeated-variable", "x -> x", TT("x", "11")),
    basari("row-order-msb", "edge", ["row-order-msb"], "row-order-msb", "a & !b & !c", TT("abc", "00001000")),
    basari("no-spaces", "edge", ["spacing"], "spacing", "a->!b", TT("ab", "1110")),
    basari("no-spaces-iff", "edge", ["spacing"], "spacing", "a<->b", TT("ab", "1001")),
    basari("many-spaces", "edge", ["row-order-msb", "spacing"], "spacing", "p   &   !   q", TT("pq", "0010")),
    basari("name-digit-underscore", "edge", ["variable-name-forms", "variable-name-order"], "variable-name-forms",
           "x_1 ^ v9z", TT(["v9z", "x_1"], "0110")),
    basari("name-long", "edge", ["variable-name-forms"], "variable-name-forms", UZUN_AD + " | !b",
           TT([UZUN_AD, "b"], "1011")),
    basari("order-not-appearance", "edge", ["variable-name-order"], "variable-name-order", "b & a",
           TT("ab", "0001")),
    basari("order-code-point", "edge", ["variable-name-order"], "variable-name-order", "!(b | a_ | aa | a | !a1)",
           TT(["a", "a1", "a_", "aa", "b"], "0" * 8 + "1" + "0" * 23)),
    # sözleşmedeki geçersizler
    gecersiz("dangling-and", {"expression": "a &"}),
    gecersiz("unclosed-paren", {"expression": "(a"}),
    gecersiz("uppercase", {"expression": "A & b"}),
    gecersiz("variables-13", {"expression": " & ".join("abcdefghijklm")}, ["variable-count"]),
    # sözdizimi
    gecersiz("empty-parens", {"expression": "()"}),
    gecersiz("empty-parens-operand", {"expression": "a & ()"}),
    gecersiz("extra-close", {"expression": "a)"}),
    gecersiz("reversed-parens", {"expression": ")a("}),
    gecersiz("two-operands", {"expression": "a b"}),
    gecersiz("double-operator", {"expression": "a & & b"}),
    gecersiz("double-or-symbol", {"expression": "a || b"}),
    gecersiz("only-not", {"expression": "!"}),
    gecersiz("postfix-not", {"expression": "a !"}),
    gecersiz("binary-not", {"expression": "a ! b"}),
    gecersiz("leading-imp", {"expression": "-> a"}),
    gecersiz("trailing-iff", {"expression": "a <->"}),
    gecersiz("split-arrow", {"expression": "a - > b"}),
    gecersiz("left-arrow", {"expression": "a <- b"}),
    gecersiz("fat-arrow", {"expression": "a => b"}),
    gecersiz("equals", {"expression": "a = b"}),
    gecersiz("comma", {"expression": "a, b"}),
    gecersiz("constant-10", {"expression": "10"}),
    gecersiz("constant-2", {"expression": "2"}),
    gecersiz("digit-then-letter", {"expression": "1a"}),
    gecersiz("underscore-start", {"expression": "_a"}),
    gecersiz("non-ascii-letter", {"expression": "ç & a"}),
    gecersiz("tab-between", {"expression": "a\t& b"}),
    gecersiz("nbsp-between", {"expression": "a\u00a0& b"}),
    gecersiz("newline-between", {"expression": "a\n& b"}),
    gecersiz("only-spaces", {"expression": "   "}),
    gecersiz("empty-expression", {"expression": ""}, ["expression-length"]),
    gecersiz("length-1001", {"expression": UZUN_1001}, ["expression-length"]),
    # şema
    gecersiz("expression-missing", {}),
    gecersiz("expression-number", {"expression": 1}),
    gecersiz("expression-null", {"expression": None}),
    gecersiz("expression-array", {"expression": ["a"]}),
    gecersiz("extra-field", {"expression": "a", "format": "csv"}),
]
