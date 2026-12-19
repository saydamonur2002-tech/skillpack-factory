from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "route-nearest-neighbor"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Order planar collection points from a given start with the nearest neighbour heuristic (exact squared "
            "distances, ties by row order) and append sequence, leg and cumulative distance to the shared table.")
GOVDE = (
    "Düzlem koordinatlı toplama noktalarını verilen başlangıç noktasından en yakın komşu sezgiseliyle ziyaret "
    "sırasına dizer ve her satıra `sequence`, `leg_distance`, `cumulative_distance` ekler. Kaynak: gezgin satıcı "
    "problemi için en yakın komşu sezgiseli (Rosenkrantz, Stearns ve Lewis, SIAM J. Computing 6(3), 1977) ve "
    "Öklid uzaklığı. Sonuç OPTİMAL rota değildir; iyileştirme (2-opt), kapasite, zaman penceresi ve yol ağı "
    "kapsam dışıdır; uzaklık düz çizgidir.\n\n"
    "Girdi: `table`, `id_column`, `x_column`, `y_column` (üç ad birbirinden farklı), `start_id` (metin), "
    "`return_to_start` (isteğe bağlı bool, yoksa `false`), `decimals` (0–8 tam sayı); başka alan yoktur.\n\n"
    "- Sütun adları ve kimlikler birebir dizgi eşitliğiyle bulunur: harf duyarlı, kırpma ve Unicode "
    "normalleştirmesi yok. Adı geçen üç sütun tabloda olmalı; `sequence`, `leg_distance`, `cumulative_distance` "
    "adlı sütun tabloda olmamalıdır.\n"
    "- Bir satır = bir nokta; tablo 1–500 satır. Kimlik hücresi boş olamaz, kimlikler benzersizdir; `start_id` "
    "bir kimliğe birebir eşittir ve herhangi bir satırı gösterebilir.\n"
    "- x ve y ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, `-0` sıfırdır), düzlem "
    "koordinatıdır (metre), −1000000000 ≤ x, y ≤ 1000000000. Aynı koordinatlı noktalar geçerlidir. Adı geçmeyen "
    "sütunlar denetlenmez.\n"
    "- Hesap: kare uzaklık `D = (x₂ − x₁)² + (y₂ − y₁)²` kesin hesaplanır. Mevcut noktadan ziyaret edilmemiş "
    "noktalar arasında `D` değeri en küçük olan seçilir; eşitlikte girdi satır sırası önce olan. Karşılaştırma "
    "yalnız kesin `D` ile yapılır. `return_to_start` `true` ise son noktadan başlangıca dönüş bacağı eklenir.\n"
    "- Bacak `√D` (ilk satırda 0); kümülatif uzaklık bacakların KESİN toplamıdır, yuvarlanmış bacakların toplamı "
    "değildir. Her değer matematiksel değerinin `decimals` kesir basamağına `half_up` yuvarlanmışıdır (kayan "
    "nokta yok; Decimal ile mutlak hata < 1e-40, 30 basamağa `half_even` ara değer, sonra `half_up`) ve tam "
    "`decimals` basamakla yazılır; `decimals` 0 ise nokta yazılmaz; eksi işaret ve üs yok.\n"
    "- Çıkış: girdi sütunları girdi sırasıyla, ardından `sequence`, `leg_distance`, `cumulative_distance`; satırlar "
    "ziyaret sırasıyla (n satır; dönüşte n + 1'inci satır başlangıç satırının kopyası). Girdi hücreleri birebir "
    "kopyalanır (`007.5`, `-0` olduğu gibi). `sequence` 1'den başlayan tam sayı metnidir.\n\n"
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "x_column", "y_column", "start_id", "decimals"],
    "description": "Nokta tablosu, kimlik ve koordinat sütunlarının adları, başlangıç kimliği, dönüş seçeneği ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "x_column": SUTUN_ADI, "y_column": SUTUN_ADI,
        "start_id": {"type": "string"}, "return_to_start": {"type": "boolean"},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["open-route", "return-to-start"]
SINIRLAR = ["coordinate-range", "decimals-range", "fraction-digits-max", "row-count"]
UCLAR = ["cell-copy", "cumulative-exact-sum", "duplicate-coordinates", "exact-comparison", "exact-match",
         "greedy-not-optimal", "half-up-tie", "not-a-tie", "start-anywhere", "tie-row-order", "unnamed-columns"]
KAPSAM = {
    "open-route": "Dönüşsüz rota: depo ve beş toplama noktası, metre koordinatlar, 2 kesir basamağı.",
    "return-to-start": "Başlangıca dönüş: n + 1'inci satır başlangıç satırının kopyası, sırası n + 1; tek satırda "
                       "dönüş bacağı 0.",
    "row-count": "1 satır (dönüşlü ve dönüşsüz) ve 500 satır geçerli; satırsız tablo ve 501 satır INVALID_INPUT.",
    "coordinate-range": "x, y = ±1000000000 köşeleri ve en uzun bacak 2√2·10⁹ geçerli; 1000000000.00000001 ve "
                        "-1000000000.00000001 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yazılmaz) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı koordinat (0.00000001) kesin işlenir; 9 kesir basamağı "
                           "INVALID_INPUT.",
    "tie-row-order": "Eşit kesin `D` değerinde girdi satır sırası önce olan seçilir (aradaki başlangıç satırı "
                     "fark etmez).",
    "exact-comparison": "`D` 1.9999999932878736 olan nokta `D` 2 olan önceki satırın önüne geçer; iki uzaklık 8 "
                        "basamakta bile 1.41421356 yazılır.",
    "not-a-tie": "İrrasyonel bacaklar yarıya çok yakın: 0.125 + 4·10⁻¹⁶ → 0.13, 0.37499999013… → 0.37.",
    "half-up-tie": "Rasyonel tam yarı bacak ve kümülatif `half_up`: 0.125 → 0.13, 0.375 → 0.38, 2.5 → 3.",
    "cumulative-exact-sum": "Kümülatif uzaklık kesin toplamın yuvarlanmışıdır, yuvarlanmış bacakların toplamı "
                            "değil (ör. 2573.3 ≠ 2573.4, 0.87 ≠ 0.88).",
    "duplicate-coordinates": "Başlangıçla ve birbiriyle aynı koordinatlı noktalar (`5`/`5.0`, `5`/`05`): bacak 0, "
                             "eşitlik satır sırasıyla.",
    "exact-match": "Kimlikler `A1`, `a1`, `A1 `, ` ` ayrı; `start_id` birebir; sütun adı ` ` ve `X` (tabloda `x` "
                   "de var) birebir; `Sequence` sütunu yasak değil.",
    "greedy-not-optimal": "Doğru üzerinde açgözlü sıra 8 birim, en kısa açık rota 7 birim; beklenen açgözlü "
                          "sıradır.",
    "start-anywhere": "Başlangıç ilk satır değil (ortada ya da 250. satırda); satırlar ziyaret sırasıyla yazılır.",
    "cell-copy": "Girdi hücreleri birebir kopyalanır: `-0`, `-0.150`, `-01000000000`, `5.0`, `05` normalleştirilmez.",
    "unnamed-columns": "Adı geçmeyen sütunların boş ya da ondalık olmayan hücreleri denetlenmez ve aynen aktarılır.",
}
ORNEK_GECERLI = "open-route-depot"
ORNEK_GECERSIZ = "duplicate-id"
OGRETI = ("En yakın komşu sezgiseli açgözlüdür: her adımda mevcut noktaya kesin kare uzaklığı en küçük ziyaret "
          "edilmemiş nokta seçilir, eşitlikte girdi satır sırası karar verir; sonuç en kısa rota olmak zorunda "
          "değildir. Karşılaştırma kesin `D` ile, yazım ise her değerin kendi kesin değerinin `half_up` "
          "yuvarlanmasıyla yapılır; kümülatif sütun yuvarlanmış bacakların toplamı değildir.")
KAYNAK = ("Sezgisel: Rosenkrantz, Stearns, Lewis, \"An Analysis of Several Heuristics for the Traveling Salesman "
          "Problem\", SIAM J. Computing 6(3), 1977 (en yakın komşu). Uzaklık: Öklid uzaklığı. Ziyaret sıraları "
          "beceri koşusundan önce elle, her adımda kesin kare uzaklıklar karşılaştırılarak bulundu; karekökler ve "
          "yuvarlamalar yalnız aritmetik denetimi için 150 basamaklı `decimal.Decimal` ile denetlendi (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her adımda mevcut noktadan ziyaret edilmemiş her noktaya kesin kare uzaklık
D = dx² + dy² yazıldı, en küçük seçildi (eşitlikte girdi satır sırası önce olan). Bacak √D; kümülatif bacakların
kesin toplamı. Karekökler 150 basamaklı Decimal ile denetlendi; yuvarlama `decimals` basamağına `half_up`.
Satır gösterimi: kimlik sequence leg cumulative.

Varsayımlar ve notlar (sözleşmenin sessiz ya da test dışı bıraktığı noktalar):
- Kümülatif değerin yarım noktaya 1e-30'dan yakın olduğu irrasyonel durumlar sözleşme gereği sınanmaz; bu
  vektörlerdeki bütün irrasyonel kümülatifler yarım noktalardan 1e-9'dan uzaktır.
- `decimals` için JSON `2.0` geçersiz olmalıdır, ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi
  geçerli hâle gelir; bu yüzden vektör yazılmadı. `"2"` ve `true` şemaya uymaz.
- `start_id` `""` sözleşmeye göre hiçbir kimliğe eşit olamaz (boş kimlik yasak); ayrı vektör yazılmadı.

## open-route
Satırlar (girdi sırası): K1 (1500, 1200), DEPO (1200, 800), K2 (2100, 800), K3 (1700, 1700), K4 (600, 950.5),
K5 (1250.25, 1900). Başlangıç DEPO, dönüş yok, decimals 2.
DEPO'dan: K1 300²+400² = 250000; K2 900² = 810000; K3 500²+900² = 1060000; K4 600²+150.5² = 382650.25;
K5 50.25²+1100² = 1212525.0625 → K1, bacak 500.
K1'den: K2 600²+400² = 520000; K3 200²+500² = 290000; K4 900²+249.5² = 872250.25; K5 249.75²+700² =
552375.0625 → K3, bacak √290000 = 538.516480713450403…
K3'ten: K2 400²+900² = 970000; K4 1100²+749.5² = 1771750.25; K5 449.75²+200² = 242275.0625 → K5, bacak
√242275.0625 = 492.214447674994603…
K5'ten: K2 849.75²+1100² = 1932075.0625; K4 650.25²+949.5² = 1324375.3125 → K4, bacak 1150.815064421734097…
K4'ten K2: 1500²+150.5² = 2272650.25 → bacak 1507.531177123710433…
Kümülatif kesin: 0, 500, 1038.516480713450403…, 1530.730928388445006…, 2681.545992810179103…,
4189.077169933889536….
Satırlar: DEPO 1 0.00 0.00; K1 2 500.00 500.00; K3 3 538.52 1038.52; K5 4 492.21 1530.73; K4 5 1150.82 2681.55;
K2 6 1507.53 4189.08.

## return-to-start
Satırlar: A (-350, 120), B (410.75, -95), Z (0, 0), C (-120, -480), E (250, 300). Başlangıç Z (3. satır),
dönüş var, decimals 1.
Z'den: A 350²+120² = 136900; B 410.75²+95² = 177740.5625; C 120²+480² = 244800; E 250²+300² = 152500 → A,
bacak 370.
A'dan: B 760.75²+215² = 624965.5625; C 230²+600² = 412900; E 600²+180² = 392400 → E, bacak √392400 =
626.418390534633010…
E'den: B 160.75²+395² = 181865.5625; C 370²+780² = 745300 → B, bacak 426.456987866302877…
B'den C: 530.75²+385² = 429920.5625 → bacak 655.683279106612570…
Dönüş C → Z: 244800 → bacak 494.772675074119265…
Kümülatif kesin: 0, 370, 996.418390534633010…, 1422.875378400935888…, 2078.558657507548458…,
2573.331332581667724….
Satırlar: Z 1 0.0 0.0; A 2 370.0 370.0; E 3 626.4 996.4; B 4 426.5 1422.9; C 5 655.7 2078.6; Z 6 494.8 2573.3.
Yuvarlanmış bacakların toplamı 2573.4 olurdu.

## start-anywhere
Sözleşme Örnek 2: P2 (2, 2), P0 (0, 0), P1 (1, 1); başlangıç P0 (2. satır), dönüş, decimals 0. P0'dan P2 8, P1 2
→ P1 (√2). P1'den P2: 2 → √2. Dönüş P2 → P0: 8 → √8 = 2.828427124746190…. Kümülatif 0, 1.414213562373095…,
2.828427124746190…, 5.656854249492380… → 0, 1, 3, 6. Bacaklar 0, 1, 1, 3 (toplamları 5 olurdu). `not`
sütunundaki boş hücre aynen aktarılır.
Satırlar: P0 1 0 0; P1 2 1 1; P2 3 1 3; P0 4 3 6.

## tie-row-order
Sözleşme Örnek 1: D (0, 0), C (0, 5), A (3, 4), B (6, 0); başlangıç D, decimals 2. D'den C 25, A 9+16 = 25 eşit,
B 36 → C (girdide önce). C'den A 9+1 = 10, B 36+25 = 61 → A (√10 = 3.162277660168379…). A'dan B 9+16 = 25 →
5. Kümülatif 0, 5, 8.162277660168379…, 13.162277660168379….
Satırlar: D 1 0.00 0.00; C 2 5.00 5.00; A 3 3.16 8.16; B 4 5.00 13.16.

## cell-copy
Sözleşme Örnek 3: S (-0, 0), T (-0.15, -0.20), U (-0.150, -0.2), V (0.6, 0.8); başlangıç S, decimals 1.
S'den T 0.0225+0.04 = 0.0625, U 0.0625 (eşit), V 0.36+0.64 = 1 → T (önce). T'den U 0 → bacak 0. U'dan V
0.75²+1² = 1.5625 → 1.25. Bacaklar 0, 0.25 → 0.3 (tam yarı, yukarı), 0, 1.25 → 1.3. Kümülatif 0, 0.25, 0.25,
1.5 → 0.0, 0.3, 0.3, 1.5 (yuvarlanmış bacakların toplamı 1.6 olurdu). Hücreler `-0`, `-0.20`, `-0.150` aynen.
Satırlar: S 1 0.0 0.0; T 2 0.3 0.3; U 3 0.0 0.3; V 4 1.3 1.5.

## row-count
Tek satır TEK (12.5, -7), decimals 2, dönüş yok: TEK 1 0.00 0.00.
Aynı satır, decimals 0, dönüş var: TEK 1 0 0; TEK 2 0 0 (başlangıçtan kendisine bacak 0).
500 satır: P001…P500, Pk = (k, 0), başlangıç P250, decimals 1. P250'den x = 249 ve x = 251 ikisi de D = 1; P249
(248. satır) P251'den (250. satır) önce → P249. x = k (k < 250) noktasından k − 1 her zaman D = 1, P251 ise
D = (251 − k)² ≥ 4 → aşağı doğru P001'e kadar. P001'den kalanlar P251…P500; en yakın P251, D = 250² → bacak
250. Sonra P252…P500 bacak 1.
Satırlar: P250 1 0.0 0.0; P(250 − j) j+1 1.0 j.0 (j = 1…249, son P001 250 1.0 249.0); P251 251 250.0 499.0;
P(250 + j) 250+j 1.0 (498 + j).0 (j = 2…250, son P500 500 1.0 748.0).
Geçersiz: satırsız tablo; P001…P501 (501 satır).

## coordinate-range
Köşeler, girdi sırası A (1000000000, 1000000000), B (-1000000000, -1000000000), C (1000000000, -1000000000),
E (-1000000000, 1000000000); başlangıç A, dönüş, decimals 0.
A'dan: B (2·10⁹)²·2 = 8·10¹⁸; C 4·10¹⁸; E 4·10¹⁸ → C ile E eşit, C önce → C, bacak 2000000000.
C'den: B 4·10¹⁸, E 8·10¹⁸ → B, bacak 2000000000. B'den E 4·10¹⁸ → 2000000000. Dönüş E → A 4·10¹⁸ →
2000000000. Kümülatif 0, 2000000000, 4000000000, 6000000000, 8000000000.
En uzun bacak: A (1000000000, 1000000000), B (`-1000000000.00000000`, `-01000000000`); başlangıç A, dönüş,
decimals 8. D = 8·10¹⁸ → √8·10⁹ = 2828427124.746190097603377… → 8 basamak: 9. basamak 7 → 2828427124.74619010.
Dönüş aynı. Kümülatif 5656854249.492380195206754… → 9. basamak 5 sonrası 2… → 5656854249.49238020.
B'nin hücreleri aynen yazılır.
Satırlar: A 1 0.00000000 0.00000000; B 2 2828427124.74619010 2828427124.74619010; A 3 2828427124.74619010
5656854249.49238020.
Geçersiz: x `1000000000.00000001`; y `-1000000000.00000001`.

## decimals-range
decimals 8: O (0, 0), A (1, 1), B (2, 2.5), C (0, 3); başlangıç O. O'dan A 2, B 10.25, C 9 → A (√2 =
1.414213562|373…). A'dan B 1+2.25 = 3.25, C 1+4 = 5 → B (√3.25 = 1.802775637|731…). B'den C 4+0.25 = 4.25 →
√4.25 = 2.061552812|808…. Kümülatif 3.216989200|105…, 5.278542012|913….
Satırlar: O 1 0.00000000 0.00000000; A 2 1.41421356 1.41421356; B 3 1.80277564 3.21698920; C 4 2.06155281
5.27854201.
decimals 0 için half-up-tie (tamsayı) ve row-count vektörleri. Geçersiz: decimals 9 ve -1.

## fraction-digits-max
O (0, 0), A (0.00000001, 0), B (0, 0.00000002); başlangıç O, decimals 8. O'dan A 10⁻¹⁶, B 4·10⁻¹⁶ → A, bacak
0.00000001. A'dan B 10⁻¹⁶ + 4·10⁻¹⁶ = 5·10⁻¹⁶ → √5·10⁻⁸ = 0.0000000223606… → 0.00000002. Kümülatif
0.0000000323606… → 0.00000003.
Satırlar: O 1 0.00000000 0.00000000; A 2 0.00000001 0.00000001; B 3 0.00000002 0.00000003.
Geçersiz: x `0.000000001` (9 kesir basamağı).

## exact-comparison
O (0, 0), Q1 (1, 1), Q2 (0, 1.41421356), Q3 (1.41421357, 0); başlangıç O, decimals 2.
O'dan: Q1 2; Q2 1.41421356² = 1.9999999932878736; Q3 1.41421357² = 2.0000000215721449 → Q2 (Q1 satırda önce
olsa da kesin D küçük; √2 ile 1.41421356 8 basamakta bile aynı yazılır). Bacak 1.41421356.
Q2'den: Q1 1 + 0.41421356² = 1.1715728732878736; Q3 1.41421357² + 1.41421356² = 4.0000000148600185 → Q1, bacak
√1.1715728732878736 = 1.082392199384249….
Q1'den Q3: 0.41421357² + 1 = 1.1715728815721449 → bacak 1.082392203211084….
Kümülatif 0, 1.41421356, 2.496605759384249…, 3.578997962595333….
Satırlar: O 1 0.00 0.00; Q2 2 1.41 1.41; Q1 3 1.08 2.50; Q3 4 1.08 3.58 (yuvarlanmış bacak toplamı 2.49 olurdu).

## not-a-tie
S (0, 0), A (0.125, 0.00000001), B (0.49999999, 0.00001), C (0.49999999, 0.37501); başlangıç S, decimals 2.
S'den: A 0.015625 + 10⁻¹⁶ = 0.0156250000000001; B 0.2499999901000001; C 0.3906324901000001 → A, bacak
0.1250000000000003999… (yarının 4·10⁻¹⁶ üstü) → 0.13.
A'dan: B 0.37499999² + 0.00000999² = 0.1406249925998002; C 0.37499999² + 0.37500999² = 0.2812574850998002 → B,
bacak 0.374999990133066… (yarının altı) → 0.37.
B'den C: 0² + 0.375² = 0.140625 → bacak 0.375 (tam yarı) → 0.38.
Kümülatif kesin: 0, 0.1250000000000003999…, 0.499999990133067…, 0.874999990133067… → 0.00, 0.13, 0.50, 0.87
(yuvarlanmış bacak toplamı 0.88 olurdu).
Satırlar: S 1 0.00 0.00; A 2 0.13 0.13; B 3 0.37 0.50; C 4 0.38 0.87.

## half-up-tie
decimals 2: S (0, 0), A (0.075, 0.1), B (0.075, 0.475); başlangıç S. S'den A 0.005625+0.01 = 0.015625, B
0.005625+0.225625 = 0.23125 → A, bacak 0.125 → 0.13. A'dan B 0.375² = 0.140625 → 0.375 → 0.38. Kümülatif 0.125
→ 0.13, 0.5 → 0.50 (yuvarlanmış bacak toplamı 0.51 olurdu).
Satırlar: S 1 0.00 0.00; A 2 0.13 0.13; B 3 0.38 0.50.
decimals 0, dönüş: S (0, 0), A (1.5, 2), B (1.5, 3.5). S'den A 2.25+4 = 6.25, B 2.25+12.25 = 14.5 → A, bacak 2.5
→ 3. A'dan B 1.5² = 2.25 → 1.5 → 2. Dönüş B → S 14.5 → √14.5 = 3.807886552931954… → 4. Kümülatif 2.5 → 3, 4 → 4,
7.807886552931954… → 8.
Satırlar: S 1 0 0; A 2 3 3; B 3 2 4; S 4 4 8.

## exact-match
Sütunlar ` `, `X`, `x`, `Y`, `Sequence`; id_column ` `, x_column `X`, y_column `Y`. `x` sütunundaki `abc`, boş,
`3,5`, `-` denetlenmez; `Sequence` yasak ad değildir (harf duyarlı). Satırlar: `A1` (0, 0), `a1` (3, 0), `A1 `
(3, 4), ` ` (0, 4). Başlangıç `a1`, decimals 1.
`a1`'den: `A1` 9, `A1 ` 16, ` ` 9+16 = 25 → `A1`, bacak 3. `A1`'den: `A1 ` 25, ` ` 16 → ` `, bacak 4. ` `'den
`A1 `: 9 → bacak 3. Kümülatif 0, 3, 7, 10.
Satırlar: a1 1 0.0 0.0; A1 2 3.0 3.0; ` ` 3 4.0 7.0; `A1 ` 4 3.0 10.0.
Geçersiz: yalnız `a1` varken `start_id` `A1`; tabloda `x` varken `x_column` `X`.

## greedy-not-optimal
S (0, 0), A (1, 0), B (-2, 0), C (3, 0); başlangıç S, decimals 0. S'den A 1, B 4, C 9 → A. A'dan B 9, C 4 → C.
C'den B 25 → 5. Kümülatif 0, 1, 3, 8. (S → B → A → C açık rotası 2 + 3 + 2 = 7 daha kısa; sezgisel onu
vermez.)
Satırlar: S 1 0 0; A 2 1 1; C 3 2 3; B 4 5 8.

## duplicate-coordinates
A (5, 5), S (5, 5), B (`5.0`, `05`), C (6, 5); başlangıç S (2. satır), dönüş, decimals 2. S'den A 0, B 0, C 1 → A
(önce), bacak 0. A'dan B 0, C 1 → B, bacak 0. B'den C 1 → 1. Dönüş C → S 1 → 1. Kümülatif 0, 0, 0, 1, 2.
Satırlar: S 1 0.00 0.00; A 2 0.00 0.00; B 3 0.00 0.00; C 4 1.00 1.00; S 5 1.00 2.00. B'nin hücreleri `5.0`, `05`
aynen.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
XYZ = ["id", "x", "y"]
EKS = ["sequence", "leg_distance", "cumulative_distance"]


def R(satirlar, baslangic, ondalik, donus=None, sutunlar=XYZ, kimlik="id", x="x", y="y"):
    girdi = {"table": T(sutunlar, [list(s) for s in satirlar]), "id_column": kimlik, "x_column": x,
             "y_column": y, "start_id": baslangic, "decimals": ondalik}
    if donus is not None:
        girdi["return_to_start"] = donus
    return girdi


def SONUC(satirlar, cikis, sutunlar=XYZ):
    """cikis: [(satır_indisi, sequence, leg, cum)] elle bulunan ziyaret sırasıyla."""
    return {"table": T(sutunlar + EKS, [list(satirlar[i]) + [s, l, c] for i, s, l, c in cikis])}


DEPO = [["K1", "1500", "1200"], ["DEPO", "1200", "800"], ["K2", "2100", "800"], ["K3", "1700", "1700"],
        ["K4", "600", "950.5"], ["K5", "1250.25", "1900"]]
DONUS = [["A", "-350", "120"], ["B", "410.75", "-95"], ["Z", "0", "0"], ["C", "-120", "-480"], ["E", "250", "300"]]
ORNEK1 = [["D", "0", "0"], ["C", "0", "5"], ["A", "3", "4"], ["B", "6", "0"]]
ORNEK2_S = ["id", "x", "y", "not"]
ORNEK2 = [["P2", "2", "2", ""], ["P0", "0", "0", "depo"], ["P1", "1", "1", "a"]]
ORNEK3 = [["S", "-0", "0"], ["T", "-0.15", "-0.20"], ["U", "-0.150", "-0.2"], ["V", "0.6", "0.8"]]
TEK = [["TEK", "12.5", "-7"]]
CIZGI = [["P%03d" % k, str(k), "0"] for k in range(1, 501)]  # Pk = (k, 0), satır indisi k - 1
CIZGI_CIKIS = ([(249, "1", "0.0", "0.0")]
               + [(249 - j, str(j + 1), "1.0", "%d.0" % j) for j in range(1, 250)]
               + [(250, "251", "250.0", "499.0")]
               + [(249 + j, str(250 + j), "1.0", "%d.0" % (498 + j)) for j in range(2, 251)])
G = "1000000000"
KOSE = [["A", G, G], ["B", "-" + G, "-" + G], ["C", G, "-" + G], ["E", "-" + G, G]]
KOSEGEN = [["A", G, G], ["B", "-1000000000.00000000", "-01000000000"]]
SEKIZ = [["O", "0", "0"], ["A", "1", "1"], ["B", "2", "2.5"], ["C", "0", "3"]]
KESIR = [["O", "0", "0"], ["A", "0.00000001", "0"], ["B", "0", "0.00000002"]]
KESIN = [["O", "0", "0"], ["Q1", "1", "1"], ["Q2", "0", "1.41421356"], ["Q3", "1.41421357", "0"]]
YARIYA_YAKIN = [["S", "0", "0"], ["A", "0.125", "0.00000001"], ["B", "0.49999999", "0.00001"],
                ["C", "0.49999999", "0.37501"]]
YARI2 = [["S", "0", "0"], ["A", "0.075", "0.1"], ["B", "0.075", "0.475"]]
YARI0 = [["S", "0", "0"], ["A", "1.5", "2"], ["B", "1.5", "3.5"]]
ESLES_S = [" ", "X", "x", "Y", "Sequence"]
ESLES = [["A1", "0", "abc", "0", "s1"], ["a1", "3", "", "0", ""], ["A1 ", "3", "3,5", "4", "s3"],
         [" ", "0", "-", "4", "s4"]]
ACGOZLU = [["S", "0", "0"], ["A", "1", "0"], ["B", "-2", "0"], ["C", "3", "0"]]
AYNI = [["A", "5", "5"], ["S", "5", "5"], ["B", "5.0", "05"], ["C", "6", "5"]]
KUCUK = [["A", "0", "0"], ["B", "3", "4"]]

VEKTORLER = [
    {"id": "open-route-depot", "case": "typical", "covers": ["open-route"], "oracle": "open-route",
     "input": R(DEPO, "DEPO", 2),
     "expected": SONUC(DEPO, [(1, "1", "0.00", "0.00"), (0, "2", "500.00", "500.00"),
                              (3, "3", "538.52", "1038.52"), (5, "4", "492.21", "1530.73"),
                              (4, "5", "1150.82", "2681.55"), (2, "6", "1507.53", "4189.08")])},
    {"id": "contract-example-1", "case": "typical", "covers": ["open-route", "tie-row-order"],
     "oracle": "tie-row-order",
     "input": R(ORNEK1, "D", 2, sutunlar=["nokta", "x", "y"], kimlik="nokta"),
     "expected": SONUC(ORNEK1, [(0, "1", "0.00", "0.00"), (1, "2", "5.00", "5.00"), (2, "3", "3.16", "8.16"),
                                (3, "4", "5.00", "13.16")], sutunlar=["nokta", "x", "y"])},
    {"id": "return-to-start-mid", "case": "typical",
     "covers": ["cumulative-exact-sum", "return-to-start", "start-anywhere"], "oracle": "return-to-start",
     "input": R(DONUS, "Z", 1, True),
     "expected": SONUC(DONUS, [(2, "1", "0.0", "0.0"), (0, "2", "370.0", "370.0"), (4, "3", "626.4", "996.4"),
                               (1, "4", "426.5", "1422.9"), (3, "5", "655.7", "2078.6"),
                               (2, "6", "494.8", "2573.3")])},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["cumulative-exact-sum", "decimals-range", "return-to-start", "start-anywhere", "unnamed-columns"],
     "oracle": "start-anywhere",
     "input": R(ORNEK2, "P0", 0, True, sutunlar=ORNEK2_S),
     "expected": SONUC(ORNEK2, [(1, "1", "0", "0"), (2, "2", "1", "1"), (0, "3", "1", "3"), (1, "4", "3", "6")],
                       sutunlar=ORNEK2_S)},
    # sınırlar
    {"id": "rows-one", "case": "boundary", "covers": ["open-route", "row-count"], "oracle": "row-count",
     "input": R(TEK, "TEK", 2, False), "expected": SONUC(TEK, [(0, "1", "0.00", "0.00")])},
    {"id": "rows-one-return", "case": "boundary", "covers": ["decimals-range", "return-to-start", "row-count"],
     "oracle": "row-count", "input": R(TEK, "TEK", 0, True),
     "expected": SONUC(TEK, [(0, "1", "0", "0"), (0, "2", "0", "0")])},
    {"id": "rows-500", "case": "boundary", "covers": ["row-count", "start-anywhere", "tie-row-order"],
     "oracle": "row-count", "input": R(CIZGI, "P250", 1), "expected": SONUC(CIZGI, CIZGI_CIKIS)},
    {"id": "rows-zero", "case": "invalid", "covers": ["row-count"], "oracle": "sozlesme",
     "input": R([], "P001", 1)},
    {"id": "rows-501", "case": "invalid", "covers": ["row-count"], "oracle": "sozlesme",
     "input": R([["P%03d" % k, str(k), "0"] for k in range(1, 502)], "P250", 1)},
    {"id": "coordinate-corners", "case": "boundary",
     "covers": ["coordinate-range", "return-to-start", "tie-row-order"], "oracle": "coordinate-range",
     "input": R(KOSE, "A", 0, True),
     "expected": SONUC(KOSE, [(0, "1", "0", "0"), (2, "2", "2000000000", "2000000000"),
                              (1, "3", "2000000000", "4000000000"), (3, "4", "2000000000", "6000000000"),
                              (0, "5", "2000000000", "8000000000")])},
    {"id": "coordinate-diagonal-max", "case": "boundary", "covers": ["cell-copy", "coordinate-range",
                                                                      "decimals-range"],
     "oracle": "coordinate-range", "input": R(KOSEGEN, "A", 8, True),
     "expected": SONUC(KOSEGEN, [(0, "1", "0.00000000", "0.00000000"),
                                 (1, "2", "2828427124.74619010", "2828427124.74619010"),
                                 (0, "3", "2828427124.74619010", "5656854249.49238020")])},
    {"id": "x-over-max", "case": "invalid", "covers": ["coordinate-range"], "oracle": "sozlesme",
     "input": R([["A", "0", "0"], ["B", "1000000000.00000001", "0"]], "A", 2)},
    {"id": "y-under-min", "case": "invalid", "covers": ["coordinate-range"], "oracle": "sozlesme",
     "input": R([["A", "0", "-1000000000.00000001"], ["B", "0", "0"]], "B", 2)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": R(SEKIZ, "O", 8),
     "expected": SONUC(SEKIZ, [(0, "1", "0.00000000", "0.00000000"), (1, "2", "1.41421356", "1.41421356"),
                               (2, "3", "1.80277564", "3.21698920"), (3, "4", "2.06155281", "5.27854201")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": R(KUCUK, "A", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": R(KUCUK, "A", -1)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": R(KESIR, "O", 8),
     "expected": SONUC(KESIR, [(0, "1", "0.00000000", "0.00000000"), (1, "2", "0.00000001", "0.00000001"),
                               (2, "3", "0.00000002", "0.00000003")])},
    {"id": "x-fraction-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": R([["O", "0", "0"], ["A", "0.000000001", "0"]], "O", 8)},
    # uçlar
    {"id": "contract-example-3", "case": "edge",
     "covers": ["cell-copy", "cumulative-exact-sum", "duplicate-coordinates", "half-up-tie", "tie-row-order"],
     "oracle": "cell-copy", "input": R(ORNEK3, "S", 1, sutunlar=["k", "x", "y"], kimlik="k"),
     "expected": SONUC(ORNEK3, [(0, "1", "0.0", "0.0"), (1, "2", "0.3", "0.3"), (2, "3", "0.0", "0.3"),
                                (3, "4", "1.3", "1.5")], sutunlar=["k", "x", "y"])},
    {"id": "exact-comparison", "case": "edge", "covers": ["cumulative-exact-sum", "exact-comparison"],
     "oracle": "exact-comparison", "input": R(KESIN, "O", 2),
     "expected": SONUC(KESIN, [(0, "1", "0.00", "0.00"), (2, "2", "1.41", "1.41"), (1, "3", "1.08", "2.50"),
                               (3, "4", "1.08", "3.58")])},
    {"id": "not-a-tie", "case": "edge", "covers": ["cumulative-exact-sum", "half-up-tie", "not-a-tie"],
     "oracle": "not-a-tie", "input": R(YARIYA_YAKIN, "S", 2),
     "expected": SONUC(YARIYA_YAKIN, [(0, "1", "0.00", "0.00"), (1, "2", "0.13", "0.13"),
                                      (2, "3", "0.37", "0.50"), (3, "4", "0.38", "0.87")])},
    {"id": "half-up-tie", "case": "edge", "covers": ["cumulative-exact-sum", "half-up-tie"],
     "oracle": "half-up-tie", "input": R(YARI2, "S", 2, False),
     "expected": SONUC(YARI2, [(0, "1", "0.00", "0.00"), (1, "2", "0.13", "0.13"), (2, "3", "0.38", "0.50")])},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie", "return-to-start"],
     "oracle": "half-up-tie", "input": R(YARI0, "S", 0, True),
     "expected": SONUC(YARI0, [(0, "1", "0", "0"), (1, "2", "3", "3"), (2, "3", "2", "4"), (0, "4", "4", "8")])},
    {"id": "exact-match", "case": "edge", "covers": ["exact-match", "unnamed-columns"], "oracle": "exact-match",
     "input": R(ESLES, "a1", 1, sutunlar=ESLES_S, kimlik=" ", x="X", y="Y"),
     "expected": SONUC(ESLES, [(1, "1", "0.0", "0.0"), (0, "2", "3.0", "3.0"), (3, "3", "4.0", "7.0"),
                               (2, "4", "3.0", "10.0")], sutunlar=ESLES_S)},
    {"id": "greedy-not-optimal", "case": "edge", "covers": ["greedy-not-optimal"], "oracle": "greedy-not-optimal",
     "input": R(ACGOZLU, "S", 0),
     "expected": SONUC(ACGOZLU, [(0, "1", "0", "0"), (1, "2", "1", "1"), (3, "3", "2", "3"), (2, "4", "5", "8")])},
    {"id": "duplicate-coordinates", "case": "edge",
     "covers": ["cell-copy", "duplicate-coordinates", "return-to-start", "start-anywhere", "tie-row-order"],
     "oracle": "duplicate-coordinates", "input": R(AYNI, "S", 2, True),
     "expected": SONUC(AYNI, [(1, "1", "0.00", "0.00"), (0, "2", "0.00", "0.00"), (2, "3", "0.00", "0.00"),
                              (3, "4", "1.00", "1.00"), (1, "5", "1.00", "2.00")])},
    # önkoşullar ve şema
    {"id": "duplicate-id", "case": "invalid", "oracle": "sozlesme",
     "input": R([["A1", "0", "0"], ["B", "1", "1"], ["A1", "2", "2"]], "B", 2)},
    {"id": "empty-id", "case": "invalid", "oracle": "sozlesme",
     "input": R([["A", "0", "0"], ["", "1", "1"]], "A", 2)},
    {"id": "start-id-case", "case": "invalid", "covers": ["exact-match"], "oracle": "sozlesme",
     "input": R([["a1", "0", "0"], ["B", "1", "1"]], "A1", 2)},
    {"id": "start-id-number", "case": "invalid", "oracle": "sozlesme",
     "input": R([["1", "0", "0"], ["2", "1", "1"]], 1, 2)},
    {"id": "x-empty", "case": "invalid", "oracle": "sozlesme",
     "input": R([["A", "0", "0"], ["B", "", "1"]], "A", 2)},
    {"id": "x-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": R([["A", "0", "0"], ["B", " 3", "1"]], "A", 2)},
    {"id": "x-comma", "case": "invalid", "oracle": "sozlesme",
     "input": R([["A", "0", "0"], ["B", "3,5", "1"]], "A", 2)},
    {"id": "return-string", "case": "invalid", "oracle": "sozlesme", "input": R(KUCUK, "A", 2, "true")},
    {"id": "same-xy-column", "case": "invalid", "oracle": "sozlesme", "input": R(KUCUK, "A", 2, y="x")},
    {"id": "sequence-exists", "case": "invalid", "oracle": "sozlesme",
     "input": R([["A", "0", "0", "1"], ["B", "3", "4", "2"]], "A", 2, sutunlar=["id", "x", "y", "sequence"])},
    {"id": "cumulative-distance-exists", "case": "invalid", "oracle": "sozlesme",
     "input": R([["A", "0", "0", ""], ["B", "3", "4", ""]], "A", 2,
                sutunlar=["id", "x", "y", "cumulative_distance"])},
    {"id": "unknown-x-column", "case": "invalid", "covers": ["exact-match"], "oracle": "sozlesme",
     "input": R(KUCUK, "A", 2, x="X")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**R(KUCUK, "A", 2), "metric": "km"}},
    {"id": "missing-start-id", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in R(KUCUK, "A", 2).items() if k != "start_id"}},
]
