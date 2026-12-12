from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "single-machine-schedule"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Schedule jobs on one machine in table row order without idle time or preemption and append exact "
            "start, completion, lateness and tardiness columns. Use it after an EDD or SPT sort step.")
GOVDE = (
    "Tek makinede tablodaki satır sırasıyla, beklemesiz ve kesintisiz işlenen işlerin başlangıç, bitiş, gecikme "
    "(lateness) ve geç kalma (tardiness) sürelerini hesaplar.\n\n"
    "Girdi: `table`, `processing_column`, `due_column` ve isteğe bağlı `start` (ondalık metin, yoksa `0`); başka "
    "alan yoktur; iki sütun adı farklıdır.\n\n"
    "- İşlem sırası tablodaki satır sırasıdır; beceri sıralama yapmaz (EDD/SPT sıralaması önceki adımın işidir). "
    "Zaman, girdideki birimde sayıdır; tarih değildir.\n"
    "- İşlem süresi ≥ 0, teslim zamanı ≥ 0, `start` ≥ 0. `start` satır olmasa da doğrulanır.\n"
    "- S1 = `start`, Si = C(i−1); bitiş Ci = Si + pi. Gecikme Li = Ci − di (negatifse iş erken biter). Geç kalma "
    "Ti = max(0, Li). Örnek: `start` 0, (p, d) = (3, 5), (4, 6) → S 0, 3; C 3, 7; L −2, 1; T 0, 1.\n"
    "- Çıkış: girdi sütunları ve satır sırası aynen; sona sabit adlı `start_time`, `completion_time`, `lateness`, "
    "`tardiness` eklenir. Değerler kesindir, en kısa biçimde yazılır (`7.50` → `7.5`, `4.0` → `4`); negatif sıfır "
    "yazılmaz. Bir sonuç 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: yalnız dört sütun adı "
    "eklenir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; dört sabit çıkış adı tabloda "
    "yoktur. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "processing_column", "due_column"],
    "description": "İş tablosu, işlem süresi ve teslim zamanı sütunlarının adları, isteğe bağlı başlangıç zamanı.",
    "properties": {
        "table": TABLO, "processing_column": SUTUN_ADI, "due_column": SUTUN_ADI,
        "start": {"type": "string", "pattern": ONDALIK},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["default-start", "explicit-start"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "lateness-zero", "no-rows", "non-negative-inputs",
            "start-validated-without-rows", "zero-processing"]
UCLAR = ["negative-zero", "no-reordering", "shortest-form"]
KAPSAM = {
    "default-start": "`start` yok, 0 sayılır: sözleşme örneği (3, 5), (4, 6) ve dört işlik dizi.",
    "explicit-start": "`start` 8 ve 7.5: ilk iş verilen anda başlar; teslim zamanları aynı mutlak eksende.",
    "zero-processing": "İşlem süresi 0: bitiş başlangıca eşit, sonraki iş aynı anda başlar.",
    "non-negative-inputs": "`start` `0.00000001` ve teslim 0 geçerli; eksi işlem süresi, teslim ya da `start` "
                           "INVALID_INPUT.",
    "lateness-zero": "C = d iken L ve T `0`; C, d'yi `0.00000001` aşınca T `0.00000001`; altında kalınca L "
                     "`-0.00000001`, T `0`.",
    "start-validated-without-rows": "Satırsız tabloda `start` `-1` ya da `abc` INVALID_INPUT; `3` geçerli.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir; bilinmeyen sütun ve var olan çıkış adı yine INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı C, L, T ve −N gecikme geçerli; bitiş 10^32 olursa INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı işlem süresi geçerli; 9 kesir basamaklı hücre ya da `start` "
                           "INVALID_INPUT.",
    "no-reordering": "Teslim zamanları sırasız verilir; satırlar ve hesap girdideki sırayla kalır.",
    "shortest-form": "`0.50`, `2.50`, `4.0`, `04.00` girdilerinden `0.5`, `3`, `-1`, `4.5` gibi en kısa yazım.",
    "negative-zero": "`start`, işlem süresi ve teslim `-0` sıfırdır; sonuçlarda `-0` yazılmaz.",
}
ORNEK_GECERLI = "contract-example"
ORNEK_GECERSIZ = "processing-negative"
OGRETI = ("Makine boş kalmaz ve iş bölünmez: ilk iş `start` anında, her sonraki iş bir öncekinin bittiği anda "
          "başlar. Bitiş başlangıç artı işlem süresidir; gecikme bitiş eksi teslim zamanıdır ve eksi olabilir; geç "
          "kalma gecikmenin sıfırla alttan kırpılmış hâlidir. Sıra tablodaki sıradır; sıralama kuralı önceki adımda "
          "uygulanır.")
KAYNAK = ("Tek makine çizelgeleme tanımları: Ci, Li = Ci − di, Ti = max(0, Li) (ör. M. Pinedo, Scheduling: "
          "Theory, Algorithms, and Systems, bölüm 2 ve 3). Beklenen satırlar beceri koşusundan önce elle, iş iş "
          "toplanarak bulundu; yalnız aritmetik denetimi için birkaç toplam `decimal` ile ayrıca karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: S1 = start (yoksa 0), Si = C(i−1), Ci = Si + pi, Li = Ci − di, Ti = max(0, Li). Her satırda
(S, C, L, T) yazıldı. Sütunlar her vektörde is, p, d; sonra start_time, completion_time, lateness, tardiness.

Biçim (fabrika ortak kuralı): sonuç `{"table": {...}}`; girdi hücreleri aynen kalır.

Sözleşmenin sessiz kaldığı noktalar (bu noktaları sınayan vektör yazılmadı):
- Adı geçmeyen sütunlardaki hücreler için kural yok; vektörlerde iş sütununda yalnız sıradan etiketler var.

## contract-example
start yok → 0. (3, 5): S 0, C 3, L −2, T 0. (4, 6): S 3, C 7, L 1, T 1. Sözleşmedeki örneğin aynısı.

## row-order
start yok. Sıra J1 (4, 10), J2 (2, 3), J3 (5, 20), J4 (3, 9) (EDD değil; sıralanmaz).
J1: S 0, C 4, L −6, T 0. J2: S 4, C 6, L 3, T 3. J3: S 6, C 11, L −9, T 0. J4: S 11, C 14, L 5, T 5.

## explicit-start
start 8: (3, 5): S 8, C 11, L 6, T 6. (4, 6): S 11, C 15, L 9, T 9.
start 7.5: (1.25, 10): S 7.5, C 8.75, L −1.25, T 0. (2.75, 11.5): S 8.75, C 11.5, L 0, T 0.

## zero-processing
start 0. (0, 0): S 0, C 0, L 0, T 0. (2, 1): S 0, C 2, L 1, T 1. (0, 2): S 2, C 2, L 0, T 0.

## non-negative-inputs
start 0.00000001. (1, 1): S 0.00000001, C 1.00000001, L 0.00000001, T 0.00000001. (0, 0): S 1.00000001,
C 1.00000001, L 1.00000001, T 1.00000001.
Geçersiz: işlem süresi `-1`; teslim `-0.00000001`; start `-1` → INVALID_INPUT.

## lateness-zero
start 0. (5, 5): C 5 = d → L 0, T 0. (1, 5.99999999): S 5, C 6, L 0.00000001, T 0.00000001.
(1, 7.00000001): S 6, C 7, L −0.00000001, T 0.

## no-rows
Satırsız, start yok → columns [is, p, d, start_time, completion_time, lateness, tardiness], rows [].
Satırsız, start `3` → aynı. Satırsızken bilinmeyen teslim sütunu `due` → INVALID_INPUT; tabloda `lateness` adlı
sütun → INVALID_INPUT.

## start-validated-without-rows
Satırsız tabloda start `-1` (< 0) ve `abc` (desen dışı) → INVALID_INPUT. Geçerli taraf: no-rows, start `3`.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). start 0. (0, N): S 0, C 0, L −N, T 0. (N, 0): S 0, C N, L N,
T N.
Geçersiz: (N, 0), (1, 0) → C2 = N + 1 = 10^32 (33 basamak). start N, (1, 0) → C = 10^32.

## fraction-digits-max
start 0. (0.00000001, 0.00000002): S 0, C 0.00000001, L −0.00000001, T 0.
İşlem süresi `0.000000001` ve start `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## shortest-form
start `0.50`. (`2.50`, `4.0`): S 0.5, C 3, L −1, T 0. (`1.50`, `04.00`): S 3, C 4.5, L 0.5, T 0.5.

## negative-zero
start `-0` (= 0). (`-0`, `-0`): S 0, C 0, L 0, T 0. (`2`, `-0`): S 0, C 2, L 2, T 2.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
IPD = ["is", "p", "d"]
CIKIS = ["start_time", "completion_time", "lateness", "tardiness"]
N = "9" * 32


def SM(satirlar, start=None, sutunlar=IPD, p="p", d="d"):
    istek = {"table": T(sutunlar, satirlar), "processing_column": p, "due_column": d}
    if start is not None:
        istek["start"] = start
    return istek


def ISLER(pd):
    return [[f"J{i + 1}", p, d] for i, (p, d) in enumerate(pd)]


def GEC(vid, case, covers, pd, sonuclar, start=None, oracle=None):
    satirlar = ISLER(pd)
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle or covers[0], "input": SM(satirlar, start),
            "expected": {"table": T(IPD + CIKIS, [s + list(r) for s, r in zip(satirlar, sonuclar)])}}


def RED(vid, girdi, covers=()):
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


BOS = {"table": T(IPD + CIKIS, [])}
VEKTORLER = [
    GEC("contract-example", "typical", ["default-start"], [("3", "5"), ("4", "6")],
        [("0", "3", "-2", "0"), ("3", "7", "1", "1")], oracle="contract-example"),
    GEC("row-order", "typical", ["default-start", "no-reordering"],
        [("4", "10"), ("2", "3"), ("5", "20"), ("3", "9")],
        [("0", "4", "-6", "0"), ("4", "6", "3", "3"), ("6", "11", "-9", "0"), ("11", "14", "5", "5")],
        oracle="row-order"),
    GEC("explicit-start", "typical", ["explicit-start"], [("3", "5"), ("4", "6")],
        [("8", "11", "6", "6"), ("11", "15", "9", "9")], "8"),
    GEC("explicit-start-fractional", "typical", ["explicit-start"], [("1.25", "10"), ("2.75", "11.5")],
        [("7.5", "8.75", "-1.25", "0"), ("8.75", "11.5", "0", "0")], "7.5", "explicit-start"),
    # sınırlar
    GEC("zero-processing", "boundary", ["zero-processing"], [("0", "0"), ("2", "1"), ("0", "2")],
        [("0", "0", "0", "0"), ("0", "2", "1", "1"), ("2", "2", "0", "0")], "0"),
    GEC("smallest-start", "boundary", ["non-negative-inputs"], [("1", "1"), ("0", "0")],
        [("0.00000001", "1.00000001", "0.00000001", "0.00000001"),
         ("1.00000001", "1.00000001", "1.00000001", "1.00000001")], "0.00000001"),
    RED("processing-negative", SM(ISLER([("3", "5"), ("-1", "6")])), ["non-negative-inputs"]),
    RED("due-negative", SM(ISLER([("3", "-0.00000001")])), ["non-negative-inputs"]),
    RED("start-negative", SM(ISLER([("3", "5")]), "-1"), ["non-negative-inputs"]),
    GEC("lateness-zero", "boundary", ["lateness-zero"], [("5", "5"), ("1", "5.99999999"), ("1", "7.00000001")],
        [("0", "5", "0", "0"), ("5", "6", "0.00000001", "0.00000001"), ("6", "7", "-0.00000001", "0")]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": SM([]),
     "expected": BOS},
    {"id": "no-rows-with-start", "case": "boundary", "covers": ["no-rows", "start-validated-without-rows"],
     "oracle": "no-rows", "input": SM([], "3"), "expected": BOS},
    RED("no-rows-unknown-due", SM([], d="due"), ["no-rows"]),
    RED("no-rows-output-name-exists", SM([], sutunlar=IPD + ["lateness"]), ["no-rows"]),
    RED("no-rows-start-negative", SM([], "-1"), ["start-validated-without-rows"]),
    RED("no-rows-start-not-decimal", SM([], "abc"), ["start-validated-without-rows"]),
    GEC("integer-digits-max", "boundary", ["integer-digits-max"], [("0", N), (N, "0")],
        [("0", "0", "-" + N, "0"), ("0", N, N, N)]),
    RED("completion-over-digits", SM(ISLER([(N, "0"), ("1", "0")])), ["integer-digits-max"]),
    RED("start-plus-processing-over-digits", SM(ISLER([("1", "0")]), N), ["integer-digits-max"]),
    GEC("fraction-digits-max", "boundary", ["fraction-digits-max"], [("0.00000001", "0.00000002")],
        [("0", "0.00000001", "-0.00000001", "0")]),
    RED("processing-nine-fraction-digits", SM(ISLER([("0.000000001", "1")])), ["fraction-digits-max"]),
    RED("start-nine-fraction-digits", SM(ISLER([("1", "1")]), "0.000000001"), ["fraction-digits-max"]),
    # uçlar
    GEC("shortest-form", "edge", ["shortest-form"], [("2.50", "4.0"), ("1.50", "04.00")],
        [("0.5", "3", "-1", "0"), ("3", "4.5", "0.5", "0.5")], "0.50"),
    GEC("negative-zero", "edge", ["negative-zero"], [("-0", "-0"), ("2", "-0")],
        [("0", "0", "0", "0"), ("0", "2", "2", "2")], "-0"),
    # önkoşullar ve şema
    RED("same-columns", SM(ISLER([("3", "5")]), d="p")),
    RED("output-name-exists", SM([["J1", "3", "5", "x"]], sutunlar=IPD + ["tardiness"])),
    RED("unknown-processing-column", SM(ISLER([("3", "5")]), p="sure")),
    RED("row-width", SM([["J1", "3", "5"], ["J2", "4"]])),
    RED("processing-with-unit", SM(ISLER([("3h", "5")]))),
    RED("due-empty-second-row", SM(ISLER([("3", "5"), ("4", "")]))),
    RED("start-number", {**SM(ISLER([("3", "5")])), "start": 5}),
    RED("missing-due-column", {k: v for k, v in SM(ISLER([("3", "5")])).items() if k != "due_column"}),
    RED("extra-field", {**SM(ISLER([("3", "5")])), "rule": "EDD"}),
]
