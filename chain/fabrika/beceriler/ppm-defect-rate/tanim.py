from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "ppm-defect-rate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the defect rate in parts per million (PPM) for each row of the shared table and append it as "
            "one new column. Use it for supplier, part or line quality reports.")
GOVDE = (
    "Her satır için milyonda hatalı parça oranını (PPM) hesaplar ve tek yeni sütun olarak tablonun en sonuna "
    "ekler. Muayene edilen adet `inspected_column`, hatalı adet `defect_column` sütunundan okunur; yeni sütunun "
    "adı `output_column`. Diğer sütunlar ve hücreler değişmez.\n\n"
    "Formül: PPM = hatalı_adet / muayene_adet × 1 000 000. Kesin kesirle hesaplanır, 2 kesir basamağına yarım "
    "yukarı yuvarlanır ve her zaman 2 kesir basamağıyla yazılır (`1234.57`, `0.00`, `1000000.00`).\n\n"
    "Birimler: adetler birimsiz ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) ve tam sayı olmalıdır "
    "(`10.0` tam sayıdır, `10.5` değildir).\n\n"
    "Önkoşullar (her satır): muayene > 0; 0 ≤ hatalı ≤ muayene. Bir satır uymazsa bütün girdi INVALID_INPUT "
    "olur. Kullanılan sütunlar tabloda vardır; `output_column` tabloda yoktur. Satırsız tablo: yalnız sütun adı "
    "eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "inspected_column", "defect_column", "output_column"],
    "description": "Tablo, muayene ve hatalı adet sütunlarının adları ve PPM çıktı sütununun adı.",
    "properties": {
        "table": TABLO,
        "inspected_column": SUTUN_ADI,
        "defect_column": SUTUN_ADI,
        "output_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["count-rows"]
SINIRLAR = ["all-defective", "fraction-digits-max", "integer-digits-max", "min-inspected", "no-rows",
            "zero-defects"]
UCLAR = ["half-up-rounding", "integral-fraction-zero", "negative-zero-count"]
KAPSAM = {
    "count-rows": "Tedarikçi/parça satırları; PPM sütunu en sona eklenir, sonlu ve devirli kesirler.",
    "zero-defects": "Hatalı 0: `0.00`. Hemen dışı hatalı -1 INVALID_INPUT.",
    "all-defective": "Hatalı = muayene: `1000000.00`. Hemen dışı hatalı = muayene + 1 INVALID_INPUT.",
    "min-inspected": "Muayene 1 geçerli. Hemen dışı muayene 0 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı adet geçerli; 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 sıfır kesir basamaklı tam sayı adet geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız çıktı sütun adı eklenir, `rows` boş.",
    "half-up-rounding": "Tam yarıdaki değer yukarı yuvarlanır (0.125 → 0.13, 4.625 → 4.63, 1.005 → 1.01).",
    "integral-fraction-zero": "`1000.00` ve `3.0` tam sayı sayılır, hücreler olduğu gibi kalır; `10.5` INVALID_INPUT.",
    "negative-zero-count": "Hatalı `-0` sıfırdır: PPM `0.00` (eksi işaretsiz).",
}
ORNEK_GECERLI = "count-rows"
ORNEK_GECERSIZ = "defect-over-inspected"
OGRETI = ("PPM = hatalı / muayene × 1 000 000; kesin oran bir kez, 2 kesir basamağına yarım yukarı yuvarlanır. "
          "Adetler tam sayıdır; muayene sıfır ya da hatalı muayeneden çoksa sonuç üretilmez, bütün girdi reddedilir.")
KAYNAK = ("PPM tanımı: milyonda hatalı parça (parts per million), tedarikçi kalite raporlarındaki yaygın kullanım; "
          "2 kesir basamağı ve yarım yukarı yuvarlama bu paketin sözleşmesidir. Beklenen sonuçlar beceri koşusundan "
          "önce elle hesaplandı ve ayrı bir kesin kesir aritmetiğiyle denetlendi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. PPM = hatalı / muayene × 1 000 000, kesin kesir, 2 kesir basamağı, yarım yukarı.
Çıktı sütunu her vektörde `ppm`, tablonun son sütunu olarak eklenir; diğer hücreler değişmez.

## count-rows
Sütunlar parca, muayene_adet, hatali_adet, tedarikci; PPM sütunu tedarikci'nin arkasına eklenir.
P-200 muayene 12000, hatalı 7: 7 000 000 / 12 000 = 583.3333… → 583.33.
P-310 muayene 3, hatalı 1: 1 000 000 / 3 = 333333.3333… → 333333.33.
P-311 muayene 3, hatalı 2: 2 000 000 / 3 = 666666.6666… → 666666.67 (üçüncü basamak 6, yukarı).
P-100 muayene 250000, hatalı 3: 3 000 000 / 250 000 = 12 → 12.00.

## zero-defects
Muayene 500, hatalı 0: 0 / 500 = 0 → 0.00. Hatalı -1 ise 0 ≤ hatalı koşulu bozulur → INVALID_INPUT.

## all-defective
Muayene 500, hatalı 500: 1 × 1 000 000 → 1000000.00. Hatalı 501 ise hatalı ≤ muayene bozulur → INVALID_INPUT.

## min-inspected
Muayene 1, hatalı 0 → 0.00; muayene 1, hatalı 1 → 1000000.00. Muayene 0 (hatalı 0) ise muayene > 0 bozulur →
INVALID_INPUT.

## integer-digits-max
Muayene m = 99999999999999999999999999999999 (32 dokuz) = 10^32 − 1; hatalı h = 49999999999999999999999999999999
(4 ve 31 dokuz) = 5·10^31 − 1. h = (m − 1) / 2, h / m = 1/2 − 1/(2m).
PPM = 500000 − 500000 / (10^32 − 1) = 500000 − 0.000…05 (yaklaşık 5·10^−27) = 499999.99999…995.
2 kesir basamağı: üçüncü basamak 9 → yukarı → 500000.00.
33 basamaklı muayene 100000000000000000000000000000000 ondalık desene uymaz → INVALID_INPUT.

## fraction-digits-max
Muayene `8000.00000000` (8 kesir sıfırı) = 8000, hatalı `2.00000000` = 2, ikisi de tam sayı.
2 000 000 / 8000 = 250 → 250.00. Muayene `8000.000000000` (9 kesir basamağı) desene uymaz → INVALID_INPUT.

## no-rows
columns: parca, muayene, hatali, ppm; rows [].

## half-up-rounding
Muayene 8 000 000, hatalı 1: 1 000 000 / 8 000 000 = 0.125 → tam yarı → 0.13 (çifte yuvarlama 0.12 verirdi).
Muayene 8 000 000, hatalı 37: 37 000 000 / 8 000 000 = 4.625 → 4.63 (çifte yuvarlama 4.62 verirdi).
Muayene 200 000 000, hatalı 201: 201 000 000 / 200 000 000 = 1.005 (kesin) → 1.01 (ikili kayan noktada 1.005
1.00499… olur ve 1.00'e iner; kesin kesir gerekir).

## integral-fraction-zero
Muayene `1000.00` = 1000, hatalı `3.0` = 3, ikisi de tam sayı: 3 000 000 / 1000 = 3000 → 3000.00. Girdi
hücreleri `1000.00` ve `3.0` olduğu gibi kalır. Muayene `10.5` tam sayı değil → INVALID_INPUT; hatalı `2.5` →
INVALID_INPUT.

## negative-zero-count
Muayene 700, hatalı `-0`: desene uyar, tam sayı, değeri 0; 0 ≤ 0 ≤ 700 sağlanır. PPM = 0 → 0.00 (kesin kesirde
işaretsiz sıfır; `-0.00` yazılmaz). Varsayım: sözleşme `-0` için ayrıca bir şey söylemez; sayısal değeri 0
olarak alındı.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S3 = ["parca", "muayene", "hatali"]
PPM = lambda satirlar, sutunlar=S3, muayene="muayene", hatali="hatali", cikti="ppm": {  # noqa: E731
    "table": T(sutunlar, satirlar), "inspected_column": muayene, "defect_column": hatali, "output_column": cikti}
SONUC = lambda satirlar, sutunlar=S3: {"table": T(sutunlar + ["ppm"], satirlar)}  # noqa: E731
S4 = ["parca", "muayene_adet", "hatali_adet", "tedarikci"]
DOKUZ32 = "9" * 32
YARIM = "4" + "9" * 31
VEKTORLER = [
    {"id": "count-rows", "case": "typical", "covers": ["count-rows"], "oracle": "count-rows",
     "input": PPM([["P-200", "12000", "7", "Arslan"], ["P-310", "3", "1", "Kaya"], ["P-311", "3", "2", "Kaya"],
                   ["P-100", "250000", "3", "Çelik"]], S4, "muayene_adet", "hatali_adet"),
     "expected": SONUC([["P-200", "12000", "7", "Arslan", "583.33"], ["P-310", "3", "1", "Kaya", "333333.33"],
                        ["P-311", "3", "2", "Kaya", "666666.67"], ["P-100", "250000", "3", "Çelik", "12.00"]], S4)},
    {"id": "zero-defects", "case": "boundary", "covers": ["zero-defects"], "oracle": "zero-defects",
     "input": PPM([["P-1", "500", "0"]]), "expected": SONUC([["P-1", "500", "0", "0.00"]])},
    {"id": "negative-defect", "case": "invalid", "covers": ["zero-defects"], "oracle": "sozlesme",
     "input": PPM([["P-1", "500", "-1"]])},
    {"id": "all-defective", "case": "boundary", "covers": ["all-defective"], "oracle": "all-defective",
     "input": PPM([["P-1", "500", "500"]]), "expected": SONUC([["P-1", "500", "500", "1000000.00"]])},
    {"id": "defect-over-inspected", "case": "invalid", "covers": ["all-defective"], "oracle": "sozlesme",
     "input": PPM([["P-1", "500", "501"]])},
    {"id": "min-inspected", "case": "boundary", "covers": ["min-inspected"], "oracle": "min-inspected",
     "input": PPM([["P-1", "1", "0"], ["P-2", "1", "1"]]),
     "expected": SONUC([["P-1", "1", "0", "0.00"], ["P-2", "1", "1", "1000000.00"]])},
    {"id": "zero-inspected", "case": "invalid", "covers": ["min-inspected"], "oracle": "sozlesme",
     "input": PPM([["P-1", "0", "0"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": PPM([["P-1", DOKUZ32, YARIM]]), "expected": SONUC([["P-1", DOKUZ32, YARIM, "500000.00"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": PPM([["P-1", "1" + "0" * 32, "1"]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": PPM([["P-1", "8000.00000000", "2.00000000"]]),
     "expected": SONUC([["P-1", "8000.00000000", "2.00000000", "250.00"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": PPM([["P-1", "8000.000000000", "2"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PPM([]), "expected": SONUC([])},
    {"id": "half-up-rounding", "case": "edge", "covers": ["half-up-rounding"], "oracle": "half-up-rounding",
     "input": PPM([["P-1", "8000000", "1"], ["P-2", "8000000", "37"], ["P-3", "200000000", "201"]]),
     "expected": SONUC([["P-1", "8000000", "1", "0.13"], ["P-2", "8000000", "37", "4.63"],
                        ["P-3", "200000000", "201", "1.01"]])},
    {"id": "integral-fraction-zero", "case": "edge", "covers": ["integral-fraction-zero"],
     "oracle": "integral-fraction-zero",
     "input": PPM([["P-1", "1000.00", "3.0"]]), "expected": SONUC([["P-1", "1000.00", "3.0", "3000.00"]])},
    {"id": "fractional-inspected", "case": "invalid", "covers": ["integral-fraction-zero"], "oracle": "sozlesme",
     "input": PPM([["P-1", "10.5", "1"]])},
    {"id": "fractional-defect", "case": "invalid", "covers": ["integral-fraction-zero"], "oracle": "sozlesme",
     "input": PPM([["P-1", "10", "2.5"]])},
    {"id": "negative-zero-count", "case": "edge", "covers": ["negative-zero-count"], "oracle": "negative-zero-count",
     "input": PPM([["P-1", "700", "-0"]]), "expected": SONUC([["P-1", "700", "-0", "0.00"]])},
    {"id": "one-bad-row", "case": "invalid", "oracle": "sozlesme",
     "input": PPM([["P-1", "500", "5"], ["P-2", "500", "600"]])},
    {"id": "negative-inspected", "case": "invalid", "oracle": "sozlesme",
     "input": PPM([["P-1", "-500", "0"]])},
    {"id": "not-decimal", "case": "invalid", "oracle": "sozlesme", "input": PPM([["P-1", "500", "5 adet"]])},
    {"id": "exponent", "case": "invalid", "oracle": "sozlesme", "input": PPM([["P-1", "1e3", "5"]])},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": PPM([["P-1", "500", ""]])},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme", "input": PPM([], cikti="hatali")},
    {"id": "unknown-inspected", "case": "invalid", "oracle": "sozlesme", "input": PPM([], muayene="muayene_adet")},
    {"id": "unknown-defect", "case": "invalid", "oracle": "sozlesme",
     "input": PPM([["P-1", "500", "5"]], hatali="fire")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": PPM([["P-1", "500"]])},
    {"id": "empty-output-name", "case": "invalid", "oracle": "sozlesme", "input": PPM([], cikti="")},
    {"id": "wrong-type", "case": "invalid", "oracle": "sozlesme", "input": {**PPM([]), "output_column": 5}},
    {"id": "missing-output", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in PPM([]).items() if k != "output_column"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**PPM([]), "decimals": 2}},
]
