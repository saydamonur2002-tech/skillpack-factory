from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "bend-allowance"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the bend allowance of one sheet metal bend per row from thickness, bend angle, inner radius and "
            "K factor, and the flat length from the two straight flange legs, exactly, as two new columns. Use it for "
            "flat pattern sizes.")
GOVDE = (
    "Her satırda sac kalınlığı T, büküm açısı A, iç yarıçap R ve K faktöründen tek bir bükümün büküm payını "
    "(BA) ve iki düz flanş boyuyla açınım boyunu hesaplar; `bend_allowance_mm` ve `flat_length_mm` sütunlarını bu "
    "sırayla tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez; satırlar bağımsızdır.\n\n"
    "Girdi: `table`, `thickness`, `angle`, `inner_radius`, `k_factor`, `flange_1`, `flange_2` (her biri "
    "`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir alan) ve `decimals` (JSON tam sayısı "
    "0–8); başka alan yoktur. Sütun olarak verilen bütün adlar birbirinden farklıdır.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). T > 0 (mm); "
    "0 < A ≤ 180 (derece, sacın döndürüldüğü açı; iç açı değil, dönüştürülmez); R ≥ 0 (mm); 0 ≤ K ≤ 1; L1, L2 ≥ 0 "
    "(mm). Sabitler JSON metnidir ve satır olmasa da denetlenir.\n"
    "- L1 ve L2 büküm teğet çizgisinden serbest kenara düz bacak boyudur; dış ölçü değildir ve dönüştürülmez.\n"
    "- π = 3.14159265358979323846 (sabit ondalık, kesin kesir). BA = A × π / 180 × (R + K × T); açınım = L1 + L2 "
    "+ BA (BA'nın yuvarlanmamış kesin değeriyle). Ara adımlar kesin; iki sonuç bir kez `decimals` basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 "
    "ise nokta yok; `-0` yazılmaz).\n"
    "- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `bend_allowance_mm` ve "
    "`flat_length_mm` tabloda yoktur. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir. Geri esneme ve bükme kesintisi kapsam "
    "dışıdır.")
D = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "thickness", "angle", "inner_radius", "k_factor", "flange_1", "flange_2", "decimals"],
    "description": "Büküm tablosu; kalınlık, açı, iç yarıçap, K faktörü ve iki düz flanş boyu (her biri sütun ya "
                   "da sabit); kesir basamağı.",
    "properties": {
        "table": TABLO, "thickness": D, "angle": D, "inner_radius": D, "k_factor": D, "flange_1": D, "flange_2": D,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "all-constants", "constant-angle-k"]
SINIRLAR = ["angle-range", "decimals-range", "flange-zero", "fraction-digits-max", "integer-digits-max", "k-range",
            "no-rows", "radius-zero", "thickness-positive"]
UCLAR = ["angle-as-given", "decimal-forms", "exact-names", "fixed-pi", "flat-from-exact-ba", "half-up-tie",
         "independent-rows", "negative-zero"]
KAPSAM = {
    "constant-angle-k": "Sözleşme Örnek 1: açı 90 ve K 0.33 sabit, diğerleri sütundan.",
    "all-columns": "Sözleşme Örnek 2: yedi değerin hepsi sütundan; R 0 ile keskin büküm.",
    "all-constants": "Bütün değerler sabit: her satıra aynı sonuç ayrı yazılır.",
    "angle-range": "A 180 ve 0.00000001 geçerli; 0 ve 180.00000001 INVALID_INPUT.",
    "k-range": "K 0, 1 ve -0 geçerli; 1.00000001 ve -0.00000001 INVALID_INPUT.",
    "radius-zero": "R 0 ve -0 geçerli; -0.00000001 INVALID_INPUT.",
    "thickness-positive": "T 0.00000001 geçerli; 0 ve -0 INVALID_INPUT.",
    "flange-zero": "L1 0 ve L2 -0 geçerli (açınım = BA); eksi flanş INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı açınım geçerli; toplamla ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sonuç sütunu eklenir; sabitler yine denetlenir.",
    "flat-from-exact-ba": "Açınım kesin BA'dan: L1 10.0043, BA π/2 → `1.57` ve `11.58`; yazılan BA ile toplam "
                          "`11.57` verirdi.",
    "half-up-tie": "BA 0 iken açınım tam yarıda sıfırdan uzağa: 10.125 → `10.13`, 1.005 → `1.01`.",
    "fixed-pi": "π sabit 20 basamaklı ondalıktır: BA = 10^13·π, 8 basamakta `31415926535897.93238460`.",
    "angle-as-given": "A iç açı değil, verildiği gibi kullanılır: A 45 ve A 135 farklı BA verir (oran 3).",
    "decimal-forms": "`02.0`, `090`, `0.330`, `050.00` gibi yazımlar sayısal değeriyle; hücreler olduğu gibi.",
    "independent-rows": "Birebir aynı satırlar ayrı hesaplanır; adı geçmeyen sütunlar denetlenmez, aynen taşınır.",
    "exact-names": "Ad eşleşmesi birebir: `T` ile `t` ayrı sütunlar; `\" \"` adı geçerli.",
    "negative-zero": "R, K, L1, L2 `-0` → BA ve açınım `0.000` yazılır, `-0.000` değil.",
}
ORNEK_GECERLI = "constant-angle-k"
ORNEK_GECERSIZ = "angle-zero"
OGRETI = ("Büküm payı, tarafsız eksenin büküm bölgesindeki yay uzunluğudur: A derecelik büküm için A·π/180 radyan "
          "çarpı tarafsız eksen yarıçapı R + K·T. Açınım boyu iki düz bacak ile bu yayın toplamıdır ve BA'nın "
          "yuvarlanmamış değeriyle hesaplanır. π sabit 20 basamaklı ondalıktır; bütün hesap kesin kesirle yapılır, "
          "yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Büküm payı ve düz boy kavramları: FAA-H-8083-31, Aviation Maintenance Technician Handbook – Airframe, "
          "sac metal yapı onarımı bölümü (kamu malı); K faktörlü genel biçim BA = A·π/180·(R + K·T). π sözleşmedeki "
          "20 kesir basamaklı sabit. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik "
          "denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: BA = A × π / 180 × (R + K × T), açınım = L1 + L2 + BA (kesin BA ile); π =
3.14159265358979323846. İki sonuç `decimals` basamağına yarımda sıfırdan uzağa bir kez yuvarlanır.
Sonuç biçimi `{"table": {...}}`: girdi sütunları aynen, sonda `bend_allowance_mm`, `flat_length_mm`.

Sözleşmenin sessiz kaldığı noktalar (bunlar için vektör yazılmadı):
- R ve T arasında (ör. R < T) ya da K'nın fiziksel olarak anlamlı aralığı için ek koşul yok; yalnız yazılı
  aralıklar sınandı.
- `-0.0` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor.
- `decimals` `2.0` ve sabitte `"2"` gibi tip hataları: `2.0` RFC 8785 gösteriminde `2` olduğundan vektörde
  ifade edilemiyor. Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.
- Sözleşmede π ile hesaplanan BA'nın tam yarı olabileceği somut bir durum yok; tam yarı yalnız BA = 0 iken
  açınımda sınandı.

## constant-angle-k
Sözleşme Örnek 1: BA = π/2 × 2.66 = 1.33π = 4.1783182292744250071518 → 4.18; açınım 84.1783… → 84.18.

## all-columns
Sözleşme Örnek 2. B2: 0.375π = 1.1780972450961724644225 → 1.178; açınım 41.178097… → 41.178.
B3: (2/3)π × 2.028 = 1.352π = 4.24743326765340045839792 → 4.247; açınım 35.5 + 12.25 + BA = 51.997433… →
51.997.

## all-constants
T 1.5, A 90, R 1.5, K 0.4, L1 30, L2 20, `decimals` 2; tabloda yalnız `parca` (A1, A2).
BA = π/2 × (1.5 + 0.6) = 1.05π = 3.298672286269282900383 → 3.30; açınım 53.29867… → 53.30. İki satırda aynı.

## angle-range
T 2, R 2, K 0.5 → R + K·T = 3; L1 10, L2 10; `decimals` 3.
A 180: BA = 3π = 9.42477796076937971538 → 9.425; açınım 29.42477… → 29.425.
A 0.00000001: BA = 3π × 10^-8 / 180 = 5.2359…×10^-10 → 0.000; açınım 20.00000000052… → 20.000.
A 0 ve 180.00000001 → INVALID_INPUT.

## k-range
T 2, A 90, R 1, L1 10, L2 5, `decimals` 4.
K 0: BA = π/2 = 1.57079632679489661923 → 1.5708; açınım 16.5707963… → 16.5708.
K 1: BA = π/2 × 3 = 4.71238898038468985769 → 4.7124; açınım 19.712388… → 19.7124.
K -0: K 0 ile aynı → 1.5708, 16.5708.
K 1.00000001 ve -0.00000001 → INVALID_INPUT.

## radius-zero
T 2, A 90, K 0.5, L1 20, L2 20, `decimals` 2. R 0 ve R -0: BA = π/2 × 1 = 1.5707963… → 1.57; açınım
41.5707963… → 41.57. R -0.00000001 → INVALID_INPUT.

## thickness-positive
T 0.00000001, A 180, R 0, K 1, L1 1, L2 1, `decimals` 8: BA = π × 10^-8 = 0.0000000314159265… → 0.00000003;
açınım 2.0000000314… → 2.00000003. T 0 ve -0 → INVALID_INPUT.

## flange-zero
Örnek 1 değerleri (T 2, R 2, A 90, K 0.33), L1 0, L2 -0, `decimals` 2: BA 4.1783… → 4.18; açınım = BA → 4.18.
L2 -0.00000001 → INVALID_INPUT.

## decimals-range
`decimals` 0. Örnek 1 satırı: BA 4.178… → 4; açınım 84.178… → 84. T 1, R 1, K 0.5, A 90, L1 0, L2 0:
BA = π/2 × 1.5 = 2.3561944… → 2; açınım 2. R 0, K 0 (BA 0), L1 0.5, L2 0: BA 0, açınım 0.5 → tam yarı → 1.
`decimals` 8, Örnek 1 satırı: BA 4.17831822|927… → 4.17831823; açınım 84.17831823.
`decimals` 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. R 0, K 0 (BA 0), T 1, A 90, `decimals` 0. L1 N, L2 0 → açınım N; L1 N.4, L2 0 → N.4 → N.
BA `0`. Geçersiz: L1 N, L2 1 → 10^32 (33 basamak); L1 N.5, L2 0 → tam yarı → 10^32.

## fraction-digits-max
T 1.12345678, A 179.99999999, R 0.12345678, K 0.87654321, L1 0.00000001, L2 99.99999999, `decimals` 8.
K·T = 0.9847584122374638 (kesin); R + K·T = 1.1082151922374638; BA = 179.99999999/180 × π × 1.1082151922374638 =
3.48156070633639669332… → 3.48156071; açınım 100 + BA = 103.48156070633… → 103.48156071.
T `1.123456789` (9 kesir) → INVALID_INPUT.

## no-rows
columns [parca, T, R, L1, L2], rows [], açı ve K sabit → iki sütun eklenir, rows []. Satırsızken sabit açı `0` →
INVALID_INPUT.

## flat-from-exact-ba
T 1, A 90, R 1, K 0, L1 10.0043, L2 0, `decimals` 2: BA = π/2 = 1.5707963… → 1.57; açınım 10.0043 + 1.5707963…
= 11.5750963… → 11.58. Yazılan BA'dan toplansaydı 10.0043 + 1.57 = 11.5743 → 11.57 olurdu.

## half-up-tie
R 0, K 0 (BA 0), T 1, A 90, `decimals` 2. L1 10.125, L2 0 → 10.125 → tam yarı → 10.13. L1 1.0049, L2 0.0001 →
1.005 → 1.01. BA iki satırda 0.00.

## fixed-pi
T 1, A 180, R 10000000000000 (10^13), K 0, L1 0, L2 0, `decimals` 8: BA = π × 10^13 = 31415926535897.9323846 →
31415926535897.93238460; açınım aynı. Gerçek π ile …93238463 olurdu.

## angle-as-given
T 2, R 2, K 0.5 (R + K·T = 3), L1 25, L2 25, `decimals` 3. A 45: 3π/4 = 2.35619449… → 2.356; açınım 52.356.
A 135: 9π/4 = 7.06858347… → 7.069; açınım 57.06858… → 57.069.

## decimal-forms
T `02.0`, A `090`, R `2`, K `0.330`, L1 `050.00`, L2 `30` → Örnek 1 ile aynı değerler → 4.18, 84.18. Hücreler olduğu
gibi kalır.

## independent-rows
Örnek 1'in B1 satırı iki kez, araya `not` sütunu (`""`, `x`) → her satıra 4.18, 84.18.

## exact-names
columns [T, t, " ", L1, L2]; kalınlık `t` (2), iç yarıçap `" "` (2); `T` 99 kullanılmaz; A 90 ve K 0.33 sabit;
L1 50, L2 30 → 4.18, 84.18 (T 99 kullanılsaydı başka sonuç).

## negative-zero
T 1, A 90, `decimals` 3. R `-0`, K `-0`, L1 `-0`, L2 `-0` → BA 0, açınım 0 → 0.000, 0.000. R `0`, K `0`, L1 `0`,
L2 `0` → aynı.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIKIS = ["bend_allowance_mm", "flat_length_mm"]
N = "9" * 32


def BA(tablo, t, a, r, k, l1, l2, ondalik):
    return {"table": tablo, "thickness": t, "angle": a, "inner_radius": r, "k_factor": k, "flange_1": l1,
            "flange_2": l2, "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + CIKIS, satirlar)}


# Hepsi sütundan: parca, T, A, R, K, L1, L2
S7 = ["parca", "T", "A", "R", "K", "L1", "L2"]


def H(satirlar, ondalik):
    return BA(T(S7, satirlar), SUT("T"), SUT("A"), SUT("R"), SUT("K"), SUT("L1"), SUT("L2"), ondalik)


# Örnek 1 düzeni: parca, T, R, L1, L2; açı 90, K 0.33 sabit
S5 = ["parca", "T", "R", "L1", "L2"]


def O1(satirlar, ondalik=2, aci="90", k="0.33"):
    return BA(T(S5, satirlar), SUT("T"), SAB(aci), SUT("R"), SAB(k), SUT("L1"), SUT("L2"), ondalik)


B1 = ["B1", "2", "2", "50", "30"]
ORNEK2 = [["B2", "3", "45", "0", "0.5", "20", "20"], ["B3", "1.2", "120", "1.5", "0.44", "35.5", "12.25"]]
ACI = [["A1", "2", "180", "2", "0.5", "10", "10"], ["A2", "2", "0.00000001", "2", "0.5", "10", "10"]]
KR = [["K0", "2", "90", "1", "0", "10", "5"], ["K1", "2", "90", "1", "1", "10", "5"],
      ["K2", "2", "90", "1", "-0", "10", "5"]]
R0 = [["R0", "2", "90", "0", "0.5", "20", "20"], ["R1", "2", "90", "-0", "0.5", "20", "20"]]
SIFIR = [["B1", "2", "90", "2", "0.33", "50", "30"], ["C1", "1", "90", "1", "0.5", "0", "0"],
         ["C2", "1", "90", "0", "0", "0.5", "0"]]
BUYUK = [["N1", "1", "90", "0", "0", N, "0"], ["N2", "1", "90", "0", "0", N + ".4", "0"]]
KESIR = [["F1", "1.12345678", "179.99999999", "0.12345678", "0.87654321", "0.00000001", "99.99999999"]]
YARI = [["Y1", "1", "90", "0", "0", "10.125", "0"], ["Y2", "1", "90", "0", "0", "1.0049", "0.0001"]]
ACI2 = [["A45", "2", "45", "2", "0.5", "25", "25"], ["A135", "2", "135", "2", "0.5", "25", "25"]]
EKSI = [["Z1", "1", "90", "-0", "-0", "-0", "-0"], ["Z2", "1", "90", "0", "0", "0", "0"]]
BAG = [["B1", "", "2", "2", "50", "30"], ["B1", "x", "2", "2", "50", "30"]]
VEKTORLER = [
    {"id": "constant-angle-k", "case": "typical", "covers": ["constant-angle-k"], "oracle": "constant-angle-k",
     "input": O1([B1]), "expected": SONUC(S5, [B1 + ["4.18", "84.18"]])},
    {"id": "all-columns", "case": "typical", "covers": ["all-columns", "radius-zero"], "oracle": "all-columns",
     "input": H(ORNEK2, 3), "expected": SONUC(S7, EK(ORNEK2, [("1.178", "41.178"), ("4.247", "51.997")]))},
    {"id": "all-constants", "case": "typical", "covers": ["all-constants"], "oracle": "all-constants",
     "input": BA(T(["parca"], [["A1"], ["A2"]]), SAB("1.5"), SAB("90"), SAB("1.5"), SAB("0.4"), SAB("30"),
                 SAB("20"), 2),
     "expected": SONUC(["parca"], [["A1", "3.30", "53.30"], ["A2", "3.30", "53.30"]])},
    # sınırlar
    {"id": "angle-range", "case": "boundary", "covers": ["angle-range"], "oracle": "angle-range",
     "input": H(ACI, 3), "expected": SONUC(S7, EK(ACI, [("9.425", "29.425"), ("0.000", "20.000")]))},
    {"id": "angle-zero", "case": "invalid", "covers": ["angle-range"], "oracle": "sozlesme",
     "input": H([["B2", "3", "0", "0", "0.5", "20", "20"], ORNEK2[1]], 3)},
    {"id": "angle-over", "case": "invalid", "covers": ["angle-range"], "oracle": "sozlesme",
     "input": H([["A1", "2", "180.00000001", "2", "0.5", "10", "10"]], 3)},
    {"id": "k-range", "case": "boundary", "covers": ["k-range"], "oracle": "k-range",
     "input": H(KR, 4),
     "expected": SONUC(S7, EK(KR, [("1.5708", "16.5708"), ("4.7124", "19.7124"), ("1.5708", "16.5708")]))},
    {"id": "k-over", "case": "invalid", "covers": ["k-range"], "oracle": "sozlesme",
     "input": H([["K1", "2", "90", "1", "1.00000001", "10", "5"]], 4)},
    {"id": "k-negative", "case": "invalid", "covers": ["k-range"], "oracle": "sozlesme",
     "input": H([["K0", "2", "90", "1", "-0.00000001", "10", "5"]], 4)},
    {"id": "radius-zero", "case": "boundary", "covers": ["radius-zero"], "oracle": "radius-zero",
     "input": H(R0, 2), "expected": SONUC(S7, EK(R0, [("1.57", "41.57"), ("1.57", "41.57")]))},
    {"id": "radius-negative", "case": "invalid", "covers": ["radius-zero"], "oracle": "sozlesme",
     "input": H([["R2", "2", "90", "-0.00000001", "0.5", "20", "20"]], 2)},
    {"id": "thickness-min", "case": "boundary", "covers": ["thickness-positive"], "oracle": "thickness-positive",
     "input": H([["T1", "0.00000001", "180", "0", "1", "1", "1"]], 8),
     "expected": SONUC(S7, [["T1", "0.00000001", "180", "0", "1", "1", "1", "0.00000003", "2.00000003"]])},
    {"id": "thickness-zero", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": O1([["B1", "0", "2", "50", "30"]])},
    {"id": "thickness-negative-zero", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": H([["B2", "-0", "45", "0", "0.5", "20", "20"], ORNEK2[1]], 3)},
    {"id": "flange-zero", "case": "boundary", "covers": ["flange-zero"], "oracle": "flange-zero",
     "input": O1([["F0", "2", "2", "0", "-0"]]), "expected": SONUC(S5, [["F0", "2", "2", "0", "-0", "4.18", "4.18"]])},
    {"id": "flange-negative", "case": "invalid", "covers": ["flange-zero"], "oracle": "sozlesme",
     "input": O1([["F0", "2", "2", "0", "-0.00000001"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": H(SIFIR, 0),
     "expected": SONUC(S7, EK(SIFIR, [("4", "84"), ("2", "2"), ("0", "1")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1([B1], 8), "expected": SONUC(S5, [B1 + ["4.17831823", "84.17831823"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1([B1], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1([B1], -1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": H(BUYUK, 0), "expected": SONUC(S7, EK(BUYUK, [("0", N), ("0", N)]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": H([["N3", "1", "90", "0", "0", N, "1"]], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": H([["N4", "1", "90", "0", "0", N + ".5", "0"]], 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": H(KESIR, 8),
     "expected": SONUC(S7, EK(KESIR, [("3.48156071", "103.48156071")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": O1([["B1", "1.123456789", "2", "50", "30"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1([]), "expected": SONUC(S5, [])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["angle-range", "no-rows"], "oracle": "sozlesme",
     "input": O1([], 2, "0")},
    # uçlar
    {"id": "flat-from-exact-ba", "case": "edge", "covers": ["flat-from-exact-ba"], "oracle": "flat-from-exact-ba",
     "input": H([["E1", "1", "90", "1", "0", "10.0043", "0"]], 2),
     "expected": SONUC(S7, [["E1", "1", "90", "1", "0", "10.0043", "0", "1.57", "11.58"]])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": H(YARI, 2), "expected": SONUC(S7, EK(YARI, [("0.00", "10.13"), ("0.00", "1.01")]))},
    {"id": "fixed-pi", "case": "edge", "covers": ["fixed-pi"], "oracle": "fixed-pi",
     "input": H([["PI", "1", "180", "10000000000000", "0", "0", "0"]], 8),
     "expected": SONUC(S7, [["PI", "1", "180", "10000000000000", "0", "0", "0", "31415926535897.93238460",
                             "31415926535897.93238460"]])},
    {"id": "angle-as-given", "case": "edge", "covers": ["angle-as-given"], "oracle": "angle-as-given",
     "input": H(ACI2, 3), "expected": SONUC(S7, EK(ACI2, [("2.356", "52.356"), ("7.069", "57.069")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": H([["D1", "02.0", "090", "2", "0.330", "050.00", "30"]], 2),
     "expected": SONUC(S7, [["D1", "02.0", "090", "2", "0.330", "050.00", "30", "4.18", "84.18"]])},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": BA(T(["parca", "not", "T", "R", "L1", "L2"], BAG), SUT("T"), SAB("90"), SUT("R"), SAB("0.33"),
                 SUT("L1"), SUT("L2"), 2),
     "expected": SONUC(["parca", "not", "T", "R", "L1", "L2"], EK(BAG, [("4.18", "84.18"), ("4.18", "84.18")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": BA(T(["T", "t", " ", "L1", "L2"], [["99", "2", "2", "50", "30"]]), SUT("t"), SAB("90"), SUT(" "),
                 SAB("0.33"), SUT("L1"), SUT("L2"), 2),
     "expected": SONUC(["T", "t", " ", "L1", "L2"], [["99", "2", "2", "50", "30", "4.18", "84.18"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": H(EKSI, 3), "expected": SONUC(S7, EK(EKSI, [("0.000", "0.000"), ("0.000", "0.000")]))},
    # önkoşullar ve şema
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": BA(T(S7, ORNEK2), SUT("T"), SUT("A"), SUT("R"), SUT("K"), SUT("L1"), SUT("L1"), 3)},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": BA(T(["parca", "T", "R", "L1", "L2", "flat_length_mm"], [B1 + ["0"]]), SUT("T"), SAB("90"), SUT("R"),
                 SAB("0.33"), SUT("L1"), SUT("L2"), 2)},
    {"id": "constant-number", "case": "invalid", "oracle": "sozlesme",
     "input": O1([B1]) | {"angle": {"constant": 90}}},
    {"id": "d-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": O1([B1]) | {"k_factor": {"column": "R", "constant": "0.33"}}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1([B1]), "springback": "0"}},
]
