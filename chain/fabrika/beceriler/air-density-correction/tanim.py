from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "air-density-correction"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute dry air density (kg/m3) per row from temperature (degC) and pressure (hPa) by the ideal gas law, "
            "and optionally the density-normalized wind speed, as new columns of the shared table.")
GOVDE = (
    "Her satırda hava sıcaklığı (°C) ve mutlak basınçtan (hPa) kuru hava yoğunluğunu (kg/m³) hesaplar; "
    "`speed_column` ve `reference_density` verilmişse yoğunluk düzeltmeli hızı da hesaplar ve sabit adlı "
    "`air_density` ile (yalnız hız verilmişse) `speed_normalized` sütunlarını tablonun sonuna ekler. Girdi "
    "sütunları ve hücreleri, satır sayısı ve sırası değişmez. Kaynak: ideal gaz yasası ρ = p / (R·T); R ve "
    "ρ0 için U.S. Standard Atmosphere, 1976 (kamu malı); bu sözleşme R'yi 287.05 J/(kg·K) olarak sabitler. "
    "V_n = V·(ρ/ρ0)^(1/3), ½·ρ0·A·V_n³ = ½·ρ·A·V³ tanımından.\n\n"
    "Girdi: `table`, `temperature_column`, `pressure_column`, `decimals` (0–8 JSON tam sayısı) zorunlu; "
    "`speed_column` ve `reference_density` (ondalık metin) ya ikisi birlikte ya hiçbiri; başka alan yoktur. Kuru "
    "hava varsayılır (nem yok sayılır); birimler sabittir ve dönüştürülmez.\n\n"
    "- Sıcaklık t: T = t + 273.15 > 0 (`-273.15` ve altı geçersiz). Basınç p > 0 (`0`, `-0` geçersiz). Hız V ≥ 0 "
    "(`-0` sıfırdır ve geçerlidir). ρ0 > 0, satır olmasa da doğrulanır. Fiziksel olasılık denetimi yoktur.\n"
    "- ρ = 100·p / (287.05·(t + 273.15)) kesin kesirdir; kesin değerinden bir kez `decimals` basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır.\n"
    "- V_n, kesin ρ'dan (yazılan `air_density` değerinden değil) hesaplanır: matematiksel değerin `decimals` "
    "basamağına `half_up` yuvarlanmışı. Hesap Decimal ile en az 50 anlamlı basamak ve mutlak hata < 1e-40; yazım "
    "önce 30 kesir basamağına `half_even`, sonra `decimals` basamağına `half_up`. Kayan nokta kullanılmaz.\n"
    "- Değerler tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. Yuvarlanmış "
    "sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32) girdi geçersizdir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli); "
    "adı geçen sütunlar tabloda vardır ve birbirinden farklıdır; `air_density` (ve hız verilmişse "
    "`speed_normalized`) tabloda yoktur (harf duyarlı); her satır başlık genişliğindedir; adı geçmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız yeni sütun adları eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "temperature_column", "pressure_column", "decimals"],
    "description": "Tablo, sıcaklık ve basınç sütunları, birlikte isteğe bağlı hız sütunu ile referans yoğunluk, kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "temperature_column": SUTUN_ADI, "pressure_column": SUTUN_ADI, "speed_column": SUTUN_ADI,
        "reference_density": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
    "dependentRequired": {"speed_column": ["reference_density"], "reference_density": ["speed_column"]},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["density-only", "with-speed"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "pressure-positive",
            "reference-density-positive", "speed-nonnegative", "speed-reference-pairing", "temperature-min"]
UCLAR = ["decimal-forms", "grid-cube-root", "half-up-tie", "name-passthrough", "speed-from-exact-density"]
KAPSAM = {
    "with-speed": "Hız sütunu ve ρ0 1.225 ile yoğunluk ve normalleştirilmiş hız; 15, -10, 35, 0 °C.",
    "density-only": "Hız yok: yalnız `air_density`; dört istasyon.",
    "temperature-min": "t `-273.14999999` (T = 0.00000001 K) geçerli; `-273.15` ve `-273.15000000` INVALID_INPUT.",
    "pressure-positive": "p `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "speed-nonnegative": "Hız `-0`, `0`, `-0.0` sıfırdır → `0.00`; `-0.00000001` INVALID_INPUT.",
    "reference-density-positive": "ρ0 `0.00000001` geçerli; `0` INVALID_INPUT (satırsız tabloda da).",
    "speed-reference-pairing": "Hız sütunu ile ρ0 ya ikisi birlikte ya hiçbiri; yalnız biri INVALID_INPUT.",
    "decimals-range": "`decimals` 0 ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "ρ = 10^32 − 0.348… `decimals` 1'de 32 tam basamak, geçerli; `decimals` 0'da yuvarlamayla "
                          "10^32 ve kesin 10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamaklı basınç ve ρ0 "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları; satırsızken yalnız hız sütunu INVALID_INPUT.",
    "half-up-tie": "Yoğunluk tam yarıda sıfırdan uzağa: 1.25 → `1.3`; ızgaradaki V_n 2.5 → `3`, 1.5 → `2`.",
    "grid-cube-root": "ρ/ρ0 tam küp (8, 1, 27, 1/8): küp kök tam, V_n ızgarada.",
    "speed-from-exact-density": "V_n kesin ρ'dan: ρ 0.125 `0` yazılır ama V_n = 8 × 0.5 = `4`.",
    "decimal-forms": "`015.0`, `1013.250`, `08`, `01013.25`, `8.000` sayısal değeriyle; hücreler olduğu gibi kalır.",
    "name-passthrough": "Hız yokken `speed_normalized` sütunu taşınır; `Air_Density` serbest; `\" \"` adlı sıcaklık "
                        "sütunu eşlenir; adı geçmeyen sütunlar denetlenmez.",
}
ORNEK_GECERLI = "with-speed"
ORNEK_GECERSIZ = "temperature-absolute-zero"
OGRETI = ("Kuru hava yoğunluğu ideal gaz yasasıyla ρ = 100·p / (287.05·(t + 273.15)) kesin kesirdir ve bir kez "
          "yuvarlanır. Normalleştirilmiş hız aynı rüzgâr gücünü referans yoğunlukta veren hızdır: V·(ρ/ρ0)^(1/3); "
          "yazılan yoğunluktan değil kesin yoğunluktan hesaplanır. Mutlak sıfır ve altı, sıfır basınç ve sıfır "
          "referans yoğunluk girdiyi geçersiz kılar.")
KAYNAK = ("İdeal gaz yasası ρ = p / (R·T) (genel fizik tanımı); R ≈ 287.053 J/(kg·K) ve ρ0 = 1.225 kg/m³ için U.S. "
          "Standard Atmosphere, 1976 (NOAA/NASA/USAF, kamu malı); sözleşme R'yi 287.05 olarak sabitler. Beklenen "
          "sonuçlar beceri koşusundan önce, beceri kodunu görmeden elle hesaplandı; yalnız aritmetik denetimi için "
          "yoğunluklar `fractions.Fraction`, küp kökler 120 basamaklı `decimal` ile ayrıca hesaplanıp yarım noktalara "
          "uzaklık karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: T = t + 273.15, ρ = 100·p / (287.05·T) kesin kesir, bir kez `half_up` yuvarlanır. V_n =
V·(ρ/ρ0)^(1/3) kesin ρ'dan; değer ya 30 basamaklı ızgarada (ρ/ρ0 tam küp ya da V = 0) ya da hedef yarım
noktalardan en az 1e-9 uzaktadır (sözleşmenin istediği 1e-30'dan çok büyük), bu yüzden yazılan değer
half_up(v*)'dır. Küp kökler aritmetik denetimi için 120 basamaklı Decimal ile doğrulandı.

Notlar:
- Sözleşme açık olduğu için ek varsayım yapılmadı.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` → `2`
  olur ve girdi geçerli hâle gelir. Sözleşmedeki `2.0` geçersizliği bu nedenle vektörle sınanmaz.
- t = -173.15 → T = 100 ve ρ = p / 287.05; tam değerli yoğunluklar bu sıcaklıkla kuruldu.

## with-speed
Sözleşme Örnek 1, ρ0 1.225, decimals 4. 15/1013.25: ρ = 101325 / 82713.4575 = 1.22501226… → 1.2250;
V_n = 8 × 1.00000333… = 8.0000267… → 8.0000. -10/950: ρ = 95000 / 75537.2075 = 1.25765835… → 1.2577; V_n =
10.0880880… → 10.0881. 35/1000: ρ = 100000 / 88454.4575 = 1.13052527… → 1.1305; V_n = 12.1700232… → 12.1700.
0/1000: ρ = 100000 / 78407.7075 = 1.27538482… → 1.2754; V = 0 → 0.0000.

## density-only
decimals 3. A 20/1013.25: 101325 / (287.05 × 293.15 = 84148.7075) = 1.2041183… → 1.204.
B -5/1020: 102000 / (287.05 × 268.15 = 76972.4575) = 1.3251493… → 1.325.
C 30.5/985.4: 98540 / (287.05 × 303.65 = 87162.7325) = 1.1305290… → 1.131.
D 0/1013.25: 101325 / 78407.7075 = 1.2922836… → 1.292.

## temperature-min
t -273.14999999 → T = 0.00000001; p 0.00000001; ρ = 10^-6 / (287.05 × 10^-8) = 100 / 287.05 = 0.34837136… →
decimals 4 → 0.3484. t `-273.15` (T = 0) ve `-273.15000000` (aynı değer) → INVALID_INPUT.

## pressure-positive
t -173.15 (T = 100), decimals 8. p 0.00000001 → ρ = 0.00000001 / 287.05 = 3.48…e-11 → 0.00000000;
p 287.05 → 1.00000000. p `0` ve `-0` → INVALID_INPUT.

## speed-nonnegative
15/1013.25, ρ0 1.225, decimals 2. ρ 1.22501226… → 1.23; V `-0`, `0`, `-0.0` → V_n = 0 → 0.00 (`-0.00` değil).
V `-0.00000001` → INVALID_INPUT.

## reference-density-positive
ρ0 0.00000001, t -173.15, decimals 2. p 0.0775035 → ρ = 0.00027 → 0.00; ρ/ρ0 = 27000, küp kök 30; V 2 → 60 →
60.00. p 287.05 → ρ = 1 → 1.00; ρ/ρ0 = 10^8, küp kök 464.158883361… ; V 1 → 464.16 (yarıdan 0.0039 uzak).
ρ0 `0` → INVALID_INPUT; satırsız tabloda da.

## speed-reference-pairing
Yalnız `speed_column` ya da yalnız `reference_density` → INVALID_INPUT; ikisi birlikte with-speed, hiçbiri
density-only.

## decimals-range
decimals 0: grid-cube-root vektörü. decimals 8: pressure-positive ve fraction-digits-max vektörleri. 9 ve -1 →
INVALID_INPUT.

## integer-digits-max
t -273.14999999 (T = 10^-8). p = 2870499999999999999999999.99999999: ρ = p × 10^12 / 28705 = 10^32 − 10^4 / 28705
= 10^32 − 0.34837… = (32 dokuz).65162… → decimals 1 → (32 dokuz).7 (geçerli). Aynı girdi decimals 0 → 10^32 →
INVALID_INPUT. p = 2870500000000000000000000 → ρ = 10^32 kesin → decimals 1'de de INVALID_INPUT.

## fraction-digits-max
t `-173.15000000`, p `287.05000000`, V `2.00000001`, ρ0 0.125, decimals 8. ρ = 1 → 1.00000000; ρ/ρ0 = 8, küp kök
2; V_n = 4.00000002 (ızgarada) → 4.00000002. p `1013.250000001` (9 kesir) ve ρ0 `1.225000001` (9 kesir) →
INVALID_INPUT.

## no-rows
Sözleşme Örnek 4: columns [zaman, t, p, v] + air_density, speed_normalized; rows []. Satırsız, ρ0 `0` ya da yalnız
`speed_column` → INVALID_INPUT.

## half-up-tie
Sözleşme Örnek 2, ρ0 0.125, decimals 1. ρ = 1 → 1.0; ρ/ρ0 = 8 → V_n = 5 × 2 = 10 → 10.0. ρ = 358.8125 / 287.05 =
1.25 (tam yarı) → 1.3; ρ/ρ0 = 10; V_n = 4 × 10^(1/3) = 8.6177387… → 8.6.

## grid-cube-root
ρ0 0.125, t -173.15, decimals 0. p 287.05 → ρ 1 → 1; ρ/ρ0 = 8 → küp kök 2; V 5 → 10 → 10.
p 35.88125 → ρ 0.125 → 0; ρ/ρ0 = 1; V 2.5 → 2.5 (tam yarı) → 3.
p 968.79375 → ρ 3.375 → 3; ρ/ρ0 = 27 → 3; V 0.5 → 1.5 (tam yarı) → 2.
p 4.48515625 → ρ 0.015625 → 0; ρ/ρ0 = 0.125 → 0.5; V 3 → 1.5 → 2.

## speed-from-exact-density
ρ0 1, t -173.15, decimals 0. p 35.88125 → ρ 0.125 → yazılan 0; küp kök 0.5; V 8 → V_n 4 → 4 (yazılan 0'dan
hesaplansa 0 olurdu). p 382.06355 → ρ 1.331 → yazılan 1; küp kök 1.1; V 10 → 11 → 11 (yazılan 1'den 10
olurdu).

## decimal-forms
Örnek 1'in ilk satırı eşdeğer yazımlarla, ρ0 1.225, decimals 4: (015.0, 1013.250, 08) ve (15, 01013.25, 8.000)
→ 1.2250, 8.0000. Hücreler olduğu gibi kalır.

## name-passthrough
Sözleşme Örnek 3: hız yok, decimals 3; `speed_normalized` sütunu (boş hücre) denetlenmez ve taşınır; ρ 1.22501…
→ 1.225. İkinci vektör: sıcaklık sütunu adı `" "`, tabloda `Air_Density` ve `speed_normalized` (hız yok), decimals
2; 20/1000: ρ = 100000 / 84148.7075 = 1.18837… → 1.19.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, sicaklik, basinc, ondalik, hiz=None, ref=None):
    girdi = {"table": tablo, "temperature_column": sicaklik, "pressure_column": basinc, "decimals": ondalik}
    if hiz is not None:
        girdi["speed_column"] = hiz
    if ref is not None:
        girdi["reference_density"] = ref
    return girdi


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731
TP = ["t", "p"]
TPV = ["t", "p", "v"]
TPA = ["t", "p", "air_density"]
TPVAS = ["t", "p", "v", "air_density", "speed_normalized"]
DUZ = lambda tablo, ondalik: B(tablo, "t", "p", ondalik)  # noqa: E731
HIZ = lambda tablo, ondalik, ref: B(tablo, "t", "p", ondalik, "v", ref)  # noqa: E731

EX1 = [["00:00", "15", "1013.25", "8"], ["00:10", "-10", "950", "10"], ["00:20", "35", "1000", "12.5"],
       ["00:30", "0", "1000", "0"]]
EX1C = ["zaman", "t", "p", "v"]
EX2 = [["-173.15", "287.05", "5"], ["-173.15", "358.8125", "4"]]
IST = [["A", "20", "1013.25"], ["B", "-5", "1020"], ["C", "30.5", "985.4"], ["D", "0", "1013.25"]]
IZGARA = [["-173.15", "287.05", "5"], ["-173.15", "35.88125", "2.5"], ["-173.15", "968.79375", "0.5"],
          ["-173.15", "4.48515625", "3"]]
KESIN = [["-173.15", "35.88125", "8"], ["-173.15", "382.06355", "10"]]
SIFIR = [["15", "1013.25", "-0"], ["15", "1013.25", "0"], ["15", "1013.25", "-0.0"]]
FORM = [["015.0", "1013.250", "08"], ["15", "01013.25", "8.000"]]
PBUYUK = "2870499999999999999999999.99999999"
PTAM = "2870500000000000000000000"
N = "9" * 32
VEKTORLER = [
    {"id": "with-speed", "case": "typical", "covers": ["with-speed"], "oracle": "with-speed",
     "input": B(T(EX1C, EX1), "t", "p", 4, "v", "1.225"),
     "expected": SONUC(EX1C + ["air_density", "speed_normalized"],
                       EK(EX1, ["1.2250", "1.2577", "1.1305", "1.2754"], ["8.0000", "10.0881", "12.1700", "0.0000"]))},
    {"id": "density-only", "case": "typical", "covers": ["density-only"], "oracle": "density-only",
     "input": B(T(["istasyon", "t", "p"], IST), "t", "p", 3),
     "expected": SONUC(["istasyon", "t", "p", "air_density"], EK(IST, ["1.204", "1.325", "1.131", "1.292"]))},
    # sınırlar
    {"id": "temperature-near-absolute-zero", "case": "boundary", "covers": ["temperature-min"],
     "oracle": "temperature-min", "input": DUZ(T(TP, [["-273.14999999", "0.00000001"]]), 4),
     "expected": SONUC(TPA, [["-273.14999999", "0.00000001", "0.3484"]])},
    {"id": "temperature-absolute-zero", "case": "invalid", "covers": ["temperature-min"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15", "1013.25"], ["-273.15", "1013.25"]]), 4)},
    {"id": "temperature-absolute-zero-form", "case": "invalid", "covers": ["temperature-min"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["-273.15000000", "1013.25"]]), 4)},
    {"id": "pressure-tiny", "case": "boundary", "covers": ["decimals-range", "pressure-positive"],
     "oracle": "pressure-positive", "input": DUZ(T(TP, [["-173.15", "0.00000001"], ["-173.15", "287.05"]]), 8),
     "expected": SONUC(TPA, [["-173.15", "0.00000001", "0.00000000"], ["-173.15", "287.05", "1.00000000"]])},
    {"id": "pressure-zero", "case": "invalid", "covers": ["pressure-positive"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15", "0"]]), 4)},
    {"id": "pressure-negative-zero", "case": "invalid", "covers": ["pressure-positive"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15", "-0"]]), 4)},
    {"id": "speed-negative-zero", "case": "boundary", "covers": ["speed-nonnegative"], "oracle": "speed-nonnegative",
     "input": HIZ(T(TPV, SIFIR), 2, "1.225"),
     "expected": SONUC(TPVAS, EK(SIFIR, ["1.23", "1.23", "1.23"], ["0.00", "0.00", "0.00"]))},
    {"id": "speed-negative", "case": "invalid", "covers": ["speed-nonnegative"], "oracle": "sozlesme",
     "input": HIZ(T(TPV, [["15", "1013.25", "-0.00000001"]]), 2, "1.225")},
    {"id": "reference-density-tiny", "case": "boundary", "covers": ["reference-density-positive"],
     "oracle": "reference-density-positive",
     "input": HIZ(T(TPV, [["-173.15", "0.0775035", "2"], ["-173.15", "287.05", "1"]]), 2, "0.00000001"),
     "expected": SONUC(TPVAS, [["-173.15", "0.0775035", "2", "0.00", "60.00"],
                               ["-173.15", "287.05", "1", "1.00", "464.16"]])},
    {"id": "reference-density-zero", "case": "invalid", "covers": ["reference-density-positive"],
     "oracle": "sozlesme", "input": HIZ(T(TPV, [["15", "1013.25", "8"]]), 2, "0")},
    {"id": "speed-column-alone", "case": "invalid", "covers": ["speed-reference-pairing"], "oracle": "sozlesme",
     "input": B(T(TPV, [["15", "1013.25", "8"]]), "t", "p", 2, "v")},
    {"id": "reference-density-alone", "case": "invalid", "covers": ["speed-reference-pairing"], "oracle": "sozlesme",
     "input": B(T(TPV, [["15", "1013.25", "8"]]), "t", "p", 2, None, "1.225")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15", "1013.25"]]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15", "1013.25"]]), -1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "temperature-min"],
     "oracle": "integer-digits-max", "input": DUZ(T(TP, [["-273.14999999", PBUYUK]]), 1),
     "expected": SONUC(TPA, [["-273.14999999", PBUYUK, N + ".7"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": DUZ(T(TP, [["-273.14999999", PBUYUK]]), 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["-273.14999999", PTAM]]), 1)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": HIZ(T(TPV, [["-173.15000000", "287.05000000", "2.00000001"]]), 8, "0.125"),
     "expected": SONUC(TPVAS, [["-173.15000000", "287.05000000", "2.00000001", "1.00000000", "4.00000002"]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15", "1013.250000001"]]), 4)},
    {"id": "fraction-digits-over-reference", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": HIZ(T(TPV, [["15", "1013.25", "8"]]), 4, "1.225000001")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(EX1C, []), "t", "p", 4, "v", "1.225"),
     "expected": SONUC(EX1C + ["air_density", "speed_normalized"], [])},
    {"id": "no-rows-density-only", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": DUZ(T(TP, []), 2), "expected": SONUC(TPA, [])},
    {"id": "no-rows-zero-reference", "case": "invalid", "covers": ["no-rows", "reference-density-positive"],
     "oracle": "sozlesme", "input": HIZ(T(TPV, []), 4, "0")},
    {"id": "no-rows-speed-column-alone", "case": "invalid", "covers": ["no-rows", "speed-reference-pairing"],
     "oracle": "sozlesme", "input": B(T(TPV, []), "t", "p", 4, "v")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["grid-cube-root", "half-up-tie"], "oracle": "half-up-tie",
     "input": HIZ(T(TPV, EX2), 1, "0.125"),
     "expected": SONUC(TPVAS, EK(EX2, ["1.0", "1.3"], ["10.0", "8.6"]))},
    {"id": "grid-cube-root", "case": "edge", "covers": ["decimals-range", "grid-cube-root", "half-up-tie"],
     "oracle": "grid-cube-root", "input": HIZ(T(TPV, IZGARA), 0, "0.125"),
     "expected": SONUC(TPVAS, EK(IZGARA, ["1", "0", "3", "0"], ["10", "3", "2", "2"]))},
    {"id": "speed-from-exact-density", "case": "edge", "covers": ["speed-from-exact-density"],
     "oracle": "speed-from-exact-density", "input": HIZ(T(TPV, KESIN), 0, "1"),
     "expected": SONUC(TPVAS, EK(KESIN, ["0", "1"], ["4", "11"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": HIZ(T(TPV, FORM), 4, "1.225"),
     "expected": SONUC(TPVAS, EK(FORM, ["1.2250", "1.2250"], ["8.0000", "8.0000"]))},
    {"id": "speed-normalized-passthrough", "case": "edge", "covers": ["name-passthrough"], "oracle": "name-passthrough",
     "input": DUZ(T(["t", "p", "speed_normalized"], [["15", "1013.25", ""]]), 3),
     "expected": SONUC(["t", "p", "speed_normalized", "air_density"], [["15", "1013.25", "", "1.225"]])},
    {"id": "space-name-passthrough", "case": "edge", "covers": ["name-passthrough"], "oracle": "name-passthrough",
     "input": B(T(["Air_Density", " ", "p", "speed_normalized"], [["x", "20", "1000", "abc"]]), " ", "p", 2),
     "expected": SONUC(["Air_Density", " ", "p", "speed_normalized", "air_density"],
                       [["x", "20", "1000", "abc", "1.19"]])},
    # önkoşullar ve şema
    {"id": "temperature-cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15,0", "1013.25"]]), 4)},
    {"id": "temperature-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": DUZ(T(TP, [["15", "1013.25"], ["", "1013.25"]]), 4)},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(TP, [["15", "1013.25"]]), "t", "t", 4)},
    {"id": "air-density-exists", "case": "invalid", "oracle": "sozlesme",
     "input": DUZ(T(["t", "p", "air_density"], [["15", "1013.25", ""]]), 4)},
    {"id": "speed-normalized-exists-with-speed", "case": "invalid", "oracle": "sozlesme",
     "input": HIZ(T(["t", "p", "v", "speed_normalized"], [["15", "1013.25", "8", ""]]), 4, "1.225")},
    {"id": "reference-density-number", "case": "invalid", "oracle": "sozlesme",
     "input": {**HIZ(T(TPV, [["15", "1013.25", "8"]]), 4, "1.225"), "reference_density": 1.225}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**DUZ(T(TP, [["15", "1013.25"]]), 4), "humidity_column": "rh"}},
]
