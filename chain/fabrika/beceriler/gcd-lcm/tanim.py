from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gcd-lcm"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the greatest common divisor and the least common multiple of two non-negative integer columns "
            "of the shared table, row by row, and append them as two new columns in that order.")
GOVDE = (
    "Her satırda `a_column` ve `b_column` hücrelerindeki iki negatif olmayan tam sayının en büyük ortak bölenini "
    "(EBOB) ve en küçük ortak katını (EKOK) hesaplar; sonuçları `gcd_column` ve `lcm_column` adlarıyla, bu sırayla, "
    "tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `a_column`, `b_column`, `gcd_column`, `lcm_column`; beşi de zorunlu, başka alan yok. "
    "`a_column` ile `b_column` aynı ad olabilir. `gcd_column` ile `lcm_column` birbirinden farklı olmalı ve "
    "tabloda bulunmamalıdır.\n\n"
    "Hücre deseni `^[0-9]{1,32}$` (işaret yok, nokta yok, boşluk yok, boş hücre geçersiz). Öncü sıfır geçerlidir; "
    "sonuç öncü sıfırsız yazılır. ebob(0, 0) = 0; ebob(a, 0) = a. ekok(a, 0) = ekok(0, b) = 0; aksi halde "
    "ekok(a, b) = a·b / ebob(a, b). EKOK 32 basamağı aşarsa bütün girdi geçersizdir.\n\n"
    "Satırsız tablo: adlar doğrulanır, iki yeni sütun adı eklenir. Sütun adları harf duyarlı, kırpmasız birebir "
    "karşılaştırılır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "a_column", "b_column", "gcd_column", "lcm_column"],
    "description": "Tablo, iki tam sayı sütunu ve eklenecek EBOB ile EKOK sütun adları.",
    "properties": {
        "table": TABLO, "a_column": SUTUN_ADI, "b_column": SUTUN_ADI, "gcd_column": SUTUN_ADI,
        "lcm_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["common-factor", "coprime", "divisor-pair", "same-column"]
SINIRLAR = ["input-digits-max", "lcm-digits-max", "no-rows"]
UCLAR = ["both-zero", "leading-zeros", "names-exact", "one-zero", "output-order", "unused-columns-untouched"]
KAPSAM = {
    "common-factor": "Ortak çarpanı olan çiftler (sözleşme örneği ve Öklid ile elle bulunan 1071, 462 → 21).",
    "coprime": "Aralarında asal çiftler: EBOB 1, EKOK çarpım.",
    "divisor-pair": "Biri ötekini bölen ya da eşit çiftler: EBOB küçük olan, EKOK büyük olan.",
    "same-column": "`a_column` ile `b_column` aynı sütun: EBOB = EKOK = değer (0 için 0, 0).",
    "input-digits-max": "32 basamaklı hücre (öncü sıfırlı olanı da) geçerli; 33 karakterlik hücre, öncü sıfırla "
                        "olsa bile, INVALID_INPUT.",
    "lcm-digits-max": "32 basamaklı EKOK geçerli (99…9 ve 2·10^31); 33 basamaklı EKOK (10^32, 2·N) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki yeni sütun adı eklenir; ad kuralları yine denetlenir.",
    "both-zero": "ebob(0, 0) = 0 ve ekok(0, 0) = 0; `00`, `000` gibi yazımlar da.",
    "one-zero": "ebob(a, 0) = ebob(0, a) = a, ekok = 0.",
    "leading-zeros": "Öncü sıfırlı hücreler değeriyle hesaplanır; sonuç öncü sıfırsız yazılır, girdi hücreleri "
                     "olduğu gibi kalır.",
    "output-order": "EBOB sütunu önce, EKOK sütunu sonra eklenir; adların alfabetik sırası bunu değiştirmez.",
    "unused-columns-untouched": "Kullanılmayan sütunlardaki `abc`, boş, `-4` gibi hücreler denetlenmez, aynen "
                                "kalır.",
    "names-exact": "Ad harf duyarlı ve kırpmasız: `A` ≠ `a`; tabloda olmayan `A ` yeni sütun adı olarak geçerli.",
}
ORNEK_GECERLI = "ornek-contract"
ORNEK_GECERSIZ = "cell-negative"
OGRETI = ("EBOB Öklid algoritmasıyla bulunur: büyük sayı küçüğe bölünür, kalan sıfır olana dek bölen ile kalan yer "
          "değiştirir; son sıfır olmayan bölen EBOB'dur. EKOK, sıfır yoksa çarpımın EBOB'a bölümüdür; bir sayı sıfırsa "
          "EKOK sıfırdır. Sonuçlar öncü sıfırsız yazılır; 32 basamağı aşan EKOK bütün girdiyi geçersiz kılar.")
KAYNAK = ("Öklid algoritması (Öklid, Elemanlar VII.1–2) ve ekok(a, b) = a·b / ebob(a, b) özdeşliği. Beklenen değerler "
          "beceri koşusundan önce elle, Öklid bölme adımları ve asal çarpanlara ayırmayla hesaplandı; yalnız aritmetik "
          "denetimi için ayrıca Python `math.gcd` ile karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: EBOB Öklid bölme adımlarıyla (ya da asal çarpanlarla), EKOK = a·b / EBOB; bir sayı sıfırsa EKOK 0,
ikisi de sıfırsa EBOB 0. Sonuçlar öncü sıfırsız. N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütunlar en sona `gcd_column`, `lcm_column` sırasıyla eklenir.
- Hücre deseni yalnız `a_column` ve `b_column` hücrelerine uygulanır; kullanılmayan sütunlar denetlenmez
  (sözleşme "Adı geçen sütunlar" der; ortak tablo kuralı yalnız hücrenin JSON metni olmasını ister).
- 32 basamak sınırı hücrenin karakter sayısına uygulanır: `0` + 32 dokuz (33 karakter, değeri N) geçersizdir.
- EBOB hiçbir zaman girdilerden büyük olmadığından yalnız EKOK için 32 basamak sınırı sınandı.

## common-factor
Sözleşme örneği: 12, 18 → 18 = 1·12 + 6, 12 = 2·6 → 6; 12·18/6 = 36. 7, 13 → 1, 91. 0, 5 → 5, 0. 0, 0 → 0, 0.
21, 6 → 21 = 3·6 + 3, 6 = 2·3 → 3; 21·6/3 = 42. 0100, 10 → 100, 10 → 10, 100.
48, 180: 180 = 3·48 + 36, 48 = 1·36 + 12, 36 = 3·12 → 12; 48·180/12 = 48·15 = 720.
1071, 462: 1071 = 2·462 + 147, 462 = 3·147 + 21, 147 = 7·21 → 21; 1071/21 = 51, 51·462 = 23562.
270, 192: 270 = 192 + 78, 192 = 2·78 + 36, 78 = 2·36 + 6, 36 = 6·6 → 6; 45·192 = 8640.

## coprime
35 = 5·7, 64 = 2^6 → 1, 2240. 17, 19 (asal) → 1, 323. 1, 1 → 1, 1. 9 = 3², 28 = 2²·7 → 1, 252.

## divisor-pair
7, 21 → 7, 21. 100, 25 → 25, 100. 1, 99 → 1, 99. 13, 13 → 13, 13.

## same-column
`a_column` = `b_column` = `n`: 12 → 12, 12; 0 → 0, 0; 007 → 7, 7.

## input-digits-max
N, N → N, N. N, 3: N'nin rakam toplamı 288, 9'a bölünür → EBOB 3, EKOK N. N, 1 → 1, N.
10^31 (1 ve 31 sıfır, 32 basamak), 0 → 10^31, 0. 31 sıfır ve `6` (32 karakter), `8` → 6, 8 → 2, 24.
Hemen dışı: 33 basamaklı `1` ve 32 sıfır → INVALID_INPUT; `0` + N (33 karakter) → INVALID_INPUT.

## lcm-digits-max
N = 10^32 − 1 = (10^16 − 1)(10^16 + 1); iki çarpan tek ve farkları 2 → aralarında asal.
9999999999999999, 10000000000000001 → 1, N (32 basamak, geçerli).
2^32 = 4294967296, 5^31 = 4656612873077392578125 → 1, 2·10^31 = `2` ve 31 sıfır (32 basamak, geçerli).
Hemen dışı: 2^32, 5^32 = 23283064365386962890625 → EKOK 10^32 (33 basamak) → INVALID_INPUT.
N, 2: N tek → EKOK 2N = 199999999999999999999999999999998 (33 basamak) → INVALID_INPUT; ilk satır geçerli olsa da.

## no-rows
columns [a, b], rows [] → columns [a, b, g, l], rows []. Satırsızken `gcd_column` = `lcm_column`, tabloda olan
`gcd_column`, bilinmeyen `a_column` → INVALID_INPUT.

## both-zero
0, 0 → 0, 0. 00, 000 → 0, 0.

## one-zero
0, 5 → 5, 0. 9, 0 → 9, 0. 0, N → N, 0. 000, 12 → 12, 0.

## leading-zeros
0100, 10 → 10, 100. 007, 014 → 7, 14. 0001, 0001 → 1, 1. 30 sıfır ve `12` (32 karakter), 18 → 6, 36.
Girdi hücreleri olduğu gibi kalır.

## output-order
Tablo [x, y], `gcd_column` `zz`, `lcm_column` `aa`: çıkış sırası x, y, zz, aa. 6, 4 → 2, 12; 15, 25 → 5, 75.

## unused-columns-untouched
Tablo [not, a, b, etiket]: not (`abc`, boş), etiket (`-4`, `2.0`) aynen. 12, 18 → 6, 36; 7, 13 → 1, 91.

## names-exact
Tablo [A, a]; `a_column` `a`, `b_column` `A`, `gcd_column` `A ` (sonda boşluk; tabloda yok), `lcm_column` `B`.
a = 6, A = 4 → 2, 12. `a_column` `a ` → tabloda yok → INVALID_INPUT. `gcd_column` `a` → tabloda var → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
G = lambda tablo, a="a", b="b", g="g", lc="l": {  # noqa: E731
    "table": tablo, "a_column": a, "b_column": b, "gcd_column": g, "lcm_column": lc}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
AB = ["a", "b"]
ABGL = ["a", "b", "g", "l"]
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
GECERLI = T(AB, [["12", "18"]])
ORNEK = [["12", "18"], ["7", "13"], ["0", "5"], ["0", "0"], ["21", "6"], ["0100", "10"]]
ORTAK = [["48", "180"], ["1071", "462"], ["270", "192"]]
ASAL = [["35", "64"], ["17", "19"], ["1", "1"], ["9", "28"]]
BOLEN = [["7", "21"], ["100", "25"], ["1", "99"], ["13", "13"]]
BASAMAK = [[N, N], [N, "3"], [N, "1"], ["1" + "0" * 31, "0"], ["0" * 31 + "6", "8"]]
EKOK_SINIR = [["9" * 16, "1" + "0" * 15 + "1"], ["4294967296", "4656612873077392578125"]]
SIFIR1 = [["0", "5"], ["9", "0"], ["0", N], ["000", "12"]]
SIFIR2 = [["0", "0"], ["00", "000"]]
ONCU = [["0100", "10"], ["007", "014"], ["0001", "0001"], ["0" * 30 + "12", "18"]]
VEKTORLER = [
    {"id": "ornek-contract", "case": "typical", "covers": ["both-zero", "common-factor", "leading-zeros", "one-zero"],
     "oracle": "common-factor", "input": G(T(AB, ORNEK), g="ebob", lc="ekok"),
     "expected": SONUC(["a", "b", "ebob", "ekok"],
                       EK(ORNEK, [("6", "36"), ("1", "91"), ("5", "0"), ("0", "0"), ("3", "42"), ("10", "100")]))},
    {"id": "common-factor", "case": "typical", "covers": ["common-factor"], "oracle": "common-factor",
     "input": G(T(AB, ORTAK)),
     "expected": SONUC(ABGL, EK(ORTAK, [("12", "720"), ("21", "23562"), ("6", "8640")]))},
    {"id": "coprime", "case": "typical", "covers": ["coprime"], "oracle": "coprime", "input": G(T(AB, ASAL)),
     "expected": SONUC(ABGL, EK(ASAL, [("1", "2240"), ("1", "323"), ("1", "1"), ("1", "252")]))},
    {"id": "divisor-pair", "case": "typical", "covers": ["divisor-pair"], "oracle": "divisor-pair",
     "input": G(T(AB, BOLEN)),
     "expected": SONUC(ABGL, EK(BOLEN, [("7", "21"), ("25", "100"), ("1", "99"), ("13", "13")]))},
    {"id": "same-column", "case": "typical", "covers": ["both-zero", "leading-zeros", "same-column"],
     "oracle": "same-column", "input": G(T(["n"], [["12"], ["0"], ["007"]]), a="n", b="n"),
     "expected": SONUC(["n", "g", "l"], [["12", "12", "12"], ["0", "0", "0"], ["007", "7", "7"]])},
    # sınırlar
    {"id": "input-digits-max", "case": "boundary", "covers": ["input-digits-max", "leading-zeros", "one-zero"],
     "oracle": "input-digits-max", "input": G(T(AB, BASAMAK)),
     "expected": SONUC(ABGL, EK(BASAMAK, [(N, N), ("3", N), ("1", N), ("1" + "0" * 31, "0"), ("2", "24")]))},
    {"id": "input-digits-over", "case": "invalid", "covers": ["input-digits-max"], "oracle": "sozlesme",
     "input": G(T(AB, [["12", "18"], ["1" + "0" * 32, "1"]]))},
    {"id": "input-digits-over-leading-zero", "case": "invalid", "covers": ["input-digits-max"], "oracle": "sozlesme",
     "input": G(T(AB, [["3", "0" + N]]))},
    {"id": "lcm-digits-max", "case": "boundary", "covers": ["lcm-digits-max"], "oracle": "lcm-digits-max",
     "input": G(T(AB, EKOK_SINIR)),
     "expected": SONUC(ABGL, EK(EKOK_SINIR, [("1", N), ("1", "2" + "0" * 31)]))},
    {"id": "lcm-digits-over", "case": "invalid", "covers": ["lcm-digits-max"], "oracle": "sozlesme",
     "input": G(T(AB, [["4294967296", "23283064365386962890625"]]))},
    {"id": "lcm-digits-over-later-row", "case": "invalid", "covers": ["lcm-digits-max"], "oracle": "sozlesme",
     "input": G(T(AB, [["12", "18"], [N, "2"]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": G(T(AB, [])),
     "expected": SONUC(ABGL, [])},
    {"id": "no-rows-same-new-names", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(AB, []), g="r", lc="r")},
    {"id": "no-rows-gcd-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(AB, []), g="b")},
    {"id": "no-rows-unknown-a", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(AB, []), a="c")},
    # uçlar
    {"id": "both-zero", "case": "edge", "covers": ["both-zero"], "oracle": "both-zero", "input": G(T(AB, SIFIR2)),
     "expected": SONUC(ABGL, EK(SIFIR2, [("0", "0"), ("0", "0")]))},
    {"id": "one-zero", "case": "edge", "covers": ["one-zero"], "oracle": "one-zero", "input": G(T(AB, SIFIR1)),
     "expected": SONUC(ABGL, EK(SIFIR1, [("5", "0"), ("9", "0"), (N, "0"), ("12", "0")]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": G(T(AB, ONCU)),
     "expected": SONUC(ABGL, EK(ONCU, [("10", "100"), ("7", "14"), ("1", "1"), ("6", "36")]))},
    {"id": "output-order", "case": "edge", "covers": ["output-order"], "oracle": "output-order",
     "input": G(T(["x", "y"], [["6", "4"], ["15", "25"]]), a="x", b="y", g="zz", lc="aa"),
     "expected": SONUC(["x", "y", "zz", "aa"], [["6", "4", "2", "12"], ["15", "25", "5", "75"]])},
    {"id": "unused-columns-untouched", "case": "edge", "covers": ["unused-columns-untouched"],
     "oracle": "unused-columns-untouched",
     "input": G(T(["not", "a", "b", "etiket"], [["abc", "12", "18", "-4"], ["", "7", "13", "2.0"]])),
     "expected": SONUC(["not", "a", "b", "etiket", "g", "l"],
                       [["abc", "12", "18", "-4", "6", "36"], ["", "7", "13", "2.0", "1", "91"]])},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": G(T(["A", "a"], [["4", "6"]]), a="a", b="A", g="A ", lc="B"),
     "expected": SONUC(["A", "a", "A ", "B"], [["4", "6", "2", "12"]])},
    {"id": "name-not-trimmed", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": G(T(["A", "a"], [["4", "6"]]), a="a ", b="A")},
    {"id": "new-name-case-exists", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": G(T(["A", "a"], [["4", "6"]]), a="A", b="A", g="a")},
    # önkoşullar ve şema
    {"id": "cell-negative", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [["-4", "6"]]))},
    {"id": "cell-decimal", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [["12", "2.0"]]))},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [["12", "18"], ["", "5"]]))},
    {"id": "cell-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [["+4", "6"]]))},
    {"id": "cell-space", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [["12", " 18"]]))},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [["1e3", "6"]]))},
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [[12, "18"]]))},
    {"id": "gcd-equals-lcm-name", "case": "invalid", "oracle": "sozlesme", "input": G(GECERLI, g="r", lc="r")},
    {"id": "lcm-exists", "case": "invalid", "oracle": "sozlesme", "input": G(GECERLI, lc="a")},
    {"id": "unknown-b", "case": "invalid", "oracle": "sozlesme", "input": G(GECERLI, b="c")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": G(T(AB, [["12", "18"], ["7"]]))},
    {"id": "duplicate-header", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["a", "a"], [["12", "18"]]), b="a")},
    {"id": "column-name-number", "case": "invalid", "oracle": "sozlesme", "input": G(GECERLI, a=1)},
    {"id": "missing-lcm-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GECERLI, "a_column": "a", "b_column": "b", "gcd_column": "g"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**G(GECERLI), "decimals": 0}},
]
