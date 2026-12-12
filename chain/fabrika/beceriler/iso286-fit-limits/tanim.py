from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "iso286-fit-limits"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Look up lower and upper deviations (um) and limits of size (mm) per row for nominal sizes 3-500 mm "
            "and classes H, h, g, f, k grades 5-11 from a fixed formula-derived table; not an ISO conformity proof.")
GOVDE = (
    "Her satırda anma ölçüsü N ve tolerans sınıfından alt ve üst sapmayı (µm) ve alt ve üst sınır ölçüsünü (mm) "
    "sözleşmedeki sabit tablodan bulur ve dört yeni sütun olarak tablonun sonuna ekler: `lower_deviation_um`, "
    "`upper_deviation_um`, `lower_limit_mm`, `upper_limit_mm`. Sabit tablo ISO 286-1 formüllerinden hesaplanmıştır "
    "ve resmi ISO 286 tablosuyla karşılaştırılmamıştır; sonuç ISO uygunluk kanıtı değildir.\n\n"
    "Girdi: `table`, `size_column`, `class_column` (iki ad farklı, satır olmasa da); başka alan yoktur.\n\n"
    "- N ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`), mm, 3 < N ≤ 500. Aralık `alt < N ≤ üst` ile, "
    "sayısal değerle seçilir.\n"
    "- Sınıf tam olarak `^(H|h|g|f|k)(5|6|7|8|9|10|11)$`; harf duyarlı, kırpma yok.\n"
    "- Sapmalar (tam sayı µm): H alt 0, üst +IT; h üst 0, alt −IT; g ve f üst = tablo hücresi, alt = hücre − IT; "
    "k derece 5–7 alt = k hücresi, 8–11 alt = 0, üst = alt + IT.\n"
    "- Sınırlar: N + sapma / 1000, kesin; kesir basamağı max(3, N hücresindeki kesir basamağı); tam kısım baştaki "
    "sıfırsız. Sapma yazımı: işaretli tam sayı, sıfır `0`.\n\n"
    "Önkoşullar: adlar birebir dizgi eşitliğiyle karşılaştırılır; iki sütun tabloda var; dört çıkış adından biri "
    "tabloda varsa girdi geçersizdir; her satır başlık genişliğinde. Adı geçmeyen sütunlar denetlenmez, yinelenen "
    "satırlar ayrı ayrı işlenir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız dört sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "size_column", "class_column"],
    "description": "Tablo, anma ölçüsü (mm) ve tolerans sınıfı sütunlarının adları.",
    "properties": {"table": TABLO, "size_column": SUTUN_ADI, "class_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["hole-h-upper", "shaft-g-f", "shaft-h-lower", "shaft-k"]
SINIRLAR = ["grade-range", "k-grade-split", "limit-fraction-digits", "no-rows", "range-edges", "size-range"]
UCLAR = ["class-case", "class-literal", "duplicate-rows", "leading-zeros", "names-literal", "output-name-collision",
         "trailing-zeros"]
KAPSAM = {
    "hole-h-upper": "Delik `H`: alt 0, üst +IT; farklı aralık ve dereceler; adı geçmeyen sütunlar (boş metin "
                    "dahil) aynen taşınır.",
    "shaft-h-lower": "Mil `h`: üst 0, alt −IT.",
    "shaft-g-f": "Mil `g` ve `f`: üst = temel sapma hücresi, alt = hücre − IT.",
    "shaft-k": "Mil `k` derece 5–7: alt = k hücresi, üst = alt + IT.",
    "size-range": "N `3.00000001` ve `500` geçerli; `3` ve `500.00000001` INVALID_INPUT.",
    "range-edges": "Her aralık sınırı (6, 10, 18, 30, 50, 80, 120, 180, 250, 315, 400) alt aralığa, 0.00000001 "
                   "fazlası üst aralığa düşer.",
    "grade-range": "Derece 5 ve 11 geçerli; `H4` ve `h12` INVALID_INPUT.",
    "k-grade-split": "Aynı N için `k7` alt = k hücresi, `k8` ve `k11` alt = 0.",
    "limit-fraction-digits": "Sınır kesir basamağı max(3, N'nin kesir basamağı): `25.50` → 3, `10.0001` → 4, "
                             "`25.12345678` → 8, `7.1` → 3.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir; adlar yine denetlenir.",
    "class-case": "`H7` ile `h7` farklı sınıflardır; `G7` kapsam dışı ve INVALID_INPUT.",
    "class-literal": "`H7 ` (sondaki boşluk), `H07` ve boş sınıf INVALID_INPUT.",
    "leading-zeros": "`007.5`, `025.0`, `0006` sayısal değerle aralığa düşer; sınırın tam kısmı baştaki sıfırsız "
                     "yazılır.",
    "trailing-zeros": "`30.00000000` = 30 ve `500.00000000` = 500 (kapsam içi); sınırlar 8 kesir basamaklı.",
    "duplicate-rows": "Aynı ölçü ve sınıfı taşıyan yinelenen satırlar ayrı ayrı ve aynı biçimde işlenir.",
    "output-name-collision": "Tabloda `upper_deviation_um` varsa INVALID_INPUT; `Lower_limit_mm` çakışma "
                             "değildir.",
    "names-literal": "Ad `\" \"` geçerli ve birebir aranır; `Size` ile `size` farklı sütunlardır.",
}
ORNEK_GECERLI = "hole-h-upper"
ORNEK_GECERSIZ = "size-three"
OGRETI = ("Tolerans sınıfının harfi temel sapmayı (deliğin ya da milin sıfır çizgisine en yakın sapması), sayısı "
          "IT derecesini verir; öteki sapma temel sapmaya IT eklenerek ya da çıkarılarak bulunur. Değerler "
          "sözleşmedeki sabit tablodan, anma ölçüsünün `alt < N ≤ üst` aralığından okunur; sınır ölçüsü N'ye "
          "sapmanın binde biri eklenerek kesin yazılır.")
KAYNAK = ("Tablo: sözleşmedeki normatif sabit tablo (ISO 286-1 formüllerinden türetilmiş, resmi ISO tablosuyla "
          "karşılaştırılmamış). Beklenen sonuçlar beceri koşusundan önce elle, tablo hücrelerinden tam sayı "
          "toplama ve çıkarmayla hesaplandı; yalnız aritmetik denetimi için tablonun ayrı bir kopyasıyla "
          "`fractions.Fraction` üzerinden karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: N'nin `alt < N ≤ üst` aralığı seçilir, sözleşme tablosundan IT ve temel sapma hücresi okunur,
sapmalar tam sayı toplama/çıkarmayla bulunur; sınır = N + sapma/1000, kesir basamağı max(3, N'nin kesir
basamağı). Sıra: alt sapma, üst sapma, alt sınır, üst sınır.

Varsayımlar: yok; aşağıdaki her beklenti sözleşmenin açık bir maddesine dayanır. Sözleşmenin sessiz kaldığı
noktalar için vektör yazılmadı.

## hole-h-upper
25 H7: 18–30, IT7 21 → 0, 21 → 25.000, 25.021. 50 H8: 30–50 (50 dahil), IT8 39 → 0, 39 → 50.000, 50.039.
100 H6: 80–120, IT6 22 → 0, 22 → 100.000, 100.022. 8 H9: 6–10, IT9 36 → 0, 36 → 8.000, 8.036.
300 H11: 250–315, IT11 323 → 0, 323 → 300.000, 300.323. note sütunundaki boş metin ve `x` aynen taşınır.

## shaft-h-lower
12 h6: 10–18, IT6 11 → −11, 0 → 11.989, 12.000. 60 h7: 50–80, IT7 30 → −30, 0 → 59.970, 60.000.
200 h9: 180–250, IT9 116 → −116, 0 → 199.884, 200.000. 5 h5: 3–6, IT5 5 → −5, 0 → 4.995, 5.000.

## shaft-g-f
20 g6: 18–30, g −7, IT6 13 → −20, −7 → 19.980, 19.993. 40 f7: 30–50, f −25, IT7 25 → −50, −25 → 39.950, 39.975.
150 g5: 120–180, g −14, IT5 18 → −32, −14 → 149.968, 149.986. 350 f8: 315–400, f −61, IT8 89 → −150, −61 →
349.850, 349.939. 16 f10: 10–18, f −16, IT10 69 → −85, −16 → 15.915, 15.984.

## shaft-k
30 k6: 18–30, k 2, IT6 13 → 2, 15 → 30.002, 30.015. 90 k5: 80–120, k 3, IT5 15 → 3, 18 → 90.003, 90.018.
450 k7: 400–500, k 5, IT7 62 → 5, 67 → 450.005, 450.067.

## k-grade-split
30 k7: k 2, IT7 21 → 2, 23 → 30.002, 30.023. 30 k8: alt 0, IT8 33 → 0, 33 → 30.000, 30.033.
450 k11: alt 0, IT11 389 → 0, 389 → 450.000, 450.389.

## size-range
3.00000001 f11: 3–6, f −10, IT11 73 → −83, −10 → 2.91700001, 2.99000001 (8 kesir basamağı).
500 H11: 400–500, IT11 389 → 0, 389 → 500.000, 500.389. 4 H5: 3–6, IT5 5 → 0, 5 → 4.000, 4.005.
N `3` ve `500.00000001` kapsam dışı → INVALID_INPUT.

## range-edges
h11 (alt = −IT11, üst 0); IT11 aralıklara göre 73, 90, 108, 131, 156, 186, 217, 252, 290, 323, 354, 389.
6 → 3–6: −73 → 5.927, 6.000. 6.00000001 → 6–10: −90 → 5.91000001, 6.00000001. 10: −90 → 9.910, 10.000.
10.00000001: −108 → 9.89200001. 18: −108 → 17.892. 18.00000001: −131 → 17.86900001. 30: −131 → 29.869.
30.00000001: −156 → 29.84400001. 50: −156 → 49.844. 50.00000001: −186 → 49.81400001. 80: −186 → 79.814.
80.00000001: −217 → 79.78300001. 120: −217 → 119.783. 120.00000001: −252 → 119.74800001. 180: −252 →
179.748. 180.00000001: −290 → 179.71000001. 250: −290 → 249.710. 250.00000001: −323 → 249.67700001.
315: −323 → 314.677. 315.00000001: −354 → 314.64600001. 400: −354 → 399.646. 400.00000001: −389 →
399.61100001. Üst sınır her satırda N'nin kendisi (3 ya da 8 kesir basamağıyla).

## grade-range
Derece 5 (5 h5, 4 H5, 150 g5, 90 k5) ve 11 (300 H11, 450 k11) geçerli; `H4` ve `h12` desene uymaz →
INVALID_INPUT.

## limit-fraction-digits
25.50 H7: 0, 21 → 25.500, 25.521. 10.0001 k8: 10–18, alt 0, IT8 27 → 0, 27 → 10.0001, 10.0271.
25.12345678 g6: −20, −7 → 25.10345678, 25.11645678. 7.1 f7: 6–10, f −13, IT7 14 → −27, −13 → 7.073, 7.087.

## no-rows
columns [d, c], rows [] → columns [d, c, lower_deviation_um, upper_deviation_um, lower_limit_mm,
upper_limit_mm], rows []. Satırsızken iki ad aynı ya da tabloda `lower_limit_mm` → INVALID_INPUT.

## class-case
25 H7 → 0, 21 → 25.000, 25.021; 25 h7 → −21, 0 → 24.979, 25.000. `G7` → INVALID_INPUT.

## class-literal
`H7 `, `H07` ve boş metin desene uymaz → INVALID_INPUT.

## leading-zeros
007.5 H7: 6–10, IT7 14 → 0, 14 → 7.500, 7.514. 025.0 g6: 25 → 18–30 → −20, −7 → 24.980, 24.993 (kesir
basamağı max(3, 1) = 3). 0006 k6: 6 → 3–6, k 1, IT6 7 → 1, 8 → 6.001, 6.008.

## trailing-zeros
30.00000000 h6: 30 → 18–30, IT6 13 → −13, 0 → 29.98700000, 30.00000000. 500.00000000 f7: 500 → 400–500,
f −67, IT7 62 → −129, −67 → 499.87100000, 499.93300000.

## duplicate-rows
İki kez 45 f6: 30–50, f −25, IT6 16 → −41, −25 → 44.959, 44.975 (iki satır da aynı).

## output-name-collision
Tabloda `Lower_limit_mm` (büyük L) sütunu: çakışma değil, adı geçmediği için `abc` aynen taşınır.
499.99999999 h5: 400–500, IT5 27 → −27, 0 → 499.97299999, 499.99999999.
Tabloda `upper_deviation_um` → INVALID_INPUT.

## names-literal
columns [Size, size, " "]; size_column `size`, class_column `" "`; Size sütunundaki `abc` denetlenmez.
45 f6 → −41, −25 → 44.959, 44.975.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIKIS = ["lower_deviation_um", "upper_deviation_um", "lower_limit_mm", "upper_limit_mm"]


def FT(satirlar, sutunlar=("d", "c"), olcu="d", sinif="c"):
    return {"table": T(list(sutunlar), satirlar), "size_column": olcu, "class_column": sinif}


DC = ["d", "c"]
DCC = DC + CIKIS
TEK = lambda olcu, sinif: FT([[olcu, sinif]])  # noqa: E731
DELIK = [["A", "25", "H7", ""], ["B", "50", "H8", "x"], ["C", "100", "H6", ""], ["D", "8", "H9", ""],
         ["E", "300", "H11", ""]]
MIL_H = [["12", "h6"], ["60", "h7"], ["200", "h9"], ["5", "h5"]]
MIL_GF = [["20", "g6"], ["40", "f7"], ["150", "g5"], ["350", "f8"], ["16", "f10"]]
MIL_K = [["30", "k6"], ["90", "k5"], ["450", "k7"]]
K_AYRIM = [["30", "k7"], ["30", "k8"], ["450", "k11"]]
OLCU_SINIR = [["3.00000001", "f11"], ["500", "H11"], ["4", "H5"]]
KENAR_ALT = [["6", "h11"], ["6.00000001", "h11"], ["10", "h11"], ["10.00000001", "h11"], ["18", "h11"],
             ["18.00000001", "h11"], ["30", "h11"], ["30.00000001", "h11"], ["50", "h11"], ["50.00000001", "h11"],
             ["80", "h11"]]
KENAR_UST = [["80.00000001", "h11"], ["120", "h11"], ["120.00000001", "h11"], ["180", "h11"],
             ["180.00000001", "h11"], ["250", "h11"], ["250.00000001", "h11"], ["315", "h11"],
             ["315.00000001", "h11"], ["400", "h11"], ["400.00000001", "h11"]]
KESIR = [["25.50", "H7"], ["10.0001", "k8"], ["25.12345678", "g6"], ["7.1", "f7"]]
SIFIRLAR = [["007.5", "H7"], ["025.0", "g6"], ["0006", "k6"]]
SONDAKI = [["30.00000000", "h6"], ["500.00000000", "f7"]]
VEKTORLER = [
    {"id": "hole-h-upper", "case": "typical", "covers": ["grade-range", "hole-h-upper"], "oracle": "hole-h-upper",
     "input": FT(DELIK, ("part", "size", "class", "note"), "size", "class"),
     "expected": SONUC(["part", "size", "class", "note"] + CIKIS, EK(DELIK, [
         ["0", "21", "25.000", "25.021"], ["0", "39", "50.000", "50.039"], ["0", "22", "100.000", "100.022"],
         ["0", "36", "8.000", "8.036"], ["0", "323", "300.000", "300.323"]]))},
    {"id": "shaft-h-lower", "case": "typical", "covers": ["grade-range", "shaft-h-lower"], "oracle": "shaft-h-lower",
     "input": FT(MIL_H), "expected": SONUC(DCC, EK(MIL_H, [
         ["-11", "0", "11.989", "12.000"], ["-30", "0", "59.970", "60.000"], ["-116", "0", "199.884", "200.000"],
         ["-5", "0", "4.995", "5.000"]]))},
    {"id": "shaft-g-f", "case": "typical", "covers": ["shaft-g-f"], "oracle": "shaft-g-f",
     "input": FT(MIL_GF), "expected": SONUC(DCC, EK(MIL_GF, [
         ["-20", "-7", "19.980", "19.993"], ["-50", "-25", "39.950", "39.975"], ["-32", "-14", "149.968", "149.986"],
         ["-150", "-61", "349.850", "349.939"], ["-85", "-16", "15.915", "15.984"]]))},
    {"id": "shaft-k", "case": "typical", "covers": ["shaft-k"], "oracle": "shaft-k",
     "input": FT(MIL_K), "expected": SONUC(DCC, EK(MIL_K, [
         ["2", "15", "30.002", "30.015"], ["3", "18", "90.003", "90.018"], ["5", "67", "450.005", "450.067"]]))},
    # sınırlar
    {"id": "k-grade-split", "case": "boundary", "covers": ["grade-range", "k-grade-split"], "oracle": "k-grade-split",
     "input": FT(K_AYRIM), "expected": SONUC(DCC, EK(K_AYRIM, [
         ["2", "23", "30.002", "30.023"], ["0", "33", "30.000", "30.033"], ["0", "389", "450.000", "450.389"]]))},
    {"id": "size-range-limits", "case": "boundary", "covers": ["grade-range", "size-range"], "oracle": "size-range",
     "input": FT(OLCU_SINIR), "expected": SONUC(DCC, EK(OLCU_SINIR, [
         ["-83", "-10", "2.91700001", "2.99000001"], ["0", "389", "500.000", "500.389"],
         ["0", "5", "4.000", "4.005"]]))},
    {"id": "size-three", "case": "invalid", "covers": ["size-range"], "oracle": "sozlesme", "input": TEK("3", "H7")},
    {"id": "size-above-max", "case": "invalid", "covers": ["size-range"], "oracle": "sozlesme",
     "input": FT([["25", "H7"], ["500.00000001", "H7"]])},
    {"id": "range-edges-lower", "case": "boundary", "covers": ["range-edges"], "oracle": "range-edges",
     "input": FT(KENAR_ALT), "expected": SONUC(DCC, EK(KENAR_ALT, [
         ["-73", "0", "5.927", "6.000"], ["-90", "0", "5.91000001", "6.00000001"], ["-90", "0", "9.910", "10.000"],
         ["-108", "0", "9.89200001", "10.00000001"], ["-108", "0", "17.892", "18.000"],
         ["-131", "0", "17.86900001", "18.00000001"], ["-131", "0", "29.869", "30.000"],
         ["-156", "0", "29.84400001", "30.00000001"], ["-156", "0", "49.844", "50.000"],
         ["-186", "0", "49.81400001", "50.00000001"], ["-186", "0", "79.814", "80.000"]]))},
    {"id": "range-edges-upper", "case": "boundary", "covers": ["range-edges"], "oracle": "range-edges",
     "input": FT(KENAR_UST), "expected": SONUC(DCC, EK(KENAR_UST, [
         ["-217", "0", "79.78300001", "80.00000001"], ["-217", "0", "119.783", "120.000"],
         ["-252", "0", "119.74800001", "120.00000001"], ["-252", "0", "179.748", "180.000"],
         ["-290", "0", "179.71000001", "180.00000001"], ["-290", "0", "249.710", "250.000"],
         ["-323", "0", "249.67700001", "250.00000001"], ["-323", "0", "314.677", "315.000"],
         ["-354", "0", "314.64600001", "315.00000001"], ["-354", "0", "399.646", "400.000"],
         ["-389", "0", "399.61100001", "400.00000001"]]))},
    {"id": "grade-four", "case": "invalid", "covers": ["grade-range"], "oracle": "sozlesme", "input": TEK("25", "H4")},
    {"id": "grade-twelve", "case": "invalid", "covers": ["grade-range"], "oracle": "sozlesme",
     "input": TEK("25", "h12")},
    {"id": "limit-fraction-digits", "case": "boundary", "covers": ["limit-fraction-digits"],
     "oracle": "limit-fraction-digits", "input": FT(KESIR), "expected": SONUC(DCC, EK(KESIR, [
         ["0", "21", "25.500", "25.521"], ["0", "27", "10.0001", "10.0271"],
         ["-20", "-7", "25.10345678", "25.11645678"], ["-27", "-13", "7.073", "7.087"]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": FT([]), "expected": SONUC(DCC, [])},
    {"id": "no-rows-same-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": FT([], sinif="d")},
    {"id": "no-rows-collision", "case": "invalid", "covers": ["no-rows", "output-name-collision"],
     "oracle": "sozlesme", "input": FT([], ("d", "c", "lower_limit_mm"))},
    # uçlar
    {"id": "class-case", "case": "edge", "covers": ["class-case"], "oracle": "class-case",
     "input": FT([["25", "H7"], ["25", "h7"]]),
     "expected": SONUC(DCC, [["25", "H7", "0", "21", "25.000", "25.021"], ["25", "h7", "-21", "0", "24.979", "25.000"]])},
    {"id": "class-uppercase-g", "case": "invalid", "covers": ["class-case"], "oracle": "sozlesme",
     "input": TEK("25", "G7")},
    {"id": "class-trailing-space", "case": "invalid", "covers": ["class-literal"], "oracle": "sozlesme",
     "input": TEK("25", "h7 ")},
    {"id": "class-leading-zero-grade", "case": "invalid", "covers": ["class-literal"], "oracle": "sozlesme",
     "input": TEK("25", "H07")},
    {"id": "class-empty", "case": "invalid", "covers": ["class-literal"], "oracle": "sozlesme",
     "input": FT([["25", "H7"], ["25", ""]])},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": FT(SIFIRLAR), "expected": SONUC(DCC, EK(SIFIRLAR, [
         ["0", "14", "7.500", "7.514"], ["-20", "-7", "24.980", "24.993"], ["1", "8", "6.001", "6.008"]]))},
    {"id": "trailing-zeros", "case": "edge", "covers": ["trailing-zeros"], "oracle": "trailing-zeros",
     "input": FT(SONDAKI), "expected": SONUC(DCC, EK(SONDAKI, [
         ["-13", "0", "29.98700000", "30.00000000"], ["-129", "-67", "499.87100000", "499.93300000"]]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": FT([["45", "f6"], ["45", "f6"]]),
     "expected": SONUC(DCC, [["45", "f6", "-41", "-25", "44.959", "44.975"]] * 2)},
    {"id": "case-different-output-name", "case": "edge", "covers": ["output-name-collision"],
     "oracle": "output-name-collision",
     "input": FT([["499.99999999", "h5", "abc"]], ("d", "c", "Lower_limit_mm")),
     "expected": SONUC(["d", "c", "Lower_limit_mm"] + CIKIS,
                       [["499.99999999", "h5", "abc", "-27", "0", "499.97299999", "499.99999999"]])},
    {"id": "collision-upper-deviation", "case": "invalid", "covers": ["output-name-collision"], "oracle": "sozlesme",
     "input": FT([["25", "H7", "1"]], ("d", "c", "upper_deviation_um"))},
    {"id": "names-literal", "case": "edge", "covers": ["names-literal"], "oracle": "names-literal",
     "input": FT([["abc", "45", "f6"]], ("Size", "size", " "), "size", " "),
     "expected": SONUC(["Size", "size", " "] + CIKIS, [["abc", "45", "f6", "-41", "-25", "44.959", "44.975"]])},
    # şema ve alanlar arası kurallar
    {"id": "size-comma", "case": "invalid", "oracle": "sozlesme", "input": TEK("25,0", "H7")},
    {"id": "size-empty", "case": "invalid", "oracle": "sozlesme", "input": FT([["25", "H7"], ["", "H7"]])},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": FT([["25", "H7"]], sinif="class")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": FT([["25", "H7"], ["25"]])},
    {"id": "missing-class-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(DC, [["25", "H7"]]), "size_column": "d"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**FT([]), "unit": "mm"}},
]
