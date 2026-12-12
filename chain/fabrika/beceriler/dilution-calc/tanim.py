from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "dilution-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the stock volume V1 = C2 x V2 / C1 and the diluent volume V2 - V1 for a dilution, exactly, "
            "rounded half-up to 8 decimals in shortest form, as two new columns of the shared table.")
GOVDE = (
    "Her satırda stok derişimi C1, hedef derişim C2 ve hedef son hacim V2'den C1V1 = C2V2 bağıntısıyla stok hacmini "
    "V1 = C2 × V2 / C1 ve seyreltici hacmini V2 − V1 hesaplar; iki yeni sütunu sırayla `stock_volume_column`, "
    "`diluent_volume_column` adlarıyla tablonun sonuna ekler. Yalnız bu hacim adımıdır; gösterim yuvarlaması "
    "zincirde sonraki `table-column-round` adımının işidir.\n\n"
    "Girdi: `table`, `stock_concentration_column`, `target_concentration_column`, `final_volume_column`, "
    "`stock_volume_column`, `diluent_volume_column`; beşi de zorunlu, başka alan yok. Üç girdi sütun adı "
    "birbirinden farklıdır ve tabloda vardır; iki çıkış adı birbirinden farklıdır ve tabloda yoktur. C1 ile C2 aynı "
    "derişim birimindedir; hacimler V2'nin birimindedir, birim dönüşümü yoktur.\n\n"
    "Her satırda C1 > 0, C2 > 0, V2 > 0 ve C2 ≤ C1 (C2 = C1 geçerli: V1 = V2, seyreltici `0`). Hücreler ondalık "
    "metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; boş, `+1`, `1.`, `.5`, `1e3`, boşluklu "
    "metin geçersiz). V1 kesin hesaplanır ve 8 kesir basamağına `half_up` ile yuvarlanır; seyreltici = V2 − "
    "yuvarlanmış V1 (kesin), böylece yazılan iki hacmin toplamı tam V2'dir. İki sonuç en kısa biçimde yazılır: "
    "sondaki kesir sıfırları ve boş kalan nokta atılır, tam kısım en az bir basamaktır, sıfır `0` yazılır.\n\n"
    "Çıkış: girdi sütunları aynı sırayla, sonra iki yeni sütun; satırlar girdi sırasıyla. Satırsız tablo: yalnız "
    "iki sütun adı eklenir. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır; yalnız boşluktan oluşan "
    "ad geçerlidir. Adı geçmeyen sütunlar denetlenmez; yinelenen satırlar bağımsız hesaplanır. Kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "stock_concentration_column", "target_concentration_column", "final_volume_column",
                 "stock_volume_column", "diluent_volume_column"],
    "description": "Tablo, stok derişimi C1, hedef derişim C2 ve son hacim V2 sütun adları, stok hacmi V1 ve "
                   "seyreltici hacmi için iki yeni sütun adı.",
    "properties": {
        "table": TABLO, "stock_concentration_column": SUTUN_ADI, "target_concentration_column": SUTUN_ADI,
        "final_volume_column": SUTUN_ADI, "stock_volume_column": SUTUN_ADI, "diluent_volume_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["repeating-ratio", "terminating-ratio"]
SINIRLAR = ["equal-concentration", "fraction-digits-max", "half-up-8th", "integer-digits-max", "no-rows",
            "positive-inputs", "v1-zero"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "names-exact", "shortest-form", "sum-equals-v2",
         "unchecked-columns"]
KAPSAM = {
    "terminating-ratio": "C2 × V2 / C1 sonlu ondalık: seri seyreltme 1:10, 2:5, 1:4.",
    "repeating-ratio": "C2 × V2 / C1 sonu gelmeyen kesir: V1 8 basamakta `half_up`, seyreltici V2 − V1.",
    "equal-concentration": "C2 = C1 (`10.0` ile `10` dahil) geçerli: V1 = V2, seyreltici `0`; C2 bir birim fazla "
                           "(`1.50000001` > `1.5`) INVALID_INPUT.",
    "positive-inputs": "C1, C2, V2 0.00000001 geçerli; `0`, `-0`, `-10` INVALID_INPUT.",
    "half-up-8th": "V1'in 8. basamağında tam yarı yukarı (`0.000000005` → `0.00000001`, `0.000000015` → "
                   "`0.00000002`); yarının altı sıfıra.",
    "v1-zero": "V1 sıfıra yuvarlanırsa `0` yazılır ve seyreltici V2'ye eşittir.",
    "integer-digits-max": "32 tam basamaklı V2 ile V1 ve seyreltici geçerli (V1 ≤ V2 olduğundan aşım olmaz).",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki çıkış adı eklenir; aynı çıkış adları ya da bilinmeyen girdi sütunu yine "
               "INVALID_INPUT.",
    "shortest-form": "Sondaki kesir sıfırları ve boş kalan nokta atılır (`25.00000000` → `25`, `0.10` → `0.1`).",
    "sum-equals-v2": "Yazılan V1 ve seyreltici toplamı tam V2 (0.33333333 + 0.66666667 = 1).",
    "equal-decimal-forms": "Baştaki ve sondaki sıfırlı yazımlar (`04`, `010`, `10.000`, `2.50`) sayısal değeriyle "
                           "hesaplanır; girdi hücreleri olduğu gibi kalır.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `x`, `mL` denetlenmez ve aynen kalır.",
    "names-exact": "Ad harf duyarlı ve kırpmasız: `C` ≠ `c`, `V1` ≠ `v1`, `V2` ≠ `v2`; yalnız boşluktan oluşan ` ` "
                   "geçerli ad.",
    "duplicate-rows": "Aynı satırlar bağımsız hesaplanır ve ikisi de yazılır.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "target-above-stock"
OGRETI = ("Seyreltmede madde miktarı korunur: C1 × V1 = C2 × V2, buradan V1 = C2 × V2 / C1. V1 kesin hesaplanıp bir "
          "kez 8 kesir basamağına yarımda yukarı yuvarlanır; seyreltici yuvarlanmış V1'in V2'den kesin farkıdır, "
          "böylece iki hacim toplamı tam V2 kalır. Hedef derişim stoktan büyükse seyreltme yapılamaz ve girdi "
          "geçersizdir.")
KAYNAK = ("IUPAC Gold Book (kamuya açık) amount concentration c = n / V tanımı; seyreltmede madde miktarı korunur, "
          "n = C1·V1 = C2·V2. Beklenen değerler beceri koşusundan önce elle (kesir ve uzun bölme, kesin çıkarma) "
          "hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile kesin değer ve yarım farkı "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: V1 = C2 × V2 / C1 kesin kesir; 8. kesir basamağından sonrası yarıyla karşılaştırılır (eşit ya da
büyükse yukarı); seyreltici = V2 − yuvarlanmış V1 kesin çıkarma; iki değer sondaki sıfırları atılarak yazılır.
Sütunlar numune, C1, C2, V2; çıkış V1, seyreltici. N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar (sözleşme açıkça söylemiyor):
- Desene uyan baştaki sıfırlı yazımlar (`04`, `010`) olağan ondalık değeriyle okunur.

## ornek
Sözleşme örneği 1. a: 2.5 × 100 / 10 = 25; 75. b: 1 × 50 / 3 = 16.66666666|6… → 16.66666667; 50 − 16.66666667 =
33.33333333. c: 1.5 × 20 / 1.5 = 20; 0. d: 0.5 × 250 / 12.1 = 125 / 12.1 = 10.33057851|239… → 10.33057851;
250 − 10.33057851 = 239.66942149.

## terminating-ratio
s1: 100 × 10 / 1000 = 1; 9. s2: 10 × 10 / 100 = 1; 9. s3: 2 × 1 / 5 = 0.4; 0.6. s4: 0.125 × 2 / 0.5 = 0.5; 1.5.

## repeating-ratio
a: 1 × 1 / 7 = 0.14285714|2857… → 0.14285714; 1 − 0.14285714 = 0.85714286.
b: 2 / 7 = 0.28571428|5714… → 0.28571429; 0.71428571.
c: 2 × 100 / 3 = 66.66666666|6… → 66.66666667; 33.33333333.
d: 1 × 2 / 9 = 0.22222222|22… → 0.22222222; 1.77777778.

## equal-concentration
a: C1 = C2 = 1.5, V2 20 → 20; 0. b: C1 `10.0`, C2 `10` (eşit) V2 0.5 → 0.5; 0.
c: C1 2, C2 1.99999999 (< C1), V2 1 → 0.999999995 tam yarı → 1.00000000 → `1`; 1 − 1 = `0`.
C1 1.5, C2 1.50000001 → C2 > C1 → INVALID_INPUT; üçüncü satırda C1 2, C2 5 (ilk iki satır geçerli) → INVALID_INPUT.

## positive-inputs
a: C1 = C2 = V2 = 0.00000001 → V1 0.00000001; 0. b: C1 1, C2 0.00000001, V2 1 → 0.00000001; 0.99999999.
c: C1 100000000, C2 1, V2 1 → 0.00000001; 0.99999999. C1 `0`, C2 `0`, C2 `-0`, V2 `0`, V2 `-10` → INVALID_INPUT.

## half-up-8th
C1 16, C2 1 (V1 = V2 / 16). 0.00000008 → 0.000000005 tam yarı → 0.00000001; 0.00000007.
0.00000004 → 0.0000000025 → 0; 0.00000004. 0.00000024 → 0.000000015 tam yarı → 0.00000002; 0.00000022.
0.00000009 → 0.000000005625 → 0.00000001; 0.00000008. 0.00000007 → 0.000000004375 → 0; 0.00000007.

## v1-zero
a: 0.00000001 × 0.00000001 / 100000000 = 10^-24 → 0; seyreltici 0.00000001. b: 0.00000001 × 0.00000001 / 3 → 0;
0.00000001.

## integer-digits-max
a: C1 = C2 = 2, V2 N → N; 0. b: C1 2, C2 1, V2 N → N / 2 = 49999999999999999999999999999999.5; N − bu =
49999999999999999999999999999999.5. c: C1 3, C2 1, V2 N.99999999 → 33333333333333333333333333333333.33333333 (kesin);
66666666666666666666666666666666.66666666.

## fraction-digits-max
a: 0.00000001 × 0.00000003 / 0.00000003 = 0.00000001; 0.00000002. b: 0.00000001 × 3 / 3 = 0.00000001; 2.99999999.
c: C1 = C2 = V2 = 0.12345678 → 0.12345678; 0. V2 `1.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
columns [numune, C1, C2, V2], rows [] → [numune, C1, C2, V2, V1, seyreltici], rows []. Satırsızken iki çıkış adı
aynı ya da tabloda olmayan C2 sütunu → INVALID_INPUT.

## shortest-form
a: C1 `10.000`, C2 `2.50`, V2 `100.00` → 25; 75. b: C1 `04`, C2 1, V2 `010` → 1 × 10 / 4 = 2.5; 7.5.
c: C1 8, C2 1, V2 `0.80` → 0.1; 0.7.

## sum-equals-v2
a: 1/3 → 0.33333333; 0.66666667. b: 2/3 → 0.66666667; 0.33333333. c: 1/6 = 0.16666666|6… → 0.16666667;
0.83333333. d: 3 × 10 / 7 = 4.28571428|57… → 4.28571429; 5.71428571. Her satırda toplam tam V2.

## unchecked-columns
a: 1 × 100 / 4 = 25; 75. b: 1 × 10 / 2 = 5; 5. `birim` (mL, boş) ve `not` (boş, x) denetlenmez.

## names-exact
Sütunlar C, c, ` `; stok C, hedef c, son hacim ` `; çıkış V1 ve v1 (farklı adlar).
1 × 5 / 10 = 0.5; 4.5. 4 × 0.3 / 4 = 0.3; 0. Tablo [numune, C1, C2, V2] iken `final_volume_column` `v2` →
INVALID_INPUT.

## duplicate-rows
İki aynı satır C1 3, C2 1, V2 50: ikisi de 16.66666667; 33.33333333.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK2 = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
D = ["numune", "C1", "C2", "V2"]
DO = D + ["V1", "seyreltici"]
N = "9" * 32


def DL(satirlar, sutunlar=D, c1="C1", c2="C2", v2="V2", v1="V1", seyreltici="seyreltici"):
    return {"table": T(sutunlar, satirlar), "stock_concentration_column": c1, "target_concentration_column": c2,
            "final_volume_column": v2, "stock_volume_column": v1, "diluent_volume_column": seyreltici}


ORNEK = [["a", "10", "2.5", "100"], ["b", "3", "1", "50"], ["c", "1.5", "1.5", "20"], ["d", "12.1", "0.5", "250"]]
SERI = [["s1", "1000", "100", "10"], ["s2", "100", "10", "10"], ["s3", "5", "2", "1"], ["s4", "0.5", "0.125", "2"]]
DEVIRLI = [["a", "7", "1", "1"], ["b", "7", "2", "1"], ["c", "3", "2", "100"], ["d", "9", "1", "2"]]
ESIT = [["a", "1.5", "1.5", "20"], ["b", "10.0", "10", "0.5"], ["c", "2", "1.99999999", "1"]]
KUCUK = [["a", "0.00000001", "0.00000001", "0.00000001"], ["b", "1", "0.00000001", "1"], ["c", "100000000", "1", "1"]]
YARI8 = [["a", "16", "1", "0.00000008"], ["b", "16", "1", "0.00000004"], ["c", "16", "1", "0.00000024"],
         ["d", "16", "1", "0.00000009"], ["e", "16", "1", "0.00000007"]]
SIFIR_V1 = [["a", "100000000", "0.00000001", "0.00000001"], ["b", "3", "0.00000001", "0.00000001"]]
BUYUK = [["a", "2", "2", N], ["b", "2", "1", N], ["c", "3", "1", N + ".99999999"]]
KESIR8 = [["a", "0.00000003", "0.00000001", "0.00000003"], ["b", "3", "0.00000001", "3"],
          ["c", "0.12345678", "0.12345678", "0.12345678"]]
YAZIM = [["a", "10.000", "2.50", "100.00"], ["b", "04", "1", "010"], ["c", "8", "1", "0.80"]]
TOPLAM = [["a", "3", "1", "1"], ["b", "3", "2", "1"], ["c", "6", "1", "1"], ["d", "7", "3", "10"]]
DENETSIZ = [["a", "4", "1", "100", "mL", ""], ["", "2", "1", "10", "", "x"]]
ADLAR = [["10", "1", "5"], ["4", "4", "0.3"]]
AYNI = [["a", "3", "1", "50"], ["a", "3", "1", "50"]]
TEK = [["a", "10", "2.5", "100"]]
VEKTORLER = [
    {"id": "ornek", "case": "typical",
     "covers": ["equal-concentration", "repeating-ratio", "sum-equals-v2", "terminating-ratio"], "oracle": "ornek",
     "input": DL(ORNEK),
     "expected": SONUC(DO, EK2(ORNEK, [("25", "75"), ("16.66666667", "33.33333333"), ("20", "0"),
                                       ("10.33057851", "239.66942149")]))},
    {"id": "serial-dilution", "case": "typical", "covers": ["terminating-ratio"], "oracle": "terminating-ratio",
     "input": DL(SERI),
     "expected": SONUC(DO, EK2(SERI, [("1", "9"), ("1", "9"), ("0.4", "0.6"), ("0.5", "1.5")]))},
    {"id": "repeating-volumes", "case": "typical", "covers": ["repeating-ratio", "sum-equals-v2"],
     "oracle": "repeating-ratio",
     "input": DL(DEVIRLI),
     "expected": SONUC(DO, EK2(DEVIRLI, [("0.14285714", "0.85714286"), ("0.28571429", "0.71428571"),
                                         ("66.66666667", "33.33333333"), ("0.22222222", "1.77777778")]))},
    # sınırlar
    {"id": "equal-concentration", "case": "boundary", "covers": ["equal-concentration", "equal-decimal-forms",
                                                                 "half-up-8th"],
     "oracle": "equal-concentration",
     "input": DL(ESIT), "expected": SONUC(DO, EK2(ESIT, [("20", "0"), ("0.5", "0"), ("1", "0")]))},
    {"id": "target-above-stock", "case": "invalid", "covers": ["equal-concentration"], "oracle": "sozlesme",
     "input": DL([["a", "1.5", "1.50000001", "20"]])},
    {"id": "target-above-stock-later-row", "case": "invalid", "covers": ["equal-concentration"],
     "oracle": "sozlesme", "input": DL([["a", "10", "2.5", "100"], ["b", "3", "1", "50"], ["c", "2", "5", "10"]])},
    {"id": "positive-tiny", "case": "boundary", "covers": ["positive-inputs"], "oracle": "positive-inputs",
     "input": DL(KUCUK),
     "expected": SONUC(DO, EK2(KUCUK, [("0.00000001", "0"), ("0.00000001", "0.99999999"),
                                       ("0.00000001", "0.99999999")]))},
    {"id": "stock-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": DL([["a", "0", "0", "10"]])},
    {"id": "target-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": DL([TEK[0], ["b", "10", "0", "10"]])},
    {"id": "target-negative-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": DL([["a", "10", "-0", "10"]])},
    {"id": "volume-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": DL([["a", "10", "1", "0"]])},
    {"id": "volume-negative", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": DL([TEK[0], ["b", "10", "1", "-10"]])},
    {"id": "half-up-8th", "case": "boundary", "covers": ["half-up-8th", "v1-zero"], "oracle": "half-up-8th",
     "input": DL(YARI8),
     "expected": SONUC(DO, EK2(YARI8, [("0.00000001", "0.00000007"), ("0", "0.00000004"),
                                       ("0.00000002", "0.00000022"), ("0.00000001", "0.00000008"),
                                       ("0", "0.00000007")]))},
    {"id": "v1-zero", "case": "boundary", "covers": ["v1-zero"], "oracle": "v1-zero",
     "input": DL(SIFIR_V1), "expected": SONUC(DO, EK2(SIFIR_V1, [("0", "0.00000001"), ("0", "0.00000001")]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": DL(BUYUK),
     "expected": SONUC(DO, EK2(BUYUK, [(N, "0"), ("4" + "9" * 31 + ".5", "4" + "9" * 31 + ".5"),
                                       ("3" * 32 + ".33333333", "6" * 32 + ".66666666")]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": DL(KESIR8),
     "expected": SONUC(DO, EK2(KESIR8, [("0.00000001", "0.00000002"), ("0.00000001", "2.99999999"),
                                        ("0.12345678", "0")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": DL([["a", "10", "1", "1.000000001"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": DL([]), "expected": SONUC(DO, [])},
    {"id": "no-rows-same-output-names", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DL([], seyreltici="V1")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DL([], c2="C3")},
    # uçlar
    {"id": "shortest-form", "case": "edge", "covers": ["equal-decimal-forms", "shortest-form"],
     "oracle": "shortest-form",
     "input": DL(YAZIM), "expected": SONUC(DO, EK2(YAZIM, [("25", "75"), ("2.5", "7.5"), ("0.1", "0.7")]))},
    {"id": "sum-equals-v2", "case": "edge", "covers": ["sum-equals-v2"], "oracle": "sum-equals-v2",
     "input": DL(TOPLAM),
     "expected": SONUC(DO, EK2(TOPLAM, [("0.33333333", "0.66666667"), ("0.66666667", "0.33333333"),
                                        ("0.16666667", "0.83333333"), ("4.28571429", "5.71428571")]))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": DL(DENETSIZ, sutunlar=D + ["birim", "not"]),
     "expected": SONUC(D + ["birim", "not", "V1", "seyreltici"], EK2(DENETSIZ, [("25", "75"), ("5", "5")]))},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": DL(ADLAR, sutunlar=["C", "c", " "], c1="C", c2="c", v2=" ", v1="V1", seyreltici="v1"),
     "expected": SONUC(["C", "c", " ", "V1", "v1"], EK2(ADLAR, [("0.5", "4.5"), ("0.3", "0")]))},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": DL(TEK, v2="v2")},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": DL(AYNI),
     "expected": SONUC(DO, EK2(AYNI, [("16.66666667", "33.33333333"), ("16.66666667", "33.33333333")]))},
    # önkoşullar ve şema
    {"id": "output-same-name", "case": "invalid", "oracle": "sozlesme", "input": DL(TEK, seyreltici="V1")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": DL(TEK, v1="numune")},
    {"id": "input-same-name", "case": "invalid", "oracle": "sozlesme", "input": DL(TEK, c2="C1")},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": DL([TEK[0], ["b", "3", "", "50"]])},
    {"id": "exponent-cell", "case": "invalid", "oracle": "sozlesme", "input": DL([["a", "10", "1", "1e2"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**DL(TEK), "unit": "mL"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in DL(TEK).items() if k != "diluent_volume_column"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": DL([TEK[0], ["b", "3", "1"]])},
]
