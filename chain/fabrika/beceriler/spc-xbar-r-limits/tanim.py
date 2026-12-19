from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "spc-xbar-r-limits"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute subgroup mean and range and Shewhart X-bar and R chart control limits exactly from the "
            "measurement columns of the shared table, and append them with 0/1 out-of-limit columns.")
GOVDE = (
    "Her satırı bir alt grup olan tabloda, adı verilen ölçüm sütunlarından her alt grubun ortalamasını (x̄) ve "
    "açıklığını (R), bütün alt gruplardan X̄ ve R kartı kontrol limitlerini hesaplar ve sonuçları sabit adlı yeni "
    "sütunlar olarak tablonun sonuna ekler. Kaynak: NIST/SEMATECH e-Handbook of Statistical Methods, §6.3.2.1: "
    "X̄ kartı CL = x̄̄, UCL/LCL = x̄̄ ± A2·R̄; R kartı CL = R̄, UCL = D4·R̄, LCL = D3·R̄.\n\n"
    "Girdi: `table`, `measurement_columns` (2–10 farklı ad, her biri tabloda) ve `decimals` (0–8 JSON tam sayısı; "
    "`\"2\"`, `true`, `null` geçersiz); başka alan yoktur. Alt grup büyüklüğü n ölçüm sütunu sayısıdır; adların "
    "sırası sonucu değiştirmez. Alt grup sayısı k satır sayısıdır, k ≥ 2 (satırsız ve tek satırlı tablo "
    "geçersiz). Her satır ayrı alt gruptur; aynı değerli satırlar iki ayrı alt gruptur.\n\n"
    "- Ölçüm hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfır geçerli; "
    "`-0` sıfırdır); negatif ve sıfır geçerlidir; boş, boşluklu ya da desene uymayan hücre geçersizdir.\n"
    "- Sabitler kesin ondalıktır: n=2: A2 1.880, D3 0, D4 3.267; n=3: 1.023, 0, 2.574; n=4: 0.729, 0, 2.282; "
    "n=5: 0.577, 0, 2.114; n=6: 0.483, 0, 2.004; n=7: 0.419, 0.076, 1.924; n=8: 0.373, 0.136, 1.864; n=9: 0.337, "
    "0.184, 1.816; n=10: 0.308, 0.223, 1.777.\n"
    "- Hesap kesin kesirle: x̄_i ölçümlerin ortalaması, R_i en büyük − en küçük; x̄̄ ve R̄ alt grupların "
    "ortalaması; `xbar_lcl` negatif olabilir (kırpılmaz); `r_lcl` = D3·R̄.\n"
    "- `xbar_out`: kesin x̄_i > kesin `xbar_ucl` ya da < kesin `xbar_lcl` ise `1`, değilse `0`; `r_out` aynı "
    "kuralla R_i için. Limite eşit değer içeridedir. Karşılaştırma yuvarlanmamış değerlerle yapılır. R̄ = 0 "
    "geçerlidir: limitler x̄̄ ve 0'da çöker.\n"
    "- `xbar`, `range`, `xbar_cl`, `xbar_ucl`, `xbar_lcl`, `r_cl`, `r_ucl`, `r_lcl` her biri kendi kesin "
    "değerinden tek adımda `decimals` kesir basamağına yarımda sıfırdan uzağa yuvarlanır ve tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. `xbar_out`, `r_out` `1` ya da `0`. "
    "Yazılacak değer 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve satırları aynen, sona sırasıyla `xbar`, `range`, `xbar_cl`, `xbar_ucl`, "
    "`xbar_lcl`, `r_cl`, `r_ucl`, `r_lcl`, `xbar_out`, `r_out`; limit sütunları her satırda aynı. Bu adlardan "
    "biri tabloda varsa girdi geçersizdir (`XBAR` farklı addır). Diğer sütunlar denetlenmez, aynen taşınır.\n\n"
    "Önkoşullar: sütun adları birebir eşleşir (harf duyarlı, kırpma yok; `\" \"` geçerli ad); her satır başlık "
    "genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Limit dışılığın "
    "etiketlenmesi zincirde sonraki table-threshold-flag adımının işidir (`xbar_out`/`r_out`, `upper` `0`).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "measurement_columns", "decimals"],
    "description": "Alt grup tablosu, ölçüm sütunlarının adları (2–10, farklı) ve yazım kesir basamağı.",
    "properties": {
        "table": TABLO,
        "measurement_columns": {"type": "array", "minItems": 2, "maxItems": 10, "uniqueItems": True,
                                "items": SUTUN_ADI},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["subgroup-size-2-6", "subgroup-size-7-10"]
SINIRLAR = ["d3-threshold", "decimals-range", "fraction-digits-max", "integer-digits-max", "limit-equality",
            "subgroup-count-min", "subgroup-size-range"]
UCLAR = ["column-names-exact", "column-order-irrelevant", "duplicate-rows", "equal-decimal-forms",
         "exact-comparison", "half-up-tie", "negative-values", "negative-zero", "unchecked-columns", "zero-range"]
KAPSAM = {
    "subgroup-size-2-6": "n = 2 ve n = 5 alt gruplar: D3 = 0, `r_lcl` sıfır; X̄ kartında limit dışı alt gruplar.",
    "subgroup-size-7-10": "n = 7 ve n = 10 alt gruplar: D3 > 0, R kartının alt limiti pozitif.",
    "subgroup-size-range": "n = 2 ve n = 10 geçerli; 1 ve 11 ölçüm sütunu INVALID_INPUT.",
    "d3-threshold": "n = 6'da `r_lcl` hâlâ 0, n = 7'de 0.076·R̄.",
    "subgroup-count-min": "k = 2 geçerli; tek satır ve satırsız tablo INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "limit-equality": "x̄_i tam `xbar_ucl`/`xbar_lcl`'ye, R_i tam `r_ucl`/`r_lcl`'ye eşit: içeride (`0`); "
                      "0.00000001 dışı: `1`.",
    "integer-digits-max": "32 tam basamaklı yazılacak değer geçerli; açıklık, limit ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı ölçüm geçerli; 9 kesir basamağı INVALID_INPUT.",
    "zero-range": "R̄ = 0: limitler x̄̄'da çöker, x̄̄'dan farklı her alt grup `xbar_out` `1`.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.125 → 0.13, -0.125 → -0.13, 2.75 → 2.8, 25.0235 → 25.024.",
    "negative-zero": "Sıfıra yuvarlanan negatif x̄ ve x̄̄ ile `-0` hücre `0.00` yazılır.",
    "negative-values": "Negatif ölçümler ve negatif `xbar_lcl` kırpılmadan yazılır.",
    "exact-comparison": "Yazılı x̄ yazılı limite eşit görünse de kesin x̄ limitin dışındaysa `1`.",
    "column-names-exact": "`XBAR` ve `Range` sabit adlarla çakışmaz; `\" \"` ölçüm sütunu adı olarak birebir "
                          "eşleşir; `O1`, `o1` ile eşleşmez.",
    "column-order-irrelevant": "`measurement_columns` tablo sırasından farklı verilir; sonuç değişmez.",
    "unchecked-columns": "Ölçüm dışı sütunlardaki boş, harfli ya da boşluklu hücreler aynen taşınır.",
    "duplicate-rows": "Aynı değerli iki satır iki ayrı alt gruptur; her biri k'ya ve ortalamalara katılır.",
    "equal-decimal-forms": "`010.50`, `10.000`, `-0`, `0009`, `9.00000000` sayısal değerleriyle; hücreler aynen.",
}
ORNEK_GECERLI = "example-n2"
ORNEK_GECERSIZ = "subgroup-count-one"
OGRETI = ("Her satır bir alt gruptur: x̄ ölçümlerin ortalaması, R en büyük eksi en küçük ölçümdür. Merkez "
          "çizgileri bütün alt grupların x̄ ve R ortalamalarıdır; limitler A2, D3, D4 tablo sabitleriyle kesin "
          "kesir olarak kurulur ve yalnız yazarken bir kez yuvarlanır. Limit dışılık yuvarlanmamış değerlerle "
          "karar verilir ve 0/1 sütununa yazılır; limite eşit değer içeridedir.")
KAYNAK = ("Formüller: NIST/SEMATECH e-Handbook of Statistical Methods, §6.3.2.1 \"Shewhart X-bar and R and S "
          "Control Charts\" (ABD hükümeti eseri, kamu malı). A2, D3, D4 sabitleri sözleşmedeki bağlayıcı tablodan "
          "(yaygın basılı 3 ondalıklı değerler; D4(3) = 2.574, D4(5) = 2.114). Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda x̄ = Σ/n ve R = en büyük − en küçük; x̄̄ = Σx̄/k, R̄ = ΣR/k; limitler sözleşme
tablosundaki kesin A2, D3, D4 ile. Bütün değerler kesin kesir; her yazılan değer tek adımda `decimals` basamağına
yarımda sıfırdan uzağa yuvarlandı. Çıkış sütunları her vektörde girdi sütunları + xbar, range, xbar_cl, xbar_ucl,
xbar_lcl, r_cl, r_ucl, r_lcl, xbar_out, r_out. Aşağıda satır başına "x̄ / R → out" verilir.

Varsayımlar (sözleşme açıkça söylemiyor):
- "32 tam basamak" yalnız rakamları sayar; eksi işareti basamak değildir (`-` + 32 dokuz geçerli yazılır).
- `decimals` için `2.0` gibi kayan nokta yazımı vektörle sınanmadı: vektör dosyası JCS ile yazıldığından `2.0`
  dosyada `2` olur ve geçerli girdiye dönüşür.

## example-n2
Sözleşme örneği 1. x̄ 10.1, 10.1, 10.0, 11.1, 10.3; R 0.2, 0, 0.2, 0.2, 0.6. x̄̄ = 51.6/5 = 10.32; R̄ = 1.2/5 = 0.24.
A2·R̄ = 1.880 × 0.24 = 0.4512 → UCL 10.7712 → 10.77, LCL 9.8688 → 9.87. r_ucl = 3.267 × 0.24 = 0.78408 → 0.78;
r_lcl 0.00. S4 11.1 > 10.7712 → 1; diğerleri 0. Bütün R ≤ 0.78408 → r_out 0. `not` sütunu (boş hücreler) aynen.

## example-n7
Sözleşme örneği 2. A: Σ 28, x̄ 4, R 6. B: Σ 21.1, x̄ 21.1/7 = 3.0142857… → 3.0143, R 0.1.
x̄̄ = 49.1/14 = 3.5071428… → 3.5071; R̄ = 3.05. A2·R̄ = 0.419 × 3.05 = 1.27795 → UCL 4.7850928… → 4.7851,
LCL 2.2291928… → 2.2292; iki x̄ içeride → 0. r_ucl = 1.924 × 3.05 = 5.8682; r_lcl = 0.076 × 3.05 = 0.2318.
A: 6 > 5.8682 → 1; B: 0.1 < 0.2318 → 1.

## typical-n5
n = 5, decimals 3. G1 Σ 125.00 → 25.000, R 25.02 − 24.98 = 0.04. G2 Σ 125.03 → 25.006, R 25.03 − 24.97 = 0.06.
G3 Σ 124.94 → 24.988, R 25.01 − 24.96 = 0.05. G4 Σ 125.50 → 25.100, R 25.12 − 25.08 = 0.04.
x̄̄ = 100.094/4 = 25.0235 → tam yarı → 25.024. R̄ = 0.19/4 = 0.0475 → tam yarı → 0.048.
A2·R̄ = 0.577 × 0.0475 = 0.0274075 → UCL 25.0509075 → 25.051; LCL 24.9960925 → 24.996.
G3 24.988 < 24.9960925 → 1; G4 25.1 > 25.0509075 → 1; G1, G2 → 0.
r_ucl = 2.114 × 0.0475 = 0.100415 → 0.100; r_lcl 0 → 0.000; bütün R ≤ 0.100415 → 0.

## typical-n10
n = 10, decimals 3. A: 1…10, Σ 55 → 5.5, R 9. B: dokuz 2 ve bir 3, Σ 21 → 2.1, R 1. C: 5,6 beş kez, Σ 55 → 5.5, R 1.
x̄̄ = 13.1/3 = 4.3666… → 4.367; R̄ = 11/3 = 3.6666… → 3.667. A2·R̄ = 0.308 × 11/3 = 3.388/3.
UCL = (13.1 + 3.388)/3 = 16.488/3 = 5.496 → 5.496; LCL = 9.712/3 = 3.23733… → 3.237.
A: 5.5 > 5.496 → 1; B: 2.1 < 3.2373 → 1; C: 5.5 → 1.
r_ucl = 1.777 × 11/3 = 19.547/3 = 6.51566… → 6.516; r_lcl = 0.223 × 11/3 = 2.453/3 = 0.81766… → 0.818.
A: 9 > 6.5157 → 1; B, C: 1 içeride → 0.

## n-six
n = 6 (D3 = 0'ın son satırı), decimals 3. A: 1…6 → 3.5, R 5. B: beş 2 ve bir 3 → 13/6 = 2.1666… → 2.167, R 1.
x̄̄ = (21/6 + 13/6)/2 = 17/6 = 2.8333… → 2.833; R̄ = 3. A2·R̄ = 0.483 × 3 = 1.449 → UCL 4.28233… → 4.282,
LCL 1.38433… → 1.384; iki x̄ içeride. r_ucl = 2.004 × 3 = 6.012; r_lcl = 0 × 3 → 0.000. R'ler içeride → 0.

## example-k2-integer
Sözleşme örneği 3. `measurement_columns` [x2, x1] (tablo sırasının tersi). x̄ 2.5 → 3, −2.5 → −3; R 1, 1.
x̄̄ 0 → 0; R̄ 1 → 1; A2·R̄ = 1.88 → UCL 1.88 → 2, LCL −1.88 → −2 (kırpılmaz). r_ucl 3.267 → 3; r_lcl 0.
2.5 > 1.88 ve −2.5 < −1.88 → xbar_out 1, 1; r_out 0, 0.

## decimals-eight
n = 3, decimals 8. A: 1, 0, 0 → x̄ 1/3 = 0.33333333|3… → 0.33333333, R 1. B: 0, 0, 0 → 0, R 0.
x̄̄ = 1/6 = 0.16666666|6… → 0.16666667; R̄ = 0.5 → 0.50000000. A2·R̄ = 1.023 × 0.5 = 0.5115.
UCL = 1/6 + 0.5115 = 0.67816666|6… → 0.67816667; LCL = 1/6 − 0.5115 = −0.34483333|3… → −0.34483333.
r_ucl = 2.574 × 0.5 = 1.287 → 1.28700000; r_lcl 0. Bütün out 0.

## limit-equal-xbar
n = 2, decimals 2. Satırlar (11.38, 12.38), (7.62, 8.62), (9.5, 10.5): x̄ 11.88, 8.12, 10; R 1, 1, 1.
x̄̄ = 30/3 = 10; R̄ = 1; UCL = 10 + 1.88 = 11.88, LCL = 8.12. 11.88 = UCL ve 8.12 = LCL → içeride → 0.
r_ucl = 3.267 → 3.27; r_lcl 0 → 0.00; R = 1 → 0.

## limit-outside-xbar
Aynı yapı, decimals 8: (11.38000002, 12.38000002) → x̄ 11.88000002; (7.61999998, 8.61999998) → 8.11999998; R 1.
x̄̄ = 30/3 = 10 (sapmalar birbirini götürür), R̄ = 1, UCL 11.88, LCL 8.12. 11.88000002 > 11.88 → 1;
8.11999998 < 8.12 → 1; 10 → 0. r_ucl 3.26700000.

## limit-equal-r
n = 7, decimals 4. A: altı 10 ve 11.924 → Σ 71.924, x̄ 10.274857… → 10.2749, R 1.924. B: altı 10 ve 10.076 →
Σ 70.076, x̄ 10.010857… → 10.0109, R 0.076. C: 10, 10.5, 10, 10, 10, 10, 11 → Σ 71.5, x̄ 10.214285… → 10.2143, R 1.
R̄ = 3/3 = 1. r_ucl = 1.924, r_lcl = 0.076: A ve B tam limitte → 0; C → 0.
x̄̄ = 213.5/21 = 10.1666… → 10.1667; A2·R̄ = 0.419 → UCL 10.58566… → 10.5857, LCL 9.74766… → 9.7477; x̄'ler içeride.

## limit-outside-r
Aynı yapı, decimals 8: A son ölçüm 11.92400001 → R 1.92400001; B son ölçüm 10.07599999 → R 0.07599999. R toplamı
yine 3 → R̄ 1, r_ucl 1.924, r_lcl 0.076. A 1.92400001 > 1.924 → 1; B 0.07599999 < 0.076 → 1; C → 0.
x̄: A 71.92400001/7 = 10.274857144… → 10.27485714; B 70.07599999/7 = 10.010857141… → 10.01085714;
C 71.5/7 = 10.21428571|4… → 10.21428571. x̄̄ = 213.5/21 → 10.16666667; UCL 10.58566667; LCL 9.74766667.

## integer-digits-max
N = 32 dokuz. decimals 0. Satırlar (N, N), (−N, −N): x̄ N ve −N (32 basamak), R 0, 0; x̄̄ 0, R̄ 0; limitler 0.
N > 0 → 1; −N < 0 → 1; r_out 0.

## integer-digits-max-fraction
decimals 1. Dört hücre de N.5: x̄ = x̄̄ = UCL = LCL = N.5 (32 tam basamak, 1 kesir), R̄ 0 → 0.0. out 0.

## zero-range
n = 3, decimals 2. (5,5,5), (7,7,7), (6,6,6): x̄ 5, 7, 6; R 0. x̄̄ 6, R̄ 0 → UCL = LCL = 6.00, r limitleri 0.00.
5 < 6 → 1; 7 > 6 → 1; 6 = 6 → 0. R 0 = r_ucl = r_lcl → 0.

## half-up-tie
n = 2, decimals 2. (0.12, 0.13) → x̄ 0.125 → 0.13; (−0.13, −0.12) → −0.125 → −0.13; R 0.01, 0.01.
x̄̄ 0 → 0.00; R̄ 0.01; A2·R̄ 0.0188 → UCL 0.02, LCL −0.02. 0.125 > 0.0188 → 1; −0.125 < −0.0188 → 1.
r_ucl 0.03267 → 0.03; r_lcl 0.00; R → 0.

## negative-zero
n = 2, decimals 2. (−0.004, 0) → x̄ −0.002 → `0.00` (eksi sıfır yazılmaz), R 0.004 → 0.00. (−0, 0.002) → x̄
0.001 → 0.00, R 0.002 → 0.00. x̄̄ = −0.001/2 = −0.0005 → `0.00`; R̄ 0.003 → 0.00; A2·R̄ 0.00564:
UCL 0.00514 → 0.01; LCL −0.00614 → −0.01. x̄'ler içeride → 0. r_ucl 3.267 × 0.003 = 0.009801 → 0.01; r_lcl 0.00.

## exact-comparison
n = 2, decimals 2. (11.381, 12.381) → x̄ 11.881 → yazılı 11.88; (7.619, 8.619) → 8.119 → 8.12; (9.5, 10.5) → 10.
x̄̄ 10, R̄ 1, UCL 11.88, LCL 8.12 (yazılı x̄ ile aynı). Kesin 11.881 > 11.88 → 1; 8.119 < 8.12 → 1; 10 → 0.

## column-names
Sütunlar `XBAR`, ` ` (tek boşluk), `b`, `Range`; ölçümler [` `, `b`]; decimals 1. (1, 2) → x̄ 1.5, R 1;
(3, 5) → 4, R 2. x̄̄ 2.75 → tam yarı → 2.8; R̄ 1.5; A2·R̄ 2.82 → UCL 5.57 → 5.6, LCL −0.07 → −0.1.
r_ucl 3.267 × 1.5 = 4.9005 → 4.9; r_lcl 0.0. Bütün out 0. `XBAR`/`Range` hücreleri (`abc`, boş, `x y`) aynen.

## duplicate-rows
n = 3, decimals 3. (1,2,3) iki kez ve (4,4,4): x̄ 2, 2, 4; R 2, 2, 0. k = 3: x̄̄ 8/3 = 2.6666… → 2.667;
R̄ 4/3 = 1.3333… → 1.333. A2·R̄ = 1.023 × 4/3 = 1.364 → UCL 4.030666… → 4.031, LCL 1.302666… → 1.303.
4 < 4.0307 → 0. r_ucl = 2.574 × 4/3 = 3.432; r_lcl 0. Bütün out 0.

## equal-decimal-forms
n = 2, decimals 2. (`010.50`, `10.000`) → 10.25, R 0.5; (`-0`, `0.50`) → 0.25, R 0.5; (`0009`, `9.00000000`) → 9, R 0.
x̄̄ 19.5/3 = 6.5; R̄ 1/3 → 0.33. A2·R̄ = 1.88/3 = 0.62666… → UCL 7.12666… → 7.13, LCL 5.87333… → 5.87.
10.25 > UCL, 0.25 < LCL, 9 > UCL → 1, 1, 1. r_ucl = 3.267/3 = 1.089 → 1.09; r_lcl 0.00; R → 0. Hücreler aynen.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
XR = lambda tablo, olcum, ondalik: {"table": tablo, "measurement_columns": olcum, "decimals": ondalik}  # noqa: E731
YENI = ["xbar", "range", "xbar_cl", "xbar_ucl", "xbar_lcl", "r_cl", "r_ucl", "r_lcl", "xbar_out", "r_out"]
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
M2 = ["m1", "m2"]
M3 = ["m1", "m2", "m3"]
M5 = ["m1", "m2", "m3", "m4", "m5"]
M6 = ["m1", "m2", "m3", "m4", "m5", "m6"]
M7 = ["m1", "m2", "m3", "m4", "m5", "m6", "m7"]
M10 = ["m%d" % i for i in range(1, 11)]
M11 = ["m%d" % i for i in range(1, 12)]


def V(vid, case, covers, oracle, sutunlar, satirlar, olcum, ondalik, sonuclar):
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle,
            "input": XR(T(sutunlar, satirlar), olcum, ondalik),
            "expected": {"table": T(sutunlar + YENI, EK(satirlar, sonuclar))}}


def S(x, r, lim, out):
    return [x, r] + lim + out


EX1 = [["S1", "10.0", "10.2", ""], ["S2", "10.1", "10.1", "kalibrasyon"], ["S3", "9.9", "10.1", ""],
       ["S4", "11.0", "11.2", "takim degisti"], ["S5", "10.0", "10.6", ""]]
EX1L = ["10.32", "10.77", "9.87", "0.24", "0.78", "0.00"]
EX2 = [["A", "1", "2", "3", "4", "5", "6", "7"], ["B", "3", "3", "3", "3", "3", "3", "3.1"]]
EX2L = ["3.5071", "4.7851", "2.2292", "3.0500", "5.8682", "0.2318"]
N5 = [["G1", "25.02", "24.98", "25.01", "25.00", "24.99"], ["G2", "25.03", "25.01", "24.97", "25.02", "25.00"],
      ["G3", "24.96", "25.00", "24.99", "25.01", "24.98"], ["G4", "25.10", "25.08", "25.12", "25.09", "25.11"]]
N5L = ["25.024", "25.051", "24.996", "0.048", "0.100", "0.000"]
N10 = [["A"] + [str(i) for i in range(1, 11)], ["B"] + ["2"] * 9 + ["3"], ["C"] + ["5", "6"] * 5]
N10L = ["4.367", "5.496", "3.237", "3.667", "6.516", "0.818"]
N6 = [["A", "1", "2", "3", "4", "5", "6"], ["B", "2", "2", "2", "2", "2", "3"]]
N6L = ["2.833", "4.282", "1.384", "3.000", "6.012", "0.000"]
LEQ = [["U", "11.38", "12.38"], ["L", "7.62", "8.62"], ["M", "9.5", "10.5"]]
LEQL = ["10.00", "11.88", "8.12", "1.00", "3.27", "0.00"]
LOUT = [["U", "11.38000002", "12.38000002"], ["L", "7.61999998", "8.61999998"], ["M", "9.5", "10.5"]]
LOUTL = ["10.00000000", "11.88000000", "8.12000000", "1.00000000", "3.26700000", "0.00000000"]
REQ = [["A"] + ["10"] * 6 + ["11.924"], ["B"] + ["10"] * 6 + ["10.076"], ["C", "10", "10.5", "10", "10", "10", "10", "11"]]
REQL = ["10.1667", "10.5857", "9.7477", "1.0000", "1.9240", "0.0760"]
ROUT = [["A"] + ["10"] * 6 + ["11.92400001"], ["B"] + ["10"] * 6 + ["10.07599999"],
        ["C", "10", "10.5", "10", "10", "10", "10", "11"]]
ROUTL = ["10.16666667", "10.58566667", "9.74766667", "1.00000000", "1.92400000", "0.07600000"]
NF = N + ".5"
EXACT = [["U", "11.381", "12.381"], ["L", "7.619", "8.619"], ["M", "9.5", "10.5"]]
TEMEL = T(["kod", "m1", "m2"], [["A", "1", "2"], ["B", "3", "5"]])

VEKTORLER = [
    V("example-n2", "typical", ["subgroup-size-2-6", "subgroup-size-range", "unchecked-columns"], "example-n2",
      ["alt_grup", "o1", "o2", "not"], EX1, ["o1", "o2"], 2,
      [S("10.10", "0.20", EX1L, ["0", "0"]), S("10.10", "0.00", EX1L, ["0", "0"]),
       S("10.00", "0.20", EX1L, ["0", "0"]), S("11.10", "0.20", EX1L, ["1", "0"]),
       S("10.30", "0.60", EX1L, ["0", "0"])]),
    V("example-n7", "typical", ["d3-threshold", "subgroup-count-min", "subgroup-size-7-10"], "example-n7",
      ["kod"] + M7, EX2, M7, 4,
      [S("4.0000", "6.0000", EX2L, ["0", "1"]), S("3.0143", "0.1000", EX2L, ["0", "1"])]),
    V("typical-n5", "typical", ["half-up-tie", "subgroup-size-2-6"], "typical-n5",
      ["parca"] + M5, N5, M5, 3,
      [S("25.000", "0.040", N5L, ["0", "0"]), S("25.006", "0.060", N5L, ["0", "0"]),
       S("24.988", "0.050", N5L, ["1", "0"]), S("25.100", "0.040", N5L, ["1", "0"])]),
    V("typical-n10", "typical", ["subgroup-size-7-10", "subgroup-size-range"], "typical-n10",
      ["kod"] + M10, N10, M10, 3,
      [S("5.500", "9.000", N10L, ["1", "1"]), S("2.100", "1.000", N10L, ["1", "0"]),
       S("5.500", "1.000", N10L, ["1", "0"])]),
    # sınırlar
    V("n-six", "boundary", ["d3-threshold"], "n-six", ["kod"] + M6, N6, M6, 3,
      [S("3.500", "5.000", N6L, ["0", "0"]), S("2.167", "1.000", N6L, ["0", "0"])]),
    V("example-k2-integer", "boundary",
      ["column-order-irrelevant", "decimals-range", "half-up-tie", "negative-values", "subgroup-count-min"],
      "example-k2-integer", ["x1", "x2"], [["2", "3"], ["-3", "-2"]], ["x2", "x1"], 0,
      [S("3", "1", ["0", "2", "-2", "1", "3", "0"], ["1", "0"]),
       S("-3", "1", ["0", "2", "-2", "1", "3", "0"], ["1", "0"])]),
    V("decimals-eight", "boundary", ["decimals-range"], "decimals-eight", ["kod"] + M3,
      [["A", "1", "0", "0"], ["B", "0", "0", "0"]], M3, 8,
      [S("0.33333333", "1.00000000", ["0.16666667", "0.67816667", "-0.34483333", "0.50000000", "1.28700000",
                                      "0.00000000"], ["0", "0"]),
       S("0.00000000", "0.00000000", ["0.16666667", "0.67816667", "-0.34483333", "0.50000000", "1.28700000",
                                      "0.00000000"], ["0", "0"])]),
    V("limit-equal-xbar", "boundary", ["limit-equality"], "limit-equal-xbar", ["kod"] + M2, LEQ, M2, 2,
      [S("11.88", "1.00", LEQL, ["0", "0"]), S("8.12", "1.00", LEQL, ["0", "0"]),
       S("10.00", "1.00", LEQL, ["0", "0"])]),
    V("limit-outside-xbar", "boundary", ["fraction-digits-max", "limit-equality"], "limit-outside-xbar",
      ["kod"] + M2, LOUT, M2, 8,
      [S("11.88000002", "1.00000000", LOUTL, ["1", "0"]), S("8.11999998", "1.00000000", LOUTL, ["1", "0"]),
       S("10.00000000", "1.00000000", LOUTL, ["0", "0"])]),
    V("limit-equal-r", "boundary", ["d3-threshold", "limit-equality"], "limit-equal-r", ["kod"] + M7, REQ, M7, 4,
      [S("10.2749", "1.9240", REQL, ["0", "0"]), S("10.0109", "0.0760", REQL, ["0", "0"]),
       S("10.2143", "1.0000", REQL, ["0", "0"])]),
    V("limit-outside-r", "boundary", ["fraction-digits-max", "limit-equality"], "limit-outside-r",
      ["kod"] + M7, ROUT, M7, 8,
      [S("10.27485714", "1.92400001", ROUTL, ["0", "1"]), S("10.01085714", "0.07599999", ROUTL, ["0", "1"]),
       S("10.21428571", "1.00000000", ROUTL, ["0", "0"])]),
    V("integer-digits-max", "boundary", ["integer-digits-max", "negative-values"], "integer-digits-max",
      ["a", "b"], [[N, N], ["-" + N, "-" + N]], ["a", "b"], 0,
      [S(N, "0", ["0"] * 6, ["1", "0"]), S("-" + N, "0", ["0"] * 6, ["1", "0"])]),
    V("integer-digits-max-fraction", "boundary", ["integer-digits-max"], "integer-digits-max-fraction",
      ["a", "b"], [[NF, NF], [NF, NF]], ["a", "b"], 1,
      [S(NF, "0.0", [NF, NF, NF, "0.0", "0.0", "0.0"], ["0", "0"])] * 2),
    # uçlar
    V("zero-range", "edge", ["zero-range"], "zero-range", ["kod"] + M3,
      [["A", "5", "5", "5"], ["B", "7", "7", "7"], ["C", "6", "6", "6"]], M3, 2,
      [S("5.00", "0.00", ["6.00", "6.00", "6.00", "0.00", "0.00", "0.00"], ["1", "0"]),
       S("7.00", "0.00", ["6.00", "6.00", "6.00", "0.00", "0.00", "0.00"], ["1", "0"]),
       S("6.00", "0.00", ["6.00", "6.00", "6.00", "0.00", "0.00", "0.00"], ["0", "0"])]),
    V("half-up-tie", "edge", ["half-up-tie", "negative-values"], "half-up-tie", ["kod"] + M2,
      [["P", "0.12", "0.13"], ["N", "-0.13", "-0.12"]], M2, 2,
      [S("0.13", "0.01", ["0.00", "0.02", "-0.02", "0.01", "0.03", "0.00"], ["1", "0"]),
       S("-0.13", "0.01", ["0.00", "0.02", "-0.02", "0.01", "0.03", "0.00"], ["1", "0"])]),
    V("negative-zero", "edge", ["negative-zero"], "negative-zero", ["kod"] + M2,
      [["A", "-0.004", "0"], ["B", "-0", "0.002"]], M2, 2,
      [S("0.00", "0.00", ["0.00", "0.01", "-0.01", "0.00", "0.01", "0.00"], ["0", "0"])] * 2),
    V("exact-comparison", "edge", ["exact-comparison"], "exact-comparison", ["kod"] + M2, EXACT, M2, 2,
      [S("11.88", "1.00", LEQL, ["1", "0"]), S("8.12", "1.00", LEQL, ["1", "0"]),
       S("10.00", "1.00", LEQL, ["0", "0"])]),
    V("column-names", "edge", ["column-names-exact", "column-order-irrelevant", "unchecked-columns"],
      "column-names", ["XBAR", " ", "b", "Range"], [["abc", "1", "2", ""], ["", "3", "5", "x y"]], [" ", "b"], 1,
      [S("1.5", "1.0", ["2.8", "5.6", "-0.1", "1.5", "4.9", "0.0"], ["0", "0"]),
       S("4.0", "2.0", ["2.8", "5.6", "-0.1", "1.5", "4.9", "0.0"], ["0", "0"])]),
    V("duplicate-rows", "edge", ["duplicate-rows"], "duplicate-rows", ["kod"] + M3,
      [["A", "1", "2", "3"], ["A", "1", "2", "3"], ["B", "4", "4", "4"]], M3, 3,
      [S("2.000", "2.000", ["2.667", "4.031", "1.303", "1.333", "3.432", "0.000"], ["0", "0"])] * 2
      + [S("4.000", "0.000", ["2.667", "4.031", "1.303", "1.333", "3.432", "0.000"], ["0", "0"])]),
    V("equal-decimal-forms", "edge", ["equal-decimal-forms", "negative-zero"], "equal-decimal-forms",
      ["kod"] + M2, [["A", "010.50", "10.000"], ["B", "-0", "0.50"], ["C", "0009", "9.00000000"]], M2, 2,
      [S("10.25", "0.50", ["6.50", "7.13", "5.87", "0.33", "1.09", "0.00"], ["1", "0"]),
       S("0.25", "0.50", ["6.50", "7.13", "5.87", "0.33", "1.09", "0.00"], ["1", "0"]),
       S("9.00", "0.00", ["6.50", "7.13", "5.87", "0.33", "1.09", "0.00"], ["1", "0"])]),
    # geçersiz
    {"id": "subgroup-size-one", "case": "invalid", "covers": ["subgroup-size-range"], "oracle": "sozlesme",
     "input": XR(TEMEL, ["m1"], 2)},
    {"id": "subgroup-size-eleven", "case": "invalid", "covers": ["subgroup-size-range"], "oracle": "sozlesme",
     "input": XR(T(M11, [[str(i) for i in range(11)], [str(i) for i in range(1, 12)]]), M11, 2)},
    {"id": "subgroup-count-one", "case": "invalid", "covers": ["subgroup-count-min"], "oracle": "sozlesme",
     "input": XR(T(["kod", "m1", "m2"], [["A", "1", "2"]]), M2, 2)},
    {"id": "subgroup-count-zero", "case": "invalid", "covers": ["subgroup-count-min"], "oracle": "sozlesme",
     "input": XR(T(["kod", "m1", "m2"], []), M2, 2)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": XR(TEMEL, M2, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": XR(TEMEL, M2, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": XR(TEMEL, M2, "2")},
    {"id": "integer-digits-over-range", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": XR(T(["a", "b"], [["-" + N, N], ["0", "0"]]), ["a", "b"], 0)},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": XR(T(["a", "b"], [[NF, NF], [NF, NF]]), ["a", "b"], 0)},
    {"id": "integer-digits-over-limit", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": XR(T(["a", "b"], [["0", "5" + "0" * 31], ["0", "5" + "0" * 31]]), ["a", "b"], 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": XR(T(["kod", "m1", "m2"], [["A", "1", "2"], ["B", "3", "5.000000001"]]), M2, 2)},
    {"id": "measurement-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": XR(T(["kod", "m1", "m2"], [["A", "1", "2"], ["B", "", "5"]]), M2, 2)},
    {"id": "measurement-cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": XR(T(["kod", "m1", "m2"], [["A", "10,2", "2"], ["B", "3", "5"]]), M2, 2)},
    {"id": "measurement-cell-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": XR(T(["kod", "m1", "m2"], [["A", "1", "1e3"], ["B", "3", "5"]]), M2, 2)},
    {"id": "measurement-column-case", "case": "invalid", "covers": ["column-names-exact"], "oracle": "sozlesme",
     "input": XR(T(["kod", "o1", "o2"], [["A", "1", "2"], ["B", "3", "5"]]), ["O1", "o2"], 2)},
    {"id": "measurement-columns-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": XR(TEMEL, ["m1", "m1"], 2)},
    {"id": "fixed-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": XR(T(["xbar", "m1", "m2"], [["A", "1", "2"], ["B", "3", "5"]]), M2, 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": XR(T(["kod", "m1", "m2"], [["A", "1", "2"], ["B", "3"]]), M2, 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": TEMEL, "measurement_columns": M2}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**XR(TEMEL, M2, 2), "subgroup_size": 2}},
]
