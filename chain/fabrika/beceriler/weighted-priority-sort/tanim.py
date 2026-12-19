AD = "weighted-priority-sort"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Rank items by the exact weighted sum of their criterion scores (simple additive weighting) with "
            "decimal-string weights and scores; ties keep input order and share the same competition rank.")
GOVDE = (
    "Öğeleri ölçütlere verilen ağırlıklarla toplanan puana göre sıralar (ağırlıklı toplam, basit toplamlı "
    "ağırlıklandırma, SAW). Hesap kesindir: ondalık, yuvarlamasız.\n\n"
    "Girdi: `items` (1–1000 öğe; her öğe `id` ve `scores` taşır) ve `weights` (ölçüt adından ağırlığa); ikisi de "
    "zorunlu, başka alan yok.\n\n"
    "Ondalık metin: `-?[0-9]{1,15}(\\.[0-9]{1,8})?` (ör. `3`, `-0.25`, `12.50`); `-0` geçerlidir ve 0'dır. Puan ve "
    "ağırlık JSON sayısı değil, bu biçimde metindir.\n\n"
    "`weights` 1–20 ölçüt; ölçüt adı 1–100 karakter. `id` 1–100 karakter ve öğeler arasında benzersiz. Her öğenin "
    "`scores` anahtarları `weights` anahtarlarıyla birebir aynı olmalıdır (eksik ya da fazla ölçüt geçersiz).\n\n"
    "Toplam(öğe) = Σ ağırlık × puan, kesin ondalık aritmetikle. `total` kesin değerdir: kesirli kısmın sondaki "
    "sıfırları ve gereksiz nokta atılır; sıfır `0` yazılır (`-0` yok); eksi değer `-` ile başlar (ör. `2.5`, `-3`, "
    "`0.125`).\n\n"
    "Sıra: toplama göre büyükten küçüğe, eşitlikte `items` sırası. `rank` = 1 + toplamı kesin olarak daha büyük öğe "
    "sayısı (eşitler aynı sırayı alır: 1, 2, 2, 4).\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
ONDALIK = {"type": "string", "pattern": "^-?[0-9]{1,15}(\\.[0-9]{1,8})?$"}
OLCUTLER = {"type": "object", "minProperties": 1, "maxProperties": 20,
            "propertyNames": {"minLength": 1, "maxLength": 100}, "additionalProperties": ONDALIK}
KIMLIK = {"type": "string", "minLength": 1, "maxLength": 100}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["items", "weights"],
    "description": ("Öğeler (1–1000; id 1–100 karakter, benzersiz) ve ölçüt ağırlıkları (1–20 ölçüt, ad 1–100 "
                    "karakter). Puan ve ağırlık ondalık metindir (en çok 15 tam, 8 kesir basamağı; -0 sıfırdır). "
                    "id benzersizliği ve scores anahtarlarının weights anahtarlarıyla birebir aynılığı paket içinde "
                    "denetlenir."),
    "properties": {
        "items": {"type": "array", "minItems": 1, "maxItems": 1000, "items": {
            "type": "object", "additionalProperties": False, "required": ["id", "scores"],
            "properties": {"id": KIMLIK, "scores": OLCUTLER}}},
        "weights": OLCUTLER,
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["ranking"],
    "description": ("Toplama göre büyükten küçüğe (eşitlikte girdi sırası) öğeler; total kesin ondalık metin "
                    "(sondaki sıfırlar yok, -0 yok), rank yarışma sırası (1, 2, 2, 4)."),
    "properties": {"ranking": {"type": "array", "minItems": 1, "maxItems": 1000, "items": {
        "type": "object", "additionalProperties": False, "required": ["id", "total", "rank"],
        "properties": {
            "id": KIMLIK,
            "total": {"type": "string", "pattern": "^(?:0|-?(?:0\\.[0-9]*[1-9]|[1-9][0-9]*(?:\\.[0-9]*[1-9])?))$"},
            "rank": {"type": "integer", "minimum": 1, "maximum": 1000}}}}},
}
BOLUMLER = ["negative-weights", "positive-weights", "single-item"]
SINIRLAR = ["criteria-count", "fraction-digits", "id-length", "integer-digits", "name-length"]
UCLAR = ["all-zero-weights", "equal-decimal-forms", "exact-arithmetic", "key-order", "negative-totals",
         "negative-zero", "numeric-order", "rank-gaps", "ties-input-order", "trailing-zeros", "zero-total"]
KAPSAM = {
    "positive-weights": "Bütün ağırlıklar pozitif, üç ölçüt, dört öğe; ayrı toplamlar.",
    "negative-weights": "Eksi ağırlık (maliyet ölçütü) toplamı düşürür (sözleşme örneği dahil).",
    "single-item": "Tek öğe: sıra 1. Boş `items` INVALID_INPUT.",
    "criteria-count": "1 ve 20 ölçüt geçerli; 0 (`{}`) ve 21 INVALID_INPUT.",
    "name-length": "100 karakterlik ölçüt adı geçerli; boş ad ve 101 karakter INVALID_INPUT.",
    "id-length": "100 karakterlik `id` geçerli; boş `id` ve 101 karakter INVALID_INPUT.",
    "integer-digits": "15 tam basamak geçerli (çarpım 30 tam basamak, kesin); 16 basamak (öndeki sıfırlar dahil) "
                      "INVALID_INPUT.",
    "fraction-digits": "8 kesir basamağı geçerli (çarpım 16 kesir basamağı, kesin); 9 kesir basamağı INVALID_INPUT.",
    "exact-arithmetic": "İkili kayan noktada eşit olmayan toplamlar kesin eşittir: 0.1+0.2 = 0.3, 0.1+0.7 = 0.8, "
                        "0.1×3 = 0.3, 1.1×0.1 = 0.11.",
    "trailing-zeros": "Sondaki sıfırlar ve gereksiz nokta atılır: 25.00 → `25`, 0.10 → `0.1`, 2.50000000 → `2.5`.",
    "negative-zero": "`-0`, `-0.00` puan ya da ağırlık 0'dır; sıfır toplam `0` yazılır, `-0` değil.",
    "zero-total": "Artı ve eksi katkılar birbirini götürür: toplam `0`.",
    "negative-totals": "Eksi toplamlar `-` ile yazılır ve sıfırın altında, büyükten küçüğe dizilir.",
    "ties-input-order": "Eşit toplamlar `items` sırasını korur (girdide ardışık olmasalar da).",
    "rank-gaps": "Yarışma sırası: eşitler aynı sırayı alır, sonraki sıra atlanır (1, 2, 2, 4; 1, 1, 3, 3, 3).",
    "numeric-order": "Karşılaştırma sayısaldır, metin değil: 100 > 10 > 9 > -2 > -10.",
    "equal-decimal-forms": "`2`, `2.0`, `02.000` aynı değer; `007.50` = `7.5`; eşit sayılır.",
    "all-zero-weights": "Bütün ağırlıklar 0: her toplam `0`, hepsi sıra 1, girdi sırası.",
    "key-order": "`scores` anahtarlarının yazılış sırası `weights`'ten farklı olabilir; küme birebir aynıysa geçerli. "
                 "Harf büyüklüğü farklı ad (`X` / `x`) ayrı ölçüttür: eşleşmezse INVALID_INPUT.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "score-comma"
OGRETI = ("Her öğenin toplamı, her ölçütte ağırlık ile puanın çarpımlarının toplamıdır; metinler kesin ondalık sayı "
          "olarak okunur, hiçbir adımda yuvarlama yapılmaz. Öğeler toplama göre büyükten küçüğe dizilir, eşitlikte "
          "girdi sırası korunur. Sıra numarası, kendisinden kesin olarak büyük toplamlı öğe sayısının bir fazlasıdır; "
          "eşitler aynı numarayı alır.")
KAYNAK = ("Ağırlıklı toplam (basit toplamlı ağırlıklandırma, SAW; Fishburn 1967, Hwang ve Yoon 1981) ve yarışma "
          "sırası (standard competition ranking, \"1224\"). Beklenen değerler beceri koşusundan önce elle, uzun çarpma "
          "ve toplama ile yazıldı. Aritmetik denetimi için ayrıca `decimal` ile hesaplayan küçük bir karşı betikle "
          "karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her öğe için Σ ağırlık × puan, kesin ondalık (uzun çarpma, basamak hizalı toplama). `total`
sondaki sıfırları ve gereksiz noktası atılarak, sıfır `0` olarak yazıldı. Sıra büyükten küçüğe, eşitlikte girdi
sırası; rank = 1 + kesin olarak büyük toplamlı öğe sayısı. Gösterim: id toplam (rank).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- "Karakter" Unicode kod noktası sayıldı; sınır vektörleri yalnız ASCII adlarla yazıldı (bayt, kod noktası ve
  UTF-16 sayımı orada aynıdır).
- Ölçüt adı ve `id` harf duyarlı, birebir karşılaştırıldı (`X` ≠ `x`).

## negative-weights
Sözleşme örneği: ağırlık etki 0.5, maliyet -1. A 0.5·8 + (-1)·2 = 4 − 2 = 2; B 0.5·6 − 0.5 = 3 − 0.5 = 2.5;
C 0.5·7 − 1.25 = 3.5 − 1.25 = 2.25 → B 2.5 (1), C 2.25 (2), A 2 (3).
`negative-weights`: fayda 1.5, maliyet -0.75. P 15 − 6 = 9; Q 6 − 9 = -3; R 9 − 3 = 6; S 0 − 1.5 = -1.5 →
P 9 (1), R 6 (2), S -1.5 (3), Q -3 (4).

## positive-weights
etki 3, aciliyet 2, risk 1. T1 12 + 10 + 1 = 23; T2 15 + 4 + 3 = 22; T3 6 + 18 + 2 = 26; T4 4.5 + 2.5 + 0 = 7 →
T3 26 (1), T1 23 (2), T2 22 (3), T4 7 (4).

## single-item
x 2; tek: 2 · (-4.5) = -9 → tek -9 (1).

## criteria-count
`criteria-20`: c01…c20 hepsi ağırlık 1. A'da c_i puanı i → 1 + 2 + … + 20 = 210. B'de hepsi 0.5 → 20 · 0.5 = 10 →
A 210 (1), B 10 (2). 21 ölçüt ve `{}` → INVALID_INPUT.

## name-length
`name-100`: ad 100 × `k`, ağırlık 2, puan 3.5 → 7 (1). 101 × `k` ve boş ad → INVALID_INPUT.

## id-length
`id-100`: x ağırlığı 1; 100 × `i` puan 1 → 1, `j` puan 2 → 2 → `j` 2 (1), 100 × `i` 1 (2).

## integer-digits
`large-precision`: a ağırlığı M = 999999999999999.99999999 = 10^15 − 10^-8.
L: M · M = 10^30 − 2·10^7 + 10^-16 = 999999999999999999999980000000.0000000000000001.
S: M · 0.00000001 = M · 10^-8 = 9999999.9999999999999999.
N: M · (−M) = -999999999999999999999980000000.0000000000000001 → L (1), S (2), N (3).
`max-integer`: y ağırlığı 1, puan 999999999999999 (15 basamak) → 999999999999999 (1); 1 → 1 (2).

## fraction-digits
`tiny-product`: a ağırlığı 0.00000001; t puan 0.00000001 → 10^-16 = 0.0000000000000001; u puan -0.00000001 →
-0.0000000000000001 → t (1), u (2).
`fraction-8`: ağırlık 1; p 0.12345678 → 0.12345678 (1); q 1.00000000 → 1 → q 1 (1), p 0.12345678 (2).

## exact-arithmetic
`exact-sum`: a 1, b 1. Z 0.1 + 0.7 = 0.8; W 0.8 + 0 = 0.8; X 0.3 + 0 = 0.3; Y 0.1 + 0.2 = 0.3 →
Z 0.8 (1), W 0.8 (1), X 0.3 (3), Y 0.3 (3). (İkili kayan noktada 0.1+0.7 < 0.8 ve 0.1+0.2 > 0.3 olurdu.)
`exact-product`: k 0.1. M 0.1 · 3 = 0.3; N 0.1 · 1.1 = 0.11 → M 0.3 (1), N 0.11 (2).

## trailing-zeros
w 2. a 2 · 12.50 = 25.00 → 25; b 2 · 0.05 = 0.10 → 0.1; c 2 · 1.25000000 = 2.50000000 → 2.5 →
a 25 (1), c 2.5 (2), b 0.1 (3).

## negative-zero
p -0, q 5. n1: 0 · 7 + 5 · (-0) = 0 → `0`; n2: 0 · (-3) + 5 · (-0.00) = 0 → `0` → n1 0 (1), n2 0 (1).

## zero-total
a 1, b -1. z 2.5 − 2.5 = 0; m 0 − 0.5 = -0.5; p 0.5 − 0 = 0.5 → p 0.5 (1), z 0 (2), m -0.5 (3).

## negative-totals
`negative-weights` (S -1.5, Q -3), `single-item` (-9), `zero-total` (-0.5), `numeric-order` (-2, -10).

## ties-input-order
`ties-rank-gaps`: s 1. D 3, A 5, B 3, C 1 → A 5 (1), D 3 (2), B 3 (2), C 1 (4).

## rank-gaps
`ties-rank-gaps` (1, 2, 2, 4) ve `equal-decimal-forms` (1, 1, 3, 3, 3).

## numeric-order
x 1. n9 9, n10 10, n100 100, n-2 -2, n-10 -10 → n100 100 (1), n10 10 (2), n9 9 (3), n-2 -2 (4), n-10 -10 (5).

## equal-decimal-forms
v 1.0. e1 2 · 1.0 = 2; e2 2.0 → 2; e3 02.000 → 2; e4 007.50 → 7.5; e5 7.5 → 7.5 →
e4 7.5 (1), e5 7.5 (1), e1 2 (3), e2 2 (3), e3 2 (3).

## all-zero-weights
a 0, b 0. k3 (9, -9), k1 (1, 100), k2 (-5, 0): hepsi 0 → k3 0 (1), k1 0 (1), k2 0 (1).

## key-order
weights {etki 2, risk -1}; A scores {risk 1, etki 4} → 8 − 1 = 7; B {etki 1, risk 0} → 2 → A 7 (1), B 2 (2).
'''


def R(*satirlar):
    return {"ranking": [{"id": i, "total": t, "rank": r} for i, t, r in satirlar]}


def G(items, weights):
    return {"items": [{"id": i, "scores": s} for i, s in items], "weights": weights}


def basari(kimlik, case, covers, oracle, girdi, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def puan(deger):
    """Taban girdide A'nın x puanı değişir."""
    return G([("A", {"x": deger})], {"x": "1"})


def agirlik(deger):
    return G([("A", {"x": "1"})], {"x": deger})


C20 = [f"c{i:02d}" for i in range(1, 21)]
K100, K101 = "k" * 100, "k" * 101
I100, I101 = "i" * 100, "i" * 101
M = "999999999999999.99999999"

VEKTORLER = [
    basari("ornek", "typical", ["negative-weights", "trailing-zeros"], "negative-weights",
           G([("A", {"etki": "8", "maliyet": "2"}), ("B", {"etki": "6", "maliyet": "0.5"}),
              ("C", {"etki": "7", "maliyet": "1.25"})], {"etki": "0.5", "maliyet": "-1"}),
           R(("B", "2.5", 1), ("C", "2.25", 2), ("A", "2", 3))),
    basari("negative-weights", "typical", ["negative-totals", "negative-weights"], "negative-weights",
           G([("P", {"fayda": "10", "maliyet": "8"}), ("Q", {"fayda": "4", "maliyet": "12"}),
              ("R", {"fayda": "6", "maliyet": "4"}), ("S", {"fayda": "0", "maliyet": "2"})],
             {"fayda": "1.5", "maliyet": "-0.75"}),
           R(("P", "9", 1), ("R", "6", 2), ("S", "-1.5", 3), ("Q", "-3", 4))),
    basari("positive-weights", "typical", ["positive-weights"], "positive-weights",
           G([("T1", {"etki": "4", "aciliyet": "5", "risk": "1"}), ("T2", {"etki": "5", "aciliyet": "2", "risk": "3"}),
              ("T3", {"etki": "2", "aciliyet": "9", "risk": "2"}),
              ("T4", {"etki": "1.5", "aciliyet": "1.25", "risk": "0"})],
             {"etki": "3", "aciliyet": "2", "risk": "1"}),
           R(("T3", "26", 1), ("T1", "23", 2), ("T2", "22", 3), ("T4", "7", 4))),
    basari("single-item", "typical", ["negative-totals", "single-item"], "single-item",
           G([("tek", {"x": "-4.5"})], {"x": "2"}), R(("tek", "-9", 1))),
    # sınırlar
    basari("criteria-20", "boundary", ["criteria-count"], "criteria-count",
           G([("A", {c: str(i) for i, c in enumerate(C20, 1)}), ("B", {c: "0.5" for c in C20})], {c: "1" for c in C20}),
           R(("A", "210", 1), ("B", "10", 2))),
    basari("name-100", "boundary", ["name-length"], "name-length", G([("A", {K100: "3.5"})], {K100: "2"}),
           R(("A", "7", 1))),
    basari("id-100", "boundary", ["id-length"], "id-length", G([(I100, {"x": "1"}), ("j", {"x": "2"})], {"x": "1"}),
           R(("j", "2", 1), (I100, "1", 2))),
    basari("large-precision", "boundary", ["fraction-digits", "integer-digits", "negative-totals"], "integer-digits",
           G([("L", {"a": M}), ("S", {"a": "0.00000001"}), ("N", {"a": "-" + M})], {"a": M}),
           R(("L", "999999999999999999999980000000.0000000000000001", 1), ("S", "9999999.9999999999999999", 2),
             ("N", "-999999999999999999999980000000.0000000000000001", 3))),
    basari("max-integer", "boundary", ["integer-digits"], "integer-digits",
           G([("A", {"y": "1"}), ("B", {"y": "999999999999999"})], {"y": "1"}),
           R(("B", "999999999999999", 1), ("A", "1", 2))),
    basari("tiny-product", "boundary", ["fraction-digits", "negative-totals"], "fraction-digits",
           G([("t", {"a": "0.00000001"}), ("u", {"a": "-0.00000001"})], {"a": "0.00000001"}),
           R(("t", "0.0000000000000001", 1), ("u", "-0.0000000000000001", 2))),
    basari("fraction-8", "boundary", ["fraction-digits", "trailing-zeros"], "fraction-digits",
           G([("p", {"z": "0.12345678"}), ("q", {"z": "1.00000000"})], {"z": "1"}),
           R(("q", "1", 1), ("p", "0.12345678", 2))),
    # uçlar
    basari("exact-sum", "edge", ["exact-arithmetic", "rank-gaps", "ties-input-order"], "exact-arithmetic",
           G([("Z", {"a": "0.1", "b": "0.7"}), ("W", {"a": "0.8", "b": "0"}), ("X", {"a": "0.3", "b": "0"}),
              ("Y", {"a": "0.1", "b": "0.2"})], {"a": "1", "b": "1"}),
           R(("Z", "0.8", 1), ("W", "0.8", 1), ("X", "0.3", 3), ("Y", "0.3", 3))),
    basari("exact-product", "edge", ["exact-arithmetic"], "exact-arithmetic",
           G([("M", {"k": "3"}), ("N", {"k": "1.1"})], {"k": "0.1"}), R(("M", "0.3", 1), ("N", "0.11", 2))),
    basari("trailing-zeros", "edge", ["trailing-zeros"], "trailing-zeros",
           G([("a", {"w": "12.50"}), ("b", {"w": "0.05"}), ("c", {"w": "1.25000000"})], {"w": "2"}),
           R(("a", "25", 1), ("c", "2.5", 2), ("b", "0.1", 3))),
    basari("negative-zero", "edge", ["negative-zero", "ties-input-order", "zero-total"], "negative-zero",
           G([("n1", {"p": "7", "q": "-0"}), ("n2", {"p": "-3", "q": "-0.00"})], {"p": "-0", "q": "5"}),
           R(("n1", "0", 1), ("n2", "0", 1))),
    basari("zero-total", "edge", ["negative-totals", "zero-total"], "zero-total",
           G([("z", {"a": "2.5", "b": "2.5"}), ("m", {"a": "0", "b": "0.5"}), ("p", {"a": "0.5", "b": "0"})],
             {"a": "1", "b": "-1"}),
           R(("p", "0.5", 1), ("z", "0", 2), ("m", "-0.5", 3))),
    basari("ties-rank-gaps", "edge", ["rank-gaps", "ties-input-order"], "ties-input-order",
           G([("D", {"s": "3"}), ("A", {"s": "5"}), ("B", {"s": "3"}), ("C", {"s": "1"})], {"s": "1"}),
           R(("A", "5", 1), ("D", "3", 2), ("B", "3", 2), ("C", "1", 4))),
    basari("numeric-order", "edge", ["negative-totals", "numeric-order"], "numeric-order",
           G([("n9", {"x": "9"}), ("n10", {"x": "10"}), ("n100", {"x": "100"}), ("n-2", {"x": "-2"}),
              ("n-10", {"x": "-10"})], {"x": "1"}),
           R(("n100", "100", 1), ("n10", "10", 2), ("n9", "9", 3), ("n-2", "-2", 4), ("n-10", "-10", 5))),
    basari("equal-decimal-forms", "edge", ["equal-decimal-forms", "rank-gaps", "ties-input-order"],
           "equal-decimal-forms",
           G([("e1", {"v": "2"}), ("e2", {"v": "2.0"}), ("e3", {"v": "02.000"}), ("e4", {"v": "007.50"}),
              ("e5", {"v": "7.5"})], {"v": "1.0"}),
           R(("e4", "7.5", 1), ("e5", "7.5", 1), ("e1", "2", 3), ("e2", "2", 3), ("e3", "2", 3))),
    basari("all-zero-weights", "edge", ["all-zero-weights", "ties-input-order", "zero-total"], "all-zero-weights",
           G([("k3", {"a": "9", "b": "-9"}), ("k1", {"a": "1", "b": "100"}), ("k2", {"a": "-5", "b": "0"})],
             {"a": "0", "b": "0"}),
           R(("k3", "0", 1), ("k1", "0", 1), ("k2", "0", 1))),
    basari("key-order", "edge", ["key-order"], "key-order",
           G([("A", {"risk": "1", "etki": "4"}), ("B", {"etki": "1", "risk": "0"})], {"etki": "2", "risk": "-1"}),
           R(("A", "7", 1), ("B", "2", 2))),
    # sözleşmedeki geçersizler
    gecersiz("score-comma", puan("1,5")),
    gecersiz("criterion-missing", G([("A", {"x": "1"})], {"x": "1", "y": "1"}), ["key-order"]),
    gecersiz("criterion-extra", G([("A", {"x": "1", "y": "1"})], {"x": "1"}), ["key-order"]),
    gecersiz("duplicate-id", G([("A", {"x": "1"}), ("A", {"x": "2"})], {"x": "1"})),
    # ölçüt kümeleri
    gecersiz("criterion-case", G([("A", {"X": "1"})], {"x": "1"}), ["key-order"]),
    gecersiz("scores-empty", G([("A", {})], {"x": "1"}), ["key-order"]),
    gecersiz("criterion-missing-second-item", G([("A", {"x": "1", "y": "2"}), ("B", {"x": "1"})],
                                                {"x": "1", "y": "1"}), ["key-order"]),
    gecersiz("weights-empty", G([("A", {})], {}), ["criteria-count"]),
    gecersiz("criteria-21", G([("A", {f"c{i:02d}": "1" for i in range(1, 22)})], {f"c{i:02d}": "1" for i in range(1, 22)}),
             ["criteria-count"]),
    gecersiz("name-empty", G([("A", {"": "1"})], {"": "1"}), ["name-length"]),
    gecersiz("name-101", G([("A", {K101: "1"})], {K101: "1"}), ["name-length"]),
    # öğeler ve id
    gecersiz("items-empty", {"items": [], "weights": {"x": "1"}}, ["single-item"]),
    gecersiz("id-empty", G([("", {"x": "1"})], {"x": "1"}), ["id-length"]),
    gecersiz("id-101", G([(I101, {"x": "1"})], {"x": "1"}), ["id-length"]),
    gecersiz("id-number", G([(7, {"x": "1"})], {"x": "1"})),
    gecersiz("invalid-second-item", G([("A", {"x": "1"}), ("B", {"x": "abc"})], {"x": "1"})),
    # ondalık biçimi
    gecersiz("score-plus", puan("+1")),
    gecersiz("score-trailing-dot", puan("1.")),
    gecersiz("score-leading-dot", puan(".5")),
    gecersiz("score-exponent", puan("1e3")),
    gecersiz("score-leading-space", puan(" 1")),
    gecersiz("score-trailing-lf", puan("1\n")),
    gecersiz("score-empty", puan("")),
    gecersiz("score-minus-only", puan("-")),
    gecersiz("score-double-minus", puan("--1")),
    gecersiz("score-arabic-indic", puan("\u0663")),
    gecersiz("score-json-number", puan(1.5)),
    gecersiz("score-json-integer", puan(1)),
    gecersiz("score-null", puan(None)),
    gecersiz("score-16-digits", puan("1000000000000000"), ["integer-digits"]),
    gecersiz("score-16-digits-leading-zeros", puan("0000000000000001"), ["integer-digits"]),
    gecersiz("score-9-fraction", puan("0.123456789"), ["fraction-digits"]),
    gecersiz("weight-text", agirlik("abc")),
    gecersiz("weight-json-number", agirlik(0.5)),
    gecersiz("weight-16-digits", agirlik("-1000000000000000"), ["integer-digits"]),
    gecersiz("weight-9-fraction", agirlik("-0.000000001"), ["fraction-digits"]),
    # yapı ve alanlar
    gecersiz("missing-items", {"weights": {"x": "1"}}),
    gecersiz("missing-weights", {"items": [{"id": "A", "scores": {"x": "1"}}]}),
    gecersiz("extra-field", {"items": [{"id": "A", "scores": {"x": "1"}}], "weights": {"x": "1"}, "limit": 1}),
    gecersiz("item-extra-field", {"items": [{"id": "A", "scores": {"x": "1"}, "name": "a"}], "weights": {"x": "1"}}),
    gecersiz("item-missing-id", {"items": [{"scores": {"x": "1"}}], "weights": {"x": "1"}}),
    gecersiz("item-missing-scores", {"items": [{"id": "A"}], "weights": {"x": "1"}}),
    gecersiz("items-object", {"items": {"id": "A", "scores": {"x": "1"}}, "weights": {"x": "1"}}),
    gecersiz("weights-array", {"items": [{"id": "A", "scores": {"x": "1"}}], "weights": [["x", "1"]]}),
    gecersiz("scores-array", {"items": [{"id": "A", "scores": ["1"]}], "weights": {"x": "1"}}),
]
