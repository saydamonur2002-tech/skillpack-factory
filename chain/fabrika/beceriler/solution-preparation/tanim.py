from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "solution-preparation"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the mass in grams of a solid reagent to weigh for a target molarity and volume from molar "
            "mass and mass percent purity, exactly, rounded half-up, as a new column of the shared table.")
GOVDE = (
    "Her satırda hedef molarite (mol/L), hedef hacim (mL), mol kütlesi (g/mol) ve kütlece saflıktan (%) tartılacak "
    "katı kütlesini (g) hesaplar ve `output_column` adıyla tablonun sonuna ekler: kütle_g = molarite × (hacim / 1000) "
    "× mol_kütlesi × 100 / saflık. Birimler sabittir, dönüştürülmez.\n\n"
    "Girdi: `table`, `molarity_column`, `volume_column`, `molar_mass_column`, `purity_column`, `output_column`, "
    "`decimals` (JSON tam sayısı, 0–8; satır olmasa da doğrulanır); başka alan yok. Dört girdi sütun adı "
    "birbirinden farklıdır ve tabloda vardır; `output_column` tabloda yoktur.\n\n"
    "Her satırda molarite, hacim ve mol kütlesi > 0, 0 < saflık ≤ 100 (`100` geçerli; `100.00000001` ve `0` "
    "geçersiz). Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; boş, "
    "`+1`, `1.`, `.5`, `1e3`, `%99`, boşluklu metin geçersiz). Hesap kesindir, ara yuvarlama yoktur; sonuç "
    "`decimals` kesir basamağına `half_up` ile yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır "
    "(`40` → `40.0000`; `decimals` 0 ise nokta yok). Sıfıra yuvarlanan çok küçük sonuç geçerlidir. Yuvarlanmış "
    "sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları aynı sırayla, sonuna `output_column`; satırlar girdi sırasıyla. Satırsız tablo: yalnız "
    "sütun adı eklenir. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır; yalnız boşluktan oluşan ad "
    "geçerlidir. Adı geçmeyen sütunlar denetlenmez; yinelenen satırlar bağımsız hesaplanır. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "molarity_column", "volume_column", "molar_mass_column", "purity_column", "output_column",
                 "decimals"],
    "description": "Tablo, molarite (mol/L), hacim (mL), mol kütlesi (g/mol) ve saflık (%) sütun adları, yeni "
                   "sütun adı ve kesir basamağı (0–8).",
    "properties": {
        "table": TABLO, "molarity_column": SUTUN_ADI, "volume_column": SUTUN_ADI, "molar_mass_column": SUTUN_ADI,
        "purity_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["impure-reagent", "pure-reagent"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-inputs",
            "purity-range", "zero-rounded-result"]
UCLAR = ["duplicate-rows", "exact-padding", "half-up-tie", "names-exact", "not-a-tie", "unchecked-columns"]
KAPSAM = {
    "pure-reagent": "Saflık 100: kütle = molarite × hacim/1000 × mol kütlesi (sözleşme örnekleri 1 ve 2).",
    "impure-reagent": "Saflık < 100: saf kütle saflık/100'e bölünür; sonu gelmeyen bölüm `half_up`.",
    "purity-range": "Saflık `100`, `100.0`, `100.00000000`, `99.99999999`, `0.00000001` geçerli; `100.00000001`, "
                    "`0`, `-0` INVALID_INPUT.",
    "positive-inputs": "Molarite, hacim, mol kütlesi 0.00000001 geçerli; `0`, `-0`, `-0.1` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"4\"`, `true` INVALID_INPUT (satırsız tabloda "
                      "da).",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; 33 basamak ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "zero-rounded-result": "Sıfıra yuvarlanan çok küçük kütle geçerli ve `0.00000000` yazılır.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; `decimals` ve sütun adları yine doğrulanır.",
    "half-up-tie": "Tam yarıda yukarı: 2.94185 → `2.9419` (4 basamak), 58.5 → `59`, 0.5 → `1`, 0.000000005 → "
                   "`0.00000001`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan sonuçlar en yakına: 2.49999999 → `2`, 2.50000001 → `3`.",
    "exact-padding": "Tam sonuç `decimals` basamağına sıfırla tamamlanır: 40 → `40.000`, 0.5 → `0.500`.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş ve `abc` denetlenmez ve aynen kalır.",
    "names-exact": "Ad harf duyarlı ve kırpmasız: `M` ≠ `m`; yalnız boşluktan oluşan ` ` geçerli saflık sütunu; "
                   "`M ` (sonda boşluk) tabloda olmayan yeni ad.",
    "duplicate-rows": "Aynı satırlar bağımsız hesaplanır ve ikisi de yazılır.",
}
ORNEK_GECERLI = "ornek-reagents"
ORNEK_GECERSIZ = "purity-zero"
OGRETI = ("Mol sayısı molarite × litre hacimdir, saf kütle mol × mol kütlesidir; tartılacak kütle saf kütlenin "
          "saflık oranına bölümüdür. Hepsi kesin kesirle çarpılıp bölünür ve yalnız sonda bir kez yarımda yukarı "
          "yuvarlanır; sonuç her zaman tam `decimals` kesir basamağıyla yazılır.")
KAYNAK = ("IUPAC Gold Book (kamuya açık): \"amount concentration\" c = n / V ve \"molar mass\" M = m / n tanımları; "
          "birim adları NIST SP 811 (ABD hükümeti belgesi, kamu malı). Saflık kütle yüzdesidir. Beklenen değerler "
          "beceri koşusundan önce elle (kesir çarpımı ve uzun bölme) hesaplandı; yalnız aritmetik denetimi için "
          "ayrıca `fractions.Fraction` ile kesin değer ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: kütle = M × (V / 1000) × MW × 100 / P kesin kesir olarak; sonra `decimals` basamağından sonrası
yarıyla karşılaştırılır (eşit ya da büyükse yukarı). Sütunlar madde, M, V_mL, MW, saflik; çıkış tartim_g.
N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar: yok (her vektör sözleşmede açık yazılı bir kurala dayanır).

## ornek-reagents
`decimals` 4 (sözleşme örneği 1).
NaCl: 0.5 × 0.250 = 0.125 mol; × 58.44 = 7.305 g; / 0.995 = 7.34170854… → `7.3417`.
NaOH: 1 × 1 × 40.00 / 1 = 40 → `40.0000`.
K2Cr2O7: 0.1 × 0.100 × 294.185 = 2.94185 tam yarı → `2.9419`.
KCl: 0.25 × 0.050 × 74.55 = 0.931875; / 0.98 = 0.95089285… → `0.9509`.

## ornek-decimals-zero
`decimals` 0 (sözleşme örneği 2): 2 × 0.5 × 58.44 = 58.44 → `58`; 1 × 0.25 × 58.46 = 14.615 → `15`.

## impure-series
`decimals` 3.
Na2CO3: 0.1 × 0.5 × 105.99 = 5.2995; / 0.998 = 5.31012024… → `5.310`.
CuSO4·5H2O: 0.2 × 0.25 × 249.69 = 12.4845; / 0.985 = 12.67461928… → `12.675`.
Glikoz: 0.5 × 0.1 × 180.156 = 9.0078; / 0.995 = 9.05306532… → `9.053`.

## purity-range
`decimals` 2, M 1, V 1000 (1 L). MW 10: saflık `100`, `100.0`, `100.00000000` → 10 → `10.00`; saflık
`99.99999999` → 1000 / 99.99999999 = 10.000000001… → `10.00`. MW 1, saflık 0.00000001 → 1 × 100 / 0.00000001 =
10000000000 → `10000000000.00`. Saflık `100.00000001`, `0`, `-0` → INVALID_INPUT.

## positive-inputs
`decimals` 8, saflık 100. a: 0.00000001 × 0.00000000001 × 0.00000001 = 10^-27 → `0.00000000`.
b: 0.00000001 × 1 × 1 = 0.00000001 → `0.00000001`. c: 0.00000001 × 0.5 × 1 = 0.000000005 tam yarı →
`0.00000001`. d: 0.00000001 × 0.4 × 1 = 0.000000004 → `0.00000000`.
Molarite `0`, `-0.1`; hacim `0`; mol kütlesi `-0` → INVALID_INPUT.

## decimals-range
`decimals` 8, örnek 1'in NaCl, K2Cr2O7, KCl satırları: 7.3417085427… → `7.34170854`; 2.94185 → `2.94185000`;
0.9508928571… → `0.95089286`. `decimals` 9, -1, `"4"`, `true` → INVALID_INPUT.

## integer-digits-max
`decimals` 0, M 1, V 1000, saflık 100: MW N → N; MW N.4 → N.4 → N.
M 2, MW N → 2N = 199999999999999999999999999999998 (33 basamak) → INVALID_INPUT. MW N.5 → N.5 → yukarı 10^32
→ INVALID_INPUT.

## fraction-digits-max
`decimals` 8, saflık 100. M 0.12345678, V 1000, MW 1 → 0.12345678. M 1, V 0.00000001, MW 100000000 →
0.00000000001 × 100000000 = 0.001 → `0.00100000`. Hacim `250.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
Beş sütun, rows [] → altı sütun (sonda tartim_g), rows []. Satırsızken `decimals` 9 ya da tabloda olmayan
`purity_column` → INVALID_INPUT.

## half-up-tie
`decimals` 0, saflık 100 (üçüncüde 40). 1 × 0.5 × 117 = 58.5 → `59`; 1 × 1 × 0.5 = 0.5 → `1`; 1 × 1 × 1 × 100 / 40 =
2.5 → `3`.

## not-a-tie
`decimals` 0. MW 2.49999999 → `2`; MW 2.50000001 → `3`; V 999.99999999, MW 2.5 → 2.499999999975 → `2`.

## exact-padding
`decimals` 3. 1 × 1 × 40 = 40 → `40.000`; 0.5 × 1 × 1 = 0.5 → `0.500`; 1 × 1 × 1 × 100 / 50 = 2 → `2.000`.

## unchecked-columns
`decimals` 2. NaCl 7.34170854… → `7.34`; NaOH 40 → `40.00`. `lot` ve `not` sütunlarındaki boş ve `abc` denetlenmez.

## names-exact
Sütunlar M, m, V, MW, ` `; molarite `m` (0.1), hacim V (100), MW (58.44), saflık ` ` (100); çıkış `M `.
`M` sütunundaki 5 kullanılmaz. 0.1 × 0.1 × 58.44 = 0.5844 → `0.58`. Tablo yalnız `M` iken `molarity_column`
`m` → INVALID_INPUT.

## duplicate-rows
`decimals` 1. İki aynı KCl satırı: 0.95089285… → `1.0` ve `1.0`; NaCl 7.34170… → `7.3`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
C = ["madde", "M", "V_mL", "MW", "saflik"]
CO = C + ["tartim_g"]
N = "9" * 32


def SP(satirlar, ondalik, sutunlar=C, molarite="M", hacim="V_mL", mol_kutlesi="MW", saflik="saflik",
       cikis="tartim_g"):
    return {"table": T(sutunlar, satirlar), "molarity_column": molarite, "volume_column": hacim,
            "molar_mass_column": mol_kutlesi, "purity_column": saflik, "output_column": cikis, "decimals": ondalik}


ORNEK1 = [["NaCl", "0.5", "250", "58.44", "99.5"], ["NaOH", "1", "1000", "40.00", "100"],
          ["K2Cr2O7", "0.1", "100", "294.185", "100"], ["KCl", "0.25", "50", "74.55", "98"]]
ORNEK2 = [["NaCl", "2", "500", "58.44", "100"], ["NaCl", "1", "250", "58.46", "100"]]
SAFSIZ = [["Na2CO3", "0.1", "500", "105.99", "99.8"], ["CuSO4.5H2O", "0.2", "250", "249.69", "98.5"],
          ["glikoz", "0.5", "100", "180.156", "99.5"]]
SAFLIK = [["a", "1", "1000", "10", "100"], ["b", "1", "1000", "10", "100.0"], ["c", "1", "1000", "10", "100.00000000"],
          ["d", "1", "1000", "10", "99.99999999"], ["e", "1", "1000", "1", "0.00000001"]]
KUCUK = [["a", "0.00000001", "0.00000001", "0.00000001", "100"], ["b", "0.00000001", "1000", "1", "100"],
         ["c", "0.00000001", "500", "1", "100"], ["d", "0.00000001", "400", "1", "100"]]
BUYUK = [["a", "1", "1000", N, "100"], ["b", "1", "1000", N + ".4", "100"]]
KESIR8 = [["a", "0.12345678", "1000", "1", "100"], ["b", "1", "0.00000001", "100000000", "100"]]
YARI = [["a", "1", "500", "117", "100"], ["b", "1", "1000", "0.5", "100"], ["c", "1", "1000", "1", "40"]]
YARI_DEGIL = [["a", "1", "1000", "2.49999999", "100"], ["b", "1", "1000", "2.50000001", "100"],
              ["c", "1", "999.99999999", "2.5", "100"]]
TAM = [["a", "1", "1000", "40", "100"], ["b", "0.5", "1000", "1", "100"], ["c", "1", "1000", "1", "50"]]
DENETSIZ = [["NaCl", "0.5", "250", "58.44", "99.5", "", "abc"], ["NaOH", "1", "1000", "40.00", "100", "L-7", ""]]
ADLAR = [["5", "0.1", "100", "58.44", "100"]]
AYNI = [["KCl", "0.25", "50", "74.55", "98"], ["KCl", "0.25", "50", "74.55", "98"],
        ["NaCl", "0.5", "250", "58.44", "99.5"]]
TEK = [["NaCl", "0.5", "250", "58.44", "99.5"]]


def BOZ(sira, sutun, deger):
    """TEK satırının kopyasında bir hücreyi değiştirir."""
    satir = list(TEK[0])
    satir[C.index(sutun)] = deger
    return [list(TEK[0]), satir] if sira else [satir]


VEKTORLER = [
    {"id": "ornek-reagents", "case": "typical",
     "covers": ["exact-padding", "half-up-tie", "impure-reagent", "pure-reagent"], "oracle": "ornek-reagents",
     "input": SP(ORNEK1, 4), "expected": SONUC(CO, EK(ORNEK1, ["7.3417", "40.0000", "2.9419", "0.9509"]))},
    {"id": "ornek-decimals-zero", "case": "typical", "covers": ["decimals-range", "pure-reagent"],
     "oracle": "ornek-decimals-zero",
     "input": SP(ORNEK2, 0), "expected": SONUC(CO, EK(ORNEK2, ["58", "15"]))},
    {"id": "impure-series", "case": "typical", "covers": ["impure-reagent"], "oracle": "impure-series",
     "input": SP(SAFSIZ, 3), "expected": SONUC(CO, EK(SAFSIZ, ["5.310", "12.675", "9.053"]))},
    # sınırlar
    {"id": "purity-range", "case": "boundary", "covers": ["purity-range"], "oracle": "purity-range",
     "input": SP(SAFLIK, 2),
     "expected": SONUC(CO, EK(SAFLIK, ["10.00", "10.00", "10.00", "10.00", "10000000000.00"]))},
    {"id": "purity-over-hundred", "case": "invalid", "covers": ["purity-range"], "oracle": "sozlesme",
     "input": SP(BOZ(1, "saflik", "100.00000001"), 2)},
    {"id": "purity-zero", "case": "invalid", "covers": ["purity-range"], "oracle": "sozlesme",
     "input": SP(BOZ(0, "saflik", "0"), 2)},
    {"id": "purity-negative-zero", "case": "invalid", "covers": ["purity-range"], "oracle": "sozlesme",
     "input": SP(BOZ(1, "saflik", "-0"), 2)},
    {"id": "positive-tiny", "case": "boundary", "covers": ["half-up-tie", "positive-inputs", "zero-rounded-result"],
     "oracle": "positive-inputs",
     "input": SP(KUCUK, 8),
     "expected": SONUC(CO, EK(KUCUK, ["0.00000000", "0.00000001", "0.00000001", "0.00000000"]))},
    {"id": "molarity-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": SP(BOZ(1, "M", "0"), 2)},
    {"id": "molarity-negative", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": SP(BOZ(0, "M", "-0.1"), 2)},
    {"id": "volume-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": SP(BOZ(1, "V_mL", "0"), 2)},
    {"id": "molar-mass-negative-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": SP(BOZ(0, "MW", "-0"), 2)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": SP([ORNEK1[0], ORNEK1[2], ORNEK1[3]], 8),
     "expected": SONUC(CO, EK([ORNEK1[0], ORNEK1[2], ORNEK1[3]], ["7.34170854", "2.94185000", "0.95089286"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SP(TEK, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SP(TEK, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SP(TEK, "4")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SP(TEK, True)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": SP(BUYUK, 0), "expected": SONUC(CO, EK(BUYUK, [N, N]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": SP([["a", "2", "1000", N, "100"]], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": SP([["a", "1", "1000", N + ".5", "100"]], 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": SP(KESIR8, 8), "expected": SONUC(CO, EK(KESIR8, ["0.12345678", "0.00100000"]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": SP(BOZ(1, "V_mL", "250.000000001"), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SP([], 2), "expected": SONUC(CO, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": SP([], 9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SP([], 2, saflik="purity")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": SP(YARI, 0), "expected": SONUC(CO, EK(YARI, ["59", "1", "3"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": SP(YARI_DEGIL, 0), "expected": SONUC(CO, EK(YARI_DEGIL, ["2", "3", "2"]))},
    {"id": "exact-padding", "case": "edge", "covers": ["exact-padding"], "oracle": "exact-padding",
     "input": SP(TAM, 3), "expected": SONUC(CO, EK(TAM, ["40.000", "0.500", "2.000"]))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": SP(DENETSIZ, 2, sutunlar=C + ["lot", "not"]),
     "expected": SONUC(C + ["lot", "not", "tartim_g"], EK(DENETSIZ, ["7.34", "40.00"]))},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": SP(ADLAR, 2, sutunlar=["M", "m", "V", "MW", " "], molarite="m", hacim="V", saflik=" ", cikis="M "),
     "expected": SONUC(["M", "m", "V", "MW", " ", "M "], EK(ADLAR, ["0.58"]))},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": SP(TEK, 2, molarite="m")},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": SP(AYNI, 1), "expected": SONUC(CO, EK(AYNI, ["1.0", "1.0", "7.3"]))},
    # önkoşullar ve şema
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme", "input": SP(TEK, 2, saflik="M")},
    {"id": "same-volume-molar-mass", "case": "invalid", "oracle": "sozlesme",
     "input": SP(TEK, 2, mol_kutlesi="V_mL")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": SP(TEK, 2, cikis="madde")},
    {"id": "purity-percent-sign", "case": "invalid", "oracle": "sozlesme", "input": SP(BOZ(0, "saflik", "%99"), 2)},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": SP(BOZ(1, "MW", ""), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**SP(TEK, 2), "unit": "g"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in SP(TEK, 2).items() if k != "purity_column"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": SP([TEK[0], ["KCl", "0.25", "50", "74.55"]], 2)},
]
