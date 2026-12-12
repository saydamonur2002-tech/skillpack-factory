from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "chvorinov-solidification"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute casting solidification time per row with Chvorinov's rule t = B*(V/A)^n, exactly for integer n "
            "and on a fixed 50-digit decimal path otherwise, and append it rounded half-up as a new column.")
GOVDE = (
    "Her satırda dökümün hacmi V, soğuma yüzeyi alanı A, kalıp sabiti B ve üs n'den Chvorinov kuralıyla katılaşma "
    "süresini hesaplar: t = B·(V/A)^n, ve `output_column` adıyla tablonun sonuna ekler. Girdi sütunları, hücreleri "
    "ve satır sırası değişmez; satırlar bağımsızdır. Modül V/A ayrı sütun olarak yazılmaz.\n\n"
    "Girdi: `table`, `volume_column`, `area_column`, `mold_constant` (`{\"column\": ad}` ya da `{\"constant\": "
    "ondalık metin}`, tam olarak bir alan), isteğe bağlı `exponent` (ondalık metin; yoksa `\"2\"`), "
    "`output_column`, `decimals` (JSON tam sayısı 0–8); başka alan yoktur.\n\n"
    "- Birimler: V u³, A u² (aynı uzunluk birimi u); B z/u^n; t z biriminde. Birim dönüşümü ve denetimi yoktur.\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). V, A, B > 0; "
    "0 < n ≤ 10 ve n sabittir. `exponent`, sabit B ve `decimals` satır olmasa da denetlenir.\n"
    "- n tam sayı değerliyse (`2`, `2.0`, `02`): t = B × (V/A)^n kesin kesir. Değilse bağlayıcı yol: K = "
    "`Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, "
    "DivisionByZero, Overflow])`; m = K.divide(V, A); L = K.ln(m); x = K.multiply(n, L); e = K.exp(x); T50 = "
    "K.multiply(B, e). Kayan nokta, `math` ve kesirli üsle `power` yasaktır.\n"
    "- Sonuç (kesin t ya da T50) bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve "
    "tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yok; sıfıra yuvarlanan `0.00` "
    "geçerli). Yuvarlanmış t ≥ 10^32 ise girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; sütun olarak verilen adlar tabloda vardır ve birbirinden "
    "farklıdır; `output_column` tabloda yoktur. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız `output_column` eklenir.")
P = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "volume_column", "area_column", "mold_constant", "output_column", "decimals"],
    "description": "Döküm tablosu, hacim ve soğuma yüzeyi sütunları, kalıp sabiti (sütun ya da sabit), isteğe bağlı "
                   "üs (varsayılan 2), yeni sütun adı, kesir basamağı.",
    "properties": {
        "table": TABLO, "volume_column": SUTUN_ADI, "area_column": SUTUN_ADI, "mold_constant": P,
        "exponent": {"type": "string", "pattern": ONDALIK}, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["default-exponent", "fractional-exponent", "integer-exponent"]
SINIRLAR = ["decimals-range", "exponent-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "positive-values"]
UCLAR = ["decimal-forms", "exact-names", "exponent-forms", "half-up-tie", "independent-rows", "modulus-below-one",
         "modulus-one", "t50-not-exact", "zero-after-rounding"]
KAPSAM = {
    "default-exponent": "Sözleşme Örnek 1: `exponent` yok → 2, kesin yol; B sütundan.",
    "fractional-exponent": "Sözleşme Örnek 2 ve 3: n 1.5 ve 1.8, 50 basamaklı bağlam yolu; B sabit.",
    "integer-exponent": "n `3`: kesin yol; (1/2)^3 = 0.125 tam yarı → `0.13`.",
    "exponent-range": "n 0.00000001 (bağlam yolu) ve 10 (kesin yol) geçerli; 0 ve 10.00000001 INVALID_INPUT.",
    "positive-values": "V, A, B en küçük pozitif 0.00000001 geçerli; V `0`, A `-0`, B `-2` hücre INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı t (kesin yol) ve 31 basamaklı t (bağlam yolu) geçerli; yuvarlamayla "
                          "10^32, bağlam yolunda 10^33 ve 10^48 INVALID_INPUT.",
    "fraction-digits-max": "V, A, B ve n'de 8 kesir basamağı bağlam yolunda; 9 kesir basamaklı n INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column`; n 0, n 10.5 ve sabit B 0 INVALID_INPUT.",
    "exponent-forms": "`2.0` ve `02` tam sayı değerli n: kesin yol, `exponent` yokken aynı sonuç.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: kesin 0.125 → `0.13`; bağlam yolunda T50 0.125 → `0.13`.",
    "t50-not-exact": "`half_up` T50'ye uygulanır: 1.5 × 9^1.5 kesin 40.5 iken T50 40.4999…98 → `40`; 0.5 × 9^1.5 "
                     "T50 13.5 → `14`.",
    "modulus-one": "m = 1: L 0, e 1, T50 = B.",
    "modulus-below-one": "m < 1 (ln eksi): m 0.25, n 1.5 → 0.125; m 0.001, n 1.5 → 0.0000316….",
    "zero-after-rounding": "Sıfıra yuvarlanan pozitif t `0` ya da `0.00` yazılır, `-0` değil.",
    "decimal-forms": "`01000`, `600.0`, `2.00`, `002000`, `0800` sayısal değeriyle; hücreler olduğu gibi.",
    "independent-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır.",
    "exact-names": "Ad eşleşmesi birebir: `V` ile `v` ayrı sütunlar; `\" \"` adı geçerli; adı geçmeyen `V` "
                   "sütunu denetlenmez.",
}
ORNEK_GECERLI = "default-exponent"
ORNEK_GECERSIZ = "exponent-zero"
OGRETI = ("Chvorinov kuralı katılaşma süresini döküm modülü V/A'nın kuvvetiyle orantılı tutar: t = B·(V/A)^n, "
          "klasik biçimde n = 2. Tam sayı üste hesap kesin kesirdir. Kesirli üste sonuç, sözleşmedeki 50 basamaklı "
          "bağlamda böl, ln, çarp, exp, çarp sırasıyla hesaplanan T50'dir; yarımda sıfırdan uzağa yuvarlama "
          "matematiksel değere değil T50'ye uygulanır.")
KAYNAK = ("Kural: N. Chvorinov, \"Theorie der Erstarrung von Gußstücken\", Die Gießerei, 1940 (yaygın yayımlanmış "
          "bilimsel kural; yalnız formül). Kesin yol beklenenleri beceri koşusundan önce elle hesaplandı ve ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı; bağlam yolu ara değerleri sözleşmedeki adımlarla ayrı bir "
          "`decimal` hesabıyla bulundu ve sözleşme Örnek 2-3 değerleriyle aynı çıktı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Tam sayı değerli n: t = B × (V/A)^n kesin kesir, elle. Kesirli n: sözleşmedeki 50 basamaklı bağlamda m, L, x, e,
T50 adımları (ara değerler aşağıda); sonra T50'nin `decimals` basamağına yarımda sıfırdan uzağa yuvarlanması.
Sonuç biçimi `{"table": {...}}`: girdi sütunları aynen, sonda `output_column`.

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- `exponent` için `-0` ya da `-0.0` yazımı ayrıca anılmıyor (`-0` sıfırdır kuralı genel; vektörde n `0`).
- Durum 2'de 10^32'nin hemen altındaki bir T50'nin `quantize` adımında yuvarlamayla 10^32'ye ulaşması için somut
  değer verilmiyor; sınır yalnız kesin yolda (N.5) ve bağlamda açıkça büyük değerlerle sınandı.
- `decimals` `2.0` ve `exponent` için yinelenen anahtar: JCS `2.0`'ı `2` yazar, sözlük yinelenen anahtar taşımaz;
  vektörle ifade edilemiyor.
- `mold_constant.column` ile `volume_column` çakışması için ayrı örnek yok; genel "birbirinden farklıdır" kuralı
  açık, vektörde `volume_column` = `area_column` sınandı.

## default-exponent
Sözleşme Örnek 1, `decimals` 2. K1: (5/3)² × 2 = 50/9 = 5.5555… → 5.56. K2: 2.5² × 2 = 12.5 → 12.50.
K3: 0.5² × 0.5 = 0.125 → tam yarı → 0.13.

## fractional-exponent
Sözleşme Örnek 2 (n 1.5, B 2, `decimals` 4): K1 T50 4.3033148291193520946436282219804440120365796725464 → 4.3033;
K4 m = 1 → L 0, e 1, T50 2 → 2.0000.
Sözleşme Örnek 3 (n 1.8, B 3.1): T50 19.499217899524386651798140231173404942032913488544 → 19.4992.

## integer-exponent
n `3`, B sütundan, `decimals` 2. V 1, A 2, B 1: 1/8 = 0.125 → tam yarı → 0.13 (kesin yol; bağlam yolu
kullanılmaz). V 3, A 1, B 0.5: 27 × 0.5 = 13.5 → 13.50.

## exponent-range
n 0.00000001, V 1000, A 600, B 2, `decimals` 8: m 1.6666…667; L 0.51082562376599068320551409630366193487811079644579;
x 5.1082562376599068320551409630366193487811079644579E-9; e 1.0000000051082562507070477490668605532994762533674;
T50 2.0000000102165125014140954981337211065989525067348 → 2.00000001.
n 10 (kesin yol), `decimals` 4: V 2, A 1, B 1 → 1024 → 1024.0000; V 3, A 2, B 0.5 → 0.5 × 1.5^10 =
0.5 × 57.6650390625 = 28.83251953125 → 28.8325.
Geçersiz: n `0`, n `10.00000001`, n JSON sayısı `2`, n `1e0`.

## positive-values
n yok (2), B sütundan, `decimals` 8. V, A, B 0.00000001: m 1 → t 0.00000001. V 0.00000001, A 1, B 1:
10^-16 → 0.00000000. Geçersiz: V `0`; A `-0`; B `-2`.

## decimals-range
`decimals` 0, Örnek 1 satırları: 5.5555… → 6; 12.5 → tam yarı → 13; 0.125 → 0.
`decimals` 8, n yok: V 1000, A 600, B 2 → 50/9 = 5.55555555|55… → 5.55555556; V 1, A 3, B 1 → 1/9 → 0.11111111.
`decimals` 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. n `1`, A 1, B 1, `decimals` 0: V N → t N (32 basamak, geçerli). V N.5 → tam yarı → 10^32 →
INVALID_INPUT.
Bağlam yolu, n 1.5, A 1, B 1, `decimals` 0: V 10^20: m 10^20; L 46.051701859880913680359829093687284152022029772575;
x 69.077552789821370520539743640530926228033044658862; e = T50 999999999999999999999999999999.99999999999999999881
→ 1000000000000000000000000000000 (31 basamak, geçerli). V 10^22: T50 = 10^33 + 5 × 10^-16 (34 tam basamak) → INVALID_INPUT. Sözleşme Örnek 5: V 10^16, A 0.00000001, n 2, B 1 → 10^48 → INVALID_INPUT.

## fraction-digits-max
V 1234.56789012, A 567.12345678, B 3.14159265, n 1.87654321, `decimals` 8:
m 2.1768944228292020250934964333886990242153108213392; L 0.77789928444306292800797428918799835260655082634413;
x 1.4597616202854883691560829782303147220750087546960; e 4.3049331972752543577765466709720065691501446055222;
T50 13.524346491300939117271269363907624193393811039146 → 13.52434649. Geçersiz: n `1.123456789`.

## no-rows
Örnek 2'nin satırsızı: columns [parca, V, A, t], rows []. Satırsızken n `0`, n `10.5`, sabit B `0` → INVALID_INPUT.

## exponent-forms
Örnek 1, `exponent` `2.0`: kesin yol, Örnek 1 ile aynı çıktı (5.56, 12.50, 0.13).

## t50-not-exact
n 1.5, V 9, A 1, B sütundan, `decimals` 0: m 9; L 2.1972245773362193827904904738450514092949811156455;
x 3.2958368660043290741857357107675771139424716734682; e 26.999999999999999999999999999999999999999999999999.
B 1.5: T50 = 1.5 × e = 40.4999…9985 (51 basamak) → bağlamda yarımda çifte: 40.499999999999999999999999999999999999999999999998
→ `half_up` 0 basamak → 40 (kesin değer 40.5 olsa da). B 0.5: 13.4999…9995 → yarımda çifte → 13.500000000000000000000000000000000000000000000000
→ 14.

## modulus-one
Örnek 2 K4 ve aşağıdaki `half-up-tie` ilk satırı: m 1 → T50 = B.

## half-up-tie
n 1.5, B sütundan, `decimals` 2. V 600, A 600, B 0.125: m 1 → T50 0.125 → 0.13. V 1, A 4, B 1: m 0.25;
L -1.3862943611198906188344642429163531361510002687205; x -2.0794415416798359282516963643745297042265004030808;
e 0.12500000000000000000000000000000000000000000000000 → T50 0.125 → 0.13.

## modulus-below-one
`half-up-tie` ikinci satırı (m 0.25) ve `zero-after-rounding` (m 0.001).

## zero-after-rounding
n 1.5, V 1, A 1000, B 1, `decimals` 2: m 0.001; L -6.9077552789821370520539743640530926228033044658863;
x -10.361632918473205578080961546079638934204956698829; T50 0.000031622776601683793319988935444327185337195551393267
→ 0.00. Kesin yolda: `decimals-range` 0 basamakta 0.125 → 0.

## decimal-forms
n `02`, B sütundan, `decimals` 2: `01000`, `600.0`, `2.00` → 50/9 → 5.56; `002000`, `0800`, `2` → 12.5 → 12.50.

## exact-names
Sütunlar V, v, A, " "; `volume_column` v, `area_column` A, B sütunu " ", n yok, `decimals` 3. V sütunundaki `abc` ve
boş denetlenmez. Birebir aynı iki satır v 50, A 30, B 1.2: 1.2 × 25/9 = 3.3333… → her biri 3.333. v 8, A 4, B 0.5:
0.5 × 4 = 2 → 2.000.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731


def G(tablo, b, ondalik, n=None, v="V", a="A", cikti="t"):
    g = {"table": tablo, "volume_column": v, "area_column": a, "mold_constant": b, "output_column": cikti,
         "decimals": ondalik}
    if n is not None:
        g["exponent"] = n
    return g


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
VAB = ["V", "A", "B"]
VA = ["V", "A"]
ORN1C = ["parca", "V", "A", "B"]
ORN1 = [["K1", "1000", "600", "2"], ["K2", "2000", "800", "2"], ["K3", "1", "2", "0.5"]]
ORN2C = ["parca", "V", "A"]
ORN2 = [["K1", "1000", "600"], ["K4", "600", "600"]]
ORN3 = [["D1", "1250", "450"]]
ADLAR = [["abc", "50", "30", "1.2"], ["abc", "50", "30", "1.2"], ["", "8", "4", "0.5"]]
VEKTORLER = [
    {"id": "default-exponent", "case": "typical", "covers": ["default-exponent", "half-up-tie"],
     "oracle": "default-exponent", "input": G(T(ORN1C, ORN1), SUT("B"), 2, cikti="t_kat"),
     "expected": SONUC(ORN1C + ["t_kat"], EK(ORN1, ["5.56", "12.50", "0.13"]))},
    {"id": "fractional-exponent", "case": "typical", "covers": ["fractional-exponent", "modulus-one"],
     "oracle": "fractional-exponent", "input": G(T(ORN2C, ORN2), SAB("2"), 4, "1.5"),
     "expected": SONUC(ORN2C + ["t"], EK(ORN2, ["4.3033", "2.0000"]))},
    {"id": "fractional-exponent-mold", "case": "typical", "covers": ["fractional-exponent"],
     "oracle": "fractional-exponent",
     "input": G(T(["no", "hacim", "yuzey"], ORN3), SAB("3.1"), 4, "1.8", "hacim", "yuzey"),
     "expected": SONUC(["no", "hacim", "yuzey", "t"], EK(ORN3, ["19.4992"]))},
    {"id": "integer-exponent", "case": "typical", "covers": ["half-up-tie", "integer-exponent"],
     "oracle": "integer-exponent", "input": G(T(VAB, [["1", "2", "1"], ["3", "1", "0.5"]]), SUT("B"), 2, "3"),
     "expected": SONUC(VAB + ["t"], [["1", "2", "1", "0.13"], ["3", "1", "0.5", "13.50"]])},
    # sınırlar: üs
    {"id": "exponent-smallest", "case": "boundary", "covers": ["exponent-range"], "oracle": "exponent-range",
     "input": G(T(VA, [["1000", "600"]]), SAB("2"), 8, "0.00000001"),
     "expected": SONUC(VA + ["t"], [["1000", "600", "2.00000001"]])},
    {"id": "exponent-ten", "case": "boundary", "covers": ["exponent-range"], "oracle": "exponent-range",
     "input": G(T(VAB, [["2", "1", "1"], ["3", "2", "0.5"]]), SUT("B"), 4, "10"),
     "expected": SONUC(VAB + ["t"], [["2", "1", "1", "1024.0000"], ["3", "2", "0.5", "28.8325"]])},
    {"id": "exponent-zero", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": G(T(VA, [["1000", "600"]]), SAB("2"), 2, "0")},
    {"id": "exponent-over-ten", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": G(T(VA, [["1000", "600"]]), SAB("2"), 2, "10.00000001")},
    {"id": "exponent-json-number", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": G(T(VA, [["1000", "600"]]), SAB("2"), 2, 2)},
    {"id": "exponent-scientific", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": G(T(VA, [["1000", "600"]]), SAB("2"), 2, "1e0")},
    # sınırlar: pozitif değerler
    {"id": "positive-smallest", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-values",
     "input": G(T(VAB, [["0.00000001", "0.00000001", "0.00000001"], ["0.00000001", "1", "1"]]), SUT("B"), 8),
     "expected": SONUC(VAB + ["t"], [["0.00000001", "0.00000001", "0.00000001", "0.00000001"],
                                     ["0.00000001", "1", "1", "0.00000000"]])},
    {"id": "volume-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "600", "2"], ["0", "600", "2"]]), SUT("B"), 2)},
    {"id": "area-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "-0", "2"]]), SUT("B"), 2)},
    {"id": "mold-negative-cell", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "600", "2"], ["2000", "800", "-2"]]), SUT("B"), 2, "1.5")},
    # sınırlar: decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "zero-after-rounding"],
     "oracle": "decimals-range", "input": G(T(ORN1C, ORN1), SUT("B"), 0),
     "expected": SONUC(ORN1C + ["t"], EK(ORN1, ["6", "13", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(T(VAB, [["1000", "600", "2"], ["1", "3", "1"]]), SUT("B"), 8),
     "expected": SONUC(VAB + ["t"], [["1000", "600", "2", "5.55555556"], ["1", "3", "1", "0.11111111"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "600", "2"]]), SUT("B"), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "600", "2"]]), SUT("B"), -1)},
    # sınırlar: büyüklük ve kesir basamağı
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(T(VA, [[N, "1"]]), SAB("1"), 0, "1"), "expected": SONUC(VA + ["t"], [[N, "1", N]])},
    {"id": "integer-digits-max-context", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(VA, [["1" + "0" * 20, "1"]]), SAB("1"), 0, "1.5"),
     "expected": SONUC(VA + ["t"], [["1" + "0" * 20, "1", "1" + "0" * 30]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(T(VA, [[N + ".5", "1"]]), SAB("1"), 0, "1")},
    {"id": "integer-digits-over-context", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(VA, [["1" + "0" * 22, "1"]]), SAB("1"), 0, "1.5")},
    {"id": "integer-digits-over-square", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(VA, [["1" + "0" * 16, "0.00000001"]]), SAB("1"), 2, "2")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": G(T(VA, [["1234.56789012", "567.12345678"]]), SAB("3.14159265"), 8, "1.87654321"),
     "expected": SONUC(VA + ["t"], [["1234.56789012", "567.12345678", "13.52434649"]])},
    {"id": "fraction-digits-over-exponent", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": G(T(VA, [["1000", "600"]]), SAB("2"), 4, "1.123456789")},
    # sınırlar: satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(ORN2C, []), SAB("2"), 4, "1.5"), "expected": SONUC(ORN2C + ["t"], [])},
    {"id": "no-rows-exponent-zero", "case": "invalid", "covers": ["exponent-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(ORN2C, []), SAB("2"), 4, "0")},
    {"id": "no-rows-exponent-over", "case": "invalid", "covers": ["exponent-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(ORN2C, []), SAB("2"), 4, "10.5")},
    {"id": "no-rows-mold-zero", "case": "invalid", "covers": ["no-rows", "positive-values"], "oracle": "sozlesme",
     "input": G(T(ORN2C, []), SAB("0"), 4, "1.5")},
    # uçlar
    {"id": "exponent-forms", "case": "edge", "covers": ["exponent-forms"], "oracle": "exponent-forms",
     "input": G(T(ORN1C, ORN1), SUT("B"), 2, "2.0", cikti="t_kat"),
     "expected": SONUC(ORN1C + ["t_kat"], EK(ORN1, ["5.56", "12.50", "0.13"]))},
    {"id": "t50-not-exact", "case": "edge", "covers": ["t50-not-exact"], "oracle": "t50-not-exact",
     "input": G(T(VAB, [["9", "1", "1.5"], ["9", "1", "0.5"]]), SUT("B"), 0, "1.5"),
     "expected": SONUC(VAB + ["t"], [["9", "1", "1.5", "40"], ["9", "1", "0.5", "14"]])},
    {"id": "context-half-up-tie", "case": "edge", "covers": ["half-up-tie", "modulus-below-one", "modulus-one"],
     "oracle": "half-up-tie", "input": G(T(VAB, [["600", "600", "0.125"], ["1", "4", "1"]]), SUT("B"), 2, "1.5"),
     "expected": SONUC(VAB + ["t"], [["600", "600", "0.125", "0.13"], ["1", "4", "1", "0.13"]])},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["modulus-below-one", "zero-after-rounding"],
     "oracle": "zero-after-rounding", "input": G(T(VA, [["1", "1000"]]), SAB("1"), 2, "1.5"),
     "expected": SONUC(VA + ["t"], [["1", "1000", "0.00"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "exponent-forms"], "oracle": "decimal-forms",
     "input": G(T(VAB, [["01000", "600.0", "2.00"], ["002000", "0800", "2"]]), SUT("B"), 2, "02"),
     "expected": SONUC(VAB + ["t"], [["01000", "600.0", "2.00", "5.56"], ["002000", "0800", "2", "12.50"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "independent-rows"], "oracle": "exact-names",
     "input": G(T(["V", "v", "A", " "], ADLAR), SUT(" "), 3, v="v"),
     "expected": SONUC(["V", "v", "A", " ", "t"], EK(ADLAR, ["3.333", "3.333", "2.000"]))},
    # önkoşullar ve şema
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "600", "2"]]), SUT("B"), 2, cikti="B")},
    {"id": "volume-area-same", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "600", "2"]]), SUT("B"), 2, a="V")},
    {"id": "parameter-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(VAB, [["1000", "600", "2"]]), {"column": "B", "constant": "2"}, 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(VAB, [["1000", "600", "2"]]), SUT("B"), 2), "unit": "min"}},
]
