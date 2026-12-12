from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "batch-yield-reconciliation"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Reconcile each batch row: percentage of theoretical yield, accounted-for percentage and the exact "
            "unaccounted difference (input minus output and losses), per 21 CFR 210.3 and 211.103.")
GOVDE = (
    "Her parti satırında teorik girdi (I), gerçek çıktı (O) ve kayıplardan (L1…Lk) teorik verim yüzdesini, hesaba "
    "katılan miktar yüzdesini ve açıklanamayan uzlaştırma farkını hesaplar; `yield_pct`, `accounted_pct`, "
    "`unaccounted` sabit adlarıyla tablonun sonuna ekler. Kaynak: 21 CFR 210.3(b)(17)–(19) ve 211.103. Kabul "
    "sınırı, parti toplamı, nem/saflık düzeltmesi ve ambalaj uzlaştırması kapsam dışıdır.\n\n"
    "Girdi: `table`, `input_column`, `output_column`, `loss_columns` (0 ya da daha çok ad; boş liste geçerli) ve "
    "`decimals` (0–8 JSON tam sayısı, satır olmasa da doğrulanır); başka alan yoktur. Bütün adlar birbirinden "
    "farklıdır ve tabloda vardır.\n\n"
    "- Değerler ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`); I > 0, O ≥ 0, her kayıp ≥ 0. O > I ve "
    "A > I geçerlidir.\n"
    "- A = O + L1 + … + Lk. `yield_pct` = O / I × 100, `accounted_pct` = A / I × 100: kesin, `decimals` basamağa "
    "`half_up` (tam yarıda sıfırdan uzağa), her zaman tam `decimals` kesir basamağıyla (0 ise nokta yok). "
    "`unaccounted` = I − A, yuvarlanmaz, en kısa biçimde (sondaki sıfırlar ve boş nokta atılır). `-0` hiçbir "
    "sütunda yazılmaz. Yuvarlanmış yüzdelerin ya da `unaccounted`'ın tam kısmı 32 basamağı aşarsa (yuvarlamayla "
    "10^32 dahil) girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından üç yeni sütun; satır sayısı ve sırası aynı, "
    "satırlar bağımsız. Üç sabit addan biri tabloda varsa girdi geçersizdir. Satırsız tablo: yalnız üç sütun adı "
    "eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçmeyen sütunlar denetlenmez ve aynen taşınır. Adı geçen "
    "sütunlarda kurala uymayan tek bir hücre (kayıp sütununda boş hücre dahil) bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "input_column", "output_column", "loss_columns", "decimals"],
    "description": "Parti tablosu, teorik girdi ve gerçek çıktı sütunları, kayıp sütunları listesi, kesir basamağı.",
    "properties": {
        "table": TABLO, "input_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "loss_columns": {"type": "array", "uniqueItems": True, "items": SUTUN_ADI},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multiple-losses", "no-losses", "single-loss"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "input-positive", "integer-digits-max", "no-rows",
            "nonnegative-values"]
UCLAR = ["case-sensitive-names", "duplicate-batch", "equal-decimal-forms", "half-up-tie", "not-a-tie", "over-100",
         "unaccounted-shortest"]
KAPSAM = {
    "multiple-losses": "İki kayıp sütunu; fazla ölçüm (negatif fark) ve sıfır çıktı (sözleşme Örnek 1).",
    "single-loss": "Tek kayıp sütunu, `decimals` 3; devirli 2/3 ve tam yarı 89.0625 (sözleşme Örnek 2).",
    "no-losses": "`loss_columns` boş: A = O; `decimals` 0, verim %100 üstü (sözleşme Örnek 3).",
    "input-positive": "I = 0.00000001 geçerli; I `0` ve `-0` INVALID_INPUT.",
    "nonnegative-values": "O ve kayıp `0`, `-0`, `0.000` geçerli (`0.00` yazılır); -0.00000001 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"` (satırsızken de) INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yüzde ve fark geçerli; yüzdede 10^32 (çarpımla ya da yuvarlamayla) ve "
                          "farkta -10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre kesin; 9 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç sütun adı eklenir; sabit adlı sütun ve `decimals` yine denetlenir.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 89.0625 → 89.063, 6.25 → 6.3, 0.75 → 0.8, 50.5 → 51, 12.345 → 12.35.",
    "not-a-tie": "Yarıya çok yakın: 12.344999 → 12.34, 12.345001 → 12.35; 3.125 → 3.1.",
    "unaccounted-shortest": "Fark yuvarlanmaz, en kısa biçim: `0`, `5`, `0.1`, `-0.25`, `0.87655`.",
    "over-100": "O > I ve A > I: yüzde 100'ü aşar, fark negatif.",
    "duplicate-batch": "Aynı parti numarası iki kez: iki ayrı satır, birleştirme yok; boş parti hücresi taşınır.",
    "case-sensitive-names": "`Fire` ve `fire` ayrı sütunlar; `\" \"` adlı kayıp sütunu olduğu gibi eşlenir.",
    "equal-decimal-forms": "`0100`, `050.0`, `00.000`, `2.50`, `02` sayısal değerle; hücreler aynen kalır.",
}
ORNEK_GECERLI = "multiple-losses"
ORNEK_GECERSIZ = "input-zero"
OGRETI = ("Kütle denkliği: teorik girdi = gerçek çıktı + kayıt altındaki kayıplar + açıklanamayan fark. Verim "
          "yüzdesi çıktının, hesaba katılan yüzde çıktı ile kayıpların teorik girdiye oranıdır; ikisi kesin "
          "hesaplanıp bir kez `half_up` yuvarlanır. Fark yuvarlanmaz; pozitifse açıklanamayan kayıp, negatifse fazla "
          "ölçümdür. Kabul sınırı bu becerinin işi değildir.")
KAYNAK = ("Tanımlar: 21 CFR 210.3(b)(17) teorik verim, (b)(18) gerçek verim, (b)(19) teorik verimin yüzdesi; "
          "21 CFR 211.103 verim hesabı (ABD hükümeti metni, kamu malı); kütle denkliği. Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile bölümler, "
          "yarım farkı ve farklar karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: A = O + kayıplar; yüzdeler O/I × 100 ve A/I × 100 kesin, `decimals` basamağından sonraki kalan
yarıyla karşılaştırıldı (tam yarıda yukarı); fark I − A kesin, en kısa biçimde. Satır yazımı: girdi hücreleri →
yield_pct, accounted_pct, unaccounted.

Varsayımlar (sözleşmede açık olanın dışında yok):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmedeki çıktı zarfı).
- 32 basamak sınırı işaretsiz tam kısma uygulanır: -N (32 dokuz) geçerli, -10^32 geçersiz.

## multiple-losses
Sözleşme Örnek 1, decimals 2. P-101: A = 952.5 + 30 + 2.5 = 985; 95.25; 98.50; 15. P-102: A = 802.4; 98.75;
100.30; −2.4. P-103: 0.00; 0.00; 500.

## single-loss
Sözleşme Örnek 2, decimals 3. B1: 2/3 × 100 = 66.666… → 66.667; A = 2 → 66.667; fark 1. B2: 87.5 → 87.500;
A = 0.7125 → 89.0625 → 89.063 (tam yarı); fark 0.0875.

## no-losses
Sözleşme Örnek 3, decimals 0. 7.5/7 × 100 = 107.142857… → 107; A = O → 107; fark −0.5.

## input-positive
decimals 2, kayıp k. I 0.00000001, O 0.00000001, k 0 → 100.00, 100.00, 0. I 0.00000001, O 0 → 0.00, 0.00,
0.00000001. I 1, O 0.00000001 → 0.000001 → 0.00, 0.00; fark 0.99999999. I `0` ve `-0` → INVALID_INPUT.

## nonnegative-values
decimals 2, kayıplar k1, k2. I 10: O −0, k1 −0, k2 0 → 0.00, 0.00, 10. O 0, k1 0.00, k2 0.000 → 0.00, 0.00, 10.
O 0, k1 0, k2 10 → 0.00, 100.00, 0. O −0.00000001 ve kayıp −0.00000001 → INVALID_INPUT.

## decimals-range
decimals 0, kayıp yok: 8, 4.04 → 50.5 → 51 (tam yarı); fark 3.96. 3, 1 → 33.33… → 33; fark 2. 400, 2 → 0.5 → 1;
fark 398. 3, 2 → 66.66… → 67; fark 1.
decimals 8, kayıp k: 3, 1, 1 → 100/3 = 33.33333333|33… → 33.33333333; A 2 → 200/3 = 66.66666666|66… →
66.66666667; fark 1. 7, 1, 0 → 100/7 = 14.28571428|57… → 14.28571429 (iki yüzde); fark 6.
decimals 9, −1, "2" ve satırsızken 9 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. decimals 0, kayıp yok: I 1, O 999999999999999999999999999999.99 → × 100 = N (32 basamak) → N, N;
fark 1 − O = −999999999999999999999999999998.99.
decimals 2, kayıplar k1, k2: I N, O 0, k1 N, k2 N → 0.00; A = 2N → 200.00; fark N − 2N = −N (32 basamak).
Geçersiz: I 1, O 10^30 → 10^32 (33 basamak). I 1, O 999999999999999999999999999999.995 → N.5 → decimals 0 half_up
→ 10^32. I N, O 1, k1 N, k2 N → fark −(N + 1) = −10^32 (yüzdeler ≈ 0 ve ≈ 200, sınır içinde).

## fraction-digits-max
input-positive vektöründe 0.00000001 ve 0.99999999 (8 basamak). Hücre 0.123456789 → INVALID_INPUT.

## no-rows
Sütunlar I, O, L; kayıp L → columns [I, O, L, yield_pct, accounted_pct, unaccounted], rows []. Satırsızken
tabloda `unaccounted` sütunu → INVALID_INPUT.

## half-up-tie
decimals 1, kayıp k. 16, 1, 0 → 6.25 → 6.3; 6.3; fark 15. 32, 1, 0.6 → 3.125 → 3.1 (yarı değil); A 1.6 → 5 →
5.0; fark 30.4. 8, 0.06, 0.0 → 0.75 → 0.8; 0.8; fark 7.94.

## not-a-tie
decimals 2, kayıp yok. I 1: O 0.12344999 → 12.344999 → 12.34, fark 0.87655001. O 0.12345 → 12.345 tam yarı →
12.35, fark 0.87655. O 0.12345001 → 12.345001 → 12.35, fark 0.87654999.

## unaccounted-shortest
decimals 2, kayıp f. 100, 90.50, 9.50 → 90.50; A 100 → 100.00; fark 0. 10.000, 2.500, 2.5 → 25.00; A 5 → 50.00;
fark 5. 0.3, 0.1, 0.1 → 33.33…→ 33.33; A 0.2 → 66.66… → 66.67; fark 0.1. 5, 5.25, 0 → 105.00, 105.00, −0.25.

## duplicate-batch
decimals 2, sütunlar parti, I, O, k. P1 10, 9, 1 iki kez → 90.00, 100.00, 0 iki ayrı satır. Boş parti, 4, 1, 1 →
25.00, 50.00, 2.

## case-sensitive-names
Sütunlar I, O, Fire, fire, `" "`; kayıplar Fire ve `" "`. 100, 80, 5, x, 2.5 → A 87.5 → 80.00, 87.50, 12.5.
`fire` hücresi `x` denetlenmez.

## equal-decimal-forms
decimals 2, kayıp k. 0100, 050.0, 00.000 → 50.00, 50.00, 50. 2.50, 02, 0.5 → 80.00, 100.00, 0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SABIT = ["yield_pct", "accounted_pct", "unaccounted"]
N = "9" * 32


def BY(sutunlar, satirlar, kayiplar, ondalik, girdi="I", cikti="O"):
    return {"table": T(sutunlar, satirlar), "input_column": girdi, "output_column": cikti, "loss_columns": kayiplar,
            "decimals": ondalik}


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": T(sutunlar + SABIT, [s + list(r) for s, r in zip(satirlar, sonuclar)])}


IOK = ["I", "O", "k"]
IO = ["I", "O"]
ORNEK1_S = ["parti", "girdi_kg", "urun_kg", "fire_kg", "numune_kg"]
ORNEK1 = [["P-101", "1000", "952.5", "30", "2.5"], ["P-102", "800", "790", "12.4", "0"],
          ["P-103", "500", "0", "0", "0"]]
ORNEK2 = [["B1", "3", "2", "0"], ["B2", "0.8", "0.7", "0.0125"]]
POZ = [["0.00000001", "0.00000001", "0"], ["0.00000001", "0", "0"], ["1", "0.00000001", "0"]]
NEG = [["10", "-0", "-0", "0"], ["10", "0", "0.00", "0.000"], ["10", "0", "0", "10"]]
D0 = [["8", "4.04"], ["3", "1"], ["400", "2"], ["3", "2"]]
D8 = [["3", "1", "1"], ["7", "1", "0"]]
YARI = [["16", "1", "0"], ["32", "1", "0.6"], ["8", "0.06", "0.0"]]
YAKIN = [["1", "0.12344999"], ["1", "0.12345"], ["1", "0.12345001"]]
KISA = [["100", "90.50", "9.50"], ["10.000", "2.500", "2.5"], ["0.3", "0.1", "0.1"], ["5", "5.25", "0"]]
YINELE = [["P1", "10", "9", "1"], ["P1", "10", "9", "1"], ["", "4", "1", "1"]]
BICIM = [["0100", "050.0", "00.000"], ["2.50", "02", "0.5"]]
IKI = ["I", "O", "k1", "k2"]


def ORNEK1_BOZ(satir, sutun, deger, **ek):
    satirlar = [list(s) for s in ORNEK1]
    satirlar[satir][sutun] = deger
    return {**BY(ORNEK1_S, satirlar, ["fire_kg", "numune_kg"], 2, "girdi_kg", "urun_kg"), **ek}


VEKTORLER = [
    {"id": "multiple-losses", "case": "typical", "covers": ["multiple-losses", "over-100"],
     "oracle": "multiple-losses",
     "input": BY(ORNEK1_S, ORNEK1, ["fire_kg", "numune_kg"], 2, "girdi_kg", "urun_kg"),
     "expected": SONUC(ORNEK1_S, ORNEK1, [("95.25", "98.50", "15"), ("98.75", "100.30", "-2.4"),
                                          ("0.00", "0.00", "500")])},
    {"id": "single-loss", "case": "typical", "covers": ["half-up-tie", "single-loss"], "oracle": "single-loss",
     "input": BY(["parti", "teorik", "gercek", "kayip"], ORNEK2, ["kayip"], 3, "teorik", "gercek"),
     "expected": SONUC(["parti", "teorik", "gercek", "kayip"], ORNEK2,
                       [("66.667", "66.667", "1"), ("87.500", "89.063", "0.0875")])},
    {"id": "no-losses", "case": "typical", "covers": ["decimals-range", "no-losses", "over-100"],
     "oracle": "no-losses", "input": BY(IO, [["7", "7.5"]], [], 0),
     "expected": SONUC(IO, [["7", "7.5"]], [("107", "107", "-0.5")])},
    # sınırlar
    {"id": "input-positive", "case": "boundary", "covers": ["fraction-digits-max", "input-positive"],
     "oracle": "input-positive", "input": BY(IOK, POZ, ["k"], 2),
     "expected": SONUC(IOK, POZ, [("100.00", "100.00", "0"), ("0.00", "0.00", "0.00000001"),
                                  ("0.00", "0.00", "0.99999999")])},
    {"id": "input-zero", "case": "invalid", "covers": ["input-positive"], "oracle": "sozlesme",
     "input": ORNEK1_BOZ(0, 1, "0")},
    {"id": "input-negative-zero", "case": "invalid", "covers": ["input-positive"], "oracle": "sozlesme",
     "input": ORNEK1_BOZ(2, 1, "-0")},
    {"id": "nonnegative-values", "case": "boundary", "covers": ["nonnegative-values"],
     "oracle": "nonnegative-values", "input": BY(IKI, NEG, ["k1", "k2"], 2),
     "expected": SONUC(IKI, NEG, [("0.00", "0.00", "10"), ("0.00", "0.00", "10"), ("0.00", "100.00", "0")])},
    {"id": "output-negative", "case": "invalid", "covers": ["nonnegative-values"], "oracle": "sozlesme",
     "input": ORNEK1_BOZ(2, 2, "-0.00000001")},
    {"id": "loss-negative", "case": "invalid", "covers": ["nonnegative-values"], "oracle": "sozlesme",
     "input": ORNEK1_BOZ(1, 4, "-0.00000001")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": BY(IO, D0, [], 0),
     "expected": SONUC(IO, D0, [("51", "51", "3.96"), ("33", "33", "2"), ("1", "1", "398"), ("67", "67", "1")])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": BY(IOK, D8, ["k"], 8),
     "expected": SONUC(IOK, D8, [("33.33333333", "66.66666667", "1"), ("14.28571429", "14.28571429", "6")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BY(IO, [["7", "7.5"]], [], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BY(IO, [["7", "7.5"]], [], -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BY(IO, [["7", "7.5"]], [], "2")},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": BY(IO, [], [], 9)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BY(IO, [["1", "9" * 30 + ".99"]], [], 0),
     "expected": SONUC(IO, [["1", "9" * 30 + ".99"]], [(N, N, "-" + "9" * 29 + "8.99")])},
    {"id": "integer-digits-max-unaccounted", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": BY(IKI, [[N, "0", N, N]], ["k1", "k2"], 2),
     "expected": SONUC(IKI, [[N, "0", N, N]], [("0.00", "200.00", "-" + N)])},
    {"id": "integer-digits-over-yield", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BY(IO, [["1", "1" + "0" * 30]], [], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": BY(IO, [["1", "9" * 30 + ".995"]], [], 0)},
    {"id": "integer-digits-over-unaccounted", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": BY(IKI, [[N, "1", N, N]], ["k1", "k2"], 2)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": ORNEK1_BOZ(0, 3, "30.123456789")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": BY(["I", "O", "L"], [], ["L"], 2), "expected": SONUC(["I", "O", "L"], [], [])},
    {"id": "no-rows-fixed-name", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": BY(["I", "O", "unaccounted"], [], [], 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "half-up-tie",
     "input": BY(IOK, YARI, ["k"], 1),
     "expected": SONUC(IOK, YARI, [("6.3", "6.3", "15"), ("3.1", "5.0", "30.4"), ("0.8", "0.8", "7.94")])},
    {"id": "not-a-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "not-a-tie",
     "input": BY(IO, YAKIN, [], 2),
     "expected": SONUC(IO, YAKIN, [("12.34", "12.34", "0.87655001"), ("12.35", "12.35", "0.87655"),
                                   ("12.35", "12.35", "0.87654999")])},
    {"id": "unaccounted-shortest", "case": "edge", "covers": ["over-100", "unaccounted-shortest"],
     "oracle": "unaccounted-shortest", "input": BY(["I", "O", "f"], KISA, ["f"], 2),
     "expected": SONUC(["I", "O", "f"], KISA, [("90.50", "100.00", "0"), ("25.00", "50.00", "5"),
                                               ("33.33", "66.67", "0.1"), ("105.00", "105.00", "-0.25")])},
    {"id": "duplicate-batch", "case": "edge", "covers": ["duplicate-batch"], "oracle": "duplicate-batch",
     "input": BY(["parti", "I", "O", "k"], YINELE, ["k"], 2),
     "expected": SONUC(["parti", "I", "O", "k"], YINELE, [("90.00", "100.00", "0"), ("90.00", "100.00", "0"),
                                                          ("25.00", "50.00", "2")])},
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names"],
     "oracle": "case-sensitive-names",
     "input": BY(["I", "O", "Fire", "fire", " "], [["100", "80", "5", "x", "2.5"]], ["Fire", " "], 2),
     "expected": SONUC(["I", "O", "Fire", "fire", " "], [["100", "80", "5", "x", "2.5"]],
                       [("80.00", "87.50", "12.5")])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": BY(IOK, BICIM, ["k"], 2),
     "expected": SONUC(IOK, BICIM, [("50.00", "50.00", "50"), ("80.00", "100.00", "0")])},
    # geçersiz
    {"id": "fixed-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": BY(["I", "O", "yield_pct"], [["10", "9", "x"]], [], 2)},
    {"id": "loss-empty-cell", "case": "invalid", "oracle": "sozlesme", "input": ORNEK1_BOZ(1, 3, "")},
    {"id": "loss-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": BY(ORNEK1_S, ORNEK1, ["fire_kg", "fire_kg"], 2, "girdi_kg", "urun_kg")},
    {"id": "loss-equals-output", "case": "invalid", "oracle": "sozlesme",
     "input": BY(IOK, [["10", "9", "1"]], ["O"], 2)},
    {"id": "input-equals-output", "case": "invalid", "oracle": "sozlesme",
     "input": BY(IOK, [["10", "9", "1"]], ["k"], 2, "I", "I")},
    {"id": "unknown-loss-column", "case": "invalid", "oracle": "sozlesme",
     "input": BY(["I", "O", "fire"], [["10", "9", "1"]], ["Fire"], 2)},
    {"id": "loss-columns-string", "case": "invalid", "oracle": "sozlesme",
     "input": BY(IOK, [["10", "9", "1"]], "k", 2)},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": ORNEK1_BOZ(0, 2, "9.5e2")},
    {"id": "missing-loss-columns", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in BY(IOK, [["10", "9", "1"]], ["k"], 2).items() if k != "loss_columns"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**BY(IOK, [["10", "9", "1"]], ["k"], 2), "limits": ["98", "102"]}},
]
