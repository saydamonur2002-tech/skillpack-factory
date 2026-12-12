from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "molar-mass-from-formula"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Parse a chemical formula in each row and append its molar mass in g/mol from the embedded IUPAC 2021 "
            "abridged atomic weight table, rounded half-up. Use it for reagent and recipe mole calculations.")
GOVDE = (
    "Her satırda `formula_column` sütunundaki kimyasal formülü çözümler, gömülü atom ağırlığı tablosuyla mol "
    "kütlesini (g/mol) M = Σ n_E × A_E olarak kesin hesaplar ve `output_column` adıyla tablonun sonuna ekler. "
    "Atom ağırlıkları IUPAC/CIAAW 2021 kısaltılmış değerleridir (84 element: Z 1–83, Tc ve Pm hariç; Th, Pa, U); "
    "tabloda olmayan element girdiyi geçersiz yapar.\n\n"
    "Girdi: `table`, `formula_column`, `output_column`, `decimals` (0–8 JSON tam sayısı); başka alan yoktur.\n\n"
    "Formül dili: 1–200 Unicode kod noktası; element = büyük harf ve varsa ardından gelen küçük harf (açgözlü, tek "
    "harfe geri düşmez, harf duyarlı); sayı ve katsayı `[1-9][0-9]{0,5}` (1–999999, açgözlü okunur); gruplar `(`…`)` "
    "ve `[`…`]` iç içe, aynı türle kapanır, boş olamaz; grup ardındaki sayı içindeki bütün atomları çarpar. Hidrat "
    "ayracı `·` (U+00B7), `.` ya da `*` yalnız en üst düzeyde; ardından gelen isteğe bağlı katsayı bir sonraki "
    "ayraca kadar bütün kısmı çarpar. Formül rakamla ya da ayraçla başlayamaz, ayraçla bitemez; yük, izotop, faz "
    "eki, kısaltma, Unicode alt simge ve boşluk desteklenmez. Kırpma ve harf dönüşümü yapılmaz.\n\n"
    "Yazım: M, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi "
    "geçersizdir.\n\n"
    "Önkoşullar: `formula_column` tabloda var; `output_column` tabloda yok; her satır başlık genişliğinde; formül "
    "hücresi boş, başı/sonu boşluklu ya da kurala aykırıysa bütün girdi INVALID_INPUT. Diğer sütunlar denetlenmez "
    "ve aynen taşınır; satır sırası ve sayısı değişmez. Satırsız tablo: yalnız sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "formula_column", "output_column", "decimals"],
    "description": "Tablo, formül sütununun adı, yeni mol kütlesi sütununun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "formula_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["hydrate-adduct", "nested-groups", "simple-formula"]
SINIRLAR = ["count-digits", "decimals-range", "element-table-edges", "formula-length", "integer-digits-max",
            "no-rows"]
UCLAR = ["case-sensitivity", "deep-nesting", "duplicate-rows", "explicit-one", "greedy-symbol", "half-up-tie",
         "repeated-element", "separator-variants", "whitespace-names"]
KAPSAM = {
    "simple-formula": "Grupsuz formüller (H2O, NaCl, C6H12O6, CO2, NH3); diğer sütunun hücreleri denetlenmez.",
    "nested-groups": "Yuvarlak ve köşeli gruplar, iç içe çarpanlar (K4[Fe(CN)6], [Co(NH3)6]Cl3, Ca3(PO4)2).",
    "hydrate-adduct": "Hidrat/katılma ayracı ve katsayı; birden çok ayraçlı şap (K2SO4·Al2(SO4)3·24H2O).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT, satırsız tabloda da.",
    "formula-length": "200 kod noktalı formül (`·` tek kod noktası) geçerli; 201 INVALID_INPUT.",
    "count-digits": "6 basamaklı sayı ve katsayı (999999) geçerli; 7 basamak ve `0` INVALID_INPUT.",
    "integer-digits-max": "Çarpanlarla 32 tam basamaklı mol kütlesi geçerli; 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; `decimals` yine denetlenir.",
    "element-table-edges": "Tablonun kenarları Mo, Ru (Tc'nin yanları), Nd, Sm (Pm'nin yanları), Bi, Th, Pa, U "
                           "geçerli; Tc ve Np INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 35.45 → 35.5, 106.35 → 106.4, 354.5 → 355; yarı olmayanlar en yakına.",
    "case-sensitivity": "`Co`/`CO`, `Hf`/`HF`, `Cs`/`CS`, `Sn`/`SN` farklı; küçük harfli `h2o` INVALID_INPUT.",
    "greedy-symbol": "Büyük harften sonraki küçük harf daima sembolün parçası: `Os` osmiyum; `No` tabloda yok, "
                     "N + O'ya geri düşmez, INVALID_INPUT.",
    "repeated-element": "Aynı elementin bütün geçişleri toplanır (CH3COOH, CH3CH2OH = C2H5OH).",
    "duplicate-rows": "Aynı formül iki satırda ayrı ayrı hesaplanır, tekilleştirilmez.",
    "explicit-one": "Açık `1` çarpanı ve katsayısı (`H1`, `Na1Cl1`, `CuSO4·1H2O`) yazılmamışla aynı.",
    "separator-variants": "`·`, `.`, `*` ayraçları aynı sonucu verir; benzer görünen `⋅` (U+22C5) INVALID_INPUT.",
    "deep-nesting": "Derin iç içe ve karışık gruplar: ((((H)))), [[[(H2)2]2]2], [([H])2]3.",
    "whitespace-names": "Yalnız boşluktan oluşan sütun adları olduğu gibi eşlenir.",
}
ORNEK_GECERLI = "simple-formula"
ORNEK_GECERSIZ = "leading-coefficient"
OGRETI = ("Formül soldan sağa okunur: her element sembolü açgözlü (büyük harf + küçük harf), her rakam dizisi bir "
          "bütün olarak sayıdır ve hemen önceki elementi ya da grubu çarpar; ayraçtan sonraki katsayı ayraçtan "
          "sonraki bütün kısmı çarpar. Atom sayıları kesin tam sayıdır; mol kütlesi tablodaki ondalık değerlerle "
          "kesin toplanır ve yalnız sonda bir kez `half_up` yuvarlanır. Tek bir kurala aykırı formül bütün girdiyi "
          "reddeder.")
KAYNAK = ("Mol kütlesi tanımı M = Σ n × A_r × M_u (M_u = 1 g/mol); atom ağırlıkları sözleşmedeki bağlayıcı tablo "
          "(IUPAC/CIAAW 2021 kısaltılmış değerleri; kamu malı karşılaştırma: NIST Atomic Weights and Isotopic "
          "Compositions). Beklenen sonuçlar beceri koşusundan önce elle bulundu: atom sayıları formülden elle "
          "sayıldı, toplamlar elle yapıldı; yalnız aritmetik denetimi için elle yazılmış atom sayılarıyla "
          "`fractions.Fraction` toplamı karşılaştırıldı (formül çözümleyici ya da beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce her elementin atom sayısı (iç içe çarpanların çarpımı) bulundu, sonra sözleşme tablosundaki
ağırlıklarla kesin toplam alındı, en sonda `decimals` basamağına `half_up` yuvarlandı. Kullanılan ağırlıklar:
H 1.0080, C 12.011, N 14.007, O 15.999, F 18.998, Na 22.990, Mg 24.305, Al 26.982, P 30.974, S 32.06, Cl 35.45,
K 39.098, Ca 40.078, Fe 55.845, Co 58.933, Cu 63.546, Mo 95.95, Ru 101.07, Sn 118.71, Cs 132.91, Nd 144.24,
Sm 150.36, Hf 178.49, Os 190.23, Bi 208.98, Pa 231.04, Th 232.04, U 238.03.

Sözleşmenin sessiz kaldığı nokta bulunmadı. Sınanamayan tek nokta: `decimals` için `2.0` (JSON kesirli sayı)
vektör dosyasında JCS kanonikleştirmesiyle `2` olarak yazıldığından vektörle ifade edilemez; yazılmadı.

## simple-formula
decimals 2. H2O: 2.016 + 15.999 = 18.015 → 18.02 (tam yarı). NaCl: 22.990 + 35.45 = 58.44.
C6H12O6: 72.066 + 12.096 + 95.994 = 180.156 → 180.16. CO2: 12.011 + 31.998 = 44.009 → 44.01.
NH3: 14.007 + 3.024 = 17.031 → 17.03. `not` sütunundaki ``, `x y`, `-`, `12,5`, ` ` denetlenmez, aynen taşınır.

## nested-groups
decimals 3. Ca(OH)2: Ca 1, O 2, H 2 → 40.078 + 31.998 + 2.016 = 74.092.
K4[Fe(CN)6]: K 4, Fe 1, C 6, N 6 → 156.392 + 55.845 + 72.066 + 84.042 = 368.345.
Al2(SO4)3: Al 2, S 3, O 12 → 53.964 + 96.18 + 191.988 = 342.132.
Ca3(PO4)2: Ca 3, P 2, O 8 → 120.234 + 61.948 + 127.992 = 310.174.
[Co(NH3)6]Cl3: Co 1, N 6, H 18, Cl 3 → 58.933 + 84.042 + 18.144 + 106.35 = 267.469.
(NH4)2SO4: N 2, H 8, S 1, O 4 → 28.014 + 8.064 + 32.06 + 63.996 = 132.134.

## hydrate-adduct
decimals 2. CuSO4·5H2O: Cu 1, S 1, O 4 + 5 = 9, H 10 → 63.546 + 32.06 + 143.991 + 10.080 = 249.677 → 249.68.
Mg(NO3)2.6H2O: Mg 1, N 2, O 6 + 6 = 12, H 12 → 24.305 + 28.014 + 191.988 + 12.096 = 256.403 → 256.40.
MgSO4*7H2O: Mg 1, S 1, O 4 + 7 = 11, H 14 → 24.305 + 32.06 + 175.989 + 14.112 = 246.466 → 246.47.
KAl(SO4)2·12H2O: K 1, Al 1, S 2, O 8 + 12 = 20, H 24 → 39.098 + 26.982 + 64.12 + 319.98 + 24.192 = 474.372 → 474.37.
K2SO4·Al2(SO4)3·24H2O: katsayı 24 yalnız son kısmı çarpar. K 2, S 1 + 3 = 4, O 4 + 12 + 24 = 40, Al 2, H 48 →
78.196 + 128.24 + 639.96 + 53.964 + 48.384 = 948.744 → 948.74.

## decimals-range
decimals 0: C6H12O6 180.156 → 180; H2O 18.015 → 18; NaCl 58.44 → 58; HCl 1.008 + 35.45 = 36.458 → 36;
Cl10 = 354.5 → tam yarı → 355. Nokta yazılmaz.
decimals 8: H2O → 18.01500000; Cl → 35.45000000; K4[Fe(CN)6] → 368.34500000.
decimals 9, -1 → INVALID_INPUT; satırsız tabloda decimals 9 → INVALID_INPUT.

## formula-length
decimals 3. 200 × `H` (200 kod noktası): H 200 → 201.600. 190 × `H` + `·` + 9 × `H` (190 + 1 + 9 = 200 kod
noktası; `·` UTF-8'de iki bayt ama tek kod noktası): H 199 → 200.592. 201 × `H` → INVALID_INPUT.

## count-digits
decimals 3. H999999: 999999 × 1.008 = 1007998.992. O·999999H: 15.999 + 1007998.992 = 1008014.991.
H1 → 1.008. H1234567 (7 basamak) → INVALID_INPUT. H0 → INVALID_INPUT.

## integer-digits-max
999999^5 = (10^6 − 1)^5 = 999995000009999990000004999999 (30 basamak).
`(((((H999999)999999)999999)999999)999999)50`: H = 50 × 999999^5; M = 50.4 × 999999^5 =
50399748000503999496000251999949.6 → decimals 0 → 50399748000503999496000251999950 (32 basamak).
Aynı formül `...)100`: M = 100799496001007998992000503999899.2 → 33 tam basamak → INVALID_INPUT.

## no-rows
columns [formul, not], rows [] → columns [formul, not, M], rows []. decimals 9 ile → INVALID_INPUT.

## element-table-edges
decimals 2. Mo 95.95, Ru 101.07, Nd 144.24, Sm 150.36, Bi 208.98, Th 232.04, Pa 231.04, U 238.03.
UO2(NO3)2·6H2O: U 1, O 2 + 6 + 6 = 14, N 2, H 12 → 238.03 + 223.986 + 28.014 + 12.096 = 502.126 → 502.13.
Tc2O7 (Tc tabloda yok) ve NpO2 (Z 93) → INVALID_INPUT.

## half-up-tie
decimals 1. Cl 35.45 → 35.5 (tam yarı); Cl3 106.35 → 106.4 (tam yarı); HCl 36.458 → 36.5; H2O 18.015 → 18.0;
K4[Fe(CN)6] 368.345 → 368.3 (yalnız 0.045 kesilir, yarının altında).

## case-sensitivity
decimals 3. Co 58.933; CO 12.011 + 15.999 = 28.010; Hf 178.490; HF 1.008 + 18.998 = 20.006; Cs 132.910;
CS 12.011 + 32.06 = 44.071; Sn 118.710; SN 32.06 + 14.007 = 46.067. `h2o` → INVALID_INPUT.

## greedy-symbol
decimals 3. NO 14.007 + 15.999 = 30.006; Os 190.230; OS 15.999 + 32.06 = 48.059. `No`: N'den sonraki küçük
`o` sembolün parçasıdır; `No` tabloda yok → INVALID_INPUT (N + O'ya geri düşülmez).

## repeated-element ve duplicate-rows
decimals 3. CH3COOH: C 2, H 4, O 2 → 24.022 + 4.032 + 31.998 = 60.052. C2H5OH: C 2, H 6, O 1 → 24.022 + 6.048 +
15.999 = 46.069. CH3CH2OH aynı sayılar → 46.069. Dördüncü satır yine CH3COOH → 60.052 (ayrı satır).

## explicit-one
decimals 3. H1 1.008; Na1Cl1 58.440; Ca1(O1H1)2 74.092; CuSO4·1H2O: Cu 1, S 1, O 5, H 2 → 63.546 + 32.06 +
79.995 + 2.016 = 177.617.

## separator-variants
decimals 3. CuSO4·5H2O, CuSO4.5H2O, CuSO4*5H2O ve [Cu(H2O)4]SO4·H2O (Cu 1, H 8 + 2 = 10, O 4 + 4 + 1 = 9, S 1)
hepsi 249.677. CuSO4⋅5H2O (U+22C5) → INVALID_INPUT.

## deep-nesting
decimals 3. ((((H)))) → H 1 → 1.008. [[[(H2)2]2]2] → H 2 × 2 × 2 × 2 = 16 → 16.128. [([H])2]3 → H 1 × 2 × 3 = 6
→ 6.048.

## whitespace-names
Sütunlar ` ` (formül) ve `f`; `output_column` `  `. decimals 2: H2O → 18.02.

## Geçersiz girdiler
Boş formül hücresi, `H2O ` (sonda boşluk), `2H2O` (rakamla başlar), `Ca(OH2` (kapanmamış), `(H2O]` (tür
uyuşmaz), `Ca()2` (boş grup), `(CuSO4·H2O)2` (ayraç grup içinde), `Fe+3` (yük), var olan `output_column`, fazla
alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def MM(satirlar, ondalik, sutunlar=("formul",), formul="formul", cikis="M"):
    return {"table": T(list(sutunlar), satirlar), "formula_column": formul, "output_column": cikis,
            "decimals": ondalik}


def TEK(formuller):
    return [[f] for f in formuller]


def BASARI(formuller, ondalik, sonuclar):
    satirlar = TEK(formuller)
    return {"input": MM(satirlar, ondalik), "expected": SONUC(["formul", "M"], EK(satirlar, sonuclar))}


def GECERSIZ(kimlik, formuller, covers=(), ondalik=2):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme",
            "input": MM(TEK(formuller), ondalik)}


BASIT = [["S1", "H2O", ""], ["S2", "NaCl", "x y"], ["S3", "C6H12O6", "-"], ["S4", "CO2", "12,5"], ["S5", "NH3", " "]]
H200 = "H" * 200
H199 = "H" * 190 + "·" + "H" * 9
BUYUK = "(((((H999999)999999)999999)999999)999999)"
VEKTORLER = [
    {"id": "simple-formula", "case": "typical", "covers": ["simple-formula"], "oracle": "simple-formula",
     "input": MM(BASIT, 2, ["kod", "formul", "not"], cikis="mol_kutlesi"),
     "expected": SONUC(["kod", "formul", "not", "mol_kutlesi"],
                       EK(BASIT, ["18.02", "58.44", "180.16", "44.01", "17.03"]))},
    {"id": "nested-groups", "case": "typical", "covers": ["nested-groups"], "oracle": "nested-groups",
     **BASARI(["Ca(OH)2", "K4[Fe(CN)6]", "Al2(SO4)3", "Ca3(PO4)2", "[Co(NH3)6]Cl3", "(NH4)2SO4"], 3,
              ["74.092", "368.345", "342.132", "310.174", "267.469", "132.134"])},
    {"id": "hydrate-adduct", "case": "typical", "covers": ["hydrate-adduct"], "oracle": "hydrate-adduct",
     **BASARI(["CuSO4·5H2O", "Mg(NO3)2.6H2O", "MgSO4*7H2O", "KAl(SO4)2·12H2O", "K2SO4·Al2(SO4)3·24H2O"], 2,
              ["249.68", "256.40", "246.47", "474.37", "948.74"])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     **BASARI(["C6H12O6", "H2O", "NaCl", "HCl", "Cl10"], 0, ["180", "18", "58", "36", "355"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     **BASARI(["H2O", "Cl", "K4[Fe(CN)6]"], 8, ["18.01500000", "35.45000000", "368.34500000"])},
    GECERSIZ("decimals-nine", ["H2O"], ["decimals-range"], 9),
    GECERSIZ("decimals-negative", ["H2O"], ["decimals-range"], -1),
    {"id": "formula-length-max", "case": "boundary", "covers": ["formula-length"], "oracle": "formula-length",
     **BASARI([H200, H199], 3, ["201.600", "200.592"])},
    GECERSIZ("formula-length-over", ["H2O", "H" * 201], ["formula-length"]),
    {"id": "count-six-digits", "case": "boundary", "covers": ["count-digits"], "oracle": "count-digits",
     **BASARI(["H999999", "O·999999H", "H1"], 3, ["1007998.992", "1008014.991", "1.008"])},
    GECERSIZ("count-seven-digits", ["H1234567"], ["count-digits"]),
    GECERSIZ("count-zero", ["H2O", "H0"], ["count-digits"]),
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     **BASARI([BUYUK + "50"], 0, ["50399748000503999496000251999950"])},
    GECERSIZ("integer-digits-over", [BUYUK + "100"], ["integer-digits-max"], 0),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": MM([], 2, ["formul", "not"]), "expected": SONUC(["formul", "not", "M"], [])},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": MM([], 9, ["formul", "not"])},
    {"id": "element-table-edges", "case": "boundary", "covers": ["element-table-edges"],
     "oracle": "element-table-edges",
     **BASARI(["Mo", "Ru", "Nd", "Sm", "Bi", "Th", "Pa", "U", "UO2(NO3)2·6H2O"], 2,
              ["95.95", "101.07", "144.24", "150.36", "208.98", "232.04", "231.04", "238.03", "502.13"])},
    GECERSIZ("element-technetium", ["H2O", "Tc2O7"], ["element-table-edges"]),
    GECERSIZ("element-neptunium", ["NpO2"], ["element-table-edges"]),
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     **BASARI(["Cl", "Cl3", "HCl", "H2O", "K4[Fe(CN)6]"], 1, ["35.5", "106.4", "36.5", "18.0", "368.3"])},
    {"id": "case-sensitivity", "case": "edge", "covers": ["case-sensitivity"], "oracle": "case-sensitivity",
     **BASARI(["Co", "CO", "Hf", "HF", "Cs", "CS", "Sn", "SN"], 3,
              ["58.933", "28.010", "178.490", "20.006", "132.910", "44.071", "118.710", "46.067"])},
    GECERSIZ("lowercase-formula", ["h2o"], ["case-sensitivity"]),
    {"id": "greedy-symbol", "case": "edge", "covers": ["greedy-symbol"], "oracle": "greedy-symbol",
     **BASARI(["NO", "Os", "OS"], 3, ["30.006", "190.230", "48.059"])},
    GECERSIZ("greedy-no-fallback", ["NO", "No"], ["greedy-symbol"]),
    {"id": "repeated-element", "case": "edge", "covers": ["duplicate-rows", "repeated-element"],
     "oracle": "repeated-element",
     **BASARI(["CH3COOH", "C2H5OH", "CH3CH2OH", "CH3COOH"], 3, ["60.052", "46.069", "46.069", "60.052"])},
    {"id": "explicit-one", "case": "edge", "covers": ["explicit-one"], "oracle": "explicit-one",
     **BASARI(["H1", "Na1Cl1", "Ca1(O1H1)2", "CuSO4·1H2O"], 3, ["1.008", "58.440", "74.092", "177.617"])},
    {"id": "separator-variants", "case": "edge", "covers": ["separator-variants"], "oracle": "separator-variants",
     **BASARI(["CuSO4·5H2O", "CuSO4.5H2O", "CuSO4*5H2O", "[Cu(H2O)4]SO4·H2O"], 3,
              ["249.677", "249.677", "249.677", "249.677"])},
    GECERSIZ("separator-lookalike", ["CuSO4⋅5H2O"], ["separator-variants"]),
    {"id": "deep-nesting", "case": "edge", "covers": ["deep-nesting"], "oracle": "deep-nesting",
     **BASARI(["((((H))))", "[[[(H2)2]2]2]", "[([H])2]3"], 3, ["1.008", "16.128", "6.048"])},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": MM([["H2O", "a"]], 2, [" ", "f"], " ", "  "),
     "expected": SONUC([" ", "f", "  "], [["H2O", "a", "18.02"]])},
    # önkoşullar ve şema
    GECERSIZ("empty-cell", ["H2O", ""]),
    GECERSIZ("trailing-space", ["H2O "]),
    GECERSIZ("leading-coefficient", ["2H2O"]),
    GECERSIZ("unclosed-group", ["Ca(OH2"]),
    GECERSIZ("mismatched-group", ["(H2O]"]),
    GECERSIZ("empty-group", ["Ca()2"]),
    GECERSIZ("separator-in-group", ["(CuSO4·H2O)2"], ["separator-variants"]),
    GECERSIZ("charge-sign", ["Fe+3"]),
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": MM([["H2O", ""]], 2, ["formul", "not"], cikis="not")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**MM(TEK(["H2O"]), 2), "rounding": "half_up"}},
]
