from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-bucketize"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Map a decimal column to interval labels from ascending break points (lower bound inclusive, upper "
            "bound exclusive) and append the label as one new column. Use it for aging bands, size classes and grades.")
GOVDE = (
    "Her satırda sayısal bir sütunun (`column`) değerini verilen sınırlara göre bir aralık etiketine çevirir ve "
    "etiketi `output_column` adlı tek yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "- Aralık tablosu `breaks` ve `labels` ile verilir: `breaks` en az 1 öğe, sayısal değerce kesin artan (`1` ile "
    "`1.0` eşittir → geçersiz); `labels` tam olarak `breaks` sayısı + 1 öğe, her biri boş olmayan ve birbirinden "
    "farklı metin.\n"
    "- k sınır b1 < … < bk için: `labels[0]`: x < b1; `labels[i]` (1 ≤ i < k): bi ≤ x < b(i+1); `labels[k]`: "
    "x ≥ bk. Alt sınır dahil, üst sınır hariçtir; aralıklar boşluksuz ve örtüşmesizdir.\n"
    "- Örnek: `breaks` `[\"30\",\"90\"]`, `labels` `[\"0-29\",\"30-89\",\"90+\"]`: `29.99`→`0-29`, `30`→`30-89`, "
    "`89.5`→`30-89`, `90`→`90+`, `-5`→`0-29`.\n"
    "- Karşılaştırma sayısal değerle yapılır (`30.0` = `30`, `-0` = `0`). Etiket hücreye birebir yazılır.\n"
    "- Hücreler ve `breaks` öğeleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` "
    "sıfırdır).\n\n"
    "Önkoşullar: `breaks` ve `labels` satır olmasa da doğrulanır. Her satır başlık genişliğindedir; `column` "
    "tabloda vardır; `output_column` tabloda yoktur. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. "
    "Satırsız tablo: yalnız sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "column", "breaks", "labels", "output_column"],
    "description": "Tablo, değer sütunu, artan sınırlar, sınır sayısı + 1 etiket ve yeni sütunun adı.",
    "properties": {
        "table": TABLO, "column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "breaks": {"type": "array", "minItems": 1, "items": {"type": "string", "pattern": ONDALIK}},
        "labels": {"type": "array", "minItems": 2, "uniqueItems": True, "items": {"type": "string", "minLength": 1}},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multiple-breaks", "single-break"]
SINIRLAR = ["break-edges", "breaks-min", "fraction-digits-max", "integer-digits-max", "labels-count", "no-rows"]
UCLAR = ["breaks-order", "equal-numeric-forms", "label-rules", "label-verbatim", "negative-values", "tiny-gap"]
KAPSAM = {
    "multiple-breaks": "Sözleşme örneği: sınırlar 30 ve 90, üç etiket; sınırın altı, üstü ve kendisi.",
    "single-break": "Tek sınır, iki etiket: x < 0 ve x ≥ 0.",
    "break-edges": "Dört sınırın her birinde: sınıra eşit değer üst etikete, 0.00000001 altı alt etikete düşer.",
    "breaks-min": "1 sınır geçerli; boş `breaks` INVALID_INPUT.",
    "labels-count": "Etiket sayısı tam olarak sınır sayısı + 1; bir eksik ya da bir fazla INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı sınır ve hücre geçerli; 9 kesir basamağı sınırda ya da hücrede "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sınır ve hücre (`±N`, `-N.00000001`, `N.5`) geçerli; 33 basamak hücrede "
                          "ya da sınırda INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; `breaks`, `labels` ve `column` yine doğrulanır.",
    "breaks-order": "Sıra sayısal: `9`, `10` geçerli (metin sırasına ters); `90`, `30` azalan, `1`/`1.0`, `030`/`30` "
                    "ve `-0`/`0` eşit sınırlar INVALID_INPUT.",
    "equal-numeric-forms": "Hücre ve sınırlarda `30.0`, `030`, `90.00`, `-0`, `0.0`, `030.0` sayısal değeriyle "
                           "karşılaştırılır; hücreler olduğu gibi kalır.",
    "label-rules": "Boş etiket ve yinelenen etiket INVALID_INPUT.",
    "label-verbatim": "Etiket birebir yazılır: Türkçe harfler, iç boşluk, sembol ve sayı görünümlü etiket (`10`).",
    "negative-values": "Eksi sınırlar ve değerler: -10, -0.5, 0 sınırlarında sıralama ve eşitlik.",
    "tiny-gap": "`1` ile `1.00000001` arasındaki dar aralık yalnız `1` değerini alır.",
}
ORNEK_GECERLI = "multiple-breaks"
ORNEK_GECERSIZ = "labels-too-few"
OGRETI = ("Sınırlar sayı doğrusunu k + 1 aralığa böler; her aralık alt sınırını içerir, üst sınırını içermez, en "
          "alttaki aşağıya, en üstteki yukarıya açıktır. Değer ve sınırlar sayısal değerleriyle karşılaştırılır; "
          "etiket olduğu gibi yazılır. Sınırlar kesin artmıyorsa, etiket sayısı tutmuyorsa ya da tek bir hücre "
          "kurala uymuyorsa bütün girdi reddedilir.")
KAYNAK = ("Aralık tanımı: yarı açık aralıklar [bi, bi+1), en altta (−∞, b1) ve en üstte [bk, +∞); pandas "
          "`cut(..., right=False)` ve NumPy `digitize(..., right=False)` ile aynı anlam (yalnız tanım için; "
          "kullanılmadı). Beklenen etiketler beceri koşusundan önce elle, her değer sınırlarla tek tek "
          "karşılaştırılarak bulundu; yalnız aritmetik denetimi için `fractions.Fraction` ile karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: her değer x için x < b1 ise labels[0]; değilse x ≥ bi olan en büyük i için labels[i]. Sonuç ortak
tablo sonucu `{"table": {...}}` biçimindedir; etiket sütunu en sona eklenir. Değer sütunu dışındaki sütunlara
yalnız desene uyan değerler konuldu; bkz. sessiz noktalar. N = 99999999999999999999999999999999 (32 dokuz).

## multiple-breaks
breaks [30, 90], labels [0-29, 30-89, 90+]. 29.99 < 30 → 0-29. 30 = b1 → 30-89. 89.5 → 30-89. 90 = b2 → 90+.
-5 → 0-29. 45 → 30-89.

## single-break
breaks [0], labels [eksi, sifir-ustu]. -1 → eksi. 0 → sifir-ustu. 0.5 → sifir-ustu. -0.00000001 → eksi.

## break-edges
breaks [10, 20, 30, 40], labels [A, B, C, D, E]. 9.99999999 → A; 10 → B; 19.99999999 → B; 20 → C;
29.99999999 → C; 30 → D; 39.99999999 → D; 40 → E; 40.00000001 → E.

## breaks-min ve labels-count
1 sınır, 2 etiket (single-break) geçerli. breaks [] → INVALID_INPUT. breaks [30, 90] ile 2 etiket ya da 4 etiket
→ INVALID_INPUT.

## fraction-digits-max
breaks [0.00000001], labels [alt, ust]. 0 → alt; 0.00000001 → ust; 0.00000002 → ust; -0.00000001 → alt.
Hemen dışı: sınır `0.000000001` ve hücre `0.000000001` → INVALID_INPUT.

## integer-digits-max
breaks [-N, N], labels [L, M, H]. -N = b1 → M. N = b2 → H. -N.00000001 < -N → L. N.5 ≥ N → H. 0 → M.
99999999999999999999999999999998 < N → M.
Hemen dışı: hücre `1` + 32 sıfır (33 basamak) ve sınır `-1` + 32 sıfır → INVALID_INPUT.

## no-rows
columns [kod, gun], rows [] → columns [kod, gun, grup], rows []. Satırsızken azalan sınırlar [90, 30],
3 etiketli tek sınır, bilinmeyen `column` → INVALID_INPUT.

## breaks-order
breaks [9, 10], labels [alt, orta, ust] (sayısal artan; metin olarak `10` < `9` olurdu). 8 → alt; 9 → orta;
9.5 → orta; 10 → ust; 100 → ust.
Geçersiz: [90, 30] azalan; [1, 1.0] eşit; [030, 30] eşit; [-0, 0] eşit.

## equal-numeric-forms
breaks [30, 90]: 30.0 → 30-89; 030 → 30-89; 90.00 → 90+; 029.99999999 → 0-29; -0 → 0-29.
breaks [0, 030.0], labels [a, b, c]: -0 (= 0 = b1) → b; -0.00000001 → a; 30 (= 30 = b2) → c; 29.9 → b; 0.0 → b.

## label-verbatim
breaks [5, 50], labels [düşük, orta seviye, ≥50 çok], sonra ikinci vektörde labels [10, 2, 30] (sayı görünümlü
metin). 1 → düşük / 10; 5 → orta seviye / 2; 49.99 → orta seviye / 2; 50 → ≥50 çok / 30.

## label-rules
labels [a, "", c] (boş) → INVALID_INPUT. labels [a, a, b] (yinelenen) → INVALID_INPUT.

## negative-values
breaks [-10, -0.5, 0], labels [cok-soguk, soguk, serin, sicak]. -20 → cok-soguk; -10 → soguk; -0.50000001 →
soguk; -0.50 → serin; -0.49999999 → serin; 0 → sicak; 5 → sicak.

## tiny-gap
breaks [1, 1.00000001], labels [alt, dar, ust]. 0.99999999 → alt; 1 → dar; 1.00000000 → dar; 1.00000001 → ust.

## Sessiz noktalar (vektör yazılmadı)
- Yalnız boşluktan oluşan etiket (`" "`) "boş olmayan" sayılır mı.
- "Birbirinden farklı" etiketlerde büyük/küçük harf ya da Unicode normalleştirme farkı (`a`/`A`) ayrı mı.
- Değer sütunu dışındaki hücreler denetlenir mi ("hem hücreler" ifadesi).
- Desenin düzenli ifade lehçesi (sondaki satır sonu).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
KG = ["kod", "gun"]


def BK(tablo, sinirlar, etiketler, sutun="gun", cikti="grup"):
    return {"table": tablo, "column": sutun, "breaks": sinirlar, "labels": etiketler, "output_column": cikti}


def KOV(degerler, sinirlar, etiketler, beklenen):
    """Sütunlar kod, gun; kod 1, 2, ..."""
    satirlar = [[str(i + 1), d] for i, d in enumerate(degerler)]
    return (BK(T(KG, satirlar), sinirlar, etiketler),
            SONUC(KG + ["grup"], [s + [e] for s, e in zip(satirlar, beklenen)]))


def V(kimlik, durum, kapsam, kehanet, ikili):
    girdi, beklenen = ikili
    return {"id": kimlik, "case": durum, "covers": kapsam, "oracle": kehanet, "input": girdi, "expected": beklenen}


def G(kimlik, girdi, kapsam=()):
    return {"id": kimlik, "case": "invalid", "covers": list(kapsam), "oracle": "sozlesme", "input": girdi}


def GK(degerler, sinirlar, etiketler):
    return KOV(degerler, sinirlar, etiketler, etiketler[:1] * len(degerler))[0]


B3 = ["30", "90"]
L3 = ["0-29", "30-89", "90+"]
VEKTORLER = [
    V("multiple-breaks", "typical", ["labels-count", "multiple-breaks"], "multiple-breaks",
      KOV(["29.99", "30", "89.5", "90", "-5", "45"], B3, L3, ["0-29", "30-89", "30-89", "90+", "0-29", "30-89"])),
    V("single-break", "typical", ["breaks-min", "single-break"], "single-break",
      KOV(["-1", "0", "0.5", "-0.00000001"], ["0"], ["eksi", "sifir-ustu"],
          ["eksi", "sifir-ustu", "sifir-ustu", "eksi"])),
    # sınırlar
    V("break-edges", "boundary", ["break-edges"], "break-edges",
      KOV(["9.99999999", "10", "19.99999999", "20", "29.99999999", "30", "39.99999999", "40", "40.00000001"],
          ["10", "20", "30", "40"], ["A", "B", "C", "D", "E"], ["A", "B", "B", "C", "C", "D", "D", "E", "E"])),
    G("breaks-empty", GK(["1"], [], ["x"]), ["breaks-min"]),
    G("labels-too-few", GK(["1"], B3, ["0-29", "30+"]), ["labels-count"]),
    G("labels-too-many", GK(["1"], B3, ["a", "b", "c", "d"]), ["labels-count"]),
    V("fraction-digits-max", "boundary", ["fraction-digits-max"], "fraction-digits-max",
      KOV(["0", "0.00000001", "0.00000002", "-0.00000001"], ["0.00000001"], ["alt", "ust"],
          ["alt", "ust", "ust", "alt"])),
    G("fraction-digits-over-break", GK(["1"], ["0.000000001"], ["alt", "ust"]), ["fraction-digits-max"]),
    G("fraction-digits-over-cell", GK(["1", "0.000000001"], ["0"], ["alt", "ust"]), ["fraction-digits-max"]),
    V("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max",
      KOV(["-" + N, N, "-" + N + ".00000001", N + ".5", "0", "9" * 31 + "8"], ["-" + N, N], ["L", "M", "H"],
          ["M", "H", "L", "H", "M", "M"])),
    G("integer-digits-over-cell", GK(["1", "1" + "0" * 32], ["0"], ["alt", "ust"]), ["integer-digits-max"]),
    G("integer-digits-over-break", GK(["1"], ["-1" + "0" * 32, "0"], ["a", "b", "c"]), ["integer-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["multiple-breaks", "no-rows"], "oracle": "no-rows",
     "input": BK(T(KG, []), B3, L3), "expected": SONUC(KG + ["grup"], [])},
    G("no-rows-decreasing-breaks", BK(T(KG, []), ["90", "30"], L3), ["breaks-order", "no-rows"]),
    G("no-rows-labels-count", BK(T(KG, []), ["0"], ["a", "b", "c"]), ["labels-count", "no-rows"]),
    G("no-rows-unknown-column", BK(T(KG, []), B3, L3, sutun="yas"), ["no-rows"]),
    # uçlar
    V("breaks-order", "edge", ["breaks-order"], "breaks-order",
      KOV(["8", "9", "9.5", "10", "100"], ["9", "10"], ["alt", "orta", "ust"], ["alt", "orta", "orta", "ust", "ust"])),
    G("breaks-equal-forms", GK(["1"], ["1", "1.0"], ["a", "b", "c"]), ["breaks-order"]),
    G("breaks-equal-leading-zero", GK(["1"], ["030", "30"], ["a", "b", "c"]), ["breaks-order", "equal-numeric-forms"]),
    G("breaks-equal-negative-zero", GK(["1"], ["-0", "0"], ["a", "b", "c"]), ["breaks-order", "equal-numeric-forms"]),
    V("equal-numeric-forms", "edge", ["equal-numeric-forms"], "equal-numeric-forms",
      KOV(["30.0", "030", "90.00", "029.99999999", "-0"], B3, L3, ["30-89", "30-89", "90+", "0-29", "0-29"])),
    V("equal-numeric-forms-breaks", "edge", ["equal-numeric-forms"], "equal-numeric-forms",
      KOV(["-0", "-0.00000001", "30", "29.9", "0.0"], ["0", "030.0"], ["a", "b", "c"], ["b", "a", "c", "b", "b"])),
    V("label-verbatim", "edge", ["label-verbatim"], "label-verbatim",
      KOV(["1", "5", "49.99", "50"], ["5", "50"], ["düşük", "orta seviye", "≥50 çok"],
          ["düşük", "orta seviye", "orta seviye", "≥50 çok"])),
    V("label-numeric-text", "edge", ["label-verbatim"], "label-verbatim",
      KOV(["1", "5", "49.99", "50"], ["5", "50"], ["10", "2", "30"], ["10", "2", "2", "30"])),
    G("label-empty", GK(["1"], B3, ["a", "", "c"]), ["label-rules"]),
    G("label-duplicate", GK(["1"], B3, ["a", "a", "b"]), ["label-rules"]),
    V("negative-values", "edge", ["negative-values"], "negative-values",
      KOV(["-20", "-10", "-0.50000001", "-0.50", "-0.49999999", "0", "5"], ["-10", "-0.5", "0"],
          ["cok-soguk", "soguk", "serin", "sicak"],
          ["cok-soguk", "soguk", "soguk", "serin", "serin", "sicak", "sicak"])),
    V("tiny-gap", "edge", ["tiny-gap"], "tiny-gap",
      KOV(["0.99999999", "1", "1.00000000", "1.00000001"], ["1", "1.00000001"], ["alt", "dar", "ust"],
          ["alt", "dar", "dar", "ust"])),
    # önkoşullar ve şema
    G("cell-empty", GK(["1", ""], B3, L3)),
    G("cell-not-decimal", GK(["1", "otuz"], B3, L3)),
    G("cell-exponent", GK(["3e1"], B3, L3)),
    G("break-not-decimal", GK(["1"], ["30", "doksan"], L3)),
    G("break-number-type", GK(["1"], B3, L3) | {"breaks": [30, 90]}),
    G("label-number-type", GK(["1"], B3, L3) | {"labels": [1, 2, 3]}),
    G("unknown-column", BK(T(KG, [["1", "2"]]), B3, L3, sutun="yas")),
    G("output-exists", BK(T(KG, [["1", "2"]]), B3, L3, cikti="kod")),
    G("row-width", BK(T(KG, [["1", "2"], ["3"]]), B3, L3)),
    G("missing-labels", {"table": T(KG, [["1", "2"]]), "column": "gun", "breaks": B3, "output_column": "grup"}),
    G("extra-field", BK(T(KG, [["1", "2"]]), B3, L3) | {"right": False}),
]
