from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "reorder-point"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the reorder point d x L + SS per stock item row, exactly, and, if an on-hand column is given, "
            "the stock gap and a reorder decision, as new columns. Use it for spare parts replenishment checks.")
GOVDE = (
    "Her satırda (bir stok kalemi) günlük ortalama tüketim d, tedarik süresi L (gün) ve emniyet stoğu SS'den yeniden "
    "sipariş noktasını (ROP = d × L + SS) hesaplar; `on_hand_column` verilmişse mevcut stok S ile stok farkını ve "
    "sipariş kararını da yazar. Yeni sütunlar tablonun sonuna eklenir: `on_hand_column` yoksa yalnız `rop`; varsa "
    "`rop`, `stock_gap`, `reorder`. Girdi sütunları, hücreleri ve satır sırası değişmez; satırlar bağımsızdır.\n\n"
    "Girdi: `table`, `demand_column`, `lead_time_column`, `safety_stock_column`, isteğe bağlı `on_hand_column` ve "
    "`decimals` (JSON tam sayısı 0–8, satır olmasa da doğrulanır); başka alan yoktur. Verilen sütun adları "
    "birbirinden farklıdır; `on_hand_column` verilmişse tabloda var olan bir sütun adıdır.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). d, L ve SS ≥ 0 "
    "(kesirli gün geçerli); S'nin işaret sınırı yoktur (negatif ve sıfır geçerli).\n"
    "- `rop`: kesin d × L + SS, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "`decimals` kesir basamağıyla yazılır (0 ise nokta yok).\n"
    "- `stock_gap` = S − `rop` (yuvarlanmış, yazılan değer); kesin, en kısa biçimde (sondaki kesir sıfırları ve boş "
    "kalan nokta atılır), üs yok, `-0` yazılmaz. `reorder` = S ≤ `rop` (sayısal, eşitlik dahil) ise `yes`, değilse "
    "`no`; yani `stock_gap` ≤ 0.\n"
    "- `rop` ya da `stock_gap`'ın tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32 dahil) girdi geçersizdir.\n"
    "- Birimler tutarlı varsayılır; emniyet stoğu hesaplanmaz, girdidir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; eklenecek sabit adlar tabloda "
    "yoktur (`on_hand_column` yokken yalnız `rop` denetlenir; ad eşleşmesi birebir, harf duyarlı). Adı geçmeyen "
    "sütunlar denetlenmez. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. "
    "Satırsız tablo: yalnız eklenecek sütun adları.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "demand_column", "lead_time_column", "safety_stock_column", "decimals"],
    "description": "Stok kalemi tablosu, günlük tüketim, tedarik süresi, emniyet stoğu ve isteğe bağlı mevcut stok "
                   "sütunlarının adları, ROP kesir basamağı.",
    "properties": {
        "table": TABLO, "demand_column": SUTUN_ADI, "lead_time_column": SUTUN_ADI,
        "safety_stock_column": SUTUN_ADI, "on_hand_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-on-hand", "without-on-hand"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "nonnegative-inputs",
            "on-hand-sign", "reorder-threshold"]
UCLAR = ["decimal-forms", "exact-names", "fractional-lead-time", "gap-shortest-form", "half-up-tie",
         "independent-rows", "negative-zero", "rounded-rop-decision", "unused-fixed-names"]
KAPSAM = {
    "without-on-hand": "Stok sütunu yok: yalnız `rop` (sözleşme Örnek 1).",
    "with-on-hand": "Stok sütunu var: `rop`, `stock_gap`, `reorder` (sözleşme Örnek 2; eksi stoklu kalemler).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` (satırsız tabloda da) INVALID_INPUT.",
    "nonnegative-inputs": "d, L ve SS `0` geçerli (ROP 0); d -0.00000001, L -0.5, SS -1 INVALID_INPUT.",
    "on-hand-sign": "S `0`, `-0`, `-12.5`, `-4` geçerli; S boş ya da başında boşluklu INVALID_INPUT.",
    "reorder-threshold": "S = `rop` → `yes`, fark `0`; `rop` + 0.00000001 → `no`; `rop` − 0.00000001 → `yes`.",
    "integer-digits-max": "32 tam basamaklı `rop` ve `stock_gap` geçerli; ROP 10^32 (toplamla ya da yuvarlamayla) "
                          "ve fark −10^32 (yuvarlanmış `rop` yüzünden de) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır (10^-16 çarpım dahil); 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: bir ya da üç sütun adı; `decimals` 9 ve tabloda olmayan stok sütunu INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa (8.625 → `8.63`, 8.5 → `9`, 0.05 → `0.1`, 1.25 → `1.3`); yarının "
                   "altı aşağı (0.245 → `0.2`).",
    "rounded-rop-decision": "Karar yazılan `rop` ile: kesin ROP'a eşit S `no` (2.004 > 2.00) ya da `yes` (8.5 ≤ 9); "
                            "kesin ROP'un altındaki S yuvarlanmış `rop`'un üstündeyse `no` (4.2 > 4).",
    "gap-shortest-form": "Fark en kısa biçimde: `0`, `5.17`, `4.83`, `10` (`0.000`, `5.170`, `10.000` değil).",
    "negative-zero": "d, L, SS ya da S `-0` sıfırdır; `rop` `0.00`, fark `0` (`-0` yazılmaz).",
    "fractional-lead-time": "Kesirli tedarik süresi: L 0.5 ve 2.5 gün.",
    "decimal-forms": "`04`, `7.0`, `010.50`, `003`, `010`, `10.340` gibi yazımlar sayısal değeriyle; hücreler "
                     "olduğu gibi.",
    "independent-rows": "Aynı parça koduyla iki satır ayrı ayrı hesaplanır, birleştirilmez.",
    "exact-names": "Ad eşleşmesi birebir: tablodaki `ROP` sorun değil; `\" \"` adı geçerli; adı geçmeyen "
                   "sütunlar denetlenmez.",
    "unused-fixed-names": "Stok sütunu yokken tablodaki `stock_gap` ve `reorder` sütunları sorun değil, aynen "
                          "taşınır.",
}
ORNEK_GECERLI = "contract-example-2"
ORNEK_GECERSIZ = "on-hand-not-in-table"
OGRETI = ("Yeniden sipariş noktası tedarik süresi boyunca beklenen tüketim ile emniyet stoğunun toplamıdır: "
          "ROP = d × L + SS. Kesin hesaplanır ve sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Stok verilmişse "
          "fark ve karar yazılan (yuvarlanmış) ROP ile hesaplanır: stok ROP'a eşit ya da altındaysa sipariş verilir.")
KAYNAK = ("Tanım: genel envanter yönetimi tanımı, yeniden sipariş noktası = tedarik süresi boyunca beklenen talep + "
          "emniyet stoğu (ROP = d × L + SS); sözleşme belirli bir yayın göstermiyor ve ağsız ortamda bir kaynakla "
          "doğrulanmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için "
          "ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: ROP = d × L + SS kesin; `rop` `decimals` basamağına yarımda sıfırdan uzağa bir kez yuvarlanır.
Stok sütunu varsa `stock_gap` = S − `rop` (yazılan değer), en kısa biçimde; `reorder` S ≤ `rop` ise `yes`.
Sonuç `{"table": {...}}`: girdi sütunları aynen, sonda `rop` (ya da `rop`, `stock_gap`, `reorder`).
N = 99999999999999999999999999999999 (32 dokuz).

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- `-0.0`, `-0.00` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor; vektörlerde yalnız `-0` var.
- `stock_gap` için "en kısa biçim" sondaki sıfırları tanımlıyor; fark hesaplanmış bir değer olduğundan baştaki
  sıfır (ör. S `010`) yazılmaz varsayıldı (S `010` → `4.83`).
- `decimals` `2.0`: sözleşmede geçersiz, ama RFC 8785 (JCS) gösteriminde `2` yazıldığından vektörde ifade
  edilemiyor. Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.
- Hata koşulları arasında öncelik yok; her geçersiz vektörde tek bir kural bozuldu.

## contract-example-1
Sözleşme Örnek 1, `decimals` 0. P1: 4 × 7 + 10 = 38 → 38. P2: 2.5 × 3 + 1 = 8.5 → tam yarı → 9. P3: 0 × 14 + 5 = 5
→ 5.

## contract-example-2
Sözleşme Örnek 2, `decimals` 2. A: 1.25 × 4.5 + 3 = 8.625 → 8.63; 8.6 − 8.63 = −0.03; yes. B: 3 × 2 + 0 = 6 → 6.00;
6 − 6 = 0 → `0`; yes (eşitlik). C: 0.333 × 10 + 1.5 = 4.83; 10 − 4.83 = 5.17; no. D: 1 × 2.004 = 2.004 → 2.00;
2.004 − 2.00 = 0.004; no.

## with-on-hand
`decimals` 1, eksi stok (ödenmemiş talep). Y1: 3 × 0.5 + 2 = 3.5 → 3.5; −4 − 3.5 = −7.5; yes.
Y2: 0.4 × 2.5 + 0.25 = 1.25 → tam yarı → 1.3; 20 − 1.3 = 18.7; no. Y3: 2 × 7 + 3 = 17 → 17.0; 0 − 17 = −17; yes.

## decimals-range
`decimals` 8, stok yok. (0.00000001, 0.00000001, 0.00000001): 10^-16 + 10^-8; 9. kesir basamağı 0 → 0.00000001.
(0.33333333, 3, 0): 0.99999999 → 0.99999999. (1.23456789, 1.5, 0.00000001): 1.851851835 + 0.00000001 =
1.851851845 → 9. basamak tam 5 → yukarı → 1.85185185.
`decimals` 9, -1, `"2"` → INVALID_INPUT; satırsız tabloda `decimals` 9 → INVALID_INPUT.

## nonnegative-inputs
`decimals` 2, d = L = SS = 0 → ROP 0 → 0.00. S 0 → fark 0, yes. S `-0` → fark 0 (`-0` değil), yes. S −12.5 → fark
−12.5, yes. S 0.01 → fark 0.01, no.
d −0.00000001, L −0.5, SS −1 → INVALID_INPUT.

## no-rows
Stok yok: columns parca, d, L, SS, rop; rows []. Sözleşme Örnek 3 (stok var, `decimals` 0): columns parca, d, L, SS,
stok, rop, stock_gap, reorder; rows []. Satırsız tabloda `on_hand_column` `yok` (tabloda olmayan ad) →
INVALID_INPUT.

## integer-digits-max
`decimals` 0, stok var. (N, 1, 0, S N): ROP N → N; N − N = 0; yes. (0, 0, 0, S −N): 0; −N (32 basamak); yes.
(0, 5, 0.4, S −N): 0.4 → 0; −N; yes. (0, 0, 0, S N.99999999): 0; N.99999999; no.
(N, 1, 1) stok yok: N + 1 = 10^32 → INVALID_INPUT. (N, 1, 0.5) `decimals` 0: N.5 → 10^32 → INVALID_INPUT.
(0, 0, 1, S −N): `rop` 1, fark −N − 1 = −10^32 → INVALID_INPUT. (0, 0, 0.5, S −N) `decimals` 0: `rop` 0.5 → 1,
fark −10^32 → INVALID_INPUT (kesin ROP'la fark −N.5 olurdu; sözleşme farkı yazılan `rop` ile tanımlar).
L `2.123456789` (9 kesir basamağı) → INVALID_INPUT.

## reorder-threshold
`decimals` 8, d 1, L 1, SS 0 → ROP 1 → 1.00000000. S `1` → fark 0, yes. S 1.00000001 → 0.00000001, no.
S 0.99999999 → −0.00000001, yes.

## half-up-tie
`decimals` 1, stok yok. (0.05, 1, 0): 0.05 → 0.1. (1, 0.25, 0): 0.25 → 0.3. (0.5, 0.49, 0): 0.245 → 0.2 (yarı değil:
ikinci basamak 4). (1, 0.24999999, 0): 0.24999999 → 0.2. (0.1, 0.5, 0.2): 0.05 + 0.2 = 0.25 → 0.3.

## rounded-rop-decision
`decimals` 0, stok var. (2.5, 3, 1, S 8.5): kesin 8.5 → 9; 8.5 − 9 = −0.5; yes. (2.2, 2, 0, S 4.2): kesin 4.4 → 4;
4.2 − 4 = 0.2; no (S kesin ROP'un altında olsa da). (2.5, 3, 1, S 9.4): 9; 0.4; no.

## gap-shortest-form
`decimals` 3, d 1, L 5.17, SS 0 → 5.17 → 5.170. S `10.340` → 5.17, no. S `010` → 4.83, no. S `5.17` → 0, yes.
S `15.170` → 10, no.

## decimal-forms
`decimals` 2, stok yok. (`04`, `7.0`, `010.50`): 28 + 10.5 = 38.5 → 38.50. (`2.50000000`, `003`, `1.0`): 7.5 + 1 =
8.5 → 8.50.

## negative-zero
`decimals` 2, stok var. (`-0`, 5, `-0`, S 1): ROP 0 → 0.00 (`-0.00` değil); 1 − 0 = 1; no. (3, `-0`, 2, S `-0`):
0 + 2 = 2 → 2.00; 0 − 2 = −2; yes.

## exact-names
Sütunlar parca, ROP, " ", L, SS, stock_gap, reorder; `demand_column` " ", stok sütunu yok, `decimals` 0. Tablodaki
`ROP`, `stock_gap`, `reorder` sorun değil ve aynen taşınır; parca, ROP, stock_gap, reorder hücreleri denetlenmez.
A iki kez (2, 3, 1): 7 → 7, iki satır ayrı ayrı. Adsız satır (0.5, 4, 0): 2 → 2.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def G(tablo, ondalik=2, stok=None, d="d", L="L", ss="SS"):
    g = {"table": tablo, "demand_column": d, "lead_time_column": L, "safety_stock_column": ss}
    if stok is not None:
        g["on_hand_column"] = stok
    g["decimals"] = ondalik
    return g


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
YENI3 = ["rop", "stock_gap", "reorder"]
DLS = ["d", "L", "SS"]
DLSS = DLS + ["stok"]
O1_SUT = ["parca", "gunluk", "tedarik_gun", "emniyet"]
O1 = [["P1", "4", "7", "10"], ["P2", "2.5", "3", "1"], ["P3", "0", "14", "5"]]
O2_SUT = ["parca", "d", "L", "SS", "stok"]
O2 = [["A", "1.25", "4.5", "3", "8.6"], ["B", "3", "2", "0", "6"], ["C", "0.333", "10", "1.5", "10"],
      ["D", "1", "2.004", "0", "2.004"]]
O2G = lambda satirlar=O2, ondalik=2, stok="stok", sutunlar=O2_SUT: G(T(sutunlar, satirlar), ondalik, stok)  # noqa
EKSI = [["Y1", "3", "0.5", "2", "-4"], ["Y2", "0.4", "2.5", "0.25", "20"], ["Y3", "2", "7", "3", "0"]]
SEKIZ = [["0.00000001", "0.00000001", "0.00000001"], ["0.33333333", "3", "0"], ["1.23456789", "1.5", "0.00000001"]]
SIFIR = [["0", "0", "0", "0"], ["0", "0", "0", "-0"], ["0", "0", "0", "-12.5"], ["0", "0", "0", "0.01"]]
BUYUK = [[N, "1", "0", N], ["0", "0", "0", "-" + N], ["0", "5", "0.4", "-" + N], ["0", "0", "0", N + ".99999999"]]
ESIK = [["1", "1", "0", "1"], ["1", "1", "0", "1.00000001"], ["1", "1", "0", "0.99999999"]]
YARI = [["0.05", "1", "0"], ["1", "0.25", "0"], ["0.5", "0.49", "0"], ["1", "0.24999999", "0"], ["0.1", "0.5", "0.2"]]
KARAR = [["2.5", "3", "1", "8.5"], ["2.2", "2", "0", "4.2"], ["2.5", "3", "1", "9.4"]]
KISA = [["1", "5.17", "0", "10.340"], ["1", "5.17", "0", "010"], ["1", "5.17", "0", "5.17"],
        ["1", "5.17", "0", "15.170"]]
BICIM = [["04", "7.0", "010.50"], ["2.50000000", "003", "1.0"]]
EKSI0 = [["-0", "5", "-0", "1"], ["3", "-0", "2", "-0"]]
ADLAR_SUT = ["parca", "ROP", " ", "L", "SS", "stock_gap", "reorder"]
ADLAR = [["A", "eski", "2", "3", "1", "x", ""], ["A", "eski", "2", "3", "1", "x", ""],
         ["", "", "0.5", "4", "0", "", "1e2"]]
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["decimals-range", "half-up-tie", "nonnegative-inputs",
                                                                "without-on-hand"],
     "oracle": "contract-example-1", "input": G(T(O1_SUT, O1), 0, None, "gunluk", "tedarik_gun", "emniyet"),
     "expected": SONUC(O1_SUT + ["rop"], EK(O1, [["38"], ["9"], ["5"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["gap-shortest-form", "half-up-tie", "reorder-threshold",
                                                                "rounded-rop-decision", "with-on-hand"],
     "oracle": "contract-example-2", "input": O2G(),
     "expected": SONUC(O2_SUT + YENI3, EK(O2, [["8.63", "-0.03", "yes"], ["6.00", "0", "yes"],
                                              ["4.83", "5.17", "no"], ["2.00", "0.004", "no"]]))},
    {"id": "with-on-hand-backorder", "case": "typical", "covers": ["fractional-lead-time", "half-up-tie",
                                                                    "on-hand-sign", "with-on-hand"],
     "oracle": "with-on-hand", "input": O2G(EKSI, 1),
     "expected": SONUC(O2_SUT + YENI3, EK(EKSI, [["3.5", "-7.5", "yes"], ["1.3", "18.7", "no"],
                                                ["17.0", "-17", "yes"]]))},
    # sınırlar: decimals
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "half-up-tie"],
     "oracle": "decimals-range", "input": G(T(DLS, SEKIZ), 8),
     "expected": SONUC(DLS + ["rop"], EK(SEKIZ, [["0.00000001"], ["0.99999999"], ["1.85185185"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2G(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2G(ondalik=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2G(ondalik="2")},
    # sınırlar: sıfır ve işaret
    {"id": "zero-inputs", "case": "boundary", "covers": ["gap-shortest-form", "negative-zero", "nonnegative-inputs",
                                                          "on-hand-sign"],
     "oracle": "nonnegative-inputs", "input": G(T(DLSS, SIFIR), 2, "stok"),
     "expected": SONUC(DLSS + YENI3, EK(SIFIR, [["0.00", "0", "yes"], ["0.00", "0", "yes"], ["0.00", "-12.5", "yes"],
                                               ["0.00", "0.01", "no"]]))},
    {"id": "demand-negative", "case": "invalid", "covers": ["nonnegative-inputs"], "oracle": "sozlesme",
     "input": G(T(DLS, [["1", "2", "3"], ["-0.00000001", "2", "3"]]))},
    {"id": "lead-time-negative", "case": "invalid", "covers": ["nonnegative-inputs"], "oracle": "sozlesme",
     "input": O2G([["A", "1.25", "-0.5", "3", "8.6"]])},
    {"id": "safety-stock-negative", "case": "invalid", "covers": ["nonnegative-inputs"], "oracle": "sozlesme",
     "input": G(T(DLS, [["1", "2", "-1"]]), 0)},
    # sınırlar: satırsız
    {"id": "no-rows-without-on-hand", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(["parca"] + DLS, [])), "expected": SONUC(["parca"] + DLS + ["rop"], [])},
    {"id": "no-rows-with-on-hand", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O2G([], 0), "expected": SONUC(O2_SUT + YENI3, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(["parca"] + DLS, []), 9)},
    {"id": "no-rows-unknown-on-hand", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": O2G([], 0, "yok")},
    # sınırlar: büyüklük ve kesir basamağı
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "on-hand-sign"],
     "oracle": "integer-digits-max", "input": G(T(DLSS, BUYUK), 0, "stok"),
     "expected": SONUC(DLSS + YENI3, EK(BUYUK, [[N, "0", "yes"], ["0", "-" + N, "yes"], ["0", "-" + N, "yes"],
                                               ["0", N + ".99999999", "no"]]))},
    {"id": "rop-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(DLS, [[N, "1", "1"]]), 0)},
    {"id": "rop-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(DLS, [[N, "1", "0.5"]]), 0)},
    {"id": "gap-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(DLSS, [["0", "0", "1", "-" + N]]), 0, "stok")},
    {"id": "gap-over-by-rounded-rop", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(DLSS, [["0", "0", "0.5", "-" + N]]), 0, "stok")},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(T(DLS, [["1", "2.123456789", "0"]]))},
    # sınırlar: karar eşiği
    {"id": "reorder-threshold", "case": "boundary", "covers": ["gap-shortest-form", "reorder-threshold"],
     "oracle": "reorder-threshold", "input": G(T(DLSS, ESIK), 8, "stok"),
     "expected": SONUC(DLSS + YENI3, EK(ESIK, [["1.00000000", "0", "yes"], ["1.00000000", "0.00000001", "no"],
                                              ["1.00000000", "-0.00000001", "yes"]]))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(DLS, YARI), 1),
     "expected": SONUC(DLS + ["rop"], EK(YARI, [["0.1"], ["0.3"], ["0.2"], ["0.2"], ["0.3"]]))},
    {"id": "rounded-rop-decision", "case": "edge", "covers": ["rounded-rop-decision"],
     "oracle": "rounded-rop-decision", "input": G(T(DLSS, KARAR), 0, "stok"),
     "expected": SONUC(DLSS + YENI3, EK(KARAR, [["9", "-0.5", "yes"], ["4", "0.2", "no"], ["9", "0.4", "no"]]))},
    {"id": "gap-shortest-form", "case": "edge", "covers": ["decimal-forms", "gap-shortest-form"],
     "oracle": "gap-shortest-form", "input": G(T(DLSS, KISA), 3, "stok"),
     "expected": SONUC(DLSS + YENI3, EK(KISA, [["5.170", "5.17", "no"], ["5.170", "4.83", "no"],
                                              ["5.170", "0", "yes"], ["5.170", "10", "no"]]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": G(T(DLS, BICIM)),
     "expected": SONUC(DLS + ["rop"], EK(BICIM, [["38.50"], ["8.50"]]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": G(T(DLSS, EKSI0), 2, "stok"),
     "expected": SONUC(DLSS + YENI3, EK(EKSI0, [["0.00", "1", "no"], ["2.00", "-2", "yes"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "independent-rows", "unused-fixed-names"],
     "oracle": "exact-names", "input": G(T(ADLAR_SUT, ADLAR), 0, None, " "),
     "expected": SONUC(ADLAR_SUT + ["rop"], EK(ADLAR, [["7"], ["7"], ["2"]]))},
    # önkoşullar ve şema
    {"id": "on-hand-not-in-table", "case": "invalid", "oracle": "sozlesme", "input": O2G(stok="yok")},
    {"id": "on-hand-same-as-demand", "case": "invalid", "oracle": "sozlesme", "input": O2G(stok="d")},
    {"id": "on-hand-empty-name", "case": "invalid", "oracle": "sozlesme", "input": O2G(stok="")},
    {"id": "on-hand-null", "case": "invalid", "oracle": "sozlesme", "input": {**O2G(), "on_hand_column": None}},
    {"id": "stock-cell-leading-space", "case": "invalid", "covers": ["on-hand-sign"], "oracle": "sozlesme",
     "input": O2G([["A", "1.25", "4.5", "3", "8.6"], ["B", "3", "2", "0", " 6"]])},
    {"id": "stock-cell-empty", "case": "invalid", "covers": ["on-hand-sign"], "oracle": "sozlesme",
     "input": O2G([["A", "1.25", "4.5", "3", ""]])},
    {"id": "demand-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": O2G([["A", "", "4.5", "3", "8.6"], ["B", "3", "2", "0", "6"]])},
    {"id": "stock-gap-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": O2G([["A", "1.25", "4.5", "3", "8.6", ""]], sutunlar=O2_SUT + ["stock_gap"])},
    {"id": "rop-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(DLS + ["rop"], [["1", "2", "3", "eski"]]))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in O2G().items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O2G(), "order_quantity": "10"}},
]
