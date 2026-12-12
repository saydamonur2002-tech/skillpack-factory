from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-column-multiply"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Multiply a decimal column by another column or by a constant and append the rounded product as a new "
            "column of the shared table. Use it for amounts like minutes times machines or price times quantity.")
GOVDE = (
    "Her satırda `left_column` değerini `right` ile çarpar (`right.column` başka bir sütun ya da `right.constant` "
    "sabit ondalık) ve sonucu `result_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası "
    "değişmez.\n\n"
    "Birimler: değerler birimsiz ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç). Çarpım kesin "
    "hesaplanır, sonra `decimals` (0–8) kesir basamağına `rounding` kuralıyla (`half_up` ya da `half_even`) "
    "yuvarlanır ve tam o kadar kesir basamağıyla yazılır. `-0` yazılmaz, `0` yazılır.\n\n"
    "Önkoşullar: kullanılan sütunlar tabloda var; `result_column` tabloda yok; çarpılan hücreler ondalık metin. "
    "Sonuç 32 tam basamağı aşarsa girdi geçersizdir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "left_column", "right", "result_column", "decimals", "rounding"],
    "description": "Tablo, çarpılacak sütun, sağ çarpan (sütun ya da sabit), yeni sütun adı ve yuvarlama.",
    "properties": {
        "table": TABLO, "left_column": SUTUN_ADI, "result_column": SUTUN_ADI,
        "right": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "rounding": {"enum": ["half_up", "half_even"]},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-times-column", "column-times-constant"]
SINIRLAR = ["decimals-max", "integer-digits-max", "no-rows"]
UCLAR = ["half-rounding", "negative-zero"]
KAPSAM = {
    "column-times-column": "Sağ çarpan aynı satırdaki başka bir sütun.",
    "column-times-constant": "Sağ çarpan bütün satırlar için aynı sabit.",
    "decimals-max": "`decimals` 8 geçerli; 9 şemayla reddedilir.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tabloda yalnız yeni sütun adı eklenir.",
    "half-rounding": "Tam yarıda `half_up` yukarı, `half_even` çift basamağa yuvarlar.",
    "negative-zero": "Sıfıra yuvarlanan negatif çarpım `0.00` yazılır, `-0.00` değil.",
}
ORNEK_GECERLI = "column-times-constant"
ORNEK_GECERSIZ = "result-exists"
OGRETI = ("İki ondalığın çarpımı kesin hesaplanır, yalnız sonda bir kez istenen basamağa yuvarlanır. Yeni sütun en "
          "sona eklenir; var olan sütunun üzerine yazılmaz.")
KAYNAK = "Hesap: CPython standart kütüphanesi `decimal` (100 basamak bağlam), ortak `fabrika/tablo.py` gömülü."

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Çarpım kesin, yuvarlama sonda.

## column-times-column
makine_dk = calisma_dk × makine_sayisi, 1 kesir, half_up: 420 × 2 = 840 → 840.0; 397.5 × 3 = 1192.5 → 1192.5;
-2.5 × 2 = -5 → -5.0.

## column-times-constant
calisma_dk = calisma_saat × 60, 0 kesir, half_up: 7.25 × 60 = 435 → 435; 0.5 × 60 = 30 → 30.

## decimals-max
0.12345678 × 1.5 = 0.185185170 → 8 kesir, half_even: 0.18518517.

## integer-digits-max
99999999999999999999999999999999 (32 dokuz) × 1 = aynı değer, 0 kesir. × 10 = 33 basamak → INVALID_INPUT.

## no-rows
Satır yok; columns [v, v2], rows [].

## half-rounding
0.125 × 1 = 0.125 → 2 kesir: half_up 0.13, half_even 0.12 (2 çift).

## negative-zero
-0.001 × 1 = -0.001 → 2 kesir half_up: -0.00 → 0.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CARP = lambda tablo, sol, sag, sonuc, basamak, kural: {  # noqa: E731
    "table": tablo, "left_column": sol, "right": sag, "result_column": sonuc, "decimals": basamak, "rounding": kural}
TEK = T(["v"], [["0.125"]])
VEKTORLER = [
    {"id": "column-times-column", "case": "typical", "covers": ["column-times-column"], "oracle": "column-times-column",
     "input": CARP(T(["hat", "calisma_dk", "makine_sayisi"], [["H1", "420", "2"], ["H2", "397.5", "3"], ["H3", "-2.5", "2"]]),
                   "calisma_dk", {"column": "makine_sayisi"}, "makine_dk", 1, "half_up"),
     "expected": {"table": T(["hat", "calisma_dk", "makine_sayisi", "makine_dk"],
                             [["H1", "420", "2", "840.0"], ["H2", "397.5", "3", "1192.5"], ["H3", "-2.5", "2", "-5.0"]])}},
    {"id": "column-times-constant", "case": "typical", "covers": ["column-times-constant"],
     "oracle": "column-times-constant",
     "input": CARP(T(["hat", "calisma_saat"], [["H1", "7.25"], ["H2", "0.5"]]), "calisma_saat", {"constant": "60"},
                   "calisma_dk", 0, "half_up"),
     "expected": {"table": T(["hat", "calisma_saat", "calisma_dk"], [["H1", "7.25", "435"], ["H2", "0.5", "30"]])}},
    {"id": "decimals-max", "case": "boundary", "covers": ["decimals-max"], "oracle": "decimals-max",
     "input": CARP(T(["v"], [["0.12345678"]]), "v", {"constant": "1.5"}, "v2", 8, "half_even"),
     "expected": {"table": T(["v", "v2"], [["0.12345678", "0.18518517"]])}},
    {"id": "decimals-over", "case": "invalid", "covers": ["decimals-max"], "oracle": "sozlesme",
     "input": CARP(T(["v"], [["1"]]), "v", {"constant": "1"}, "v2", 9, "half_even")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": CARP(T(["v"], [["9" * 32]]), "v", {"constant": "1"}, "v2", 0, "half_up"),
     "expected": {"table": T(["v", "v2"], [["9" * 32, "9" * 32]])}},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CARP(T(["v"], [["9" * 32]]), "v", {"constant": "10"}, "v2", 0, "half_up")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CARP(T(["v"], []), "v", {"constant": "2"}, "v2", 0, "half_up"), "expected": {"table": T(["v", "v2"], [])}},
    {"id": "half-up", "case": "edge", "covers": ["half-rounding"], "oracle": "half-rounding",
     "input": CARP(TEK, "v", {"constant": "1"}, "v2", 2, "half_up"), "expected": {"table": T(["v", "v2"], [["0.125", "0.13"]])}},
    {"id": "half-even", "case": "edge", "covers": ["half-rounding"], "oracle": "half-rounding",
     "input": CARP(TEK, "v", {"constant": "1"}, "v2", 2, "half_even"),
     "expected": {"table": T(["v", "v2"], [["0.125", "0.12"]])}},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": CARP(T(["v"], [["-0.001"]]), "v", {"constant": "1"}, "v2", 2, "half_up"),
     "expected": {"table": T(["v", "v2"], [["-0.001", "0.00"]])}},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": CARP(TEK, "yok", {"constant": "1"}, "v2", 2, "half_up")},
    {"id": "result-exists", "case": "invalid", "oracle": "sozlesme",
     "input": CARP(T(["a", "b"], [["2", "3"]]), "a", {"column": "b"}, "b", 0, "half_up")},
    {"id": "not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": CARP(T(["v"], [["2,5"]]), "v", {"constant": "2"}, "v2", 0, "half_up")},
    {"id": "ragged-row", "case": "invalid", "oracle": "sozlesme",
     "input": CARP(T(["a", "b"], [["1"]]), "a", {"constant": "2"}, "c", 0, "half_up")},
    {"id": "two-right", "case": "invalid", "oracle": "sozlesme",
     "input": CARP(TEK, "v", {"column": "v", "constant": "1"}, "v2", 0, "half_up")},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**CARP(TEK, "v", {"constant": "1"}, "v2", 0, "half_up"), "scale": 1}},
]
