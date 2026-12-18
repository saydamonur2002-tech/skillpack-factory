from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "portfolio-return-twr"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each sub-period return from begin value, start-of-period net flow and end value, and the "
            "chained time-weighted cumulative return, exactly, appended as two new columns of the shared table.")
GOVDE = (
    "Alt dönemlere bölünmüş bir portföyün her alt dönemi (bir satır) için dönem başı değer B, dönem başında gelen "
    "net nakit akışı A (giriş artı, çıkış eksi) ve dönem sonu değer E'den alt dönem getirisini ve o satıra kadar "
    "zincirlenmiş zaman ağırlıklı kümülatif getiriyi hesaplar; `period_return_column` ile "
    "`cumulative_return_column` adlı iki yeni sütunu bu sırayla tablonun sonuna ekler. Diğer sütunlar ve satır "
    "sırası değişmez.\n\n"
    "Girdi: `table`, `period_column`, `begin_column`, `end_column`, `flow_column`, `period_return_column`, "
    "`cumulative_return_column`, `decimals` (0–8 JSON tam sayısı); sekizi de zorunludur, başka alan yoktur.\n\n"
    "- Satırların tablo sırası zaman sırasıdır; beceri sıralama yapmaz, dönem kimliğinden sıra çıkarmaz. "
    "Dönemler arası süreklilik (B = önceki E) denetlenmez.\n"
    "- P = B + A; r = (E − P) / P. Kümülatif çarpan G₀ = 1, Gₖ = Gₖ₋₁ × (1 + rₖ); cₖ = Gₖ − 1. Ara yuvarlama "
    "yoktur: c kesin r değerlerinden hesaplanır. Getiriler kesirdir, yüzde değildir (`0.0123` = %1,23).\n"
    "- r ve c ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "`decimals` basamakla yazılır (`decimals` 0 ise nokta yok). Negatif sıfır yazılmaz.\n"
    "- E = 0 geçerlidir (r = −1); o satırdan sonraki bütün kümülatif getiriler −1'dir.\n\n"
    "Önkoşullar: B, A, E ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfırlar "
    "geçerli; `-0` sıfırdır); B ≥ 0, E ≥ 0, A eksi olabilir; her satırda B + A > 0. Dönem kimliği `\"\"` olamaz "
    "ve kimlikler birebir dizgi olarak birbirinden farklıdır. Dört girdi sütunu tabloda vardır ve birbirinden "
    "farklıdır; iki yeni sütun tabloda yoktur ve birbirinden farklıdır. Adlar birebir dizgidir (kırpma ve "
    "normalleştirme yok, harf duyarlı). Adı geçmeyen sütunlar denetlenmez, aynen kopyalanır. `decimals` satır "
    "olmasa da doğrulanır. Yazılacak bir değerin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. Kurala "
    "uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: iki yeni sütun adı "
    "eklenir, `rows` boş.\n\n"
    "Kapsam dışı: yıllıklandırma, Dietz ya da değiştirilmiş Dietz, dönem içi akış zamanlaması, ücret ve vergi "
    "düşümü, karşılaştırma ölçütü, kur çevirisi. Beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı "
    "yatırım danışmanlığı değildir; sonuç resmî bir performans sunumu (ör. GIPS uyumlu beyan) değildir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "period_column", "begin_column", "end_column", "flow_column", "period_return_column",
                 "cumulative_return_column", "decimals"],
    "description": "Dönem tablosu; dönem kimliği, dönem başı değer, dönem sonu değer ve net akış sütunlarının "
                   "adları; iki yeni sütun adı ve getirilerin kesir basamağı.",
    "properties": {
        "table": TABLO, "period_column": SUTUN_ADI, "begin_column": SUTUN_ADI, "end_column": SUTUN_ADI,
        "flow_column": SUTUN_ADI, "period_return_column": SUTUN_ADI, "cumulative_return_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["chained-periods", "single-period", "zero-flows"]
SINIRLAR = ["cell-digit-limits", "decimals-range", "integer-digits-max", "no-rows", "nonnegative-values",
            "pool-positive"]
UCLAR = ["decimal-forms", "exact-equality", "half-up-tie", "negative-zero", "no-continuity", "table-order",
         "total-loss", "unchecked-columns", "unrounded-chain"]
KAPSAM = {
    "chained-periods": "Dört aylık dönem, giriş ve çıkış akışları: alt dönem getirileri ve geometrik zincir.",
    "single-period": "Tek satır: kümülatif getiri alt dönem getirisine eşit; 1/30 gibi bitmeyen kesir.",
    "zero-flows": "Bütün akışlar `0`: r = E / B − 1; kümülatif değer tam yarıda yukarı (0.0395 → 0.040).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 (satırsız tabloda da) INVALID_INPUT.",
    "pool-positive": "B + A = 0.00000001 geçerli; B `100`, A `-100` (B + A = 0) INVALID_INPUT.",
    "nonnegative-values": "B `0` ve `-0`, E `-0` geçerli; B ya da E -0.00000001 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı r ve c geçerli; bölmeyle, `half_up` yuvarlamayla ya da zincirle 33 "
                          "basamak INVALID_INPUT.",
    "cell-digit-limits": "32 tam ve 8 kesir basamaklı hücreler geçerli (B + A 33 basamak olabilir, yazılmaz); "
                         "33 tam ya da 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki yeni sütun adı eklenir, `rows` boş; `decimals` 9 yine INVALID_INPUT.",
    "half-up-tie": "r ve c tam yarıda sıfırdan uzağa: 0.125 → 0.13, -0.005 → -0.01, 0.005 → 0.01, 0.5 → 1, "
                   "-0.5 → -1.",
    "negative-zero": "Sıfıra yuvarlanan eksi r ve c ve kesin sıfır `0.00` ya da `0` yazılır, `-0.00` değil.",
    "unrounded-chain": "Her biri `0.00` yazılan r = 0.004 değerleri kesin zincirlenir: c = 0.008016 → `0.01`.",
    "total-loss": "E = 0: r = −1; sonraki satırlarda r normal hesaplanır, c −1'de kalır.",
    "table-order": "Dönem kimlikleri tablo sırasında değil (`2026-03`, `2026-01`, `2026-02`); zincir tablo "
                   "sırasıyla kurulur.",
    "no-continuity": "Satırın B değeri önceki satırın E değerine eşit değil: hata değil, satırlar bağımsız.",
    "decimal-forms": "`007`, `007.700`, `-0`, `0100.00`, `-000.5`, `0.0`, `10.000` sayısal değeriyle; hücreler "
                     "aynen kalır.",
    "exact-equality": "Sütun adı `\" \"` geçerli; `bas` ile `Bas`, yeni sütunlar `r` ile `R` ayrı; dönem "
                      "kimlikleri `\" a\"`, `a`, `A` ayrı.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki `abc`, boş, `1e3`, `-`, `x` denetlenmez ve aynen taşınır.",
}
ORNEK_GECERLI = "chained-periods"
ORNEK_GECERSIZ = "pool-zero"
OGRETI = ("Zaman ağırlıklı getiride ölçüm dönemi nakit akışı anlarında alt dönemlere bölünür. Akış dönem başında "
          "geldiği için alt dönem getirisi (E − (B + A)) / (B + A) olur ve akışın büyüklüğünden etkilenmez. "
          "Kümülatif getiri (1 + r) çarpanlarının tablo sırasıyla çarpımının bir eksiğidir; çarpım kesin "
          "getirilerle yapılır, yazılan yuvarlanmış getirilerle değil. Portföy sıfıra inerse kümülatif getiri "
          "−1'de kalır. B + A ≤ 0 olan tek bir satır bütün girdiyi geçersiz kılar.")
KAYNAK = ("Zaman ağırlıklı getirinin genel matematiksel tanımı: alt dönem getirilerinin (1 + r) çarpanlarının "
          "geometrik zinciri; kendi sözlerimizle yazıldı, GIPS metni, SPK düzenlemesi ya da ders kitabından metin "
          "veya tablo alınmadı. Beklenen sonuçlar beceri koşusundan önce, beceri kodu görülmeden elle hesaplandı; "
          "yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu "
          "değil). Sözleşmenin örnek sayıları kopyalanmadı; bütün vektörler yeni değerlerle kuruldu. Ortak "
          "`fabrika/tablo.py` gömülü.")

N = "9" * 32
ON24 = "1" + "0" * 24
ON16 = "1" + "0" * 16

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda P = B + A, r = (E − P) / P = E / P − 1; G₀ = 1, Gₖ = Gₖ₋₁ × E / P, c = G − 1.
r ve c kesin değerlerinden ayrı ayrı `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve
tam o kadar basamakla yazılır; `-0` yazılmaz. Yeni sütunlar en sona: önce r, sonra c.
Vektörlerde sütunlar aksi yazılmadıkça `donem`, `bas`, `akis`, `son` (B, A, E sırası `bas`, `akis`, `son`);
yeni sütunlar `r` ve `kum`. Aşağıda satırlar `kimlik: B, A, E` biçiminde.

Varsayımlar ve notlar (sözleşmenin açıkça söylemediği ya da yalnız dolaylı söylediği yerler):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- 32 basamak sınırı yalnız yazılan değerlere (r, c) ve desen yoluyla hücrelere uygulanır; yazılmayan ara değer
  P = B + A 33 basamak olabilir (cell-digit-limits L3). Sözleşmede ara değerler için ayrı sınır yoktur ve hesap
  kesin kesirledir.
- B ve E için `-0` sıfırdır (sözleşme deseni: "`-0` sıfırdır"), dolayısıyla ≥ 0 koşulunu sağlar. `-0.0` gibi öteki
  sıfır yazımları B ve E'de sınanmadı; `-000.5` gibi eksi akış yazımı A'da sınandı (A'nın işaret kuralı yok).
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olur ve girdi geçerli hâle gelir. Bu yüzden `2.0` ile geçersiz vektör yazılmadı.
- Sözleşmede sessiz kalan ve sınanmayan noktalar: satır sayısı ya da hücre uzunluğu sınırı (yalnız protokolün
  65536 bayt girdi sınırı); birden çok kural ihlalinde hangisinin önce görüldüğü (sonuç her durumda aynı hata).

## chained-periods
decimals 4. `not` sütunu (`abc`, boş, `1e3`, `-`) denetlenmez, aynen taşınır.
- 2026-01: 5000, 0, 5150 → P 5000; r = 150/5000 = 0.03 → `0.0300`; G 1.03; c `0.0300`.
- 2026-02: 5150, 850, 5880 → P 6000; r = −120/6000 = −0.02 → `-0.0200`; G = 1.03 × 0.98 = 1.0094; c `0.0094`.
- 2026-03: 5880, -380, 5720 → P 5500; r = 220/5500 = 0.04 → `0.0400`; G = 1.0094 × 1.04 = 1.049776;
  c = 0.0497|76 → `0.0498`.
- 2026-04: 5720, 280, 6300 → P 6000; r = 300/6000 = 0.05 → `0.0500`; G = 1.049776 × 1.05 = 1.1022648;
  c = 0.1022|648 → `0.1023`.

## single-period
decimals 6. 2026-Q1: 1250, 250, 1550 → P 1500; r = 50/1500 = 1/30 = 0.033333|33… → `0.033333`; c aynı.

## zero-flows
decimals 3, bütün akışlar 0.
- Q1: 200, 0, 210 → r 0.05 → `0.050`; c `0.050`.
- Q2: 210, 0, 189 → r = −21/210 = −0.1 → `-0.100`; G = 1.05 × 0.9 = 0.945; c = −0.055 → `-0.055`.
- Q3: 189, 0, 207.9 → r = 18.9/189 = 0.1 → `0.100`; G = 0.945 × 1.1 = 1.0395; c = 0.039|5 tam yarı → `0.040`.

## decimals-range
decimals 0 (nokta yazılmaz):
- Z1: 2, 0, 3 → r 0.5 tam yarı → `1`; c 0.5 → `1`.
- Z2: 4, 0, 2 → r −0.5 tam yarı → `-1`; G = 1.5 × 0.5 = 0.75; c −0.25 → `0` (eksi sıfır yazılmaz).
- Z3: 1, 1, 1 → P 2; r −0.5 → `-1`; G 0.375; c −0.625 → `-1`.
- Z4: 10, 0, 24 → r 1.4 → `1`; G = 0.375 × 2.4 = 0.9; c −0.1 → `0`.
decimals 8:
- E1: 3, 0, 4 → r = 1/3 = 0.33333333|3… → `0.33333333`; c aynı.
- E2: 7, 0, 6 → r = −1/7 = −0.14285714|2857… → `-0.14285714`; G = 4/3 × 6/7 = 8/7; c = 1/7 → `0.14285714`.
- E3: 9, 0, 11 → r = 2/9 = 0.22222222|2… → `0.22222222`; G = 8/7 × 11/9 = 88/63; c = 25/63 =
  0.39682539|6825… → `0.39682540`.
decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT.

## pool-positive
decimals 2.
- P1: 0, 0.00000001, 0.00000002 → P = 0.00000001; r = 1 → `1.00`; G 2; c `1.00`.
- P2: 100, -99.99999999, 0.00000001 → P = 0.00000001; r = 0 → `0.00`; G 2; c `1.00`.
Hemen dışı: B 100, A -100 → P = 0 → INVALID_INPUT (öteki satırlar geçerli olsa da).

## nonnegative-values
decimals 2.
- N1: 0, 50, 55 → r 0.1 → `0.10`; c `0.10`.
- N2: -0, 40, 50 → B = 0, P 40; r 0.25 → `0.25`; G = 1.1 × 1.25 = 1.375; c 0.375 tam yarı → `0.38`.
- N3: 50, 0, -0 → E = 0; r −1 → `-1.00`; G 0; c `-1.00`.
Hemen dışı: B -0.00000001 (A 10) ya da E -0.00000001 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz = 10^32 − 1.
- decimals 1, X: 0, 0.00000002, 2000000000000000000000000.00000001 → P = 2·10^-8;
  E / P = (2·10^24 + 10^-8) / (2·10^-8) = 10^32 + 0.5; r = 10^32 − 0.5 = N.5 → `N.5`; c aynı (tek satır).
- Aynı girdi decimals 0: N.5 tam yarı → 10^32 (33 basamak) → INVALID_INPUT.
- X: 0, 0.00000001, 10^24 + 0.00000001 → E / P = 10^32 + 1; r = 10^32 (33 basamak) → INVALID_INPUT.
- Zincir, decimals 0: C1: 1, 0, 10^16 → r = 10^16 − 1 = 16 dokuz; c aynı. C2: aynı satır → G = 10^32;
  c = 10^32 − 1 = N (32 basamak) geçerli. C3: 1, 0, 10 eklenirse r = 9 ama G = 10^33, c 33 basamak →
  INVALID_INPUT.

## cell-digit-limits
decimals 2.
- L1: N, 0, N → r 0 → `0.00`; c `0.00`.
- L2: 1.00000001, -0.00000001, 1.5 → P 1; r 0.5 → `0.50`; G 1.5; c `0.50`.
- L3: N, N, N → P = 2N (33 basamak, yazılmaz); r = N / 2N − 1 = −0.5 → `-0.50`; G 0.75; c −0.25 → `-0.25`.
Hemen dışı: B 10^32 (33 tam basamak) ya da E 1.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [donem, bas, akis, son], rows [], decimals 3 → columns [donem, bas, akis, son, r, kum], rows [].
Satırsız tabloda decimals 9 → INVALID_INPUT.

## half-up-tie
decimals 2.
- T1: 400, 0, 450 → r 0.125 tam yarı → `0.13`; G 1.125; c `0.13`.
- T2: 450, 150, 480 → P 600; r −0.2 → `-0.20`; G = 1.125 × 0.8 = 0.9; c `-0.10`.
- T3: 480, -300, 199 → P 180; r = 19/180 = 0.10555… → `0.11`; G = 0.9 × 199/180 = 0.995; c −0.005 tam yarı
  → sıfırdan uzağa `-0.01`.
- T4: 199, 0, 201 → r = 2/199 = 0.01005… → `0.01`; G = 0.995 × 201/199 = 1.005; c 0.005 tam yarı → `0.01`.

## negative-zero
decimals 2.
- S1: 1000, 0, 999 → r −0.001 → `0.00`; c `0.00`.
- S2: 999, 1, 1000 → P 1000; r 0 → `0.00`; G 0.999; c −0.001 → `0.00`.
- S3: 1000, 0, 996 → r −0.004 → `0.00`; G 0.995004; c −0.004996 → `0.00`.
- S4: 1000, 0, 1001 → r 0.001 → `0.00`; G 0.995999004; c −0.004000996 → `0.00`.
- S5: 200, 0, 199 → r −0.005 tam yarı → `-0.01`; G 0.99101900898; c −0.00898… → `-0.01`.

## unrounded-chain
decimals 2. U1: 1000, 0, 1004; U2: 500, 0, 502; U3: 250, 0, 251 → her r = 0.004 → `0.00`.
c: 0.004 → `0.00`; 1.004² − 1 = 0.008016 → `0.01`; 1.004³ − 1 = 0.012048064 → `0.01`.
(Yuvarlanmış r ile zincirlense üç c de `0.00` olurdu.)

## total-loss
decimals 3.
- K1: 500, 0, 0 → r −1 → `-1.000`; G 0; c `-1.000`.
- K2: 0, 300, 360 → P 300; r 0.2 → `0.200`; G 0; c `-1.000`.
- K3: 360, -60, 330 → P 300; r 0.1 → `0.100`; G 0; c `-1.000`.

## order-and-continuity
decimals 2. Kimlikler tablo sırasıyla 2026-03, 2026-01, 2026-02; zincir bu sırayla.
- 2026-03: 10, 0, 11 → r `0.10`; c `0.10`.
- 2026-01: 50, 0, 60 (B ≠ önceki E 11) → r 0.2 → `0.20`; G 1.32; c `0.32`.
- 2026-02: 7, 3, 5 → P 10; r −0.5 → `-0.50`; G 0.66; c −0.34 → `-0.34`.

## decimal-forms
decimals 2.
- F1: 007, -0, 007.700 → P 7; r = 7.7/7 − 1 = 0.1 → `0.10`; c `0.10`.
- F2: 0100.00, -000.5, 99.50 → P 99.5; r 0 → `0.00`; G 1.1; c `0.10`.
- F3: 0.0, 10.000, 12 → P 10; r 0.2 → `0.20`; G 1.32; c `0.32`.

## exact-equality
Sütunlar [" ", bas, Bas, akis, son]; period_column " ", begin_column `Bas` (küçük harfli `bas` adı geçmeyen
sütundur, içindeki `x`, boş, `1e3` denetlenmez), yeni sütunlar `r` ve `R`. decimals 1.
- " a": 100, 20, 132 → P 120; r 0.1 → `0.1`; c `0.1`.
- "a": 200, 0, 150 → r −0.25 tam yarı → `-0.3`; G = 1.1 × 0.75 = 0.825; c −0.175 tam yarı → `-0.2`.
- "A": 10, 0, 10 → r 0 → `0.0`; c `-0.2`.
Kimlikler " a", "a", "A" birebir farklıdır.
"""

T = lambda satirlar, sutunlar=None: {  # noqa: E731
    "columns": sutunlar or ["donem", "bas", "akis", "son"], "rows": satirlar}
G = lambda tablo, ondalik, **k: {  # noqa: E731
    "table": tablo, "period_column": k.get("per", "donem"), "begin_column": k.get("b", "bas"),
    "end_column": k.get("e", "son"), "flow_column": k.get("a", "akis"),
    "period_return_column": k.get("r", "r"), "cumulative_return_column": k.get("c", "kum"), "decimals": ondalik}
SONUC = lambda satirlar, sutunlar=None: {"table": {  # noqa: E731
    "columns": (sutunlar or ["donem", "bas", "akis", "son"]) + ["r", "kum"], "rows": satirlar}}
EK = lambda satirlar, rler, cler: [s + [r, c] for s, r, c in zip(satirlar, rler, cler)]  # noqa: E731

ZINCIR_SUT = ["donem", "bas", "akis", "son", "not"]
ZINCIR = [["2026-01", "5000", "0", "5150", "abc"], ["2026-02", "5150", "850", "5880", ""],
          ["2026-03", "5880", "-380", "5720", "1e3"], ["2026-04", "5720", "280", "6300", "-"]]
TEK = [["2026-Q1", "1250", "250", "1550"]]
AKISSIZ = [["Q1", "200", "0", "210"], ["Q2", "210", "0", "189"], ["Q3", "189", "0", "207.9"]]
SIFIR = [["Z1", "2", "0", "3"], ["Z2", "4", "0", "2"], ["Z3", "1", "1", "1"], ["Z4", "10", "0", "24"]]
SEKIZ = [["E1", "3", "0", "4"], ["E2", "7", "0", "6"], ["E3", "9", "0", "11"]]
HAVUZ = [["P1", "0", "0.00000001", "0.00000002"], ["P2", "100", "-99.99999999", "0.00000001"]]
NEGATIFSIZ = [["N1", "0", "50", "55"], ["N2", "-0", "40", "50"], ["N3", "50", "0", "-0"]]
YARIM = [["X", "0", "0.00000002", "2" + "0" * 24 + ".00000001"]]
ASIM = [["X", "0", "0.00000001", ON24 + ".00000001"]]
ZINCIR32 = [["C1", "1", "0", ON16], ["C2", "1", "0", ON16]]
HUCRE = [["L1", N, "0", N], ["L2", "1.00000001", "-0.00000001", "1.5"], ["L3", N, N, N]]
YARI = [["T1", "400", "0", "450"], ["T2", "450", "150", "480"], ["T3", "480", "-300", "199"],
        ["T4", "199", "0", "201"]]
EKSI_SIFIR = [["S1", "1000", "0", "999"], ["S2", "999", "1", "1000"], ["S3", "1000", "0", "996"],
              ["S4", "1000", "0", "1001"], ["S5", "200", "0", "199"]]
YUVARLAMASIZ = [["U1", "1000", "0", "1004"], ["U2", "500", "0", "502"], ["U3", "250", "0", "251"]]
KAYIP = [["K1", "500", "0", "0"], ["K2", "0", "300", "360"], ["K3", "360", "-60", "330"]]
SIRA = [["2026-03", "10", "0", "11"], ["2026-01", "50", "0", "60"], ["2026-02", "7", "3", "5"]]
BICIM = [["F1", "007", "-0", "007.700"], ["F2", "0100.00", "-000.5", "99.50"], ["F3", "0.0", "10.000", "12"]]
ESIT_SUT = [" ", "bas", "Bas", "akis", "son"]
ESIT = [[" a", "x", "100", "20", "132"], ["a", "", "200", "0", "150"], ["A", "1e3", "10", "0", "10"]]
TABAN = [["D1", "100", "0", "110"], ["D2", "110", "0", "121"]]
ARTI = lambda satir: T(TABAN + [satir])  # noqa: E731

VEKTORLER = [
    # bölümler
    {"id": "chained-periods", "case": "typical", "covers": ["chained-periods", "unchecked-columns"],
     "oracle": "chained-periods", "input": G(T(ZINCIR, ZINCIR_SUT), 4),
     "expected": SONUC(EK(ZINCIR, ["0.0300", "-0.0200", "0.0400", "0.0500"],
                          ["0.0300", "0.0094", "0.0498", "0.1023"]), ZINCIR_SUT)},
    {"id": "single-period", "case": "typical", "covers": ["single-period"], "oracle": "single-period",
     "input": G(T(TEK), 6), "expected": SONUC(EK(TEK, ["0.033333"], ["0.033333"]))},
    {"id": "zero-flows", "case": "typical", "covers": ["half-up-tie", "zero-flows"], "oracle": "zero-flows",
     "input": G(T(AKISSIZ), 3),
     "expected": SONUC(EK(AKISSIZ, ["0.050", "-0.100", "0.100"], ["0.050", "-0.055", "0.040"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "negative-zero"],
     "oracle": "decimals-range", "input": G(T(SIFIR), 0),
     "expected": SONUC(EK(SIFIR, ["1", "-1", "-1", "1"], ["1", "0", "-1", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(T(SEKIZ), 8),
     "expected": SONUC(EK(SEKIZ, ["0.33333333", "-0.14285714", "0.22222222"],
                          ["0.33333333", "0.14285714", "0.39682540"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(TABAN), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(TABAN), -1)},
    {"id": "pool-minimum", "case": "boundary", "covers": ["pool-positive"], "oracle": "pool-positive",
     "input": G(T(HAVUZ), 2), "expected": SONUC(EK(HAVUZ, ["1.00", "0.00"], ["1.00", "1.00"]))},
    {"id": "pool-zero", "case": "invalid", "covers": ["pool-positive"], "oracle": "sozlesme",
     "input": G(ARTI(["D3", "100", "-100", "5"]), 2)},
    {"id": "nonnegative-zero", "case": "boundary", "covers": ["nonnegative-values", "total-loss"],
     "oracle": "nonnegative-values", "input": G(T(NEGATIFSIZ), 2),
     "expected": SONUC(EK(NEGATIFSIZ, ["0.10", "0.25", "-1.00"], ["0.10", "0.38", "-1.00"]))},
    {"id": "begin-negative", "case": "invalid", "covers": ["nonnegative-values"], "oracle": "sozlesme",
     "input": G(ARTI(["D3", "-0.00000001", "10", "10"]), 2)},
    {"id": "end-negative", "case": "invalid", "covers": ["nonnegative-values"], "oracle": "sozlesme",
     "input": G(ARTI(["D3", "121", "0", "-0.00000001"]), 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(YARIM), 1), "expected": SONUC(EK(YARIM, [N + ".5"], [N + ".5"]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(T(YARIM), 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(ASIM), 0)},
    {"id": "cumulative-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(ZINCIR32), 0),
     "expected": SONUC(EK(ZINCIR32, ["9" * 16, "9" * 16], ["9" * 16, N]))},
    {"id": "cumulative-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(ZINCIR32 + [["C3", "1", "0", "10"]]), 0)},
    {"id": "cell-digit-limits", "case": "boundary", "covers": ["cell-digit-limits"], "oracle": "cell-digit-limits",
     "input": G(T(HUCRE), 2), "expected": SONUC(EK(HUCRE, ["0.00", "0.50", "-0.50"], ["0.00", "0.50", "-0.25"]))},
    {"id": "cell-integer-digits-over", "case": "invalid", "covers": ["cell-digit-limits"], "oracle": "sozlesme",
     "input": G(ARTI(["D3", "1" + "0" * 32, "0", "121"]), 2)},
    {"id": "cell-fraction-digits-over", "case": "invalid", "covers": ["cell-digit-limits"], "oracle": "sozlesme",
     "input": G(ARTI(["D3", "121", "0", "1.000000001"]), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T([]), 3), "expected": SONUC([])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": G(T([]), 9)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(YARI), 2),
     "expected": SONUC(EK(YARI, ["0.13", "-0.20", "0.11", "0.01"], ["0.13", "-0.10", "-0.01", "0.01"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": G(T(EKSI_SIFIR), 2),
     "expected": SONUC(EK(EKSI_SIFIR, ["0.00", "0.00", "0.00", "0.00", "-0.01"],
                          ["0.00", "0.00", "0.00", "0.00", "-0.01"]))},
    {"id": "unrounded-chain", "case": "edge", "covers": ["unrounded-chain"], "oracle": "unrounded-chain",
     "input": G(T(YUVARLAMASIZ), 2),
     "expected": SONUC(EK(YUVARLAMASIZ, ["0.00", "0.00", "0.00"], ["0.00", "0.01", "0.01"]))},
    {"id": "total-loss", "case": "edge", "covers": ["total-loss"], "oracle": "total-loss",
     "input": G(T(KAYIP), 3),
     "expected": SONUC(EK(KAYIP, ["-1.000", "0.200", "0.100"], ["-1.000", "-1.000", "-1.000"]))},
    {"id": "order-and-continuity", "case": "edge", "covers": ["no-continuity", "table-order"],
     "oracle": "order-and-continuity", "input": G(T(SIRA), 2),
     "expected": SONUC(EK(SIRA, ["0.10", "0.20", "-0.50"], ["0.10", "0.32", "-0.34"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": G(T(BICIM), 2),
     "expected": SONUC(EK(BICIM, ["0.10", "0.00", "0.20"], ["0.10", "0.10", "0.32"]))},
    {"id": "exact-equality", "case": "edge", "covers": ["exact-equality", "half-up-tie", "unchecked-columns"],
     "oracle": "exact-equality", "input": G(T(ESIT, ESIT_SUT), 1, per=" ", b="Bas", r="r", c="R"),
     "expected": {"table": {"columns": ESIT_SUT + ["r", "R"],
                            "rows": EK(ESIT, ["0.1", "-0.3", "0.0"], ["0.1", "-0.2", "-0.2"])}}},
    # önkoşullar ve şema
    {"id": "end-empty", "case": "invalid", "oracle": "sozlesme", "input": G(ARTI(["D3", "121", "0", ""]), 2)},
    {"id": "flow-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": G(ARTI(["D3", "121", "+5", "130"]), 2)},
    {"id": "period-id-empty", "case": "invalid", "oracle": "sozlesme",
     "input": G(ARTI(["", "121", "0", "130"]), 2)},
    {"id": "period-id-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": G(ARTI(["D1", "121", "0", "130"]), 2)},
    {"id": "return-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T([s + ["x"] for s in TABAN], ["donem", "bas", "akis", "son", "not"]), 2, r="not")},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme", "input": G(T(TABAN), 2, c="r")},
    {"id": "begin-end-same", "case": "invalid", "oracle": "sozlesme", "input": G(T(TABAN), 2, b="son")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": G(T(TABAN), 2, a="Akis")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(TABAN), 2), "annualize": False}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": G(ARTI(["D3", "121", "0"]), 2)},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": G(ARTI(["D3", "121", "0", 130]), 2)},
]
