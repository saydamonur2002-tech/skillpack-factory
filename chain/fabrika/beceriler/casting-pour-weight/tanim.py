from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "casting-pour-weight"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute poured metal, feeder and gating allowance and, if a melt loss is given, melted metal in kg per "
            "casting row from part weight and casting yield, exactly, as new columns. Use it for foundry metal needs.")
GOVDE = (
    "Her satırda döküm (parça) ağırlığı W ve döküm verimi Y'den dökülecek metal ağırlığını ve besleyici+yolluk "
    "payını, `melt_loss` verilmişse ergitilecek metal ağırlığını da kg olarak hesaplar; `pour_kg`, "
    "`feeder_gating_kg` ve (yalnız `melt_loss` verilmişse) `melt_kg` sütunlarını bu sırayla tablonun sonuna ekler. "
    "Girdi sütunları, hücreleri ve satır sırası değişmez; satırlar bağımsızdır.\n\n"
    "Girdi: `table`, `weight_column`, `yield` ve isteğe bağlı `melt_loss` (her biri `{\"column\": ad}` ya da "
    "`{\"constant\": ondalık metin}`, tam olarak bir alan) ve `decimals` (JSON tam sayısı 0–8); başka alan yoktur.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). W > 0 (kg); "
    "Y yüzde, 0 < Y ≤ 100; L (ergitme kaybı, ergitilen metale göre yüzde) 0 ≤ L < 100. Sabitler JSON metnidir ve "
    "satır olmasa da denetlenir; sütun değerleri her satırda ayrı doğrulanır.\n"
    "- Dökülecek P = W × 100 / Y; pay R = P − W; ergitilecek M = P × 100 / (100 − L). Bütün ara adımlar kesin "
    "kesirdir; R ve M yuvarlanmamış kesin P'den hesaplanır. Her sonuç bir kez, birbirinden bağımsız olarak "
    "`decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla "
    "yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz).\n"
    "- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (≥ 10^32) girdi geçersizdir.\n"
    "- Birim kg'dır; birim dönüşümü ve denetimi yoktur.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; sütun olarak verilen adlar tabloda vardır ve birbirinden "
    "farklıdır; `pour_kg`, `feeder_gating_kg` ve (`melt_loss` verilmişse) `melt_kg` tabloda yoktur. `melt_loss` "
    "yoksa tablodaki `melt_kg` sütunu aynen taşınır. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun adları eklenir.")
P = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "yield", "decimals"],
    "description": "Döküm tablosu, parça ağırlığı sütunu (kg), yüzde döküm verimi ve isteğe bağlı yüzde ergitme "
                   "kaybı (sütun ya da sabit), kesir basamağı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "yield": P, "melt_loss": P,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-loss", "column-yield-no-loss", "constant-yield-with-loss"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "melt-loss-range", "no-rows",
            "positive-weight", "yield-range"]
UCLAR = ["decimal-forms", "exact-names", "from-exact-pour", "half-up-tie", "independent-rows", "melt-kg-passthrough",
         "negative-zero-loss", "zero-after-rounding", "zero-allowance"]
KAPSAM = {
    "constant-yield-with-loss": "Sözleşme Örnek 1: verim 62.5 ve kayıp 4 sabit; üç sonuç sütunu.",
    "column-yield-no-loss": "Sözleşme Örnek 2: verim sütundan, kayıp yok; `melt_kg` yazılmaz.",
    "column-loss": "Verim sabit, kayıp sütundan (5, 2.5, 0); adı geçmeyen not sütunu denetlenmez.",
    "yield-range": "Verim 100 ve 0.00000001 geçerli; 0, -0 ve 100.01 INVALID_INPUT.",
    "melt-loss-range": "Kayıp 0 ve 99.99999999 geçerli; 100 ve -1 INVALID_INPUT.",
    "positive-weight": "Ağırlık 0.00000001 geçerli; `0`, `-0` ve `12,5` hücre INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuçlar geçerli; yalnız ergitilecek metalin aşması, dökülecek metalin "
                          "aşması ve yuvarlamayla 10^32 INVALID_INPUT.",
    "fraction-digits-max": "Üç girdide 8 kesir basamağı kesin hesaplanır; 9 kesir basamaklı ağırlık INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adları; sabit verim 0 ya da sabit kayıp 100 INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa (`0.0005` → `0.001`, `0.0045` → `0.005`); yarının hemen altı aşağı.",
    "from-exact-pour": "Pay ve ergitilecek metal kesin P'den: P 33.333… → `33.33` ama M `66.67` (yazılan P'den "
                       "66.66 çıkardı); P 1.005 → `1.01`, R `0.20`.",
    "zero-allowance": "Verim 100: pay `0.00`.",
    "negative-zero-loss": "Kayıp `-0` sıfır sayılır: ergitilecek = dökülecek.",
    "zero-after-rounding": "Sıfıra yuvarlanan pozitif sonuçlar `0.00` yazılır, `-0.00` değil.",
    "melt-kg-passthrough": "Kayıp verilmemişse tablodaki `melt_kg` sütunu aynen taşınır, yeni sütun yazılmaz.",
    "decimal-forms": "`007`, `062.50`, `04.0`, `100.00` gibi yazımlar sayısal değeriyle; hücreler olduğu gibi.",
    "independent-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır.",
    "exact-names": "Ad eşleşmesi birebir: `W` ile `w` ayrı sütunlar; `\" \"` adı geçerli; adı geçmeyen `W` "
                   "sütunu denetlenmez.",
}
ORNEK_GECERLI = "constant-yield-with-loss"
ORNEK_GECERSIZ = "yield-zero"
OGRETI = ("Döküm verimi parça ağırlığının dökülen metale oranıdır; dökülecek metal parça ağırlığı × 100 / verimdir, "
          "farkı besleyici ve yolluk payıdır. Ergitme kaybı ergitilen metale göre tanımlandığından ergitilecek metal "
          "dökülecek × 100 / (100 − kayıp)'tır. Pay ve ergitilecek metal yuvarlanmamış dökülecek metalden hesaplanır; "
          "üç sonuç birbirinden bağımsız olarak sonda bir kez yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Döküm verimi ve ergitme kaybı tanımları genel dökümhane tanımlarıdır (sözleşmedeki formüller); bu tanımları "
          "içeren kamu malı bir belge madde düzeyinde gösterilemediğinden belge adı yazılmadı. Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: P = W × 100 / Y; R = P − W; M = P × 100 / (100 − L) (yalnız `melt_loss` verilmişse); R ve M
kesin P'den. Üç sonuç `decimals` basamağına yarımda sıfırdan uzağa birbirinden bağımsız bir kez yuvarlanır.
Sonuç biçimi `{"table": {...}}`: girdi sütunları aynen, sonda `pour_kg`, `feeder_gating_kg`, (`melt_kg`).

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- `yield.column` ile `melt_loss.column` için ayrıca örnek yok; "sütun olarak verilen bütün adlar birbirinden
  farklıdır" kuralı açık olduğundan yalnız `weight_column` = `yield.column` çakışması sınandı.
- `-0.0` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor (vektörde yalnız `-0`).
- `decimals` `2.0`: sözleşmede geçersiz, ama RFC 8785 (JCS) gösteriminde `2` yazıldığından vektörde ifade
  edilemiyor. Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.
- Ağırlık için üst sınır yok; yalnız yuvarlanmış sonucun 32 tam basamağı tanımlı.

## constant-yield-with-loss
Sözleşme Örnek 1, `decimals` 2. P1: 1250 / 62.5 = 20 → 20.00; R 7.5 → 7.50; M 2000 / 96 = 20.8333… → 20.83.
P2: 700 / 62.5 = 11.2 → 11.20; R 4.2 → 4.20; M 1120 / 96 = 11.6666… → 11.67. P3: 330 / 62.5 = 5.28; R 1.98;
M 528 / 96 = 5.5 → 5.50.

## column-yield-no-loss
Sözleşme Örnek 2, `decimals` 2. A: 4500 / 70 = 64.285714… → 64.29; R 19.285714… → 19.29. B: 80.4 / 80 = 1.005 →
tam yarı → 1.01; R 1.005 − 0.804 = 0.201 → 0.20. C: 250 / 100 = 2.5 → 2.50; R 0 → 0.00. `melt_kg` yok.

## column-loss
Verim 80 sabit, kayıp sütundan, `decimals` 3; `not` sütunundaki boş ve `x` denetlenmez.
R1 W 40, L 5: P 4000 / 80 = 50 → 50.000; R 10.000; M 5000 / 95 = 52.6315789… → 52.632.
R2 W 12, L 2.5: P 15 → 15.000; R 3.000; M 1500 / 97.5 = 15.3846153… → 15.385.
R3 W 8, L 0: P 10 → 10.000; R 2.000; M 10 → 10.000.

## yield-range
Y 100 sabit, `decimals` 2: W 3.75 → P 3.75, R 0.00; W 10 → 10.00, 0.00.
Y 0.00000001 sabit, `decimals` 1: W 0.3 → P 30 / 10^-8 = 3000000000 → 3000000000.0; R 2999999999.7.
Geçersiz: sabit Y `0`; Y hücresi `-0`; Y hücresi `100.01`.

## melt-loss-range
W 0.3, Y 100, L 99.99999999, `decimals` 2: P 0.30; R 0.00; M 30 / 0.00000001 = 3000000000 → 3000000000.00.
L 0: `column-loss` R3. Geçersiz: sabit L `100`; L hücresi `-1`.

## positive-weight
Y sütundan, L 50 sabit, `decimals` 8. W 0.00000001, Y 50: P 0.00000002; R 0.00000001; M 0.00000004.
W 0.00000001, Y 100: P 0.00000001; R 0.00000000; M 0.00000002.
Geçersiz: üçüncü satırda W `0`; W `-0`; W `12,5`.

## decimals-range
`decimals` 0, Y sütundan, L 4 sabit. W 45, Y 70: P 64.2857… → 64; R 19.2857… → 19; M 6428.571… / 96 = 66.964… → 67.
W 1, Y 40: P 2.5 → tam yarı → 3; R 1.5 → 2; M 250 / 96 = 2.6041… → 3.
`decimals` 8. W 1, Y 3: P 100/3 = 33.33333333|33… → 33.33333333; R 97/3 → 32.33333333; M 10000/288 =
34.72222222|2… → 34.72222222. W 2, Y 3: P 66.66666666|66… → 66.66666667; R 64.66666667; M 20000/288 =
69.44444444|4… → 69.44444444. `decimals` 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. W N, Y 100, L 0, `decimals` 0: P N, R 0, M N (hepsi 32 basamak, geçerli).
W N.5, Y 100, kayıp yok, `decimals` 1: P N.5, R 0.0.
Geçersiz: W N, Y 100, L 1: P geçerli ama M = N × 100 / 99 = 101010101010101010101010101010100 (33 basamak).
W N.5, Y 100, `decimals` 0: P tam yarı → 10^32 (33 basamak). W N, Y 1: P = 100N (34 basamak).

## fraction-digits-max
W 0.00000003, Y 0.00000007, L 0.00000001, `decimals` 8: P 300/7 = 42.85714285|714… → 42.85714286;
R 42.85714282|714… → 42.85714283; M (300/7) × 100 / 99.99999999 = 42.85714286|142… → 42.85714286.
Geçersiz: W `0.123456789` (9 kesir basamağı).

## no-rows
Örnek 1'in satırsızı: columns [parca, w, pour_kg, feeder_gating_kg, melt_kg], rows []. Satırsızken sabit Y `0` ve
sabit L `100` → INVALID_INPUT.

## half-up-tie
Y 100, L 20 sabit, `decimals` 3. W 0.0005: P 0.0005 → tam yarı → 0.001; R 0.000; M 0.000625 → 0.001.
W 0.00049999: P → 0.000 (yarının altı); R 0.000; M 0.0006249875 → 0.001. W 0.0036: P 0.004; R 0.000;
M 0.0045 → tam yarı → 0.005.

## from-exact-pour
Y sütundan, L 50 sabit, `decimals` 2. W 1, Y 3: P 33.333… → 33.33; R 32.333… → 32.33; M 66.666… → 66.67 (yazılan
33.33'ten 66.66 çıkardı). W 0.804, Y 80: P 1.005 → 1.01; R 0.201 → 0.20; M 2.01 → 2.01.

## negative-zero-loss
Örnek 1'in ilk iki satırı, L `-0` sabit: M = P. P1 20.00, 7.50, 20.00; P2 11.20, 4.20, 11.20.

## zero-after-rounding
Y sütundan, L 4 sabit, `decimals` 2. W 0.001, Y 100: P 0.001, R 0, M 0.00104… → hepsi 0.00. W 0.0032, Y 80:
P 0.004, R 0.0008, M 0.0041666… → hepsi 0.00.

## melt-kg-passthrough
Kayıp yok, Y 75 sabit, `decimals` 2; tablodaki `melt_kg` (eski, boş) aynen. W 6: P 8.00, R 2.00. W 2.4: P 3.20,
R 0.80.

## decimal-forms
L `04.0`, `decimals` 2. W `007`, Y `062.50`: P 11.20, R 4.20, M 11.67. W `12.50`, Y `62.5`: 20.00, 7.50, 20.83.
W `3`, Y `100.00`: P 3.00, R 0.00, M 3.125 → tam yarı → 3.13.

## exact-names
Sütunlar parca, W, w, " ". `weight_column` w, verim sütunu " ", `decimals` 2; W sütunundaki `abc` ve boş
denetlenmez. Birebir aynı iki satır W 40, Y 80: her biri P 50.00, R 10.00. W 9, Y 90: P 10.00, R 1.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731


def G(tablo, agirlik, verim, ondalik, kayip=None):
    g = {"table": tablo, "weight_column": agirlik, "yield": verim, "decimals": ondalik}
    if kayip is not None:
        g["melt_loss"] = kayip
    return g


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
YENI3 = ["pour_kg", "feeder_gating_kg", "melt_kg"]
YENI2 = ["pour_kg", "feeder_gating_kg"]
WY = ["kod", "W", "Y"]
ORN1 = [["P1", "12.5"], ["P2", "7"], ["P3", "3.3"]]
ORN2 = [["A", "45", "70"], ["B", "0.804", "80"], ["C", "2.5", "100"]]
KAYIP = [["R1", "40", "5", "x"], ["R2", "12", "2.5", ""], ["R3", "8", "0", "x"]]
ADLAR = [["A", "abc", "40", "80"], ["A", "abc", "40", "80"], ["B", "", "9", "90"]]
VEKTORLER = [
    {"id": "constant-yield-with-loss", "case": "typical", "covers": ["constant-yield-with-loss"],
     "oracle": "constant-yield-with-loss",
     "input": G(T(["parca", "w"], ORN1), "w", SAB("62.5"), 2, SAB("4")),
     "expected": SONUC(["parca", "w"] + YENI3, EK(ORN1, [["20.00", "7.50", "20.83"], ["11.20", "4.20", "11.67"],
                                                         ["5.28", "1.98", "5.50"]]))},
    {"id": "column-yield-no-loss", "case": "typical", "covers": ["column-yield-no-loss", "from-exact-pour",
                                                                  "half-up-tie", "zero-allowance"],
     "oracle": "column-yield-no-loss", "input": G(T(WY, ORN2), "W", SUT("Y"), 2),
     "expected": SONUC(WY + YENI2, EK(ORN2, [["64.29", "19.29"], ["1.01", "0.20"], ["2.50", "0.00"]]))},
    {"id": "column-loss", "case": "typical", "covers": ["column-loss", "melt-loss-range"], "oracle": "column-loss",
     "input": G(T(["parca", "w", "L", "not"], KAYIP), "w", SAB("80"), 3, SUT("L")),
     "expected": SONUC(["parca", "w", "L", "not"] + YENI3,
                       EK(KAYIP, [["50.000", "10.000", "52.632"], ["15.000", "3.000", "15.385"],
                                  ["10.000", "2.000", "10.000"]]))},
    # sınırlar: verim
    {"id": "yield-hundred", "case": "boundary", "covers": ["yield-range", "zero-allowance"], "oracle": "yield-range",
     "input": G(T(["w"], [["3.75"], ["10"]]), "w", SAB("100"), 2),
     "expected": SONUC(["w"] + YENI2, [["3.75", "3.75", "0.00"], ["10", "10.00", "0.00"]])},
    {"id": "yield-smallest", "case": "boundary", "covers": ["yield-range"], "oracle": "yield-range",
     "input": G(T(["w"], [["0.3"]]), "w", SAB("0.00000001"), 1),
     "expected": SONUC(["w"] + YENI2, [["0.3", "3000000000.0", "2999999999.7"]])},
    {"id": "yield-zero", "case": "invalid", "covers": ["yield-range"], "oracle": "sozlesme",
     "input": G(T(["w"], [["12.5"]]), "w", SAB("0"), 2)},
    {"id": "yield-negative-zero-cell", "case": "invalid", "covers": ["yield-range"], "oracle": "sozlesme",
     "input": G(T(["w", "Y"], [["12.5", "62.5"], ["7", "-0"]]), "w", SUT("Y"), 2)},
    {"id": "yield-over-hundred-cell", "case": "invalid", "covers": ["yield-range"], "oracle": "sozlesme",
     "input": G(T(["w", "Y"], [["12.5", "62.5"], ["7", "100.01"]]), "w", SUT("Y"), 2)},
    # sınırlar: kayıp
    {"id": "melt-loss-max", "case": "boundary", "covers": ["melt-loss-range", "zero-allowance"],
     "oracle": "melt-loss-range", "input": G(T(["w"], [["0.3"]]), "w", SAB("100"), 2, SAB("99.99999999")),
     "expected": SONUC(["w"] + YENI3, [["0.3", "0.30", "0.00", "3000000000.00"]])},
    {"id": "melt-loss-hundred", "case": "invalid", "covers": ["melt-loss-range"], "oracle": "sozlesme",
     "input": G(T(["w"], [["12.5"]]), "w", SAB("62.5"), 2, SAB("100"))},
    {"id": "melt-loss-negative-cell", "case": "invalid", "covers": ["melt-loss-range"], "oracle": "sozlesme",
     "input": G(T(["w", "L"], [["12.5", "4"], ["7", "-1"]]), "w", SAB("62.5"), 2, SUT("L"))},
    # sınırlar: ağırlık
    {"id": "weight-smallest", "case": "boundary", "covers": ["positive-weight"], "oracle": "positive-weight",
     "input": G(T(["w", "Y"], [["0.00000001", "50"], ["0.00000001", "100"]]), "w", SUT("Y"), 8, SAB("50")),
     "expected": SONUC(["w", "Y"] + YENI3, [["0.00000001", "50", "0.00000002", "0.00000001", "0.00000004"],
                                             ["0.00000001", "100", "0.00000001", "0.00000000", "0.00000002"]])},
    {"id": "weight-zero", "case": "invalid", "covers": ["positive-weight"], "oracle": "sozlesme",
     "input": G(T(["w"], [["12.5"], ["7"], ["0"]]), "w", SAB("62.5"), 2)},
    {"id": "weight-negative-zero", "case": "invalid", "covers": ["positive-weight"], "oracle": "sozlesme",
     "input": G(T(["w"], [["-0"]]), "w", SAB("62.5"), 2)},
    {"id": "weight-comma", "case": "invalid", "covers": ["positive-weight"], "oracle": "sozlesme",
     "input": G(T(["w"], [["12,5"]]), "w", SAB("62.5"), 2)},
    # sınırlar: decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": G(T(["w", "Y"], [["45", "70"], ["1", "40"]]), "w", SUT("Y"), 0, SAB("4")),
     "expected": SONUC(["w", "Y"] + YENI3, [["45", "70", "64", "19", "67"], ["1", "40", "3", "2", "3"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(T(["w", "Y"], [["1", "3"], ["2", "3"]]), "w", SUT("Y"), 8, SAB("4")),
     "expected": SONUC(["w", "Y"] + YENI3, [["1", "3", "33.33333333", "32.33333333", "34.72222222"],
                                             ["2", "3", "66.66666667", "64.66666667", "69.44444444"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(["w"], [["12.5"]]), "w", SAB("62.5"), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(["w"], [["12.5"]]), "w", SAB("62.5"), -1)},
    # sınırlar: büyüklük ve kesir basamağı
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "zero-allowance"],
     "oracle": "integer-digits-max", "input": G(T(["w"], [[N]]), "w", SAB("100"), 0, SAB("0")),
     "expected": SONUC(["w"] + YENI3, [[N, N, "0", N]])},
    {"id": "integer-digits-max-half", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(["w"], [[N + ".5"]]), "w", SAB("100"), 1),
     "expected": SONUC(["w"] + YENI2, [[N + ".5", N + ".5", "0.0"]])},
    {"id": "integer-digits-over-melt", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(["w"], [[N]]), "w", SAB("100"), 0, SAB("1"))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(T(["w"], [[N + ".5"]]), "w", SAB("100"), 0)},
    {"id": "integer-digits-over-pour", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(["w"], [[N]]), "w", SAB("1"), 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": G(T(["w"], [["0.00000003"]]), "w", SAB("0.00000007"), 8, SAB("0.00000001")),
     "expected": SONUC(["w"] + YENI3, [["0.00000003", "42.85714286", "42.85714283", "42.85714286"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(T(["w"], [["0.123456789"]]), "w", SAB("62.5"), 2)},
    # sınırlar: satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(["parca", "w"], []), "w", SAB("62.5"), 2, SAB("4")),
     "expected": SONUC(["parca", "w"] + YENI3, [])},
    {"id": "no-rows-yield-zero", "case": "invalid", "covers": ["no-rows", "yield-range"], "oracle": "sozlesme",
     "input": G(T(["parca", "w"], []), "w", SAB("0"), 2, SAB("4"))},
    {"id": "no-rows-loss-hundred", "case": "invalid", "covers": ["melt-loss-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(["parca", "w"], []), "w", SAB("62.5"), 2, SAB("100"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(["w"], [["0.0005"], ["0.00049999"], ["0.0036"]]), "w", SAB("100"), 3, SAB("20")),
     "expected": SONUC(["w"] + YENI3, [["0.0005", "0.001", "0.000", "0.001"],
                                       ["0.00049999", "0.000", "0.000", "0.001"],
                                       ["0.0036", "0.004", "0.000", "0.005"]])},
    {"id": "from-exact-pour", "case": "edge", "covers": ["from-exact-pour"], "oracle": "from-exact-pour",
     "input": G(T(["w", "Y"], [["1", "3"], ["0.804", "80"]]), "w", SUT("Y"), 2, SAB("50")),
     "expected": SONUC(["w", "Y"] + YENI3, [["1", "3", "33.33", "32.33", "66.67"],
                                             ["0.804", "80", "1.01", "0.20", "2.01"]])},
    {"id": "negative-zero-loss", "case": "edge", "covers": ["negative-zero-loss"], "oracle": "negative-zero-loss",
     "input": G(T(["parca", "w"], ORN1[:2]), "w", SAB("62.5"), 2, SAB("-0")),
     "expected": SONUC(["parca", "w"] + YENI3, EK(ORN1[:2], [["20.00", "7.50", "20.00"],
                                                             ["11.20", "4.20", "11.20"]]))},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["zero-after-rounding"], "oracle": "zero-after-rounding",
     "input": G(T(["w", "Y"], [["0.001", "100"], ["0.0032", "80"]]), "w", SUT("Y"), 2, SAB("4")),
     "expected": SONUC(["w", "Y"] + YENI3, [["0.001", "100", "0.00", "0.00", "0.00"],
                                             ["0.0032", "80", "0.00", "0.00", "0.00"]])},
    {"id": "melt-kg-passthrough", "case": "edge", "covers": ["melt-kg-passthrough"], "oracle": "melt-kg-passthrough",
     "input": G(T(["parca", "agirlik", "melt_kg"], [["M1", "6", "eski"], ["M2", "2.4", ""]]), "agirlik",
                SAB("75"), 2),
     "expected": SONUC(["parca", "agirlik", "melt_kg"] + YENI2,
                       [["M1", "6", "eski", "8.00", "2.00"], ["M2", "2.4", "", "3.20", "0.80"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "half-up-tie"], "oracle": "decimal-forms",
     "input": G(T(["w", "Y"], [["007", "062.50"], ["12.50", "62.5"], ["3", "100.00"]]), "w", SUT("Y"), 2,
                SAB("04.0")),
     "expected": SONUC(["w", "Y"] + YENI3, [["007", "062.50", "11.20", "4.20", "11.67"],
                                             ["12.50", "62.5", "20.00", "7.50", "20.83"],
                                             ["3", "100.00", "3.00", "0.00", "3.13"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "independent-rows"], "oracle": "exact-names",
     "input": G(T(["parca", "W", "w", " "], ADLAR), "w", SUT(" "), 2),
     "expected": SONUC(["parca", "W", "w", " "] + YENI2,
                       EK(ADLAR, [["50.00", "10.00"], ["50.00", "10.00"], ["10.00", "1.00"]]))},
    # önkoşullar ve şema
    {"id": "melt-kg-clash", "case": "invalid", "covers": ["melt-kg-passthrough"], "oracle": "sozlesme",
     "input": G(T(["w", "melt_kg"], [["12.5", "eski"]]), "w", SAB("62.5"), 2, SAB("4"))},
    {"id": "pour-kg-clash", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["w", "pour_kg"], [["12.5", "1"]]), "w", SAB("62.5"), 2)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["w", "Y"], [["45", "70"]]), "w", SUT("w"), 2)},
    {"id": "parameter-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["w", "Y"], [["45", "70"]]), "w", {"column": "Y", "constant": "70"}, 2)},
]
