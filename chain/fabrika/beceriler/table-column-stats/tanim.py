from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-column-stats"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Summarize decimal columns of the shared table, optionally per group, as count, min, max, exact mean and "
            "sample standard deviation (n-1), rounded half-up, in a new table. Use it for descriptive statistics.")
GOVDE = (
    "Ortak tablonun `value_columns` sütunları için, isteğe bağlı `group_column` gruplarına göre grup başına "
    "`count`, `min`, `max`, `mean` ve örneklem standart sapması `stdev` (payda n − 1) yazar; sonuç yeni bir "
    "tablodur. Kaynak: NIST/SEMATECH e-Handbook 1.3.5.1 ve 1.3.5.6. Birim dönüşümü yoktur.\n\n"
    "Girdi: `table`, `value_columns` (en az 1, benzersiz, tabloda var), `decimals` (0–8 JSON tam sayısı) "
    "zorunlu; `group_column` isteğe bağlı (verilmezse bütün tablo tek grup; verilirse tabloda var, değer "
    "sütunlarında yok, `column`, `count`, `min`, `max`, `mean`, `stdev` adlarından biri değil; `null` "
    "geçersiz); başka alan yok. Parametreler satır olmasa da doğrulanır.\n\n"
    "Değer hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır); boş ya da "
    "kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar, eksik veri atlanmaz. Grup hücreleri "
    "denetlenmez; grup eşitliği birebir dizgi eşitliğidir (kırpma yok, harf duyarlı, `1` ile `1.0` ayrı).\n\n"
    "Hesap: `count` = n; `min`, `max` yuvarlamasız en kısa biçimde (`4.50` → `4.5`, `-0` → `0`); `mean` kesin "
    "kesir, `decimals` basamağına bir kez `half_up` (tam yarıda sıfırdan uzağa); `stdev` = √(Σ(xi − μ)²/(n − 1)): "
    "kesin varyans 50 anlamlı basamağa bölünür, `decimal` karekökü (prec=50), sonra bir kez `half_up`. n = 1 ise "
    "`stdev` boş hücredir. `mean` ve `stdev` tam `decimals` kesir basamağıyla yazılır (0 ise nokta yok), `-0` "
    "yazılmaz. Yazılacak değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış sütunları: `group_column` (verilmişse), `column`, `count`, `min`, `max`, `mean`, `stdev`; gruplar ilk "
    "görüldükleri sırayla, grup içinde `value_columns` sırasıyla. Satırsız tablo: yalnız başlıklar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "value_columns", "decimals"],
    "description": "Tablo, özetlenecek değer sütunları, isteğe bağlı gruplama sütunu ve mean/stdev kesir basamağı.",
    "properties": {
        "table": TABLO,
        "value_columns": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
        "group_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "ungrouped"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "single-value-group",
            "value-columns-min"]
UCLAR = ["equal-value-forms", "exact-mean", "first-seen-order", "fixed-names-in-input", "group-exact-match",
         "half-up-tie", "negative-zero", "shortest-form", "unchecked-columns"]
KAPSAM = {
    "grouped": "`group_column` verilmiş: grup × değer sütunu başına bir satır, grup adı ilk sütunda.",
    "ungrouped": "`group_column` yok: bütün tablo tek grup, satır sayısı `value_columns` uzunluğu.",
    "decimals-range": "`decimals` 0 (nokta yazılmaz) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "single-value-group": "n = 1 olan grupta `stdev` boş hücre; n = 2 ilk tanımlı standart sapma.",
    "value-columns-min": "Tek değer sütunu geçerli; boş `value_columns` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız başlıklar (gruplu ve grupsuz); bilinmeyen `group_column` yine INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `mean` ve `stdev` geçerli; 10^32'yi aşan `stdev` ya da yuvarlamayla "
                          "10^32 olan `mean` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin kullanılır; 9 kesir basamağı INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: `mean` `-0.125` → `-0.13`, `2.675` → `2.68`, `1.005` → `1.01`; "
                   "`stdev` `0.125` → `0.13`.",
    "negative-zero": "Sıfıra yuvarlanan negatif ortalama `0.00`; `-0` ve `-0.0` hücrelerinin `min`/`max` değeri `0`.",
    "shortest-form": "`min`/`max` yuvarlamasız en kısa biçim: `4.0` → `4`, `007` → `7`, `-0.40` → `-0.4`, `00.50` → "
                     "`0.5`.",
    "equal-value-forms": "`4`, `4.0`, `4.00` eşit değerlerdir: `min` = `max` = `4`, `stdev` `0.00`.",
    "group-exact-match": "`T1`, `t1`, `T1 `, `1`, `1.0`, boş ve yalnız boşluklu grup değerleri ayrı gruplardır.",
    "first-seen-order": "Gruplar ilk görüldükleri satır sırasıyla, grup içinde değer sütunları `value_columns` "
                        "sırasıyla.",
    "fixed-names-in-input": "Girdi tablosunda `count`, `mean`, `stdev` adlı sütunlar olabilir ve değer sütunu "
                            "olarak özetlenebilir; yalnız `group_column` bu adlardan biri olamaz.",
    "exact-mean": "Ortalama kesin kesirdir: 32+8 basamaklı değerlerin ortalaması ve standart sapması 8 kesir "
                  "basamağında doğru.",
    "unchecked-columns": "Özetlenmeyen sütunlardaki boş, `x`, `y` hücreleri denetlenmez ve çıkışa girmez.",
}
ORNEK_GECERLI = "grouped"
ORNEK_GECERSIZ = "value-cell-empty"
OGRETI = ("Her grup ve değer sütunu için sayı, en küçük, en büyük, kesin ortalama ve n − 1 paydalı örneklem "
          "standart sapması yazılır. Ortalama kesin kesirden, standart sapma kesin varyansın 50 basamaklı "
          "karekökünden yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Tek elemanlı grubun standart "
          "sapması boştur; boş ya da sayı olmayan tek bir değer hücresi bütün girdiyi geçersiz kılar.")
KAYNAK = ("Tanımlar: NIST/SEMATECH e-Handbook of Statistical Methods 1.3.5.1 (aritmetik ortalama) ve 1.3.5.6 "
          "(örneklem standart sapması, payda N − 1); ABD hükümeti eseri, kamu malı. Beklenen değerler beceri "
          "koşusundan önce elle hesaplandı (kesirli ortalama, kesin varyans, karekök); yalnız aritmetik denetimi "
          "için `fractions` ile kesin varyans ve tam sayı karekökü (`math.isqrt`) ayrıca karşılaştırıldı (beceri "
          "kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: μ = Σx/n kesin kesir; V = Σ(x − μ)²/(n − 1) kesin kesir; s = √V. `mean` ve `stdev`
`decimals` basamağına bir kez `half_up` (tam yarıda sıfırdan uzağa). Karekökler, s·10^d'nin tam sayı karekökü
(⌊2·√(V·10^(2d))⌋) ile yuvarlama kararı denetlenerek bulundu; tam yarı yalnız stdev-tie vektöründe (s = 0.125)
vardır ve orada √0.015625 = 0.125 kesindir, 50 basamaklı adım aynı değeri verir.

Yorumlar (sözleşmeden türetildi):
- `min`/`max` "en kısa biçim" ve "eşit değerli farklı yazımlar aynı sonucu verir" kuralından baştaki sıfırlar
  da atılır: `007` → `7`, `00.50` → `0.5`.
- Sabit çıkış adları değer sütunu adı olarak kullanılabilir (yalnız `group_column` için yasak); `column`
  hücresi o adı birebir taşır.

Not (vektör yazılmadı): `decimals` için JSON `2.0` sözleşmede geçersizdir, ancak vectors.json JCS ile
yazıldığından `2.0` → `2` olur ve girdi geçerli hâle gelir; bu yüzden vektör yok. Yinelenen JSON anahtarı
(`INVALID_JSON`) Python sözlüğüyle yazılamadığından vektör yok.

## grouped
Sözleşme Örnek 1 (decimals 2). Gruplar T1, T2, T3 (ilk görülme sırası).
T1 sicaklik 60, 64, 62: μ = 62 → 62.00; V = (4 + 4 + 0)/2 = 4, s = 2 → 2.00.
T1 yuk 0.5, 0.62, 0.58: μ = 1.7/3 = 0.5666… → 0.57; V = (0.00444… + 0.00284… + 0.000177…)/2 = 0.0037333…,
s = 0.061101… → 0.06; min 0.5, max 0.62.
T2 sicaklik 55.5, 57.5: μ = 56.5 → 56.50; V = 2, s = 1.41421… → 1.41.
T2 yuk 0.75, 0.81: μ = 0.78; V = 0.0018, s = 0.042426… → 0.04.
T3 n = 1: stdev boş; sicaklik 70 → 70.00; yuk 1.05 → 1.05. `not` sütunu (boş, `x`) denetlenmez.

## ungrouped
Sözleşme Örnek 2 (decimals 0). a 1, 2, 3, 4.0: μ = 2.5 tam yarı → 3; V = 5/3, s = 1.2909… → 1; max `4.0` → 4.
b -0.40, 0.2, -0, -0.2: μ = -0.1 → -0 → 0; V = 0.2/3 = 0.0666…, s = 0.2581… → 0; min -0.4, max 0.2.

## decimals-range
decimals 8, grupsuz. a 1, 2, 4: μ = 7/3 = 2.33333333|33… → 2.33333333; V = (16/9 + 1/9 + 25/9)/2 = 7/3,
s = 1.52752523|165… → 1.52752523. b 0, 1, 1: μ = 2/3 = 0.66666666|66… → 0.66666667; V = (4/9 + 1/9 + 1/9)/2 =
1/3, s = 0.57735026|918… → 0.57735027. decimals 0 → ungrouped vektörü. decimals 9 ve -1 → INVALID_INPUT.

## single-value-group
decimals 1, grup g, değer v. A: 5 (n = 1) → 1, 5, 5, 5.0, stdev boş. B: 1, 3 → μ = 2 → 2.0; V = (1 + 1)/1 = 2,
s = 1.414… → 1.4. Tek değer sütunu geçerli; `value_columns` [] → INVALID_INPUT.

## no-rows
Örnek 1 ve Örnek 2 `rows` [] → yalnız başlıklar: [trafo, column, count, min, max, mean, stdev] ve [column,
count, min, max, mean, stdev]. Satırsız tabloda `group_column` `yok` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz, decimals 0, grupsuz. a N, N: μ = N, V = 0 → stdev 0; min = max = N.
b 0, N: μ = N/2 = 49999999999999999999999999999999.5 tam yarı → 5·10^31 = 50000000000000000000000000000000;
V = N²/2, s = N/√2 = 70710678118654752440084436210484.19… → 70710678118654752440084436210484 (32 basamak).
Hemen dışı: -N, N → μ = 0, V = 2N², s = N·√2 ≈ 1.414·10^32 (33 basamak) → INVALID_INPUT.
N.5 tek değer, decimals 0 → μ yuvarlamayla 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
decimals 8: 0.00000001, 0.00000002 → μ = 0.000000015 tam yarı → 0.00000002; V = (10^-8)²/2, s = 10^-8/√2 =
0.0000000070710… → 0.00000001; min 0.00000001, max 0.00000002. Hemen dışı: 0.000000001 → INVALID_INPUT.

## half-up-tie
decimals 2, grupsuz, n = 2. a -0.1, -0.15: μ = -0.125 tam yarı → -0.13; s = 0.05/√2 = 0.035355… → 0.04.
b 2.675, 2.675: μ = 2.675 tam yarı → 2.68 (ikili kayan nokta 2.67 verirdi); s = 0 → 0.00.
c 1.004, 1.006: μ = 1.005 → 1.01; s = 0.002/√2 = 0.001414… → 0.00.
stdev-tie (decimals 2): a -0.125, 0, 0.125: μ = 0 → 0.00; V = (0.015625·2)/2 = 0.015625, s = 0.125 tam yarı →
0.13. b 1, 2, 3: μ = 2 → 2.00; V = 1, s = 1 → 1.00.

## negative-zero
decimals 2. a -0.003, -0.005: μ = -0.004 → -0.00 → 0.00; s = 0.002/√2 = 0.0014… → 0.00; min -0.005, max -0.003.
b -0, -0.0: min 0, max 0, μ 0 → 0.00, s 0 → 0.00.

## shortest-form
decimals 1. a 4.50, 007, 4.0: min 4.0 → 4, max 007 → 7; μ = 15.5/3 = 5.1666… → 5.2; V = (4/9 + 121/36 + 49/36)/2
= 31/12, s = 1.6072… → 1.6.
b -0.40, 00.50, -0.4: min -0.4, max 0.5; μ = -0.3/3 = -0.1 → -0.1; V = (0.09 + 0.36 + 0.09)/2 = 0.27,
s = 0.5196… → 0.5.

## equal-value-forms
decimals 2, grup g: x grubunda 4, 4.0, 4.00 → count 3, min 4, max 4, mean 4.00, stdev 0.00.

## group-exact-match
decimals 2, grup g, değer v. Satır sırası: T1 1, t1 2, `T1 ` 3, `1` 4, `1.0` 5, boş 6, `" "` 7, T1 3.
Gruplar (ilk görülme): T1 (1, 3: μ 2.00, V = 2, s = 1.414… → 1.41), t1 (2), `T1 ` (3), `1` (4), `1.0` (5),
boş (6), `" "` (7); n = 1 olanların stdev boş, mean x.00.

## first-seen-order
grouped ve group-exact-match vektörlerinde gruplar ilk görülme sırasıyla; fixed-names-in-input vektöründe
`value_columns` [mean, count] sırası tablo sırasının tersidir ve çıkış bu sırayı izler.

## fixed-names-in-input
Tablo [count, g, mean, stdev]; grup g; değerler [mean, count]; decimals 2. Satırlar (count, g, mean, stdev):
1/a/10/x, 3/a/20/y. a mean: 10, 20 → μ 15.00, V = 50, s = 7.0710… → 7.07. a count: 1, 3 → μ 2.00, V = 2,
s = 1.414… → 1.41. Girdideki `stdev` sütunu (x, y) denetlenmez.

## exact-mean
decimals 8, grupsuz. a 0.1, 0.2: μ 0.15 → 0.15000000; s = 0.1/√2 = 0.07071067|81… → 0.07071068.
b M = 99999999999999999999999999999999.99999999 ve 0.00000001: μ = 10^32/2 = 5·10^31 →
50000000000000000000000000000000.00000000; d = M − 0.00000001 = 99999999999999999999999999999999.99999998,
s = d/√2 = 70710678118654752440084436210484.90392847|… → 70710678118654752440084436210484.90392847
(40 anlamlı basamak; 50 basamaklı adımın hatası 10^-17'den küçük, karar değişmez).

## unchecked-columns
grouped vektöründe `not` sütunu (boş, `x`); fixed-names-in-input vektöründe `stdev` sütunu (x, y); ikisi de çıkışa girmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
CIK = ["column", "count", "min", "max", "mean", "stdev"]


def G(tablo, degerler, ondalik, grup=None):
    g = {"table": tablo, "value_columns": degerler, "decimals": ondalik}
    if grup is not None:
        g["group_column"] = grup
    return g


N = "9" * 32
M = N + ".99999999"
O1C = ["trafo", "sicaklik", "yuk", "not"]
O1R = [["T1", "60", "0.5", ""], ["T2", "55.5", "0.75", "x"], ["T1", "64", "0.62", ""], ["T1", "62", "0.58", ""],
       ["T3", "70", "1.05", ""], ["T2", "57.5", "0.81", ""]]
O1 = lambda satirlar=O1R, **k: G(T(O1C, satirlar), ["sicaklik", "yuk"], 2, "trafo", **k)  # noqa: E731
O1D = lambda satirlar=O1R, **k: {**O1(satirlar), **k}  # noqa: E731
O1S = ["trafo"] + CIK
O2C = ["a", "b", "c"]
O2R = [["1", "-0.40", "x"], ["2", "0.2", ""], ["3", "-0", "y"], ["4.0", "-0.2", ""]]
DEG = lambda i, j, deger: [[deger if (a, b) == (i, j) else h for b, h in enumerate(r)]  # noqa: E731
                           for a, r in enumerate(O1R)]
GEM = [["T1", "1"], ["t1", "2"], ["T1 ", "3"], ["1", "4"], ["1.0", "5"], ["", "6"], [" ", "7"], ["T1", "3"]]

VEKTORLER = [
    # bölümler
    {"id": "grouped", "case": "typical", "oracle": "grouped",
     "covers": ["first-seen-order", "grouped", "single-value-group", "unchecked-columns"],
     "input": O1(),
     "expected": SONUC(O1S, [["T1", "sicaklik", "3", "60", "64", "62.00", "2.00"],
                             ["T1", "yuk", "3", "0.5", "0.62", "0.57", "0.06"],
                             ["T2", "sicaklik", "2", "55.5", "57.5", "56.50", "1.41"],
                             ["T2", "yuk", "2", "0.75", "0.81", "0.78", "0.04"],
                             ["T3", "sicaklik", "1", "70", "70", "70.00", ""],
                             ["T3", "yuk", "1", "1.05", "1.05", "1.05", ""]])},
    {"id": "ungrouped", "case": "typical", "oracle": "ungrouped",
     "covers": ["decimals-range", "half-up-tie", "negative-zero", "shortest-form", "ungrouped"],
     "input": G(T(O2C, O2R), ["a", "b"], 0),
     "expected": SONUC(CIK, [["a", "4", "1", "4", "3", "1"], ["b", "4", "-0.4", "0.2", "0", "0"]])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(T(["a", "b"], [["1", "0"], ["2", "1"], ["4", "1"]]), ["a", "b"], 8),
     "expected": SONUC(CIK, [["a", "3", "1", "4", "2.33333333", "1.52752523"],
                             ["b", "3", "0", "1", "0.66666667", "0.57735027"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1D(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1D(decimals=-1)},
    {"id": "single-value-group", "case": "boundary", "covers": ["grouped", "single-value-group", "value-columns-min"],
     "oracle": "single-value-group",
     "input": G(T(["g", "v"], [["A", "5"], ["B", "1"], ["B", "3"]]), ["v"], 1, "g"),
     "expected": SONUC(["g"] + CIK, [["A", "v", "1", "5", "5", "5.0", ""], ["B", "v", "2", "1", "3", "2.0", "1.4"]])},
    {"id": "value-columns-empty", "case": "invalid", "covers": ["value-columns-min"], "oracle": "sozlesme",
     "input": O1D(value_columns=[])},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1([]), "expected": SONUC(O1S, [])},
    {"id": "no-rows-ungrouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(O2C, []), ["a", "b"], 0), "expected": SONUC(CIK, [])},
    {"id": "no-rows-unknown-group", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": O1D([], group_column="yok")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(T(["a", "b"], [[N, "0"], [N, N]]), ["a", "b"], 0),
     "expected": SONUC(CIK, [["a", "2", N, N, N, "0"],
                             ["b", "2", "0", N, "5" + "0" * 31, "70710678118654752440084436210484"]])},
    {"id": "integer-digits-over-stdev", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(["a"], [["-" + N], [N]]), ["a"], 0)},
    {"id": "integer-digits-over-mean", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(["a"], [[N + ".5"]]), ["a"], 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": G(T(["a"], [["0.00000001"], ["0.00000002"]]), ["a"], 8),
     "expected": SONUC(CIK, [["a", "2", "0.00000001", "0.00000002", "0.00000002", "0.00000001"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(T(["a"], [["0.00000001"], ["0.000000001"]]), ["a"], 8)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(O2C, [["-0.1", "2.675", "1.004"], ["-0.15", "2.675", "1.006"]]), O2C, 2),
     "expected": SONUC(CIK, [["a", "2", "-0.15", "-0.1", "-0.13", "0.04"],
                             ["b", "2", "2.675", "2.675", "2.68", "0.00"],
                             ["c", "2", "1.004", "1.006", "1.01", "0.00"]])},
    {"id": "stdev-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(["a", "b"], [["-0.125", "1"], ["0", "2"], ["0.125", "3"]]), ["a", "b"], 2),
     "expected": SONUC(CIK, [["a", "3", "-0.125", "0.125", "0.00", "0.13"], ["b", "3", "1", "3", "2.00", "1.00"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": G(T(["a", "b"], [["-0.003", "-0"], ["-0.005", "-0.0"]]), ["a", "b"], 2),
     "expected": SONUC(CIK, [["a", "2", "-0.005", "-0.003", "0.00", "0.00"], ["b", "2", "0", "0", "0.00", "0.00"]])},
    {"id": "shortest-form", "case": "edge", "covers": ["shortest-form"], "oracle": "shortest-form",
     "input": G(T(["a", "b"], [["4.50", "-0.40"], ["007", "00.50"], ["4.0", "-0.4"]]), ["a", "b"], 1),
     "expected": SONUC(CIK, [["a", "3", "4", "7", "5.2", "1.6"], ["b", "3", "-0.4", "0.5", "-0.1", "0.5"]])},
    {"id": "equal-value-forms", "case": "edge", "covers": ["equal-value-forms"], "oracle": "equal-value-forms",
     "input": G(T(["g", "v"], [["x", "4"], ["x", "4.0"], ["x", "4.00"]]), ["v"], 2, "g"),
     "expected": SONUC(["g"] + CIK, [["x", "v", "3", "4", "4", "4.00", "0.00"]])},
    {"id": "group-exact-match", "case": "edge", "covers": ["first-seen-order", "group-exact-match"],
     "oracle": "group-exact-match", "input": G(T(["g", "v"], GEM), ["v"], 2, "g"),
     "expected": SONUC(["g"] + CIK, [["T1", "v", "2", "1", "3", "2.00", "1.41"],
                                     ["t1", "v", "1", "2", "2", "2.00", ""],
                                     ["T1 ", "v", "1", "3", "3", "3.00", ""],
                                     ["1", "v", "1", "4", "4", "4.00", ""],
                                     ["1.0", "v", "1", "5", "5", "5.00", ""],
                                     ["", "v", "1", "6", "6", "6.00", ""],
                                     [" ", "v", "1", "7", "7", "7.00", ""]])},
    {"id": "fixed-names-in-input", "case": "edge",
     "covers": ["first-seen-order", "fixed-names-in-input", "unchecked-columns"], "oracle": "fixed-names-in-input",
     "input": G(T(["count", "g", "mean", "stdev"], [["1", "a", "10", "x"], ["3", "a", "20", "y"]]),
                ["mean", "count"], 2, "g"),
     "expected": SONUC(["g"] + CIK, [["a", "mean", "2", "10", "20", "15.00", "7.07"],
                                     ["a", "count", "2", "1", "3", "2.00", "1.41"]])},
    {"id": "exact-mean", "case": "edge", "covers": ["exact-mean"], "oracle": "exact-mean",
     "input": G(T(["a", "b"], [["0.1", M], ["0.2", "0.00000001"]]), ["a", "b"], 8),
     "expected": SONUC(CIK, [["a", "2", "0.1", "0.2", "0.15000000", "0.07071068"],
                             ["b", "2", "0.00000001", M, "5" + "0" * 31 + ".00000000",
                              "70710678118654752440084436210484.90392847"]])},
    # şema ve önkoşullar
    {"id": "value-cell-empty", "case": "invalid", "oracle": "sozlesme", "input": O1(DEG(2, 1, ""))},
    {"id": "value-cell-leading-space", "case": "invalid", "oracle": "sozlesme", "input": O1(DEG(0, 1, " 60"))},
    {"id": "value-cell-nan", "case": "invalid", "oracle": "sozlesme", "input": O1(DEG(4, 2, "NaN"))},
    {"id": "value-columns-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": O1D(value_columns=["sicaklik", "sicaklik"])},
    {"id": "value-columns-case", "case": "invalid", "oracle": "sozlesme", "input": O1D(value_columns=["Sicaklik"])},
    {"id": "group-in-values", "case": "invalid", "oracle": "sozlesme", "input": O1D(value_columns=["trafo", "yuk"])},
    {"id": "group-null", "case": "invalid", "oracle": "sozlesme", "input": O1D(group_column=None)},
    {"id": "group-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["trafo", "sicaklik", "yuk", "count"], O1R), ["sicaklik", "yuk"], 2, "count")},
    {"id": "decimals-string", "case": "invalid", "oracle": "sozlesme", "input": O1D(decimals="2")},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in O1().items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": O1D(rounding="half_up")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": O1(O1R[:5] + [["T2", "57.5", "0.81"]])},
]
