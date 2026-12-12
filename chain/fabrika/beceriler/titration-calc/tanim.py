from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "titration-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the analyte molar concentration of each direct titration row from titrant volume, titrant "
            "concentration, sample volume and reaction coefficients, exactly, and append it rounded half-up.")
GOVDE = (
    "Her satırda (bir titrasyon) analitin molar derişimini c_A = c_T × V_T × a / (b × V_S) bağıntısıyla kesin "
    "hesaplar ve `output_column` adıyla tablonun sonuna ekler. V_T titrant hacmi (`titrant_volume_column` "
    "sütunu), c_T titrant derişimi, V_S numune hacmi, a analit katsayısı, b titrant katsayısı (a A + b T "
    "tepkimesi); bu dördü `{\"column\": ad}` ya da `{\"constant\": ondalık metin}` olarak verilir.\n\n"
    "Girdi: `table`, `titrant_volume_column`, `titrant_concentration`, `sample_volume`, `analyte_coefficient`, "
    "`titrant_coefficient`, `output_column`, `decimals` (0–8 JSON tam sayısı); başka alan yoktur. Sütun olarak "
    "verilen adlar birbirinden farklıdır.\n\n"
    "Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). V_T ≥ 0; c_T > 0; "
    "V_S > 0; a ve b tam sayı değerli (`2.0` geçerli) ve ≥ 1. V_T ile V_S aynı hacim birimindedir; birim "
    "dönüşümü yapılmaz; sonuç c_T'nin birimindedir. Sabitler satır olmasa da denetlenir.\n\n"
    "Yazım: c_A `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır, tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. Yuvarlanmış sonucun tam kısmı 32 basamağı "
    "aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: adı geçen sütunlar tabloda var; `output_column` tabloda yok; her satır başlık genişliğinde. Adı "
    "geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Diğer sütunlar denetlenmez; "
    "satırlar bağımsızdır (ortalama alınmaz). Satırsız tablo: yalnız sütun adı eklenir.")
KAYNAK_DEGER = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "titrant_volume_column", "titrant_concentration", "sample_volume", "analyte_coefficient",
                 "titrant_coefficient", "output_column", "decimals"],
    "description": "Titrasyon tablosu, titrant hacmi sütunu, derişim, numune hacmi ve iki katsayı (sütun ya da "
                   "sabit), yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "titrant_volume_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "titrant_concentration": KAYNAK_DEGER, "sample_volume": KAYNAK_DEGER,
        "analyte_coefficient": KAYNAK_DEGER, "titrant_coefficient": KAYNAK_DEGER,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "all-constants", "mixed-sources"]
SINIRLAR = ["coefficient-min", "concentration-positive", "decimals-range", "fraction-digits-max",
            "integer-digits-max", "no-rows", "sample-volume-positive", "titrant-volume-zero"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "half-up-tie", "integer-valued-coefficient", "large-coefficient",
         "negative-zero", "not-a-tie", "volume-units", "whitespace-names"]
KAPSAM = {
    "all-columns": "Bütün değerler sütundan: HCl, H2SO4 (a 1, b 2), Fe²⁺/MnO4⁻ (a 5), oksalat (a 5, b 2).",
    "all-constants": "Derişim, numune hacmi ve katsayılar sabit; yalnız titrant hacmi sütundan.",
    "mixed-sources": "Derişim ve b sütundan, numune hacmi ve a sabit.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "titrant-volume-zero": "V_T `0`, `-0` ve `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "concentration-positive": "c_T `0.00000001` geçerli; sabit `0` ve hücre `-0` INVALID_INPUT.",
    "sample-volume-positive": "V_S `0.00000001` geçerli; hücre `0` INVALID_INPUT.",
    "coefficient-min": "a ve b `1` geçerli; b `0` ve a `1.5` (tam sayı değerli değil) INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla 33 basamak ya da yuvarlamayla 10^32 "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değerler kesin çarpılır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; sabitler yine denetlenir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.05125 → 0.0513, 0.01245 → 0.0125, 0.10075 → 0.1008.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan sonuçlar ve 1/30, 1/15 en yakına.",
    "negative-zero": "V_T `-0`, `-0.000` ve sıfıra yuvarlanan sonuç `0.0000` yazılır, `-0.0000` değil.",
    "integer-valued-coefficient": "Katsayı `2.0`, `01`, `1.00000000`, `002.000` tam sayı değerli ve geçerli.",
    "large-coefficient": "Desen dışında üst sınır yok: a 1000000; 32 basamaklı eşit a ve b birbirini götürür.",
    "equal-decimal-forms": "`0.10`, `010.0`, `025.00` gibi yazımlar değeriyle hesaplanır; hücreler aynen kalır.",
    "volume-units": "Aynı titrasyon mL ya da L ile yazılınca aynı sonuç (iki hacim aynı birimde).",
    "duplicate-rows": "Aynı numunenin tekrarlı titrasyonları ayrı satır sonuçlarıdır; ortalama alınmaz.",
    "whitespace-names": "Yalnız boşluktan oluşan sütun adları olduğu gibi eşlenir; diğer sütun denetlenmez.",
}
ORNEK_GECERLI = "all-columns"
ORNEK_GECERSIZ = "concentration-zero"
OGRETI = ("Titrant mol sayısı c_T × V_T'dir; stokiyometri a/b oranıyla analit mol sayısına çevrilir ve numune "
          "hacmine bölünür. Hesap kesin kesirle yapılır, yalnız sonda bir kez `half_up` yuvarlanır. Sıfır ya da "
          "eksi derişim ve numune hacmi, eksi titrant hacmi ve 1'den küçük ya da kesirli katsayı bütün girdiyi "
          "reddeder; sıfır titrant hacmi sıfır derişim verir.")
KAYNAK = ("Madde miktarı ve derişim tanımları n = c × V (NIST SP 811) ve tepkime stokiyometrisi n_A / n_T = a / b; "
          "EPA Method 310.1 hesabı aynı bağıntının özel halidir. Beklenen sonuçlar beceri koşusundan önce elle "
          "çarpma ve uzun bölmeyle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile kesin değer "
          "ve `decimal` ROUND_HALF_UP ile karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce c_T × V_T × a, sonra b × V_S ile bölüm kesin bulundu; `decimals` basamağından sonraki kısım
yarıyla karşılaştırılarak `half_up` yuvarlandı.

Sözleşmenin sessiz kaldığı nokta bulunmadı. Sınanamayan nokta: `decimals` için `2.0` (JSON kesirli sayı) vektör
dosyasında JCS kanonikleştirmesiyle `2` olarak yazıldığından vektörle ifade edilemez; yazılmadı.

## all-columns
decimals 4. HCl-A: 0.1000 × 24.60 / 25.00 = 2.46 / 25 = 0.0984.
H2SO4-A (a 1, b 2): 0.1000 × 19.85 / (2 × 20.00) = 1.985 / 40 = 0.049625 → 0.0496 (0.000025 < yarı).
Fe-A (a 5): 0.02000 × 12.40 × 5 / 25.00 = 1.24 / 25 = 0.0496.
CH3COOH-A: 0.1020 × 8.35 / 10.00 = 0.8517 / 10 = 0.08517 → 0.0852.
Ox-A (a 5, b 2): 0.02000 × 17.20 × 5 / (2 × 25.00) = 1.72 / 50 = 0.0344.

## all-constants
c_T 0.05, V_S 50, a 1, b 1, decimals 5. 20.15 → 1.0075 / 50 = 0.02015; 19.95 → 0.9975 / 50 = 0.01995;
20.40 → 1.02 / 50 = 0.0204 → 0.02040.

## mixed-sources
V_S sabit 25.00, a sabit 1; c_T ve b sütundan; decimals 4. 22.10 × 0.1000 / (2 × 25) = 2.21 / 50 = 0.0442;
11.05 × 0.2000 / 50 = 0.0442; 23.00 × 0.0500 / 25 = 1.15 / 25 = 0.046 → 0.0460.

## decimals-range
decimals 0, c_T = V_S = a = b = 1: V_T 2.5 → 3; 3.5 → 4; 0.49999999 → 0; 7 → 7 (nokta yok).
decimals 8, c_T = a = b = 1, V_S sütundan: 1/3 → 0.33333333; 2/3 → 0.66666667; 1/7 = 0.142857142… →
0.14285714; 0.00000001 / 1 → 0.00000001. decimals 9 ve -1 → INVALID_INPUT.

## titrant-volume-zero
c_T = V_S = 1, decimals 8: 0 → 0.00000000; -0 → 0.00000000; 0.00000001 → 0.00000001.
V_T -0.00000001 → INVALID_INPUT.

## concentration-positive
V_S 1, decimals 2: c_T 0.00000001 × V_T 100000000 = 1 → 1.00; 0.00000001 × 1 = 0.00000001 → 0.00.
Sabit c_T `0` ve hücre `-0` → INVALID_INPUT.

## sample-volume-positive
c_T 1, decimals 2: 0.00000001 / 0.00000001 = 1 → 1.00; 1 / 0.00000001 = 100000000 → 100000000.00.
Hücre V_S `0` → INVALID_INPUT.

## coefficient-min
c_T 0.1, V_S 10, V_T 10, decimals 4: a 1, b 1 → 0.1 → 0.1000; a 1, b 3 → 1/30 = 0.0333…→ 0.0333;
a 3, b 1 → 0.3 → 0.3000. b `0` ve a sabit `1.5` → INVALID_INPUT.

## integer-digits-max
N = 32 × 9. V_T = V_S = a = b = 1, decimals 0: c_T N → N; c_T N.4 → N (0.4 < 0.5).
c_T sabit N ve a 2 → 2N = 199…98 (33 basamak) → INVALID_INPUT. c_T N.5, decimals 0 → N + 1 = 10^32 (33 basamak)
→ INVALID_INPUT.

## fraction-digits-max
c_T 0.12345678, V_T 10.00000001, V_S 1, decimals 8: 1.2345678 + 0.0000000012345678 = 1.2345678012345678 →
1.23456780. V_T 10.000000001 (9 kesir) → INVALID_INPUT.

## no-rows
columns [numune, vt], rows [] → columns [numune, vt, c], rows []. Satırsızken sabit V_S `0` → INVALID_INPUT.

## half-up-tie
a 1, decimals 4. 0.1000 × 10.25 / 20.00 = 0.05125 → 0.0513; 0.0500 × 12.45 / (2 × 25.00) = 0.6225 / 50 = 0.01245 →
0.0125; 0.1 × 0.5 / 1 = 0.05 → 0.0500 (yarı değil).

## not-a-tie
c_T 0.1, decimals 4. 0.1 × 10.24999999 / 20 = 0.0512499999… → 0.0512; 0.1 × 10.25000001 / 20 = 0.05125000005 →
0.0513; 0.1 × 1 / 3 = 0.0333… → 0.0333; 0.1 × 2 / 3 = 0.0666… → 0.0667.

## negative-zero
decimals 4. V_T -0, c_T 0.1000, V_S 25.00 → 0 → 0.0000; V_T -0.000 → 0.0000; 0.001 × 0.001 / 100 = 0.00000001 →
0.0000.

## integer-valued-coefficient
c_T 0.1, V_S 10, V_T 10, decimals 3: a 2.0, b 01 → 0.2 → 0.200; a 1.00000000, b 002.000 → 0.1 / 2 = 0.05 → 0.050.

## large-coefficient
decimals 2. 0.001 × 3 × 1000000 / (3 × 1) = 1000 → 1000.00. a = b = 32 × `1`: 0.1 × 10 / 10 = 0.1 → 0.10.

## equal-decimal-forms
c_T `0.10`, V_S `025.00`, decimals 4: V_T `010.0` → 0.1 × 10 / 25 = 0.04 → 0.0400; V_T `10` → 0.0400.

## volume-units
c_T 0.1, decimals 4: mL 23.45 / 25.00 → 2.345 / 25 = 0.0938; L 0.02345 / 0.02500 → 0.002345 / 0.025 = 0.0938.

## duplicate-rows
c_T 0.1, V_S 20, decimals 4: 20.10 → 2.01 / 20 = 0.1005; 20.15 → 0.10075 → tam yarı → 0.1008; 20.10 → 0.1005.
Üç satır ayrı kalır.

## whitespace-names
V_T sütunu ` `, çıkış `   `; c_T 0.2, V_S 50, decimals 3: 12.5 → 2.5 / 50 = 0.05 → 0.050; 0 → 0.000. `  ` ve
`not` sütunları denetlenmez.

## Geçersiz girdiler
`18,75`; `25 mL`; aynı sütunun iki rolde kullanılması; var olan `output_column`; hem `column` hem `constant`;
JSON sayısı sabit; eksik `decimals` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731


def TI(sutunlar, satirlar, ondalik=4, vt="vt", ct=SAB("0.1"), vs=SAB("1"), a=SAB("1"), b=SAB("1"), cikis="c"):
    return {"table": T(sutunlar, satirlar), "titrant_volume_column": vt, "titrant_concentration": ct,
            "sample_volume": vs, "analyte_coefficient": a, "titrant_coefficient": b, "output_column": cikis,
            "decimals": ondalik}


def BASARI(sutunlar, satirlar, sonuclar, **k):
    return {"input": TI(sutunlar, satirlar, **k), "expected": SONUC(sutunlar + [k.get("cikis", "c")],
                                                                    EK(satirlar, sonuclar))}


def GECERSIZ(kimlik, sutunlar, satirlar, covers=(), **k):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme",
            "input": TI(sutunlar, satirlar, **k)}


N = "9" * 32
TUM = [["HCl-A", "24.60", "0.1000", "25.00", "1", "1"], ["H2SO4-A", "19.85", "0.1000", "20.00", "1", "2"],
       ["Fe-A", "12.40", "0.02000", "25.00", "5", "1"], ["CH3COOH-A", "8.35", "0.1020", "10.00", "1", "1"],
       ["Ox-A", "17.20", "0.02000", "25.00", "5", "2"]]
TUM_K = dict(vt="vt_ml", ct=SUT("ct"), vs=SUT("vs_ml"), a=SUT("a"), b=SUT("b"), cikis="c_analit")
VT = ["vt"]
VEKTORLER = [
    {"id": "all-columns", "case": "typical", "covers": ["all-columns"], "oracle": "all-columns",
     **BASARI(["numune", "vt_ml", "ct", "vs_ml", "a", "b"], TUM, ["0.0984", "0.0496", "0.0496", "0.0852", "0.0344"],
              **TUM_K)},
    {"id": "all-constants", "case": "typical", "covers": ["all-constants"], "oracle": "all-constants",
     **BASARI(["numune", "vt"], [["Y1", "20.15"], ["Y2", "19.95"], ["Y3", "20.40"]], ["0.02015", "0.01995", "0.02040"],
              ondalik=5, ct=SAB("0.05"), vs=SAB("50"))},
    {"id": "mixed-sources", "case": "typical", "covers": ["mixed-sources"], "oracle": "mixed-sources",
     **BASARI(["numune", "vt", "ct", "b"], [["N1", "22.10", "0.1000", "2"], ["N2", "11.05", "0.2000", "2"],
                                            ["N3", "23.00", "0.0500", "1"]], ["0.0442", "0.0442", "0.0460"],
              ct=SUT("ct"), vs=SAB("25.00"), b=SUT("b"))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     **BASARI(VT, [["2.5"], ["3.5"], ["0.49999999"], ["7"]], ["3", "4", "0", "7"], ondalik=0, ct=SAB("1"))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     **BASARI(["vt", "vs"], [["1", "3"], ["2", "3"], ["1", "7"], ["0.00000001", "1"]],
              ["0.33333333", "0.66666667", "0.14285714", "0.00000001"], ondalik=8, ct=SAB("1"), vs=SUT("vs"))},
    GECERSIZ("decimals-nine", VT, [["10"]], ["decimals-range"], ondalik=9),
    GECERSIZ("decimals-negative", VT, [["10"]], ["decimals-range"], ondalik=-1),
    {"id": "titrant-volume-zero", "case": "boundary", "covers": ["negative-zero", "titrant-volume-zero"],
     "oracle": "titrant-volume-zero",
     **BASARI(VT, [["0"], ["-0"], ["0.00000001"]], ["0.00000000", "0.00000000", "0.00000001"], ondalik=8,
              ct=SAB("1"))},
    GECERSIZ("titrant-volume-negative", VT, [["1"], ["-0.00000001"]], ["titrant-volume-zero"]),
    {"id": "concentration-min", "case": "boundary", "covers": ["concentration-positive"],
     "oracle": "concentration-positive",
     **BASARI(["vt", "ct"], [["100000000", "0.00000001"], ["1", "0.00000001"]], ["1.00", "0.00"], ondalik=2,
              ct=SUT("ct"))},
    GECERSIZ("concentration-zero", VT, [["10"]], ["concentration-positive"], ct=SAB("0")),
    GECERSIZ("concentration-negative-zero", ["vt", "ct"], [["10", "0.1"], ["10", "-0"]], ["concentration-positive"],
             ct=SUT("ct")),
    {"id": "sample-volume-min", "case": "boundary", "covers": ["sample-volume-positive"],
     "oracle": "sample-volume-positive",
     **BASARI(["vt", "vs"], [["0.00000001", "0.00000001"], ["1", "0.00000001"]], ["1.00", "100000000.00"],
              ondalik=2, ct=SAB("1"), vs=SUT("vs"))},
    GECERSIZ("sample-volume-zero", ["vt", "vs"], [["10", "25"], ["10", "0"]], ["sample-volume-positive"],
             vs=SUT("vs")),
    {"id": "coefficient-min", "case": "boundary", "covers": ["coefficient-min"], "oracle": "coefficient-min",
     **BASARI(["vt", "a", "b"], [["10", "1", "1"], ["10", "1", "3"], ["10", "3", "1"]], ["0.1000", "0.0333", "0.3000"],
              vs=SAB("10"), a=SUT("a"), b=SUT("b"))},
    GECERSIZ("coefficient-zero", ["vt", "b"], [["10", "1"], ["10", "0"]], ["coefficient-min"], b=SUT("b")),
    GECERSIZ("coefficient-fraction", VT, [["10"]], ["coefficient-min"], a=SAB("1.5")),
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     **BASARI(["vt", "ct"], [["1", N], ["1", N + ".4"]], [N, N], ondalik=0, ct=SUT("ct"))},
    GECERSIZ("integer-digits-over", VT, [["1"]], ["integer-digits-max"], ondalik=0, ct=SAB(N), a=SAB("2")),
    GECERSIZ("integer-digits-over-by-rounding", ["vt", "ct"], [["1", N + ".5"]], ["integer-digits-max"], ondalik=0,
             ct=SUT("ct")),
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     **BASARI(VT, [["10.00000001"]], ["1.23456780"], ondalik=8, ct=SAB("0.12345678"))},
    GECERSIZ("fraction-digits-over", VT, [["10.000000001"]], ["fraction-digits-max"], ondalik=8,
             ct=SAB("0.12345678")),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     **BASARI(["numune", "vt"], [], [], vs=SAB("25"))},
    GECERSIZ("no-rows-bad-constant", ["numune", "vt"], [], ["no-rows", "sample-volume-positive"], vs=SAB("0")),
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     **BASARI(["vt", "ct", "vs", "b"], [["10.25", "0.1000", "20.00", "1"], ["12.45", "0.0500", "25.00", "2"],
                                        ["0.5", "0.1", "1", "1"]], ["0.0513", "0.0125", "0.0500"],
              ct=SUT("ct"), vs=SUT("vs"), b=SUT("b"))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     **BASARI(["vt", "vs"], [["10.24999999", "20"], ["10.25000001", "20"], ["1", "3"], ["2", "3"]],
              ["0.0512", "0.0513", "0.0333", "0.0667"], vs=SUT("vs"))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     **BASARI(["vt", "ct", "vs"], [["-0", "0.1000", "25.00"], ["-0.000", "0.1000", "25.00"],
                                   ["0.001", "0.001", "100"]], ["0.0000", "0.0000", "0.0000"],
              ct=SUT("ct"), vs=SUT("vs"))},
    {"id": "integer-valued-coefficient", "case": "edge", "covers": ["integer-valued-coefficient"],
     "oracle": "integer-valued-coefficient",
     **BASARI(["vt", "a", "b"], [["10", "2.0", "01"], ["10", "1.00000000", "002.000"]], ["0.200", "0.050"],
              ondalik=3, vs=SAB("10"), a=SUT("a"), b=SUT("b"))},
    {"id": "large-coefficient", "case": "edge", "covers": ["large-coefficient"], "oracle": "large-coefficient",
     **BASARI(["vt", "ct", "vs", "a", "b"], [["3", "0.001", "1", "1000000", "3"],
                                            ["10", "0.1", "10", "1" * 32, "1" * 32]], ["1000.00", "0.10"],
              ondalik=2, ct=SUT("ct"), vs=SUT("vs"), a=SUT("a"), b=SUT("b"))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     **BASARI(VT, [["010.0"], ["10"]], ["0.0400", "0.0400"], ct=SAB("0.10"), vs=SAB("025.00"))},
    {"id": "volume-units", "case": "edge", "covers": ["volume-units"], "oracle": "volume-units",
     **BASARI(["birim", "vt", "vs"], [["mL", "23.45", "25.00"], ["L", "0.02345", "0.02500"]], ["0.0938", "0.0938"],
              vs=SUT("vs"))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows", "half-up-tie"], "oracle": "duplicate-rows",
     **BASARI(["numune", "vt"], [["S", "20.10"], ["S", "20.15"], ["S", "20.10"]], ["0.1005", "0.1008", "0.1005"],
              vs=SAB("20"))},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     **BASARI([" ", "  ", "not"], [["12.5", "x", ""], ["0", "", "abc"]], ["0.050", "0.000"], ondalik=3, vt=" ",
              ct=SAB("0.2"), vs=SAB("50"), cikis="   ")},
    # önkoşullar ve şema
    GECERSIZ("comma-decimal", VT, [["18.75"], ["18,75"]]),
    GECERSIZ("unit-suffix", ["vt", "vs"], [["10", "25 mL"]], vs=SUT("vs")),
    GECERSIZ("same-column-two-roles", ["vt", "x"], [["10", "1"]], ct=SUT("x"), vs=SUT("x")),
    GECERSIZ("output-exists", ["numune", "vt"], [["A", "10"]], cikis="numune"),
    GECERSIZ("both-column-and-constant", ["vt", "ct"], [["10", "0.1"]], ct={"column": "ct", "constant": "0.1"}),
    GECERSIZ("constant-not-string", VT, [["10"]], vs={"constant": 25}),
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in TI(VT, [["10"]]).items() if k != "decimals"}},
]
