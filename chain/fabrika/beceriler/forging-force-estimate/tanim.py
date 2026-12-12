from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "forging-force-estimate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Estimate closed-die forging force per row as shape factor x flow stress (MPa) x projected area with "
            "flash (mm2), exactly, and append it in newtons and kilonewtons as two new columns.")
GOVDE = (
    "Her satırda dövme sonundaki akış gerilmesi σf, kalıp ayırma düzlemine izdüşüm alanı A (çapak dahil) ve şekil "
    "faktörü k'den dövme kuvvetini F = k·σf·A ile hesaplar; `force_n` (N) ve `force_kn` (kN) sütunlarını bu "
    "sırayla tablonun sonuna ekler. Girdi sütunları, hücreleri ve satır sırası değişmez; satırlar bağımsızdır.\n\n"
    "Girdi: `table`, `area_column`, `flow_stress` ve `shape_factor` (her biri `{\"column\": ad}` ya da "
    "`{\"constant\": ondalık metin}`, tam olarak bir alan) ve `decimals` (JSON tam sayısı 0–8); dördü de zorunlu; "
    "başka alan yoktur.\n\n"
    "- Birimler: σf MPa (= N/mm²), A mm², k birimsiz; birim dönüşümü ve denetimi yoktur; çapak payı eklenmez.\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır); σf, A, k > 0 "
    "(k için üst sınır yok). Sabitler JSON metnidir ve satır olmasa da denetlenir.\n"
    "- F (N) = k × σf × A kesin; F (kN) = F (N) / 1000, yuvarlanmamış kesin F'den. İki sonuç bir kez, birbirinden "
    "bağımsız olarak `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yok).\n"
    "- Yuvarlanmış `force_n` tam kısmı 32 basamağı aşarsa (≥ 10^32) girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; sütun olarak verilen adlar tabloda vardır ve birbirinden "
    "farklıdır; `force_n` ve `force_kn` tabloda yoktur. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir.")
P = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "area_column", "flow_stress", "shape_factor", "decimals"],
    "description": "Dövme tablosu, çapak dahil izdüşüm alanı sütunu (mm²), akış gerilmesi (MPa) ve şekil faktörü "
                   "(sütun ya da sabit), kesir basamağı.",
    "properties": {
        "table": TABLO, "area_column": SUTUN_ADI, "flow_stress": P, "shape_factor": P,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "all-constants", "constant-stress-column-factor"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-values"]
UCLAR = ["decimal-forms", "exact-names", "half-up-tie", "independent-rows", "kn-from-exact-n", "large-shape-factor",
         "zero-after-rounding"]
KAPSAM = {
    "constant-stress-column-factor": "Sözleşme Örnek 1: σf 120 sabit, k sütundan.",
    "all-columns": "Sözleşme Örnek 2: üç değer sütundan; N sonucunda tam yarı `12337.325` → `12337.33`.",
    "all-constants": "Sözleşme Örnek 3: σf ve k sabit, `decimals` 0 (noktasız).",
    "positive-values": "A, σf, k en küçük pozitif 0.00000001 geçerli; `0`, `-0`, `-3`, boş, `\" 6\"` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `force_n` geçerli (kN 10^29'a yuvarlanır); yuvarlamayla 10^32 ve "
                          "10^32 kuvvet INVALID_INPUT.",
    "fraction-digits-max": "Üç girdide 8 kesir basamağı (24 basamaklı kesin çarpım); 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `force_n`, `force_kn`; sabit σf 0 ya da -120, bilinmeyen sütun INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: kN 2.5 → `3`, N 0.5 → `1`, N 1500.5 → `1501`.",
    "kn-from-exact-n": "kN kesin N'den: F 1499.5 → N `1500`, kN 1.4995 → `1` (yazılan 1500'den `2` çıkardı).",
    "zero-after-rounding": "Sıfıra yuvarlanan pozitif sonuçlar `0.00` yazılır, `-0.00` değil.",
    "large-shape-factor": "k için üst sınır yok: k 1000 geçerli.",
    "decimal-forms": "`04500`, `0120.0`, `6.00` sayısal değeriyle; hücreler olduğu gibi.",
    "independent-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır.",
    "exact-names": "Ad eşleşmesi birebir: `A` ile `a` ayrı sütunlar; `\" \"` adı geçerli; adı geçmeyen `A` "
                   "sütunu denetlenmez.",
}
ORNEK_GECERLI = "constant-stress-column-factor"
ORNEK_GECERSIZ = "area-zero"
OGRETI = ("Kalıpta dövme kuvveti tahmini, dövme sonundaki akış gerilmesinin çapak dahil izdüşüm alanıyla ve "
          "karmaşıklığı yansıtan şekil faktörüyle çarpımıdır; MPa × mm² doğrudan newton verir. Kilonewton değeri "
          "yuvarlanmamış newton değerinin binde biridir; iki sonuç birbirinden bağımsız olarak sonda bir kez yarımda "
          "sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Tanım: kalıpta dövme kuvveti = faktör × akış gerilmesi × çapak dahil izdüşüm alanı (imalat ders "
          "kitaplarında yaygın; kamu malı bir belge madde düzeyinde gösterilemediğinden belge adı yazılmadı). Birim "
          "eşdeğerliği 1 MPa = 1 N/mm², 1 kN = 1000 N: NIST SP 811 (kamu malı). Beklenen sonuçlar beceri koşusundan "
          "önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: F (N) = k × σf × A kesin; F (kN) = F / 1000 kesin F'den. İki sonuç `decimals` basamağına
yarımda sıfırdan uzağa birbirinden bağımsız bir kez yuvarlanır. Sonuç biçimi `{"table": {...}}`: girdi sütunları
aynen, sonda `force_n`, `force_kn`.

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- `flow_stress.column` ile `shape_factor.column` çakışması için ayrı örnek yok; genel "birbirinden farklıdır"
  kuralı açık, vektörde `area_column` = `shape_factor.column` sınandı.
- `-0.0` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor (vektörde yalnız `-0`).
- `decimals` `2.0`: sözleşmede geçersiz, ama RFC 8785 (JCS) `2` yazdığından vektörde ifade edilemiyor. Yinelenen
  JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.
- Ton-kuvvet gibi başka birim istenmesi yalnız fazladan alan olarak sınandı (`unit`).

## constant-stress-column-factor
Sözleşme Örnek 1, `decimals` 2. D1: 6 × 120 × 4500 = 3240000 → 3240000.00; kN 3240.00.
D2: 8.5 × 120 × 1250.5 = 1020 × 1250.5 = 1275510 → 1275510.00; kN 1275.51.

## all-columns
Sözleşme Örnek 2: 2.5 × 100.1 × 49.3 = 250.25 × 49.3 = 12337.325 → tam yarı → 12337.33; kN 12.337325 → 12.34.

## all-constants
Sözleşme Örnek 3, σf 45, k 1.2, `decimals` 0: A 4500 → 54 × 4500 = 243000 → 243000; kN 243.
A 1000.5 → 54 × 1000.5 = 54027 → 54027; kN 54.027 → 54.

## positive-values
Üçü sütundan, `decimals` 8. A 0.00000001, σf 1000000, k 1: F 0.01 → 0.01000000; kN 0.00001 → 0.00001000.
A 2000, σf 0.00000001, k 0.00000001: F 2 × 10^-13 → 0.00000000; kN 0.00000000. A 1, σf 1, k 0.00000001: F
0.00000001; kN 10^-11 → 0.00000000.
Geçersiz: A `0` (üçüncü satır); σf `-0`; k `-3`; A `""`; k `" 6"`.

## decimals-range
`decimals` 0: `all-constants`. `decimals` 8, Örnek 2 girdisi: F 12337.32500000; kN 12.33732500.
`decimals` 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. σf 1, k 1. A N, `decimals` 0: F N (32 basamak) → N; kN N / 1000 = 99999999999999999999999999999.999
→ 100000000000000000000000000000 (10^29). A N.5, `decimals` 1: F N.5; kN 99999999999999999999999999999.9995 →
100000000000000000000000000000.0.
Geçersiz: A N.5, `decimals` 0 → F tam yarı → 10^32 (33 basamak). Sözleşme Örnek 5: A 10^28, σf 10000, k 1 →
F 10^32 (33 basamak).

## fraction-digits-max
A, σf, k hepsi 1.12345678, `decimals` 8: F = 1.12345678³ = 1.417976745544171758605752 (24 kesir basamağı, kesin)
→ 1.41797675 (9. basamak 5, ardı sıfır değil); kN 0.001417976745544… → 0.00141798.
Geçersiz: A `1.123456789`.

## no-rows
Örnek 1'in satırsızı: columns [parca, A, k, force_n, force_kn], rows []. Satırsızken sabit σf `0`, `-120` ve
tabloda olmayan k sütunu → INVALID_INPUT.

## half-up-tie
σf 1, k 1 sabit, `decimals` 0. A 2500: N 2500; kN 2.5 → tam yarı → 3. A 0.5: N 0.5 → 1; kN 0.0005 → 0.
A 1500.5: N → 1501; kN 1.5005 → 2. Örnek 2: N 12337.325 → 12337.33.

## kn-from-exact-n
σf 1, k 1 sabit, `decimals` 0. A 1499.5: N tam yarı → 1500; kN 1.4995 → 1 (yazılan 1500'den 1.5 → 2 çıkardı).
A 2499.6: N → 2500; kN 2.4996 → 2 (yazılan 2500'den 3 çıkardı).

## zero-after-rounding
Üçü sütundan, `decimals` 2. A 0.004, σf 1, k 1: F 0.004 → 0.00; kN 0.00. A 0.0001, σf 40, k 1: F 0.004 → 0.00;
kN 0.00. A 0.01, σf 1, k 1: F 0.01; kN 0.00001 → 0.00.

## large-shape-factor
A 5000, σf 250, k 1000 sabit, `decimals` 2: F 1250000000 → 1250000000.00; kN 1250000.00.

## decimal-forms
Üçü sütundan, `decimals` 2: A `04500`, σf `0120.0`, k `6.00` → 6 × 120 × 4500 = 3240000.00; kN 3240.00.

## exact-names
Sütunlar parca, A, a, " "; `area_column` a, k sütunu " ", σf 80 sabit, `decimals` 1. A sütunundaki `abc` ve boş
denetlenmez. Birebir aynı iki satır a 300, k 2: 2 × 80 × 300 = 48000 → her biri 48000.0; kN 48.0. a 12.5, k 3.5:
3.5 × 80 × 12.5 = 3500 → 3500.0; kN 3.5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
G = lambda tablo, alan, gerilme, faktor, ondalik: {  # noqa: E731
    "table": tablo, "area_column": alan, "flow_stress": gerilme, "shape_factor": faktor, "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
YENI = ["force_n", "force_kn"]
ASK = ["A", "s", "k"]
ORN1C = ["parca", "A", "k"]
ORN1 = [["D1", "4500", "6"], ["D2", "1250.5", "8.5"]]
ORN2C = ["no", "sf", "alan", "faktor"]
ORN2 = [["X1", "100.1", "49.3", "2.5"]]
ADLAR = [["P", "abc", "300", "2"], ["P", "abc", "300", "2"], ["Q", "", "12.5", "3.5"]]
VEKTORLER = [
    {"id": "constant-stress-column-factor", "case": "typical", "covers": ["constant-stress-column-factor"],
     "oracle": "constant-stress-column-factor", "input": G(T(ORN1C, ORN1), "A", SAB("120"), SUT("k"), 2),
     "expected": SONUC(ORN1C + YENI, EK(ORN1, [["3240000.00", "3240.00"], ["1275510.00", "1275.51"]]))},
    {"id": "all-columns", "case": "typical", "covers": ["all-columns", "half-up-tie"], "oracle": "all-columns",
     "input": G(T(ORN2C, ORN2), "alan", SUT("sf"), SUT("faktor"), 2),
     "expected": SONUC(ORN2C + YENI, EK(ORN2, [["12337.33", "12.34"]]))},
    {"id": "all-constants", "case": "typical", "covers": ["all-constants", "decimals-range"],
     "oracle": "all-constants", "input": G(T(["A"], [["4500"], ["1000.5"]]), "A", SAB("45"), SAB("1.2"), 0),
     "expected": SONUC(["A"] + YENI, [["4500", "243000", "243"], ["1000.5", "54027", "54"]])},
    # sınırlar: pozitif değerler
    {"id": "positive-smallest", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-values",
     "input": G(T(ASK, [["0.00000001", "1000000", "1"], ["2000", "0.00000001", "0.00000001"],
                        ["1", "1", "0.00000001"]]), "A", SUT("s"), SUT("k"), 8),
     "expected": SONUC(ASK + YENI, [["0.00000001", "1000000", "1", "0.01000000", "0.00001000"],
                                    ["2000", "0.00000001", "0.00000001", "0.00000000", "0.00000000"],
                                    ["1", "1", "0.00000001", "0.00000001", "0.00000000"]])},
    {"id": "area-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(ORN1C, ORN1 + [["D3", "0", "6"]]), "A", SAB("120"), SUT("k"), 2)},
    {"id": "stress-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(ASK, [["4500", "-0", "6"]]), "A", SUT("s"), SUT("k"), 2)},
    {"id": "factor-negative", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(ASK, [["4500", "120", "6"], ["4500", "120", "-3"]]), "A", SUT("s"), SUT("k"), 2)},
    {"id": "area-empty", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(ORN1C, [["D1", "", "6"]]), "A", SAB("120"), SUT("k"), 2)},
    {"id": "factor-leading-space", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(ORN1C, [["D1", "4500", " 6"]]), "A", SAB("120"), SUT("k"), 2)},
    # sınırlar: decimals
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(T(ORN2C, ORN2), "alan", SUT("sf"), SUT("faktor"), 8),
     "expected": SONUC(ORN2C + YENI, EK(ORN2, [["12337.32500000", "12.33732500"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(ORN1C, ORN1), "A", SAB("120"), SUT("k"), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(ORN1C, ORN1), "A", SAB("120"), SUT("k"), -1)},
    # sınırlar: büyüklük ve kesir basamağı
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(T(["A"], [[N]]), "A", SAB("1"), SAB("1"), 0),
     "expected": SONUC(["A"] + YENI, [[N, N, "1" + "0" * 29]])},
    {"id": "integer-digits-max-half", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(["A"], [[N + ".5"]]), "A", SAB("1"), SAB("1"), 1),
     "expected": SONUC(["A"] + YENI, [[N + ".5", N + ".5", "1" + "0" * 29 + ".0"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(T(["A"], [[N + ".5"]]), "A", SAB("1"), SAB("1"), 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(["A"], [["1" + "0" * 28]]), "A", SAB("10000"), SAB("1"), 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": G(T(ASK, [["1.12345678", "1.12345678", "1.12345678"]]), "A", SUT("s"), SUT("k"), 8),
     "expected": SONUC(ASK + YENI, [["1.12345678", "1.12345678", "1.12345678", "1.41797675", "0.00141798"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(T(ASK, [["1.123456789", "120", "6"]]), "A", SUT("s"), SUT("k"), 2)},
    # sınırlar: satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(ORN1C, []), "A", SAB("120"), SUT("k"), 2), "expected": SONUC(ORN1C + YENI, [])},
    {"id": "no-rows-stress-zero", "case": "invalid", "covers": ["no-rows", "positive-values"], "oracle": "sozlesme",
     "input": G(T(ORN1C, []), "A", SAB("0"), SUT("k"), 2)},
    {"id": "no-rows-stress-negative", "case": "invalid", "covers": ["no-rows", "positive-values"],
     "oracle": "sozlesme", "input": G(T(ORN1C, []), "A", SAB("-120"), SUT("k"), 2)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(ORN1C, []), "A", SAB("120"), SUT("K"), 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(["A"], [["2500"], ["0.5"], ["1500.5"]]), "A", SAB("1"), SAB("1"), 0),
     "expected": SONUC(["A"] + YENI, [["2500", "2500", "3"], ["0.5", "1", "0"], ["1500.5", "1501", "2"]])},
    {"id": "kn-from-exact-n", "case": "edge", "covers": ["kn-from-exact-n"], "oracle": "kn-from-exact-n",
     "input": G(T(["A"], [["1499.5"], ["2499.6"]]), "A", SAB("1"), SAB("1"), 0),
     "expected": SONUC(["A"] + YENI, [["1499.5", "1500", "1"], ["2499.6", "2500", "2"]])},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["zero-after-rounding"], "oracle": "zero-after-rounding",
     "input": G(T(ASK, [["0.004", "1", "1"], ["0.0001", "40", "1"], ["0.01", "1", "1"]]), "A", SUT("s"), SUT("k"),
                2),
     "expected": SONUC(ASK + YENI, [["0.004", "1", "1", "0.00", "0.00"], ["0.0001", "40", "1", "0.00", "0.00"],
                                    ["0.01", "1", "1", "0.01", "0.00"]])},
    {"id": "large-shape-factor", "case": "edge", "covers": ["large-shape-factor"], "oracle": "large-shape-factor",
     "input": G(T(["A"], [["5000"]]), "A", SAB("250"), SAB("1000"), 2),
     "expected": SONUC(["A"] + YENI, [["5000", "1250000000.00", "1250000.00"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": G(T(ASK, [["04500", "0120.0", "6.00"]]), "A", SUT("s"), SUT("k"), 2),
     "expected": SONUC(ASK + YENI, [["04500", "0120.0", "6.00", "3240000.00", "3240.00"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "independent-rows"], "oracle": "exact-names",
     "input": G(T(["parca", "A", "a", " "], ADLAR), "a", SAB("80"), SUT(" "), 1),
     "expected": SONUC(["parca", "A", "a", " "] + YENI,
                       EK(ADLAR, [["48000.0", "48.0"], ["48000.0", "48.0"], ["3500.0", "3.5"]]))},
    # önkoşullar ve şema
    {"id": "force-n-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["A", "force_n"], [["4500", "1"]]), "A", SAB("120"), SAB("6"), 2)},
    {"id": "force-kn-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["A", "force_kn"], [["4500", "1"]]), "A", SAB("120"), SAB("6"), 2)},
    {"id": "area-factor-same", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ORN1C, ORN1), "A", SAB("120"), SUT("A"), 2)},
    {"id": "parameter-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ORN1C, ORN1), "A", {"column": "k", "constant": "120"}, SUT("k"), 2)},
    {"id": "parameter-empty", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ORN1C, ORN1), "A", SAB("120"), {}, 2)},
    {"id": "constant-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ORN1C, ORN1), "A", SAB(120), SUT("k"), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(ORN1C, ORN1), "A", SAB("120"), SUT("k"), 2), "unit": "tonf"}},
    {"id": "missing-shape-factor", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(ORN1C, ORN1), "area_column": "A", "flow_stress": SAB("120"), "decimals": 2}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(ORN1C, [["D1", "4500", "6"], ["D2", "1250.5"]]), "A", SAB("120"), SUT("k"), 2)},
]
