from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "dye-recipe-owf"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute grams to weigh per dye recipe line from fabric weight, liquor ratio and a dose in percent owf "
            "or g/L, exactly, and append the result rounded half-up as a new column of the shared table.")
GOVDE = (
    "Her reçete satırında kumaş ağırlığı (W, kg), flotte oranı (1 : L yazımındaki L) ve dozdan (% owf ya da g/L) "
    "tartılacak boyar madde ya da kimyasal miktarını gram olarak hesaplar ve `output_column` adıyla tek yeni sütun "
    "olarak en sona ekler. Kaynak: owf ve flotte oranı tanımları (EPA/625/R-96/004, 1996).\n\n"
    "Girdi: `table`, `fabric_kg`, `liquor_ratio`, `dose_column`, `unit_column`, `output_column`, `decimals`; hepsi "
    "zorunlu, başka alan yok. `fabric_kg` ve `liquor_ratio` ya `{\"column\": ad}` ya `{\"constant\": ondalık metin}` "
    "(tam olarak bir alan). Sütun olarak verilen bütün adlar birbirinden farklıdır.\n\n"
    "- Bir satır = bir partide bir reçete kalemi. W kilogram; L kg mal başına litre banyo (1 kg su = 1 L); sonuç "
    "gram.\n"
    "- Birim hücresi tam olarak `%` ya da `g/L` (birebir, harf duyarlı; `g/l`, `G/L`, `owf`, `% `, boş geçersiz).\n"
    "- Değer kuralları (her satırda): W > 0; L > 0 (yalnız `%` kalemleri olsa da); doz ≥ 0 (`0`, `-0` geçerli); "
    "birim `%` ise doz ≤ 100; `g/L` dozunun desen dışında üst sınırı yok.\n"
    "- Hesap (kesin kesir, ara yuvarlama yok): `%`: gram = W × doz × 10; `g/L`: gram = doz × W × L.\n"
    "- Yazım: `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `3.125` → `3.13`), her zaman tam "
    "`decimals` basamakla (`decimals` 0 ise nokta yok); sıfır `0` / `0.00`, `-0` yazılmaz.\n"
    "- `decimals` JSON tam sayısı, 0–8 (`2.0`, `\"2\"`, `true`, `9`, `-1` geçersiz); `decimals` ve sabitler satır "
    "olmasa da doğrulanır.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `output_column`. Satır sayısı ve sırası değişmez; "
    "satırlar bağımsızdır, birleştirme ya da toplama yok. `output_column` girdi tablosunda varsa girdi geçersizdir. "
    "Satırsız tablo: yalnız `output_column` adı eklenir.\n"
    "- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32 dahil) girdi geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; boş, boşluklu, `+2`, `.5`, `2.`, `2,5`, `1e2`, "
    "`2.5%` geçersiz. Sabit değer JSON metnidir.\n\n"
    "Önkoşullar: ortak tablo (en az bir sütun, boş olmayan benzersiz adlar, her satır başlık genişliğinde); ad "
    "eşleşmesi birebir ve harf duyarlı (`output_column` dahil); adı geçen sütunlar tabloda vardır; adı geçmeyen "
    "sütunlar denetlenmez ve aynen taşınır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
PARAM = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "fabric_kg", "liquor_ratio", "dose_column", "unit_column", "output_column", "decimals"],
    "description": ("Reçete tablosu; kumaş ağırlığı (kg) ve flotte oranı (L) sütundan ya da sabitten; doz ve birim "
                    "(`%` ya da `g/L`) sütunları; gram sonuç sütununun adı ve kesir basamağı (half_up)."),
    "properties": {
        "table": TABLO, "fabric_kg": PARAM, "liquor_ratio": PARAM, "dose_column": SUTUN_ADI,
        "unit_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-weight-ratio", "constant-weight-ratio", "mixed-sources"]
SINIRLAR = ["decimals-range", "dose-zero", "fraction-digits-max", "integer-digits-max", "no-rows",
            "percent-dose-max", "positive-weight-ratio"]
UCLAR = ["decimal-forms", "duplicate-items", "gl-no-upper-bound", "half-up-tie", "unchecked-columns",
         "whitespace-name", "zero-result"]
KAPSAM = {
    "constant-weight-ratio": "Tek parti 120 kg, 1:8; iki `%` boyar madde ve iki `g/L` kimyasal.",
    "column-weight-ratio": "Laboratuvar partileri: ağırlık ve flotte satırdan; `%` ve `g/L` karışık.",
    "mixed-sources": "Ağırlık sütundan, flotte sabit 6.5; iki parti.",
    "percent-dose-max": "`%` dozu `100` ve `99.99999999` geçerli; `100.00000001` ve `100.5` INVALID_INPUT.",
    "dose-zero": "Doz `0` ve `-0` (`%` ve `g/L`) geçerli, sonuç `0.00`; `-0.00000001` INVALID_INPUT.",
    "positive-weight-ratio": "W ve L `0.00000001` geçerli; W `0`, `-0`, L `0` (sabit ya da yalnız `%` kalemli "
                             "satırda) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve `\"2\"` INVALID_INPUT (satırsız tabloda da).",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değerler kesin hesaplanır; 9 kesir basamaklı doz INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; sabitler ve `decimals` yine doğrulanır.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 3.125 → 3.13, 2765.75 → 2765.8, 0.5 → 1, 1.5 → 2.",
    "gl-no-upper-bound": "`g/L` dozu 150 ve 100.5 (100'ü aşan) geçerli.",
    "zero-result": "Sıfıra yuvarlanan sonuç `0.00` / `0` / `0.00000000` yazılır, `-0` değil.",
    "decimal-forms": "`0120`, `8.0`, `2.50`, `08`, `002.5` sayısal değeriyle hesaplanır; hücreler olduğu gibi kalır.",
    "duplicate-items": "Aynı kalem aynı partide iki kez: her satır ayrı hesaplanır, toplanmaz.",
    "unchecked-columns": "Kalem ve not sütunlarındaki boş ve metin hücreler denetlenmez, aynen taşınır.",
    "whitespace-name": "Yalnız boşluk adları: `output_column` `\" \"`, doz sütunu `\"  \"`.",
}
ORNEK_GECERLI = "constant-weight-ratio"
ORNEK_GECERSIZ = "unit-lowercase"
OGRETI = ("% owf dozu kumaş ağırlığının yüzdesidir: gram = kg × 1000 × doz / 100. g/L dozu banyo hacmine göredir: "
          "banyo = kg × L litre, gram = doz × banyo. Hesap kesin kesirle yapılır ve yalnız sonda bir kez yarımda "
          "sıfırdan uzağa yuvarlanır. Birim hücresi yalnız `%` ya da `g/L` olabilir; kurala uymayan tek satır bütün "
          "girdiyi geçersiz kılar.")
KAYNAK = ("owf (on weight of fabric) ve flotte oranı (liquor ratio, banyo : mal) tanımları: ABD EPA, \"Best "
          "Management Practices for Pollution Prevention in the Textile Industry\", EPA/625/R-96/004 (1996), kamu "
          "malı. Beklenen değerler beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile ayrı bir kesin çarpım ve yarım karşılaştırması yapıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: `%` için gram = W × doz × 10, `g/L` için gram = doz × W × L, kesin; sonra `decimals` basamakta,
atılan kısım yarıyla karşılaştırılarak `half_up` (tam yarıda sıfırdan uzağa) yuvarlandı.
N = 99999999999999999999999999999999 (32 dokuz).

Sözleşmenin sessiz kaldığı noktalar (bunlar için vektör yazılmadı):
- `output_column` boş metin (`""`) olursa: sözleşme ortak tablonun sütun adlarının boş olmadığını söyler, ama
  `output_column` alanı için açık bir kural vermez.
- `decimals` `2.0` ve yinelenen JSON anahtarı JCS vektör dosyasında ifade edilemez (2.0 → 2).

## constant-weight-ratio
Sözleşme Örnek 1: W 120, L 8, decimals 2. Sarı 120 × 2.5 × 10 = 3000 → 3000.00; Kırmızı 120 × 0.035 × 10 = 42 →
42.00; V = 960 L; Tuz 60 × 960 = 57600 → 57600.00; Soda 20 × 960 = 19200 → 19200.00.

## column-weight-ratio
Sözleşme Örnek 2. L1 `%`: 0.25 × 1.25 × 10 = 3.125 → 3.13 (tam yarı); L1 `g/L`: 2.5 × 0.25 × 10 = 6.25 → 6.25;
L2 `%`: 0.333 × 0.0125 × 10 = 0.041625 → 0.04.

## mixed-sources
L sabit 6.5, decimals 1. P1 W 85.4: `%` 1.8 → 85.4 × 1.8 × 10 = 1537.2; `g/L` 40 → 40 × 85.4 × 6.5 = 22204 →
22204.0. P2 W 212.75: `%` 0.75 → 1595.625 → 1595.6 (atılan 0.025 < 0.05); `g/L` 2 → 2 × 212.75 × 6.5 = 2765.75 →
2765.8 (tam yarı).

## percent-dose-max
W 2, L 10, decimals 2. `%` 100 → 2 × 100 × 10 = 2000 → 2000.00; `%` 99.99999999 → 1999.9999998 → 2000.00.
`%` 100.00000001 ve 100.5 → INVALID_INPUT.

## gl-no-upper-bound
W 2, L 10 (V 20 L), decimals 2. `g/L` 150 → 3000.00; `g/L` 100.5 → 2010.00.

## dose-zero
W 2, L 10, decimals 2. `%` 0, `%` -0, `g/L` 0, `g/L` -0 → 0 → 0.00; `%` 0.00000001 → 0.0000002 → 0.00.
`%` -0.00000001 → INVALID_INPUT.

## positive-weight-ratio
W 0.00000001, L 0.00000001 (sabit), decimals 8. `%` 100 → 10^-8 × 100 × 10 = 0.00001 → 0.00001000.
`g/L` 1 → 1 × 10^-16 → 0.00000000. W hücresi 0 ya da -0, L sabiti 0, yalnız `%` kalemli tabloda L hücresi 0 →
INVALID_INPUT.

## decimals-range
W 1, L 3, decimals 0: `%` 0.05 → 0.5 → 1 (tam yarı); `%` 0.15 → 1.5 → 2; `g/L` 0.5 → 1.5 → 2; `g/L` 0.1 → 0.3 → 0.
W 0.3, L 3, decimals 8: `%` 0.001 → 0.003 → 0.00300000; `g/L` 0.00000007 → 0.000000063 → 0.00000006;
`%` 1.23456789 → 3.70370367 → 3.70370367. decimals 9 ve "2" → INVALID_INPUT.

## integer-digits-max
L 1, decimals 0, W sütundan. W 9999999999999999999999999999999 (31 dokuz), `%` 1 → × 10 =
99999999999999999999999999999990 (32 basamak). W N.4, `g/L` 1 → N.4 → N. Geçerli.
W 10^31 (32 basamak), `%` 10 → 10^33 → INVALID_INPUT. W N.5, `g/L` 1 → N.5 → yuvarlamayla 10^32 → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı değerler positive-weight-ratio ve decimals-range bölümlerinde. Doz 2.500000001 → INVALID_INPUT.

## no-rows
Satırsız tablo, sabit W ve L: columns + [miktar_g], rows []. Satırsızken L sabiti 0 ya da decimals 9 →
INVALID_INPUT.

## decimal-forms
W ve L sütundan, decimals 2. 0120 × 2.50 × 10 = 3000 → 3000.00; 120.000 × 002.5 × 10 = 3000 → 3000.00 (L 8.0 ve 08
`%` kaleminde kullanılmaz ama doğrulanır).

## duplicate-items
W 120, L 8. Tuz 60 g/L iki kez → iki satır da 57600.00. `kalem` boş ve `not` hücreleri (`abc`, ` 12,5 `)
denetlenmez.

## whitespace-name
Doz sütunu "  ", çıkış " ", W 10, L 5, decimals 2. `%` 3 → 10 × 3 × 10 = 300 → 300.00; `g/L` 4 → 4 × 50 = 200 →
200.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, kg, flotte, ondalik, doz="doz", birim="birim", cikis="miktar_g": {  # noqa: E731
    "table": tablo, "fabric_kg": kg, "liquor_ratio": flotte, "dose_column": doz, "unit_column": birim,
    "output_column": cikis, "decimals": ondalik}
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
KDB = ["kalem", "doz", "birim"]
KDB_C = KDB + ["miktar_g"]
ORN1_SATIR = [["Reaktif Sarı", "2.5", "%"], ["Reaktif Kırmızı", "0.035", "%"], ["Tuz", "60", "g/L"],
              ["Soda", "20", "g/L"]]
ORN1 = lambda satirlar, ondalik=2, flotte="8": B(T(KDB, satirlar), SAB("120"), SAB(flotte), ondalik)  # noqa: E731
IKI = lambda satirlar, ondalik=2: B(T(KDB, satirlar), SAB("2"), SAB("10"), ondalik)  # noqa: E731
LAB_C = ["parti", "kg", "flotte", "doz", "birim"]
LAB = [["L1", "0.25", "10", "1.25", "%"], ["L1", "0.25", "10", "2.5", "g/L"], ["L2", "0.333", "12", "0.0125", "%"]]
LABB = lambda satirlar, ondalik=2: B(T(LAB_C, satirlar), SUT("kg"), SUT("flotte"), ondalik)  # noqa: E731
KAR_C = ["parti", "kg", "doz", "birim"]
KAR = [["P1", "85.4", "1.8", "%"], ["P1", "85.4", "40", "g/L"], ["P2", "212.75", "0.75", "%"],
       ["P2", "212.75", "2", "g/L"]]
UST = [["Y1", "100", "%"], ["Y2", "99.99999999", "%"]]
GL = [["T1", "150", "g/L"], ["T2", "100.5", "g/L"]]
SIFIR = [["S1", "0", "%"], ["S2", "-0", "%"], ["S3", "0", "g/L"], ["S4", "-0", "g/L"], ["S5", "0.00000001", "%"]]
MIN = [["M1", "100", "%"], ["M2", "1", "g/L"]]
D0 = [["A", "0.05", "%"], ["B", "0.15", "%"], ["C", "0.5", "g/L"], ["D", "0.1", "g/L"]]
D8 = [["A", "0.001", "%"], ["B", "0.00000007", "g/L"], ["C", "1.23456789", "%"]]
N = "9" * 32
BUYUK_C = ["kalem", "kg", "doz", "birim"]
BUYUK = [["A", "9" * 31, "1", "%"], ["B", N + ".4", "1", "g/L"]]
BUYUKB = lambda satirlar: B(T(BUYUK_C, satirlar), SUT("kg"), SAB("1"), 0)  # noqa: E731
FORM = [["F1", "0120", "8.0", "2.50", "%"], ["F2", "120.000", "08", "002.5", "%"]]
CIFT_C = ["kalem", "not", "doz", "birim"]
CIFT = [["Tuz", "abc", "60", "g/L"], ["Tuz", " 12,5 ", "60", "g/L"], ["", "", "2.5", "%"]]
BOS_C = ["kalem", "  ", "birim"]
BOS = [["A", "3", "%"], ["B", "4", "g/L"]]
VEKTORLER = [
    {"id": "constant-weight-ratio", "case": "typical", "covers": ["constant-weight-ratio"],
     "oracle": "constant-weight-ratio", "input": ORN1(ORN1_SATIR),
     "expected": SONUC(KDB_C, EK(ORN1_SATIR, ["3000.00", "42.00", "57600.00", "19200.00"]))},
    {"id": "column-weight-ratio", "case": "typical", "covers": ["column-weight-ratio", "half-up-tie"],
     "oracle": "column-weight-ratio", "input": LABB(LAB),
     "expected": SONUC(LAB_C + ["miktar_g"], EK(LAB, ["3.13", "6.25", "0.04"]))},
    {"id": "mixed-sources", "case": "typical", "covers": ["half-up-tie", "mixed-sources"], "oracle": "mixed-sources",
     "input": B(T(KAR_C, KAR), SUT("kg"), SAB("6.5"), 1),
     "expected": SONUC(KAR_C + ["miktar_g"], EK(KAR, ["1537.2", "22204.0", "1595.6", "2765.8"]))},
    # sınırlar
    {"id": "percent-dose-max", "case": "boundary", "covers": ["percent-dose-max"], "oracle": "percent-dose-max",
     "input": IKI(UST), "expected": SONUC(KDB_C, EK(UST, ["2000.00", "2000.00"]))},
    {"id": "percent-dose-over-cell", "case": "invalid", "covers": ["percent-dose-max"], "oracle": "sozlesme",
     "input": IKI([["Y1", "100", "%"], ["Y2", "100.00000001", "%"]])},
    {"id": "percent-dose-over", "case": "invalid", "covers": ["percent-dose-max"], "oracle": "sozlesme",
     "input": ORN1([["Reaktif Sarı", "100.5", "%"], ["Tuz", "60", "g/L"]])},
    {"id": "dose-zero", "case": "boundary", "covers": ["dose-zero", "zero-result"], "oracle": "dose-zero",
     "input": IKI(SIFIR), "expected": SONUC(KDB_C, EK(SIFIR, ["0.00"] * 5))},
    {"id": "dose-negative", "case": "invalid", "covers": ["dose-zero"], "oracle": "sozlesme",
     "input": IKI([["S1", "-0.00000001", "%"]])},
    {"id": "weight-ratio-minimum", "case": "boundary",
     "covers": ["fraction-digits-max", "positive-weight-ratio", "zero-result"], "oracle": "positive-weight-ratio",
     "input": B(T(KDB, MIN), SAB("0.00000001"), SAB("0.00000001"), 8),
     "expected": SONUC(KDB_C, EK(MIN, ["0.00001000", "0.00000000"]))},
    {"id": "weight-zero-cell", "case": "invalid", "covers": ["positive-weight-ratio"], "oracle": "sozlesme",
     "input": LABB([["L1", "0.25", "10", "1.25", "%"], ["L3", "0", "10", "1", "%"]])},
    {"id": "weight-negative-zero-cell", "case": "invalid", "covers": ["positive-weight-ratio"], "oracle": "sozlesme",
     "input": LABB([["L3", "-0", "10", "1", "%"]])},
    {"id": "ratio-zero-constant", "case": "invalid", "covers": ["positive-weight-ratio"], "oracle": "sozlesme",
     "input": ORN1(ORN1_SATIR, flotte="0")},
    {"id": "ratio-zero-percent-only", "case": "invalid", "covers": ["positive-weight-ratio"], "oracle": "sozlesme",
     "input": LABB([["L1", "0.25", "10", "1.25", "%"], ["L2", "0.333", "0", "0.0125", "%"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "zero-result"],
     "oracle": "decimals-range", "input": B(T(KDB, D0), SAB("1"), SAB("3"), 0),
     "expected": SONUC(KDB_C, EK(D0, ["1", "2", "2", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": B(T(KDB, D8), SAB("0.3"), SAB("3"), 8),
     "expected": SONUC(KDB_C, EK(D8, ["0.00300000", "0.00000006", "3.70370367"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(ORN1_SATIR, ondalik=9)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(ORN1_SATIR, ondalik="2")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BUYUKB(BUYUK), "expected": SONUC(BUYUK_C + ["miktar_g"], EK(BUYUK, ["9" * 31 + "0", N]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BUYUKB([["A", "1" + "0" * 31, "10", "%"]])},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BUYUKB([["B", N + ".5", "1", "g/L"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": ORN1([["Reaktif Sarı", "2.500000001", "%"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": ORN1([]), "expected": SONUC(KDB_C, [])},
    {"id": "no-rows-zero-ratio", "case": "invalid", "covers": ["no-rows", "positive-weight-ratio"],
     "oracle": "sozlesme", "input": ORN1([], flotte="0")},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": ORN1([], ondalik=9)},
    # uçlar
    {"id": "gl-no-upper-bound", "case": "edge", "covers": ["gl-no-upper-bound"], "oracle": "gl-no-upper-bound",
     "input": IKI(GL), "expected": SONUC(KDB_C, EK(GL, ["3000.00", "2010.00"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": LABB(FORM), "expected": SONUC(LAB_C + ["miktar_g"], EK(FORM, ["3000.00", "3000.00"]))},
    {"id": "duplicate-items", "case": "edge", "covers": ["duplicate-items", "unchecked-columns"],
     "oracle": "duplicate-items", "input": B(T(CIFT_C, CIFT), SAB("120"), SAB("8"), 2),
     "expected": SONUC(CIFT_C + ["miktar_g"], EK(CIFT, ["57600.00", "57600.00", "3000.00"]))},
    {"id": "whitespace-name", "case": "edge", "covers": ["whitespace-name"], "oracle": "whitespace-name",
     "input": B(T(BOS_C, BOS), SAB("10"), SAB("5"), 2, doz="  ", cikis=" "),
     "expected": SONUC(BOS_C + [" "], EK(BOS, ["300.00", "200.00"]))},
    # önkoşullar ve şema
    {"id": "unit-lowercase", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1([["Reaktif Sarı", "2.5", "%"], ["Tuz", "60", "g/l"]])},
    {"id": "unit-trailing-space", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1([["Reaktif Sarı", "2.5", "% "]])},
    {"id": "unit-empty", "case": "invalid", "oracle": "sozlesme", "input": ORN1([["Reaktif Sarı", "2.5", ""]])},
    {"id": "dose-with-percent-sign", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1([["Reaktif Sarı", "2.5%", "%"]])},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KDB, ORN1_SATIR), SAB("120"), SAB("8"), 2, cikis="kalem")},
    {"id": "dose-equals-unit", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KDB, [["Tuz", "60", "g/L"]]), SAB("120"), SAB("8"), 2, doz="birim", birim="birim")},
    {"id": "weight-equals-ratio-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["kalem", "x", "doz", "birim"], [["Tuz", "8", "60", "g/L"]]), SUT("x"), SUT("x"), 2)},
    {"id": "constant-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KDB, ORN1_SATIR), SAB("120"), {"constant": 8}, 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1([["Tuz", "60", "g/L"], ["Soda", "20"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in ORN1(ORN1_SATIR).items() if k != "unit_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**ORN1(ORN1_SATIR), "bath_litres": "960"}},
]
