from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-pivot"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Pivot a long shared table into wide form without aggregation: index columns form the rows, the values "
            "of one column become new column names in first-seen order, one value column fills the cells, and a "
            "fill text stands in for missing pairs.")
GOVDE = (
    "Uzun biçimli tabloyu geniş biçime çevirir; toplama yapmaz. `index_columns` değer birleşimleri satırları, "
    "`pivot_column` değerleri yeni sütun adlarını, `value_column` hücreleri verir.\n\n"
    "Girdi: `table`, `index_columns` (1–16 öğeli, birbirinden farklı adlar), `pivot_column`, `value_column` ve "
    "`fill` (metin, boş olabilir); beşi de zorunlu, başka alan yok. `pivot_column` ile `value_column` ayrı adlardır "
    "ve `index_columns` içinde değildir; hepsi tabloda bulunur (harf duyarlı, kırpmasız). Bu üç gruba girmeyen "
    "sütunlar yok sayılır ve denetlenmez.\n\n"
    "Yeni sütunlar `pivot_column` değerlerinin ilk görülme sırasıyladır; her değer bir sütun adı olur. Boş değer ya "
    "da `index_columns` adlarından biriyle (birebir) aynı değer geçersizdir. Yeni sütun sayısı 1–256 (satırsız "
    "tabloda 0). Satırlar `index_columns` değer birleşiminin (sıralı metin dizisi olarak) ilk görülme sırasıyladır. "
    "Aynı (birleşim, pivot değeri) çifti iki kez geçerse, değer aynı olsa da, girdi geçersizdir. Olmayan çiftin "
    "hücresi `fill` metnidir.\n\n"
    "Çıktı sütunları `index_columns` (verilen sırayla) + yeni sütunlar; satırsız tabloda yalnız `index_columns`, "
    "satır yok (adlar yine doğrulanır). Kurala uymayan tek bir alan, satır ya da hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "index_columns", "pivot_column", "value_column", "fill"],
    "description": "Tablo, satır anahtarı sütunları (1–16), yeni sütun adlarını veren sütun, değer sütunu ve "
                   "olmayan çiftlerin dolgu metni.",
    "properties": {
        "table": TABLO,
        "index_columns": {"type": "array", "minItems": 1, "maxItems": 16, "uniqueItems": True, "items": SUTUN_ADI},
        "pivot_column": SUTUN_ADI,
        "value_column": SUTUN_ADI,
        "fill": {"type": "string"},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-index", "single-index"]
SINIRLAR = ["index-count", "new-column-count", "no-rows"]
UCLAR = ["duplicate-pair", "fill-empty", "first-seen-order", "ignored-columns", "index-order", "names-exact",
         "pivot-value-other-names", "tuple-boundaries", "value-empty", "whitespace-pivot-value"]
KAPSAM = {
    "multi-index": "İki anahtar sütunu; eksik çiftler `fill` ile.",
    "single-index": "Tek anahtar sütunu (sözleşme örneği).",
    "index-count": "16 anahtar sütunu geçerli; 17 ve 0 INVALID_INPUT.",
    "new-column-count": "256 yeni sütun geçerli; 257 farklı pivot değeri INVALID_INPUT.",
    "no-rows": "Satırsız tablo: sütunlar yalnız `index_columns`, satır yok; ad kuralları yine denetlenir.",
    "duplicate-pair": "Aynı birleşim farklı pivotla ve aynı pivot farklı birleşimle geçerli; aynı çift iki kez "
                      "(değer aynı olsa da) INVALID_INPUT.",
    "fill-empty": "`fill` boş metin olabilir.",
    "first-seen-order": "Yeni sütunlar ve satırlar ilk görülme sırasıyla; alfabetik sıralama yok.",
    "ignored-columns": "Üç gruba girmeyen sütun (yinelenen ya da boş değerli de olsa) yok sayılır.",
    "index-order": "Çıktı anahtar sütun sırası `index_columns` sırasıdır, tablo sırası değil.",
    "names-exact": "Pivot değeri `Bolge` ve `bolge ` anahtar adı `bolge` ile çakışmaz; birebir `bolge` çakışır.",
    "pivot-value-other-names": "Pivot değeri `value_column`, `pivot_column` ya da yok sayılan sütunun adıyla aynı "
                               "olabilir.",
    "tuple-boundaries": "Birleşimler metin dizisi olarak karşılaştırılır: (x, yz) ile (xy, z) ayrı; boş anahtar "
                        "değeri geçerli.",
    "value-empty": "Var olan çiftin boş değeri boş kalır, `fill` yazılmaz.",
    "whitespace-pivot-value": "Yalnız boşluktan oluşan pivot değeri ` ` geçerli sütun adıdır.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "duplicate-pair"
OGRETI = ("Pivot satırları bir kez tarar: anahtar birleşimi ilk görüldüğü yerde satır, pivot değeri ilk görüldüğü "
          "yerde sütun açar. Her (birleşim, pivot) çifti en çok bir kez gelir; ikinci geliş toplanmaz, girdiyi "
          "geçersiz kılar. Boş kalan hücreler `fill` ile doldurulur.")
KAYNAK = ("Dönüşüm: uzun/geniş tablo dönüşümü (pivot, toplamasız), sözleşmedeki kurallarla. Beklenen tablolar "
          "beceri koşusundan önce elle, satırlar sırayla taranıp birleşim ve pivot değerlerinin ilk görülme sırası "
          "çıkarılarak yazıldı; karalamada ayrı bir küçük tarayıcıyla karşı sınandı. Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı: satırlar sırayla tarandı; anahtar birleşimi ilk görüldüğünde satır, pivot değeri ilk görüldüğünde
sütun açıldı; her çiftin değeri hücresine yazıldı, kalan hücrelere `fill` kondu.

Varsayımlar: pivot değeri yalnız `index_columns` adlarıyla çakışmada geçersizdir (sözleşmede yazılı); `value_column`,
`pivot_column` ya da yok sayılan sütun adıyla aynı değer çıktıda çakışma yaratmadığından geçerli sayıldı.

## single-index
Sözleşme örneği: [[K, Oca, 10], [K, Şub, 12], [G, Oca, 7]], fill 0 → columns [bolge, Oca, Şub],
rows [[K, 10, 12], [G, 7, 0]].

## multi-index
index [bolge, urun], pivot ay, value tutar, fill `-`: [[K, A, Oca, 1], [K, B, Oca, 2], [G, A, Şub, 3],
[K, A, Şub, 4]] → columns [bolge, urun, Oca, Şub], rows [[K, A, 1, 4], [K, B, 2, -], [G, A, -, 3]].

## index-count
i01…i16, p, v; satırlar [x×16, P1, 1], [x×16, P2, 2] → columns [i01…i16, P1, P2], rows [[x×16, 1, 2]].
17 anahtar ve boş `index_columns` → INVALID_INPUT.

## new-column-count
index k, satır i = 1…256: [r, p001…p256, i] → columns [k, p001, …, p256], rows [[r, 1, …, 256]].
257 farklı pivot değeri → INVALID_INPUT.

## no-rows
[k, p, v], rows [] → columns [k], rows []. Satırsızken pivot = value ya da bilinmeyen ad → INVALID_INPUT.

## duplicate-pair
[[a, X, 1], [a, Y, 2], [b, X, 3]] → columns [k, X, Y], rows [[a, 1, 2], [b, 3, f]] (fill f). (a, X) iki kez
(değerler 10 ve 10 ya da 10 ve 12) → INVALID_INPUT.

## fill-empty
fill boş: [[a, X, 1], [b, Y, 2]] → rows [[a, 1, ""], [b, "", 2]].

## first-seen-order
[[Z, Mar, 1], [A, Oca, 2], [Z, Oca, 3], [M, Şub, 4]], fill 0 → columns [k, Mar, Oca, Şub],
rows [[Z, 1, 3, 0], [A, 0, 2, 0], [M, 0, 0, 4]].

## ignored-columns
[k, not, p, v, not2]: not ve not2 değerleri (boş, yinelenen) yok sayılır; [[a, x, P, 1, ""], [b, x, P, 2, ""]]
→ columns [k, P], rows [[a, 1], [b, 2]].

## index-order
Tablo [a, b, p, v], index [b, a]: [[1, 2, X, 9]] → columns [b, a, X], rows [[2, 1, 9]].

## names-exact
index [bolge], pivot değerleri `Bolge`, `bolge ` → columns [bolge, Bolge, `bolge `], rows [[K, 1, 2]].
Pivot değeri `bolge` → INVALID_INPUT.

## pivot-value-other-names
[k, p, v, n], pivot değerleri v, p, n → columns [k, v, p, n], rows [[a, 1, 2, 3]].

## tuple-boundaries
index [a, b]: [[x, yz, P, 1], [xy, z, P, 2], ["", x, P, 3]] → rows [[x, yz, 1], [xy, z, 2], ["", x, 3]].

## value-empty
fill 0: [[a, X, ""], [a, Y, 5], [b, Y, 6]] → rows [[a, "", 5], [b, 0, 6]].

## whitespace-pivot-value
pivot değerleri ` ` ve `x` → columns [k, ` `, x], rows [[a, 1, 2]].
'''

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731


def PV(tablo, index, pivot="p", deger="v", dolgu="f"):
    return {"table": tablo, "index_columns": index, "pivot_column": pivot, "value_column": deger, "fill": dolgu}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


KPV = ["k", "p", "v"]
TEK = T(KPV, [["a", "X", "1"]])
I16 = ["i%02d" % i for i in range(1, 18)]
YENI = ["p%03d" % i for i in range(1, 258)]
ORNEK_TABLO = T(["bolge", "ay", "tutar"], [["K", "Oca", "10"], ["K", "Şub", "12"], ["G", "Oca", "7"]])

VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["single-index"], "oracle": "single-index",
     "input": PV(ORNEK_TABLO, ["bolge"], "ay", "tutar", "0"),
     "expected": SONUC(["bolge", "Oca", "Şub"], [["K", "10", "12"], ["G", "7", "0"]])},
    {"id": "multi-index", "case": "typical", "covers": ["multi-index"], "oracle": "multi-index",
     "input": PV(T(["bolge", "urun", "ay", "tutar"],
                   [["K", "A", "Oca", "1"], ["K", "B", "Oca", "2"], ["G", "A", "Şub", "3"], ["K", "A", "Şub", "4"]]),
                 ["bolge", "urun"], "ay", "tutar", "-"),
     "expected": SONUC(["bolge", "urun", "Oca", "Şub"], [["K", "A", "1", "4"], ["K", "B", "2", "-"],
                                                         ["G", "A", "-", "3"]])},
    # sınırlar
    {"id": "index-count-16", "case": "boundary", "covers": ["index-count"], "oracle": "index-count",
     "input": PV(T(I16[:16] + ["p", "v"], [["x"] * 16 + ["P1", "1"], ["x"] * 16 + ["P2", "2"]]), I16[:16]),
     "expected": SONUC(I16[:16] + ["P1", "P2"], [["x"] * 16 + ["1", "2"]])},
    gecersiz("index-count-17", PV(T(I16 + ["p", "v"], [["x"] * 17 + ["P1", "1"]]), I16), ["index-count"]),
    gecersiz("index-count-0", PV(TEK, []), ["index-count"]),
    {"id": "new-column-count-256", "case": "boundary", "covers": ["new-column-count"], "oracle": "new-column-count",
     "input": PV(T(KPV, [["r", YENI[i], str(i + 1)] for i in range(256)]), ["k"]),
     "expected": SONUC(["k"] + YENI[:256], [["r"] + [str(i) for i in range(1, 257)]])},
    gecersiz("new-column-count-257", PV(T(KPV, [["r", YENI[i], str(i + 1)] for i in range(257)]), ["k"]),
             ["new-column-count"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PV(T(KPV, []), ["k"]), "expected": SONUC(["k"], [])},
    gecersiz("no-rows-pivot-is-value", PV(T(KPV, []), ["k"], "p", "p"), ["no-rows"]),
    gecersiz("no-rows-unknown-column", PV(T(KPV, []), ["k"], "q"), ["no-rows"]),
    # uçlar
    {"id": "duplicate-pair-not", "case": "edge", "covers": ["duplicate-pair"], "oracle": "duplicate-pair",
     "input": PV(T(KPV, [["a", "X", "1"], ["a", "Y", "2"], ["b", "X", "3"]]), ["k"]),
     "expected": SONUC(["k", "X", "Y"], [["a", "1", "2"], ["b", "3", "f"]])},
    gecersiz("duplicate-pair", PV(ORNEK_TABLO | {"rows": ORNEK_TABLO["rows"] + [["K", "Oca", "12"]]},
                                  ["bolge"], "ay", "tutar", "0"), ["duplicate-pair"]),
    gecersiz("duplicate-pair-same-value", PV(T(KPV, [["a", "X", "10"], ["a", "X", "10"]]), ["k"]),
             ["duplicate-pair"]),
    {"id": "fill-empty", "case": "edge", "covers": ["fill-empty"], "oracle": "fill-empty",
     "input": PV(T(KPV, [["a", "X", "1"], ["b", "Y", "2"]]), ["k"], dolgu=""),
     "expected": SONUC(["k", "X", "Y"], [["a", "1", ""], ["b", "", "2"]])},
    {"id": "first-seen-order", "case": "edge", "covers": ["first-seen-order"], "oracle": "first-seen-order",
     "input": PV(T(KPV, [["Z", "Mar", "1"], ["A", "Oca", "2"], ["Z", "Oca", "3"], ["M", "Şub", "4"]]), ["k"],
                 dolgu="0"),
     "expected": SONUC(["k", "Mar", "Oca", "Şub"], [["Z", "1", "3", "0"], ["A", "0", "2", "0"],
                                                    ["M", "0", "0", "4"]])},
    {"id": "ignored-columns", "case": "edge", "covers": ["ignored-columns"], "oracle": "ignored-columns",
     "input": PV(T(["k", "not", "p", "v", "not2"], [["a", "x", "P", "1", ""], ["b", "x", "P", "2", ""]]), ["k"]),
     "expected": SONUC(["k", "P"], [["a", "1"], ["b", "2"]])},
    {"id": "index-order", "case": "edge", "covers": ["index-order"], "oracle": "index-order",
     "input": PV(T(["a", "b", "p", "v"], [["1", "2", "X", "9"]]), ["b", "a"]),
     "expected": SONUC(["b", "a", "X"], [["2", "1", "9"]])},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": PV(T(["bolge", "p", "v"], [["K", "Bolge", "1"], ["K", "bolge ", "2"]]), ["bolge"]),
     "expected": SONUC(["bolge", "Bolge", "bolge "], [["K", "1", "2"]])},
    gecersiz("pivot-value-is-index-name", PV(T(["bolge", "p", "v"], [["K", "X", "1"], ["G", "bolge", "2"]]),
                                             ["bolge"]), ["names-exact"]),
    {"id": "pivot-value-other-names", "case": "edge", "covers": ["pivot-value-other-names"],
     "oracle": "pivot-value-other-names",
     "input": PV(T(["k", "p", "v", "n"], [["a", "v", "1", "z"], ["a", "p", "2", "z"], ["a", "n", "3", "z"]]), ["k"]),
     "expected": SONUC(["k", "v", "p", "n"], [["a", "1", "2", "3"]])},
    {"id": "tuple-boundaries", "case": "edge", "covers": ["tuple-boundaries"], "oracle": "tuple-boundaries",
     "input": PV(T(["a", "b", "p", "v"], [["x", "yz", "P", "1"], ["xy", "z", "P", "2"], ["", "x", "P", "3"]]),
                 ["a", "b"]),
     "expected": SONUC(["a", "b", "P"], [["x", "yz", "1"], ["xy", "z", "2"], ["", "x", "3"]])},
    {"id": "value-empty", "case": "edge", "covers": ["value-empty"], "oracle": "value-empty",
     "input": PV(T(KPV, [["a", "X", ""], ["a", "Y", "5"], ["b", "Y", "6"]]), ["k"], dolgu="0"),
     "expected": SONUC(["k", "X", "Y"], [["a", "", "5"], ["b", "0", "6"]])},
    {"id": "whitespace-pivot-value", "case": "edge", "covers": ["whitespace-pivot-value"],
     "oracle": "whitespace-pivot-value",
     "input": PV(T(KPV, [["a", " ", "1"], ["a", "x", "2"]]), ["k"]),
     "expected": SONUC(["k", " ", "x"], [["a", "1", "2"]])},
    # sözleşmedeki geçersizler
    gecersiz("pivot-value-empty", PV(T(KPV, [["a", "X", "1"], ["b", "", "2"]]), ["k"])),
    gecersiz("value-in-index", PV(ORNEK_TABLO, ["bolge", "tutar"], "ay", "tutar", "0")),
    gecersiz("pivot-in-index", PV(ORNEK_TABLO, ["bolge", "ay"], "ay", "tutar", "0")),
    gecersiz("pivot-equals-value", PV(TEK, ["k"], "p", "p")),
    gecersiz("index-duplicate", PV(TEK, ["k", "k"])),
    gecersiz("index-unknown", PV(TEK, ["K"])),
    gecersiz("value-unknown", PV(TEK, ["k"], "p", "w")),
    gecersiz("fill-number", PV(TEK, ["k"], dolgu=0)),
    gecersiz("fill-null", PV(TEK, ["k"], dolgu=None)),
    gecersiz("table-row-width", PV(T(KPV, [["a", "X", "1"], ["b", "Y"]]), ["k"])),
    gecersiz("missing-fill", {k: v for k, v in PV(TEK, ["k"]).items() if k != "fill"}),
    gecersiz("extra-field", {**PV(TEK, ["k"]), "aggregate": "sum"}),
]
