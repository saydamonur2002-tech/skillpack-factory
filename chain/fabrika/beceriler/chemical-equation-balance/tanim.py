from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "chemical-equation-balance"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Balance an uncoefficiented chemical equation in each row by atom conservation with exact rational "
            "null-space algebra and append the balanced equation with the smallest positive integer coefficients.")
GOVDE = (
    "Her satırda `equation_column` sütunundaki katsayısız tepkime denkleminin katsayılarını atom korunumundan "
    "bulur: her element için Σ (giren katsayı × atom sayısı) = Σ (ürün katsayı × atom sayısı) homojen sistemi "
    "kesin kesirle çözülür ve sonuç, ortak böleni 1 olan en küçük pozitif tam sayı katsayılarıdır. Denkleştirilmiş "
    "denklem `output_column` adıyla tablonun sonuna eklenir.\n\n"
    "Girdi: `table`, `equation_column`, `output_column`; başka alan yoktur.\n\n"
    "Denklem metni: 1–1000 Unicode kod noktası; tam olarak bir ok (`->`, `=` ya da `→`), okun dışında `-`, `>`, "
    "`=`, `→` yok. Taraflar `+` ile türlere bölünür; her türün başındaki/sonundaki U+0020 atılır; boş tür, tür "
    "içinde boşluk, başka boşluk karakteri (sekme vb.), rakamla başlayan tür (girdi katsayısı) ve aynı tür "
    "yazımının iki kez geçmesi geçersizdir. Her tarafta en az bir tür. Tür formül dili molar-mass-from-formula ile "
    "aynıdır (gruplar, `·`/`.`/`*` ayracı, sayı 1–999999), element kümesi IUPAC'ın 118 sembolüdür, harf duyarlı.\n\n"
    "Çözüm uzayı boyutu 0 ya da ≥ 2 ise, ya da tek taban vektöründe sıfır ya da karışık işaretli bileşen varsa "
    "girdi geçersizdir. Bir katsayı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: türler girdideki sırayla ve kırpılmış yazımlarıyla; 1 olmayan katsayı türün hemen önüne boşluksuz; "
    "aynı taraftaki türler `\" + \"`, taraflar girdideki ok ne olursa olsun `\" -> \"` ile birleşir. Diğer "
    "sütunlar denetlenmez ve aynen taşınır; satır sırası değişmez. Tek bir kurala aykırı ya da çözümsüz denklem "
    "bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "equation_column", "output_column"],
    "description": "Tablo, katsayısız denklem sütununun adı ve denkleştirilmiş denklem için yeni sütun adı.",
    "properties": {"table": TABLO, "equation_column": SUTUN_ADI, "output_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["groups-hydrates", "multi-species", "simple-reaction"]
SINIRLAR = ["coefficient-digits-max", "count-digits", "equation-length", "no-rows", "null-space-dimension",
            "species-per-side"]
UCLAR = ["arrow-variants", "case-sensitivity", "duplicate-species", "element-list", "group-prefix",
         "hydrate-prefix", "large-coefficients", "same-composition", "spacing-normalization"]
KAPSAM = {
    "simple-reaction": "İki-üç türlü tepkimeler (H2 + O2, N2 + H2, CH4 yanması, Na + Cl2, O2 → O3); `no` sütunu "
                       "denetlenmez.",
    "multi-species": "Beş-altı türlü tepkimeler: KMnO4 + HCl, oktan yanması, Fe2O3 + CO, Cu + HNO3.",
    "groups-hydrates": "Gruplu ve hidratlı türler: (NH4)2SO4, Ca3(PO4)2, CuSO4·5H2O, Na2CO3.10H2O, [Cu(NH3)4]SO4.",
    "equation-length": "1000 kod noktalı hücre geçerli; 1001 INVALID_INPUT.",
    "count-digits": "Tür içindeki 6 basamaklı sayı (999999) geçerli; 7 basamak INVALID_INPUT.",
    "coefficient-digits-max": "32 basamaklı katsayı geçerli; 33 basamaklı katsayı INVALID_INPUT.",
    "species-per-side": "Her tarafta tek tür yeterli; boş giren tarafı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir.",
    "null-space-dimension": "Çözüm uzayı tam 1 boyutlu ve pozitif: geçerli (tür sayısı element sayısını aşsa da); "
                            "boyut 0, boyut 2, sıfır katsayı ve karışık işaret INVALID_INPUT.",
    "arrow-variants": "`->`, `=`, `→` okları aynı sonucu verir; çıkışta hep `\" -> \"`.",
    "spacing-normalization": "Boşluksuz yazım, fazla U+0020 ve hücre başı/sonu boşlukları türlerden kırpılır; "
                             "çıkış `\" + \"` ve `\" -> \"` ile.",
    "group-prefix": "Grupla başlayan ya da grup içeren türün önüne katsayı: `2(NH4)3PO4`, `2Al(OH)3`.",
    "hydrate-prefix": "Hidrat türünün önüne katsayı bütün yazımın önüne gelir: `3CuSO4·5H2O`.",
    "same-composition": "Aynı bileşimi farklı yazan türler (`H2O` / `OH2`) ayrı türdür ve denkleşir.",
    "case-sensitivity": "`Co` kobalt, `CO` karbon + oksijen; küçük harfli `h2 + o2 -> h2o` INVALID_INPUT.",
    "element-list": "118 sembolün hepsi geçerli (Tc, Np, Og); listede olmayan `D` INVALID_INPUT.",
    "duplicate-species": "Aynı tür yazımı aynı tarafta ya da iki tarafta iki kez: INVALID_INPUT.",
    "large-coefficients": "Dokuz türlü, sekiz elementli tepkime üç basamaklı katsayılarla tek çözüm verir.",
}
ORNEK_GECERLI = "simple-reaction"
ORNEK_GECERSIZ = "null-space-zero"
OGRETI = ("Her element bir denklem, her tür bir bilinmeyendir; girenler artı, ürünler eksi işaretle yazılır. Çözüm "
          "uzayı tam bir boyutluysa ve taban vektörünün bütün bileşenleri aynı işaretliyse, paydalar temizlenip "
          "ortak bölen atılarak tek en küçük pozitif tam sayı katsayıları bulunur. Çözümsüz, çok çözümlü ya da "
          "sıfır katsayılı denklem bütün girdiyi reddeder. Katsayı 1 yazılmaz.")
KAYNAK = ("Kütlenin korunumu ve matris yöntemiyle denkleştirme (G. R. Blakley, J. Chem. Educ. 59 (1982) 728; "
          "yalnız yöntem tanımı). Beklenen katsayılar beceri koşusundan önce elle, element denklemlerinden yerine "
          "koyarak bulundu. Yalnız aritmetik denetimi için elle sayılmış atom matrisleri üzerinde A·x = 0, ebob = 1 "
          "ve rütbe (çözüm uzayı boyutu) `fractions.Fraction` ile ayrıca denetlendi (formül çözümleyici ya da "
          "beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: türler a, b, c, … (girenler sonra ürünler, soldan sağa); her element için giren tarafı = ürün
tarafı denklemi yazıldı, bir katsayı sabitlenip diğerleri yerine koyarak bulundu, paydalar temizlendi, ortak
bölen atıldı. Çözüm uzayı boyutu, elle sayılmış atom matrisinin rütbesinden (tür sayısı − rütbe) bulundu.

Sözleşmenin sessiz kaldığı nokta bulunmadı. Not: `NaCl -> Na + Cl2 + K` örneğinde K yalnız bir türde geçtiği
için K satırı o türün katsayısını 0'a zorlar (çözüm uzayı 1 boyutlu, bileşenlerden biri 0); sözleşmenin
"sıfır katsayı" maddesiyle geçersizdir.

## simple-reaction
H2 + O2 -> H2O: H 2a = 2c; O 2b = c → (2, 1, 2) → `2H2 + O2 -> 2H2O`.
N2 + H2 -> NH3: N 2a = c; H 2b = 3c → c = 2: a = 1, b = 3 → `N2 + 3H2 -> 2NH3`.
CH4 + O2 -> CO2 + H2O: C a = c; H 4a = 2d; O 2b = 2c + d → a = 1: c = 1, d = 2, b = 2 → `CH4 + 2O2 -> CO2 + 2H2O`.
Na + Cl2 -> NaCl: Na a = c; Cl 2b = c → (2, 1, 2) → `2Na + Cl2 -> 2NaCl`.
O2 -> O3: 2a = 3b → (3, 2) → `3O2 -> 2O3`.

## multi-species
KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2: K a = c; Mn a = d; O 4a = e; H b = 2e; Cl b = c + 2d + 2f. a = 2: c 2,
d 2, e 8, b 16, 16 = 2 + 4 + 2f → f 5 → (2, 16, 2, 2, 8, 5).
C8H18 + O2 -> CO2 + H2O: C 8a = c; H 18a = 2d; O 2b = 2c + d. a = 2: c 16, d 18, 2b = 50 → b 25 → (2, 25, 16, 18).
Fe2O3 + CO -> Fe + CO2: Fe 2a = c; C b = d; O 3a + b = 2d → a = 1: c 2, 3 + b = 2b → b 3, d 3 → (1, 3, 2, 3).
Cu + HNO3 -> Cu(NO3)2 + NO + H2O: Cu a = c; H b = 2e; N b = 2c + d; O 3b = 6c + d + e. a = 3: c 3; b = 6 + d;
3b = 18 + d + b/2 → 2.5b = 18 + d = 18 + b − 6 → 1.5b = 12 → b 8, d 2, e 4 → (3, 8, 3, 2, 4).

## groups-hydrates
(NH4)2SO4 + NaOH -> Na2SO4 + NH3 + H2O: (NH4)2SO4 = N 2, H 8, S 1, O 4. S a = c; Na b = 2c; N 2a = d;
H 8a + b = 3d + 2e → a = 1: c 1, b 2, d 2, e 2 (O: 4 + 2 = 4 + 2) → (1, 2, 1, 2, 2).
Ca3(PO4)2 + H2SO4 -> CaSO4 + H3PO4: Ca 3a = c; P 2a = d; S b = c; H 2b = 3d → a = 1: c 3, d 2, b 3 (O: 8 + 12 =
12 + 8) → (1, 3, 3, 2).
CuSO4·5H2O -> CuSO4 + H2O: Cu 1, S 1, O 9, H 10 → (1, 1, 5).
Na2CO3.10H2O -> Na2CO3 + H2O: Na 2, C 1, O 3 + 10 = 13, H 20 → (1, 1, 10).
[Cu(NH3)4]SO4 -> CuSO4 + NH3: Cu 1, N 4, H 12, S 1, O 4 → (1, 1, 4).

## equation-length
994 × `H` + ` -> H2` = 994 + 6 = 1000 kod noktası. H 994a = 2b → (1, 497) → çıkış `HHH…H -> 497H2` (çıkışın
uzunluk sınırı yok). 995 × `H` + ` -> H2` = 1001 kod noktası → INVALID_INPUT (uzunluk dışında geçerli olurdu).

## count-digits
H999999 -> H2: 999999a = 2b → (2, 999999) → `2H999999 -> 999999H2`. (H2)999999 -> H2: H 1999998a = 2b →
(1, 999999) → `(H2)999999 -> 999999H2`. H1000000 -> H2 (7 basamak) → INVALID_INPUT.

## coefficient-digits-max
999999^5 = 999995000009999990000004999999. Ürün `(((((H999999)999999)999999)999999)999999)100`: H = 100 ×
999999^5 = 99999500000999999000000499999900 (32 basamak). H -> ürün: a = 100 × 999999^5, b = 1 (ebob 1) →
`99999500000999999000000499999900H -> (((((H999999)999999)999999)999999)999999)100`.
Aynı yapı `...)1000`: a = 999995000009999990000004999999000 (33 basamak) → INVALID_INPUT.

## species-per-side
O2 -> O3 → `3O2 -> 2O3`; S8 -> S2: 8a = 2b → (1, 4) → `S8 -> 4S2`; P4 -> P2 → (1, 2) → `P4 -> 2P2`.
`-> H2O` (giren yok) → INVALID_INPUT.

## no-rows
columns [no, tepkime], rows [] → columns [no, tepkime, denk], rows [].

## null-space-dimension
H2O -> H2 + H2O2: üç tür, iki element; H 2a = 2b + 2c; O a = 2c → c = 1: a 2, b 1 → (2, 1, 1), rütbe 2, boyut 1
→ `2H2O -> H2 + H2O2`.
H2 -> O2: rütbe 2, boyut 0 → INVALID_INPUT. H2 + O2 -> H2O + H2O2: dört tür, rütbe 2, boyut 2 → INVALID_INPUT.
NaCl -> Na + Cl2 + K: K satırı K katsayısını 0'a zorlar → INVALID_INPUT. H2 + H2O -> O2: H 2a + 2b = 0, O b = 2c →
(−2, 2, 1) karışık işaret → INVALID_INPUT.

## arrow-variants
H2 + Cl2 (=, →, ->) HCl: H 2a = c; Cl 2b = c → (1, 1, 2) → üçünde de `H2 + Cl2 -> 2HCl`.

## spacing-normalization
`H2+O2->H2O` → `2H2 + O2 -> 2H2O`. `  N2+  H2 ->NH3  ` → türler `N2`, `H2`, `NH3` → `N2 + 3H2 -> 2NH3`.
`SO2 + O2→SO3`: S a = c; O 2a + 2b = 3c → (2, 1, 2) → `2SO2 + O2 -> 2SO3`.

## group-prefix
Al(OH)3 + H2SO4 -> Al2(SO4)3 + H2O: Al a = 2c; S b = 3c; H 3a + 2b = 2d → c = 1: a 2, b 3, d 6 (O: 6 + 12 = 12 + 6)
→ `2Al(OH)3 + 3H2SO4 -> Al2(SO4)3 + 6H2O`.
(NH4)3PO4 + Ca(OH)2 -> Ca3(PO4)2 + NH3 + H2O: P a = 2c; Ca b = 3c; N 3a = d; O 4a + 2b = 8c + e → c = 1: a 2,
b 3, d 6, e 6 (H: 24 + 6 = 18 + 12) → `2(NH4)3PO4 + 3Ca(OH)2 -> Ca3(PO4)2 + 6NH3 + 6H2O`.

## hydrate-prefix
CuSO4·5H2O + CuSO4 -> CuSO4·3H2O: Cu a + b = c; H 10a = 6c; O 9a + 4b = 7c → a = 3: c 5, b 2 (O: 27 + 8 = 35) →
`3CuSO4·5H2O + 2CuSO4 -> 5CuSO4·3H2O`. MgSO4*7H2O -> MgSO4 + H2O → (1, 1, 7) → `MgSO4*7H2O -> MgSO4 + 7H2O`.

## same-composition
H2O -> OH2 → (1, 1) → `H2O -> OH2`. C2H5OH -> CH3OCH3 (ikisi de C 2, H 6, O 1) → `C2H5OH -> CH3OCH3`.

## case-sensitivity
Co + O2 -> Co3O4: Co a = 3c; O 2b = 4c → (3, 2, 1) → `3Co + 2O2 -> Co3O4`. CO + O2 -> CO2: C a = c; O a + 2b =
2c → (2, 1, 2) → `2CO + O2 -> 2CO2`. Hf + F2 -> HfF4 → `Hf + 2F2 -> HfF4`. `h2 + o2 -> h2o` → INVALID_INPUT.

## element-list
Tc + O2 -> Tc2O7: Tc a = 2c; O 2b = 7c → (4, 7, 2). Og + F2 -> OgF4 → (1, 2, 1). Np + O2 -> NpO2 → (1, 1, 1).
D2 + O2 -> D2O → INVALID_INPUT.

## duplicate-species
H2 + H2 -> H4 (aynı taraf) ve H2 + O2 -> H2O + H2 (iki taraf) → INVALID_INPUT.

## large-coefficients
K4Fe(CN)6 + KMnO4 + H2SO4 -> KHSO4 + Fe2(SO4)3 + MnSO4 + HNO3 + CO2 + H2O; elementler K, Fe, C, N, Mn, S, O, H.
Fe: a = 2e; C: 6a = h; N: 6a = g; Mn: b = f; K: 4a + b = d; S: c = d + 3e + f; H: 2c = d + g + 2i;
O: 4b + 4c = 4d + 12e + 4f + 3g + 2h + i. a = 10: e 5, h 60, g 60; b = f; d = 40 + b; c = 40 + b + 15 + b =
55 + 2b; H: 110 + 4b = 40 + b + 60 + 2i → i = (10 + 3b)/2; O: 4b + 220 + 8b = 160 + 4b + 60 + 4b + 180 + 120 + i
→ 4b = 300 + i → 4b = 300 + 5 + 1.5b → b = 122, i = 188, d = 162, c = 299 →
(10, 122, 299, 162, 5, 122, 60, 60, 188); ebob 1; rütbe 8, boyut 1.

## Geçersiz girdiler
Boş hücre; `O3 = O2 = O` (iki ok); `H2 + O2 <-> H2O`; `H2 + + O2 -> H2O` (boş tür); `2H2 + O2 -> 2H2O` (girdi
katsayısı); `H 2 + O2 -> H2O` (tür içinde boşluk); sekme içeren hücre; `Fe+3 -> Fe` (yük); var olan
`output_column`; fazla alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def CE(satirlar, sutunlar=("tepkime",), denklem="tepkime", cikis="denk"):
    return {"table": T(list(sutunlar), satirlar), "equation_column": denklem, "output_column": cikis}


def BASARI(denklemler, sonuclar):
    satirlar = [[d] for d in denklemler]
    return {"input": CE(satirlar), "expected": SONUC(["tepkime", "denk"], EK(satirlar, sonuclar))}


def GECERSIZ(kimlik, denklemler, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme",
            "input": CE([[d] for d in denklemler])}


BASIT = [["1", "H2 + O2 -> H2O"], ["2", "N2 + H2 -> NH3"], ["3", "CH4 + O2 -> CO2 + H2O"], ["4", "Na + Cl2 -> NaCl"],
         ["", "O2 -> O3"]]
BUYUK = "(((((H999999)999999)999999)999999)999999)"
VEKTORLER = [
    {"id": "simple-reaction", "case": "typical", "covers": ["simple-reaction"], "oracle": "simple-reaction",
     "input": CE(BASIT, ["no", "tepkime"]),
     "expected": SONUC(["no", "tepkime", "denk"], EK(BASIT, ["2H2 + O2 -> 2H2O", "N2 + 3H2 -> 2NH3",
                                                             "CH4 + 2O2 -> CO2 + 2H2O", "2Na + Cl2 -> 2NaCl",
                                                             "3O2 -> 2O3"]))},
    {"id": "multi-species", "case": "typical", "covers": ["multi-species"], "oracle": "multi-species",
     **BASARI(["KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2", "C8H18 + O2 -> CO2 + H2O", "Fe2O3 + CO -> Fe + CO2",
               "Cu + HNO3 -> Cu(NO3)2 + NO + H2O"],
              ["2KMnO4 + 16HCl -> 2KCl + 2MnCl2 + 8H2O + 5Cl2", "2C8H18 + 25O2 -> 16CO2 + 18H2O",
               "Fe2O3 + 3CO -> 2Fe + 3CO2", "3Cu + 8HNO3 -> 3Cu(NO3)2 + 2NO + 4H2O"])},
    {"id": "groups-hydrates", "case": "typical", "covers": ["groups-hydrates"], "oracle": "groups-hydrates",
     **BASARI(["(NH4)2SO4 + NaOH -> Na2SO4 + NH3 + H2O", "Ca3(PO4)2 + H2SO4 -> CaSO4 + H3PO4",
               "CuSO4·5H2O -> CuSO4 + H2O", "Na2CO3.10H2O -> Na2CO3 + H2O", "[Cu(NH3)4]SO4 -> CuSO4 + NH3"],
              ["(NH4)2SO4 + 2NaOH -> Na2SO4 + 2NH3 + 2H2O", "Ca3(PO4)2 + 3H2SO4 -> 3CaSO4 + 2H3PO4",
               "CuSO4·5H2O -> CuSO4 + 5H2O", "Na2CO3.10H2O -> Na2CO3 + 10H2O",
               "[Cu(NH3)4]SO4 -> CuSO4 + 4NH3"])},
    # sınırlar
    {"id": "equation-length-max", "case": "boundary", "covers": ["equation-length"], "oracle": "equation-length",
     **BASARI(["H" * 994 + " -> H2"], ["H" * 994 + " -> 497H2"])},
    GECERSIZ("equation-length-over", ["H" * 995 + " -> H2"], ["equation-length"]),
    {"id": "count-six-digits", "case": "boundary", "covers": ["count-digits"], "oracle": "count-digits",
     **BASARI(["H999999 -> H2", "(H2)999999 -> H2"], ["2H999999 -> 999999H2", "(H2)999999 -> 999999H2"])},
    GECERSIZ("count-seven-digits", ["H1000000 -> H2"], ["count-digits"]),
    {"id": "coefficient-digits-max", "case": "boundary", "covers": ["coefficient-digits-max"],
     "oracle": "coefficient-digits-max",
     **BASARI(["H -> " + BUYUK + "100"], ["99999500000999999000000499999900H -> " + BUYUK + "100"])},
    GECERSIZ("coefficient-digits-over", ["H -> " + BUYUK + "1000"], ["coefficient-digits-max"]),
    {"id": "single-species-sides", "case": "boundary", "covers": ["species-per-side"], "oracle": "species-per-side",
     **BASARI(["O2 -> O3", "S8 -> S2", "P4 -> P2"], ["3O2 -> 2O3", "S8 -> 4S2", "P4 -> 2P2"])},
    GECERSIZ("missing-reactant", ["-> H2O"], ["species-per-side"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CE([], ["no", "tepkime"]), "expected": SONUC(["no", "tepkime", "denk"], [])},
    {"id": "null-space-one", "case": "boundary", "covers": ["null-space-dimension"], "oracle": "null-space-dimension",
     **BASARI(["H2O -> H2 + H2O2"], ["2H2O -> H2 + H2O2"])},
    GECERSIZ("null-space-zero", ["H2 + O2 -> H2O", "H2 -> O2"], ["null-space-dimension"]),
    GECERSIZ("null-space-two", ["H2 + O2 -> H2O + H2O2"], ["null-space-dimension"]),
    GECERSIZ("zero-coefficient", ["NaCl -> Na + Cl2 + K"], ["null-space-dimension"]),
    GECERSIZ("mixed-signs", ["H2 + H2O -> O2"], ["null-space-dimension"]),
    # uçlar
    {"id": "arrow-variants", "case": "edge", "covers": ["arrow-variants"], "oracle": "arrow-variants",
     **BASARI(["H2 + Cl2 = HCl", "H2 + Cl2 → HCl", "H2 + Cl2 -> HCl"],
              ["H2 + Cl2 -> 2HCl", "H2 + Cl2 -> 2HCl", "H2 + Cl2 -> 2HCl"])},
    {"id": "spacing-normalization", "case": "edge", "covers": ["arrow-variants", "spacing-normalization"],
     "oracle": "spacing-normalization",
     **BASARI(["H2+O2->H2O", "  N2+  H2 ->NH3  ", "SO2 + O2→SO3"],
              ["2H2 + O2 -> 2H2O", "N2 + 3H2 -> 2NH3", "2SO2 + O2 -> 2SO3"])},
    {"id": "group-prefix", "case": "edge", "covers": ["group-prefix"], "oracle": "group-prefix",
     **BASARI(["Al(OH)3 + H2SO4 -> Al2(SO4)3 + H2O", "(NH4)3PO4 + Ca(OH)2 -> Ca3(PO4)2 + NH3 + H2O"],
              ["2Al(OH)3 + 3H2SO4 -> Al2(SO4)3 + 6H2O", "2(NH4)3PO4 + 3Ca(OH)2 -> Ca3(PO4)2 + 6NH3 + 6H2O"])},
    {"id": "hydrate-prefix", "case": "edge", "covers": ["hydrate-prefix"], "oracle": "hydrate-prefix",
     **BASARI(["CuSO4·5H2O + CuSO4 -> CuSO4·3H2O", "MgSO4*7H2O -> MgSO4 + H2O"],
              ["3CuSO4·5H2O + 2CuSO4 -> 5CuSO4·3H2O", "MgSO4*7H2O -> MgSO4 + 7H2O"])},
    {"id": "same-composition", "case": "edge", "covers": ["same-composition"], "oracle": "same-composition",
     **BASARI(["H2O -> OH2", "C2H5OH -> CH3OCH3"], ["H2O -> OH2", "C2H5OH -> CH3OCH3"])},
    {"id": "case-sensitivity", "case": "edge", "covers": ["case-sensitivity"], "oracle": "case-sensitivity",
     **BASARI(["Co + O2 -> Co3O4", "CO + O2 -> CO2", "Hf + F2 -> HfF4"],
              ["3Co + 2O2 -> Co3O4", "2CO + O2 -> 2CO2", "Hf + 2F2 -> HfF4"])},
    GECERSIZ("lowercase-species", ["h2 + o2 -> h2o"], ["case-sensitivity"]),
    {"id": "element-list-edges", "case": "edge", "covers": ["element-list"], "oracle": "element-list",
     **BASARI(["Tc + O2 -> Tc2O7", "Og + F2 -> OgF4", "Np + O2 -> NpO2"],
              ["4Tc + 7O2 -> 2Tc2O7", "Og + 2F2 -> OgF4", "Np + O2 -> NpO2"])},
    GECERSIZ("element-not-listed", ["D2 + O2 -> D2O"], ["element-list"]),
    GECERSIZ("duplicate-species-same-side", ["H2 + H2 -> H4"], ["duplicate-species"]),
    GECERSIZ("duplicate-species-both-sides", ["H2 + O2 -> H2O + H2"], ["duplicate-species"]),
    {"id": "large-coefficients", "case": "edge", "covers": ["large-coefficients"], "oracle": "large-coefficients",
     **BASARI(["K4Fe(CN)6 + KMnO4 + H2SO4 -> KHSO4 + Fe2(SO4)3 + MnSO4 + HNO3 + CO2 + H2O"],
              ["10K4Fe(CN)6 + 122KMnO4 + 299H2SO4 -> 162KHSO4 + 5Fe2(SO4)3 + 122MnSO4 + 60HNO3 + 60CO2 + 188H2O"])},
    # önkoşullar ve şema
    GECERSIZ("empty-cell", ["H2 + O2 -> H2O", ""]),
    GECERSIZ("two-arrows", ["O3 = O2 = O"]),
    GECERSIZ("reversible-arrow", ["H2 + O2 <-> H2O"]),
    GECERSIZ("empty-species", ["H2 + + O2 -> H2O"]),
    GECERSIZ("leading-coefficient", ["2H2 + O2 -> 2H2O"]),
    GECERSIZ("inner-space", ["H 2 + O2 -> H2O"]),
    GECERSIZ("tab-character", ["H2 +\tO2 -> H2O"]),
    GECERSIZ("charge-sign", ["Fe+3 -> Fe"]),
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": CE([["1", "H2 + O2 -> H2O"]], ["no", "tepkime"], cikis="no")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**CE([["H2 + O2 -> H2O"]]), "decimals": 0}},
]
