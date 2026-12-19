from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "spc-p-chart-limits"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each subgroup's fraction defective, the overall center line and per-row variable-sample p chart "
            "control limits from inspected and defective counts, and append them to the shared table.")
GOVDE = (
    "Her satırı bir alt grup olan tabloda muayene edilen adet (n_i) ve hatalı adetten (d_i) satırın hatalı oranını "
    "(p), bütün tablodan merkez çizgisini (p̄) ve satır başına değişken p kartı limitlerini hesaplar. Kaynak: "
    "NIST/SEMATECH e-Handbook of Statistical Methods, §6.3.3.2: p̄ = Σhatalı / Σadet, UCL/LCL = p̄ ± 3·√(p̄(1 − p̄)/n).\n\n"
    "Girdi: `table`, `inspected_column`, `defective_column` (iki ad farklı) ve `decimals` (0–8 JSON tam sayısı; "
    "`\"4\"`, `true`, `null` geçersiz; satır olmasa da doğrulanır); başka alan yoktur.\n\n"
    "- Adet: ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`), tam sayı değerli (`100.0` = 100) ve ≥ 1; "
    "`0`, `-0`, `0.0` ve `100.5` geçersiz. Hatalı: ondalık metin, tam sayı değerli, 0 ≤ d_i ≤ n_i; `-0` sıfırdır.\n"
    "- p_i = d_i/n_i ve p̄ = D/N (D = Σd_i, N = Σn_i) kesin kesir; V_i = D·(N − D)/(N²·n_i).\n"
    "- Limitler Python `decimal` bağlamı `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999)` "
    "ile sırasıyla: pb = D/N, v = V_i (50 anlamlı basamağa doğru yuvarlanmış), s = sqrt(v), m = 3·s, u = pb + m, "
    "l = pb − m. `u` > 1 ise UCL 1'e kırpılır, `l` < 0 ise LCL 0 alınır. Kayan nokta ve başka karekök yolu yoktur.\n"
    "- p̄ = 0 (bütün sütunlar sıfır) ve p̄ = 1 (UCL = LCL = 1) geçerlidir.\n"
    "- Yazım: `p` kesin p_i'den, `p_cl` kesin p̄'den, `p_ucl`/`p_lcl` kırpılmış 50 basamaklı değerden, tek adımda "
    "`decimals` kesir basamağına yarımda sıfırdan uzağa yuvarlanır ve tam o kadar kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok); negatif sıfır yazılmaz.\n"
    "- Çıkış: girdi sütunları ve satırları aynen, sona sırasıyla `p`, `p_cl`, `p_ucl`, `p_lcl`; aynı n_i aynı "
    "limitleri verir. Bu adlardan biri tabloda varsa girdi geçersizdir (`P` farklı addır). Satırsız tablo: yalnız "
    "4 sütun adı eklenir. Diğer sütunlar denetlenmez, aynen taşınır.\n\n"
    "Önkoşullar: sütun adları birebir eşleşir (harf duyarlı, kırpma yok; `\" \"` geçerli ad); adı geçen iki "
    "sütun tabloda vardır; her satır başlık genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "inspected_column", "defective_column", "decimals"],
    "description": "Alt grup tablosu, muayene edilen adet ve hatalı adet sütunlarının adları, yazım kesir basamağı.",
    "properties": {
        "table": TABLO, "inspected_column": SUTUN_ADI, "defective_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["equal-sample-size", "variable-sample-size"]
SINIRLAR = ["count-digits-max", "decimals-range", "defective-range", "fraction-digits-max", "inspected-min",
            "integer-valued", "lcl-clip", "no-rows", "ucl-clip"]
UCLAR = ["all-defective", "column-names-exact", "duplicate-rows", "equal-decimal-forms", "half-up-tie",
         "negative-zero", "same-n-same-limits", "unchecked-columns", "zero-defects"]
KAPSAM = {
    "variable-sample-size": "Günlük farklı adetler: satır başına farklı limit; negatif LCL 0.",
    "equal-sample-size": "Beş eşit adetli alt grup: limitler bütün satırlarda aynı.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, satırsız tabloda -1 ve metin `\"4\"` INVALID_INPUT.",
    "inspected-min": "Adet 1 geçerli; `0` ve `-0` INVALID_INPUT.",
    "defective-range": "Hatalı 0 ve hatalı = adet geçerli; hatalı > adet ve -1 INVALID_INPUT.",
    "integer-valued": "`10.0` tam sayı sayılır; adet `12.5` ve hatalı `2.5` INVALID_INPUT.",
    "ucl-clip": "u > 1 olan satırda UCL 1'e kırpılır; aynı tabloda u = 0.9983 olan satır kırpılmaz.",
    "lcl-clip": "l = -0.0004 olan satırda LCL 0 (`-0.0004` değil); l = 0.0016 olan satır olduğu gibi.",
    "no-rows": "Satırsız tablo: yalnız 4 sütun adı eklenir; bilinmeyen sütun adı yine INVALID_INPUT.",
    "count-digits-max": "32 basamaklı adet ve hatalı geçerli; 33 basamaklı adet INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı `100.00000000` geçerli; 9 kesir basamaklı hücre INVALID_INPUT.",
    "zero-defects": "Hiç hatalı yok: p̄ = 0, bütün değerler `0.00`.",
    "all-defective": "Her birim hatalı: p̄ = 1, UCL = LCL = 1.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.125 → 0.13, 0.65 → 0.7, 0.35 → 0.4, 0.78125 → 0.7813, 0.5 → 1.",
    "negative-zero": "Hatalı `-0` sıfırdır; p `0.0000` yazılır.",
    "equal-decimal-forms": "`0100`, `100.00000000`, `04`, `4.0` sayısal değerleriyle; hücreler aynen.",
    "column-names-exact": "`P` sabit adla çakışmaz; `\" \"` adet sütunu adı olarak birebir eşleşir; `Muayene` "
                          "`muayene` ile eşleşmez.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş ve harfli hücreler aynen taşınır.",
    "duplicate-rows": "Aynı değerli iki satır iki ayrı alt gruptur; ikisi de D ve N'ye katılır.",
    "same-n-same-limits": "Aynı n_i'li satırlar aynı `p_ucl`/`p_lcl` değerini taşır.",
}
ORNEK_GECERLI = "example-variable-n"
ORNEK_GECERSIZ = "inspected-zero"
OGRETI = ("p kartında her alt grubun hatalı oranı p = d/n, merkez çizgisi bütün tablonun toplam hatalısının toplam "
          "adede oranıdır (oranların ortalaması değil). Limitler satırın kendi n'iyle p̄ ± 3·√(p̄(1−p̄)/n) olarak "
          "50 anlamlı basamakla hesaplanır; oran 0 ile 1 arasında kaldığı için UCL 1'e, LCL 0'a kırpılır. Yazarken "
          "her değer bir kez yarımda yukarı yuvarlanır.")
KAYNAK = ("Formül: NIST/SEMATECH e-Handbook of Statistical Methods, §6.3.3.2 \"Proportions Control Charts\" (ABD "
          "hükümeti eseri, kamu malı); kırpma ve 50 basamaklı hesap adımları sözleşmeden. Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı (p ve p̄ kesin kesir; karekök sözleşmedeki adımlarla, Python `decimal` "
          "bağlamında ayrı bir aritmetik denetimi olarak, beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: p_i = d_i/n_i ve p̄ = D/N kesin kesir; V_i = D(N − D)/(N²·n_i); s = √V_i, m = 3s, u = p̄ + m,
l = p̄ − m sözleşmedeki 50 anlamlı basamaklı adımlarla; u > 1 → 1, l < 0 → 0; yazarken yarımda yukarı.
Sonuç sütunları her vektörde girdi sütunları + p, p_cl, p_ucl, p_lcl. Satır başına "(n, d)" verilir.

Varsayımlar (sözleşme açıkça söylemiyor):
- `decimals` için `4.0` gibi kayan nokta yazımı vektörle sınanmadı: vektör dosyası JCS ile yazıldığından `4.0`
  dosyada `4` olur ve geçerli girdiye dönüşür.

## example-variable-n
Sözleşme örneği 1. (100, 4), (80, 2), (120, 6), (100, 3): p 0.04, 0.025, 0.05, 0.03. D 15, N 400, p̄ 0.0375.
n = 100: V 0.0003609375, s 0.0189983551…, u 0.0944950655… → 0.0945; l −0.0195 → 0.0000.
n = 80: V 0.000451171875, s 0.0212408068…, u 0.1012224205… → 0.1012; l → 0.0000.
n = 120: V 0.00030078125, s 0.0173430461…, u 0.0895291384… → 0.0895; l → 0.0000.

## example-clip
Sözleşme örneği 2. (5, 4), (20, 10), (25, `10.0`): p 0.8, 0.5, 0.4. D 24, N 50, p̄ 0.48; p̄(1 − p̄) 0.2496.
n = 5: V 0.04992, s 0.2234278407…, u 1.1502835221… > 1 → 1.0000; l −0.1903 → 0.0000.
n = 20: V 0.01248, s 0.1117139203…, u 0.8151417610… → 0.8151; l 0.1448582389… → 0.1449.
n = 25: V 0.009984, s 0.0999199679…, u 0.7797599039… → 0.7798; l 0.1802400960… → 0.1802.

## equal-n
Beş alt grup n = 50: d 2, 5, 1, 4, 3 → p 0.04, 0.10, 0.02, 0.08, 0.06. D 15, N 250, p̄ 0.06.
V = 0.06 × 0.94 / 50 = 0.001128; s = 0.0335857112… (0.0336² = 0.00112896 hafif büyük); m 0.1007571337…;
u 0.1607571337… → 0.1608; l −0.0408 → 0.0000. Bütün satırlarda aynı limit.

## decimals-zero
(4, 1), (4, 3), decimals 0: p 0.25 → 0, 0.75 → 1. p̄ = 4/8 = 0.5 → tam yarı → 1. V = 0.25/4 = 1/16, s 0.25,
m 0.75, u 1.25 → 1; l −0.25 → 0. Nokta yazılmaz.

## decimals-eight
(3, 1), (7, 2), decimals 8: p 1/3 → 0.33333333, 2/7 = 0.28571428|57… → 0.28571429. p̄ 3/10 → 0.30000000.
n = 3: V 0.21/3 = 0.07, s 0.2645751311…, u 1.0937253933… > 1 → 1.00000000; l → 0.00000000.
n = 7: V 0.03, s 0.1732050807…, u 0.8196152422|7… → 0.81961524; l −0.2196 → 0.00000000.

## inspected-one
(1, 0), (1, 1), decimals 2: p 0.00, 1.00; p̄ 0.5 → 0.50; V 0.25, s 0.5, u 2 → 1.00; l −1 → 0.00.

## defective-range
(10, 0), (10, 10), decimals 4: p 0, 1; p̄ 0.5. V 0.025, s 0.1581138830…, m 0.4743416490…;
u 0.9743416490… → 0.9743; l 0.0256583509… → 0.0257 (pozitif, kırpılmaz).

## ucl-clip
(31, 24), (32, 25), decimals 4: p 24/31 = 0.774193… → 0.7742; 25/32 = 0.78125 → tam yarı → 0.7813.
D 49, N 63, p̄ 7/9 = 0.7777… → 0.7778.
n = 31: V = 49·14/(63²·31) = 14/2511, s 0.0746690561…, u 1.0017849461… > 1 → 1.0000; l 0.5537706094… → 0.5538.
n = 32: V = 7/1296, s 0.0734930919…, u 0.9982570536… ≤ 1 → 0.9983; l 0.5572985018… → 0.5573.

## lcl-clip
(43, 0), (44, 15), decimals 4: p 0, 15/44 = 0.340909… → 0.3409. D 15, N 87, p̄ 0.172413… → 0.1724.
n = 43: V = 15·72/(87²·43) = 120/36163, s 0.0576047634…, u 0.3452280833… → 0.3452; l −0.0004004971… < 0 → 0.0000.
n = 44: V = 30/9251, s 0.0569464016…, u 0.3432529980… → 0.3433; l 0.0015745881… → 0.0016.

## no-rows
Sütunlar gun, muayene, hatali; satır yok; decimals 4 → sütunlara p, p_cl, p_ucl, p_lcl eklenir, rows [].

## count-digits-max
Tek satır: adet N = 32 dokuz, hatalı (N − 1)/2 = 4 ve 31 dokuz (32 basamak). decimals 8.
p = p̄ = 0.5 − 1/(2N) = 0.49999…995 → 0.50000000. V = p̄(1 − p̄)/N ≈ 0.25 × 10^-32 → s ≈ 5 × 10^-17,
m ≈ 1.5 × 10^-16; u ≈ 0.50000000000000015 → 0.50000000; l ≈ 0.49999999999999985 → 0.50000000.

## zero-defects
(25, 0), (1, 0), (7, 0), decimals 2: D 0 → p̄ 0, V 0, s 0, u = l = 0. Bütün değerler 0.00.

## all-defective
(1, 1), (4, 4), decimals 0: p 1; p̄ 1; V 0 → u = l = 1. Bütün değerler 1.

## sqrt-exact-tie
Tek satır (100, 50), decimals 1: p = p̄ = 0.5. V = 0.25/100 = 0.0025, s 0.05 kesin, m 0.15;
u 0.65 → tam yarı → 0.7; l 0.35 → tam yarı → 0.4.

## example-tie
Sözleşme örneği 3. Tek satır (8, 1), decimals 2: p = p̄ = 0.125 → 0.13. V = 7/512 = 0.013671875,
s 0.1169267933…, u 0.4757803800… → 0.48; l −0.2258 → 0.00.

## negative-zero
(20, `-0`), (30, 3), decimals 4: p 0 → 0.0000, 0.1. D 3, N 50, p̄ 0.06.
n = 20: V 0.00282, s 0.0531036721…, u 0.2193110165… → 0.2193; l → 0.0000.
n = 30: V 0.00188, s 0.0433589667…, u 0.1900769003… → 0.1901; l → 0.0000.

## equal-decimal-forms
(`0100`, `04`), (`100.00000000`, `4.0`): iki satır da (100, 4); D 8, N 200, p̄ 0.04; p 0.0400.
V = 0.04 × 0.96 / 100 = 0.000384, s 0.0195959179…, u 0.0987877538… → 0.0988; l → 0.0000. Hücreler aynen.

## column-names
Sütunlar `lot`, ` ` (tek boşluk, adet), `hata`, `P`; decimals 3. (40, 2), (60, 3): p 0.05, 0.05. D 5, N 100, p̄ 0.05.
n = 40: V 0.0011875, s 0.0344601218…, u 0.1533803656… → 0.153; l → 0.000.
n = 60: V 0.000791666…, s 0.0281365716…, u 0.1344097150… → 0.134; l → 0.000. `lot`, `P` hücreleri aynen.

## duplicate-rows
(30, 3) iki kez ve (40, 2), decimals 4: p 0.1, 0.1, 0.05. D 8, N 100, p̄ 0.08.
n = 30: V = 0.0736/30, s 0.0495311349…, u 0.2285934049… → 0.2286; l → 0.0000.
n = 40: V = 0.0736/40 = 0.00184, s 0.0428952211…, u 0.2086856635… → 0.2087; l → 0.0000.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
PK = lambda tablo, adet, hatali, ondalik: {  # noqa: E731
    "table": tablo, "inspected_column": adet, "defective_column": hatali, "decimals": ondalik}
YENI = ["p", "p_cl", "p_ucl", "p_lcl"]
S3 = ["kod", "n", "d"]
N32 = "9" * 32
D32 = "4" + "9" * 31


def V(vid, case, covers, oracle, satirlar, ondalik, sonuclar, sutunlar=S3, adet="n", hatali="d"):
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle,
            "input": PK(T(sutunlar, satirlar), adet, hatali, ondalik),
            "expected": {"table": T(sutunlar + YENI, [s + r for s, r in zip(satirlar, sonuclar)])}}


def G(satirlar, ondalik=4, sutunlar=S3, adet="n", hatali="d"):
    return PK(T(sutunlar, satirlar), adet, hatali, ondalik)


EX1 = [["1", "100", "4"], ["2", "80", "2"], ["3", "120", "6"], ["4", "100", "3"]]
GECERLI = [["A", "50", "2"], ["B", "40", "1"]]

VEKTORLER = [
    V("example-variable-n", "typical", ["variable-sample-size"], "example-variable-n", EX1, 4,
      [["0.0400", "0.0375", "0.0945", "0.0000"], ["0.0250", "0.0375", "0.1012", "0.0000"],
       ["0.0500", "0.0375", "0.0895", "0.0000"], ["0.0300", "0.0375", "0.0945", "0.0000"]],
      sutunlar=["gun", "muayene", "hatali"], adet="muayene", hatali="hatali"),
    V("example-clip", "typical", ["integer-valued", "ucl-clip", "variable-sample-size"], "example-clip",
      [["A", "5", "4"], ["B", "20", "10"], ["C", "25", "10.0"]], 4,
      [["0.8000", "0.4800", "1.0000", "0.0000"], ["0.5000", "0.4800", "0.8151", "0.1449"],
       ["0.4000", "0.4800", "0.7798", "0.1802"]]),
    V("equal-n", "typical", ["equal-sample-size", "same-n-same-limits"], "equal-n",
      [["1", "50", "2"], ["2", "50", "5"], ["3", "50", "1"], ["4", "50", "4"], ["5", "50", "3"]], 4,
      [[p, "0.0600", "0.1608", "0.0000"] for p in ("0.0400", "0.1000", "0.0200", "0.0800", "0.0600")]),
    # sınırlar
    V("decimals-zero", "boundary", ["decimals-range", "half-up-tie", "ucl-clip"], "decimals-zero",
      [["A", "4", "1"], ["B", "4", "3"]], 0, [["0", "1", "1", "0"], ["1", "1", "1", "0"]]),
    V("decimals-eight", "boundary", ["decimals-range", "ucl-clip"], "decimals-eight",
      [["A", "3", "1"], ["B", "7", "2"]], 8,
      [["0.33333333", "0.30000000", "1.00000000", "0.00000000"],
       ["0.28571429", "0.30000000", "0.81961524", "0.00000000"]]),
    V("inspected-one", "boundary", ["inspected-min"], "inspected-one", [["A", "1", "0"], ["B", "1", "1"]], 2,
      [["0.00", "0.50", "1.00", "0.00"], ["1.00", "0.50", "1.00", "0.00"]]),
    V("defective-range", "boundary", ["defective-range", "lcl-clip"], "defective-range",
      [["A", "10", "0"], ["B", "10", "10"]], 4,
      [["0.0000", "0.5000", "0.9743", "0.0257"], ["1.0000", "0.5000", "0.9743", "0.0257"]]),
    V("ucl-clip", "boundary", ["half-up-tie", "ucl-clip"], "ucl-clip", [["A", "31", "24"], ["B", "32", "25"]], 4,
      [["0.7742", "0.7778", "1.0000", "0.5538"], ["0.7813", "0.7778", "0.9983", "0.5573"]]),
    V("lcl-clip", "boundary", ["lcl-clip"], "lcl-clip", [["A", "43", "0"], ["B", "44", "15"]], 4,
      [["0.0000", "0.1724", "0.3452", "0.0000"], ["0.3409", "0.1724", "0.3433", "0.0016"]]),
    V("no-rows", "boundary", ["no-rows"], "no-rows", [], 4, [], sutunlar=["gun", "muayene", "hatali"],
      adet="muayene", hatali="hatali"),
    V("count-digits-max", "boundary", ["count-digits-max"], "count-digits-max", [["A", N32, D32]], 8,
      [["0.50000000", "0.50000000", "0.50000000", "0.50000000"]]),
    # uçlar
    V("zero-defects", "edge", ["zero-defects"], "zero-defects", [["A", "25", "0"], ["B", "1", "0"], ["C", "7", "0"]],
      2, [["0.00", "0.00", "0.00", "0.00"]] * 3),
    V("all-defective", "edge", ["all-defective"], "all-defective", [["A", "1", "1"], ["B", "4", "4"]], 0,
      [["1", "1", "1", "1"]] * 2),
    V("sqrt-exact-tie", "edge", ["half-up-tie"], "sqrt-exact-tie", [["A", "100", "50"]], 1,
      [["0.5", "0.5", "0.7", "0.4"]]),
    V("example-tie", "edge", ["half-up-tie"], "example-tie", [["A", "8", "1"]], 2, [["0.13", "0.13", "0.48", "0.00"]]),
    V("negative-zero", "edge", ["negative-zero"], "negative-zero", [["A", "20", "-0"], ["B", "30", "3"]], 4,
      [["0.0000", "0.0600", "0.2193", "0.0000"], ["0.1000", "0.0600", "0.1901", "0.0000"]]),
    V("equal-decimal-forms", "edge", ["equal-decimal-forms", "fraction-digits-max", "same-n-same-limits"],
      "equal-decimal-forms", [["A", "0100", "04"], ["B", "100.00000000", "4.0"]], 4,
      [["0.0400", "0.0400", "0.0988", "0.0000"]] * 2),
    V("column-names", "edge", ["column-names-exact", "unchecked-columns"], "column-names",
      [["", "40", "2", "abc"], ["x", "60", "3", ""]], 3,
      [["0.050", "0.050", "0.153", "0.000"], ["0.050", "0.050", "0.134", "0.000"]],
      sutunlar=["lot", " ", "hata", "P"], adet=" ", hatali="hata"),
    V("duplicate-rows", "edge", ["duplicate-rows", "same-n-same-limits"], "duplicate-rows",
      [["A", "30", "3"], ["A", "30", "3"], ["B", "40", "2"]], 4,
      [["0.1000", "0.0800", "0.2286", "0.0000"]] * 2 + [["0.0500", "0.0800", "0.2087", "0.0000"]]),
    # geçersiz
    {"id": "inspected-zero", "case": "invalid", "covers": ["inspected-min"], "oracle": "sozlesme",
     "input": G(GECERLI + [["C", "0", "0"]])},
    {"id": "inspected-negative-zero", "case": "invalid", "covers": ["inspected-min"], "oracle": "sozlesme",
     "input": G(GECERLI + [["C", "-0", "0"]])},
    {"id": "inspected-fraction", "case": "invalid", "covers": ["integer-valued"], "oracle": "sozlesme",
     "input": G(GECERLI + [["C", "12.5", "1"]])},
    {"id": "defective-fraction", "case": "invalid", "covers": ["integer-valued"], "oracle": "sozlesme",
     "input": G(GECERLI + [["C", "10", "2.5"]])},
    {"id": "defective-over", "case": "invalid", "covers": ["defective-range"], "oracle": "sozlesme",
     "input": G(GECERLI + [["C", "4", "5"]])},
    {"id": "defective-negative", "case": "invalid", "covers": ["defective-range"], "oracle": "sozlesme",
     "input": G(GECERLI + [["C", "10", "-1"]])},
    {"id": "defective-cell-empty", "case": "invalid", "oracle": "sozlesme", "input": G(GECERLI + [["C", "10", ""]])},
    {"id": "inspected-33-digits", "case": "invalid", "covers": ["count-digits-max"], "oracle": "sozlesme",
     "input": G([["A", "1" + "0" * 32, "1"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(GECERLI + [["C", "100.000000000", "4"]])},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": G(GECERLI, adet="n", hatali="n")},
    {"id": "column-case", "case": "invalid", "covers": ["column-names-exact"], "oracle": "sozlesme",
     "input": G([["1", "100", "4"]], sutunlar=["gun", "muayene", "hatali"], adet="Muayene", hatali="hatali")},
    {"id": "fixed-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": G([["A", "50", "2", "x"]], sutunlar=["kod", "n", "d", "p"])},
    {"id": "fixed-name-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], sutunlar=["kod", "n", "d", "p_lcl"])},
    {"id": "unknown-column-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], adet="adet")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(GECERLI, 9)},
    {"id": "decimals-negative-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": G([], -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(GECERLI, "4")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": G(GECERLI + [["C", "10"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(S3, GECERLI), "inspected_column": "n", "decimals": 4}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**G(GECERLI), "sigma": "3"}},
]
