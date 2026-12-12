from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "knitting-production-rate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute circular knitting machine fabric output in kg per hour from speed, feeders, needles, stitch "
            "length, yarn count (tex, Nm, Ne or denier) and efficiency, exactly, as a new column of the shared "
            "table. Use it for knitting capacity plans.")
GOVDE = (
    "Her satırda yuvarlak örme makinesinin devir (devir/dakika), sistem (besleyici) sayısı, iğne sayısı, ilmek "
    "boyu (mm), iplik numarası ve verimden (%) saatlik kumaş üretimini kg/saat olarak hesaplar ve "
    "`output_column` adlı tek yeni sütun olarak en sona ekler.\n\n"
    "Girdi: `table`, `rpm_column`, `feeders_column`, `needles_column`, `stitch_length_column`, `count_column`, "
    "`efficiency_column` (altı ad birbirinden farklı), `count_unit` (`tex`, `Nm`, `Ne` ya da `den`, harf duyarlı), "
    "`output_column` ve `decimals` (JSON tam sayısı 0–8); başka alan yoktur.\n\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). Devir, ilmek "
    "boyu ve numara > 0; sistem ve iğne sayısı tam sayı değerli ve > 0; verim 0 < verim ≤ 100.\n"
    "- Numaradan tex (g/1000 m): `tex` T = numara; `Nm` T = 1000 / numara; `den` T = numara / 9; `Ne` T = "
    "453592370 / (768096 × numara) (yarda 0.9144 m, libre 0.45359237 kg).\n"
    "- Üretim (kg/saat) = devir × 60 × sistem × iğne × ilmek boyu × (verim / 100) × T / 10^9.\n"
    "- Hesap kesin kesirle yapılır; sonuç bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Yuvarlanmış sonuç 32 "
    "tam basamağı aşarsa girdi geçersizdir.\n"
    "- Vardiya üretimi, fire ve kumaş eni kapsam dışıdır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda "
    "yoktur. Adı geçmeyen sütunlar denetlenmez. `count_unit` ve `decimals` satır olmasa da doğrulanır. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "rpm_column", "feeders_column", "needles_column", "stitch_length_column", "count_column",
                 "efficiency_column", "count_unit", "output_column", "decimals"],
    "description": "Makine tablosu, altı girdi sütununun adları, iplik numarası birimi, yeni sütun adı ve kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "rpm_column": SUTUN_ADI, "feeders_column": SUTUN_ADI, "needles_column": SUTUN_ADI,
        "stitch_length_column": SUTUN_ADI, "count_column": SUTUN_ADI, "efficiency_column": SUTUN_ADI,
        "count_unit": {"enum": ["tex", "Nm", "Ne", "den"]}, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["unit-den", "unit-ne", "unit-nm", "unit-tex"]
SINIRLAR = ["decimals-range", "efficiency-range", "fraction-digits-max", "integer-digits-max", "integer-valued",
            "no-rows", "positive-values"]
UCLAR = ["decimal-forms", "half-up-tie", "not-a-tie", "unit-exact-text", "untouched-columns", "zero-result"]
KAPSAM = {
    "unit-tex": "Numara doğrudan tex: sözleşme örneği (7.78) ve iki makine daha.",
    "unit-nm": "Nm: T = 1000 / Nm (34 ve 50 Nm).",
    "unit-ne": "Ne: T = 453592370 / (768096 × Ne); sonlu olmayan kesir, tek yuvarlama (Ne 30, 24, 40).",
    "unit-den": "Denye: T = den / 9 (150 ve 75 den).",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "efficiency-range": "Verim `100`, `100.00000000` ve `0.00000001` geçerli; `0`, `100.00000001` INVALID_INPUT.",
    "positive-values": "En küçük artı değerler (`0.00000001`, sistem 1, iğne 1) geçerli; devir `0` ya da `-0`, "
                       "ilmek boyu `0` INVALID_INPUT.",
    "integer-valued": "Sistem `90.0` ve iğne `2640.00000000` geçerli; sistem `90.5` ve iğne `1800.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; satırsızken de geçersiz `count_unit`, "
               "`decimals` 9 ve var olan `output_column` INVALID_INPUT.",
    "half-up-tie": "Kesin değer tam yarı: 2.5 → `3` (decimals 0), 0.125 → `0.13` (decimals 2).",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan 0.1249999998… → `0.12`, 0.1250000001… → `0.13`.",
    "zero-result": "Sıfıra yuvarlanan çok küçük üretim `0.00` ve `0.00000000` yazılır, eksi işaretsiz.",
    "decimal-forms": "`025`, `60.0`, `01800`, `3.00`, `020`, `080.000` sayısal değerleriyle hesaplanır; hücreler "
                     "olduğu gibi kalır.",
    "unit-exact-text": "`NE` ve `tex ` birim değildir: INVALID_INPUT.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, virgüllü ve metin hücreler denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "unit-tex"
ORNEK_GECERSIZ = "efficiency-zero"
OGRETI = ("Saatte örülen iplik uzunluğu devir × 60 × sistem × iğne × ilmek boyudur; verimle çarpılır ve iplik "
          "numarasının tex karşılığıyla (g/1000 m) kütleye çevrilir. Nm, Ne ve denye önce kesin kesirle tex'e "
          "dönüştürülür; ara adımlar yuvarlanmaz, sonuç yalnız sonda bir kez yarımda yukarı yuvarlanır.")
KAYNAK = ("Örme üretim tanımı (saatte tüketilen iplik uzunluğu × doğrusal yoğunluk); iplik numarası birimleri: tex = "
          "g/1000 m (ISO 1144 tanımı), Nm = m/g, denye = g/9000 m, Ne = 1 librede 840 yardalık çile sayısı; yarda = "
          "0.9144 m, libre = 0.45359237 kg (NIST SP 811). Beklenen değerler beceri koşusundan önce elle çarpılarak "
          "bulundu; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile sözleşmedeki formülün kesin "
          "değeri ve yuvarlama basamağındaki kalan ayrı bir küçük betikle karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce uzunluk = devir × 60 × sistem × iğne × ilmek boyu (mm/saat), sonra × verim / 100, × T
(g/1000 m), / 10^9 (kg/saat). Kesin değer `decimals` basamağında kalanın yarıyla karşılaştırılmasıyla yuvarlanır
(tam yarıda yukarı). Sütunlar her vektörde mc, rpm, fd, nd, sl, cnt, eff; yeni sütun kg_h.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir (ortak tablo sonucu).
- Yalnız sözleşmede açık yazılan kurallar sınandı; sözleşmenin sessiz kaldığı bir davranışa dayanan vektör yok.

## unit-tex
M1: 25 × 60 × 60 × 1800 × 3 = 486 000 000; × 0.80 = 388 800 000; × 20 / 10^9 = 7.776 → `7.78`.
M2: 28 × 60 × 96 × 2640 × 2.7 = 1 149 603 840; × 0.85 = 977 163 264; × 16.7 / 10^9 = 16.3186265088 → `16.32`.
M3: 18.5 × 60 × 72 × 2016 × 3.15 = 507 523 968; × 0.925 = 469 459 670.4; × 29.5 / 10^9 = 13.8490602768 → `13.85`.

## unit-nm
decimals 3. N1: 30 × 60 × 90 × 2640 × 2.8 = 1 197 504 000; × 0.85 = 1 017 878 400; × (1000 / 34) / 10^9 =
29.9376 → `29.938`. N2: 26 × 60 × 84 × 2304 × 2.95 = 890 652 672; × 0.88 = 783 774 351.36; × (1000 / 50) / 10^9 =
15.6754870272 → `15.675` (4. basamak 4).

## unit-ne
decimals 3. T = 453592370 / (768096 × Ne).
E1 (Ne 30): 1 017 878 400 × 453592370 / (23042880 × 10^9) = 25446531957 / 1270000000 = 20.0366393362… → `20.037`.
E2 (Ne 24): 25 × 60 × 60 × 1800 × 3 × 0.80 = 388 800 000; × 453592370 / (18434304 × 10^9) = 19439673 / 2032000 =
9.5667682086… → `9.567`.
E3 (Ne 40): 22 × 60 × 48 × 1440 × 3.4 = 310 210 560; × 0.75 = 232 657 920; × 453592370 / (30723840 × 10^9) =
10905656553 / 3175000000 = 3.4348524576… → `3.435`.

## unit-den
decimals 2. D1: 24 × 60 × 48 × 1584 × 4.5 = 492 702 720; × 0.9 = 443 432 448; × 150 / 9 / 10^9 = 7.3903104 →
`7.39`. D2: 30 × 60 × 96 × 3168 × 1.8 = 985 374 720; × 0.95 = 936 105 984; × 75 / 9 / 10^9 = 7.8008832 → `7.80`.

## decimals-range
M1 verileri (7.776): decimals 8 → `7.77600000`. E1 verileri (Ne 30, 20.0366393362…): decimals 8 → 9. basamak 3 →
20.03663933|622… → 9. basamak 6 → yukarı → `20.03663934`. decimals 0 → `20`.
decimals 9, -1, `"2"` (metin) ve `true` → INVALID_INPUT.

## efficiency-range
tex, decimals 2, M1 makinesi (486 000 000 mm/saat, 20 tex → verimsiz 9.72): verim `100` → 9.72 → `9.72`;
`100.00000000` → `9.72`; `0.00000001` → 9.72 × 10^-10 → `0.00`. Verim `0` ve `100.00000001` → INVALID_INPUT.

## positive-values
tex, decimals 8. P1: devir 1, sistem 1, iğne 1, ilmek 1, numara 1, verim 100 → 60 / 10^9 = 0.00000006 →
`0.00000006`. P2: devir `0.00000001`, diğerleri aynı → 6 × 10^-16 → `0.00000000`.
Devir `0` ve `-0`, ilmek boyu `0` → INVALID_INPUT.

## integer-valued
tex, decimals 2: sistem `90.0` ve iğne `2640.00000000` ile N1 makinesi numara 20 tex, verim 85: 1 017 878 400 × 20
/ 10^9 = 20.357568 → `20.36`. Sistem `90.5`, iğne `1800.00000001` (M1 makinesinde) → INVALID_INPUT.

## integer-digits-max
den, decimals 0; devir 50, sistem 150, iğne 20000, ilmek 1, verim 100: 50 × 60 × 150 × 20000 = 9 000 000 000;
× (numara / 9) / 10^9 = numara. Numara `99999999999999999999999999999999.4` → 32 dokuz (0.4 < 0.5) geçerli.
Numara `99999999999999999999999999999999.5` → yuvarlanınca 10^32 (33 basamak) → INVALID_INPUT.
Devir 100 (iki katı), numara 32 dokuz → 199999999999999999999999999999998 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
N1 makinesi, ilmek boyu `2.80000000` (8 kesir), Nm 34, decimals 3 → `29.938`. İlmek boyu `2.800000001`
(9 kesir) → INVALID_INPUT.

## no-rows
Satırsız tablo, decimals 2, tex → sütunlara kg_h eklenir, rows []. Satırsızken `count_unit` `kg`, `decimals` 9
ve tabloda zaten var olan `output_column` → INVALID_INPUT.

## half-up-tie
den; devir 25, sistem 100, iğne 1000, ilmek 1, verim 100 → 25 × 60 × 100 × 1000 = 150 000 000; × T / 10^9 = 0.15 × T.
Numara 150 den → T = 50/3 → 2.5: decimals 0 → `3` (half_even 2 verirdi); decimals 1 → `2.5`.
Numara 7.5 den → T = 5/6 → 0.125: decimals 2 → `0.13` (half_even 0.12 verirdi).

## not-a-tie
Aynı makine, decimals 2. Numara 7.49999999 den → 0.15 × 7.49999999 / 9 = 0.1249999998333… → `0.12`.
Numara 7.50000001 den → 0.1250000001666… → `0.13`.

## zero-result
tex. Z1: devir, ilmek, numara ve verim `0.00000001`, sistem ve iğne 1 → 6 × 10^-42 → decimals 2 `0.00`.
Z2: devir 25, sistem 1, iğne 1, ilmek 3, numara 20, verim 80 → 0.000072 → decimals 2 `0.00`.

## decimal-forms
M1 verilerinin yazım biçimleri: `025`, `60.0`, `01800`, `3.00`, `020`, `080.000` → 7.776 → `7.78`.

## unit-exact-text ve diğer geçersizler
`NE`, `tex ` → INVALID_INPUT. Ayrıca virgüllü `2,8` (ilmek boyu hücresi), aynı sütun iki girdide (`feeders_column`
= `needles_column`), eksik `decimals` ve fazla alan → INVALID_INPUT.

## untouched-columns
`not` sütunundaki `""`, `2,8`, `abc` denetlenmez; unit-tex vektöründe aynen taşınır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S7 = ["mc", "rpm", "fd", "nd", "sl", "cnt", "eff"]


def K(satirlar, birim, ondalik, sutunlar=S7, cikis="kg_h", **ad):
    sec = {"rpm_column": "rpm", "feeders_column": "fd", "needles_column": "nd", "stitch_length_column": "sl",
           "count_column": "cnt", "efficiency_column": "eff"}
    sec.update(ad)
    return {"table": T(sutunlar, satirlar), **sec, "count_unit": birim, "output_column": cikis,
            "decimals": ondalik}


def SONUC(satirlar, degerler, sutunlar=S7, cikis="kg_h"):
    return {"table": T(sutunlar + [cikis], [s + [d] for s, d in zip(satirlar, degerler)])}


M1 = ["M1", "25", "60", "1800", "3", "20", "80"]
TEX = [M1 + [""], ["M2", "28", "96", "2640", "2.7", "16.7", "85", "2,8"],
       ["M3", "18.5", "72", "2016", "3.15", "29.5", "92.5", "abc"]]
NM = [["N1", "30", "90", "2640", "2.8", "34", "85"], ["N2", "26", "84", "2304", "2.95", "50", "88"]]
NE = [["E1", "30", "90", "2640", "2.8", "30", "85"], ["E2", "25", "60", "1800", "3", "24", "80"],
      ["E3", "22", "48", "1440", "3.4", "40", "75"]]
DEN = [["D1", "24", "48", "1584", "4.5", "150", "90"], ["D2", "30", "96", "3168", "1.8", "75", "95"]]
VERIM = [["V1", "25", "60", "1800", "3", "20", "100"], ["V2", "25", "60", "1800", "3", "20", "100.00000000"],
         ["V3", "25", "60", "1800", "3", "20", "0.00000001"]]
POZ = [["P1", "1", "1", "1", "1", "1", "100"], ["P2", "0.00000001", "1", "1", "1", "1", "100"]]
TAM = [["I1", "30", "90.0", "2640.00000000", "2.8", "20", "85"]]
BUYUK = ["G1", "50", "150", "20000", "1"]
YARI = ["Y1", "25", "100", "1000", "1"]
SIFIR = [["Z1", "0.00000001", "1", "1", "0.00000001", "0.00000001", "0.00000001"],
         ["Z2", "25", "1", "1", "3", "20", "80"]]
BICIM = [["F1", "025", "60.0", "01800", "3.00", "020", "080.000"]]
N32 = "9" * 32
GECERSIZ = lambda hucre, deger, birim="tex": K([M1, [*M1[:hucre], deger, *M1[hucre + 1:]]], birim, 2)  # noqa: E731

VEKTORLER = [
    # bölümler
    {"id": "unit-tex", "case": "typical", "covers": ["unit-tex", "untouched-columns"], "oracle": "unit-tex",
     "input": K(TEX, "tex", 2, S7 + ["not"]),
     "expected": SONUC(TEX, ["7.78", "16.32", "13.85"], S7 + ["not"])},
    {"id": "unit-nm", "case": "typical", "covers": ["unit-nm"], "oracle": "unit-nm",
     "input": K(NM, "Nm", 3), "expected": SONUC(NM, ["29.938", "15.675"])},
    {"id": "unit-ne", "case": "typical", "covers": ["unit-ne"], "oracle": "unit-ne",
     "input": K(NE, "Ne", 3), "expected": SONUC(NE, ["20.037", "9.567", "3.435"])},
    {"id": "unit-den", "case": "typical", "covers": ["unit-den"], "oracle": "unit-den",
     "input": K(DEN, "den", 2), "expected": SONUC(DEN, ["7.39", "7.80"])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": K([M1], "tex", 8), "expected": SONUC([M1], ["7.77600000"])},
    {"id": "decimals-eight-ne", "case": "boundary", "covers": ["decimals-range", "unit-ne"],
     "oracle": "decimals-range", "input": K(NE[:1], "Ne", 8), "expected": SONUC(NE[:1], ["20.03663934"])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": K(NE[:1], "Ne", 0), "expected": SONUC(NE[:1], ["20"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": K([M1], "tex", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": K([M1], "tex", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": K([M1], "tex", "2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": K([M1], "tex", True)},
    {"id": "efficiency-range", "case": "boundary", "covers": ["efficiency-range"], "oracle": "efficiency-range",
     "input": K(VERIM, "tex", 2), "expected": SONUC(VERIM, ["9.72", "9.72", "0.00"])},
    {"id": "efficiency-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": GECERSIZ(6, "0")},
    {"id": "efficiency-over", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": GECERSIZ(6, "100.00000001")},
    {"id": "positive-values", "case": "boundary", "covers": ["positive-values", "zero-result"],
     "oracle": "positive-values",
     "input": K(POZ, "tex", 8), "expected": SONUC(POZ, ["0.00000006", "0.00000000"])},
    {"id": "rpm-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": GECERSIZ(1, "0")},
    {"id": "rpm-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": GECERSIZ(1, "-0")},
    {"id": "stitch-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": GECERSIZ(4, "0")},
    {"id": "integer-valued", "case": "boundary", "covers": ["integer-valued"], "oracle": "integer-valued",
     "input": K(TAM, "tex", 2), "expected": SONUC(TAM, ["20.36"])},
    {"id": "feeders-fraction", "case": "invalid", "covers": ["integer-valued"], "oracle": "sozlesme",
     "input": GECERSIZ(2, "90.5")},
    {"id": "needles-fraction", "case": "invalid", "covers": ["integer-valued"], "oracle": "sozlesme",
     "input": GECERSIZ(3, "1800.00000001")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": K([BUYUK + [N32 + ".4", "100"]], "den", 0), "expected": SONUC([BUYUK + [N32 + ".4", "100"]], [N32])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": K([BUYUK + [N32 + ".5", "100"]], "den", 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": K([["G2", "100", "150", "20000", "1", N32, "100"]], "den", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": K([["N1", "30", "90", "2640", "2.80000000", "34", "85"]], "Nm", 3),
     "expected": SONUC([["N1", "30", "90", "2640", "2.80000000", "34", "85"]], ["29.938"])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": K([["N1", "30", "90", "2640", "2.800000001", "34", "85"]], "Nm", 3)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": K([], "tex", 2), "expected": SONUC([], [])},
    {"id": "no-rows-bad-unit", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": K([], "kg", 2)},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": K([], "tex", 2, cikis="eff")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": K([YARI + ["150", "100"]], "den", 0), "expected": SONUC([YARI + ["150", "100"]], ["3"])},
    {"id": "half-up-tie-two", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": K([YARI + ["7.5", "100"]], "den", 2), "expected": SONUC([YARI + ["7.5", "100"]], ["0.13"])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": K([YARI + ["7.49999999", "100"], ["Y2", "25", "100", "1000", "1", "7.50000001", "100"]], "den", 2),
     "expected": SONUC([YARI + ["7.49999999", "100"], ["Y2", "25", "100", "1000", "1", "7.50000001", "100"]],
                       ["0.12", "0.13"])},
    {"id": "zero-result", "case": "edge", "covers": ["zero-result"], "oracle": "zero-result",
     "input": K(SIFIR, "tex", 2), "expected": SONUC(SIFIR, ["0.00", "0.00"])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": K(BICIM, "tex", 2), "expected": SONUC(BICIM, ["7.78"])},
    {"id": "unit-uppercase", "case": "invalid", "covers": ["unit-exact-text"], "oracle": "sozlesme",
     "input": K([NE[0]], "NE", 3)},
    {"id": "unit-trailing-space", "case": "invalid", "covers": ["unit-exact-text"], "oracle": "sozlesme",
     "input": K([M1], "tex ", 2)},
    # önkoşullar ve şema
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(4, "2,8")},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": K([M1], "tex", 2, feeders_column="nd")},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in K([M1], "tex", 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**K([M1], "tex", 2), "shift_hours": "8"}},
]
