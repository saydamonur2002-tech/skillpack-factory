from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-join"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Inner-join two shared tables on key columns with the same name, by exact text equality, keeping left "
            "row order and allowing many-to-many matches. Use it to bring prices, plans or master data next to rows.")
GOVDE = (
    "İki ortak tabloyu (`left`, `right`) `keys` listesindeki ortak adlı anahtar sütunlarla iç birleşimle "
    "birleştirir.\n\n"
    "- Eşleşme: anahtar hücrelerinin hepsi birebir dizgi eşitse; kırpma, büyük/küçük harf dönüşümü ya da sayısal "
    "yorum yoktur (`1` ile `1.0` ayrıdır).\n"
    "- Çıkış sütunları: `left` sütunları kendi sırasıyla, ardından `right` sütunlarından anahtar olmayanlar kendi "
    "sırasıyla. Anahtar olmayan bir `right` sütun adı `left`'te de varsa girdi geçersizdir.\n"
    "- Çıkış satırları: `left` satır sırasıyla; her `left` satırı için eşleşen `right` satırları `right` sırasıyla "
    "(çoğa çok eşleşme izinli). Eşleşmeyen satırlar düşer; hiç eşleşme yoksa sonuç satırsız tablodur.\n"
    "- Hücreler değiştirilmeden aynen taşınır.\n\n"
    "Önkoşullar: `keys` en az 1 ad, tekrar yok; her ad iki tabloda da vardır. Her satır başlık genişliğindedir. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["left", "right", "keys"],
    "description": "Sol tablo, sağ tablo ve iki tabloda da bulunan anahtar sütun adları.",
    "properties": {
        "left": TABLO,
        "right": TABLO,
        "keys": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-key", "single-key"]
SINIRLAR = ["keys-count", "no-match", "no-rows", "right-key-columns-only"]
UCLAR = ["cells-verbatim", "column-collision", "empty-key-cell", "exact-string-key", "key-position",
         "key-tuple", "many-to-many"]
KAPSAM = {
    "single-key": "Tek anahtar; eşleşmeyen sol satır düşer, kullanılmayan sağ satır sonuca girmez.",
    "multi-key": "İki anahtar, sağ tabloda farklı sütun sırasıyla; satır ancak iki anahtar da eşitse eşleşir.",
    "keys-count": "1 anahtar ve tablonun bütün ortak sütunları anahtar olarak geçerli; boş `keys` ve tekrar "
                  "eden anahtar INVALID_INPUT.",
    "no-match": "Hiç eşleşme yoksa sütunlar tam, `rows` boş.",
    "no-rows": "Sol, sağ ya da ikisi de satırsız: `rows` boş; anahtar ve çakışma kuralları yine uygulanır.",
    "right-key-columns-only": "Sağ tablo yalnız anahtar sütunlarından oluşur: çıkış sütunları sol sütunlardır; "
                              "sağdaki tekrar eden anahtar sol satırı çoğaltır.",
    "many-to-many": "Çoğa çok: her sol satır için eşleşen sağ satırlar sağ sırasıyla (sıralanmaz).",
    "column-collision": "Ortak adlı anahtar sütun bir kez yazılır; anahtar olmayan ortak sütun adı satır olsa da "
                        "olmasa da INVALID_INPUT.",
    "key-position": "Anahtar iki tabloda farklı konumda: sol sütunlar aynen, sağın anahtar olmayanları sağ "
                    "sırasıyla eklenir.",
    "exact-string-key": "Birebir dizgi eşitliği: `H1`/`h1`/`H1 `, `1`/`01`/`1.0`, NFC/NFD `é` ayrıdır.",
    "empty-key-cell": "Boş anahtar hücresi boş anahtar hücresiyle, tek boşluk tek boşlukla eşleşir.",
    "key-tuple": "Çok anahtarda birleştirme değerlerin birleşik metniyle değil, demetle yapılır: (`ab`,`c`) ile "
                 "(`a`,`bc`) ayrıdır.",
    "cells-verbatim": "Hücreler ondalık sayılmaz ve olduğu gibi taşınır (`1,5`, ` 7 `, `-0`, `0012`, boş).",
}
ORNEK_GECERLI = "single-key"
ORNEK_GECERSIZ = "column-collision-nonkey"
OGRETI = ("İç birleşim: sol tablonun her satırı, anahtar hücrelerinin hepsi birebir aynı olan her sağ satırla bir "
          "çıkış satırı verir. Sıra sol satır sırası, sonra sağ satır sırasıdır; eşleşmeyen satır düşer. Anahtar "
          "olmayan sütun adları iki tabloda çakışırsa hangi değerin yazılacağı belirsiz olduğundan girdi reddedilir.")
KAYNAK = ("İç birleşim tanımı: ilişkisel cebirdeki doğal birleşimin ortak adlı anahtarlarla sınırlı biçimi (SQL "
          "`INNER JOIN ... USING (...)`), satır sırası bu paketin sözleşmesidir. Beklenen tablolar beceri koşusundan "
          "önce elle, her sol satır için sağ tablo baştan sona taranarak yazıldı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı: her sol satır için sağ tablo baştan sona taranır, bütün anahtar hücreleri birebir eşit olan her sağ
satır için bir çıkış satırı yazılır (sol hücreler + sağın anahtar olmayan hücreleri).

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir (diğer tablo becerileri gibi).
- Sözleşmedeki ondalık metin deseni satırı bu beceride hiçbir hücreye uygulanmaz: birleşim hücreleri yorumlamaz,
  `1,5`, boş ve `abc` hücreleri geçerlidir. "Kurala uymayan hücre" yalnız satır genişliği kuralıdır.
- Satır genişliği kuralı eşleşmeyecek satırlara da uygulanır (iki tabloda da).
- Boş dizgi ve boşluk da birer anahtar değeridir (NULL anlamı yoktur): `""` = `""`.
- Çakışma kuralı satır olmasa da uygulanır (sözleşme koşulsuz yazıyor).

## single-key
left [urun, bilesen, miktar_kg]: (Kek, un, 0.450), (Kek, seker, 0.200), (Kurabiye, un, 0.300),
(Kurabiye, vanilin, 0.002). right [bilesen, birim_fiyat_tl]: (seker, 32.40), (un, 18.75), (tuz, 9.90).
Kek/un → un 18.75; Kek/seker → seker 32.40; Kurabiye/un → un 18.75; vanilin sağda yok → düşer. tuz kullanılmaz.
Çıkış [urun, bilesen, miktar_kg, birim_fiyat_tl]: (Kek, un, 0.450, 18.75), (Kek, seker, 0.200, 32.40),
(Kurabiye, un, 0.300, 18.75). Sağ tablo sırası (seker önce) çıkış sırasını değiştirmez.

## multi-key
keys [hat, tarih]. left [hat, tarih, uretim]: (H1, 2026-12-01, 100), (H1, 2026-12-02, 110), (H2, 2026-12-01, 90),
(H2, 2026-12-03, 95). right [tarih, hat, plan]: (2026-12-01, H2, 92), (2026-12-01, H1, 105),
(2026-12-02, H2, 88), (2026-12-03, H2, 100).
H1/12-01 → 105. H1/12-02: sağda 12-02 yalnız H2 ile → düşer. H2/12-01 → 92. H2/12-03 → 100.
Çıkış [hat, tarih, uretim, plan]: (H1, 2026-12-01, 100, 105), (H2, 2026-12-01, 90, 92), (H2, 2026-12-03, 95, 100).

## keys-count
1 anahtar: single-key. Bütün ortak sütunlar anahtar: left [a, b, x], right [b, a]; keys [a, b].
left (1, 2, L1), (1, 3, L2), (2, 2, L3); right (2, 1), (2, 2) → (a=1,b=2) eşleşir, (1,3) yok, (a=2,b=2) eşleşir:
çıkış [a, b, x]: (1, 2, L1), (2, 2, L3). Boş `keys` [] ve ["kod", "kod"] → INVALID_INPUT (en az 1, tekrar yok).

## no-match
left [kod, ad] (A, x), (B, y); right [kod, fiyat] (a, 1), (C, 2) → hiç eşleşme (`A` ≠ `a`):
columns [kod, ad, fiyat], rows [].

## no-rows
left satırsız, right (A, 1) → columns [kod, ad, fiyat], rows []. left (A, x), right satırsız → aynı.
İkisi de satırsız → aynı. Satırsızken anahtar sağda yoksa ya da anahtar olmayan ortak sütun varsa → INVALID_INPUT.

## right-key-columns-only
left [kod, ad] (1, a), (2, b), (3, c); right [kod] (3), (2), (3). Sağın anahtar olmayan sütunu yok → çıkış
sütunları [kod, ad]. Sol sırasıyla: 1 eşleşmez; 2 bir kez; 3 iki kez → (2, b), (3, c), (3, c).

## many-to-many
left [k, l]: (x, L1), (y, L2), (x, L3). right [k, r]: (x, r-b), (z, r-z), (x, r-a), (y, r-y).
x → r-b sonra r-a (sağ sırası; harf sırasına göre dizilmez). Çıkış [k, l, r]: (x, L1, r-b), (x, L1, r-a),
(y, L2, r-y), (x, L3, r-b), (x, L3, r-a). 5 satır.

## column-collision
Anahtar ortak adı bir kez yazılır (single-key: bilesen bir kez). left [kod, ad, fiyat], right [kod, fiyat]:
fiyat anahtar değil ve iki tabloda var → INVALID_INPUT; iki tablo satırsızken de INVALID_INPUT.

## key-position
left [a, kod, b] (1, K1, 2), (3, K2, 4); right [c, kod, d] (5, K2, 6), (7, K1, 8).
Çıkış [a, kod, b, c, d]: (1, K1, 2, 7, 8), (3, K2, 4, 5, 6).

## exact-string-key
left [kod, sol]: (H1, a), (h1, b), (`H1 `, c), (1, d), (01, e), (1.0, f), (é U+00E9, g), (e + U+0301, h).
right [kod, sag]: (H1, R1), (1, R2), (e + U+0301, R3).
Birebir eşitlik: H1 → R1; 1 → R2; e + U+0301 → R3. h1, `H1 `, 01, 1.0 ve NFC é eşleşmez.
Çıkış [kod, sol, sag]: (H1, a, R1), (1, d, R2), (e + U+0301, h, R3).

## empty-key-cell
left [kod, sol]: ("", L1), (x, L2), (" ", L3). right [kod, sag]: (" ", R2), ("", R0), (x, R1).
"" = "" → R0; x → R1; " " = " " → R2. Çıkış: ("", L1, R0), (x, L2, R1), (" ", L3, R2).

## key-tuple
keys [a, b]. left [a, b, sol]: (ab, c, L1), (a, bc, L2), (a|b, c, L3), (a, x, L4).
right [a, b, sag]: (a, bc, R1), (ab, c, R2), (a, b|c, R3), (a, y, R4).
(ab,c) → R2; (a,bc) → R1; (a|b,c) ile (a,b|c) ayrı → düşer; (a,x) ile (a,y) yalnız a eşit → düşer.
Çıkış [a, b, sol, sag]: (ab, c, L1, R2), (a, bc, L2, R1).

## cells-verbatim
left [kod, miktar, not]: (K1, `1,5`, ` 7 `), (K2, `-0`, ""); right [kod, deger]: (K2, `0012`), (K1, abc).
Çıkış [kod, miktar, not, deger]: (K1, `1,5`, ` 7 `, abc), (K2, `-0`, "", `0012`); hücreler değişmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
J = lambda sol, sag, anahtarlar: {"left": sol, "right": sag, "keys": anahtarlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
NFD_E = "é"
RECETE = T(["urun", "bilesen", "miktar_kg"], [["Kek", "un", "0.450"], ["Kek", "seker", "0.200"],
                                              ["Kurabiye", "un", "0.300"], ["Kurabiye", "vanilin", "0.002"]])
FIYAT = T(["bilesen", "birim_fiyat_tl"], [["seker", "32.40"], ["un", "18.75"], ["tuz", "9.90"]])
KA = ["kod", "ad"]
KF = ["kod", "fiyat"]
KAF = ["kod", "ad", "fiyat"]
VEKTORLER = [
    {"id": "single-key", "case": "typical", "covers": ["keys-count", "single-key"], "oracle": "single-key",
     "input": J(RECETE, FIYAT, ["bilesen"]),
     "expected": SONUC(["urun", "bilesen", "miktar_kg", "birim_fiyat_tl"],
                       [["Kek", "un", "0.450", "18.75"], ["Kek", "seker", "0.200", "32.40"],
                        ["Kurabiye", "un", "0.300", "18.75"]])},
    {"id": "multi-key", "case": "typical", "covers": ["key-position", "multi-key"], "oracle": "multi-key",
     "input": J(T(["hat", "tarih", "uretim"], [["H1", "2026-12-01", "100"], ["H1", "2026-12-02", "110"],
                                              ["H2", "2026-12-01", "90"], ["H2", "2026-12-03", "95"]]),
                T(["tarih", "hat", "plan"], [["2026-12-01", "H2", "92"], ["2026-12-01", "H1", "105"],
                                            ["2026-12-02", "H2", "88"], ["2026-12-03", "H2", "100"]]),
                ["hat", "tarih"]),
     "expected": SONUC(["hat", "tarih", "uretim", "plan"],
                       [["H1", "2026-12-01", "100", "105"], ["H2", "2026-12-01", "90", "92"],
                        ["H2", "2026-12-03", "95", "100"]])},
    # sınırlar
    {"id": "keys-all-common-columns", "case": "boundary", "covers": ["keys-count", "multi-key"],
     "oracle": "keys-count",
     "input": J(T(["a", "b", "x"], [["1", "2", "L1"], ["1", "3", "L2"], ["2", "2", "L3"]]),
                T(["b", "a"], [["2", "1"], ["2", "2"]]), ["a", "b"]),
     "expected": SONUC(["a", "b", "x"], [["1", "2", "L1"], ["2", "2", "L3"]])},
    {"id": "keys-empty", "case": "invalid", "covers": ["keys-count"], "oracle": "sozlesme",
     "input": J(T(KA, [["A", "x"]]), T(KF, [["A", "1"]]), [])},
    {"id": "keys-duplicate", "case": "invalid", "covers": ["keys-count"], "oracle": "sozlesme",
     "input": J(T(KA, [["A", "x"]]), T(KF, [["A", "1"]]), ["kod", "kod"])},
    {"id": "no-match", "case": "boundary", "covers": ["exact-string-key", "no-match"], "oracle": "no-match",
     "input": J(T(KA, [["A", "x"], ["B", "y"]]), T(KF, [["a", "1"], ["C", "2"]]), ["kod"]),
     "expected": SONUC(KAF, [])},
    {"id": "no-rows-left", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": J(T(KA, []), T(KF, [["A", "1"]]), ["kod"]), "expected": SONUC(KAF, [])},
    {"id": "no-rows-right", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": J(T(KA, [["A", "x"]]), T(KF, []), ["kod"]), "expected": SONUC(KAF, [])},
    {"id": "no-rows-both", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": J(T(KA, []), T(KF, []), ["kod"]), "expected": SONUC(KAF, [])},
    {"id": "no-rows-key-missing-right", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": J(T(KA, []), T(["id", "fiyat"], []), ["kod"])},
    {"id": "no-rows-collision", "case": "invalid", "covers": ["column-collision", "no-rows"], "oracle": "sozlesme",
     "input": J(T(KAF, []), T(KF, []), ["kod"])},
    {"id": "right-key-columns-only", "case": "boundary", "covers": ["right-key-columns-only"],
     "oracle": "right-key-columns-only",
     "input": J(T(KA, [["1", "a"], ["2", "b"], ["3", "c"]]), T(["kod"], [["3"], ["2"], ["3"]]), ["kod"]),
     "expected": SONUC(KA, [["2", "b"], ["3", "c"], ["3", "c"]])},
    # uçlar
    {"id": "many-to-many", "case": "edge", "covers": ["many-to-many"], "oracle": "many-to-many",
     "input": J(T(["k", "l"], [["x", "L1"], ["y", "L2"], ["x", "L3"]]),
                T(["k", "r"], [["x", "r-b"], ["z", "r-z"], ["x", "r-a"], ["y", "r-y"]]), ["k"]),
     "expected": SONUC(["k", "l", "r"], [["x", "L1", "r-b"], ["x", "L1", "r-a"], ["y", "L2", "r-y"],
                                         ["x", "L3", "r-b"], ["x", "L3", "r-a"]])},
    {"id": "column-collision-key-once", "case": "edge", "covers": ["column-collision"], "oracle": "column-collision",
     "input": J(T(KA, [["A", "x"]]), T(KF, [["A", "1"]]), ["kod"]),
     "expected": SONUC(KAF, [["A", "x", "1"]])},
    {"id": "column-collision-nonkey", "case": "invalid", "covers": ["column-collision"], "oracle": "sozlesme",
     "input": J(T(KAF, [["A", "x", "5"]]), T(KF, [["A", "1"]]), ["kod"])},
    {"id": "key-position", "case": "edge", "covers": ["key-position"], "oracle": "key-position",
     "input": J(T(["a", "kod", "b"], [["1", "K1", "2"], ["3", "K2", "4"]]),
                T(["c", "kod", "d"], [["5", "K2", "6"], ["7", "K1", "8"]]), ["kod"]),
     "expected": SONUC(["a", "kod", "b", "c", "d"], [["1", "K1", "2", "7", "8"], ["3", "K2", "4", "5", "6"]])},
    {"id": "exact-string-key", "case": "edge", "covers": ["exact-string-key"], "oracle": "exact-string-key",
     "input": J(T(["kod", "sol"], [["H1", "a"], ["h1", "b"], ["H1 ", "c"], ["1", "d"], ["01", "e"], ["1.0", "f"],
                                   ["é", "g"], [NFD_E, "h"]]),
                T(["kod", "sag"], [["H1", "R1"], ["1", "R2"], [NFD_E, "R3"]]), ["kod"]),
     "expected": SONUC(["kod", "sol", "sag"], [["H1", "a", "R1"], ["1", "d", "R2"], [NFD_E, "h", "R3"]])},
    {"id": "empty-key-cell", "case": "edge", "covers": ["empty-key-cell"], "oracle": "empty-key-cell",
     "input": J(T(["kod", "sol"], [["", "L1"], ["x", "L2"], [" ", "L3"]]),
                T(["kod", "sag"], [[" ", "R2"], ["", "R0"], ["x", "R1"]]), ["kod"]),
     "expected": SONUC(["kod", "sol", "sag"], [["", "L1", "R0"], ["x", "L2", "R1"], [" ", "L3", "R2"]])},
    {"id": "key-tuple", "case": "edge", "covers": ["key-tuple", "multi-key"], "oracle": "key-tuple",
     "input": J(T(["a", "b", "sol"], [["ab", "c", "L1"], ["a", "bc", "L2"], ["a|b", "c", "L3"], ["a", "x", "L4"]]),
                T(["a", "b", "sag"], [["a", "bc", "R1"], ["ab", "c", "R2"], ["a", "b|c", "R3"], ["a", "y", "R4"]]),
                ["a", "b"]),
     "expected": SONUC(["a", "b", "sol", "sag"], [["ab", "c", "L1", "R2"], ["a", "bc", "L2", "R1"]])},
    {"id": "cells-verbatim", "case": "edge", "covers": ["cells-verbatim"], "oracle": "cells-verbatim",
     "input": J(T(["kod", "miktar", "not"], [["K1", "1,5", " 7 "], ["K2", "-0", ""]]),
                T(["kod", "deger"], [["K2", "0012"], ["K1", "abc"]]), ["kod"]),
     "expected": SONUC(["kod", "miktar", "not", "deger"], [["K1", "1,5", " 7 ", "abc"], ["K2", "-0", "", "0012"]])},
    # önkoşullar ve şema
    {"id": "key-missing-left", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(["id", "ad"], [["A", "x"]]), T(KF, [["A", "1"]]), ["kod"])},
    {"id": "key-missing-right", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(KA, [["A", "x"]]), T(["id", "fiyat"], [["A", "1"]]), ["kod"])},
    {"id": "row-width-left", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(KA, [["A", "x"], ["B"]]), T(KF, [["A", "1"]]), ["kod"])},
    {"id": "row-width-right-unmatched", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(KA, [["A", "x"]]), T(KF, [["A", "1"], ["Z", "2", "fazla"]]), ["kod"])},
    {"id": "duplicate-column-name", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(["kod", "kod"], [["A", "A"]]), T(KF, [["A", "1"]]), ["kod"])},
    {"id": "empty-key-name", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(KA, [["A", "x"]]), T(KF, [["A", "1"]]), [""])},
    {"id": "keys-not-array", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(KA, [["A", "x"]]), T(KF, [["A", "1"]]), "kod")},
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": J(T(KA, [["A", 5]]), T(KF, [["A", "1"]]), ["kod"])},
    {"id": "missing-right", "case": "invalid", "oracle": "sozlesme",
     "input": {"left": T(KA, []), "keys": ["kod"]}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**J(T(KA, []), T(KF, []), ["kod"]), "how": "left"}},
]
