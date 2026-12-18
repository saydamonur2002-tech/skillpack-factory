from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "print-sheet-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute per row the net, waste and total press sheets from print run, forme count, formes per sheet "
            "and waste rate, exactly with two ceilings, and append them as three columns of the shared table.")
GOVDE = (
    "Her satırda tiraj, forma sayısı, tabaka başına forma ve fire oranından net tabaka, fire tabakası ve toplam "
    "tabaka ihtiyacını hesaplar ve `net_sheets`, `waste_sheets`, `total_sheets` adlı üç sütunu sırasıyla tablonun "
    "sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak genel matbaacılık tanımlarıdır (forma: bir "
    "tabakaya dizilip basılan ve katlanan sayfa grubu; tabaka: baskı makinesine giren kâğıt; fire: net ihtiyacın "
    "üstüne eklenen pay); formül bu sözleşmede tanımlanır.\n\n"
    "Girdi: `table`, `copies_column`, `formes_column`, `formes_per_sheet_column`, `waste_rate_column`; başka alan "
    "yok; dördü de zorunlu; dört sütun adı birbirinden farklı. Dört değer de satır başına sütundan okunur; istekte "
    "sabit değer alanı yoktur.\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç). Boş hücre, baştaki ya da sondaki "
    "boşluk, virgül, `%`, üslü yazım geçersizdir.\n"
    "- Tiraj tam sayı değerli (`1000.0` = 1000) ve > 0. Forma > 0 ve 2 ile çarpımı tam sayı (tam ya da yarım "
    "forma). Tabaka başına forma tam sayı değerli ve ≥ 1. Fire oranı 0 ≤ f < 1 (`-0` sıfırdır; yüzde değil oran).\n"
    "- net = ⌈tiraj × forma / tabaka_başı_forma⌉; toplam = ⌈net × (1 + f)⌉ (ek fire; `net / (1 − f)` değil); "
    "fire_tabakası = toplam − net. Kesin kesir; ara değer yuvarlanmaz; yalnız bu iki tavan adımı vardır.\n"
    "- Üç sonuç ondalık noktasız, baştaki sıfırsız tam sayı metnidir (`0`; `-0` yazılmaz). Herhangi biri ≥ 10^32 "
    "ise bütün girdi geçersizdir; ara çarpım bu sınırla denetlenmez.\n\n"
    "Önkoşullar: adı geçen dört sütun tabloda vardır (birebir, harf duyarlı dizgi eşitliği; kırpma yok); üç çıktı "
    "adından hiçbiri girdi tablosunda yoktur; her satır başlık genişliğinde ve her hücre JSON dizgisidir. Adı "
    "geçmeyen sütunlar denetlenmez ve aynen kopyalanır. Aynı değerli satırlar birleştirilmez. Kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: üç sütun adı eklenir, `rows` boş; sütun adı "
    "koşulları yine denetlenir.\n\n"
    "Kapsam dışı: kâğıt ebadı, dizim, kesim, mürekkep, kalıp ve fiyat. Çıktı matbaa teklifi, resmî ISBN tahsisi, "
    "telif sözleşmesi ya da eğitim düzeyi belgesi değildir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "copies_column", "formes_column", "formes_per_sheet_column", "waste_rate_column"],
    "description": "Tablo ve tiraj, forma sayısı, tabaka başına forma ve fire oranı sütunlarının adları.",
    "properties": {
        "table": TABLO, "copies_column": SUTUN_ADI, "formes_column": SUTUN_ADI,
        "formes_per_sheet_column": SUTUN_ADI, "waste_rate_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["contract-example", "half-formes", "multi-forme-sheets"]
SINIRLAR = ["copies-positive-integer", "decimal-digits-max", "formes-half-step", "formes-per-sheet-integer",
            "no-rows", "result-digits-max", "waste-range"]
UCLAR = ["added-waste-not-divided", "ceiling-not-rounding", "decimal-forms", "exact-names", "independent-rows",
         "intermediate-not-limited", "tiny-waste-adds-sheet", "unreferenced-cells"]
KAPSAM = {
    "contract-example": "Sözleşme örneği: tam bölünen, yukarı yuvarlanan, sıfır fireli, yarım formalı ve büyük "
                        "tirajlı beş satır.",
    "half-formes": "Yarım forma değerleri (`0.5`, `1.5`, `7.5`, `12.5`) tabaka başına 1, 2 ve 4 forma ile.",
    "multi-forme-sheets": "Tabaka başına 4, 8, 2 ve 16 forma; net ve toplam ayrı ayrı yukarı yuvarlanır.",
    "copies-positive-integer": "Tiraj `1`, `1.0`, `1.00000000` geçerli; `0` ve `1000.00000001` INVALID_INPUT.",
    "formes-half-step": "Forma `0.5`, `0.50000000`, `12.50000000` geçerli; `0` ve `12.50000001` INVALID_INPUT.",
    "formes-per-sheet-integer": "Tabaka başına `1`, `1.00000000`, `2.0`, `64` geçerli; `0` ve `1.5` INVALID_INPUT.",
    "waste-range": "Fire `0`, `-0`, `-0.0`, `0.00000000`, `0.00000001`, `0.99999999` geçerli; `1` ve "
                   "`-0.00000001` INVALID_INPUT.",
    "result-digits-max": "32 dokuzluk net ve toplam geçerli (tavanla ulaşılan dahil); tavanla ya da fireyle "
                         "10^32'ye ulaşan sonuç INVALID_INPUT.",
    "decimal-digits-max": "32 tam ve 8 kesir basamaklı hücre geçerli; 9 kesir basamaklı ya da 33 basamaklı tiraj "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç sütun adı eklenir; girdi tablosunda `waste_sheets` varsa satırsız da "
               "INVALID_INPUT.",
    "ceiling-not-rounding": "Yalnız tavan: 1.1 → 2, 2.5 → 3, 1/3 → 1, toplam 100.1 → 101 (`half_up` değil).",
    "added-waste-not-divided": "Fire net üstüne eklenir: 100 × 1.5 = 150 (net/(1−f) ile 200 olurdu).",
    "tiny-waste-adds-sheet": "Sıfırdan büyük en küçük fire (`0.00000001`) bir fire tabakası ekler.",
    "intermediate-not-limited": "Tiraj × forma 33 basamak olsa da yazılan sonuç 32 basamakta kalırsa geçerli.",
    "decimal-forms": "`02000`, `012`, `02`, `0.030`, `2000.0`, `12.50`, `00.04` sayısal değeriyle işlenir; hücreler "
                     "aynen kalır.",
    "independent-rows": "Aynı kodlu ve birebir aynı satırlar ayrı ayrı hesaplanır, birleştirilmez.",
    "unreferenced-cells": "Adı geçmeyen sütundaki boş, boşluklu, virgüllü ya da sayı olmayan hücreler aynen taşınır.",
    "exact-names": "Yalnız boşluktan oluşan `\" \"` sütun adı geçerli; `Fire` ile `fire`, `Net_sheets` ile "
                   "`net_sheets` farklıdır; tabloda yalnız `tiraj` varken `Tiraj` INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example"
ORNEK_GECERSIZ = "waste-one"
OGRETI = ("Net tabaka, tiraj × forma / tabaka başına forma bölümünün tavanıdır. Fire net ihtiyacın üstüne eklenir: "
          "toplam = ⌈net × (1 + f)⌉, fire tabakası = toplam − net. Hesap kesin kesirledir; yalnız bu iki tavan "
          "adımı vardır, başka yuvarlama yoktur. Yazılan üç sonuçtan biri 32 tam basamağı aşarsa girdi geçersizdir.")
KAYNAK = ("Tanımlar: genel matbaacılık terimleri (forma, tabaka, fire), formül sözleşmede; tavan işlevi ⌈x⌉ "
          "(matematiksel tanım). Beklenen tabaka sayıları beceri koşusundan önce sözleşmeden elle hesaplandı; yalnız "
          "aritmetik denetimi için `fractions.Fraction` ile bölüm ve tavanlar ayrıca karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda x = tiraj × forma / tbf, net = ⌈x⌉, toplam = ⌈net × (1 + f)⌉, fire = toplam − net.
Üç sütun `net_sheets`, `waste_sheets`, `total_sheets` sırasıyla en sona eklenir; girdi hücreleri olduğu gibi kalır.
Aşağıda satırlar `kod: tiraj, forma, tbf, f → net / fire / toplam` biçiminde yazıldı.

Notlar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Sözleşmenin sessiz kaldığı bir noktayı sınayan vektör yazılmadı.
- Aynı JSON nesnesinde yinelenen anahtar (`INVALID_JSON`) vektör nesnesiyle ifade edilemez; vektör yok.
- Sütun adları istekte JSON metnidir; tam sayı alanı olmadığından JSON `2.0` notu bu beceride uygulanmaz.

## contract-example
A: 2000 × 12 / 2 = 12000 (tam); 12000 × 1.03 = 12360 → 12000 / 360 / 12360.
B: 333 × 7 / 2 = 2331/2 = 1165.5 → 1166; 1166 × 1.04 = 1212.64 → 1213 → 1166 / 47 / 1213.
C: 1500 × 9 / 1 = 13500; f 0 → 13500 / 0 / 13500.
D: 640 × 12.5 / 2 = 4000; 4000 × 1.02 = 4080 → 4000 / 80 / 4080.
E: 400000000 × 20 / 1 = 8000000000; × 1.03 = 8240000000 → 8000000000 / 240000000 / 8240000000.

## half-formes
Y1: 1000, 0.5, 1, 0.05: 500; 500 × 1.05 = 525 → 500 / 25 / 525.
Y2: 750, 1.5, 2, 0.1: 1125/2 = 562.5 → 563; 563 × 1.1 = 619.3 → 620 → 563 / 57 / 620.
Y3: 3000, 12.5, 4, 0.03: 37500/4 = 9375; 9375 × 1.03 = 9656.25 → 9657 → 9375 / 282 / 9657.
Y4: 1, 7.5, 1, 0: 7.5 → 8; f 0 → 8 / 0 / 8.

## multi-forme-sheets
M1: 1001, 10, 4, 0.025: 10010/4 = 2502.5 → 2503; 2503 × 1.025 = 2565.575 → 2566 → 2503 / 63 / 2566.
M2: 1500, 16, 8, 0.04: 24000/8 = 3000; 3000 × 1.04 = 3120 → 3000 / 120 / 3120.
M3: 777, 9, 2, 0.12: 6993/2 = 3496.5 → 3497; 3497 × 1.12 = 3916.64 → 3917 → 3497 / 420 / 3917.
M4: 1000, 0.5, 16, 0.3: 500/16 = 31.25 → 32; 32 × 1.3 = 41.6 → 42 → 32 / 10 / 42.

## copies-positive-integer
forma 3, tbf 2, f 0.1. Tiraj `1`, `1.0`, `1.00000000`: 3/2 = 1.5 → 2; 2.2 → 3 → 2 / 1 / 3 (üçü aynı).
Tiraj `2`: 3 → 3; 3.3 → 4 → 3 / 1 / 4.
Hemen dışı: ikinci satırda tiraj `0` (> 0 değil) → INVALID_INPUT; `1000.00000001` (tam sayı değil) → INVALID_INPUT.

## formes-half-step
tiraj 1000 (F3'te 1), tbf 1, f 0. Forma `0.5` → 500 / 0 / 500; `0.50000000` → 500 / 0 / 500; tiraj 1 forma `0.5` →
0.5 → 1 / 0 / 1; `12.50000000` → 12500 / 0 / 12500.
Hemen dışı: forma `0` → INVALID_INPUT; `12.50000001` (2 × = 25.00000002, tam değil) → INVALID_INPUT.

## formes-per-sheet-integer
tiraj 1000, forma 12, f 0.05 (net × 1.05). tbf `1` → 12000; 12600 → 12000 / 600 / 12600. `1.00000000` → aynı.
`2.0` → 6000; 6300 → 6000 / 300 / 6300. `64` → 12000/64 = 187.5 → 188; 188 × 1.05 = 197.4 → 198 → 188 / 10 / 198.
Hemen dışı: tbf `0` → INVALID_INPUT; `1.5` → INVALID_INPUT.

## waste-range
tiraj 1000, forma 10, tbf 1 → net 10000. f `0`, `-0`, `-0.0`, `0.00000000` → 10000 / 0 / 10000.
f `0.00000001`: 10000 × 0.00000001 = 0.0001 → ⌈10000.0001⌉ = 10001 → 10000 / 1 / 10001.
f `0.99999999`: 10000 × 1.99999999 = 19999.9999 → 20000 → 10000 / 10000 / 20000.
Hemen dışı: f `1` → INVALID_INPUT; f `-0.00000001` → INVALID_INPUT.

## result-digits-max
N = 99999999999999999999999999999999 (32 dokuz) = 10^32 − 1.
R1: N, 1, 1, 0 → N / 0 / N.
R2: t = 83333333333333333333333333333332, forma 6, tbf 5: 6t = 499999999999999999999999999999992;
/ 5 = 99999999999999999999999999999998.4 → tavan N → N / 0 / N.
R3: N, 0.5, 1, 0.99999999: N/2 = 49999999999999999999999999999999.5 → 5 × 10^31;
5 × 10^31 × 1.99999999 = 10^32 − 5 × 10^23 = 99999999500000000000000000000000 (tam);
fire = 5 × 10^31 − 5 × 10^23 = 49999999500000000000000000000000.
Hemen dışı: t + 1 = 83333333333333333333333333333333, 6, 5: 6(t+1)/5 = 99999999999999999999999999999999.6 → tavan
10^32 (33 basamak) → INVALID_INPUT. N, 1, 1, 0.00000001: net N, fire ⌈N × 10^-8⌉ = 10^24, toplam N + 10^24 > 10^32 →
INVALID_INPUT (net sınırda, toplam aşar).

## decimal-digits-max
32 tam basamaklı tiraj (R1, R3) ve 8 kesir basamaklı fire/forma (`0.99999999`, `0.50000000`) geçerli (yukarıdaki
bölümler). Tiraj `1000.000000000` (9 kesir basamağı, değeri tam olsa da desen dışı) → INVALID_INPUT. Tiraj 10^32
(1 ve 32 sıfır, 33 basamak) → desen dışı → INVALID_INPUT.

## no-rows
columns [kod, tiraj, forma, tbf, fire], rows [] → columns + [net_sheets, waste_sheets, total_sheets], rows [].
Satırsız tabloda `waste_sheets` sütunu varsa → INVALID_INPUT.

## ceiling-not-rounding
C1: 11, 1, 10, 0: 1.1 → 2 → 2 / 0 / 2. C2: 10, 1, 4, 0.01: 2.5 → 3; 3.03 → 4 → 3 / 1 / 4.
C3: 1, 1, 3, 0.5: 1/3 → 1; 1.5 → 2 → 1 / 1 / 2. C4: 100, 1, 1, 0.001: 100; 100.1 → 101 → 100 / 1 / 101
(`half_up` 100 verirdi).

## added-waste-not-divided
W1: 100, 1, 1, 0.5: 100; 150 → 100 / 50 / 150 (100/0.5 = 200 değil).
W2: 1000, 1, 1, 0.04: 1000; 1040 → 1000 / 40 / 1040 (1000/0.96 = 1041.66… → 1042 değil).
W3: 1, 1, 1, 0.99999999: 1; 1.99999999 → 2 → 1 / 1 / 2 (1/0.00000001 = 100000000 değil).

## tiny-waste-adds-sheet
T1: 2000, 12, 2, 0.00000001: 12000; 12000 × 0.00000001 = 0.00012 → 12001 → 12000 / 1 / 12001.
T2: 1, 0.5, 1, 0.00000001: 0.5 → 1; 1.00000001 → 2 → 1 / 1 / 2.

## intermediate-not-limited
I1: N, 20, 20, 0: N × 20 33 basamak; / 20 = N → N / 0 / N.
I2: 5 × 10^31, 3, 2, 0: ara çarpım 1.5 × 10^32 (33 basamak); / 2 = 75000000000000000000000000000000 (32 basamak) →
75000000000000000000000000000000 / 0 / 75000000000000000000000000000000.

## decimal-forms
D1: `02000`, `012`, `02`, `0.030` = A → 12000 / 360 / 12360. D2: `2000.0`, `12.0`, `2.00`, `0.03` → 12000 / 360 / 12360.
D3: `640`, `12.50`, `2`, `0.020` = D → 4000 / 80 / 4080. D4: `0333`, `07`, `2`, `00.04` = B → 1166 / 47 / 1213.

## independent-rows
K1: 500, 8, 2, 0.05 iki kez: 2000; 2100 → 2000 / 100 / 2100 (her biri). K1: 500, 8, 4, 0.05: 1000; 1050 →
1000 / 50 / 1050. Satırlar birleştirilmez, toplanmaz.

## unreferenced-cells
`aciklama` sütunu (``, ` x `, `abc`, `1,5`) denetlenmez. U1: 100, 2, 1, 0.1: 200; 220 → 200 / 20 / 220.
U2: 50, 1, 2, 0: 25 → 25 / 0 / 25. U3: 3, 1, 2, 0.5: 1.5 → 2; 3 → 2 / 1 / 3.
U4: 2000, 12, 2, 0.03 = A → 12000 / 360 / 12360.

## exact-names
copies `" "`, formes `forma`, tbf `tbf`, waste `Fire`; `Tiraj`, `fire`, `Net_sheets` sütunları adı geçmez.
Satır 1: 100, 4, 2, 0.1: 200; 220 → 200 / 20 / 220. Satır 2: 3, 1, 2, 0: 1.5 → 2 → 2 / 0 / 2.
Tabloda yalnız `tiraj` varken `copies_column` `Tiraj` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, c="tiraj", f="forma", p="tbf", w="fire": {  # noqa: E731
    "table": tablo, "copies_column": c, "formes_column": f, "formes_per_sheet_column": p, "waste_rate_column": w}
CIK = ["net_sheets", "waste_sheets", "total_sheets"]
K = ["kod", "tiraj", "forma", "tbf", "fire"]
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar + CIK, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
GECERLI = ["A", "2000", "12", "2", "0.03"]
TEK = lambda satir: B(T(K, [GECERLI, satir]))  # noqa: E731

ORNEK = [["A", "2000", "12", "2", "0.03"], ["B", "333", "7", "2", "0.04"], ["C", "1500", "9", "1", "0"],
         ["D", "640", "12.5", "2", "0.02"], ["E", "400000000", "20", "1", "0.03"]]
YARIM = [["Y1", "1000", "0.5", "1", "0.05"], ["Y2", "750", "1.5", "2", "0.1"], ["Y3", "3000", "12.5", "4", "0.03"],
         ["Y4", "1", "7.5", "1", "0"]]
COKLU = [["M1", "1001", "10", "4", "0.025"], ["M2", "1500", "16", "8", "0.04"], ["M3", "777", "9", "2", "0.12"],
         ["M4", "1000", "0.5", "16", "0.3"]]
TIRAJ = [["P1", "1", "3", "2", "0.1"], ["P2", "1.0", "3", "2", "0.1"], ["P3", "1.00000000", "3", "2", "0.1"],
         ["P4", "2", "3", "2", "0.1"]]
FORMA = [["F1", "1000", "0.5", "1", "0"], ["F2", "1000", "0.50000000", "1", "0"], ["F3", "1", "0.5", "1", "0"],
         ["F4", "1000", "12.50000000", "1", "0"]]
TBF = [["S1", "1000", "12", "1", "0.05"], ["S2", "1000", "12", "1.00000000", "0.05"],
       ["S3", "1000", "12", "2.0", "0.05"], ["S4", "1000", "12", "64", "0.05"]]
FIRE = [["W" + str(i), "1000", "10", "1", f] for i, f in
        enumerate(["0", "-0", "-0.0", "0.00000000", "0.00000001", "0.99999999"], 1)]
T6 = "8" + "3" * 30 + "2"
T6U = "8" + "3" * 31
SONUC32 = [["R1", N, "1", "1", "0"], ["R2", T6, "6", "5", "0"], ["R3", N, "0.5", "1", "0.99999999"]]
TAVAN = [["C1", "11", "1", "10", "0"], ["C2", "10", "1", "4", "0.01"], ["C3", "1", "1", "3", "0.5"],
         ["C4", "100", "1", "1", "0.001"]]
EKFIRE = [["W1", "100", "1", "1", "0.5"], ["W2", "1000", "1", "1", "0.04"], ["W3", "1", "1", "1", "0.99999999"]]
KUCUK = [["T1", "2000", "12", "2", "0.00000001"], ["T2", "1", "0.5", "1", "0.00000001"]]
ARA = [["I1", N, "20", "20", "0"], ["I2", "5" + "0" * 31, "3", "2", "0"]]
BICIM = [["D1", "02000", "012", "02", "0.030"], ["D2", "2000.0", "12.0", "2.00", "0.03"],
         ["D3", "640", "12.50", "2", "0.020"], ["D4", "0333", "07", "2", "00.04"]]
AYNI = [["K1", "500", "8", "2", "0.05"], ["K1", "500", "8", "2", "0.05"], ["K1", "500", "8", "4", "0.05"]]
KA = ["kod", "aciklama", "tiraj", "forma", "tbf", "fire"]
ADSIZ = [["U1", "", "100", "2", "1", "0.1"], ["U2", " x ", "50", "1", "2", "0"], ["U3", "abc", "3", "1", "2", "0.5"],
         ["U4", "1,5", "2000", "12", "2", "0.03"]]
AK = [" ", "Tiraj", "forma", "tbf", "Fire", "fire", "Net_sheets"]
ADLAR = [["100", "abc", "4", "2", "0.1", "x", ""], ["3", "", "1", "2", "0", "1,5", "-"]]
NETS = lambda *u: [(str(a), str(b), str(c)) for a, b, c in u]  # noqa: E731
L = "5" + "0" * 31
L75 = "75" + "0" * 30

VEKTORLER = [
    {"id": "contract-example", "case": "typical", "covers": ["contract-example"], "oracle": "contract-example",
     "input": B(T(K, ORNEK)),
     "expected": SONUC(K, EK(ORNEK, NETS((12000, 360, 12360), (1166, 47, 1213), (13500, 0, 13500),
                                         (4000, 80, 4080), (8000000000, 240000000, 8240000000))))},
    {"id": "half-formes", "case": "typical", "covers": ["half-formes"], "oracle": "half-formes",
     "input": B(T(K, YARIM)),
     "expected": SONUC(K, EK(YARIM, NETS((500, 25, 525), (563, 57, 620), (9375, 282, 9657), (8, 0, 8))))},
    {"id": "multi-forme-sheets", "case": "typical", "covers": ["multi-forme-sheets"], "oracle": "multi-forme-sheets",
     "input": B(T(K, COKLU)),
     "expected": SONUC(K, EK(COKLU, NETS((2503, 63, 2566), (3000, 120, 3120), (3497, 420, 3917), (32, 10, 42))))},
    # sınırlar
    {"id": "copies-min", "case": "boundary", "covers": ["copies-positive-integer", "decimal-digits-max"],
     "oracle": "copies-positive-integer", "input": B(T(K, TIRAJ)),
     "expected": SONUC(K, EK(TIRAJ, NETS((2, 1, 3), (2, 1, 3), (2, 1, 3), (3, 1, 4))))},
    {"id": "copies-zero", "case": "invalid", "covers": ["copies-positive-integer"], "oracle": "sozlesme",
     "input": TEK(["X", "0", "12", "2", "0.03"])},
    {"id": "copies-not-integer", "case": "invalid", "covers": ["copies-positive-integer"], "oracle": "sozlesme",
     "input": TEK(["X", "1000.00000001", "12", "2", "0.03"])},
    {"id": "formes-min", "case": "boundary", "covers": ["decimal-digits-max", "formes-half-step"],
     "oracle": "formes-half-step", "input": B(T(K, FORMA)),
     "expected": SONUC(K, EK(FORMA, NETS((500, 0, 500), (500, 0, 500), (1, 0, 1), (12500, 0, 12500))))},
    {"id": "formes-zero", "case": "invalid", "covers": ["formes-half-step"], "oracle": "sozlesme",
     "input": TEK(["X", "1000", "0", "2", "0.03"])},
    {"id": "formes-off-half", "case": "invalid", "covers": ["formes-half-step"], "oracle": "sozlesme",
     "input": TEK(["X", "1000", "12.50000001", "2", "0.03"])},
    {"id": "formes-per-sheet-min", "case": "boundary", "covers": ["formes-per-sheet-integer"],
     "oracle": "formes-per-sheet-integer", "input": B(T(K, TBF)),
     "expected": SONUC(K, EK(TBF, NETS((12000, 600, 12600), (12000, 600, 12600), (6000, 300, 6300),
                                       (188, 10, 198))))},
    {"id": "formes-per-sheet-zero", "case": "invalid", "covers": ["formes-per-sheet-integer"], "oracle": "sozlesme",
     "input": TEK(["X", "1000", "12", "0", "0.03"])},
    {"id": "formes-per-sheet-fraction", "case": "invalid", "covers": ["formes-per-sheet-integer"],
     "oracle": "sozlesme", "input": TEK(["X", "1000", "12", "1.5", "0.03"])},
    {"id": "waste-range", "case": "boundary", "covers": ["decimal-digits-max", "waste-range"],
     "oracle": "waste-range", "input": B(T(K, FIRE)),
     "expected": SONUC(K, EK(FIRE, NETS((10000, 0, 10000), (10000, 0, 10000), (10000, 0, 10000),
                                        (10000, 0, 10000), (10000, 1, 10001), (10000, 10000, 20000))))},
    {"id": "waste-one", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": TEK(["X", "1000", "12", "2", "1"])},
    {"id": "waste-negative", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": TEK(["X", "1000", "12", "2", "-0.00000001"])},
    {"id": "result-digits-max", "case": "boundary", "covers": ["decimal-digits-max", "result-digits-max"],
     "oracle": "result-digits-max", "input": B(T(K, SONUC32)),
     "expected": SONUC(K, EK(SONUC32, [(N, "0", N), (N, "0", N),
                                       ("5" + "0" * 31, "499999995" + "0" * 23, "999999995" + "0" * 23)]))},
    {"id": "net-over-by-ceiling", "case": "invalid", "covers": ["result-digits-max"], "oracle": "sozlesme",
     "input": TEK(["X", T6U, "6", "5", "0"])},
    {"id": "total-over-by-waste", "case": "invalid", "covers": ["result-digits-max"], "oracle": "sozlesme",
     "input": TEK(["X", N, "1", "1", "0.00000001"])},
    {"id": "nine-fraction-digits", "case": "invalid", "covers": ["decimal-digits-max"], "oracle": "sozlesme",
     "input": TEK(["X", "1000.000000000", "12", "2", "0.03"])},
    {"id": "thirty-three-digits", "case": "invalid", "covers": ["decimal-digits-max"], "oracle": "sozlesme",
     "input": TEK(["X", "1" + "0" * 32, "1", "1", "0"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(K, [])), "expected": SONUC(K, [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(K + ["waste_sheets"], []))},
    # uçlar
    {"id": "ceiling-not-rounding", "case": "edge", "covers": ["ceiling-not-rounding"],
     "oracle": "ceiling-not-rounding", "input": B(T(K, TAVAN)),
     "expected": SONUC(K, EK(TAVAN, NETS((2, 0, 2), (3, 1, 4), (1, 1, 2), (100, 1, 101))))},
    {"id": "added-waste-not-divided", "case": "edge", "covers": ["added-waste-not-divided"],
     "oracle": "added-waste-not-divided", "input": B(T(K, EKFIRE)),
     "expected": SONUC(K, EK(EKFIRE, NETS((100, 50, 150), (1000, 40, 1040), (1, 1, 2))))},
    {"id": "tiny-waste-adds-sheet", "case": "edge", "covers": ["tiny-waste-adds-sheet"],
     "oracle": "tiny-waste-adds-sheet", "input": B(T(K, KUCUK)),
     "expected": SONUC(K, EK(KUCUK, NETS((12000, 1, 12001), (1, 1, 2))))},
    {"id": "intermediate-not-limited", "case": "edge", "covers": ["intermediate-not-limited"],
     "oracle": "intermediate-not-limited", "input": B(T(K, ARA)),
     "expected": SONUC(K, EK(ARA, [(N, "0", N), (L75, "0", L75)]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(K, BICIM)),
     "expected": SONUC(K, EK(BICIM, NETS((12000, 360, 12360), (12000, 360, 12360), (4000, 80, 4080),
                                         (1166, 47, 1213))))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": B(T(K, AYNI)),
     "expected": SONUC(K, EK(AYNI, NETS((2000, 100, 2100), (2000, 100, 2100), (1000, 50, 1050))))},
    {"id": "unreferenced-cells", "case": "edge", "covers": ["unreferenced-cells"], "oracle": "unreferenced-cells",
     "input": B(T(KA, ADSIZ)),
     "expected": SONUC(KA, EK(ADSIZ, NETS((200, 20, 220), (25, 0, 25), (2, 1, 3), (12000, 360, 12360))))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(AK, ADLAR), c=" ", w="Fire"),
     "expected": SONUC(AK, EK(ADLAR, NETS((200, 20, 220), (2, 0, 2))))},
    {"id": "copies-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(K, [GECERLI]), c="Tiraj")},
    # önkoşullar ve şema
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": TEK(["X", "1000", "12", "2", ""])},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": TEK(["X", " 2000", "12", "2", "0.03"])},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": TEK(["X", "2000", "12", "2", "0,04"])},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(K, [GECERLI]), f="tiraj")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(K + ["total_sheets"], [GECERLI + ["1"]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(K, [GECERLI, ["X", "1000", "12", "2"]]))},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(K, [["A", 2000, "12", "2", "0.03"]]))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(K, [GECERLI])).items() if k != "waste_rate_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(K, [GECERLI])), "waste_rate": "0.03"}},
]
