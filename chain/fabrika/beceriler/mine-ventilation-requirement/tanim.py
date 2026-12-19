from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "mine-ventilation-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the diesel and personnel fresh-air components and the required airflow per mine zone from "
            "diesel power, headcount and given unit airflow rates, exactly, and append them to the shared table.")
GOVDE = (
    "Her satırda (bir çalışma bölgesi) dizel güç ve kişi sayısından, girdi olarak verilen birim debilerle dizel "
    "bileşenini, personel bileşenini ve gereken temiz hava debisini hesaplar; `diesel_airflow`, "
    "`personnel_airflow`, `required_airflow` adıyla tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır "
    "sırası değişmez. Oranlar ve birleştirme kuralı beceriye gömülmez, varsayılan yoktur.\n\n"
    "Girdi: `table`, `diesel_power` (P, kW), `air_per_kw` (qd), `personnel` (N), `air_per_person` (qp) — her biri "
    "`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir anahtar —, `combine` (`\"sum\"` ya da "
    "`\"max\"`, harf duyarlı) ve `decimals` (0–8 tam sayı); başka alan yoktur. Aynı sütun birden çok alana "
    "verilebilir. qd ve qp aynı debi birimindedir; çıkışlar bu birimdedir, dönüşüm yoktur.\n\n"
    "- Aralıklar (satır başına; sabitler satır olmasa da): P ≥ 0, qd ≥ 0, qp ≥ 0; N tam sayı değerli ve ≥ 0 "
    "(`12.0` geçerli, `12.5` geçersiz). Sıfır geçerlidir; iki bileşen 0 ise gereken debi 0 yazılır.\n"
    "- `diesel_airflow` = P × qd; `personnel_airflow` = N × qp; `required_airflow` = kesin bileşenlerin toplamı "
    "(`sum`) ya da büyüğü (`max`), yuvarlanmış bileşenlerden değil. Kesin kesir aritmetiği.\n"
    "- Her değer `decimals` kesir basamağına `half_up` ile bir kez yuvarlanır, tam `decimals` basamakla yazılır "
    "(`decimals` 0 ise nokta yok); `-0` yazılmaz. Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi "
    "geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); boş hücre 0 sayılmaz, "
    "geçersizdir. Adı geçmeyen sütunlar denetlenmez. Sütun adları birebir eşleşir.\n"
    "- Satırsız tablo: yalnız üç ad eklenir; `column` sütunları yine tabloda olmalı, sabitler, `combine` ve "
    "`decimals` yine doğrulanır. Çıkış adları tabloda bulunursa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğinde, bütün hücreler JSON metni, başlıklar boş olmayan ve benzersiz. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
KAYNAK_SEMASI = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "diesel_power", "air_per_kw", "personnel", "air_per_person", "combine", "decimals"],
    "description": "Tablo, dizel güç, kW başına debi, kişi sayısı ve kişi başı debi kaynakları (sütun ya da sabit), "
                   "birleştirme kuralı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "diesel_power": KAYNAK_SEMASI, "air_per_kw": KAYNAK_SEMASI, "personnel": KAYNAK_SEMASI,
        "air_per_person": KAYNAK_SEMASI, "combine": {"enum": ["sum", "max"]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "all-constants", "combine-max", "combine-sum"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "personnel-integer",
            "zero-values"]
UCLAR = ["column-name-exact", "decimal-forms", "duplicate-zones", "exact-sum", "half-up-tie", "max-equal",
         "negative-zero", "same-column", "unreferenced-cells"]
KAPSAM = {
    "combine-sum": "Güç ve kişi sütundan, oranlar sabit; gereken debi iki bileşenin toplamı.",
    "combine-max": "Gereken debi iki bileşenin büyüğü; tam yarı 9.125 → 9.13.",
    "all-constants": "Dört değer de sabit: her satır aynı sonucu alır.",
    "all-columns": "Oranlar da satırdaki sütunlardan; `decimals` 3.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "zero-values": "Güç 0, kişi 0, oranlar 0 geçerli; iki bileşen 0 ise gereken debi 0. -0.00000001 güç ve kişi "
                   "başı debi INVALID_INPUT.",
    "personnel-integer": "`12.0`, `12.00000000`, `0012` kişi 12 sayılır; `12.00000001` ve `12.5` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı güç ve oran geçerli; 9 kesir basamağı hücrede ya da sabitte "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; toplamla ya da yuvarlamayla 33 basamak ve 33 basamaklı "
                          "girdi INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç ad eklenir; `combine`, sabitler (negatif oran, kesirli kişi) ve bilinmeyen "
               "sütun yine INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 9.125 → 9.13, 0.125 → 0.13, 5.0585 → 5.059, 2.5 → 3.",
    "exact-sum": "Toplam kesin bileşenlerden: 9.125 + 0.125 = 9.25 (9.26 değil); 0.5 + 0.5 = 1 (`decimals` 0, 2 "
                 "değil).",
    "max-equal": "İki bileşen eşitse `max` o değeri verir.",
    "negative-zero": "`-0` güç ve kişi, `-0.0` oran 0 sayılır; `-0.00` yazılmaz.",
    "decimal-forms": "`0350`, `350.00`, `012`, `00.1`, `0.060` sayısal değeriyle; hücreler olduğu gibi kalır.",
    "duplicate-zones": "Aynı bölge adı iki satırda: ayrı ayrı hesaplanır, toplanmaz.",
    "unreferenced-cells": "Adı geçmeyen sütunlarda boş ve `abc` hücreler denetlenmez, kopyalanır.",
    "same-column": "Aynı sütun hem güce hem kişiye verilir: geçerli.",
    "column-name-exact": "`kW` ile `kw` farklı sütun; adı geçmeyen `kw` sütunundaki `x` denetlenmez.",
}
ORNEK_GECERLI = "combine-sum"
ORNEK_GECERSIZ = "personnel-fractional"
OGRETI = ("Dizel bileşeni güç × kW başına debi, personel bileşeni kişi × kişi başı debidir; gereken debi bu iki "
          "kesin değerin toplamı ya da büyüğüdür. Oranlar ve kural girdidir, varsayılan yoktur. Her çıkış yalnız "
          "sonda bir kez `half_up` ile yuvarlanır; toplam yuvarlanmış bileşenlerden hesaplanmaz.")
KAYNAK = ("Güce bağlı dizel havalandırma miktarı yaklaşımı: 30 CFR Part 7 Subpart E (MSHA dizel motor onayı) ve 30 "
          "CFR Part 75 hava miktarı hükümleri, kamu malı ABD federal mevzuatı; oranlar gömülmez, telifli tablo ya "
          "da kod kullanılmadı. Beklenen değerler beceri koşusundan önce elle çarpma ve toplamayla bulundu; yalnız "
          "aritmetik denetimi için ayrı bir küçük `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: D = P × qd, Pe = N × qp, gereken = D + Pe (`sum`) ya da max(D, Pe) (`max`), kesin; sonra her biri
`decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) ile bir kez yuvarlanır.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}`; üç sütun sırasıyla en sona eklenir.
- `-0.000` gibi sıfır yazımları da (yalnız `-0` değil) sayısal olarak sıfırdır ve ≥ 0 kuralını sağlar.
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2` olur ve
  girdi geçerli hâle gelir. `"2"` vektörü vardır.

## combine-sum
qd 0.06, qp 0.1 sabit, decimals 2. Z1: 350 × 0.06 = 21 → 21.00; 12 × 0.1 = 1.2 → 1.20; 22.2 → 22.20.
Z2: 0 → 0.00; 25 × 0.1 = 2.5 → 2.50; 2.50. Z3: 125.5 × 0.06 = 7.53 → 7.53; 7 × 0.1 = 0.7 → 0.70; 8.23 → 8.23.

## combine-max
qd 0.05, qp 0.025, decimals 2. A: 182.5 × 0.05 = 9.125 → tam yarı → 9.13; 5 × 0.025 = 0.125 → 0.13;
max = 9.125 → 9.13. B: 40 × 0.05 = 2 → 2.00; 100 × 0.025 = 2.5 → 2.50; max 2.5 → 2.50.

## all-constants
P 200, qd 0.05, N 10, qp 0.1, max, decimals 1: 10 → 10.0; 1 → 1.0; max 10 → 10.0. Satırlar A, B aynı.

## all-columns
Sütunlar zone, kw, qd, n, qp; sum, decimals 3. D1: 300 × 0.06 = 18 → 18.000; 20 × 0.1 = 2 → 2.000; 20 → 20.000.
D2: 75.5 × 0.067 = 5.0585 → tam yarı → 5.059; 4 × 0.0833 = 0.3332 → 0.333; 5.0585 + 0.3332 = 5.3917 → 5.392.

## decimals-range
decimals 0, combine-max verisi: A: 9.125 → 9; 0.125 → 0; 9.125 → 9. B: 2 → 2; 2.5 → 3; 2.5 → 3.
decimals 8, P 1.23456789, qd 0.00000001, N 3, qp 0.12345678, sum: D = 0.0000000123456789 → 0.00000001;
Pe = 0.37037034 → 0.37037034; toplam 0.3703703523456789 → 0.37037035. decimals 9 ve -1 → INVALID_INPUT.

## zero-values
qd 0.06, qp 0.1, sum, decimals 2: Z0 (0, 0) → 0.00, 0.00, 0.00; Z1 (0, 8) → 0.00, 0.80, 0.80;
Z2 (150, 0) → 9.00, 0.00, 9.00. qd `0`, qp `0` sabit, max: (350, 12) → 0.00, 0.00, 0.00.
Güç -0.00000001 (ilk satır geçerli) → INVALID_INPUT; qp sabiti -0.00000001 → INVALID_INPUT.

## personnel-integer
P 0, qp 0.1, qd 0.06, sum, decimals 2: N `12.0`, `12.00000000`, `0012` → 12 × 0.1 = 1.2 → 0.00, 1.20, 1.20.
N `12.00000001` ve `12.5` (ilk satır geçerli) → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı değerler decimals-range (decimals 8) vektöründe geçerli. Güç hücresi `350.000000001` ve qd
sabiti `0.060000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
P = 8·10^31 (32 basamak), qd 1, N = 2·10^31, qp 1, decimals 0, max: D = 8·10^31, Pe = 2·10^31, gereken 8·10^31,
hepsi 32 basamak → geçerli. Aynı girdi `sum`: 10^32 (33 basamak) → INVALID_INPUT.
P = 33333333333333333333333333333333.3, qd 3, N 0, qp 1, decimals 0: D = 99999999999999999999999999999999.9 →
yuvarlamayla 10^32 (33 basamak) → INVALID_INPUT. P = 10^32 (33 basamaklı girdi) → desen dışı → INVALID_INPUT.

## no-rows
combine-sum parametreleri, rows [] → columns + [diesel_airflow, personnel_airflow, required_airflow], rows [].
Satırsız: `combine` `Sum` → INVALID_INPUT; qd sabiti `-0.06` → INVALID_INPUT; N sabiti `2.5` → INVALID_INPUT;
bilinmeyen sütun `kwh` → INVALID_INPUT.

## exact-sum
combine-max verisi `sum` ile: A: 9.13, 0.13, 9.125 + 0.125 = 9.25 → 9.25 (yuvarlanmış toplam 9.26 değil);
B: 2.00, 2.50, 4.5 → 4.50.
decimals 0: P 0.5, qd 1 → 0.5 → 1; N 1, qp 0.5 → 0.5 → 1; toplam 1 → 1 (yuvarlanmış toplam 2 değil).
Ayrıca P 2.5, qd 1, N 0 → 2.5 → 3; 0; 2.5 → 3 (tam yarı, decimals 0).

## max-equal
P 100, qd 0.05 → 5; N 50, qp 0.1 → 5; max 5 → 5.00, 5.00, 5.00.

## negative-zero
qd `-0.0`, qp 0.1, sum, decimals 2: A (P `-0`, N 3) → 0.00, 0.30, 0.30; B (P `-0.000`, N `-0`) → 0.00, 0.00, 0.00.

## decimal-forms
qd `0.060`, qp `00.1`: (`0350`, `012`) ve (`350.00`, `12.0`) → 21.00, 1.20, 22.20; hücreler değişmez.

## duplicate-zones ve unreferenced-cells
Sütunlar zone, kw, people, note: (Z1, 350, 12, ``), (Z1, 350, 12, `abc`), (``, 350, 12, ``) → her biri 21.00, 1.20,
22.20; zone ve note hücreleri olduğu gibi.

## same-column
Sütunlar zone, n; P ve N aynı sütun `n`; qd 0.05, qp 0.1, sum: A (10) → 0.50, 1.00, 1.50; B (0) → 0.00, 0.00, 0.00.

## column-name-exact
Sütunlar zone, kW, kw, people; diesel_power `kW`; `kw` hücresi `x` denetlenmez. (350, 12) → 21.00, 1.20, 22.20.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
CIKIS = ["diesel_airflow", "personnel_airflow", "required_airflow"]


def V(tablo, kural="sum", ondalik=2, p=SUT("kw"), qd=SAB("0.06"), n=SUT("people"), qp=SAB("0.1")):
    return {"table": tablo, "diesel_power": p, "air_per_kw": qd, "personnel": n, "air_per_person": qp,
            "combine": kural, "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + CIKIS, satirlar)}


ZKP = ["zone", "kw", "people"]
Z1 = ["Z1", "350", "12"]
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIFT = lambda satir, **k: V(T(ZKP, [Z1, satir]), **k)  # noqa: E731
ORN2 = [["A", "182.5", "5"], ["B", "40", "100"]]
V2 = lambda kural, ondalik=2: V(T(ZKP, ORN2), kural, ondalik, qd=SAB("0.05"), qp=SAB("0.025"))  # noqa: E731
SEKIZ = "8" + "0" * 31
IKI = "2" + "0" * 31
SIFIR = [["Z0", "0", "0"], ["Z1", "0", "8"], ["Z2", "150", "0"]]
KISI = [["A", "0", "12.0"], ["B", "0", "12.00000000"], ["C", "0", "0012"]]
DUPL = [["Z1", "350", "12", ""], ["Z1", "350", "12", "abc"], ["", "350", "12", ""]]
VEKTORLER = [
    {"id": "combine-sum", "case": "typical", "covers": ["combine-sum"], "oracle": "combine-sum",
     "input": V(T(ZKP, [Z1, ["Z2", "0", "25"], ["Z3", "125.5", "7"]])),
     "expected": SONUC(ZKP, EK([Z1, ["Z2", "0", "25"], ["Z3", "125.5", "7"]],
                               [("21.00", "1.20", "22.20"), ("0.00", "2.50", "2.50"), ("7.53", "0.70", "8.23")]))},
    {"id": "combine-max", "case": "typical", "covers": ["combine-max", "half-up-tie"], "oracle": "combine-max",
     "input": V2("max"),
     "expected": SONUC(ZKP, EK(ORN2, [("9.13", "0.13", "9.13"), ("2.00", "2.50", "2.50")]))},
    {"id": "all-constants", "case": "typical", "covers": ["all-constants"], "oracle": "all-constants",
     "input": V(T(["zone"], [["A"], ["B"]]), "max", 1, SAB("200"), SAB("0.05"), SAB("10"), SAB("0.1")),
     "expected": SONUC(["zone"], [["A", "10.0", "1.0", "10.0"], ["B", "10.0", "1.0", "10.0"]])},
    {"id": "all-columns", "case": "typical", "covers": ["all-columns", "half-up-tie"], "oracle": "all-columns",
     "input": V(T(["zone", "kw", "qd", "n", "qp"], [["D1", "300", "0.06", "20", "0.1"],
                                                    ["D2", "75.5", "0.067", "4", "0.0833"]]),
                "sum", 3, SUT("kw"), SUT("qd"), SUT("n"), SUT("qp")),
     "expected": SONUC(["zone", "kw", "qd", "n", "qp"],
                       [["D1", "300", "0.06", "20", "0.1", "18.000", "2.000", "20.000"],
                        ["D2", "75.5", "0.067", "4", "0.0833", "5.059", "0.333", "5.392"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": V2("max", 0),
     "expected": SONUC(ZKP, EK(ORN2, [("9", "0", "9"), ("2", "3", "3")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range",
     "input": V(T(ZKP, [["A", "1.23456789", "3"]]), "sum", 8, qd=SAB("0.00000001"), qp=SAB("0.12345678")),
     "expected": SONUC(ZKP, [["A", "1.23456789", "3", "0.00000001", "0.37037034", "0.37037035"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": V(T(ZKP, [Z1]), ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": V(T(ZKP, [Z1]), ondalik=-1)},
    {"id": "zero-values", "case": "boundary", "covers": ["zero-values"], "oracle": "zero-values",
     "input": V(T(ZKP, SIFIR)),
     "expected": SONUC(ZKP, EK(SIFIR, [("0.00", "0.00", "0.00"), ("0.00", "0.80", "0.80"),
                                       ("9.00", "0.00", "9.00")]))},
    {"id": "zero-rates", "case": "boundary", "covers": ["zero-values"], "oracle": "zero-values",
     "input": V(T(ZKP, [Z1]), "max", qd=SAB("0"), qp=SAB("0")),
     "expected": SONUC(ZKP, [Z1 + ["0.00", "0.00", "0.00"]])},
    {"id": "power-negative", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": CIFT(["Z9", "-0.00000001", "12"])},
    {"id": "rate-negative", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": V(T(ZKP, [Z1]), qp=SAB("-0.00000001"))},
    {"id": "personnel-integer-forms", "case": "boundary", "covers": ["decimal-forms", "personnel-integer"],
     "oracle": "personnel-integer", "input": V(T(ZKP, KISI)),
     "expected": SONUC(ZKP, EK(KISI, [("0.00", "1.20", "1.20")] * 3))},
    {"id": "personnel-just-above-integer", "case": "invalid", "covers": ["personnel-integer"], "oracle": "sozlesme",
     "input": CIFT(["Z9", "350", "12.00000001"])},
    {"id": "personnel-fractional", "case": "invalid", "covers": ["personnel-integer"], "oracle": "sozlesme",
     "input": CIFT(["Z9", "350", "12.5"])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": CIFT(["Z9", "350.000000001", "12"])},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": V(T(ZKP, [Z1]), qd=SAB("0.060000001"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": V(T(ZKP, [["X", SEKIZ, IKI]]), "max", 0, qd=SAB("1"), qp=SAB("1")),
     "expected": SONUC(ZKP, [["X", SEKIZ, IKI, SEKIZ, IKI, SEKIZ]])},
    {"id": "integer-digits-over-by-sum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": V(T(ZKP, [["X", SEKIZ, IKI]]), "sum", 0, qd=SAB("1"), qp=SAB("1"))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": V(T(ZKP, [["X", "3" * 32 + ".3", "0"]]), "sum", 0, qd=SAB("3"), qp=SAB("1"))},
    {"id": "integer-digits-over-input", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": V(T(ZKP, [["X", "1" + "0" * 32, "0"]]), "sum", 0, qd=SAB("1"), qp=SAB("1"))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": V(T(ZKP, [])), "expected": SONUC(ZKP, [])},
    {"id": "no-rows-bad-combine", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": V(T(ZKP, []), "Sum")},
    {"id": "no-rows-negative-rate", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": V(T(ZKP, []), qd=SAB("-0.06"))},
    {"id": "no-rows-fractional-personnel-constant", "case": "invalid", "covers": ["no-rows", "personnel-integer"],
     "oracle": "sozlesme", "input": V(T(["zone"], []), p=SAB("100"), n=SAB("2.5"))},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": V(T(ZKP, []), p=SUT("kwh"))},
    # uçlar
    {"id": "exact-sum", "case": "edge", "covers": ["exact-sum", "half-up-tie"], "oracle": "exact-sum",
     "input": V2("sum"),
     "expected": SONUC(ZKP, EK(ORN2, [("9.13", "0.13", "9.25"), ("2.00", "2.50", "4.50")]))},
    {"id": "exact-sum-integer", "case": "edge", "covers": ["decimals-range", "exact-sum", "half-up-tie"],
     "oracle": "exact-sum",
     "input": V(T(["zone", "kw", "qd", "n", "qp"], [["H", "0.5", "1", "1", "0.5"], ["J", "2.5", "1", "0", "1"]]),
                "sum", 0, SUT("kw"), SUT("qd"), SUT("n"), SUT("qp")),
     "expected": SONUC(["zone", "kw", "qd", "n", "qp"], [["H", "0.5", "1", "1", "0.5", "1", "1", "1"],
                                                         ["J", "2.5", "1", "0", "1", "3", "0", "3"]])},
    {"id": "max-equal", "case": "edge", "covers": ["max-equal"], "oracle": "max-equal",
     "input": V(T(ZKP, [["E", "100", "50"]]), "max", qd=SAB("0.05")),
     "expected": SONUC(ZKP, [["E", "100", "50", "5.00", "5.00", "5.00"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero", "zero-values"], "oracle": "negative-zero",
     "input": V(T(ZKP, [["A", "-0", "3"], ["B", "-0.000", "-0"]]), qd=SAB("-0.0")),
     "expected": SONUC(ZKP, [["A", "-0", "3", "0.00", "0.30", "0.30"], ["B", "-0.000", "-0", "0.00", "0.00", "0.00"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": V(T(ZKP, [["A", "0350", "012"], ["B", "350.00", "12.0"]]), qd=SAB("0.060"), qp=SAB("00.1")),
     "expected": SONUC(ZKP, [["A", "0350", "012", "21.00", "1.20", "22.20"],
                             ["B", "350.00", "12.0", "21.00", "1.20", "22.20"]])},
    {"id": "duplicate-zones", "case": "edge", "covers": ["duplicate-zones", "unreferenced-cells"],
     "oracle": "duplicate-zones", "input": V(T(ZKP + ["note"], DUPL)),
     "expected": SONUC(ZKP + ["note"], EK(DUPL, [("21.00", "1.20", "22.20")] * 3))},
    {"id": "same-column", "case": "edge", "covers": ["same-column"], "oracle": "same-column",
     "input": V(T(["zone", "n"], [["A", "10"], ["B", "0"]]), p=SUT("n"), qd=SAB("0.05"), n=SUT("n")),
     "expected": SONUC(["zone", "n"], [["A", "10", "0.50", "1.00", "1.50"], ["B", "0", "0.00", "0.00", "0.00"]])},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": V(T(["zone", "kW", "kw", "people"], [["A", "350", "x", "12"]]), p=SUT("kW")),
     "expected": SONUC(["zone", "kW", "kw", "people"], [["A", "350", "x", "12", "21.00", "1.20", "22.20"]])},
    # şema ve hücre kuralları
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": CIFT(["Z9", "", "12"])},
    {"id": "combine-upper", "case": "invalid", "oracle": "sozlesme", "input": V(T(ZKP, [Z1]), "SUM")},
    {"id": "combine-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in V(T(ZKP, [Z1])).items() if k != "combine"}},
    {"id": "constant-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": V(T(ZKP, [Z1]), qd={"constant": 0.06})},
    {"id": "result-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": V(T(ZKP + ["required_airflow"], [Z1 + ["1"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**V(T(ZKP, [Z1])), "unit": "m3/s"}},
]
