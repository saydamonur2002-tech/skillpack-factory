from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-group-count"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Group the rows of the shared table by key columns, by exact text equality in first-seen order, and "
            "write the row count of each group. Use it for counts per line, per product, per status or per day.")
GOVDE = (
    "Ortak tablonun satırlarını `keys` sütunlarına göre gruplar ve her grubun satır sayısını `output_column` "
    "sütununa yazar.\n\n"
    "- Çıkış sütunları: `keys` verilen sırayla, ardından `output_column`. Diğer sütunlar düşer.\n"
    "- Gruplar anahtar hücrelerinin birebir dizgi eşitliğiyle belirlenir (`H1` ile `h1` ayrı gruptur); gruplar "
    "ilk görüldükleri sırayla gelir.\n"
    "- Sayı ondalıksız tam sayı metnidir (`3`). Satırsız tablo satırsız sonuç verir.\n\n"
    "Önkoşullar: `keys` en az 1 ad, tekrar yok, hepsi tabloda var; `output_column` anahtarlardan biri değildir ve "
    "tabloda yoktur. Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "keys", "output_column"],
    "description": "Tablo, gruplama sütunları ve sayı sütununun adı.",
    "properties": {
        "table": TABLO,
        "keys": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
        "output_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-key", "single-key"]
SINIRLAR = ["all-distinct", "keys-count", "no-rows", "single-group"]
UCLAR = ["empty-key-cell", "exact-string-key", "first-seen-order", "key-tuple", "keys-order",
         "other-columns-dropped"]
KAPSAM = {
    "single-key": "Tek anahtar; sayılar ilk görülme sırasıyla, diğer sütunlar düşer.",
    "multi-key": "İki anahtar; grup iki anahtar hücresi birlikte eşitse aynıdır.",
    "keys-count": "1 anahtar ve bütün sütunlar anahtar olarak geçerli; boş `keys` ve tekrar eden anahtar "
                  "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: sütunlar `keys` + `output_column`, `rows` boş; adlar yine denetlenir.",
    "single-group": "Bütün satırlar tek grup: 12 satır `12` (iki basamak, ondalıksız).",
    "all-distinct": "Her satır ayrı grup: hepsi `1`.",
    "first-seen-order": "Gruplar anahtar değerine göre sıralanmaz; ilk görülme sırası korunur.",
    "keys-order": "`keys` tablo sırasından farklı verilirse çıkış sütunları `keys` sırasıyla.",
    "exact-string-key": "Birebir eşitlik: `H1`, `h1`, `H1 `, `1`, `01`, `1.0` ayrı gruplar.",
    "empty-key-cell": "Boş anahtar hücresi ve tek boşluk ayrı birer grup değeridir.",
    "key-tuple": "Çok anahtarda demet eşitliği: (`ab`,`c`), (`a`,`bc`), (`a|b`,`c`), (`a`,`b|c`) dört ayrı grup.",
    "other-columns-dropped": "Anahtar olmayan sütunlar denetlenmez ve sonuçta yer almaz (`abc`, `1,5`, boş).",
}
ORNEK_GECERLI = "single-key"
ORNEK_GECERSIZ = "output-is-key"
OGRETI = ("Her satır anahtar hücrelerinin demetine göre bir gruba düşer; aynı demeti taşıyan satırlar sayılır. "
          "Gruplar ilk göründükleri sırada yazılır, sayı tam sayı metnidir. Yalnız anahtarlar ve sayı sütunu "
          "kalır.")
KAYNAK = ("Gruplama ve sayma: SQL `GROUP BY ... COUNT(*)` anlamı; ilk görülme sırası ve metin eşitliği bu "
          "paketin sözleşmesidir. Beklenen sayılar beceri koşusundan önce elle, satırlar tek tek işaretlenerek "
          "sayıldı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle sayıldı: satırlar sırayla okunur; yeni anahtar demeti ilk göründüğü yerde gruba eklenir, sonraki aynı demetler
o grubun sayısını artırır.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir.
- "Yeni yazılacak sütun tabloda yoktur" kuralı `output_column` için, sütun anahtar olmasa ve sonuçta düşecek olsa da
  uygulanır: tabloda var olan bir sütun adı → INVALID_INPUT (sözleşme koşulsuz yazıyor).
- Ondalık metin deseni hiçbir hücreye uygulanmaz; anahtar ve diğer hücreler herhangi bir metin olabilir.
- Boş dizgi bir anahtar değeridir; satır genişliği kuralı bütün satırlara uygulanır.

## single-key
[hat, adet] satırları: (H2, 5), (H1, 7), (H2, x), (H3, 1), (H1, 2), (H2, 9).
H2: satır 1, 3, 6 → 3. H1: satır 2, 5 → 2. H3: satır 4 → 1. İlk görülme sırası H2, H1, H3.
Çıkış [hat, sayi]: (H2, 3), (H1, 2), (H3, 1).

## multi-key
keys [hat, vardiya]. Satırlar: (H1, A), (H1, B), (H2, A), (H1, A), (H2, A), (H1, B), (H1, A).
(H1,A): 1, 4, 7 → 3. (H1,B): 2, 6 → 2. (H2,A): 3, 5 → 2.
Çıkış [hat, vardiya, sayi]: (H1, A, 3), (H1, B, 2), (H2, A, 2).

## keys-count
Bütün sütunlar anahtar: [a, b] satırları (1, 2), (1, 2), (2, 1), (1, 2) → (1,2) 3, (2,1) 1.
Boş `keys` ve ["hat", "hat"] → INVALID_INPUT.

## no-rows
[hat, adet] satırsız, keys [hat], sayi → columns [hat, sayi], rows []. Satırsızken bilinmeyen anahtar ya da anahtarla
aynı `output_column` → INVALID_INPUT.

## single-group
[durum, parti]: 12 satır, durum hep `ok`, parti P01…P12 → (ok, 12).

## all-distinct
[kod]: K3, K1, K2 → (K3, 1), (K1, 1), (K2, 1).

## first-seen-order
[urun]: c, a, b, a, c, c → c 3, a 2, b 1 (alfabetik sıra a, b, c değil).

## keys-order
Tablo [vardiya, hat, adet]: (A, H1, 1), (B, H1, 2), (A, H2, 3), (A, H1, 4). keys [hat, vardiya].
(H1,A): 1, 4 → 2. (H1,B) → 1. (H2,A) → 1. Çıkış [hat, vardiya, sayi]: (H1, A, 2), (H1, B, 1), (H2, A, 1).

## exact-string-key
[kod]: H1, h1, `H1 `, H1, 1, 01, 1.0 → (H1, 2), (h1, 1), (`H1 `, 1), (1, 1), (01, 1), (1.0, 1).

## empty-key-cell
[kod]: "", x, "", " " → ("", 2), (x, 1), (" ", 1).

## key-tuple
keys [a, b]: (ab, c), (a, bc), (ab, c), (a|b, c), (a, b|c) → (ab, c, 2), (a, bc, 1), (a|b, c, 1), (a, b|c, 1).

## other-columns-dropped
[parti, hat, not, miktar]: (P1, H1, abc, 1,5), (P2, H2, "", -), (P3, H1, x, 10). keys [hat], adet →
çıkış [hat, adet]: (H1, 2), (H2, 1). `not` ve `miktar` hücreleri denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
G = lambda tablo, anahtarlar, cikti="sayi": {"table": tablo, "keys": anahtarlar, "output_column": cikti}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
HA = ["hat", "adet"]
TEK = lambda *degerler: [[d] for d in degerler]  # noqa: E731
VEKTORLER = [
    {"id": "single-key", "case": "typical", "covers": ["first-seen-order", "single-key"], "oracle": "single-key",
     "input": G(T(HA, [["H2", "5"], ["H1", "7"], ["H2", "x"], ["H3", "1"], ["H1", "2"], ["H2", "9"]]), ["hat"]),
     "expected": SONUC(["hat", "sayi"], [["H2", "3"], ["H1", "2"], ["H3", "1"]])},
    {"id": "multi-key", "case": "typical", "covers": ["multi-key"], "oracle": "multi-key",
     "input": G(T(["hat", "vardiya"], [["H1", "A"], ["H1", "B"], ["H2", "A"], ["H1", "A"], ["H2", "A"],
                                       ["H1", "B"], ["H1", "A"]]), ["hat", "vardiya"]),
     "expected": SONUC(["hat", "vardiya", "sayi"], [["H1", "A", "3"], ["H1", "B", "2"], ["H2", "A", "2"]])},
    # sınırlar
    {"id": "keys-all-columns", "case": "boundary", "covers": ["keys-count"], "oracle": "keys-count",
     "input": G(T(["a", "b"], [["1", "2"], ["1", "2"], ["2", "1"], ["1", "2"]]), ["a", "b"]),
     "expected": SONUC(["a", "b", "sayi"], [["1", "2", "3"], ["2", "1", "1"]])},
    {"id": "keys-empty", "case": "invalid", "covers": ["keys-count"], "oracle": "sozlesme",
     "input": G(T(HA, [["H1", "1"]]), [])},
    {"id": "keys-duplicate", "case": "invalid", "covers": ["keys-count"], "oracle": "sozlesme",
     "input": G(T(HA, [["H1", "1"]]), ["hat", "hat"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(HA, []), ["hat"]), "expected": SONUC(["hat", "sayi"], [])},
    {"id": "no-rows-unknown-key", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(HA, []), ["vardiya"])},
    {"id": "no-rows-output-is-key", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(HA, []), ["hat"], "hat")},
    {"id": "single-group", "case": "boundary", "covers": ["single-group"], "oracle": "single-group",
     "input": G(T(["durum", "parti"], [["ok", "P%02d" % i] for i in range(1, 13)]), ["durum"]),
     "expected": SONUC(["durum", "sayi"], [["ok", "12"]])},
    {"id": "all-distinct", "case": "boundary", "covers": ["all-distinct"], "oracle": "all-distinct",
     "input": G(T(["kod"], TEK("K3", "K1", "K2")), ["kod"]),
     "expected": SONUC(["kod", "sayi"], [["K3", "1"], ["K1", "1"], ["K2", "1"]])},
    # uçlar
    {"id": "first-seen-order", "case": "edge", "covers": ["first-seen-order"], "oracle": "first-seen-order",
     "input": G(T(["urun"], TEK("c", "a", "b", "a", "c", "c")), ["urun"]),
     "expected": SONUC(["urun", "sayi"], [["c", "3"], ["a", "2"], ["b", "1"]])},
    {"id": "keys-order", "case": "edge", "covers": ["keys-order"], "oracle": "keys-order",
     "input": G(T(["vardiya", "hat", "adet"], [["A", "H1", "1"], ["B", "H1", "2"], ["A", "H2", "3"],
                                              ["A", "H1", "4"]]), ["hat", "vardiya"]),
     "expected": SONUC(["hat", "vardiya", "sayi"], [["H1", "A", "2"], ["H1", "B", "1"], ["H2", "A", "1"]])},
    {"id": "exact-string-key", "case": "edge", "covers": ["exact-string-key"], "oracle": "exact-string-key",
     "input": G(T(["kod"], TEK("H1", "h1", "H1 ", "H1", "1", "01", "1.0")), ["kod"]),
     "expected": SONUC(["kod", "sayi"], [["H1", "2"], ["h1", "1"], ["H1 ", "1"], ["1", "1"], ["01", "1"],
                                         ["1.0", "1"]])},
    {"id": "empty-key-cell", "case": "edge", "covers": ["empty-key-cell"], "oracle": "empty-key-cell",
     "input": G(T(["kod"], TEK("", "x", "", " ")), ["kod"]),
     "expected": SONUC(["kod", "sayi"], [["", "2"], ["x", "1"], [" ", "1"]])},
    {"id": "key-tuple", "case": "edge", "covers": ["key-tuple"], "oracle": "key-tuple",
     "input": G(T(["a", "b"], [["ab", "c"], ["a", "bc"], ["ab", "c"], ["a|b", "c"], ["a", "b|c"]]), ["a", "b"]),
     "expected": SONUC(["a", "b", "sayi"], [["ab", "c", "2"], ["a", "bc", "1"], ["a|b", "c", "1"],
                                            ["a", "b|c", "1"]])},
    {"id": "other-columns-dropped", "case": "edge", "covers": ["other-columns-dropped"],
     "oracle": "other-columns-dropped",
     "input": G(T(["parti", "hat", "not", "miktar"], [["P1", "H1", "abc", "1,5"], ["P2", "H2", "", "-"],
                                                      ["P3", "H1", "x", "10"]]), ["hat"], "adet"),
     "expected": SONUC(["hat", "adet"], [["H1", "2"], ["H2", "1"]])},
    # önkoşullar ve şema
    {"id": "output-is-key", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HA, [["H1", "1"]]), ["hat"], "hat")},
    {"id": "output-exists-nonkey", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HA, [["H1", "1"]]), ["hat"], "adet")},
    {"id": "output-empty-name", "case": "invalid", "oracle": "sozlesme", "input": G(T(HA, [["H1", "1"]]), ["hat"], "")},
    {"id": "unknown-key", "case": "invalid", "oracle": "sozlesme", "input": G(T(HA, [["H1", "1"]]), ["Hat"])},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HA, [["H1", "1"], ["H2"]]), ["hat"])},
    {"id": "cell-null", "case": "invalid", "oracle": "sozlesme", "input": G(T(HA, [["H1", None]]), ["hat"])},
    {"id": "keys-not-array", "case": "invalid", "oracle": "sozlesme", "input": G(T(HA, [["H1", "1"]]), "hat")},
    {"id": "output-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HA, [["H1", "1"]]), ["hat"], 1)},
    {"id": "missing-output", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(HA, []), "keys": ["hat"]}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(HA, []), ["hat"]), "sort": True}},
]
