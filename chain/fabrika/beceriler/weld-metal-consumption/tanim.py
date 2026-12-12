from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "weld-metal-consumption"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute deposited weld metal and filler wire consumption in kg per weld row from fillet throat size or "
            "cross-section area, weld length, density and deposition efficiency, exactly, as two new columns. Use it "
            "for welding consumable estimates.")
GOVDE = (
    "Her satırda dikiş kesiti, dikiş boyu, yoğunluk ve yığma verimliliğinden yığılan kaynak metali ağırlığını ve "
    "kaynak teli sarfiyatını kg olarak hesaplar; `deposited_kg` ve `wire_kg` sütunlarını bu sırayla tablonun "
    "sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez; satırlar bağımsızdır.\n\n"
    "Girdi: `table`, `weld_type_column`, `size_column`, `length_column`, `density` ve `efficiency` (her biri "
    "`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir alan) ve `decimals` (JSON tam sayısı "
    "0–8); başka alan yoktur. Sütun olarak verilen bütün adlar birbirinden farklıdır.\n\n"
    "- Tip (birebir dizgi): `fillet` (eşit bacaklı düz köşe kaynağı; ölçü boğaz kalınlığı a, mm; S = a²) ya da "
    "`area` (ölçü doğrudan kesit alanı, mm²). Bacak boyu z verilmez, dönüştürülmez.\n"
    "- Ölçü, boy (mm), yoğunluk (g/cm³ = kg/dm³) ve verim ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, "
    "nokta ayraç; `-0` sıfırdır). Ölçü, boy, yoğunluk > 0; verim yüzde, 0 < verim ≤ 100. Sabitler JSON metnidir ve "
    "satır olmasa da denetlenir.\n"
    "- Yığılan (kg) = S × boy × yoğunluk / 1 000 000; tel (kg) = yığılan × 100 / verim (yığılanın yuvarlanmamış "
    "kesin değeriyle). Ara adımlar ve bölme kesin kesirdir; iki sonuç bir kez `decimals` basamağına `half_up` "
    "(tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta "
    "yok; `-0` yazılmaz).\n"
    "- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `deposited_kg` ve `wire_kg` "
    "tabloda yoktur. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız "
    "tablo: yalnız iki sütun adı eklenir. Fazla dolgu, kök aralığı ve paso sayısı ayrıca modellenmez.")
D = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weld_type_column", "size_column", "length_column", "density", "efficiency", "decimals"],
    "description": "Dikiş tablosu; tip, ölçü ve boy sütun adları; yoğunluk (g/cm³) ve yüzde verim (sütun ya da "
                   "sabit); kesir basamağı.",
    "properties": {
        "table": TABLO, "weld_type_column": SUTUN_ADI, "size_column": SUTUN_ADI, "length_column": SUTUN_ADI,
        "density": D, "efficiency": D, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "both-constants", "fillet-and-area"]
SINIRLAR = ["decimals-range", "efficiency-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "positive-values"]
UCLAR = ["decimal-forms", "exact-division", "exact-names", "half-up-tie", "independent-rows",
         "wire-from-exact-deposit", "zero-after-rounding"]
KAPSAM = {
    "fillet-and-area": "Sözleşme Örnek 1: iki köşe kaynağı ve bir `area` dikişi; yoğunluk sabit, verim sütundan.",
    "all-columns": "Sözleşme Örnek 2: bütün değerler sütundan, `decimals` 4; telde tam yarı `1.37375` → `1.3738`.",
    "both-constants": "Yoğunluk ve verim sabit; iki köşe kaynağı.",
    "efficiency-range": "Verim 100 (tel = yığılan) ve 0.00000001 geçerli; 0, -0 ve 100.00000001 INVALID_INPUT.",
    "positive-values": "Ölçü, boy ve yoğunlukta en küçük pozitif `0.00000001` geçerli; `0`, `-0`, boş INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve metin `\"3\"` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı iki sonuç geçerli; yalnız telin 32 basamağı aşması ya da yuvarlamayla "
                          "10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sonuç sütunu eklenir; sabitler ve sütunların varlığı yine denetlenir.",
    "half-up-tie": "Tam yarı sıfırdan uzağa (`0.2355` → `0.236`, `0.0005` → `0.001`); yarının hemen altı aşağı.",
    "wire-from-exact-deposit": "Tel kesin yığılandan: yığılan 0.0049 → `0.00`, tel 0.0098 → `0.01` (yazılan "
                               "değerden `0.00` çıkardı).",
    "exact-division": "Verime bölme kesin: tel 50000.4999…(29 dokuz)…967 → `50000`; 28 basamaklı ondalık bağlamı "
                      "`50001` verirdi.",
    "zero-after-rounding": "Sıfıra yuvarlanan pozitif sonuçlar `0.000` yazılır, `-0.000` değil.",
    "decimal-forms": "`04.0`, `01000`, `7.850`, `090.0` gibi yazımlar sayısal değeriyle; hücreler olduğu gibi.",
    "independent-rows": "Birebir aynı satırlar ayrı hesaplanır; adı geçmeyen sütunlar denetlenmez, aynen taşınır.",
    "exact-names": "Ad eşleşmesi birebir: `Boy` ile `boy` ayrı sütunlar; `\" \"` adı geçerli.",
}
ORNEK_GECERLI = "fillet-and-area"
ORNEK_GECERSIZ = "type-wrong-case"
OGRETI = ("Yığılan kaynak metali kesit alanı × dikiş boyu × yoğunluktur; köşe kaynağında kesit a²'dir (eşit bacaklı "
          "dik üçgen, bacak a·√2). Tel sarfiyatı yığılan metalin yığma verimliliğine bölünmesidir ve yığılanın "
          "yuvarlanmamış değeriyle hesaplanır. Bütün hesap, verime bölme dahil, kesin kesirle yapılır; yalnız sonda "
          "bir kez yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Köşe kaynağı boğaz ve bacak tanımları: TM 9-237, Welding Theory and Application (kamu malı); kesit a² "
          "geometriden; yığma verimliliği tanımı; 1 g/cm³ = 1 kg/dm³ (NIST SP 811). Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: S = a² (`fillet`) ya da ölçünün kendisi (`area`); yığılan = S × boy × yoğunluk / 10^6;
tel = yığılan × 100 / verim (kesin yığılanla, kesin kesir bölmesi). İki sonuç `decimals` basamağına yarımda
sıfırdan uzağa bir kez yuvarlanır. Sonuç biçimi `{"table": {...}}`: girdi sütunları aynen, sonda `deposited_kg`,
`wire_kg`.

Sözleşmenin sessiz kaldığı noktalar (bunlar için vektör yazılmadı):
- Ölçü ya da boy için üst sınır yok; ara değerlerin büyüklüğü için sınır yok (yalnız yuvarlanmış sonucun 32 tam
  basamağı tanımlı).
- `-0.0` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor.
- `decimals` `2.0`: sözleşmede geçersiz, ama RFC 8785 gösteriminde `2` olarak yazıldığından vektörde ifade
  edilemiyor. Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.

## fillet-and-area
Sözleşme Örnek 1. K1: 16 × 1000 × 7.85 / 10^6 = 0.1256 → 0.126; tel 0.1256 × 100 / 90 = 0.139555… → 0.140.
K2: 25 × 1200 × 7.85 / 10^6 = 0.2355 → tam yarı → 0.236; tel 23.55 / 95 = 0.247894… → 0.248.
K3: 45.5 × 2500 × 7.85 / 10^6 = 0.8929375 → 0.893; tel 89.29375 / 65 = 1.37375 → 1.374.

## all-columns
Sözleşme Örnek 2: yığılan 0.8929375 → 0.8929; tel 1.37375 → tam yarı → 1.3738.

## both-constants
Yoğunluk 7.85, verim 92.5 sabit, `decimals` 3. C1 fillet 6, boy 1500: 36 × 1500 × 7.85 / 10^6 = 0.4239 → 0.424;
tel 42.39 / 92.5 = 0.458270… → 0.458. C2 fillet 8, boy 800: 64 × 800 × 7.85 / 10^6 = 0.40192 → 0.402; tel
40.192 / 92.5 = 0.434508… → 0.435.

## efficiency-range
K1 değerleri (fillet 4, boy 1000, yoğunluk 7.85 → yığılan 0.1256), `decimals` 3.
Verim 100: tel = 0.1256 → 0.126 (yığılanla aynı). Verim 0.00000001: tel = 12.56 / 10^-8 = 1256000000 →
1256000000.000. Verim 0, -0 ve 100.00000001 → INVALID_INPUT.

## positive-values
`decimals` 8, verim 100 sabit, yoğunluk sütundan. P1 area 0.00000001, boy 1000000, yoğunluk 1 → 10^-8 →
0.00000001; tel aynı. P2 fillet 0.00000001: S = 10^-16, boy 1000000, yoğunluk 1 → 10^-16 → 0.00000000.
P3 area 1000, boy 0.00000001, yoğunluk 1000000 → 1000 × 10^-8 × 10^6 / 10^6 = 0.00001 → 0.00001000.
P4 area 1000, boy 1000, yoğunluk 0.00000001 → 10^6 × 10^-8 / 10^6 = 10^-8 → 0.00000001.
Geçersiz: ölçü `-0`; ölçü `""`; boy `0`; sabit yoğunluk `0`.

## decimals-range
`decimals` 0, verim sütundan. D1 area 500, boy 1000, yoğunluk 1: 0.5 → tam yarı → 1; verim 40: 1.25 → 1.
D2 fillet 10, boy 2000, yoğunluk 7.85: 100 × 2000 × 7.85 / 10^6 = 1.57 → 2; verim 85: 157 / 85 = 1.8470… → 2.
`decimals` 8, K2 satırı (verim 95): yığılan 0.2355 → 0.23550000; tel 0.24789473|68… → 0.24789474.
`decimals` 9, -1 ve `"3"` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. area, boy 1000000, yoğunluk 1, verim 100, `decimals` 0. S N → yığılan N, tel N. S N.4 → N.4 → N,
tel N. Geçersiz: S N, verim 99.99999999 → tel N × 100 / 99.99999999 = 100000000010000000001000000000099.0000…
(33 basamak) → yığılan geçerli olsa da INVALID_INPUT. S N.5 → yığılan N.5 → tam yarı → 10^32 → INVALID_INPUT.

## fraction-digits-max
area 0.12345678, boy 1000000, yoğunluk 1, verim 99.99999999, `decimals` 8: yığılan 0.12345678; tel 12.345678 /
99.99999999 = 0.123456780012345678… → 0.12345678. Ölçü `0.123456789` → INVALID_INPUT.

## no-rows
columns [dikis, tip, olcu, boy, verim], rows [], yoğunluk 7.85 sabit → iki sütun eklenir, rows []. Satırsızken
sabit verim `0` ve tabloda olmayan verim sütunu → INVALID_INPUT.

## half-up-tie
Yoğunluk sütundan, verim 100, `decimals` 3. H1 area 0.5, boy 1000, yoğunluk 1 → 0.0005 → tam yarı → 0.001; tel
aynı. H2 area 0.49999999 → 0.00049999999 → 0.000; tel aynı. H3 K2 (fillet 5, 1200, 7.85; verim 100) → 0.2355 →
0.236; tel aynı.

## wire-from-exact-deposit
area 49, boy 100, yoğunluk 1, verim 50, `decimals` 2: yığılan 49 × 100 / 10^6 = 0.0049 → 0.00; tel 0.49 / 50 =
0.0098 → 0.01. Yazılan yığılandan (0.00) tel 0.00 olurdu.

## exact-division
area S = 15000149999999999999999999.99999999, boy 0.00000001, yoğunluk 0.00000001, verim 3, `decimals` 0.
S × boy × yoğunluk = 1500015000 − 10^-24; yığılan = 1500.015 − 10^-30 → 1500.
tel = (150001.5 − 10^-28) / 3 = 50000.5 − (1/3)·10^-28 = 50000.4999…967… → kesin değer yarının altında → 50000.
28 anlamlı basamaklı ondalık bağlamında bölme (ya da çarpma) 50000.5'e yuvarlanır ve yanlış 50001 verir.

## zero-after-rounding
fillet 0.1, boy 10, yoğunluk 7.85, verim 1, `decimals` 3: 0.01 × 10 × 7.85 / 10^6 = 0.00000785 → 0.000; tel
0.000785 → 0.000.

## decimal-forms
fillet `04.0`, boy `01000`, yoğunluk `7.850`, verim `090.0`, `decimals` 3 → K1 ile aynı → 0.126, 0.140. Hücreler
olduğu gibi kalır.

## independent-rows
Yoğunluk 7.85, verim 80 sabit, `decimals` 3. İki birebir aynı satır fillet 6, boy 1000: 36 × 1000 × 7.85 / 10^6 =
0.2826 → 0.283; tel 28.26 / 80 = 0.35325 → 0.353. `not` sütunundaki `""` ve `abc` denetlenmez.

## exact-names
columns [tip, Boy, boy, " "]; ölçü `" "` (10), boy sütunu `boy` (1000); `Boy` 7 kullanılmaz; yoğunluk 1 ve verim
100 sabit, `decimals` 3. fillet 10 → 100 × 1000 / 10^6 = 0.1 → 0.100; tel 0.100.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIKIS = ["deposited_kg", "wire_kg"]
N = "9" * 32


def WM(tablo, tip, olcu, boy, yog, verim, ondalik):
    return {"table": tablo, "weld_type_column": tip, "size_column": olcu, "length_column": boy, "density": yog,
            "efficiency": verim, "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + CIKIS, satirlar)}


# Örnek 1 düzeni: dikis, tip, olcu, boy, verim; yoğunluk sabit
S5 = ["dikis", "tip", "olcu", "boy", "verim"]
ORNEK1 = [["K1", "fillet", "4", "1000", "90"], ["K2", "fillet", "5", "1200", "95"],
          ["K3", "area", "45.5", "2500", "65"]]


def O1(satirlar, ondalik=3, yog="7.85"):
    return WM(T(S5, satirlar), "tip", "olcu", "boy", SAB(yog), SUT("verim"), ondalik)


# Hepsi sütundan: no, t, S, L, rho, eta
S6 = ["no", "t", "S", "L", "rho", "eta"]


def H(satirlar, ondalik):
    return WM(T(S6, satirlar), "t", "S", "L", SUT("rho"), SUT("eta"), ondalik)


# Yoğunluk sütundan, verim sabit: no, t, S, L, rho
S5Y = ["no", "t", "S", "L", "rho"]


def Y(satirlar, ondalik, verim="100"):
    return WM(T(S5Y, satirlar), "t", "S", "L", SUT("rho"), SAB(verim), ondalik)


K1 = ["K1", "fillet", "4", "1000", "7.85"]
VER = [K1 + ["100"], K1 + ["0.00000001"]]
POZ = [["P1", "area", "0.00000001", "1000000", "1"], ["P2", "fillet", "0.00000001", "1000000", "1"],
       ["P3", "area", "1000", "0.00000001", "1000000"], ["P4", "area", "1000", "1000", "0.00000001"]]
SIFIR = [["D1", "area", "500", "1000", "1", "40"], ["D2", "fillet", "10", "2000", "7.85", "85"]]
BUYUK = [["N1", "area", N, "1000000", "1", "100"], ["N2", "area", N + ".4", "1000000", "1", "100"]]
YARI = [["H1", "area", "0.5", "1000", "1"], ["H2", "area", "0.49999999", "1000", "1"],
        ["H3", "fillet", "5", "1200", "7.85"]]
KESIN = "15000149999999999999999999.99999999"
BAG = [["B1", "", "fillet", "6", "1000"], ["B1", "abc", "fillet", "6", "1000"]]
VEKTORLER = [
    {"id": "fillet-and-area", "case": "typical", "covers": ["fillet-and-area", "half-up-tie"],
     "oracle": "fillet-and-area", "input": O1(ORNEK1),
     "expected": SONUC(S5, EK(ORNEK1, [("0.126", "0.140"), ("0.236", "0.248"), ("0.893", "1.374")]))},
    {"id": "all-columns", "case": "typical", "covers": ["all-columns", "half-up-tie"], "oracle": "all-columns",
     "input": H([["K3", "area", "45.5", "2500", "7.85", "65"]], 4),
     "expected": SONUC(S6, [["K3", "area", "45.5", "2500", "7.85", "65", "0.8929", "1.3738"]])},
    {"id": "both-constants", "case": "typical", "covers": ["both-constants"], "oracle": "both-constants",
     "input": WM(T(["dikis", "tip", "olcu", "boy"], [["C1", "fillet", "6", "1500"], ["C2", "fillet", "8", "800"]]),
                 "tip", "olcu", "boy", SAB("7.85"), SAB("92.5"), 3),
     "expected": SONUC(["dikis", "tip", "olcu", "boy"], [["C1", "fillet", "6", "1500", "0.424", "0.458"],
                                                         ["C2", "fillet", "8", "800", "0.402", "0.435"]])},
    # sınırlar
    {"id": "efficiency-range", "case": "boundary", "covers": ["efficiency-range"], "oracle": "efficiency-range",
     "input": H(VER, 3), "expected": SONUC(S6, EK(VER, [("0.126", "0.126"), ("0.126", "1256000000.000")]))},
    {"id": "efficiency-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1([["K1", "fillet", "4", "1000", "0"]] + ORNEK1[1:])},
    {"id": "efficiency-negative-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": H([K1 + ["-0"]], 3)},
    {"id": "efficiency-over", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": O1([["K1", "fillet", "4", "1000", "100.00000001"]])},
    {"id": "positive-min", "case": "boundary", "covers": ["positive-values", "zero-after-rounding"],
     "oracle": "positive-values", "input": Y(POZ, 8),
     "expected": SONUC(S5Y, EK(POZ, [("0.00000001", "0.00000001"), ("0.00000000", "0.00000000"),
                                     ("0.00001000", "0.00001000"), ("0.00000001", "0.00000001")]))},
    {"id": "size-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": O1([["K1", "fillet", "-0", "1000", "90"]] + ORNEK1[1:])},
    {"id": "size-empty", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": O1([["K1", "fillet", "", "1000", "90"]] + ORNEK1[1:])},
    {"id": "length-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": Y([["P1", "area", "10", "0", "1"]], 8)},
    {"id": "density-constant-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": O1(ORNEK1, 3, "0")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": H(SIFIR, 0), "expected": SONUC(S6, EK(SIFIR, [("1", "1"), ("2", "2")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1([ORNEK1[1]], 8), "expected": SONUC(S5, [ORNEK1[1] + ["0.23550000", "0.24789474"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(ORNEK1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(ORNEK1, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(ORNEK1, "3")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": H(BUYUK, 0), "expected": SONUC(S6, EK(BUYUK, [(N, N), (N, N)]))},
    {"id": "integer-digits-over-wire", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": H([["N3", "area", N, "1000000", "1", "99.99999999"]], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": H([["N4", "area", N + ".5", "1000000", "1", "100"]], 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": H([["F1", "area", "0.12345678", "1000000", "1", "99.99999999"]], 8),
     "expected": SONUC(S6, [["F1", "area", "0.12345678", "1000000", "1", "99.99999999", "0.12345678",
                             "0.12345678"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": H([["F2", "area", "0.123456789", "1000000", "1", "100"]], 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1([]), "expected": SONUC(S5, [])},
    {"id": "no-rows-bad-efficiency", "case": "invalid", "covers": ["efficiency-range", "no-rows"],
     "oracle": "sozlesme", "input": WM(T(S5, []), "tip", "olcu", "boy", SAB("7.85"), SAB("0"), 3)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": WM(T(S5, []), "tip", "olcu", "boy", SAB("7.85"), SUT("eta"), 3)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": Y(YARI, 3),
     "expected": SONUC(S5Y, EK(YARI, [("0.001", "0.001"), ("0.000", "0.000"), ("0.236", "0.236")]))},
    {"id": "wire-from-exact-deposit", "case": "edge", "covers": ["wire-from-exact-deposit"],
     "oracle": "wire-from-exact-deposit", "input": H([["W1", "area", "49", "100", "1", "50"]], 2),
     "expected": SONUC(S6, [["W1", "area", "49", "100", "1", "50", "0.00", "0.01"]])},
    {"id": "exact-division", "case": "edge", "covers": ["exact-division"], "oracle": "exact-division",
     "input": H([["X1", "area", KESIN, "0.00000001", "0.00000001", "3"]], 0),
     "expected": SONUC(S6, [["X1", "area", KESIN, "0.00000001", "0.00000001", "3", "1500", "50000"]])},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["zero-after-rounding"], "oracle": "zero-after-rounding",
     "input": H([["Z1", "fillet", "0.1", "10", "7.85", "1"]], 3),
     "expected": SONUC(S6, [["Z1", "fillet", "0.1", "10", "7.85", "1", "0.000", "0.000"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": H([["K1", "fillet", "04.0", "01000", "7.850", "090.0"]], 3),
     "expected": SONUC(S6, [["K1", "fillet", "04.0", "01000", "7.850", "090.0", "0.126", "0.140"]])},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": WM(T(["dikis", "not", "tip", "olcu", "boy"], BAG), "tip", "olcu", "boy", SAB("7.85"), SAB("80"), 3),
     "expected": SONUC(["dikis", "not", "tip", "olcu", "boy"], EK(BAG, [("0.283", "0.353"), ("0.283", "0.353")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": WM(T(["tip", "Boy", "boy", " "], [["fillet", "7", "1000", "10"]]), "tip", " ", "boy", SAB("1"),
                 SAB("100"), 3),
     "expected": SONUC(["tip", "Boy", "boy", " "], [["fillet", "7", "1000", "10", "0.100", "0.100"]])},
    # önkoşullar ve şema
    {"id": "type-wrong-case", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["K1", "Fillet", "4", "1000", "90"]] + ORNEK1[1:])},
    {"id": "type-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["K1", " fillet", "4", "1000", "90"]])},
    {"id": "type-not-listed", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["K4", "butt", "4", "1000", "90"]])},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": WM(T(S5 + ["wire_kg"], [r + ["x"] for r in ORNEK1]), "tip", "olcu", "boy", SAB("7.85"),
                 SUT("verim"), 3)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": WM(T(S6, [["K3", "area", "45.5", "2500", "7.85", "65"]]), "t", "S", "L", SUT("eta"), SUT("eta"), 4)},
    {"id": "constant-number", "case": "invalid", "oracle": "sozlesme",
     "input": O1(ORNEK1) | {"density": {"constant": 7.85}}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1(ORNEK1), "passes": "1"}},
]
