from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "blend-ratio-two-component"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute per row the fractions of components A and B that hit a target property under the linear "
            "blending rule (alligation), exactly, rounded half-up, appended as two columns that sum to 1.")
GOVDE = (
    "Her satırda iki bileşenin özelliğinden (P_A, P_B) ve hedef özellikten (T), doğrusal karışım kuralı "
    "P = x·P_A + (1 − x)·P_B ile A ve B oranlarını hesaplar ve `fraction_a_column`, `fraction_b_column` adlarıyla "
    "tablonun sonuna ekler. Beceri özelliğin gerçekten doğrusal karışıp karışmadığını denetlemez; üç ve daha çok "
    "bileşen, doğrusal olmayan kurallar ve miktara çevirme kapsam dışıdır.\n\n"
    "Girdi: `table`, `property_a`, `property_b`, `target` (her biri `{\"column\": ad}` ya da `{\"constant\": "
    "ondalık metin}`), `fraction_a_column`, `fraction_b_column` (farklı, ikisi de tabloda yok) ve `decimals` "
    "(0–8 JSON tam sayısı); başka alan yoktur. Sütun olarak verilen adlar birbirinden farklıdır.\n\n"
    "- Değerler ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`); negatif geçerli. Her satırda P_A ≠ P_B "
    "(sayısal değerce) ve min(P_A, P_B) ≤ T ≤ max(P_A, P_B) (sınır dahil).\n"
    "- Sabitler satır olmasa da desene uymalıdır; iki özellik sabitse P_A ≠ P_B, üçü de sabitse aralık koşulu "
    "satır olmasa da denetlenir. `decimals` satır olmasa da doğrulanır.\n"
    "- x_A = (T − P_B) / (P_A − P_B), kesin. `fraction_a` = x_A'nın `decimals` basamağa `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanmışı; `fraction_b` = 1 − `fraction_a` (kesin, ikinci yuvarlama yok). İkisi her zaman "
    "tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından iki yeni sütun; satır sayısı ve sırası aynı. "
    "Satırsız tablo: yalnız iki sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; adı geçmeyen sütunlar "
    "denetlenmez ve aynen taşınır. Kurala uymayan tek bir hücre ya da koşulu sağlamayan tek bir satır bütün girdiyi "
    "INVALID_INPUT yapar.")
KAYNAK_SEMA = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "property_a", "property_b", "target", "fraction_a_column", "fraction_b_column", "decimals"],
    "description": "Tablo, A ve B özelliği ile hedef (sütun ya da sabit), iki yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "property_a": KAYNAK_SEMA, "property_b": KAYNAK_SEMA, "target": KAYNAK_SEMA,
        "fraction_a_column": SUTUN_ADI, "fraction_b_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "all-constants", "constants-and-column", "target-constant"]
SINIRLAR = ["decimals-range", "equal-properties", "fraction-digits-max", "no-rows", "target-range"]
UCLAR = ["a-below-b", "equal-decimal-forms", "half-up-tie", "negative-values", "not-a-tie", "rounded-complement",
         "whitespace-names"]
KAPSAM = {
    "constants-and-column": "P_A, P_B sabit, hedef sütundan; kütlece kükürt yüzdesi (sözleşme Örnek 1).",
    "all-columns": "Üçü de sütundan; tam yarı, negatif değer, P_A < P_B (sözleşme Örnek 2).",
    "target-constant": "P_A, P_B sütundan, hedef sabit 50; adı geçmeyen boş ürün hücresi taşınır.",
    "all-constants": "Üçü de sabit: her satıra aynı oranlar yazılır.",
    "target-range": "T = P_A ve T = P_B (iki sırada) geçerli, sınıra 0.00000001 içeride geçerli; "
                    "0.00000001 dışarıda INVALID_INPUT, satırsız ve üçü sabitken de.",
    "equal-properties": "P_A − P_B = 0.00000001 geçerli; `10` ile `10.0`, `-0` ile `0`, sabit `5` ile `5.000` "
                        "(satırsız) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"`, `true` (satırsızken de) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin; 9 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; sabitler, eşitlik ve (üçü sabitken) aralık yine denetlenir; "
               "sabit olmayan kaynakla aralık denetlenemez.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 0.125 → 0.13, 0.25 → 0.3, 0.95 → 1.0, 0.5 → 1, 0.000000005 → "
                   "0.00000001.",
    "not-a-tie": "Yarıya çok yakın: 0.12499999875 → 0.12, 0.12500000125 → 0.13; 1/3, 2/3, 1/7 en yakına.",
    "rounded-complement": "`fraction_b` = 1 − yuvarlanmış `fraction_a`: 0.875 → 0.88/0.12, 0.75 → 0.8/0.2.",
    "negative-values": "Negatif özellikler ve `-0` özellik değeri.",
    "a-below-b": "P_A < P_B: payda negatif, oran yine [0, 1].",
    "equal-decimal-forms": "`010.0`, `02`, `3.00`, `-0.0`, `0010.00` sayısal değerle; hücreler aynen kalır.",
    "whitespace-names": "Yalnız boşluklu sütun adları (`\" \"`, `\"  \"`, `\"   \"`) olduğu gibi eşlenir ve yazılır.",
}
ORNEK_GECERLI = "constants-and-column"
ORNEK_GECERSIZ = "target-above-range"
OGRETI = ("Doğrusal karışımda hedef özellik iki bileşen özelliğinin ağırlıklı ortalamasıdır; A'nın oranı "
          "x = (T − P_B) / (P_A − P_B) ile kesin bulunur, bir kez `half_up` yuvarlanır ve B'nin oranı 1'den "
          "çıkarılarak yazılır, böylece iki oran her zaman tam 1'e toplanır. Hedef iki özelliğin arasında değilse "
          "ya da iki özellik eşitse iki bileşenle çözüm yoktur ve girdi reddedilir.")
KAYNAK = ("Kural: doğrusal karışım (ağırlıklı aritmetik ortalama) P = x·P_A + (1 − x)·P_B ve x için çözümü "
          "(alligation / Pearson karesi); kamuya açık matematiksel tanım. Yuvarlama: ondalık basamağa uygulanmış "
          "roundTiesToAway. Beklenen oranlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile bölümler ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: x_A = (T − P_B) / (P_A − P_B) kesin kesir; `decimals` basamağından sonraki kalan yarıyla
karşılaştırıldı, tam yarıda yukarı; fraction_b = 1 − fraction_a. Satır yazımı: pa, pb, pt → fraction_a, fraction_b.

Varsayımlar (sözleşmede açık olanın dışında yok):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmedeki çıktı zarfı).
- Satırsız tabloda yalnız sözleşmede sayılan denetimler yapılır: sabitlerin deseni, iki özellik sabitse eşitlik,
  üçü sabitse aralık. Bir kaynak sütunsa satır olmadan aralık sorulamaz; P_A 5 ve T 10 sabit, P_B sütun ve satırsız
  tablo geçerlidir.

## constants-and-column
Sözleşme Örnek 1. P_A 0.5, P_B 0.05, P_A − P_B = 0.45, decimals 4. P-1: 0.05 / 0.45 = 1/9 = 0.1111|1… → 0.1111,
0.8889. P-2: 0 → 0.0000, 1.0000. P-3: 1 → 1.0000, 0.0000. P-4: 0.225 / 0.45 = 0.5 → 0.5000, 0.5000.

## all-columns
Sözleşme Örnek 2, decimals 2. 1: 1/8 = 0.125 → 0.13, 0.87. 2: −5/−25 = 0.2 → 0.20, 0.80. 3: −7/−8 = 0.875 → 0.88,
0.12 (x_B 0.125 kendi başına 0.13 olurdu).

## target-constant
T 50, decimals 3. U1 80, 30: 20/50 = 0.4 → 0.400, 0.600. U2 20, 70: −20/−50 = 0.4 → 0.400, 0.600.
Boş ürün adı, 100, 0: 0.5 → 0.500, 0.500. U4 60, 45: 5/15 = 1/3 = 0.333|3… → 0.333, 0.667.

## all-constants
P_A 3.5, P_B 1.5, T 2, decimals 1: 0.5 / 2 = 0.25 → tam yarı → 0.3, 0.7; iki satıra aynı.

## target-range
decimals 2. 10, 2, 2 → 0 → 0.00, 1.00. 10, 2, 10 → 1 → 1.00, 0.00. −5, 5, 5 → 0/−10 = 0 → 0.00, 1.00.
−5, 5, −5 → −10/−10 = 1 → 1.00, 0.00. 10, 2, 2.00000001 → 0.00000001/8 = 0.00000000125 → 0.00, 1.00.
10, 2, 9.99999999 → 7.99999999/8 = 0.99999999875 → 1.00, 0.00.
Dışarısı: 10, 2, 1.99999999 ve 10, 2, 10.00000001 → INVALID_INPUT. Satırsız, üçü sabit 10, 2, 10.00000001 →
INVALID_INPUT.

## equal-properties
P_A 1.00000001, P_B 1 (sabit), decimals 8: T 1 → 0 → 0.00000000, 1.00000000; T 1.00000001 → 1 → 1.00000000,
0.00000000. Geçersiz: satırda 10 ile 10.0; −0 ile 0; satırsız sabit 5 ile 5.000.

## decimals-range
decimals 0, P_A 10, P_B 0: T 5 → 0.5 → 1, 0 (tam yarı); T 4 → 0.4 → 0, 1; T 6 → 0.6 → 1, 0; T 4.99999999 →
0.499999999 → 0, 1. Nokta yazılmaz.
decimals 8, P_B 0: 3, 1 → 1/3 = 0.33333333|3… → 0.33333333, 0.66666667. 3, 2 → 2/3 = 0.66666666|6… → 0.66666667,
0.33333333. 7, 1 → 1/7 = 0.14285714|2857… → 0.14285714, 0.85714286. 2, 0.00000001 → 0.000000005 → tam yarı →
0.00000001, 0.99999999.
decimals 9, −1, "2", true ve satırsızken 9 → INVALID_INPUT.

## fraction-digits-max
decimals-eight vektöründeki 0.00000001 hedefi ve equal-properties'teki 1.00000001 sabiti 8 basamaklıdır.
Hücre 0.123456789 → INVALID_INPUT.

## no-rows
Üçü sabit 10, 2, 10 (T = P_A sınırda) → columns [parti, x_a, x_b], rows []. P_A 5 ve T 10 sabit, P_B sütun →
columns [pb, x_a, x_b], rows []. Satırsızken sabit 1e2 → INVALID_INPUT.

## half-up-tie
decimals 1, P_B 0: 4, 1 → 0.25 → 0.3, 0.7. 4, 3 → 0.75 → 0.8, 0.2. 20, 1 → 0.05 → 0.1, 0.9. 20, 19 → 0.95 →
1.0, 0.0.

## not-a-tie
decimals 2, P_B 0: 8, 0.99999999 → 0.12499999875 → 0.12, 0.88. 8, 1.00000001 → 0.12500000125 → 0.13, 0.87.
3, 1 → 0.33, 0.67. 3, 2 → 0.67, 0.33.

## negative-values
decimals 2. −40, −10, −20 → −10/−30 = 1/3 → 0.33, 0.67. −1.5, 2.5, 0 → −2.5/−4 = 0.625 → 0.63, 0.37.
−0, −8, −2 → 6/8 = 0.75 → 0.75, 0.25.

## equal-decimal-forms
decimals 2. 010.0, 02, 3.00 → 1/8 → 0.13, 0.87. 1, −0, −0.0 → 0 → 0.00, 1.00 (−0 yazılmaz).
0010, 0, 0010.00 → 1 → 1.00, 0.00. Girdi hücreleri aynen.

## whitespace-names
Tablo sütunu `" "` (hedef), P_A 1, P_B 0 sabit, yeni sütunlar `"  "` ve `"   "`, decimals 0: T 0.5 → 0.5 → 1, 0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
P3 = ["pa", "pb", "pt"]


def BL(tablo, pa, pb, hedef, ondalik, fa="x_a", fb="x_b"):
    return {"table": tablo, "property_a": pa, "property_b": pb, "target": hedef, "fraction_a_column": fa,
            "fraction_b_column": fb, "decimals": ondalik}


def KOLON(satirlar, ondalik, sutunlar=P3):
    return BL(T(sutunlar, satirlar), SUT("pa"), SUT("pb"), SUT("pt"), ondalik)


def SONUC(sutunlar, satirlar, oranlar, fa="x_a", fb="x_b"):
    return {"table": T(sutunlar + [fa, fb], [s + list(o) for s, o in zip(satirlar, oranlar)])}


ORNEK1 = [["P-1", "0.1"], ["P-2", "0.05"], ["P-3", "0.5"], ["P-4", "0.275"]]
ORNEK2 = [["1", "10", "2", "3"], ["2", "-20", "5", "0"], ["3", "2", "10", "3"]]
UC = [["10", "2", "2"], ["10", "2", "10"], ["-5", "5", "5"], ["-5", "5", "-5"], ["10", "2", "2.00000001"],
      ["10", "2", "9.99999999"]]
SIFIR = [["10", "0", "5"], ["10", "0", "4"], ["10", "0", "6"], ["10", "0", "4.99999999"]]
SEKIZ = [["3", "0", "1"], ["3", "0", "2"], ["7", "0", "1"], ["2", "0", "0.00000001"]]
YARI = [["4", "0", "1"], ["4", "0", "3"], ["20", "0", "1"], ["20", "0", "19"]]
YAKIN = [["8", "0", "0.99999999"], ["8", "0", "1.00000001"], ["3", "0", "1"], ["3", "0", "2"]]
EKSI = [["-40", "-10", "-20"], ["-1.5", "2.5", "0"], ["-0", "-8", "-2"]]
BICIM = [["010.0", "02", "3.00"], ["1", "-0", "-0.0"], ["0010", "0", "0010.00"]]
HEDEF50 = [["U1", "80", "30"], ["U2", "20", "70"], ["", "100", "0"], ["U4", "60", "45"]]
TEK = lambda pt: KOLON([["10", "2", "3"], ["10", "2", pt]], 2)  # noqa: E731

VEKTORLER = [
    {"id": "constants-and-column", "case": "typical", "covers": ["constants-and-column"],
     "oracle": "constants-and-column",
     "input": BL(T(["parti", "hedef_s"], ORNEK1), SAB("0.5"), SAB("0.05"), SUT("hedef_s"), 4),
     "expected": SONUC(["parti", "hedef_s"], ORNEK1,
                       [("0.1111", "0.8889"), ("0.0000", "1.0000"), ("1.0000", "0.0000"), ("0.5000", "0.5000")])},
    {"id": "all-columns", "case": "typical", "covers": ["a-below-b", "all-columns", "half-up-tie", "negative-values",
                                                        "rounded-complement"],
     "oracle": "all-columns",
     "input": BL(T(["no", "pa", "pb", "pt"], ORNEK2), SUT("pa"), SUT("pb"), SUT("pt"), 2, "oran_a", "oran_b"),
     "expected": SONUC(["no", "pa", "pb", "pt"], ORNEK2, [("0.13", "0.87"), ("0.20", "0.80"), ("0.88", "0.12")],
                       "oran_a", "oran_b")},
    {"id": "target-constant", "case": "typical", "covers": ["a-below-b", "target-constant"],
     "oracle": "target-constant",
     "input": BL(T(["urun", "pa", "pb"], HEDEF50), SUT("pa"), SUT("pb"), SAB("50"), 3),
     "expected": SONUC(["urun", "pa", "pb"], HEDEF50,
                       [("0.400", "0.600"), ("0.400", "0.600"), ("0.500", "0.500"), ("0.333", "0.667")])},
    {"id": "all-constants", "case": "typical", "covers": ["all-constants", "half-up-tie"], "oracle": "all-constants",
     "input": BL(T(["parti"], [["A"], ["B"]]), SAB("3.5"), SAB("1.5"), SAB("2"), 1),
     "expected": SONUC(["parti"], [["A"], ["B"]], [("0.3", "0.7"), ("0.3", "0.7")])},
    # sınırlar
    {"id": "target-range", "case": "boundary", "covers": ["target-range"], "oracle": "target-range",
     "input": KOLON(UC, 2),
     "expected": SONUC(P3, UC, [("0.00", "1.00"), ("1.00", "0.00"), ("0.00", "1.00"), ("1.00", "0.00"),
                                ("0.00", "1.00"), ("1.00", "0.00")])},
    {"id": "target-below-range", "case": "invalid", "covers": ["target-range"], "oracle": "sozlesme",
     "input": TEK("1.99999999")},
    {"id": "target-above-range", "case": "invalid", "covers": ["target-range"], "oracle": "sozlesme",
     "input": TEK("10.00000001")},
    {"id": "target-out-of-range-constants-no-rows", "case": "invalid", "covers": ["no-rows", "target-range"],
     "oracle": "sozlesme", "input": BL(T(["parti"], []), SAB("10"), SAB("2"), SAB("10.00000001"), 2)},
    {"id": "equal-properties", "case": "boundary", "covers": ["equal-properties", "fraction-digits-max"],
     "oracle": "equal-properties",
     "input": BL(T(["t"], [["1"], ["1.00000001"]]), SAB("1.00000001"), SAB("1"), SUT("t"), 8),
     "expected": SONUC(["t"], [["1"], ["1.00000001"]], [("0.00000000", "1.00000000"), ("1.00000000", "0.00000000")])},
    {"id": "equal-properties-columns", "case": "invalid", "covers": ["equal-properties"], "oracle": "sozlesme",
     "input": KOLON([["10", "2", "3"], ["10", "10.0", "10"]], 2)},
    {"id": "equal-properties-negative-zero", "case": "invalid", "covers": ["equal-properties"], "oracle": "sozlesme",
     "input": KOLON([["-0", "0", "0"]], 2)},
    {"id": "equal-properties-constants-no-rows", "case": "invalid", "covers": ["equal-properties", "no-rows"],
     "oracle": "sozlesme", "input": BL(T(["t"], []), SAB("5"), SAB("5.000"), SUT("t"), 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "not-a-tie"],
     "oracle": "decimals-range", "input": KOLON(SIFIR, 0),
     "expected": SONUC(P3, SIFIR, [("1", "0"), ("0", "1"), ("1", "0"), ("0", "1")])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "half-up-tie"],
     "oracle": "decimals-range", "input": KOLON(SEKIZ, 8),
     "expected": SONUC(P3, SEKIZ, [("0.33333333", "0.66666667"), ("0.66666667", "0.33333333"),
                                   ("0.14285714", "0.85714286"), ("0.00000001", "0.99999999")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": KOLON([["10", "2", "3"]], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": KOLON([["10", "2", "3"]], -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": KOLON([["10", "2", "3"]], "2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": KOLON([["10", "2", "3"]], True)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": KOLON([], 9)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": KOLON([["1", "0", "0.123456789"]], 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows", "target-range"], "oracle": "no-rows",
     "input": BL(T(["parti"], []), SAB("10"), SAB("2"), SAB("10"), 2),
     "expected": SONUC(["parti"], [], [])},
    {"id": "no-rows-partial-constants", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": BL(T(["pb"], []), SAB("5"), SUT("pb"), SAB("10"), 2), "expected": SONUC(["pb"], [], [])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": BL(T(["pt"], []), SAB("1e2"), SAB("0"), SUT("pt"), 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "rounded-complement"], "oracle": "half-up-tie",
     "input": KOLON(YARI, 1),
     "expected": SONUC(P3, YARI, [("0.3", "0.7"), ("0.8", "0.2"), ("0.1", "0.9"), ("1.0", "0.0")])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie", "input": KOLON(YAKIN, 2),
     "expected": SONUC(P3, YAKIN, [("0.12", "0.88"), ("0.13", "0.87"), ("0.33", "0.67"), ("0.67", "0.33")])},
    {"id": "negative-values", "case": "edge", "covers": ["a-below-b", "negative-values"], "oracle": "negative-values",
     "input": KOLON(EKSI, 2), "expected": SONUC(P3, EKSI, [("0.33", "0.67"), ("0.63", "0.37"), ("0.75", "0.25")])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": KOLON(BICIM, 2), "expected": SONUC(P3, BICIM, [("0.13", "0.87"), ("0.00", "1.00"), ("1.00", "0.00")])},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": BL(T([" "], [["0.5"]]), SAB("1"), SAB("0"), SUT(" "), 0, "  ", "   "),
     "expected": SONUC([" "], [["0.5"]], [("1", "0")], "  ", "   ")},
    # geçersiz
    {"id": "fraction-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": BL(T(P3, [["10", "2", "3"]]), SUT("pa"), SUT("pb"), SUT("pt"), 2, "pa")},
    {"id": "fraction-columns-equal", "case": "invalid", "oracle": "sozlesme",
     "input": BL(T(P3, [["10", "2", "3"]]), SUT("pa"), SUT("pb"), SUT("pt"), 2, "x", "x")},
    {"id": "source-columns-equal", "case": "invalid", "oracle": "sozlesme",
     "input": BL(T(P3, [["10", "2", "3"]]), SUT("pa"), SUT("pb"), SUT("pa"), 2)},
    {"id": "source-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": BL(T(P3, [["10", "2", "3"]]), {"column": "pa", "constant": "10"}, SUT("pb"), SUT("pt"), 2)},
    {"id": "constant-number", "case": "invalid", "oracle": "sozlesme",
     "input": BL(T(["pt"], [["3"]]), {"constant": 5}, SAB("2"), SUT("pt"), 2)},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": TEK("")},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": TEK("2,5")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": BL(T(P3, [["10", "2", "3"]]), SUT("pa"), SUT("pB"), SUT("pt"), 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": KOLON([["10", "2", "3"], ["10", "2"]], 2)},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in KOLON([["10", "2", "3"]], 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**KOLON([["10", "2", "3"]], 2), "rounding": "half_up"}},
]
