from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "container-load-count"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count pallets that fit on a container floor per row from inner container and pallet base sizes, using "
            "the best of lengthwise, crosswise and lengthwise-then-crosswise row layouts, times an optional stack "
            "factor.")
GOVDE = (
    "Her satırda konteyner iç taban ölçüleri ve palet taban ölçülerinden, boyuna, enine ve "
    "boyuna-sonra-enine karışık sıra adaylarının en büyüğüyle tabana sığan palet sayısını bulur, isteğe bağlı "
    "istif katıyla çarpar ve sonucu beş yeni sütun olarak en sona ekler. Konteyner tiplerinin iç ölçüleri "
    "gömülmez; her ölçü girdidir.\n\n"
    "Girdi: `table`, `container_length_column`, `container_width_column`, `pallet_length_column`, "
    "`pallet_width_column` (zorunlu) ve isteğe bağlı `stack_column`; her alan JSON dizgisidir (`null` geçersiz), "
    "verilen adlar birbirinden farklıdır, başka alan yoktur.\n\n"
    "- Bir satır = bir konteyner ve bir palet tipi; birim mm. Yinelenen satırlar ayrı ayrı hesaplanır.\n"
    "- C_L, C_W, p_L, p_W > 0; p_L ≥ p_W şartı yoktur, değerler verildiği gibi kullanılır.\n"
    "- İstif katı S: `stack_column` verilmişse tam sayı değerli ondalık (`2.0` = 2) ve S ≥ 1; verilmemişse 1. "
    "Yükseklik, ağırlık ve kapı denetlenmez.\n"
    "- a = ⌊C_W/p_W⌋ (boyuna sıradaki palet), b = ⌊C_W/p_L⌋ (enine sıradaki palet), K = ⌊C_L/p_L⌋; K > 1000 olan "
    "tek satır bütün girdiyi geçersiz yapar (K = 1000 geçerli).\n"
    "- k = 0…K için M(k) = k·a + ⌊(C_L − k·p_L)/p_W⌋·b. `floor_count` = en büyük M(k); eşitlikte en büyük k. "
    "`lengthwise_count` = k·a, `crosswise_count` = `floor_count` − `lengthwise_count`.\n"
    "- `layout`: `floor_count` 0 ise `none`; yoksa enine 0 ise `lengthwise`, boyuna 0 ise `crosswise`, ikisi de "
    "> 0 ise `mixed`. `pallet_count` = `floor_count`·S.\n"
    "- Optimum değildir: genişlik boyunca bölünmüş desenler ve sıra içinde yön karışması hesaba katılmaz.\n"
    "- Hesap kesindir; ⌊⌋ dışında yuvarlama yok. Dört sayısal sütun ondalıksız, işaretsiz, baştaki sıfırsız tam sayı "
    "metnidir; yazılan bir sayı 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri aynen, satır sırası aynen; sonuna `layout`, `lengthwise_count`, "
    "`crosswise_count`, `floor_count`, `pallet_count`. Bu adlardan biri tabloda varsa girdi geçersizdir. Satırsız "
    "tablo: yalnız beş ad eklenir.\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşleşir; adı geçen sütunlar tabloda vardır; her satır "
    "başlık genişliğindedir; adı geçen hücreler `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` desenine uyar (`-0` sıfırdır). "
    "Adı geçmeyen hücreler denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
ALANLAR = ["container_length_column", "container_width_column", "pallet_length_column", "pallet_width_column"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table"] + ALANLAR,
    "description": "Konteyner ve palet tablosu, konteyner iç uzunluk/genişlik ve palet uzunluk/genişlik sütun "
                   "adları, isteğe bağlı istif katı sütun adı.",
    "properties": {"table": TABLO, **{a: SUTUN_ADI for a in ALANLAR}, "stack_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-stack", "without-stack"]
SINIRLAR = ["integer-digits-max", "no-rows", "positive-dimensions", "reserved-names", "scan-limit", "stack-min"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-floor", "exact-names", "k-zero", "layout-none",
         "pallet-axes-as-given", "tie-largest-k", "unreferenced-cells", "zero-crosswise-capacity",
         "zero-lengthwise-capacity"]
KAPSAM = {
    "with-stack": "Sözleşme Örnek 1 ve iki ek satır: boyuna (20), karışık (8 + 1, S 2) yerleşimler.",
    "without-stack": "Sözleşme Örnek 2: `stack_column` yok, S = 1; enine, eşitlikte boyuna, `none`.",
    "scan-limit": "K = 1000 (C_L 1000 ve 1000.99999999, palet 1) geçerli; K = 1001 tek satırda bile INVALID_INPUT.",
    "stack-min": "S `1`, `1.0`, `2.00000000` geçerli; `0`, `0.99999999`, `1.5` ve boş hücre INVALID_INPUT.",
    "positive-dimensions": "C_W ve p_W `0.00000001` geçerli; C_L `0`, p_W `0`, p_L `-0` INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı `pallet_count` (S 32 dokuz) geçerli; 2 · 5·10^31 = 10^32 INVALID_INPUT; "
                          "33 tam basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız beş ad eklenir; satırsızken ayrılmış ad INVALID_INPUT.",
    "reserved-names": "Tabloda `layout` ya da `floor_count` INVALID_INPUT; `Layout` ayrı addır ve aynen taşınır.",
    "tie-largest-k": "M(0) = M(2) = 10 > M(1), M(3): k = 2 seçilir (karışık 6 + 4); bütün k eşit: en büyük k.",
    "layout-none": "Palet tabana sığmaz ya da genişlik sıfıra yakın: `none`, sayılar 0, S 3 ile de 0.",
    "k-zero": "C_L < p_L: K = 0, yalnız enine aday (2 palet, S 3 → 6).",
    "zero-lengthwise-capacity": "a = 0: M(0) = M(1) = 20, k = 1 seçilir ama boyuna sayı 0 → `crosswise`.",
    "zero-crosswise-capacity": "b = 0: M(k) = k, en büyük k = K → `lengthwise`.",
    "pallet-axes-as-given": "800×1200 palet 12032×2352'de: K = 15 aday, yalnız M(0) = 20 → `crosswise`; "
                            "1200×800 aynı tabanda `lengthwise` 20.",
    "exact-floor": "0.3/0.1, 0.7/0.1, 0.6/0.2 bölümleri kesin tam sayıdır.",
    "decimal-forms": "`012032`, `2352.0`, `1200.00000000`, `0800`, `01` sayısal değeriyle; hücreler aynen.",
    "exact-names": "` cl` ve `cl` ayrı; yalnız boşluktan oluşan ad istif sütunu olarak geçerli.",
    "duplicate-rows": "Aynı değerli iki satır ayrı ayrı hesaplanır.",
    "unreferenced-cells": "Adı geçmeyen `id` sütununda boş ve `a,b` hücreleri aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "stack-zero"
OGRETI = ("Konteyner boyunca sıralar dizilir: boyuna sırada paletin uzunluğu konteyner uzunluğu boyuncadır ve "
          "genişliğe ⌊C_W/p_W⌋ palet sığar; enine sırada palet döndürülmüştür ve ⌊C_W/p_L⌋ palet sığar. Bir uçtan "
          "k boyuna sıra, kalan uzunlukta enine sıralar konur; bütün k denenir, en büyük toplam, eşitlikte en "
          "çok boyuna sıralı aday seçilir. İstif katı yalnız çarpandır.")
KAYNAK = ("Dikdörtgen taban üzerine eş dikdörtgenlerin sıra sıra yerleşiminin geometrik tanımı (sözleşmedeki "
          "M(k) formülü); konteyner iç ölçüleri gömülmedi, dış tablo kullanılmadı. Beklenen sonuçlar beceri "
          "koşusundan önce elle, her k için M(k) yazılarak bulundu; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla taban bölümleri karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satır C_L, C_W, p_L, p_W (ve varsa S) olarak yazıldı. a = ⌊C_W/p_W⌋, b = ⌊C_W/p_L⌋,
K = ⌊C_L/p_L⌋, M(k) = k·a + ⌊(C_L − k·p_L)/p_W⌋·b; en büyük M, eşitlikte en büyük k. Eklenen hücreler:
layout, lengthwise_count, crosswise_count, floor_count, pallet_count.

Sözleşme maddelerinden çıkarılan okumalar (vektörlerde kullanıldı; yeni kural değildir):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `Layout` gibi büyük/küçük harfi farklı bir ad ayrılmış ad sayılmaz (birebir eşleşme kuralı).
- `stack_column` verildiğinde boş istif hücresi desene uymadığından INVALID_INPUT'tur.

## contract-example-1
Sözleşme Örnek 1. R1 12032, 2352, 1200, 800, S 1: a = 2, b = 1, K = 10; M = 15, 15, 16, 16, 17, 17, 18, 18, 19, 19,
20 → k = 10: lengthwise 20, 0, 20, 20. R2 5898, 2352, 1200, 1000, S 2: a = 2, b = 1, K = 4; M = 5, 6, 7, 8, 9 → k = 4:
mixed 8, 1, 9, 18.

## contract-example-2
Sözleşme Örnek 2 (S = 1). R3 2400, 1200, 1200, 800: a = 1, b = 1, K = 2; M = 3, 2, 2 → k = 0: crosswise 0, 3, 3, 3.
R4 2400, 2400, 1200, 1200: a = 2, b = 2, K = 2; M = 4, 4, 4 → k = 2: lengthwise 4, 0, 4, 4. R5 1000, 1000, 1200, 800:
a = 1, b = 0, K = 0; M(0) = 1·0 = 0 → none 0, 0, 0, 0.

## with-stack
R6 5898, 2352, 1200, 800, S 2: a = 2, b = 1, K = 4; M(k) = 2k + ⌊(5898 − 1200k)/800⌋: 0 + 7 = 7, 2 + 5 = 7,
4 + 4 = 8, 6 + 2 = 8, 8 + 1 = 9 → k = 4: mixed 8, 1, 9, 18.
R7 12032, 2352, 1200, 1000, S 1: a = 2, b = 1, K = 10; M(k) = 2k + ⌊(12032 − 1200k)/1000⌋: 12, 12, 13, 14, 15, 16,
16, 17, 18, 19, 20 → k = 10: lengthwise 20, 0, 20, 20.

## scan-limit
Palet 1×1, C_W 1: a = b = 1. C_L 1000: K = 1000; M(k) = k + (1000 − k) = 1000 her k için → k = 1000: lengthwise
1000, 0, 1000, 1000. C_L 1000.99999999: K = 1000; M(k) = k + ⌊1000.99999999 − k⌋ = 1000 → aynı.
C_L 1001, p_L 1 → K = 1001 → INVALID_INPUT (ilk satır geçerli olsa da).

## stack-min
R3 tabanı (2400, 1200, 1200, 800) → crosswise 0, 3, 3. S 1 → 3; S 1.0 → 3; S 2.00000000 → 6.
DF satırı 012032, 2352.0, 1200.00000000, 0800, S 01 → R1 ile aynı: lengthwise 20, 0, 20, 20.
S 0, 0.99999999, 1.5, boş → INVALID_INPUT.

## positive-dimensions
P1 12032, 0.00000001, 1200, 800: a = b = 0, K = 10; bütün M = 0 → none 0, 0, 0, 0.
P2 1000, 1, 1000, 0.00000001: a = ⌊1/0.00000001⌋ = 100000000, b = ⌊1/1000⌋ = 0, K = 1; M(0) = 0, M(1) = 100000000 →
lengthwise 100000000, 0, 100000000, 100000000.
C_L 0, p_W 0, p_L -0 → INVALID_INPUT.

## integer-digits-max
1200, 800, 1200, 800, S = 32 dokuz: a = 1, b = 0, K = 1; M(0) = 0, M(1) = 1 → lengthwise 1, 0, 1, 32 dokuz.
2400, 800, 1200, 800, S = 5·10^31: K = 2, M = 0, 1, 2 → 2·5·10^31 = 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
Satırsız, `stack_column` verilmiş → altı sütun + beş ad, rows [].

## tie-largest-k
T1 4000, 2400, 1200, 800: a = 3, b = 2, K = 3; M(0) = 5·2 = 10, M(1) = 3 + 3·2 = 9, M(2) = 6 + 2·2 = 10,
M(3) = 9 + 0 = 9 → k = 2: mixed 6, 4, 10, 10.
T2 2600, 1000, 1000, 500: a = 2, b = 1, K = 2; M = 5, 2 + 3 = 5, 4 + 1 = 5 → k = 2: mixed 4, 1, 5, 5.

## zero-lengthwise-capacity
2500, 1000, 100, 1200: a = ⌊1000/1200⌋ = 0, b = ⌊1000/100⌋ = 10, K = 25. M(0) = ⌊2500/1200⌋·10 = 20, M(1) =
⌊2400/1200⌋·10 = 20, k ≥ 2 için ⌊(2500 − 100k)/1200⌋ ≤ 1 → ≤ 10. k = 1 seçilir: boyuna 1·0 = 0, enine 20 →
crosswise 0, 20, 20, 20.

## zero-crosswise-capacity
3000, 1000, 1200, 800: a = 1, b = 0, K = 2; M(k) = k → k = 2: lengthwise 2, 0, 2, 2.

## pallet-axes-as-given
12032, 2352, 800, 1200: a = ⌊2352/1200⌋ = 1, b = ⌊2352/800⌋ = 2, K = ⌊12032/800⌋ = 15.
M(k) = k + 2·⌊(12032 − 800k)/1200⌋, k = 0…15: 20, 19, 18, 19, 18, 17, 18, 17, 16, 17, 16, 15, 16, 15, 14, 15 →
yalnız k = 0: crosswise 0, 20, 20, 20. Aynı satır 1200×800 ile R1: lengthwise 20, 0, 20, 20.

## exact-floor
E1 0.3, 0.3, 0.1, 0.1: a = 3, b = 3, K = 3; M(k) = 3k + 3·(3 − k) = 9 → k = 3: lengthwise 9, 0, 9, 9.
E2 0.6, 0.7, 0.2, 0.1: a = 7, b = ⌊0.7/0.2⌋ = 3, K = 3; M(k) = 7k + 3·(6 − 2k) = 18 + k → k = 3: lengthwise 21,
0, 21, 21.

## k-zero
K0 1000, 2400, 1200, 800, S 3: a = 3, b = 2, K = 0; M(0) = ⌊1000/800⌋·2 = 2 → crosswise 0, 2, 2, 6.
N0 1000, 1000, 1200, 800, S 3: a = 1, b = 0, K = 0; M(0) = 0 → none 0, 0, 0, 0.

## exact-names
Sütunlar cl, " cl", cw, pl, pw, "  ", Layout; konteyner uzunluğu " cl", istif "  ". cl hücresi `abc` ve Layout
hücresi `x` denetlenmez. 5898, 2352, 1200, 1000, S 2 → R2: mixed 8, 1, 9, 18.

## duplicate-rows
R1 iki kez (S yok), id hücreleri "" ve "a,b" → her biri lengthwise 20, 0, 20, 20.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
YENI = ["layout", "lengthwise_count", "crosswise_count", "floor_count", "pallet_count"]
S5 = ["id", "cl", "cw", "pl", "pw"]
S6 = S5 + ["st"]
ESLEME = dict(zip(ALANLAR, ["cl", "cw", "pl", "pw"]))


def CL(sutunlar, satirlar, istif="st", **degisen):
    girdi = {"table": T(sutunlar, satirlar), **ESLEME, **degisen}
    if istif is not None:
        girdi["stack_column"] = istif
    return girdi


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + YENI, satirlar)}


EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
N32 = "9" * 32
ORN1 = [["R1", "12032", "2352", "1200", "800", "1"], ["R2", "5898", "2352", "1200", "1000", "2"]]
ORN2 = [["R3", "2400", "1200", "1200", "800"], ["R4", "2400", "2400", "1200", "1200"],
        ["R5", "1000", "1000", "1200", "800"]]
EKSTRA = [["R6", "5898", "2352", "1200", "800", "2"], ["R7", "12032", "2352", "1200", "1000", "1"]]
TARAMA = [["L1", "1000", "1", "1", "1"], ["L2", "1000.99999999", "1", "1", "1"]]
ISTIF = [["S1", "2400", "1200", "1200", "800", "1"], ["S2", "2400", "1200", "1200", "800", "1.0"],
         ["S3", "2400", "1200", "1200", "800", "2.00000000"],
         ["DF", "012032", "2352.0", "1200.00000000", "0800", "01"]]
POZ = [["P1", "12032", "0.00000001", "1200", "800"], ["P2", "1000", "1", "1000", "0.00000001"]]
BUYUK = [["B1", "1200", "800", "1200", "800", N32]]
ESIT = [["T1", "4000", "2400", "1200", "800"], ["T2", "2600", "1000", "1000", "500"]]
AYOK = [["Z1", "2500", "1000", "100", "1200"]]
BYOK = [["Z2", "3000", "1000", "1200", "800"]]
EKSEN = [["X1", "12032", "2352", "800", "1200"], ["X2", "12032", "2352", "1200", "800"]]
KESIN = [["E1", "0.3", "0.3", "0.1", "0.1"], ["E2", "0.6", "0.7", "0.2", "0.1"]]
KSIFIR = [["K0", "1000", "2400", "1200", "800", "3"], ["N0", "1000", "1000", "1200", "800", "3"]]
ADLAR = ["cl", " cl", "cw", "pl", "pw", "  ", "Layout"]
TEKRAR = [["", "12032", "2352", "1200", "800"], ["a,b", "12032", "2352", "1200", "800"]]
R1 = ["R1", "12032", "2352", "1200", "800", "1"]
NONE = ["none", "0", "0", "0", "0"]
L20 = ["lengthwise", "20", "0", "20", "20"]


def BOZ(satir, indeks, deger):
    s = list(satir)
    s[indeks] = deger
    return s


VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["with-stack"], "oracle": "contract-example-1",
     "input": CL(S6, ORN1),
     "expected": SONUC(S6, EK(ORN1, [L20, ["mixed", "8", "1", "9", "18"]]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["k-zero", "layout-none", "tie-largest-k", "without-stack"], "oracle": "contract-example-2",
     "input": CL(S5, ORN2, istif=None),
     "expected": SONUC(S5, EK(ORN2, [["crosswise", "0", "3", "3", "3"], ["lengthwise", "4", "0", "4", "4"], NONE]))},
    {"id": "with-stack-more", "case": "typical", "covers": ["with-stack"], "oracle": "with-stack",
     "input": CL(S6, EKSTRA),
     "expected": SONUC(S6, EK(EKSTRA, [["mixed", "8", "1", "9", "18"], L20]))},
    # sınırlar
    {"id": "scan-limit-max", "case": "boundary", "covers": ["scan-limit"], "oracle": "scan-limit",
     "input": CL(S5, TARAMA, istif=None),
     "expected": SONUC(S5, EK(TARAMA, [["lengthwise", "1000", "0", "1000", "1000"]] * 2))},
    {"id": "scan-limit-over", "case": "invalid", "covers": ["scan-limit"], "oracle": "sozlesme",
     "input": CL(S6, [R1, ["R", "1001", "2352", "1", "800", "1"]])},
    {"id": "stack-min", "case": "boundary", "covers": ["decimal-forms", "stack-min"], "oracle": "stack-min",
     "input": CL(S6, ISTIF),
     "expected": SONUC(S6, EK(ISTIF, [["crosswise", "0", "3", "3", "3"], ["crosswise", "0", "3", "3", "3"],
                                      ["crosswise", "0", "3", "3", "6"], L20]))},
    {"id": "stack-zero", "case": "invalid", "covers": ["stack-min"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 5, "0")])},
    {"id": "stack-below-one", "case": "invalid", "covers": ["stack-min"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 5, "0.99999999")])},
    {"id": "stack-fraction", "case": "invalid", "covers": ["stack-min"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 5, "1.5")])},
    {"id": "stack-empty-cell", "case": "invalid", "covers": ["stack-min"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 5, "")])},
    {"id": "positive-dimensions-tiny", "case": "boundary", "covers": ["layout-none", "positive-dimensions"],
     "oracle": "positive-dimensions", "input": CL(S5, POZ, istif=None),
     "expected": SONUC(S5, EK(POZ, [NONE, ["lengthwise", "100000000", "0", "100000000", "100000000"]]))},
    {"id": "container-length-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 1, "0")])},
    {"id": "pallet-width-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 4, "0")])},
    {"id": "pallet-length-negative-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 3, "-0")])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": CL(S6, BUYUK),
     "expected": SONUC(S6, EK(BUYUK, [["lengthwise", "1", "0", "1", N32]]))},
    {"id": "pallet-count-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CL(S6, [["B2", "2400", "800", "1200", "800", "5" + "0" * 31]])},
    {"id": "cell-integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 2, "1" + "0" * 32)])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CL(S6, []), "expected": SONUC(S6, [])},
    {"id": "no-rows-reserved-name", "case": "invalid", "covers": ["no-rows", "reserved-names"], "oracle": "sozlesme",
     "input": CL(S6 + ["floor_count"], [])},
    {"id": "reserved-layout", "case": "invalid", "covers": ["reserved-names"], "oracle": "sozlesme",
     "input": CL(S6 + ["layout"], [R1 + ["x"]])},
    # uçlar
    {"id": "tie-largest-k", "case": "edge", "covers": ["tie-largest-k"], "oracle": "tie-largest-k",
     "input": CL(S5, ESIT, istif=None),
     "expected": SONUC(S5, EK(ESIT, [["mixed", "6", "4", "10", "10"], ["mixed", "4", "1", "5", "5"]]))},
    {"id": "zero-lengthwise-capacity", "case": "edge", "covers": ["tie-largest-k", "zero-lengthwise-capacity"],
     "oracle": "zero-lengthwise-capacity", "input": CL(S5, AYOK, istif=None),
     "expected": SONUC(S5, EK(AYOK, [["crosswise", "0", "20", "20", "20"]]))},
    {"id": "zero-crosswise-capacity", "case": "edge", "covers": ["zero-crosswise-capacity"],
     "oracle": "zero-crosswise-capacity", "input": CL(S5, BYOK, istif=None),
     "expected": SONUC(S5, EK(BYOK, [["lengthwise", "2", "0", "2", "2"]]))},
    {"id": "pallet-axes-as-given", "case": "edge", "covers": ["pallet-axes-as-given"],
     "oracle": "pallet-axes-as-given", "input": CL(S5, EKSEN, istif=None),
     "expected": SONUC(S5, EK(EKSEN, [["crosswise", "0", "20", "20", "20"], L20]))},
    {"id": "exact-floor", "case": "edge", "covers": ["exact-floor"], "oracle": "exact-floor",
     "input": CL(S5, KESIN, istif=None),
     "expected": SONUC(S5, EK(KESIN, [["lengthwise", "9", "0", "9", "9"], ["lengthwise", "21", "0", "21", "21"]]))},
    {"id": "k-zero-and-none-stacked", "case": "edge", "covers": ["k-zero", "layout-none"], "oracle": "k-zero",
     "input": CL(S6, KSIFIR),
     "expected": SONUC(S6, EK(KSIFIR, [["crosswise", "0", "2", "2", "6"], NONE]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "reserved-names", "unreferenced-cells"],
     "oracle": "exact-names",
     "input": CL(ADLAR, [["abc", "5898", "2352", "1200", "1000", "2", "x"]], istif="  ",
                 container_length_column=" cl"),
     "expected": SONUC(ADLAR, [["abc", "5898", "2352", "1200", "1000", "2", "x", "mixed", "8", "1", "9", "18"]])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows", "unreferenced-cells"],
     "oracle": "duplicate-rows", "input": CL(S5, TEKRAR, istif=None),
     "expected": SONUC(S5, EK(TEKRAR, [L20, L20]))},
    # şema ve alanlar
    {"id": "stack-null", "case": "invalid", "oracle": "sozlesme", "input": CL(S6, [R1], istif=None) | {
        "stack_column": None}},
    {"id": "stack-same-as-pallet-width", "case": "invalid", "oracle": "sozlesme",
     "input": CL(S6, [R1], istif="pw")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in CL(S6, [R1]).items() if k != "pallet_width_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**CL(S6, [R1]), "door_width": "2340"}},
    {"id": "field-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": CL(S6, [R1], container_width_column=["cw"])},
    {"id": "unknown-stack-column", "case": "invalid", "oracle": "sozlesme", "input": CL(S6, [R1], istif="kat")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": CL(S6, [R1, R1[:5]])},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 1, " 12032")])},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": CL(S6, [BOZ(R1, 4, "8e2")])},
    {"id": "cell-fraction-digits-over", "case": "invalid", "oracle": "sozlesme",
     "input": CL(S6, [BOZ(R1, 4, "800.123456789")])},
]
