AD = "faq-match"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Match a question to the most similar entry of an FAQ list by Jaccard similarity of Unicode letter/number "
            "word sets (casefolded) and return its answer when the score reaches min_score; ties go to the first entry.")
MIN_DESENI = "^(0|1|0\\.[0-9]{1,6})$"
GOVDE = (
    "Soruyu sık sorulan sorular (SSS) listesindeki en benzer soruyla eşleştirir ve onun yanıtını verir. Jaccard "
    "benzerliği (P. Jaccard 1901) sözcük kümeleri üzerinde; yanıt üretmez, yalnız listedeki yanıtı seçer.\n\n"
    "Girdi: `question` (metin), `faq` (1–500 öğe; her öğe `{\"question\": metin, \"answer\": metin}`; sorular "
    "1–1000, yanıtlar 1–5000 karakter), `min_score` (`0`, `1` ya da `0\\.[0-9]{1,6}` biçiminde ondalık metin); hepsi "
    "zorunlu, başka alan yok.\n\n"
    "Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun "
    "kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil). "
    "Her soru yinelenmesiz sözcük kümesine çevrilir. Benzerlik = |A ∩ B| ÷ |A ∪ B| (kesin kesir); iki küme de boşsa "
    "0.\n\n"
    "En yüksek benzerlikli öğe seçilir (eşitlikte listede önce gelen); benzerliği `min_score`'dan küçükse ya da 0 "
    "ise eşleşme yoktur. `score`: seçilen benzerliğin 6 ondalık basamağa yarım yukarı yuvarlanmış yazımı "
    "(⌊x·10⁶ + ½⌋ / 10⁶, ör. `0.666667`); eşleşme yoksa en yüksek benzerliğin aynı yazımı.\n\n"
    "Çıktı: `matched` (mantıksal), `index` (0'dan sayılan sıra ya da null), `question` ve `answer` (seçilen öğenin "
    "metinleri aynen ya da null), `score` (metin).\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["question", "faq", "min_score"],
    "description": "Soru, SSS listesi (1–500 öğe) ve en küçük benzerlik eşiği (ondalık metin, 0–1).",
    "properties": {
        "question": {"type": "string"},
        "faq": {"type": "array", "minItems": 1, "maxItems": 500, "items": {
            "type": "object", "additionalProperties": False, "required": ["question", "answer"],
            "properties": {"question": {"type": "string", "minLength": 1, "maxLength": 1000},
                           "answer": {"type": "string", "minLength": 1, "maxLength": 5000}}}},
        "min_score": {"type": "string", "pattern": MIN_DESENI,
                      "description": "`0`, `1` ya da `0.` ve 1–6 basamak; kesin ondalık olarak karşılaştırılır."},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["matched", "index", "question", "answer", "score"],
    "description": "Eşleşme varsa seçilen öğe; yoksa index, question, answer null. score 6 basamaklı ondalık metin.",
    "properties": {
        "matched": {"type": "boolean"},
        "index": {"type": ["integer", "null"], "minimum": 0, "maximum": 499},
        "question": {"type": ["string", "null"]},
        "answer": {"type": ["string", "null"]},
        "score": {"type": "string", "pattern": "^(0\\.[0-9]{6}|1\\.000000)$"},
    },
}
BOLUMLER = ["below-min-score", "match", "zero-similarity"]
SINIRLAR = ["faq-size", "min-score-equal", "min-score-format", "min-score-one", "min-score-zero", "text-lengths"]
UCLAR = ["casefold", "duplicate-words", "no-words-question", "score-rounding", "tie-first", "token-split"]
KAPSAM = {
    "match": "En yüksek benzerlik eşiğe ulaşır: öğe sırası, soru ve yanıt aynen döner (sözleşme örneği dahil).",
    "below-min-score": "En yüksek benzerlik eşiğin altında: matched false, üç alan null, score en yüksek benzerlik.",
    "zero-similarity": "Ortak sözcük yok: benzerlik 0, eşik `0` olsa da eşleşme yok, score `0.000000`.",
    "min-score-equal": "Benzerlik eşiğe eşit (1/2 ile `0.5`, 1/3 ile `0.333333`) eşleşir; eşik bir milyonda bir "
                       "büyükse (`0.500001`, `0.333334`) eşleşmez. Karşılaştırma kesin kesirle.",
    "min-score-zero": "Eşik `0`: sıfırdan büyük benzerlik eşleşir, 0 eşleşmez.",
    "min-score-one": "Eşik `1`: yalnız aynı sözcük kümesi eşleşir; 2/3 eşleşmez.",
    "min-score-format": "`0.000001` (6 basamak) geçerli; 7 basamak, `1.0`, `1.5`, `0,5`, `.5`, `00.5`, `-0.5`, "
                        "boş metin ve sayı türü INVALID_INPUT.",
    "faq-size": "1 ve 500 öğe geçerli; 0 ve 501 öğe INVALID_INPUT.",
    "text-lengths": "SSS sorusu 1 ve 1000, yanıtı 1 ve 5000 karakter geçerli; 0, 1001, 0, 5001 INVALID_INPUT.",
    "tie-first": "Eşit benzerlikte (ayrı kümelerle 1/3, ya da aynı soru iki kez) listede önce gelen seçilir.",
    "no-words-question": "Harf ve rakam içermeyen soru boş kümedir: benzerlik 0 (iki küme boşsa da 0).",
    "casefold": "`casefold`: ß → ss, ﬁ → fi, ς ve Σ → σ eşleşir; İ → i̇ (U+0307 ile) `izmir` ile, I → i `ısparta` "
                "ile eşleşmez.",
    "token-split": "Tire, alt çizgi, kesme, emoji ve birleşen işaret (Mn) sözcük ayırır; harf ve rakam bitişik tek "
                   "sözcük; No (², ½) ve Nl (Ⅻ) sözcüğe dahil; Han ve Katakana bitişik tek sözcük; ön birleşik `é` "
                   "harftir.",
    "duplicate-words": "Yinelenen sözcük kümede bir kez sayılır.",
    "score-rounding": "6 basamak yarım yukarı: 1/128 → `0.007813`, 5/128 → `0.039063` (yarımda yukarı), 2/3 → "
                      "`0.666667`, 2/7 → `0.285714`, 3/7 → `0.428571`, 1 → `1.000000`.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "faq-empty"
OGRETI = ("Her soru harf ve rakam dizilerine bölünüp casefold ile yinelenmesiz sözcük kümesine çevrilir; benzerlik "
          "ortak sözcük sayısının birleşimdeki sözcük sayısına oranıdır. En yüksek oranlı ilk öğe seçilir; oran "
          "eşikten küçük ya da 0 ise eşleşme yoktur, puan yine de 6 basamakla yazılır.")
KAYNAK = ("Kaynak: Jaccard benzerliği (P. Jaccard 1901, Bulletin de la Société Vaudoise des Sciences Naturelles 37); "
          "özgün uygulama. Sözcükleme Unicode 15.0.0 genel kategorileri ve Python 3.12 `str.casefold()` ile. Beklenen "
          "sonuçlar beceri koşusundan önce elle, kümeler tek tek yazılarak hesaplandı; kesirler ve yuvarlama "
          "karalamada sözleşme metninden ayrı yazılmış küçük bir karşı sayıcıyla denetlendi (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her soru için sözcük kümesi (casefold sonrası) yazıldı; benzerlik = |A ∩ B| / |A ∪ B|;
score = ⌊x·10⁶ + ½⌋ / 10⁶ altı basamakla. "Eşleşme yok" satırlarında index, question, answer null.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor; vektöre konmadı):
- "sorular 1–1000 karakter" yalnız `faq` öğelerinin sorularına uygulandı (madde `faq` maddesidir); üst düzey
  `question` için uzunluk sınırı şemaya konmadı. Boş ya da 1000 karakterden uzun üst düzey soru sınanmadı.
- "Karakter" Unicode kod noktası sayılır; uzunluk sınırları ASCII metinle sınandı.

## match
Sözleşme örneği: A = {şifremi, nasıl, değiştiririm}; öğe 0 B = {şifre, nasıl, değiştirilir}: ∩ {nasıl} = 1,
∪ = 5 → 0,2; öğe 1 aynı küme → 1. Eşik 0,5 → index 1, `1.000000`.
`How do I reset my password?` → A = {how, do, i, reset, my, password} (6). Öğe 0 `How to change my email` →
{how, to, change, my, email}: ∩ 2, ∪ 9 → 2/9. Öğe 1 `Reset password steps` → {reset, password, steps}: ∩ 2, ∪ 7
→ 2/7 = 0,285714285… Öğe 2 `Delete account` → 0. En yüksek 2/7 ≥ 0,25 → index 1, yanıt aynen
(`  Ayarlar > Güvenlik\n2. adım  `), score ⌊285714,28 + 0,5⌋ = 285714 → `0.285714`.

## below-min-score
Aynı girdi, eşik `0.3`: 2/7 = 0,2857 < 0,3 → eşleşme yok, `0.285714`.

## zero-similarity
`billing invoice` → {billing, invoice}; `How to log in` → {how, to, log, in}: ∩ 0 → 0. Eşik `0` → benzerlik 0
olduğu için eşleşme yok, `0.000000`.

## min-score-equal
`red apple` {red, apple} ile `Red` {red}: ∩ 1, ∪ 2 → 1/2. Eşik `0.5` → 1/2 küçük değil → eşleşir, `0.500000`.
Eşik `0.500001` → 0,5 < 0,500001 → eşleşme yok, `0.500000`.
`alpha beta` ile `alpha gamma`: ∩ 1, ∪ 3 → 1/3 = 0,333333… Eşik `0.333333` → 1/3 > 0,333333 → eşleşir;
eşik `0.333334` → eşleşmez. İkisinde score `0.333333`.

## min-score-zero
`tea` {tea} ile `coffee or tea` {coffee, or, tea}: 1/3 > 0, eşik `0` → eşleşir, index 0, `0.333333`.
(Benzerlik 0 ile eşik `0`: zero-similarity.)

## min-score-one
`Open hours?` {open, hours}; öğe 0 `open HOURS` {open, hours} → 1; öğe 1 `open hours today` → 2/3. Eşik `1` →
index 0, `1.000000`. `open hours` ile yalnız `open hours today`: 2/3 < 1 → eşleşme yok,
⌊666666,67 + 0,5⌋ = 666667 → `0.666667`.

## min-score-format
Eşik `0.000001` (altı basamak): `x` {x} ile `x y` {x, y} → 1/2 ≥ 0,000001 → eşleşir, `0.500000`.

## faq-size
500 öğe: öğe i sorusu `k{i} ortak`, yanıtı `a{i}` (i = 0…499). Soru `k499 ortak`: i ≠ 499 için {k499, ortak} ile
{ki, ortak} → 1/3; i = 499 → 1. Eşik `0.5` → index 499, yanıt `a499`, `1.000000`.
1 öğe: min-score-zero vektörü (tek öğe, index 0).

## text-lengths
`faq` = [{1000 × `x`, 5000 × `y`}, {`q`, `z`}]. Soru 1000 × `x` (tek sözcük) → öğe 0 aynı küme 1, öğe 1 0 →
index 0, yanıt 5000 × `y`, eşik `1` → `1.000000`. Soru `q` → öğe 0 0, öğe 1 1 → index 1, yanıt `z`, `1.000000`.

## tie-first
`a b` {a, b}; öğe 0 `a c` → ∩ 1, ∪ 3 → 1/3; öğe 1 `b d` → 1/3; öğe 2 `a b c d e f` → ∩ 2, ∪ 6 → 1/3. Üçü eşit,
eşik `0.3` → ilk öğe, index 0, yanıt `first`, `0.333333`.
`Kargo ne zaman gelir` ile iki öğe `Kargo ne zaman gelir` (`ilk`) ve `kargo ne zaman gelir?` (`ikinci`): ikisi de 1
→ index 0, yanıt `ilk`, eşik `1`.

## no-words-question
`?!… ¿¡ — 🙂` harf ya da rakam içermez → A = ∅. Öğe 0 `What?` {what} → 0/1 = 0; öğe 1 `!!!` → iki küme boş → 0.
Eşik `0` → eşleşme yok, `0.000000`. `hello` ile tek öğe `???` (B = ∅) → 0/1 = 0 → eşleşme yok, `0.000000`.

## casefold
Soru `STRASSE ﬁle ΟΔΟΣ İzmir ısparta` → {strasse, file, οδοσ, i̇zmir (i + U+0307), ısparta};
öğe `straße FILE οδος izmir ISPARTA` → {strasse, file, οδοσ, izmir, isparta}. ∩ = {strasse, file, οδοσ} = 3,
∪ = 7 → 3/7 = 0,428571428… → `0.428571`; eşik `0.4` → eşleşir, index 0.

## token-split
Soru `e-mail_address don't cafe` + U+0301 + ` x²½Ⅻ abc123 日本語テキスト 🙂ok` → {e, mail, address, don, t, cafe,
x²½ⅻ, abc123, 日本語テキスト, ok} (10). Öğe `e mail address don t cafe x²½ⅻ abc123 日本語テキスト ok` aynı 10
sözcük → 1, eşik `1` → index 0, yanıt `split`, `1.000000`.
Soru `cafe` + U+0301 → {cafe}; öğe 0 `café` (ön birleşik é, Ll) → {café}: 0; öğe 1 `cafe` → 1 → index 1, yanıt `dec`.

## duplicate-words
`the the the cat` → {the, cat}; `the cat sat` → {the, cat, sat}: ∩ 2, ∪ 3 → 2/3 → `0.666667`; eşik `0.6` → eşleşir.

## score-rounding
Öğe sorusu `w1 w2 … w128` (128 sözcük, 531 karakter). Soru `w1` → ∩ 1, ∪ 128 → 1/128 = 0,0078125 →
⌊7812,5 + 0,5⌋ = 7813 → `0.007813` (çifte yuvarlama 0.007812 verirdi); eşik `0` → eşleşir.
Soru `w1 w2 w3 w4 w5` → 5/128 = 0,0390625 → ⌊39062,5 + 0,5⌋ = 39063 → `0.039063`; eşik `0.04` → 0,0390625 < 0,04
→ eşleşme yok.
'''


def F(soru, ogeler, esik):
    return {"question": soru, "faq": [{"question": q, "answer": a} for q, a in ogeler], "min_score": esik}


def E(index, soru, yanit, score):
    return {"matched": True, "index": index, "question": soru, "answer": yanit, "score": score}


def Y(score):
    return {"matched": False, "index": None, "question": None, "answer": None, "score": score}


def basari(kimlik, case, covers, oracle, girdi, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


ORNEK_SSS = [("Şifre nasıl değiştirilir?", "Ayarlar > Güvenlik."), ("Şifremi nasıl değiştiririm", "Profil > Şifre.")]
RESET_SSS = [("How to change my email", "E-posta: Ayarlar > Hesap"),
             ("Reset password steps", "  Ayarlar > Güvenlik\n2. adım  "), ("Delete account", "Hesap silme")]
UZUN_SSS = [("x" * 1000, "y" * 5000), ("q", "z")]
W128 = " ".join(f"w{i}" for i in range(1, 129))
TEK = [("a", "b")]

VEKTORLER = [
    basari("ornek", "typical", ["match"], "match", F("Şifremi nasıl değiştiririm?", ORNEK_SSS, "0.5"),
           E(1, "Şifremi nasıl değiştiririm", "Profil > Şifre.", "1.000000")),
    basari("partial-match", "typical", ["match", "score-rounding"], "match",
           F("How do I reset my password?", RESET_SSS, "0.25"),
           E(1, "Reset password steps", "  Ayarlar > Güvenlik\n2. adım  ", "0.285714")),
    basari("below-min-score", "typical", ["below-min-score"], "below-min-score",
           F("How do I reset my password?", RESET_SSS, "0.3"), Y("0.285714")),
    basari("zero-similarity", "typical", ["min-score-zero", "zero-similarity"], "zero-similarity",
           F("billing invoice", [("How to log in", "Giriş sayfası")], "0"), Y("0.000000")),
    # sınırlar
    basari("min-equal-half", "boundary", ["min-score-equal"], "min-score-equal",
           F("red apple", [("Red", "kırmızı")], "0.5"), E(0, "Red", "kırmızı", "0.500000")),
    basari("min-above-half", "boundary", ["below-min-score", "min-score-equal"], "min-score-equal",
           F("red apple", [("Red", "kırmızı")], "0.500001"), Y("0.500000")),
    basari("min-equal-third", "boundary", ["min-score-equal", "score-rounding"], "min-score-equal",
           F("alpha beta", [("alpha gamma", "g")], "0.333333"), E(0, "alpha gamma", "g", "0.333333")),
    basari("min-above-third", "boundary", ["min-score-equal"], "min-score-equal",
           F("alpha beta", [("alpha gamma", "g")], "0.333334"), Y("0.333333")),
    basari("min-zero-match", "boundary", ["faq-size", "min-score-zero"], "min-score-zero",
           F("tea", [("coffee or tea", "T")], "0"), E(0, "coffee or tea", "T", "0.333333")),
    basari("min-one-match", "boundary", ["min-score-one"], "min-score-one",
           F("Open hours?", [("open HOURS", "09:00-17:00"), ("open hours today", "x")], "1"),
           E(0, "open HOURS", "09:00-17:00", "1.000000")),
    basari("min-one-miss", "boundary", ["min-score-one", "score-rounding"], "min-score-one",
           F("open hours", [("open hours today", "x")], "1"), Y("0.666667")),
    basari("min-six-digits", "boundary", ["min-score-format"], "min-score-format",
           F("x", [("x y", "xy")], "0.000001"), E(0, "x y", "xy", "0.500000")),
    basari("faq-500", "boundary", ["faq-size"], "faq-size",
           F("k499 ortak", [(f"k{i} ortak", f"a{i}") for i in range(500)], "0.5"),
           E(499, "k499 ortak", "a499", "1.000000")),
    basari("text-max", "boundary", ["text-lengths"], "text-lengths", F("x" * 1000, UZUN_SSS, "1"),
           E(0, "x" * 1000, "y" * 5000, "1.000000")),
    basari("text-min", "boundary", ["text-lengths"], "text-lengths", F("q", UZUN_SSS, "1"),
           E(1, "q", "z", "1.000000")),
    # uçlar
    basari("tie-first", "edge", ["score-rounding", "tie-first"], "tie-first",
           F("a b", [("a c", "first"), ("b d", "second"), ("a b c d e f", "third")], "0.3"),
           E(0, "a c", "first", "0.333333")),
    basari("tie-duplicate-question", "edge", ["tie-first"], "tie-first",
           F("Kargo ne zaman gelir", [("Kargo ne zaman gelir", "ilk"), ("kargo ne zaman gelir?", "ikinci")], "1"),
           E(0, "Kargo ne zaman gelir", "ilk", "1.000000")),
    basari("no-words-question", "edge", ["no-words-question"], "no-words-question",
           F("?!… ¿¡ — \U0001F642", [("What?", "x"), ("!!!", "y")], "0"), Y("0.000000")),
    basari("no-words-faq-question", "edge", ["no-words-question"], "no-words-question",
           F("hello", [("???", "x")], "0"), Y("0.000000")),
    basari("casefold", "edge", ["casefold", "score-rounding"], "casefold",
           F("STRASSE \ufb01le ΟΔΟΣ İzmir ısparta", [("straße FILE οδος izmir ISPARTA", "cf")], "0.4"),
           E(0, "straße FILE οδος izmir ISPARTA", "cf", "0.428571")),
    basari("token-split", "edge", ["token-split"], "token-split",
           F("e-mail_address don't cafe\u0301 x²½\u216b abc123 日本語テキスト \U0001F642ok",
             [("e mail address don t cafe x²½\u217b abc123 日本語テキスト ok", "split")], "1"),
           E(0, "e mail address don t cafe x²½\u217b abc123 日本語テキスト ok", "split", "1.000000")),
    basari("combining-mark-splits", "edge", ["token-split"], "token-split",
           F("cafe\u0301", [("café", "pre"), ("cafe", "dec")], "1"), E(1, "cafe", "dec", "1.000000")),
    basari("duplicate-words", "edge", ["duplicate-words", "score-rounding"], "duplicate-words",
           F("the the the cat", [("the cat sat", "d")], "0.6"), E(0, "the cat sat", "d", "0.666667")),
    basari("round-half-up-1-128", "edge", ["min-score-zero", "score-rounding"], "score-rounding",
           F("w1", [(W128, "w")], "0"), E(0, W128, "w", "0.007813")),
    basari("round-half-up-5-128", "edge", ["below-min-score", "score-rounding"], "score-rounding",
           F("w1 w2 w3 w4 w5", [(W128, "w")], "0.04"), Y("0.039063")),
    # sözleşmedeki geçersizler
    gecersiz("faq-empty", F("a", [], "0.5"), ["faq-size"]),
    gecersiz("min-score-1.5", F("a", TEK, "1.5"), ["min-score-format"]),
    gecersiz("min-score-comma", F("a", TEK, "0,5"), ["min-score-format"]),
    # eşik biçimi
    gecersiz("min-score-seven-digits", F("a", TEK, "0.0000001"), ["min-score-format"]),
    gecersiz("min-score-1.0", F("a", TEK, "1.0"), ["min-score-format"]),
    gecersiz("min-score-1.000000", F("a", TEK, "1.000000"), ["min-score-format"]),
    gecersiz("min-score-leading-dot", F("a", TEK, ".5"), ["min-score-format"]),
    gecersiz("min-score-leading-zero", F("a", TEK, "00.5"), ["min-score-format"]),
    gecersiz("min-score-negative", F("a", TEK, "-0.5"), ["min-score-format"]),
    gecersiz("min-score-trailing-dot", F("a", TEK, "0."), ["min-score-format"]),
    gecersiz("min-score-space", F("a", TEK, "0.5 "), ["min-score-format"]),
    gecersiz("min-score-empty", F("a", TEK, ""), ["min-score-format"]),
    gecersiz("min-score-number", F("a", TEK, 0.5), ["min-score-format"]),
    # liste ve uzunluklar
    gecersiz("faq-501", F("k", [(f"k{i}", "a") for i in range(501)], "0"), ["faq-size"]),
    gecersiz("faq-question-empty", F("a", [("", "b")], "0"), ["text-lengths"]),
    gecersiz("faq-question-1001", F("a", [("x" * 1001, "b")], "0"), ["text-lengths"]),
    gecersiz("faq-answer-empty", F("a", [("a", "")], "0"), ["text-lengths"]),
    gecersiz("faq-answer-5001", F("a", [("a", "y" * 5001)], "0"), ["text-lengths"]),
    # şema
    gecersiz("faq-item-extra-field", {"question": "a", "faq": [{"question": "a", "answer": "b", "id": "1"}],
                                      "min_score": "0"}),
    gecersiz("faq-item-missing-answer", {"question": "a", "faq": [{"question": "a"}], "min_score": "0"}),
    gecersiz("faq-item-answer-number", {"question": "a", "faq": [{"question": "a", "answer": 1}], "min_score": "0"}),
    gecersiz("faq-item-not-object", {"question": "a", "faq": ["a"], "min_score": "0"}),
    gecersiz("faq-not-array", {"question": "a", "faq": {"question": "a", "answer": "b"}, "min_score": "0"}),
    gecersiz("question-number", F(5, TEK, "0")),
    gecersiz("question-null", F(None, TEK, "0")),
    gecersiz("missing-question", {"faq": [{"question": "a", "answer": "b"}], "min_score": "0"}),
    gecersiz("missing-faq", {"question": "a", "min_score": "0"}),
    gecersiz("missing-min-score", {"question": "a", "faq": [{"question": "a", "answer": "b"}]}),
    gecersiz("extra-field", {**F("a", TEK, "0"), "lang": "tr"}),
]
