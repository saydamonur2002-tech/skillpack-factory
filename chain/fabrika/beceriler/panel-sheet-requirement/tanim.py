from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "panel-sheet-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Estimate the whole number of panel sheets needed per row from a total part area, the sheet size in mm "
            "and a waste percentage, by area and rounded up, and append it as a new column of the shared table.")
GOVDE = (
    "Her satırda toplam parça alanı, levha ölçüsü (boy × en, mm) ve fire oranından gereken tam levha sayısını alan "
    "bazlı tahminle (yukarı yuvarlayarak) hesaplar ve `output_column` adıyla tablonun sonuna ekler. Diğer sütunlar, "
    "hücreler ve satır sırası değişmez; satırlar bağımsızdır (birleştirme ya da toplama yok).\n\n"
    "Girdi: `table`, `area_column`, `area_unit` (`\"m2\"` ya da `\"mm2\"`, harf duyarlı), `sheet_length_mm`, "
    "`sheet_width_mm`, `waste_percent` (her biri `{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam "
    "olarak bir alan) ve `output_column`; altısı zorunlu, başka alan yok. Sütun olarak verilen bütün adlar "
    "birbirinden farklıdır.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç). Alan ≥ 0 (`-0` sıfır, geçerli); "
    "levha boyu ve eni > 0 mm (`-0` geçersiz); fire yüzde, 0 ≤ fire ≤ 100 (`-0` sıfır, geçerli). Sabitler JSON "
    "metnidir ve satır olmasa da denetlenir; `area_unit` de satır olmasa da denetlenir.\n"
    "- k = 1 000 000 (`m2`) ya da 1 (`mm2`). x = alan × k × (100 + fire) / (100 × boy × en), kesin kesir; fire net "
    "alana eklenen paydır (verim kaybı değil).\n"
    "- N = ⌈x⌉: x tam sayıysa değişmez, değilse bir üst tam sayı; alan 0 ise N = 0. Başka yuvarlama yok. N ondalıksız, "
    "baştaki sıfırsız tam sayı metni olarak yazılır. N ≥ 10^32 ise girdi geçersizdir.\n"
    "- Yerleşim, kesim payı, damar yönü, kenar kırpması ve artık kullanımı modellenmez; sonuç alan bazlı tahmindir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır (birebir dizgi eşitliği); "
    "`output_column` boş değildir ve tabloda yoktur. Adı geçmeyen sütunlar denetlenmez, aynen taşınır. Adı geçen "
    "sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı "
    "eklenir.")
SUTUN_YA_DA_SABIT = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "area_column", "area_unit", "sheet_length_mm", "sheet_width_mm", "waste_percent",
                 "output_column"],
    "description": "Alan tablosu, alan sütun adı ve birimi, levha boyu ve eni (sütun ya da sabit, mm), fire yüzdesi "
                   "(sütun ya da sabit) ve yeni sütun adı.",
    "properties": {
        "table": TABLO, "area_column": SUTUN_ADI, "area_unit": {"enum": ["m2", "mm2"]},
        "sheet_length_mm": SUTUN_YA_DA_SABIT, "sheet_width_mm": SUTUN_YA_DA_SABIT,
        "waste_percent": SUTUN_YA_DA_SABIT, "output_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["m2-constant-sheet", "mixed-sources", "mm2-column-sheet"]
SINIRLAR = ["area-unit-exact", "area-zero", "ceiling-integer", "fraction-digits-max", "n-digits-max", "no-rows",
            "sheet-positive", "waste-range"]
UCLAR = ["ceiling-not-rounding", "decimal-forms", "exact-names", "independent-rows", "swapped-dimensions",
         "unreferenced-cells", "waste-added-not-yield"]
KAPSAM = {
    "m2-constant-sheet": "Sözleşme Örnek 1: alan m², levha 2800 × 2070 ve fire 0 sabit; 17.388 m² tam 3 levha.",
    "mm2-column-sheet": "Sözleşme Örnek 2: alan mm², levha boyu, eni ve fire sütundan.",
    "mixed-sources": "Boy ve fire sütundan, en sabit, alan m²; çok küçük fire tam sayıyı bir üste taşır.",
    "area-unit-exact": "`m2` ve `mm2` geçerli; `M2` (satırsız tabloda da) ve `m²` INVALID_INPUT.",
    "area-zero": "Alan `0`, `-0`, `0.000` → `0`; en küçük pozitif alan `0.00000001` → `1`; `-0.00000001` "
                 "INVALID_INPUT.",
    "sheet-positive": "Levha boyu ve eni `0.00000001` geçerli; `0`, `-0` ve eksi değer (sütunda ya da sabitte) "
                      "INVALID_INPUT.",
    "waste-range": "Fire `0`, `-0`, `99.99999999` ve `100` geçerli; `100.00000001` ve `-0.00000001` INVALID_INPUT.",
    "ceiling-integer": "Tam levha katı alan değişmez (1, 3); bir mm² kesri fazlası bir üst tam sayı; bir kesir eksiği "
                       "aynı tam sayı.",
    "n-digits-max": "N = 32 dokuz geçerli (mm² ve m², fire 100 ile ikiye katlanan alan dahil); tavanla ya da m² çevrimiyle 10^32'ye ulaşan N INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı alan ve levha ölçüsü kesin işlenir; 9 kesir basamağı hücrede ya da "
                           "sabitte INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sütun adı eklenir; birim, sabitler ve sütun adları yine denetlenir.",
    "ceiling-not-rounding": "Yuvarlama yalnız tavandır: 1.2 → 2, 2.5 → 3, 0.1 → 1 (`half_up` değil).",
    "waste-added-not-yield": "Fire net alana eklenir: 2 levhalık alan %50 fireyle 3 levha (net/(1−f) ile 4 olurdu).",
    "swapped-dimensions": "Levha boyu enden küçük verilebilir; çarpım değişmez.",
    "decimal-forms": "`017.388`, `02800`, `2070.00`, `-0`, `5.796000` sayısal değeriyle işlenir; hücreler aynen kalır.",
    "independent-rows": "Aynı malzeme kodlu ve birebir aynı satırlar ayrı ayrı hesaplanır; levha sayıları toplanmaz.",
    "unreferenced-cells": "Adı geçmeyen sütundaki boş ya da sayı olmayan hücreler denetlenmez, aynen taşınır.",
    "exact-names": "Yalnız boşluktan oluşan `\" \"` sütun adı geçerlidir; `Alan` ile `alan` farklıdır (çıkış adı "
                   "`Levha`, tabloda `levha` varken geçerli; yanlış harfli kaynak adı INVALID_INPUT).",
}
ORNEK_GECERLI = "m2-constant-sheet"
ORNEK_GECERSIZ = "area-unit-case"
OGRETI = ("Gereken levha sayısı, fireli brüt alanın tek levha alanına kesin bölümünün tavanıdır: brüt = net × "
          "(1 + fire/100). Bölüm tam sayıysa değişmez, değilse bir üst tam sayıya çıkar; başka yuvarlama yoktur. "
          "Alan birimi m² ise 1 000 000 ile mm²'ye çevrilir. Sonuç alan bazlı alt tahmindir; yerleşim modellenmez.")
KAYNAK = ("Formül: dikdörtgen alanı = en × boy (tanım); 1 m² = 1 000 000 mm² (NIST SP 811); tavan işlevi ⌈x⌉ "
          "(matematiksel tanım). Beklenen levha sayıları beceri koşusundan önce sözleşmeden elle hesaplandı; yalnız "
          "aritmetik denetimi için `fractions.Fraction` ile tek tek bölüm ve tavan karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda x = alan × k × (100 + fire) / (100 × boy × en), k = 10^6 (m2) ya da 1 (mm2); N = ⌈x⌉.
Çıkış sütunu girdinin en sonuna eklenir; girdi hücreleri olduğu gibi kalır.

Varsayımlar ve sessiz noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Sözleşme `area_unit` için yalnız iki birebir metni tanır; şema `enum` ile denetlenir.
- Sözleşmenin sessiz kaldığı bir noktayı sınayan vektör yazılmadı.

## m2-constant-sheet
Levha 2800 × 2070 = 5 796 000 mm², fire 0. MDF18 17.388 m² = 17 388 000 mm² → 17 388 000 / 5 796 000 = 3 (tam) → 3.
SUNTA18 10 500 000 / 5 796 000 = 125/69 ≈ 1.81 → 2. HDF3 0 → 0.

## mm2-column-sheet
A: levha 2440 × 1220 = 2 976 800; 3 660 000 × 110 / 100 = 4 026 000; / 2 976 800 = 165/122 ≈ 1.352 → 2.
B: 4 762 880 × 1.25 = 5 953 600 = 2 × 2 976 800 → 2 (tam). C: levha 3660 × 1830 = 6 697 800; 25 000 000 × 1.125 =
28 125 000; / 6 697 800 = 15625/3721 ≈ 4.199 → 5.

## mixed-sources
Boy sütundan, en sabit 1830, fire sütundan, alan m². `not` sütunu denetlenmez.
P1 boy 3660: levha 6 697 800; 10 m² × 1.05 = 10 500 000; / 6 697 800 ≈ 1.568 → 2.
P2 boy 2800: levha 5 124 000; 24 500 000 / 5 124 000 ≈ 4.781 → 5.
P3: 5 124 000 / 5 124 000 = 1 → 1.
P4 fire 0.00000001: x = 1 × 100.00000001 / 100 = 1.0000000001 → 2.

## area-unit-exact
`M2` (harf) ve `m²` (simge) → INVALID_INPUT; satırsız tabloda `M2` de INVALID_INPUT.

## area-zero
mm2, levha 1000 × 1000 = 10^6, fire 100. `0`, `-0`, `0.000` → x = 0 → 0. `0.00000001` → 10^-8 × 2 / 10^6 = 2 × 10^-14
→ 1. Alan `-0.00000001` → INVALID_INPUT.

## sheet-positive
mm2, boy sabit 0.00000001, en sütundan, fire 0. 0.00000001 / (0.00000001 × 1) = 1 → 1. 0.00000003 / (0.00000001 × 2)
= 1.5 → 2. En sabit `0`, boy sabit `-0`, ikinci satırda en hücresi `0` → INVALID_INPUT.

## waste-range
mm2, alan 1 000 000, levha 1000 × 1000. fire 0 → 1; 100 → 2; -0 → 1; 99.99999999 → 1.9999999999 → 2.
Sabit `100.00000001` ve hücre `-0.00000001` → INVALID_INPUT.

## ceiling-integer
mm2, levha 2440 × 1220 = 2 976 800, fire 0. 2 976 800 → 1; 2 976 800.00000001 → 1 + 10^-8/2 976 800 → 2;
8 930 400 = 3 × 2 976 800 → 3; 8 930 399.99999999 → 3'ün hemen altı → 3; 8 930 400.00000001 → 4; 1 → 1.

## n-digits-max
N = 99999999999999999999999999999999 (32 dokuz). mm2, levha 1 × 1, fire sütundan.
N, fire 0 → N. 49999999999999999999999999999999.5, fire 100 → × 2 = N → N.
99999999999999999999999999999998.5, fire 0 → N − 0.5 → ⌈⌉ = N.
m2: 26 dokuz × 10^6 = 99999999999999999999999999000000 (32 basamak) → aynen.
Geçersiz: N + 0.5, fire 0 → ⌈⌉ = 10^32; m2 10^26 × 10^6 = 10^32 → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı değerler sheet-positive ve area-zero vektörlerinde kesin işlendi. Alan `1.000000001` ve en sabiti
`1220.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Satırsız tablo, sabit ya da sütun kaynakları: columns + `levha`, rows []. Satırsızken birim `M2`, fire sabiti `101`,
en sabiti `0` → INVALID_INPUT.

## ceiling-not-rounding
mm2, levha 1000 × 1000, fire 0: 1 200 000 → 1.2 → 2; 2 500 000 → 2.5 → 3; 100 000 → 0.1 → 1;
4 000 000.00000001 → 4.00000000000001 → 5.

## waste-added-not-yield
mm2, levha 10^6, fire sütundan: 2 000 000 + %50 → 3 → 3 (verim kaybı yorumu 2/0.5 = 4 verirdi);
1 000 000 + %25 → 1.25 → 2; 4 000 000 + %25 → 5 → 5 (verim yorumu 5.33 → 6); 600 000 + %50 → 0.9 → 1.

## swapped-dimensions
Boy 1220, en 2440 (ters sıra): 3 660 000 + %10 → 165/122 → 2; 5 953 600 + %0 → 2 (tam).

## decimal-forms
m2, boy `02800`, en `2070.00`, fire `-0` → levha 5 796 000, fire 0. `017.388` → 3; `-0` → 0; `5.796000` → 1.

## independent-rows
m2, levha 2800 × 2070, fire 0. MDF18 10.5 iki kez → her biri 125/69 → 2; MDF18 2 → 2 000 000 / 5 796 000 ≈ 0.345 → 1.
Toplansaydı 23 m² → 3.97 → 4 olurdu; toplama yok. `not` sütunundaki `` ve `abc` aynen taşınır.

## exact-names
Alan sütunu adı `" "`, çıkış adı `Levha` (tabloda `levha` var, farklı ad). mm2 1 000 000 / 10^6 → 1.
`area_column` `Alan` iken tabloda yalnız `alan` → INVALID_INPUT.

## Geçersiz girdiler (sözleşme)
Çıkış adı tabloda var; boy ve en aynı sütun; sabit sayı (metin değil); eksik alan; fazla alan; boşluklu alan
hücresi `" 10.5"` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, alan, birim, boy, en, fire, cikti="levha": {  # noqa: E731
    "table": tablo, "area_column": alan, "area_unit": birim, "sheet_length_mm": boy, "sheet_width_mm": en,
    "waste_percent": fire, "output_column": cikti}
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
A = ["a"]
AL = ["a", "levha"]
AF = ["a", "f"]
AFL = ["a", "f", "levha"]
ORNEK1 = [["MDF18", "17.388"], ["SUNTA18", "10.5"], ["HDF3", "0"]]
ORNEK2 = [["A", "3660000", "2440", "1220", "10"], ["B", "4762880", "2440", "1220", "25"],
          ["C", "25000000", "3660", "1830", "12.5"]]
KARMA = [["P1", "10", "3660", "5", ""], ["P2", "24.5", "2800", "0", "abc"], ["P3", "5.124", "2800", "0", "-"],
         ["P4", "5.124", "2800", "0.00000001", "x"]]
SIFIR = [["0"], ["-0"], ["0.000"], ["0.00000001"]]
INCE = [["0.00000001", "1"], ["0.00000003", "2"]]
FIRE = [["1000000", "0"], ["1000000", "100"], ["1000000", "-0"], ["1000000", "99.99999999"]]
TAVAN = [["2976800"], ["2976800.00000001"], ["8930400"], ["8930399.99999999"], ["8930400.00000001"], ["1"]]
BUYUK = [[N, "0"], ["4" + "9" * 31 + ".5", "100"], ["9" * 31 + "8.5", "0"]]
YUVARLAMA = [["1200000"], ["2500000"], ["100000"], ["4000000.00000001"]]
VERIM = [["2000000", "50"], ["1000000", "25"], ["4000000", "25"], ["600000", "50"]]
TERS = [["3660000", "1220", "2440", "10"], ["5953600", "1220", "2440", "0"]]
YAZIM = [["MDF", "017.388"], ["X", "-0"], ["Y", "5.796000"]]
AYNI = [["MDF18", "10.5", ""], ["MDF18", "10.5", "abc"], ["MDF18", "2", ""]]
S1 = lambda tablo, **k: B(tablo, "alan_m2", "m2", SAB("2800"), SAB("2070"), SAB("0"), **k)  # noqa: E731
M1 = lambda tablo, fire="0": B(tablo, "a", "mm2", SAB("1000"), SAB("1000"), SAB(fire))  # noqa: E731
VEKTORLER = [
    {"id": "m2-constant-sheet", "case": "typical", "covers": ["area-unit-exact", "m2-constant-sheet"],
     "oracle": "m2-constant-sheet",
     "input": S1(T(["malzeme", "alan_m2"], ORNEK1)),
     "expected": SONUC(["malzeme", "alan_m2", "levha"], EK(ORNEK1, ["3", "2", "0"]))},
    {"id": "mm2-column-sheet", "case": "typical", "covers": ["area-unit-exact", "mm2-column-sheet"],
     "oracle": "mm2-column-sheet",
     "input": B(T(["malzeme", "alan", "boy", "en", "fire"], ORNEK2), "alan", "mm2", SUT("boy"), SUT("en"),
                SUT("fire"), "levha_adet"),
     "expected": SONUC(["malzeme", "alan", "boy", "en", "fire", "levha_adet"], EK(ORNEK2, ["2", "2", "5"]))},
    {"id": "mixed-sources", "case": "typical", "covers": ["mixed-sources", "unreferenced-cells"],
     "oracle": "mixed-sources",
     "input": B(T(["kod", "alan", "boy", "fire", "not"], KARMA), "alan", "m2", SUT("boy"), SAB("1830"),
                SUT("fire")),
     "expected": SONUC(["kod", "alan", "boy", "fire", "not", "levha"], EK(KARMA, ["2", "5", "1", "2"]))},
    # sınırlar
    {"id": "area-unit-case", "case": "invalid", "covers": ["area-unit-exact"], "oracle": "sozlesme",
     "input": B(T(["malzeme", "alan_m2"], ORNEK1), "alan_m2", "M2", SAB("2800"), SAB("2070"), SAB("0"))},
    {"id": "area-unit-symbol", "case": "invalid", "covers": ["area-unit-exact"], "oracle": "sozlesme",
     "input": B(T(["malzeme", "alan_m2"], ORNEK1), "alan_m2", "m²", SAB("2800"), SAB("2070"), SAB("0"))},
    {"id": "area-zero", "case": "boundary", "covers": ["area-zero"], "oracle": "area-zero",
     "input": M1(T(A, SIFIR), "100"), "expected": SONUC(AL, EK(SIFIR, ["0", "0", "0", "1"]))},
    {"id": "area-negative", "case": "invalid", "covers": ["area-zero"], "oracle": "sozlesme",
     "input": M1(T(A, [["1000000"], ["-0.00000001"]]))},
    {"id": "sheet-tiny", "case": "boundary", "covers": ["fraction-digits-max", "sheet-positive"],
     "oracle": "sheet-positive",
     "input": B(T(["a", "w"], INCE), "a", "mm2", SAB("0.00000001"), SUT("w"), SAB("0")),
     "expected": SONUC(["a", "w", "levha"], EK(INCE, ["1", "2"]))},
    {"id": "sheet-zero-constant", "case": "invalid", "covers": ["sheet-positive"], "oracle": "sozlesme",
     "input": S1(T(["malzeme", "alan_m2"], ORNEK1)) | {"sheet_width_mm": SAB("0")}},
    {"id": "sheet-negative-zero-constant", "case": "invalid", "covers": ["sheet-positive"], "oracle": "sozlesme",
     "input": M1(T(A, [["1"]])) | {"sheet_length_mm": SAB("-0")}},
    {"id": "sheet-zero-cell", "case": "invalid", "covers": ["sheet-positive"], "oracle": "sozlesme",
     "input": B(T(["a", "w"], [["1", "1220"], ["1", "0"]]), "a", "mm2", SAB("2440"), SUT("w"), SAB("0"))},
    {"id": "waste-bounds", "case": "boundary", "covers": ["waste-range"], "oracle": "waste-range",
     "input": B(T(AF, FIRE), "a", "mm2", SAB("1000"), SAB("1000"), SUT("f")),
     "expected": SONUC(AFL, EK(FIRE, ["1", "2", "1", "2"]))},
    {"id": "waste-over", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": M1(T(A, [["1"]]), "100.00000001")},
    {"id": "waste-negative", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": B(T(AF, [["1", "0"], ["1", "-0.00000001"]]), "a", "mm2", SAB("1000"), SAB("1000"), SUT("f"))},
    {"id": "ceiling-integer", "case": "boundary", "covers": ["ceiling-integer"], "oracle": "ceiling-integer",
     "input": B(T(A, TAVAN), "a", "mm2", SAB("2440"), SAB("1220"), SAB("0")),
     "expected": SONUC(AL, EK(TAVAN, ["1", "2", "3", "3", "4", "1"]))},
    {"id": "n-digits-max", "case": "boundary", "covers": ["n-digits-max"], "oracle": "n-digits-max",
     "input": B(T(AF, BUYUK), "a", "mm2", SAB("1"), SAB("1"), SUT("f")),
     "expected": SONUC(AFL, EK(BUYUK, [N, N, N]))},
    {"id": "n-digits-max-m2", "case": "boundary", "covers": ["n-digits-max"], "oracle": "n-digits-max",
     "input": B(T(A, [["9" * 26]]), "a", "m2", SAB("1"), SAB("1"), SAB("0")),
     "expected": SONUC(AL, [["9" * 26, "9" * 26 + "000000"]])},
    {"id": "n-digits-over-ceiling", "case": "invalid", "covers": ["n-digits-max"], "oracle": "sozlesme",
     "input": B(T(A, [[N + ".5"]]), "a", "mm2", SAB("1"), SAB("1"), SAB("0"))},
    {"id": "n-digits-over-m2", "case": "invalid", "covers": ["n-digits-max"], "oracle": "sozlesme",
     "input": B(T(A, [["1" + "0" * 26]]), "a", "m2", SAB("1"), SAB("1"), SAB("0"))},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": M1(T(A, [["1.000000001"]]))},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": M1(T(A, [["1"]])) | {"sheet_width_mm": SAB("1220.000000001")}},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": S1(T(["malzeme", "alan_m2"], [])), "expected": SONUC(["malzeme", "alan_m2", "levha"], [])},
    {"id": "no-rows-column", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["alan", "boy", "en", "fire"], []), "alan", "mm2", SUT("boy"), SUT("en"), SUT("fire")),
     "expected": SONUC(["alan", "boy", "en", "fire", "levha"], [])},
    {"id": "no-rows-bad-unit", "case": "invalid", "covers": ["area-unit-exact", "no-rows"], "oracle": "sozlesme",
     "input": B(T(A, []), "a", "M2", SAB("1"), SAB("1"), SAB("0"))},
    {"id": "no-rows-bad-waste", "case": "invalid", "covers": ["no-rows", "waste-range"], "oracle": "sozlesme",
     "input": M1(T(A, []), "101")},
    {"id": "no-rows-zero-sheet", "case": "invalid", "covers": ["no-rows", "sheet-positive"], "oracle": "sozlesme",
     "input": M1(T(A, [])) | {"sheet_width_mm": SAB("0")}},
    # uçlar
    {"id": "ceiling-not-rounding", "case": "edge", "covers": ["ceiling-not-rounding"],
     "oracle": "ceiling-not-rounding", "input": M1(T(A, YUVARLAMA)),
     "expected": SONUC(AL, EK(YUVARLAMA, ["2", "3", "1", "5"]))},
    {"id": "waste-added-not-yield", "case": "edge", "covers": ["waste-added-not-yield"],
     "oracle": "waste-added-not-yield",
     "input": B(T(AF, VERIM), "a", "mm2", SAB("1000"), SAB("1000"), SUT("f")),
     "expected": SONUC(AFL, EK(VERIM, ["3", "2", "5", "1"]))},
    {"id": "swapped-dimensions", "case": "edge", "covers": ["swapped-dimensions"], "oracle": "swapped-dimensions",
     "input": B(T(["a", "l", "w", "f"], TERS), "a", "mm2", SUT("l"), SUT("w"), SUT("f")),
     "expected": SONUC(["a", "l", "w", "f", "levha"], EK(TERS, ["2", "2"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(["malzeme", "alan_m2"], YAZIM), "alan_m2", "m2", SAB("02800"), SAB("2070.00"), SAB("-0")),
     "expected": SONUC(["malzeme", "alan_m2", "levha"], EK(YAZIM, ["3", "0", "1"]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows", "unreferenced-cells"],
     "oracle": "independent-rows", "input": S1(T(["malzeme", "alan_m2", "not"], AYNI)),
     "expected": SONUC(["malzeme", "alan_m2", "not", "levha"], EK(AYNI, ["2", "2", "1"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(["levha", " "], [["x", "1000000"]]), " ", "mm2", SAB("1000"), SAB("1000"), SAB("0"), "Levha"),
     "expected": SONUC(["levha", " ", "Levha"], [["x", "1000000", "1"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["alan"], [["1"]]), "Alan", "mm2", SAB("1000"), SAB("1000"), SAB("0"))},
    # önkoşullar ve şema
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": S1(T(["malzeme", "alan_m2"], ORNEK1), cikti="alan_m2")},
    {"id": "same-source-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["a", "s"], [["1", "1000"]]), "a", "mm2", SUT("s"), SUT("s"), SAB("0"))},
    {"id": "constant-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": M1(T(A, [["1"]])) | {"sheet_length_mm": {"constant": 2800}}},
    {"id": "cell-spaces", "case": "invalid", "oracle": "sozlesme",
     "input": S1(T(["malzeme", "alan_m2"], [["MDF18", "17.388"], ["SUNTA18", " 10.5"]]))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in M1(T(A, [["1"]])).items() if k != "waste_percent"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": M1(T(A, [["1"]])) | {"kerf_mm": "4"}},
]
