from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-filter-rows"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Keep the rows of the shared table that satisfy one comparison on one column, as text by Unicode code "
            "point, exact decimal or YYYY-MM-DD date, in their input order. Use it to select report rows.")
GOVDE = (
    "Tablonun satırlarını tek bir koşula göre süzer: `hücre <operator> value`. Koşulu sağlayan satırlar girdideki "
    "sırasıyla kalır; sütunlar ve hücreler değişmeden döner. Hiç satır kalmazsa sonuç satırsız tablodur.\n\n"
    "İşleçler: `eq` =, `ne` ≠, `lt` <, `le` ≤, `gt` >, `ge` ≥. Karşılaştırma türü `type` ile verilir:\n\n"
    "- `text`: Unicode kod noktası sırası; eşitlik birebir dizgi eşitliğidir; desen uygulanmaz.\n"
    "- `decimal`: hücre ve `value` ondalık metin desenine uyar (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`); sayısal "
    "değerle karşılaştırılır (`1.0` = `1`, `-0` = `0`).\n"
    "- `date`: hücre ve `value` `YYYY-MM-DD` biçiminde, takvimde var olan gün (proleptik Gregoryen, "
    "`0001-01-01`–`9999-12-31`); tarih sırasıyla karşılaştırılır.\n\n"
    "Önkoşullar: `decimal` ve `date` türünde sütundaki her hücre, satır elenecek olsa da, kurala uymalıdır; uymayan "
    "tek hücre bütün girdiyi INVALID_INPUT yapar. `value` satır olmasa da türün kuralına uymalıdır. Her satır "
    "başlık genişliğindedir; `column` tabloda vardır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "column", "operator", "type", "value"],
    "description": "Tablo, süzülecek sütun, işleç, karşılaştırma türü ve karşılaştırılan değer.",
    "properties": {
        "table": TABLO,
        "column": SUTUN_ADI,
        "operator": {"enum": ["eq", "ne", "lt", "le", "gt", "ge"]},
        "type": {"enum": ["text", "decimal", "date"]},
        "value": {"type": "string"},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["date-type", "decimal-type", "text-type"]
SINIRLAR = ["all-match", "date-range", "decimal-fraction-digits-max", "decimal-integer-digits-max",
            "exclusive-bound", "inclusive-bound", "no-match", "no-rows"]
UCLAR = ["astral-codepoint", "codepoint-order", "date-leap-day", "duplicate-rows", "equal-decimal-forms",
         "negative-decimal", "text-exact-equality", "text-numerals"]
KAPSAM = {
    "text-type": "Metin `eq`; diğer sütunlar denetlenmez, satırlar girdi sırasında kalır.",
    "decimal-type": "Ondalık `gt` sayısal değerle (`9` < `10`, `10.5` > `10`); diğer sütun denetlenmez.",
    "date-type": "Tarih `lt` ve `ne`; yıl geçişinde tarih sırası.",
    "inclusive-bound": "`le` ve `ge` değere eşit hücreyi tutar; hemen yanındaki değer (±0.00000001, ±1 gün) "
                       "doğru yanda kalır.",
    "exclusive-bound": "`lt` ve `gt` değere eşit hücreyi eler.",
    "decimal-integer-digits-max": "32 tam basamak kesin karşılaştırılır; 33 basamak hücrede ya da değerde "
                                  "INVALID_INPUT.",
    "decimal-fraction-digits-max": "8 kesir basamağı kesin karşılaştırılır; 9 kesir basamağı INVALID_INPUT.",
    "date-range": "`0001-01-01` ve `9999-12-31` geçerli; `0000-12-31` ve `10000-01-01` INVALID_INPUT.",
    "no-rows": "Satırsız tablo satırsız döner; `value` yine türün kuralına uymalı.",
    "no-match": "Hiç satır kalmazsa sütunlar aynı, `rows` boş.",
    "all-match": "Bütün satırlar koşulu sağlarsa tablo aynen döner.",
    "codepoint-order": "`text` `lt`: boş metin, büyük harf, `_`, önek ve Türkçe harfler kod noktasıyla.",
    "astral-codepoint": "U+FFFF üstündeki karakter U+FF03'ten büyüktür (UTF-16 birim sırası değil).",
    "text-numerals": "`text` türünde rakamlar metin gibi karşılaştırılır: `90` ≥ `9`, `100` < `9`.",
    "text-exact-equality": "`eq`/`ne` birebir: büyük-küçük harf, sondaki boşluk, ayrışık (NFD) biçim farklıdır; "
                           "boş değer boş hücreye eşittir.",
    "equal-decimal-forms": "`-0`, `0`, `0.0` eşit; `1`, `1.00`, `01` eşit; hücreler olduğu gibi döner.",
    "negative-decimal": "Eksi ondalıklar sayısal sırayla: `-10` < `-2` < `-1.5`.",
    "date-leap-day": "`2024-02-29` ve `2000-02-29` geçerli; elenecek satırdaki `2025-02-29` ya da `1900-02-29` "
                     "bütün girdiyi INVALID_INPUT yapar.",
    "duplicate-rows": "Aynı satırlar ayrı ayrı korunur, sıraları değişmez.",
}
ORNEK_GECERLI = "date-type"
ORNEK_GECERSIZ = "decimal-cell-in-dropped-row"
OGRETI = ("Her satırın tek hücresi `value` ile seçilen türde karşılaştırılır: metin kod noktasıyla, ondalık kesin "
          "sayısal değeriyle, tarih takvim sırasıyla. Koşulu sağlayan satırlar sırası bozulmadan kalır. Ondalık ve "
          "tarih türünde sütundaki tek bozuk hücre, elenecek satırda olsa bile, bütün girdiyi geçersiz kılar.")
KAYNAK = ("Kod noktası sırası: Unicode Standardı (skaler değerler). Ondalık karşılaştırma kesin sayısal değerle; "
          "tarih kuralı Gregoryen takvimin proleptik kullanımı (4/100/400 artık yıl kuralı). Beklenen satırlar beceri "
          "koşusundan önce elle seçildi; kod noktaları onaltılık yazıldı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle seçildi. Kalan satırlar girdi sırasındadır; hücreler değişmez. Kod noktaları onaltılık.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; satır kalmazsa `rows` boş dizi, `columns` aynı.
- Desenler bütün dizgiye uygulanır: sondaki satır sonu (`5\\n`), baştaki `+`, `.5`, `1.`, `1e3`, `1,5` ve ASCII
  dışı rakamlar desene uymaz → INVALID_INPUT. Baştaki sıfırlar desene uyar (`01` = 1).
- `date` türünde yıl `0000` desene uyar ama aralık dışıdır → INVALID_INPUT.
- `text` türünde Unicode normalleştirmesi yapılmaz (NFC `é` ile NFD `e`+U+0301 farklıdır).
- Yalnız `column` sütunu denetlenir; diğer sütunlardaki hücreler türün kuralına uymak zorunda değildir.

## text-type
Sütun hat, text, eq `H2`. Girdi: P1 H1, P2 H2, P3 H3, P4 H2 → P2, P4. adet sütunundaki `x`, `-` denetlenmez.

## decimal-type
Sütun adet, decimal, gt `10`. Girdi: a 9, b 10, c 10.5, d 100, e -20, f 2.
Sayısal: 9 ≤ 10, 10 = 10 (gt değil), 10.5 > 10, 100 > 10, -20, 2 küçük → c, d.
(Metin karşılaştırması `9` > `10` ve `2` > `10` derdi; beklenen o değildir.) not sütunundaki `abc` denetlenmez.

## date-type
Sütun son, date, lt `2026-12-12`. Girdi: a 2026-12-11, b 2026-12-12, c 2025-12-31, d 2027-01-01 → a, c.
Sütun son, date, ne `2026-12-12`, aynı girdi → a, c, d.

## inclusive-bound
decimal le `5`: a 4.99999999, b 5, c 5.00000001, d 5.0 → a, b, d (5.0 = 5).
date ge `2026-12-12`: a 2026-12-11, b 2026-12-12, c 2026-12-13 → b, c.

## exclusive-bound
decimal lt `5`, aynı girdi → a (b ve d eşit, elenir; c büyük).
date gt `2026-12-12`, aynı girdi → c.

## decimal-integer-digits-max
v decimal gt 9…98 (31 dokuz ve 8 = 10^32 − 2). Girdi: a 32 dokuz (10^32 − 1), b 31 dokuz ve 8, c −(32 dokuz).
Kesin: a > b → yalnız a. (64 bit kayan noktada a ve b ikisi de 1e32 olur ve hiçbir satır kalmazdı.)
33 basamaklı `100000000000000000000000000000000` elenecek bir satırda → INVALID_INPUT; `value` 33 basamak →
INVALID_INPUT.

## decimal-fraction-digits-max
v decimal eq `1.00000001`. Girdi: a 1.00000001, b 1.00000002, c 1.0000001 (= 1.00000010), d 1 → a.
`1.000000001` (9 kesir basamağı) hücrede ya da değerde → INVALID_INPUT.

## date-range
d date lt `9999-12-31`. Girdi: a 0001-01-01, b 9999-12-31, c 9999-12-30 → a, c.
d date ge `0001-01-01`, aynı girdi → a, b, c (all-match ile de sınanır).
Hemen dışı: hücre `0000-12-31` → INVALID_INPUT; `value` `10000-01-01` (5 basamak yıl) → INVALID_INPUT.

## no-rows
columns [kod, v], rows []; v decimal ge `0` → aynı tablo. `value` `abc` (decimal) ya da `2025-02-29` (date)
satırsız tabloda da → INVALID_INPUT.

## no-match
v decimal gt `100`; girdi 1, 50, 100 → hiçbiri (100 = 100) → columns [kod, v], rows [].

## all-match
d date ge `0001-01-01` (date-range girdisi) → bütün satırlar aynı sırada.

## codepoint-order
ad text lt `a` (61). Girdi (kod, ad): 1 ç (E7), 2 B (42), 3 a (61), 4 "" (boş), 5 Z (5A), 6 _ (5F), 7 ab (61 62),
8 I (49), 9 İ (130).
< 61: B, "", Z, _, I. `a` eşit (lt değil), `ab` önekinden büyük, ç ve İ büyük → 2, 4, 5, 6, 8.

## astral-codepoint
ad text gt `＃` (U+FF03). Girdi: 1 😀 (U+1F600), 2 ｚ (U+FF5A), 3 a (61), 4 ＃ (FF03).
> FF03: 1F600 ve FF5A → 1, 2. (UTF-16 birimleriyle 😀 D83D DE00 olur, D83D < FF03 olduğundan elenirdi.)

## text-numerals
n text ge `9`. Girdi: 10, 9, 100, 2, 90. Kod noktasıyla: "10" < "9", "9" = "9", "100" < "9", "2" < "9",
"90" > "9" (önek) → 9, 90. (decimal türü 10, 9, 100, 90 verirdi.)

## text-exact-equality
sehir text eq `İstanbul` (İ = U+0130). Girdi: 1 İstanbul, 2 istanbul, 3 ISTANBUL, 4 `İstanbul ` (sonda boşluk),
5 I + U+0307 + stanbul (ayrışık), 6 İstanbul → 1, 6.
not text ne `H1`. Girdi: H1, h1, "" (boş), `H1 `, H1 → h1, "", `H1 `.
not text eq "" (boş değer): Girdi: a, "", b, "" → iki boş hücreli satır.

## equal-decimal-forms
v decimal eq `0`. Girdi (kod, v): 1 -0, 2 0, 3 0.0, 4 0.00000000, 5 -0.0, 6 1, 7 0.1 → 1, 2, 3, 4, 5; hücreler
olduğu gibi (`-0`, `0.0` … normalleştirilmez).
v decimal eq `1.0`. Girdi: 1 1, 2 1.00, 3 01, 4 001.000, 5 10, 6 0.1 → 1, 2, 3, 4.

## negative-decimal
v decimal lt `-1.5`. Girdi: a -2, b -1.5, c -1, d -10, e 0 → a, d. (Metin sırasında `-10` < `-1.5` < `-2` olurdu
ve lt yalnız `-10`u tutardı.)

## date-leap-day
d date eq `2024-02-29`. Girdi: a 2024-02-29, b 2024-03-01, c 2000-02-29 → a.
Elenecek satırda `2025-02-29` ya da `1900-02-29` → INVALID_INPUT; `value` `2100-02-29` → INVALID_INPUT.

## duplicate-rows
hat text eq `H1`. Girdi: (H1, 5), (H2, 5), (H1, 5), (H1, 5) → üç (H1, 5) satırı.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUZ = lambda tablo, sutun, islec, tur, deger: {  # noqa: E731
    "table": tablo, "column": sutun, "operator": islec, "type": tur, "value": deger}
SONUC = lambda tablo: {"table": tablo}  # noqa: E731
KV = ["kod", "v"]
KD = ["kod", "d"]
KV_ = lambda *degerler: [[chr(ord("a") + i), d] for i, d in enumerate(degerler)]  # noqa: E731
DOKUZ32 = "9" * 32
DOKUZ31_8 = "9" * 31 + "8"
SINIR_ONDALIK = KV_("4.99999999", "5", "5.00000001", "5.0")
SINIR_TARIH = KV_("2026-12-11", "2026-12-12", "2026-12-13")
TARIH_TIP = KV_("2026-12-11", "2026-12-12", "2025-12-31", "2027-01-01")
ARALIK = KV_("0001-01-01", "9999-12-31", "9999-12-30")
CP = [["1", "ç"], ["2", "B"], ["3", "a"], ["4", ""], ["5", "Z"], ["6", "_"], ["7", "ab"], ["8", "I"], ["9", "İ"]]
SEHIR = [["1", "İstanbul"], ["2", "istanbul"], ["3", "ISTANBUL"], ["4", "İstanbul "], ["5", "İstanbul"],
         ["6", "İstanbul"]]
SIFIR = [["1", "-0"], ["2", "0"], ["3", "0.0"], ["4", "0.00000000"], ["5", "-0.0"], ["6", "1"], ["7", "0.1"]]
BIR = [["1", "1"], ["2", "1.00"], ["3", "01"], ["4", "001.000"], ["5", "10"], ["6", "0.1"]]
VEKTORLER = [
    {"id": "text-type", "case": "typical", "covers": ["text-type"], "oracle": "text-type",
     "input": SUZ(T(["parti", "hat", "adet"], [["P1", "H1", "5"], ["P2", "H2", "x"], ["P3", "H3", "7"],
                                              ["P4", "H2", "-"]]), "hat", "eq", "text", "H2"),
     "expected": SONUC(T(["parti", "hat", "adet"], [["P2", "H2", "x"], ["P4", "H2", "-"]]))},
    {"id": "decimal-type", "case": "typical", "covers": ["decimal-type"], "oracle": "decimal-type",
     "input": SUZ(T(["kod", "adet", "not"], [["a", "9", "abc"], ["b", "10", ""], ["c", "10.5", "abc"],
                                             ["d", "100", "-"], ["e", "-20", "1,5"], ["f", "2", "x"]]),
                  "adet", "gt", "decimal", "10"),
     "expected": SONUC(T(["kod", "adet", "not"], [["c", "10.5", "abc"], ["d", "100", "-"]]))},
    {"id": "date-type", "case": "typical", "covers": ["date-type"], "oracle": "date-type",
     "input": SUZ(T(["kod", "son"], TARIH_TIP), "son", "lt", "date", "2026-12-12"),
     "expected": SONUC(T(["kod", "son"], [["a", "2026-12-11"], ["c", "2025-12-31"]]))},
    {"id": "date-type-ne", "case": "typical", "covers": ["date-type"], "oracle": "date-type",
     "input": SUZ(T(["kod", "son"], TARIH_TIP), "son", "ne", "date", "2026-12-12"),
     "expected": SONUC(T(["kod", "son"], [["a", "2026-12-11"], ["c", "2025-12-31"], ["d", "2027-01-01"]]))},
    # sınırlar
    {"id": "inclusive-decimal-le", "case": "boundary", "covers": ["decimal-type", "inclusive-bound"],
     "oracle": "inclusive-bound", "input": SUZ(T(KV, SINIR_ONDALIK), "v", "le", "decimal", "5"),
     "expected": SONUC(T(KV, [["a", "4.99999999"], ["b", "5"], ["d", "5.0"]]))},
    {"id": "inclusive-date-ge", "case": "boundary", "covers": ["date-type", "inclusive-bound"],
     "oracle": "inclusive-bound", "input": SUZ(T(KV, SINIR_TARIH), "v", "ge", "date", "2026-12-12"),
     "expected": SONUC(T(KV, [["b", "2026-12-12"], ["c", "2026-12-13"]]))},
    {"id": "exclusive-decimal-lt", "case": "boundary", "covers": ["decimal-type", "exclusive-bound"],
     "oracle": "exclusive-bound", "input": SUZ(T(KV, SINIR_ONDALIK), "v", "lt", "decimal", "5"),
     "expected": SONUC(T(KV, [["a", "4.99999999"]]))},
    {"id": "exclusive-date-gt", "case": "boundary", "covers": ["date-type", "exclusive-bound"],
     "oracle": "exclusive-bound", "input": SUZ(T(KV, SINIR_TARIH), "v", "gt", "date", "2026-12-12"),
     "expected": SONUC(T(KV, [["c", "2026-12-13"]]))},
    {"id": "decimal-integer-digits-max", "case": "boundary", "covers": ["decimal-integer-digits-max"],
     "oracle": "decimal-integer-digits-max",
     "input": SUZ(T(KV, KV_(DOKUZ32, DOKUZ31_8, "-" + DOKUZ32)), "v", "gt", "decimal", DOKUZ31_8),
     "expected": SONUC(T(KV, [["a", DOKUZ32]]))},
    {"id": "decimal-integer-digits-over-cell", "case": "invalid", "covers": ["decimal-integer-digits-max"],
     "oracle": "sozlesme", "input": SUZ(T(KV, KV_("5", "1" + "0" * 32)), "v", "lt", "decimal", "10")},
    {"id": "decimal-integer-digits-over-value", "case": "invalid", "covers": ["decimal-integer-digits-max"],
     "oracle": "sozlesme", "input": SUZ(T(KV, KV_("5")), "v", "lt", "decimal", "1" + "0" * 32)},
    {"id": "decimal-fraction-digits-max", "case": "boundary", "covers": ["decimal-fraction-digits-max"],
     "oracle": "decimal-fraction-digits-max",
     "input": SUZ(T(KV, KV_("1.00000001", "1.00000002", "1.0000001", "1")), "v", "eq", "decimal", "1.00000001"),
     "expected": SONUC(T(KV, [["a", "1.00000001"]]))},
    {"id": "decimal-fraction-digits-over-cell", "case": "invalid", "covers": ["decimal-fraction-digits-max"],
     "oracle": "sozlesme", "input": SUZ(T(KV, KV_("1", "1.000000001")), "v", "eq", "decimal", "1")},
    {"id": "decimal-fraction-digits-over-value", "case": "invalid", "covers": ["decimal-fraction-digits-max"],
     "oracle": "sozlesme", "input": SUZ(T(KV, KV_("1")), "v", "eq", "decimal", "1.000000001")},
    {"id": "date-range", "case": "boundary", "covers": ["date-range"], "oracle": "date-range",
     "input": SUZ(T(KD, ARALIK), "d", "lt", "date", "9999-12-31"),
     "expected": SONUC(T(KD, [["a", "0001-01-01"], ["c", "9999-12-30"]]))},
    {"id": "all-match", "case": "boundary", "covers": ["all-match", "date-range"], "oracle": "all-match",
     "input": SUZ(T(KD, ARALIK), "d", "ge", "date", "0001-01-01"), "expected": SONUC(T(KD, ARALIK))},
    {"id": "date-year-zero-cell", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-01-01", "0000-12-31")), "d", "gt", "date", "2026-06-01")},
    {"id": "date-five-digit-year-value", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("9999-12-31")), "d", "lt", "date", "10000-01-01")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SUZ(T(KV, []), "v", "ge", "decimal", "0"), "expected": SONUC(T(KV, []))},
    {"id": "no-rows-bad-decimal-value", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SUZ(T(KV, []), "v", "ge", "decimal", "abc")},
    {"id": "no-rows-bad-date-value", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SUZ(T(KD, []), "d", "eq", "date", "2025-02-29")},
    {"id": "no-match", "case": "boundary", "covers": ["no-match"], "oracle": "no-match",
     "input": SUZ(T(KV, KV_("1", "50", "100")), "v", "gt", "decimal", "100"), "expected": SONUC(T(KV, []))},
    # uçlar
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order"], "oracle": "codepoint-order",
     "input": SUZ(T(["kod", "ad"], CP), "ad", "lt", "text", "a"),
     "expected": SONUC(T(["kod", "ad"], [["2", "B"], ["4", ""], ["5", "Z"], ["6", "_"], ["8", "I"]]))},
    {"id": "astral-codepoint", "case": "edge", "covers": ["astral-codepoint"], "oracle": "astral-codepoint",
     "input": SUZ(T(["kod", "ad"], [["1", "\U0001F600"], ["2", "ｚ"], ["3", "a"], ["4", "＃"]]),
                  "ad", "gt", "text", "＃"),
     "expected": SONUC(T(["kod", "ad"], [["1", "\U0001F600"], ["2", "ｚ"]]))},
    {"id": "text-numerals", "case": "edge", "covers": ["text-numerals"], "oracle": "text-numerals",
     "input": SUZ(T(["n"], [["10"], ["9"], ["100"], ["2"], ["90"]]), "n", "ge", "text", "9"),
     "expected": SONUC(T(["n"], [["9"], ["90"]]))},
    {"id": "text-exact-equality", "case": "edge", "covers": ["text-exact-equality"], "oracle": "text-exact-equality",
     "input": SUZ(T(["kod", "sehir"], SEHIR), "sehir", "eq", "text", "İstanbul"),
     "expected": SONUC(T(["kod", "sehir"], [["1", "İstanbul"], ["6", "İstanbul"]]))},
    {"id": "text-ne", "case": "edge", "covers": ["text-exact-equality", "text-type"], "oracle": "text-exact-equality",
     "input": SUZ(T(["kod", "not"], [["1", "H1"], ["2", "h1"], ["3", ""], ["4", "H1 "], ["5", "H1"]]),
                  "not", "ne", "text", "H1"),
     "expected": SONUC(T(["kod", "not"], [["2", "h1"], ["3", ""], ["4", "H1 "]]))},
    {"id": "text-empty-value", "case": "edge", "covers": ["text-exact-equality"], "oracle": "text-exact-equality",
     "input": SUZ(T(["kod", "not"], [["1", "a"], ["2", ""], ["3", "b"], ["4", ""]]), "not", "eq", "text", ""),
     "expected": SONUC(T(["kod", "not"], [["2", ""], ["4", ""]]))},
    {"id": "equal-decimal-forms-zero", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": SUZ(T(KV, SIFIR), "v", "eq", "decimal", "0"),
     "expected": SONUC(T(KV, SIFIR[:5]))},
    {"id": "equal-decimal-forms-one", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": SUZ(T(KV, BIR), "v", "eq", "decimal", "1.0"),
     "expected": SONUC(T(KV, BIR[:4]))},
    {"id": "negative-decimal", "case": "edge", "covers": ["negative-decimal"], "oracle": "negative-decimal",
     "input": SUZ(T(KV, KV_("-2", "-1.5", "-1", "-10", "0")), "v", "lt", "decimal", "-1.5"),
     "expected": SONUC(T(KV, [["a", "-2"], ["d", "-10"]]))},
    {"id": "date-leap-day", "case": "edge", "covers": ["date-leap-day"], "oracle": "date-leap-day",
     "input": SUZ(T(KD, KV_("2024-02-29", "2024-03-01", "2000-02-29")), "d", "eq", "date", "2024-02-29"),
     "expected": SONUC(T(KD, [["a", "2024-02-29"]]))},
    {"id": "date-feb-29-nonleap-cell", "case": "invalid", "covers": ["date-leap-day"], "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2024-02-29", "2025-02-29")), "d", "eq", "date", "2024-02-29")},
    {"id": "date-feb-29-1900-cell", "case": "invalid", "covers": ["date-leap-day"], "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-12-12", "1900-02-29")), "d", "ge", "date", "2026-01-01")},
    {"id": "date-feb-29-2100-value", "case": "invalid", "covers": ["date-leap-day"], "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2100-03-01")), "d", "lt", "date", "2100-02-29")},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": SUZ(T(["hat", "adet"], [["H1", "5"], ["H2", "5"], ["H1", "5"], ["H1", "5"]]), "hat", "eq", "text", "H1"),
     "expected": SONUC(T(["hat", "adet"], [["H1", "5"], ["H1", "5"], ["H1", "5"]]))},
    # ondalık kuralı
    {"id": "decimal-cell-in-dropped-row", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("20", "abc")), "v", "gt", "decimal", "10")},
    {"id": "decimal-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("5", "")), "v", "ne", "decimal", "5")},
    {"id": "decimal-cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1,5")), "v", "lt", "decimal", "2")},
    {"id": "decimal-value-comma", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "lt", "decimal", "1,5")},
    {"id": "decimal-value-plus", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "eq", "decimal", "+1")},
    {"id": "decimal-value-leading-dot", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "gt", "decimal", ".5")},
    {"id": "decimal-value-trailing-dot", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "gt", "decimal", "1.")},
    {"id": "decimal-value-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "lt", "decimal", "1e3")},
    {"id": "decimal-value-empty", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "eq", "decimal", "")},
    {"id": "decimal-value-trailing-newline", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("5")), "v", "eq", "decimal", "5\n")},
    {"id": "decimal-cell-fullwidth", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1", "５")), "v", "le", "decimal", "9")},
    # tarih kuralı
    {"id": "date-cell-in-dropped-row", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-12-20", "2025-02-30")), "d", "ge", "date", "2026-12-12")},
    {"id": "date-cell-dotted", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-12-20", "12.12.2026")), "d", "ge", "date", "2026-12-12")},
    {"id": "date-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("", "2026-12-20")), "d", "ge", "date", "2026-12-12")},
    {"id": "date-cell-april-31", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-04-31")), "d", "ne", "date", "2026-12-12")},
    {"id": "date-value-single-digit-month", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-01-01")), "d", "ge", "date", "2026-1-01")},
    {"id": "date-value-with-time", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-01-01")), "d", "le", "date", "2026-12-12T00:00:00")},
    {"id": "date-value-month-13", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-01-01")), "d", "le", "date", "2026-13-01")},
    {"id": "date-value-trailing-newline", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KD, KV_("2026-01-01")), "d", "eq", "date", "2026-01-01\n")},
    # şema ve önkoşullar
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "w", "eq", "text", "1")},
    {"id": "unknown-column-no-rows", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, []), "w", "eq", "text", "1")},
    {"id": "bad-operator", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "==", "text", "1")},
    {"id": "bad-operator-case", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "GE", "decimal", "1")},
    {"id": "bad-type", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "eq", "number", "1")},
    {"id": "value-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "eq", "decimal", 1)},
    {"id": "value-null", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, KV_("1")), "v", "eq", "text", None)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": SUZ(T(KV, [["a", "1"], ["b"]]), "kod", "eq", "text", "a")},
    {"id": "missing-value", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in SUZ(T(KV, []), "v", "eq", "text", "1").items() if k != "value"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**SUZ(T(KV, []), "v", "eq", "text", "1"), "limit": 10}},
]
