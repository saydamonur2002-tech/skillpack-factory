from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "paper-weight-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute nominal paper weight in kilograms per row from sheet width and height in millimetres, "
            "grammage in g/m2 and sheet count, exactly, and append it rounded half-up as a new table column.")
GOVDE = (
    "Her satırda tabaka eni (`width_column`), boyu (`height_column`), gramajı (`grammage_column`) ve tabaka "
    "sayısından (`sheets_column`) kâğıt ağırlığını kilogram olarak hesaplar ve `output_column` adıyla tablonun "
    "sonuna tek yeni sütun olarak ekler. Kaynak: gramaj tanımı (birim alan kütlesi, g/m²; kütle = alan × gramaj). "
    "Yalnız ağırlık adımını yapar; fire, forma ya da maliyet hesabı yapmaz. Sonuç nominal ağırlıktır; fiyat "
    "teklifi, prova onayı, sipariş taahhüdü ya da tedarikçi belgesi değildir ve nem ile gramaj toleransını "
    "içermez.\n\n"
    "Girdi: `table`, `width_column`, `height_column`, `grammage_column`, `sheets_column`, `output_column`, "
    "`decimals`; hepsi zorunlu, başka alan yok. Birimler sabittir: en ve boy milimetre, gramaj g/m², sonuç "
    "kilogram; birim seçimi yoktur.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; virgül, artı, üs ve boşluk "
    "geçersiz; baştaki sıfır kabul edilir; `-0` sıfırdır). En, boy ve gramaj > 0. Tabaka sayısı tam sayı "
    "değerli (`12000.0` geçerli, `2.5` geçersiz) ve > 0. Boş hücre adı geçen dört sütunda geçersizdir.\n"
    "- Hesap kesin kesirle: ağırlık_kg = en × boy × gramaj × tabaka / 10⁹. Ara sonuç yuvarlanmaz; son değer "
    "`decimals` (0–8, JSON tam sayısı, satır olmasa da doğrulanır) kesir basamağına `half_up` ile (tam yarıda "
    "yukarı) bir kez yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). "
    "Yuvarlanmış sonuç en çok 32 tam basamaklı olmalıdır.\n"
    "- Sütun adları birebir eşlenir (harf duyarlı, kırpma yok). İstekteki her ad boş olmayan ve yalnız boşluk "
    "karakterlerinden (`str.isspace()`) oluşmayan dizgidir. Dört girdi sütun adı birbirinden farklıdır; adı "
    "geçen sütunlar tabloda vardır; `output_column` tabloda yoktur.\n"
    "- Bütün sütunlar ve satırlar sırasıyla korunur; yinelenen satırlar ayrı ayrı hesaplanır. Adı geçmeyen "
    "sütunların içeriği denetlenmez. Satırsız tablo: yalnız sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğinde, sütun adları benzersiz. Kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "width_column", "height_column", "grammage_column", "sheets_column", "output_column",
                 "decimals"],
    "description": "Tablo, en, boy, gramaj ve tabaka sütunlarının adları, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "width_column": SUTUN_ADI, "height_column": SUTUN_ADI, "grammage_column": SUTUN_ADI,
        "sheets_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["many-sheets", "single-sheet"]
SINIRLAR = ["blank-names", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "positive-values", "sheets-integer"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-names", "half-up-tie", "not-a-tie", "unchecked-columns"]
KAPSAM = {
    "single-sheet": "Tek tabaka ağırlığı (A4, A3, SRA3) ve sözleşme Örnek 1'in tek tabakalı satırları.",
    "many-sheets": "Tirajlı işler: 1200–25000 tabaka, farklı ebat ve gramajlar.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 (satırsız tabloda da), -1 ve `\"3\"` "
                      "INVALID_INPUT.",
    "positive-values": "En, boy, gramaj `0.00000001` geçerli; `0.00000000` ve `-0` INVALID_INPUT.",
    "sheets-integer": "Tabaka `12000.0`, `1.00000000`, `007`, `0012.000`, `1` tam sayı değerli ve geçerli; "
                      "`1.00000001`, `0`, `-3` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı en kesin kullanılır; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç (32 basamaklı en ya da tabaka) geçerli; çarpımla ya da "
                          "yuvarlamayla 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; `decimals` ve sütun kuralları yine denetlenir.",
    "blank-names": "Yalnız boşluktan oluşan ad (`\\u00a0`, iki boşluk) INVALID_INPUT, sütun tabloda olsa da; "
                   "`str.isspace()` anlamında boşluk olmayan `\\u200b` geçerli ad.",
    "half-up-tie": "Tam yarıda yukarı: 0.1125 → 0.113, 0.125 → 0.13, 0.145 → 0.15, 2.005 → 2.01, 0.5 → 1, "
                   "0.000000005 → 0.00000001.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan sonuçlar (0.112499955, 0.112500045) en yakına.",
    "equal-decimal-forms": "`0700`, `01000`, `100.000000`, `1.0` gibi yazımlar sayısal değerle kullanılır; "
                           "hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı iş kodu ve aynı değerli satırlar ayrı ayrı hesaplanır, birleştirilmez.",
    "exact-names": "`en` ile `\" en\"`, `Gramaj` ile `gramaj` ayrı sütunlardır; tabloda `kg` varken `KG` yeni "
                   "sütun adı olarak geçerli.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `abc`, `1,5`, `-0` hücreleri ve yalnız boşluktan oluşan "
                         "sütun adı denetlenmez ve aynen kalır.",
}
ORNEK_GECERLI = "many-sheets"
ORNEK_GECERSIZ = "sheets-near-integer"
OGRETI = ("Ağırlık, alan çarpı gramaj çarpı tabaka sayısıdır: en × boy × gramaj × tabaka / 10⁹ kilogram. Hesap "
          "kesin kesirle yapılır ve yalnız sonda bir kez `decimals` basamağına tam yarıda yukarı yuvarlanır. Tabaka "
          "sayısı tam sayı değerli olmalıdır; tek bir uygunsuz hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Gramaj tanımı: birim alan kütlesi (g/m²), kütle = alan × gramaj; kamu malı eşdeğeri ABD Hükümeti Basım "
          "Ofisi (GPO) Government Paper Specification Standards belgelerindeki gramaj tanımı. Telifli ISO 536 metni "
          "kullanılmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (mm² → m², × gramaj, × tabaka, "
          "g → kg); ayrıca yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: alan = en × boy / 1 000 000 m²; tabaka ağırlığı = alan × gramaj g; toplam = × tabaka g;
kg = / 1000. Kesin değerin `decimals` basamağından sonraki kısmı yarıyla karşılaştırılır; tam yarıda ve üstünde
yukarı (`half_up`, bütün değerler pozitif). Sonuç her zaman tam `decimals` kesir basamağıyla yazılır.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle ifade edilemiyor):
- Yuvarlanarak sıfır olan pozitif sonuç (ör. 1e-33 kg) `0.00000000` yazılır; sözleşme sonucun > 0 olmasını
  istemez, yalnız girdilerin > 0 olmasını ister.
- `decimals` için `2.0` geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` `2` olur; bu yüzden vektörü
  yoktur.
- JSON'da yinelenen anahtar geçersizdir, ama vectors.json nesnesinde ifade edilemez; vektörü yoktur.
- Tablo sütunlarının harf/Unicode normalleştirmesi yapılmaz (birebir eşitlik); yalnız harf büyüklüğü ve baştaki
  boşluk vektörle sınandı.

## single-sheet
decimals 6. A4 210 × 297 = 62 370 mm² = 0.06237 m²; × 80 = 4.9896 g; / 1000 = 0.0049896 kg → 7. basamak 6 →
0.004990. A3 297 × 420 = 124 740 mm² = 0.12474 m²; × 80 = 9.9792 g → 0.0099792 → 7. basamak 2 → 0.009979.
SRA3 320 × 450 = 144 000 mm² = 0.144 m²; × 300 = 43.2 g → 0.0432 → 0.043200.

## contract-example
decimals 3. IS-12 700 × 1000 = 0.7 m²; × 100 = 70 g; × 1; → 0.07 → 0.070. IS-13 450 × 1000 = 0.45 m²; × 250 =
112.5 g → 0.1125 kg; 4. basamak tam yarı → yukarı → 0.113. IS-14 0.7 × 80 = 56 g; × 25 000 = 1 400 000 g →
1400 → 1400.000.

## many-sheets
decimals 2. S1 700 × 1000 = 0.7 m²; × 90 = 63 g; × 5000 = 315 000 g → 315 → 315.00.
S2 640 × 880 = 563 200 mm² = 0.5632 m²; × 115 = 64.768 g; × 2500 = 161 920 g → 161.92.
S3 720 × 1020 = 734 400 mm² = 0.7344 m²; × 300 = 220.32 g; × 1200 = 264 384 g → 264.384 → 3. basamak 4 → 264.38.
S4 610 × 860 = 524 600 mm² = 0.5246 m²; × 57 = 29.9022 g; × 15 000 = 448 533 g → 448.533 → 448.53.

## decimals-range
decimals 0: 640 × 900 × 90 × 12000.0 → 0.576 m² × 90 = 51.84 g × 12 000 = 622 080 g → 622.08 → 622.
700 × 1000 × 100 × 15 → 70 × 15 = 1050 g → 1.05 → 1. × 25 → 1750 g → 1.75 → 2.
1000 × 1000 × 500 × 1 → 1 m² × 500 = 500 g → 0.5 → tam yarı → 1. Nokta yazılmaz.
decimals 8: 1 × 1 × 1 × 5 = 5 / 10⁹ = 0.000000005 → 9. basamak tam yarı → 0.00000001.
210 × 297 × 80 × 1 = 0.0049896 → 0.00498960. 1 × 1 × 1 × 4 → 0.000000004 → 0.00000000.
450 × 1000 × 250 × 1 = 0.1125 → 0.11250000. 0.00000001³ × 1 = 10⁻²⁴ / 10⁹ = 10⁻³³ → 0.00000000.
decimals 9 (satırsız tabloda), -1 ve `"3"` şemaya uymaz → INVALID_INPUT.

## positive-values
decimals 8. En `0.00000001`, boy 1000, gramaj 1000, tabaka 1000: 10⁻⁸ × 10⁹ = 10 / 10⁹ = 10⁻⁸ → 0.00000001.
Boy ya da gramaj `0.00000001`, diğerleri 1000: aynı çarpım → 0.00000001.
En `0.00000000` ve boy `-0` sıfırdır, > 0 değil → INVALID_INPUT.

## sheets-integer
decimals 3, 700 × 1000 × 100 = 70 g/tabaka. `12000.0` = 12 000 → 840 000 g → 840.000. `1.00000000` = 1 →
0.070. `007` = 7 → 490 g → 0.490. `0012.000` = 12 → 840 g → 0.840. `1` → 0.070. Hücreler olduğu gibi kalır.
`1.00000001` tam sayı değil, `0` ve `-3` > 0 değil → INVALID_INPUT.

## fraction-digits-max
decimals 8. 700.12345678 × 1000 × 100 × 1 = 70 012 345.678 / 10⁹ = 0.070012345678 → 9. basamak 5 → 0.07001235.
En `700.123456789` (9 kesir basamağı) desene uymaz → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. decimals 0. En N, boy 1000, gramaj 1000, tabaka 1000: 10⁹ / 10⁹ = 1 → N (32 basamak).
En N.4 → N.4 → 0.4 < 0.5 → N. En 1000, boy 1000, gramaj 1000, tabaka N → N.
En N.5 → N.5 → tam yarı yukarı → 10³² (33 basamak) → INVALID_INPUT. En N, gramaj 10 000 → 10N (33 basamak) →
INVALID_INPUT.

## no-rows
columns [is, en, boy, g, adet], rows [] → columns + kg, rows []. Satırsızken decimals 9 ve tabloda olan
`output_column` INVALID_INPUT.

## blank-names
`output_column` `\\u200b` (sıfır genişlikli boşluk): `str.isspace()` false, ad geçerli. 700 × 1000 × 100 × 1 →
0.070 (decimals 3). `\\u00a0` (bölünmez boşluk) isspace true → INVALID_INPUT. Tabloda `"  "` sütunu varken
`sheets_column` `"  "` → INVALID_INPUT.

## half-up-tie
decimals 2. 500 × 1000 × 250 × 1: 0.5 m² × 250 = 125 g → 0.125 → 0.13. 540 × 1000 × 250: 135 g → 0.135 → 0.14.
580 × 1000 × 250: 145 g → 0.145 → 0.15 (half_even 0.14 verirdi). 1000 × 1000 × 401 × 5 = 2005 g → 2.005 → 2.01
(half_even 2.00 verirdi).

## not-a-tie
decimals 3. 450 × 1000 × 249.9999 = 0.45 × 249.9999 = 112.499955 g → 0.112499955 → 4. basamak 4 → 0.112.
450 × 1000 × 250.0001 = 112.500045 g → 0.112500045 → yarının üstü → 0.113.

## equal-decimal-forms
decimals 3. `0700` × `01000` × `0100` × `001` = 700 × 1000 × 100 × 1 → 0.070. `700.0` × `1000.00` ×
`100.000000` × `1.0` → 0.070. `0450.00` × `1000` × `0250` × `1` → 0.1125 → 0.113.

## duplicate-rows
decimals 2. İki aynı satır IS-1 640 × 880 × 115 × 2500 → her biri 161.92. Aynı iş kodu IS-1, 700 × 1000 × 90 ×
5000 → 315.00. Üç satır ayrı ayrı yazılır.

## exact-names
width `" en"`, height `boy`, grammage `Gramaj`, sheets `adet`, output `KG`, decimals 2. `en` ve `gramaj`
sütunlarındaki 999 kullanılmaz.
Satır 1: 700 × 1000 = 0.7 m²; × 100 = 70 g; × 10 = 700 g → 0.7 → 0.70.
Satır 2: 450 × 500 = 225 000 mm² = 0.225 m²; × 250 = 56.25 g; × 4 = 225 g → 0.225 → tam yarı → 0.23.
Tablodaki `kg` sütunu (`eski`, boş) aynen kalır.

## unchecked-columns
decimals 3. Sütunlar is, `" "`, not, en, boy, g, adet; adı geçmeyen üç sütun denetlenmez.
700 × 1000 × 100 × 1 → 0.070. 450 × 1000 × 250 × 1 → 0.1125 → 0.113.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, en="en", boy="boy", g="g", adet="adet", cikis="kg": {  # noqa: E731
    "table": tablo, "width_column": en, "height_column": boy, "grammage_column": g, "sheets_column": adet,
    "output_column": cikis, "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
S4 = ["en", "boy", "g", "adet"]
S4K = S4 + ["kg"]
IS5 = ["is", "en", "boy", "g", "adet"]
N = "9" * 32
TEK = [["A4", "210", "297", "80", "1"], ["A3", "297", "420", "80", "1"], ["SRA3", "320", "450", "300", "1"]]
ORN1 = [["IS-12", "700", "1000", "100", "1"], ["IS-13", "450", "1000", "250", "1"],
        ["IS-14", "700", "1000", "80", "25000"]]
TIRAJ = [["S1", "1. hamur", "700", "1000", "90", "5000"], ["S2", "kuse", "640", "880", "115", "2500"],
         ["S3", "karton", "720", "1020", "300", "1200"], ["S4", "ince", "610", "860", "57", "15000"]]
TIRAJ_S = ["siparis", "kagit", "en_mm", "boy_mm", "gr", "tabaka"]
D0 = [["640", "900", "90", "12000.0"], ["700", "1000", "100", "15"], ["700", "1000", "100", "25"],
      ["1000", "1000", "500", "1"]]
D8 = [["1", "1", "1", "5"], ["210", "297", "80", "1"], ["1", "1", "1", "4"], ["450", "1000", "250", "1"],
      ["0.00000001", "0.00000001", "0.00000001", "1"]]
POZ = [["0.00000001", "1000", "1000", "1000"], ["1000", "0.00000001", "1000", "1000"],
       ["1000", "1000", "0.00000001", "1000"]]
TAM = [["700", "1000", "100", "12000.0"], ["700", "1000", "100", "1.00000000"], ["700", "1000", "100", "007"],
       ["700", "1000", "100", "0012.000"], ["700", "1000", "100", "1"]]
BUYUK = [[N, "1000", "1000", "1000"], [N + ".4", "1000", "1000", "1000"], ["1000", "1000", "1000", N]]
YARI = [["500", "1000", "250", "1"], ["540", "1000", "250", "1"], ["580", "1000", "250", "1"],
        ["1000", "1000", "401", "5"]]
BICIM = [["0700", "01000", "0100", "001"], ["700.0", "1000.00", "100.000000", "1.0"],
         ["0450.00", "1000", "0250", "1"]]
YINELEN = [["IS-1", "640", "880", "115", "2500"], ["IS-1", "640", "880", "115", "2500"],
           ["IS-1", "700", "1000", "90", "5000"]]
AD_S = ["en", "boy", " en", "Gramaj", "gramaj", "adet", "kg"]
AD_R = [["999", "1000", "700", "100", "999", "10", "eski"], ["1", "500", "450", "250", "1", "4", ""]]
DEN_S = ["is", " ", "not", "en", "boy", "g", "adet"]
DEN_R = [["", "abc", "1,5", "700", "1000", "100", "1"], [" ", "", "-0", "450", "1000", "250", "1"]]
BIR = [["700", "1000", "100", "1"]]
VEKTORLER = [
    {"id": "single-sheet", "case": "typical", "covers": ["single-sheet"], "oracle": "single-sheet",
     "input": B(T(IS5, TEK), 6), "expected": SONUC(IS5 + ["kg"], EK(TEK, ["0.004990", "0.009979", "0.043200"]))},
    {"id": "contract-example", "case": "typical", "covers": ["half-up-tie", "many-sheets", "single-sheet"],
     "oracle": "contract-example",
     "input": B(T(["is", "en_mm", "boy_mm", "gramaj", "tabaka"], ORN1), 3, "en_mm", "boy_mm", "gramaj", "tabaka",
                "agirlik_kg"),
     "expected": SONUC(["is", "en_mm", "boy_mm", "gramaj", "tabaka", "agirlik_kg"],
                       EK(ORN1, ["0.070", "0.113", "1400.000"]))},
    {"id": "many-sheets", "case": "typical", "covers": ["many-sheets"], "oracle": "many-sheets",
     "input": B(T(TIRAJ_S, TIRAJ), 2, "en_mm", "boy_mm", "gr", "tabaka", "agirlik_kg"),
     "expected": SONUC(TIRAJ_S + ["agirlik_kg"], EK(TIRAJ, ["315.00", "161.92", "264.38", "448.53"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(S4, D0), 0), "expected": SONUC(S4K, EK(D0, ["622", "1", "2", "1"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(S4, D8), 8),
     "expected": SONUC(S4K, EK(D8, ["0.00000001", "0.00498960", "0.00000000", "0.11250000", "0.00000000"]))},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": B(T(S4, []), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(S4, BIR), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(S4, BIR), "3")},
    {"id": "positive-minimum", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-values",
     "input": B(T(S4, POZ), 8), "expected": SONUC(S4K, EK(POZ, ["0.00000001", "0.00000001", "0.00000001"]))},
    {"id": "width-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": B(T(S4, [["700", "1000", "100", "1"], ["0.00000000", "1000", "100", "1"]]), 3)},
    {"id": "height-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": B(T(S4, [["700", "-0", "100", "1"]]), 3)},
    {"id": "sheets-integer-forms", "case": "boundary", "covers": ["equal-decimal-forms", "sheets-integer"],
     "oracle": "sheets-integer", "input": B(T(S4, TAM), 3),
     "expected": SONUC(S4K, EK(TAM, ["840.000", "0.070", "0.490", "0.840", "0.070"]))},
    {"id": "sheets-near-integer", "case": "invalid", "covers": ["sheets-integer"], "oracle": "sozlesme",
     "input": B(T(S4, [["700", "1000", "100", "1.00000001"]]), 3)},
    {"id": "sheets-zero", "case": "invalid", "covers": ["sheets-integer"], "oracle": "sozlesme",
     "input": B(T(S4, [["700", "1000", "100", "0"]]), 3)},
    {"id": "sheets-negative", "case": "invalid", "covers": ["sheets-integer"], "oracle": "sozlesme",
     "input": B(T(S4, [["700", "1000", "100", "-3"]]), 3)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(S4, [["700.12345678", "1000", "100", "1"]]), 8),
     "expected": SONUC(S4K, [["700.12345678", "1000", "100", "1", "0.07001235"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(S4, [["700.123456789", "1000", "100", "1"]]), 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(S4, BUYUK), 0), "expected": SONUC(S4K, EK(BUYUK, [N, N, N]))},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(S4, [[N + ".5", "1000", "1000", "1000"]]), 0)},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(S4, [[N, "1000", "10000", "1000"]]), 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(IS5, []), 2), "expected": SONUC(IS5 + ["kg"], [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(IS5, []), 2, cikis="is")},
    {"id": "output-name-zero-width-space", "case": "boundary", "covers": ["blank-names"], "oracle": "blank-names",
     "input": B(T(S4, BIR), 3, cikis="\u200b"), "expected": SONUC(S4 + ["\u200b"], EK(BIR, ["0.070"]))},
    {"id": "output-name-nbsp", "case": "invalid", "covers": ["blank-names"], "oracle": "sozlesme",
     "input": B(T(S4, BIR), 3, cikis="\u00a0")},
    {"id": "sheets-name-blank", "case": "invalid", "covers": ["blank-names"], "oracle": "sozlesme",
     "input": B(T(["en", "boy", "g", "  "], BIR), 3, adet="  ")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(S4, YARI), 2), "expected": SONUC(S4K, EK(YARI, ["0.13", "0.14", "0.15", "2.01"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(S4, [["450", "1000", "249.9999", "1"], ["450", "1000", "250.0001", "1"]]), 3),
     "expected": SONUC(S4K, [["450", "1000", "249.9999", "1", "0.112"], ["450", "1000", "250.0001", "1", "0.113"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(S4, BICIM), 3), "expected": SONUC(S4K, EK(BICIM, ["0.070", "0.070", "0.113"]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": B(T(IS5, YINELEN), 2), "expected": SONUC(IS5 + ["kg"], EK(YINELEN, ["161.92", "161.92", "315.00"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "half-up-tie"], "oracle": "exact-names",
     "input": B(T(AD_S, AD_R), 2, en=" en", g="Gramaj", cikis="KG"),
     "expected": SONUC(AD_S + ["KG"], EK(AD_R, ["0.70", "0.23"]))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": B(T(DEN_S, DEN_R), 3), "expected": SONUC(DEN_S + ["kg"], EK(DEN_R, ["0.070", "0.113"]))},
    # önkoşullar ve şema
    {"id": "grammage-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S4, [["700", "1000", "100", "1"], ["450", "1000", "250", "1"], ["700", "1000", "", "1"]]), 3)},
    {"id": "grammage-comma", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S4, [["700", "1000", "80,0", "1"]]), 3)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S4K, [["700", "1000", "100", "1", ""]]), 3)},
    {"id": "width-height-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S4, BIR), 3, boy="en")},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["en", "boy", "Gramaj", "adet"], BIR), 3, g="gramaj")},
    {"id": "name-not-trimmed", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(S4, BIR), 3, en=" en")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S4, [["700", "1000", "100", "1"], ["700", "1000", "100"]]), 3)},
    {"id": "missing-sheets-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(S4, BIR), 3).items() if k != "sheets_column"}},
    {"id": "extra-unit-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(S4, BIR), 3), "unit": "kg"}},
]
