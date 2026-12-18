from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "ink-consumption"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Estimate ink consumption in grams per row from print area, ink coverage and run length with a given "
            "ink factor and waste rate, exactly, appended as one new column of the shared table.")
GOVDE = (
    "Her satırda (bir işin bir rengi, bir baskı ünitesi) baskı alanı, mürekkep kaplama oranı ve tirajdan, istekte "
    "verilen sarfiyat katsayısı (`ink_factor`, g/m², %100 kaplamada) ve fire oranıyla (`waste_rate`) mürekkep "
    "tüketimini gram olarak hesaplar ve `output_column` adıyla tek yeni sütun olarak tablonun sonuna ekler. "
    "Diğer sütunlar ve satır sırası değişmez. Beceri renkleri, işleri ya da satırları toplamaz.\n\n"
    "Girdi: `table`, `area_column`, `coverage_column`, `run_column` (üç ad birbirinden farklı), `area_unit` "
    "(`m2` ya da `cm2`), `ink_factor`, isteğe bağlı `waste_rate`, `output_column`, `decimals` (0–8 JSON tam "
    "sayısı); başka alan yoktur.\n\n"
    "- Alan > 0; birimi bütün satırlar için `area_unit` ile sabit (cm² değeri / 10 000 = m²). Kaplama oranı "
    "0 ≤ kaplama ≤ 1 (yüzde değil; `-0` sıfırdır). Tiraj tam sayı değerli (`1000.0` = 1000) ve > 0.\n"
    "- `ink_factor` > 0; beceri varsayılan vermez ve değeri doğrulamaz. `waste_rate` 0 ≤ fire ≤ 1; alan yoksa "
    "fire 0, alan varsa `null` ya da boş dizgi geçersiz. `ink_factor`, `waste_rate`, `area_unit` ve `decimals` "
    "satır olmasa da doğrulanır.\n"
    "- Kesin hesap: tüketim_g = alan_m² × kaplama × tiraj × ink_factor × (1 + fire); kilogram dönüşümü yok. "
    "Sonuç `decimals` kesir basamağına `half_up` (tam yarıda yukarı) yuvarlanır, tam `decimals` basamakla "
    "yazılır (`decimals` 0 ise nokta yok); ara sonuç yuvarlanmaz, `-0` yazılmaz.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfır kabul "
    "edilir) hücrelere, `ink_factor` ve `waste_rate`'e uygulanır. Adı geçen üç sütunda boş hücre geçersizdir; "
    "adı geçmeyen sütunlar denetlenmez ve aynen korunur. Sütun adları birebir eşlenir (harf duyarlı, kırpma "
    "yok); istekteki adlar boş olamaz ve yalnız boşluk karakterlerinden oluşamaz. Adı geçen sütunlar tabloda "
    "var, `output_column` tabloda yok, her satır başlık genişliğinde. Yuvarlanmış sonuç 32 tam basamağı aşarsa "
    "girdi geçersizdir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız "
    "sütun adı eklenir.\n\n"
    "Sektör notu: sonuç verilen katsayıyla yapılmış bir tahmindir; fiyat teklifi, renk yönetimi sonucu, prova "
    "onayı, sipariş taahhüdü ya da tedarikçi belgesi değildir.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "area_column", "coverage_column", "run_column", "area_unit", "ink_factor",
                 "output_column", "decimals"],
    "description": "Tablo, alan, kaplama ve tiraj sütunlarının adları, alan birimi, sarfiyat katsayısı (g/m²), "
                   "isteğe bağlı fire oranı, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "area_column": SUTUN_ADI, "coverage_column": SUTUN_ADI, "run_column": SUTUN_ADI,
        "area_unit": {"enum": ["m2", "cm2"]}, "ink_factor": _ONDALIK, "waste_rate": _ONDALIK,
        "output_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["area-cm2", "area-m2", "waste-absent", "waste-given"]
SINIRLAR = ["area-positive", "coverage-range", "decimals-range", "fraction-digits-max", "ink-factor-positive",
            "integer-digits-max", "no-rows", "run-integer-positive", "waste-range"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-names", "half-up-tie", "not-a-tie", "unchecked-columns",
         "zero-result"]
KAPSAM = {
    "area-m2": "Alan m²; dört renkli iş (CMYK) ve sözleşme Örnek 1 satırları.",
    "area-cm2": "Alan cm², m²'ye 10 000'e bölünerek çevrilir (10000 cm² = 1 m²).",
    "waste-given": "Fire verilir: sonuç (1 + fire) ile çarpılır.",
    "waste-absent": "`waste_rate` alanı yok: fire 0 sayılır.",
    "area-positive": "Alan 0.00000001 (m² ve cm²) geçerli; `0` INVALID_INPUT.",
    "coverage-range": "Kaplama `0`, `-0`, `1`, `0.00000001`, `0.99999999` geçerli; `1.00000001` ve "
                      "`-0.00000001` INVALID_INPUT.",
    "run-integer-positive": "Tiraj `1`, `1000.0`, `1000.00000000`, 3·10^15 geçerli; `0` ve `1000.00000001` "
                            "INVALID_INPUT.",
    "ink-factor-positive": "`ink_factor` 0.00000001 geçerli; `0` INVALID_INPUT.",
    "waste-range": "Fire `0` (alansızla aynı) ve `1` (iki katı) geçerli; `1.00000001`, `-0.00000001` ve satırsız "
                   "tabloda boş dizgi INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; `half_up` yuvarlamayla 10^32 (33 basamak) "
                          "INVALID_INPUT.",
    "fraction-digits-max": "Bütün değerler 8 kesir basamaklı, kesin çarpım bir kez yuvarlanır; 9 kesir "
                           "basamaklı alan hücresi INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sütun adı eklenir; geçersiz `waste_rate` satırsız tabloda da INVALID_INPUT.",
    "half-up-tie": "Tam yarıda yukarı: 0.165 → 0.17, 2.5 → 3, 4.5 → 5, 0.00015 → 0.0002, 9. basamakta 5 → yukarı.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan sonuçlar (0.16499999, 0.16500001, 0.499999995) en yakına.",
    "zero-result": "Kaplama `0` ya da `-0` ve sıfıra yuvarlanan küçük sonuç `0.00` yazılır; `decimals` 0 ise `0`.",
    "decimal-forms": "`0.620`, `00.62`, `01000`, `1000.0`, `01.20`, `0.040` sayısal değeriyle hesaplanır; hücreler "
                     "aynen kalır.",
    "exact-names": "Sütun adları harf duyarlı ve kırpmasız eşlenir: `alan ` ve ` kaplama` geçerli adlar; tablodaki "
                   "`Murekkep_g` varken `murekkep_g` yeni sütun olabilir; yalnız boşluktan oluşan istek adı "
                   "INVALID_INPUT.",
    "unchecked-columns": "Adı geçmeyen sütunlar (boş hücre, `abc`, `1e3`, ` ` adlı sütun) denetlenmez ve aynen "
                         "taşınır; yeni sütun en sona eklenir.",
    "duplicate-rows": "Aynı satırlar birleştirilmez, ayrı ayrı hesaplanır.",
}
ORNEK_GECERLI = "m2-with-waste"
ORNEK_GECERSIZ = "coverage-over-one"
OGRETI = ("Tüketim, kaplanan alanın (alan × kaplama × tiraj) birim alan sarfiyatıyla ve (1 + fire) ile çarpımıdır; "
          "hesap kesin kesirle yapılır ve yalnız sonda bir kez `half_up` ile yuvarlanır. Kaplama oran olarak "
          "verilir (0–1), alan birimi bütün tabloya tek parametredir, tiraj pozitif tam sayıdır. Sarfiyat katsayısı "
          "kullanıcının verdiği bir değerdir; sonuç bir tahmindir.")
KAYNAK = ("Kütle tanımı: alan ağırlıklı kütle = kaplanan alan × birim alan sarfiyatı (kamuya açık genel tanım; "
          "belirli bir standardın tablosu kullanılmaz). Katsayılar örnek için uydurmadır. Beklenen sonuçlar beceri "
          "koşusundan önce elle çarpılarak hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` "
          "ile kesin çarpım ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: g = alan_m² × kaplama × tiraj × ink_factor × (1 + fire), kesin çarpım; sonra `decimals`
basamağından sonraki kalan yarıyla karşılaştırılır, tam yarıda ve üstünde yukarı (değerler negatif değil).
cm² alan önce 10 000'e bölünür. Fire alanı yoksa (1 + fire) = 1.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden vektör yok. Aynı nedenle JSON'da yinelenen anahtar vektörle
  sınanmaz.
- `waste_rate` için `-0` sözleşmede ayrıca anılmaz (yalnız kaplama için "`-0` sıfırdır" yazılı); vektör yok.
- 32 tam basamak sınırı yalnız yuvarlanmış sonuca uygulanır (sözleşme); ara çarpımlar için sınır yazılı
  değildir, ara değeri büyük olan vektör yazılmadı.
- Adı geçmeyen ` ` (yalnız boşluk) adlı tablo sütunu ortak tablo kuralına uyar (boş değil, benzersiz); istek
  adları için yalnız boşluk yasağı tablodaki adı geçmeyen sütunlara uygulanmaz.

## m2-with-waste (sözleşme Örnek 1, ayrıca elle)
1 + fire = 1.04. C: 0.62 × 0.25 = 0.155; × 1000 = 155; × 1.2 = 186; × 1.04 = 193.44 → 193.44.
K: 0.62 × 1 × 1 × 1.2 = 0.744; × 1.04 = 0.77376 → 3. basamak 3 → 0.77. Y: kaplama 0 → 0.00.

## cm2-no-waste (sözleşme Örnek 2)
M: 6000 / 10000 = 0.6; × 0.25 = 0.15; × 1 × 1.1 = 0.165 → tam yarı → 0.17.
C: 2480 / 10000 = 0.248; × 0.4 = 0.0992; × 2000 = 198.4; × 1.1 = 218.24 → 218.24.

## cmyk-job
alan 0.35 m², tiraj 5000, ink 1.4, fire 0.03 (× 1.03), decimals 1. not sütunu denetlenmez.
C 0.18: 0.35 × 0.18 = 0.063; × 5000 = 315; × 1.4 = 441; × 1.03 = 454.23 → 454.2.
M 0.22: 0.077 × 5000 = 385; × 1.4 = 539; × 1.03 = 555.17 → 555.2.
Y 0.15: 0.0525 × 5000 = 262.5; × 1.4 = 367.5; × 1.03 = 378.525 → 2. basamak 2 → 378.5.
K 0.31: 0.1085 × 5000 = 542.5; × 1.4 = 759.5; × 1.03 = 782.285 → 2. basamak 8 → 782.3.

## area-positive
area-min: m², ink 1, fire yok, decimals 8. 0.00000001 × 1 × 1 = 0.00000001; × 7 → 0.00000007.
Alan `0` (2. satırda) → INVALID_INPUT.
cm2-conversion (cm², ink 1, fire 0.5 → × 1.5, decimals 4): 10000 cm² = 1 m² → 1.5 → 1.5000;
1 cm² = 0.0001 m² → 0.00015 → tam yarı → 0.0002; 0.00000001 cm² = 10^-12 m², × 3·10^15 = 3000; × 1.5 = 4500 →
4500.0000.

## coverage-range
alan 2 m², tiraj 10, ink 1.5, fire 0.02: 2 × 10 × 1.5 × 1.02 = 30.6 × kaplama; decimals 8.
0 → 0.00000000; 1 → 30.60000000; -0 → 0.00000000; 0.00000001 → 0.000000306 → 9. basamak 6 → 0.00000031;
0.99999999 → 30.599999694 → 9. basamak 4 → 30.59999969.
`1.00000001`, `-0.00000001`, `25` (yüzde) → INVALID_INPUT.

## run-integer-positive
alan 0.001 m², kaplama 1, ink 1, decimals 3: tiraj 1 → 0.001; `1000.0` ve `1000.00000000` = 1000 → 1.000;
3000000000000000 (3·10^15) → 3000000000000 → 3000000000000.000.
Tiraj `0` ve `1000.00000001` (tam sayı değil) → INVALID_INPUT.

## ink-factor-positive
ink 0.00000001, decimals 8: 1 × 1 × 1 → 0.00000001; 2.5 × 0.5 × 3 = 3.75 → 0.0000000375 → 9. basamak 7 →
0.00000004. ink `0` → INVALID_INPUT.

## waste-range
ink 2, decimals 2. Satır 1: 0.5 × 0.5 × 100 × 2 = 50; satır 2: 0.62 × 0.25 × 1000 × 2 = 310.
fire 1 → × 2 → 100.00, 620.00. fire 0 → 50.00, 310.00 (alansızla aynı).
fire `1.00000001`, `-0.00000001` → INVALID_INPUT.

## decimals-range
Örnek 1 satırları, decimals 0: 193.44 → 193; 0.77376 → 1. basamak 7 → 1; 0 → 0 (nokta yok).
decimals 8: fraction-digits-max ve coverage-range vektörlerinde. decimals 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). m², kaplama 1, tiraj 1, ink 1, decimals 0: N → N;
N.4 → N (0.4 < 0.5). N.5 → tam yarı → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
alan 0.12345678, kaplama 0.87654321, tiraj 1, ink 1.00000001, fire 0.00000001, decimals 8.
12345678 × 87654321 = 1082152022374638 → 0.1082152022374638. (1.00000001)² = 1.0000000200000001.
Kesin çarpım 5410760220088392778539811187319 / 5·10^31 = 0.10821520440176785557079622374638 → 9. basamak 4 →
0.10821520. Alan `0.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: columns [alan, kaplama, tiraj], rows [] → columns [alan, kaplama, tiraj, g], rows [].
Satırsız tabloda `waste_rate` `""` → INVALID_INPUT.

## half-up-tie
decimals 8, ink 1: 0.00000001 × 0.5 = 0.000000005 → 0.00000001; 0.00000003 × 0.5 = 0.000000015 → 0.00000002;
0.00000005 × 0.5 = 0.000000025 → 0.00000003 (half_even 0.00000002 verirdi).
decimals 0: 0.5 × 1 × 5 = 2.5 → 3; 0.5 → 1; 4.5 → 5 (half_even 4 verirdi); 1.25 × 0.4 × 5 = 2.5 → 3.

## not-a-tie
decimals 2, ink 1: 0.16499999 → 0.16; 0.16500001 → 0.17; 0.33333333 × 0.5 × 3 = 0.499999995 → 0.50.

## zero-result
ink 1.2, fire 0.04, decimals 2: kaplama 0 → 0.00; kaplama -0 → 0.00 (-0.00 değil);
0.001 × 0.004 × 1 × 1.2 × 1.04 = 0.000004992 → 0.00.

## decimal-forms
Örnek 1 C satırı değerleri başka yazımlarla: `0.620`, `0.25`, `01000` ve `00.62`, `0.250`, `1000.0`; ink
`01.20` = 1.2, fire `0.040` = 0.04 → her iki satır 193.44. Hücreler aynen kalır.

## exact-names
Sütunlar [Alan, "alan ", " kaplama", tiraj, Murekkep_g]; istek "alan ", " kaplama", tiraj, yeni sütun
murekkep_g. Alan sütunundaki 9 kullanılmaz. 0.62 × 0.25 × 1000 × 1.2 × 1.04 = 193.44.
Yalnız boşluktan oluşan istek adı (` `, tabloda da var) → INVALID_INPUT.

## unchecked-columns ve duplicate-rows
Sütunlar [tiraj, " ", kaplama, not, alan]; yeni sütun g en sona. ink 1.2, fire 0.04, decimals 2.
Satır 1 ve 2 aynı: 0.62 × 0.25 × 1000 × 1.2 × 1.04 = 193.44, ikisi ayrı ayrı. Satır 3: 0.62 × 1 × 1 × 1.2 × 1.04
= 0.77376 → 0.77. ` ` sütunundaki `""`, `abc` ve not sütunundaki `1e3`, `""` denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YOK = object()


def B(tablo, ink="1.2", ondalik=2, fire=YOK, birim="m2", alan="alan", kaplama="kaplama", tiraj="tiraj",
      cikti="g"):
    girdi = {"table": tablo, "area_column": alan, "coverage_column": kaplama, "run_column": tiraj,
             "area_unit": birim, "ink_factor": ink, "output_column": cikti, "decimals": ondalik}
    if fire is not YOK:
        girdi["waste_rate"] = fire
    return girdi


AKT = ["alan", "kaplama", "tiraj"]
AKTG = AKT + ["g"]
N = "9" * 32
ORNEK1 = [["IS-31", "C", "0.62", "0.25", "1000"], ["IS-31", "K", "0.62", "1", "1"],
          ["IS-31", "Y", "0.62", "0", "3000"]]
S1 = ["is", "renk", "alan", "kaplama", "tiraj"]
ORNEK2 = [["IS-32", "M", "6000", "0.25", "1"], ["IS-32", "C", "2480", "0.4", "2000"]]
S2 = ["is", "renk", "alan_cm2", "kaplama", "tiraj"]
CMYK = [["IS-40", "C", "0.35", "0.18", "5000", "ön yüz"], ["IS-40", "M", "0.35", "0.22", "5000", ""],
        ["IS-40", "Y", "0.35", "0.15", "5000", "abc"], ["IS-40", "K", "0.35", "0.31", "5000", "-"]]
GECERLI = [["0.62", "0.25", "1000"], ["0.62", "1", "1"]]
KAPLAMA = [["2", "0", "10"], ["2", "1", "10"], ["2", "-0", "10"], ["2", "0.00000001", "10"],
           ["2", "0.99999999", "10"]]
TIRAJ = [["0.001", "1", "1"], ["0.001", "1", "1000.0"], ["0.001", "1", "1000.00000000"],
         ["0.001", "1", "3000000000000000"]]
FIRE = [["0.5", "0.5", "100"], ["0.62", "0.25", "1000"]]
CM2 = [["10000", "1", "1"], ["1", "1", "1"], ["0.00000001", "1", "3000000000000000"]]
YARI8 = [["0.00000001", "0.5", "1"], ["0.00000003", "0.5", "1"], ["0.00000005", "0.5", "1"]]
YARI0 = [["0.5", "1", "5"], ["0.5", "1", "1"], ["4.5", "1", "1"], ["1.25", "0.4", "5"]]
YAKIN = [["0.16499999", "1", "1"], ["0.16500001", "1", "1"], ["0.33333333", "0.5", "3"]]
SIFIR = [["1", "0", "1000"], ["1", "-0", "1000"], ["0.001", "0.004", "1"]]
BICIM = [["0.620", "0.25", "01000"], ["00.62", "0.250", "1000.0"]]
ADLAR = ["Alan", "alan ", " kaplama", "tiraj", "Murekkep_g"]
DENETSIZ_S = ["tiraj", " ", "kaplama", "not", "alan"]
DENETSIZ = [["1000", "", "0.25", "1e3", "0.62"], ["1000", "", "0.25", "1e3", "0.62"], ["1", "abc", "1", "", "0.62"]]
ILK = ["0.62", "0.25", "1000"]
VEKTORLER = [
    # bölümler
    {"id": "m2-with-waste", "case": "typical", "covers": ["area-m2", "waste-given", "zero-result"],
     "oracle": "m2-with-waste",
     "input": B(T(S1, ORNEK1), "1.2", 2, "0.04", cikti="murekkep_g"),
     "expected": SONUC(S1 + ["murekkep_g"], EK(ORNEK1, ["193.44", "0.77", "0.00"]))},
    {"id": "cm2-no-waste", "case": "typical", "covers": ["area-cm2", "half-up-tie", "waste-absent"],
     "oracle": "cm2-no-waste",
     "input": B(T(S2, ORNEK2), "1.1", 2, birim="cm2", alan="alan_cm2"),
     "expected": SONUC(S2 + ["g"], EK(ORNEK2, ["0.17", "218.24"]))},
    {"id": "cmyk-job", "case": "typical", "covers": ["area-m2", "unchecked-columns", "waste-given"],
     "oracle": "cmyk-job",
     "input": B(T(S1 + ["not"], CMYK), "1.4", 1, "0.03", cikti="murekkep_g"),
     "expected": SONUC(S1 + ["not", "murekkep_g"], EK(CMYK, ["454.2", "555.2", "378.5", "782.3"]))},
    # sınırlar
    {"id": "area-min", "case": "boundary", "covers": ["area-positive"], "oracle": "area-positive",
     "input": B(T(AKT, [["0.00000001", "1", "1"], ["0.00000001", "1", "7"]]), "1", 8),
     "expected": SONUC(AKTG, [["0.00000001", "1", "1", "0.00000001"], ["0.00000001", "1", "7", "0.00000007"]])},
    {"id": "area-zero", "case": "invalid", "covers": ["area-positive"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK, ["0", "0.25", "1000"]]))},
    {"id": "cm2-conversion", "case": "boundary", "covers": ["area-cm2", "area-positive", "half-up-tie",
                                                             "run-integer-positive", "waste-given"],
     "oracle": "area-positive", "input": B(T(AKT, CM2), "1", 4, "0.5", birim="cm2"),
     "expected": SONUC(AKTG, EK(CM2, ["1.5000", "0.0002", "4500.0000"]))},
    {"id": "coverage-limits", "case": "boundary", "covers": ["coverage-range", "decimals-range", "zero-result"],
     "oracle": "coverage-range", "input": B(T(AKT, KAPLAMA), "1.5", 8, "0.02"),
     "expected": SONUC(AKTG, EK(KAPLAMA, ["0.00000000", "30.60000000", "0.00000000", "0.00000031",
                                          "30.59999969"]))},
    {"id": "coverage-over-one", "case": "invalid", "covers": ["coverage-range"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK, ["0.62", "1.00000001", "1000"]]))},
    {"id": "coverage-negative", "case": "invalid", "covers": ["coverage-range"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK, ["0.62", "-0.00000001", "1000"]]))},
    {"id": "run-integer-forms", "case": "boundary", "covers": ["run-integer-positive"],
     "oracle": "run-integer-positive", "input": B(T(AKT, TIRAJ), "1", 3),
     "expected": SONUC(AKTG, EK(TIRAJ, ["0.001", "1.000", "1.000", "3000000000000.000"]))},
    {"id": "run-zero", "case": "invalid", "covers": ["run-integer-positive"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK, ["0.62", "0.25", "0"]]))},
    {"id": "run-not-integer", "case": "invalid", "covers": ["run-integer-positive"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK, ["0.62", "0.25", "1000.00000001"]]))},
    {"id": "ink-factor-min", "case": "boundary", "covers": ["ink-factor-positive"], "oracle": "ink-factor-positive",
     "input": B(T(AKT, [["1", "1", "1"], ["2.5", "0.5", "3"]]), "0.00000001", 8),
     "expected": SONUC(AKTG, [["1", "1", "1", "0.00000001"], ["2.5", "0.5", "3", "0.00000004"]])},
    {"id": "ink-factor-zero", "case": "invalid", "covers": ["ink-factor-positive"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK]), "0")},
    {"id": "waste-one", "case": "boundary", "covers": ["waste-given", "waste-range"], "oracle": "waste-range",
     "input": B(T(AKT, FIRE), "2", 2, "1"), "expected": SONUC(AKTG, EK(FIRE, ["100.00", "620.00"]))},
    {"id": "waste-zero", "case": "boundary", "covers": ["waste-given", "waste-range"], "oracle": "waste-range",
     "input": B(T(AKT, FIRE), "2", 2, "0"), "expected": SONUC(AKTG, EK(FIRE, ["50.00", "310.00"]))},
    {"id": "waste-over-one", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": B(T(AKT, FIRE), "2", 2, "1.00000001")},
    {"id": "waste-negative", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": B(T(AKT, FIRE), "2", 2, "-0.00000001")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "zero-result"],
     "oracle": "decimals-range", "input": B(T(S1, ORNEK1), "1.2", 0, "0.04"),
     "expected": SONUC(S1 + ["g"], EK(ORNEK1, ["193", "1", "0"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK]), "1.2", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(AKT, [ILK]), "1.2", -1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(AKT, [[N, "1", "1"], [N + ".4", "1", "1"]]), "1", 0),
     "expected": SONUC(AKTG, [[N, "1", "1", N], [N + ".4", "1", "1", N]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(AKT, [[N + ".5", "1", "1"]]), "1", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(T(AKT, [["0.12345678", "0.87654321", "1"]]), "1.00000001", 8, "0.00000001"),
     "expected": SONUC(AKTG, [["0.12345678", "0.87654321", "1", "0.10821520"]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(AKT, [["0.123456789", "0.87654321", "1"]]), "1", 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(AKT, []), "1.2", 1), "expected": SONUC(AKTG, [])},
    {"id": "no-rows-waste-empty", "case": "invalid", "covers": ["no-rows", "waste-range"], "oracle": "sozlesme",
     "input": B(T(AKT, []), "1.2", 1, "")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(AKT, YARI8), "1", 8),
     "expected": SONUC(AKTG, EK(YARI8, ["0.00000001", "0.00000002", "0.00000003"]))},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie", "input": B(T(AKT, YARI0), "1", 0),
     "expected": SONUC(AKTG, EK(YARI0, ["3", "1", "5", "3"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(AKT, YAKIN), "1", 2), "expected": SONUC(AKTG, EK(YAKIN, ["0.16", "0.17", "0.50"]))},
    {"id": "zero-result", "case": "edge", "covers": ["zero-result"], "oracle": "zero-result",
     "input": B(T(AKT, SIFIR), "1.2", 2, "0.04"), "expected": SONUC(AKTG, EK(SIFIR, ["0.00", "0.00", "0.00"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(AKT, BICIM), "01.20", 2, "0.040"), "expected": SONUC(AKTG, EK(BICIM, ["193.44", "193.44"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(ADLAR, [["9", "0.62", "0.25", "1000", "x"]]), "1.2", 2, "0.04", alan="alan ",
                kaplama=" kaplama", cikti="murekkep_g"),
     "expected": SONUC(ADLAR + ["murekkep_g"], [["9", "0.62", "0.25", "1000", "x", "193.44"]])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["duplicate-rows", "unchecked-columns"],
     "oracle": "unchecked-columns", "input": B(T(DENETSIZ_S, DENETSIZ), "1.2", 2, "0.04"),
     "expected": SONUC(DENETSIZ_S + ["g"], EK(DENETSIZ, ["193.44", "193.44", "0.77"]))},
    # önkoşullar ve şema
    {"id": "coverage-percent", "case": "invalid", "covers": ["coverage-range"], "oracle": "sozlesme",
     "input": B(T(AKT, [["0.62", "25", "1000"]]))},
    {"id": "area-unit-uppercase", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AKT, [ILK]), birim="M2")},
    {"id": "whitespace-name", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["alan", "kaplama", " "], [ILK]), tiraj=" ")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AKTG, [ILK + ["1"]]))},
    {"id": "empty-named-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AKT, [ILK, ["0.62", "0.25", ""]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(AKT, [ILK])), "colors": 4}},
]
