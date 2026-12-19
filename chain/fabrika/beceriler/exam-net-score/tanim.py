from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "exam-net-score"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the net (correct minus wrong divided by a penalty factor) and the score (base plus net times "
            "points per net) of each answer sheet exactly and append both, rounded half-up, as two new columns.")
GOVDE = (
    "Her satırda doğru ve yanlış sayısından neti, netten de puanı hesaplar ve iki yeni sütun olarak tablonun "
    "sonuna ekler: net = doğru − yanlış / k (\"k yanlış bir doğruyu götürür\"), puan = `base_score` + net × "
    "`points_per_net`. Bir satır bir sınav kâğıdıdır; satırlar bağımsızdır, birleştirme ya da tekilleştirme "
    "yapılmaz, satır sırası korunur. Resmî sınav sonucu ya da yerleştirme puanı değildir; katsayı, taban puan ve "
    "net başına puan istekte verilir.\n\n"
    "Girdi: `table`, `correct_column`, `wrong_column`, `wrong_per_correct`, isteğe bağlı `question_count`, "
    "`base_score`, `points_per_net`, `net_column`, `score_column`, `net_decimals`, `score_decimals`; başka alan "
    "yoktur.\n\n"
    "- Doğru ve yanlış hücreleri `^(0|[1-9][0-9]{0,31})$` desenine uyan tam sayı metnidir: `07`, `3.0`, `+3`, "
    "`-0`, boş ve boşluklu hücre geçersizdir.\n"
    "- `wrong_per_correct` (k) JSON tam sayı 1–10 ya da `null`; `null` götürüsüz hesaptır (net = doğru, yanlış "
    "sütunu yine doğrulanır). Alan verilmezse girdi geçersizdir.\n"
    "- `question_count` verilirse JSON tam sayı ≥ 1'dir ve doğru + yanlış > `question_count` olan tek satır "
    "girdiyi geçersiz yapar (eşitlik geçerli).\n"
    "- `base_score` ≥ 0, `points_per_net` > 0 ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; "
    "`-0` sıfırdır).\n"
    "- Net ve puan kesin kesirle hesaplanır; puan kesin netten hesaplanır, yuvarlanmış netten değil. Net ve puan "
    "eksi olabilir, kırpılmaz.\n"
    "- Net `net_decimals`, puan `score_decimals` (her biri 0–8) kesir basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam o basamakla yazılır; 0 basamakta nokta yazılmaz; `-0` yazılmaz. Yazılan değer 32 "
    "tam basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları aynen ve aynı sırada, ardından `net_column`, sonra `score_column`.\n\n"
    "Önkoşullar: sütun adları birebir ve harf duyarlı eşleşir, kırpılmaz; dört ad boş olmayan ve yalnız boşluk "
    "karakterinden oluşmayan metindir; `correct_column` ile `wrong_column` farklı ve tabloda var; `net_column` "
    "ile `score_column` farklı ve tabloda yok; her satır başlık genişliğinde. Satırsız tabloda yalnız iki ad "
    "eklenir, bütün parametreler yine doğrulanır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "correct_column", "wrong_column", "wrong_per_correct", "base_score", "points_per_net",
                 "net_column", "score_column", "net_decimals", "score_decimals"],
    "description": ("Kâğıt tablosu, doğru ve yanlış sütun adları, yanlış götürü katsayısı (ya da null), isteğe "
                    "bağlı soru sayısı, taban puan, net başına puan, iki yeni sütun adı ve iki kesir basamağı."),
    "properties": {
        "table": TABLO, "correct_column": SUTUN_ADI, "wrong_column": SUTUN_ADI,
        "net_column": SUTUN_ADI, "score_column": SUTUN_ADI,
        "wrong_per_correct": {"type": ["integer", "null"], "minimum": 1, "maximum": 10},
        "question_count": {"type": "integer", "minimum": 1},
        "base_score": {"type": "string", "pattern": ONDALIK},
        "points_per_net": {"type": "string", "pattern": ONDALIK},
        "net_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "score_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["no-penalty", "with-penalty"]
SINIRLAR = ["base-score-min", "count-cell-pattern", "decimals-range", "integer-digits-max", "no-rows",
            "points-per-net-min", "question-count-limit", "wrong-per-correct-range"]
UCLAR = ["decimal-forms", "exact-names", "exact-net-score", "half-up-tie", "negative-not-clipped", "negative-zero",
         "other-columns-untouched", "row-independence"]
KAPSAM = {
    "with-penalty": "k = 4, `question_count` 40: tam, kesirli ve sıfır net; doğru + yanlış = 40 olan kâğıt geçerli.",
    "no-penalty": "`wrong_per_correct` `null`: net = doğru; yanlış sütunu yine doğrulanır (`x` INVALID_INPUT).",
    "wrong-per-correct-range": "k = 1 ve k = 10 geçerli; 0, 11 ve alanın verilmemesi INVALID_INPUT.",
    "question-count-limit": "doğru + yanlış = `question_count` geçerli, bir fazlası INVALID_INPUT; `question_count` "
                            "1 geçerli, 0 INVALID_INPUT (satırsız tabloda da).",
    "decimals-range": "Basamak 0 (noktasız) ve 8 geçerli; `net_decimals` 9 (satırsız tabloda) ve "
                      "`score_decimals` -1 INVALID_INPUT.",
    "count-cell-pattern": "`0` ve 32 haneli sayı geçerli; 33 hane, `07`, `3.0`, boş hücre INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı puan geçerli; çarpımla ya da yukarı yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "base-score-min": "`base_score` `-0` (sıfır) geçerli; `-0.01` INVALID_INPUT.",
    "points-per-net-min": "`points_per_net` `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki ad eklenir, `rows` boş; `net_decimals` 9, bilinmeyen doğru sütunu ve "
               "`question_count` 0 yine INVALID_INPUT.",
    "exact-net-score": "Puan kesin netten: 28/3 ve 11/3 net `9.33` ve `3.67` yazılır, puan `68.00` ve `51.00` "
                       "(yuvarlanmış netten 67.99 ve 51.01 olurdu).",
    "half-up-tie": "Net ve puanda tam yarı sıfırdan uzağa: 2.5 → 3, -0.5 → -1, 1.25 → 1.3, -0.25 → -0.3.",
    "negative-zero": "Sıfıra yuvarlanan eksi net ve puan `0` ve `0.00` yazılır; -0.005 tam yarı `-0.01`.",
    "negative-not-clipped": "Eksi net ve eksi puan sıfıra kırpılmaz.",
    "row-independence": "Aynı öğrenci kodu iki satırda: birleştirilmez, satır sırası korunur.",
    "other-columns-untouched": "Doğru ve yanlış sütunları bitişik değil; adı geçmeyen sütunlardaki boş, boşluklu, "
                               "`-0`, `07` hücreleri denetlenmez ve aynen kopyalanır.",
    "exact-names": "Ad eşleşmesi harf duyarlı: `Dogru` sütunu yok sayılır, `net` varken `Net` eklenebilir; `DOGRU` "
                   "INVALID_INPUT.",
    "decimal-forms": "`base_score` `-0` ve `points_per_net` `002.0` sayısal değerleriyle (0 ve 2) kullanılır.",
}
ORNEK_GECERLI = "with-penalty"
ORNEK_GECERSIZ = "k-zero"
OGRETI = ("Net, yanlışların k'da biri doğrudan düşülerek kesin kesir olarak bulunur; puan bu kesin netten "
          "hesaplanır. İkisi ayrı ayrı ve yalnız sonda bir kez, tam yarıda sıfırdan uzağa yuvarlanır; bu yüzden "
          "yazılan net ile yazılan puan arasında yuvarlama farkı olabilir. Eksi net ve puan kırpılmaz. Soru sayısı "
          "verilirse yalnız denetim içindir.")
KAYNAK = ("Formül: çoktan seçmeli sınavlarda yaygın yanlış götürü hesabı, net = doğru − yanlış / k ve puan = taban "
          "+ net × net başına puan; sayısal olgu olarak kendi sözlerimizle, atıf bellekten (doğrulanmadı). ÖSYM, MEB "
          "ya da yayınevi belgelerinden metin ya da tablo alınmadı. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin net, kesin puan ve "
          "yarım yuvarlama karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin net (doğru − yanlış/k, kesir), sonra kesin puan (taban + kesin net × net başına puan),
sonra her biri kendi kesir basamağına yuvarlanır; kesilen kısım yarıyla karşılaştırılır, tam yarıda sıfırdan uzağa.
Sütunlar aksi yazılmadıkça ogrenci, dogru, yanlis; çıkış ogrenci, dogru, yanlis, net, puan.
N = 99999999999999999999999999999999 (32 dokuz) = 10^32 − 1.

Notlar (sözleşme açıkça söylemiyor ya da vektörle sınanmadı):
- `wrong_per_correct` `4.0` ve basamak alanları için `2.0` JSON değeriyle geçersiz vektör yazılmadı: vectors.json
  JCS ile yazıldığında `4.0` → `4`, `2.0` → `2` olur ve girdi geçerli hâle gelir.
- Netin 32 tam basamağı aşması bu girdi uzayında olanaksızdır: |net| ≤ max(doğru, yanlış/k) ≤ N. Bu yüzden
  32 basamak sınırı yalnız puanda sınandı.
- `question_count` için üst sınır yazılmamış; büyük `question_count` değeri sınanmadı.
- `question_count` denetimi k'dan bağımsız yazılmıştır; `null` k ile aşım vektörü yazılmadı (vektör sayısı).
- `wrong_per_correct` `"4"` ve `true`, `question_count` `"40"`, `true`, `null`, hücrede `+3`, `-0`, `" 3"`
  sözleşmede açıkça geçersizdir; vektör sayısı sınırı (40) yüzünden ayrı vektör yazılmadı.
- Python `str.isspace()` dışında kalan görünmez karakterlerden (ör. sıfır genişlikli boşluk) oluşan ad sınanmadı.

## with-penalty
k 4, taban 100, net başına 3, question_count 40, iki basamak alanı 2.
A-101 35, 4: net 35 − 1 = 34 → 34.00; puan 100 + 102 = 202 → 202.00.
A-102 20, 10: net 20 − 2.5 = 17.5 → 17.50; puan 100 + 52.5 = 152.5 → 152.50.
A-103 12, 7: net 12 − 1.75 = 10.25 → 10.25; puan 100 + 30.75 = 130.75.
A-104 0, 0: 0.00; 100.00.
A-105 25, 15: 25 + 15 = 40 = question_count (eşitlik geçerli); net 25 − 3.75 = 21.25; puan 100 + 63.75 = 163.75.

## no-penalty
k null, taban 0, net başına 2.5, net 1 basamak, puan 2 basamak. Net = doğru.
B-1 18, 9: 18.0; 18 × 2.5 = 45 → 45.00. B-2 0, 30: 0.0; 0.00. B-3 7, 3: 7.0; 17.5 → 17.50.
Geçersiz: k null iken yanlış hücresi `x` → INVALID_INPUT.

## wrong-per-correct-range
k 1, taban 1, net başına 1, iki basamak 0: C-1 10, 4: net 6 → 6; puan 7 → 7. C-2 3, 5: net −2 → -2;
puan 1 − 2 = −1 → -1 (eksi net ve eksi puan kırpılmaz).
k 10, taban 10, net başına 4, iki basamak 8: D-1 10, 7: net 9.3 → 9.30000000; puan 10 + 37.2 → 47.20000000.
D-2 0, 15: net −1.5 → -1.50000000; puan 10 − 6 = 4 → 4.00000000. D-3 1, 3: net 0.7 → 0.70000000;
puan 12.8 → 12.80000000.
k 0, 11 ve alanın verilmemesi → INVALID_INPUT.

## question-count-limit
question_count 10, k 4, taban 0, net başına 10, net 2 basamak, puan 0 basamak.
E-1 6, 4 (= 10, geçerli): net 5 → 5.00; puan 50. E-2 10, 0: net 10 → 10.00; puan 100.
E-3 0, 10: net −2.5 → -2.50; puan −25 → -25.
Aynı tabloya E-4 7, 4 (11 > 10) eklenince → INVALID_INPUT.
Satırsız tabloda question_count 1 geçerli, 0 → INVALID_INPUT.

## decimals-range
Basamak 0 ve 8 yukarıda (C ve D). net_decimals 9 (satırsız) ve score_decimals -1 → INVALID_INPUT.

## count-cell-pattern ve integer-digits-max
k 4, taban 0, net başına 1, iki basamak 0: Z1 N, 0: net N; puan N. Z2 0, N: net −N/4 =
−24999999999999999999999999999999.75 → tam yarının üstü, sıfırdan uzağa → -25000000000000000000000000000000
(32 basamak); puan aynı.
Yanlış hücresi 10^32 (33 basamak; k 4 ile net −2.5 × 10^31 taşmazdı) → INVALID_INPUT. `07`, `3.0`, `""` → INVALID_INPUT.
k null, taban 0.5, net başına 1, net 0 basamak, puan 1 basamak: Y1 N, 0: net N; puan N + 0.5 → N.5 (32 tam basamak).
Aynı girdi puan 0 basamakla: N.5 → tam yarı, sıfırdan uzağa → 10^32 (33 basamak) → INVALID_INPUT.
k 4, taban 0, net başına 10: Y1 N, 0 → puan 10N (33 basamak) → INVALID_INPUT.

## base-score-min ve decimal-forms
taban `-0` (= 0), net başına `002.0` (= 2), k 4, net 1 basamak, puan 2 basamak.
P 3, 2: net 3 − 0.5 = 2.5 → 2.5; puan 5 → 5.00. Q 0, 2: net −0.5 → -0.5; puan −1 → -1.00.
taban `-0.01` → INVALID_INPUT.

## points-per-net-min
k null, taban 0, net başına 0.00000001, net 0 basamak, puan 8 basamak.
R 7, 0: net 7; puan 0.00000007. S 1, 5: net 1; puan 0.00000001.
net başına `0` ve `-0` → INVALID_INPUT.

## no-rows
Satırsız tablo, k 4, question_count 1, taban 100, net başına 3, iki basamak 2 → columns ogrenci, dogru, yanlis,
net, puan; rows boş. Satırsızken net_decimals 9, correct_column `dogru_sayisi` (tabloda yok), question_count 0 →
INVALID_INPUT.

## exact-net-score
k 3, taban 40, net başına 3, iki basamak 2.
T 10, 2: net 28/3 = 9.333… → 9.33; puan 40 + 28 = 68 → 68.00 (40 + 9.33 × 3 = 67.99 olurdu).
U 5, 4: net 11/3 = 3.666… → 3.67; puan 40 + 11 = 51 → 51.00 (51.01 olurdu).
V 0, 1: net −1/3 → -0.33; puan 39 → 39.00 (39.01 olurdu).

## half-up-tie
k 8, taban 0, net başına 0.5, net 0 basamak, puan 1 basamak.
V 3, 4: net 2.5 → 3; puan 1.25 → 1.3. W 0, 4: net −0.5 → -1; puan −0.25 → -0.3.
X 1, 4: net 0.5 → 1; puan 0.25 → 0.3. Y 2, 1: net 1.875 → 2 (yarı değil); puan 0.9375 → 0.9.

## negative-zero
k 4, taban 0, net başına 0.004, net 0 basamak, puan 2 basamak.
N1 0, 1: net −0.25 → 0 (`-0` değil); puan −0.001 → 0.00. N2 0, 3: net −0.75 → -1; puan −0.003 → 0.00.
N3 2, 10: net −0.5 → tam yarı → -1; puan −0.002 → 0.00. N4 0, 5: net −1.25 → -1; puan −0.005 → tam yarı → -0.01.

## row-independence
k 4, taban 0, net başına 1, iki basamak 2. K-9 10, 0: 10.00, 10.00. K-1 5, 2: 4.5 → 4.50, 4.50.
K-9 3, 1: 2.75, 2.75. Üç satır aynı sırayla; K-9 birleştirilmez.

## other-columns-untouched
Sütunlar yanlis, sinif, ogrenci, dogru, aciklama; k 4, taban 0, net başına 1, iki basamak 1.
Satır 1 yanlış 2, doğru 10: net 9.5 → 9.5; puan 9.5. Satır 2 yanlış 0, doğru 0: 0.0, 0.0.
Satır 3 yanlış 5, doğru 3: net 3 − 1.25 = 1.75 → tam yarı → 1.8; puan 1.8.
sinif ve aciklama hücreleri (``, `  `, `x y`, `-0`, `07`) denetlenmez, aynen kalır.

## exact-names
Sütunlar ogrenci, Dogru, dogru, yanlis, net; correct_column `dogru`, net_column `Net`. k 4, taban 0, net başına 1,
iki basamak 0. Satır dogru 8, yanlis 4 (`Dogru` hücresi `abc` yok sayılır): net 7; puan 7. Çıkış sütunları ogrenci,
Dogru, dogru, yanlis, net, Net, puan. correct_column `DOGRU` → INVALID_INPUT.

## Geçersiz (sözleşme maddeleri)
correct_column = wrong_column; net_column `dogru` (tabloda var); net_column = score_column; score_column `" "`;
fazladan alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C = ["ogrenci", "dogru", "yanlis"]
CO = C + ["net", "puan"]
N = "9" * 32
YOK = object()


def E(satirlar, k=4, taban="100", katsayi="3", nb=2, pb=2, qc=YOK, sutunlar=C, dogru="dogru", yanlis="yanlis",
      net="net", puan="puan"):
    girdi = {"table": T(sutunlar, satirlar), "correct_column": dogru, "wrong_column": yanlis, "wrong_per_correct": k,
             "base_score": taban, "points_per_net": katsayi, "net_column": net, "score_column": puan,
             "net_decimals": nb, "score_decimals": pb}
    if qc is not YOK:
        girdi["question_count"] = qc
    return girdi


def SONUC(satirlar, sutunlar=CO):
    return {"table": T(sutunlar, satirlar)}


EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
TIPIK = [["A-101", "35", "4"], ["A-102", "20", "10"], ["A-103", "12", "7"], ["A-104", "0", "0"],
         ["A-105", "25", "15"]]
GOTURUSUZ = [["B-1", "18", "9"], ["B-2", "0", "30"], ["B-3", "7", "3"]]
K1 = [["C-1", "10", "4"], ["C-2", "3", "5"]]
K10 = [["D-1", "10", "7"], ["D-2", "0", "15"], ["D-3", "1", "3"]]
SORU = [["E-1", "6", "4"], ["E-2", "10", "0"], ["E-3", "0", "10"]]
KUCUK = [["K-1", "5", "2"]]
BUYUK = [["Z1", N, "0"], ["Z2", "0", N]]
EKSI25 = "-25" + "0" * 30
TABAN = [["P", "3", "2"], ["Q", "0", "2"]]
ENAZ = [["R", "7", "0"], ["S", "1", "5"]]
KESIN = [["T", "10", "2"], ["U", "5", "4"], ["V", "0", "1"]]
YARI = [["V", "3", "4"], ["W", "0", "4"], ["X", "1", "4"], ["Y", "2", "1"]]
SIFIR = [["N1", "0", "1"], ["N2", "0", "3"], ["N3", "2", "10"], ["N4", "0", "5"]]
BAGIMSIZ = [["K-9", "10", "0"], ["K-1", "5", "2"], ["K-9", "3", "1"]]
DIGER_S = ["yanlis", "sinif", "ogrenci", "dogru", "aciklama"]
DIGER = [["2", "", "K-5", "10", "  "], ["0", "x y", "K-6", "0", ""], ["5", "-0", "K-7", "3", "07"]]
ADLAR_S = ["ogrenci", "Dogru", "dogru", "yanlis", "net"]
ADLAR = [["K", "abc", "8", "4", "eski"]]
VEKTORLER = [
    # bölümler
    {"id": "with-penalty", "case": "typical", "covers": ["question-count-limit", "with-penalty"],
     "oracle": "with-penalty", "input": E(TIPIK, qc=40),
     "expected": SONUC(EK(TIPIK, [["34.00", "202.00"], ["17.50", "152.50"], ["10.25", "130.75"],
                                  ["0.00", "100.00"], ["21.25", "163.75"]]))},
    {"id": "no-penalty", "case": "typical", "covers": ["no-penalty"], "oracle": "no-penalty",
     "input": E(GOTURUSUZ, k=None, taban="0", katsayi="2.5", nb=1, pb=2),
     "expected": SONUC(EK(GOTURUSUZ, [["18.0", "45.00"], ["0.0", "0.00"], ["7.0", "17.50"]]))},
    {"id": "no-penalty-wrong-validated", "case": "invalid", "covers": ["no-penalty"], "oracle": "sozlesme",
     "input": E([["B-1", "18", "9"], ["B-2", "0", "x"]], k=None, taban="0", katsayi="2.5", nb=1, pb=2)},
    # k aralığı
    {"id": "k-one", "case": "boundary", "covers": ["decimals-range", "negative-not-clipped", "wrong-per-correct-range"],
     "oracle": "wrong-per-correct-range", "input": E(K1, k=1, taban="1", katsayi="1", nb=0, pb=0),
     "expected": SONUC(EK(K1, [["6", "7"], ["-2", "-1"]]))},
    {"id": "k-ten", "case": "boundary", "covers": ["decimals-range", "wrong-per-correct-range"],
     "oracle": "wrong-per-correct-range", "input": E(K10, k=10, taban="10", katsayi="4", nb=8, pb=8),
     "expected": SONUC(EK(K10, [["9.30000000", "47.20000000"], ["-1.50000000", "4.00000000"],
                                ["0.70000000", "12.80000000"]]))},
    {"id": "k-zero", "case": "invalid", "covers": ["wrong-per-correct-range"], "oracle": "sozlesme",
     "input": E(KUCUK, k=0)},
    {"id": "k-eleven", "case": "invalid", "covers": ["wrong-per-correct-range"], "oracle": "sozlesme",
     "input": E(KUCUK, k=11)},
    {"id": "k-missing", "case": "invalid", "covers": ["wrong-per-correct-range"], "oracle": "sozlesme",
     "input": {a: d for a, d in E(KUCUK).items() if a != "wrong_per_correct"}},
    # soru sayısı
    {"id": "question-count-equal", "case": "boundary", "covers": ["negative-not-clipped", "question-count-limit"],
     "oracle": "question-count-limit", "input": E(SORU, taban="0", katsayi="10", nb=2, pb=0, qc=10),
     "expected": SONUC(EK(SORU, [["5.00", "50"], ["10.00", "100"], ["-2.50", "-25"]]))},
    {"id": "question-count-exceeded", "case": "invalid", "covers": ["question-count-limit"], "oracle": "sozlesme",
     "input": E(SORU + [["E-4", "7", "4"]], taban="0", katsayi="10", nb=2, pb=0, qc=10)},
    # basamaklar
    {"id": "score-decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E(KUCUK, pb=-1)},
    # hücre deseni ve 32 basamak
    {"id": "count-cell-max", "case": "boundary", "covers": ["count-cell-pattern", "integer-digits-max"],
     "oracle": "count-cell-pattern", "input": E(BUYUK, taban="0", katsayi="1", nb=0, pb=0),
     "expected": SONUC(EK(BUYUK, [[N, N], [EKSI25, EKSI25]]))},
    {"id": "count-cell-33-digits", "case": "invalid", "covers": ["count-cell-pattern"], "oracle": "sozlesme",
     "input": E([["Z", "0", "1" + "0" * 32]], taban="0", katsayi="1", nb=0, pb=0)},
    {"id": "count-cell-leading-zero", "case": "invalid", "covers": ["count-cell-pattern"], "oracle": "sozlesme",
     "input": E([["K-1", "5", "2"], ["K-2", "07", "1"]])},
    {"id": "count-cell-decimal", "case": "invalid", "covers": ["count-cell-pattern"], "oracle": "sozlesme",
     "input": E([["K-1", "5", "3.0"]])},
    {"id": "count-cell-empty", "case": "invalid", "covers": ["count-cell-pattern"], "oracle": "sozlesme",
     "input": E([["K-1", "", "2"]])},
    {"id": "score-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "count-cell-pattern",
     "input": E([["Y1", N, "0"]], k=None, taban="0.5", katsayi="1", nb=0, pb=1),
     "expected": SONUC([["Y1", N, "0", N, N + ".5"]])},
    {"id": "score-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": E([["Y1", N, "0"]], k=None, taban="0.5", katsayi="1", nb=0, pb=0)},
    {"id": "score-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": E([["Y1", N, "0"]], taban="0", katsayi="10", nb=0, pb=0)},
    # taban ve net başına puan
    {"id": "base-score-negative-zero", "case": "boundary", "covers": ["base-score-min", "decimal-forms"],
     "oracle": "base-score-min", "input": E(TABAN, taban="-0", katsayi="002.0", nb=1, pb=2),
     "expected": SONUC(EK(TABAN, [["2.5", "5.00"], ["-0.5", "-1.00"]]))},
    {"id": "base-score-negative", "case": "invalid", "covers": ["base-score-min"], "oracle": "sozlesme",
     "input": E(KUCUK, taban="-0.01")},
    {"id": "points-per-net-min", "case": "boundary", "covers": ["points-per-net-min"], "oracle": "points-per-net-min",
     "input": E(ENAZ, k=None, taban="0", katsayi="0.00000001", nb=0, pb=8),
     "expected": SONUC(EK(ENAZ, [["7", "0.00000007"], ["1", "0.00000001"]]))},
    {"id": "points-per-net-zero", "case": "invalid", "covers": ["points-per-net-min"], "oracle": "sozlesme",
     "input": E(KUCUK, katsayi="0")},
    {"id": "points-per-net-negative-zero", "case": "invalid", "covers": ["points-per-net-min"], "oracle": "sozlesme",
     "input": E(KUCUK, katsayi="-0")},
    # satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows", "question-count-limit"], "oracle": "no-rows",
     "input": E([], qc=1), "expected": SONUC([])},
    {"id": "no-rows-net-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": E([], nb=9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": E([], dogru="dogru_sayisi")},
    {"id": "no-rows-question-count-zero", "case": "invalid", "covers": ["no-rows", "question-count-limit"],
     "oracle": "sozlesme", "input": E([], qc=0)},
    # uçlar
    {"id": "exact-net-score", "case": "edge", "covers": ["exact-net-score"], "oracle": "exact-net-score",
     "input": E(KESIN, k=3, taban="40", katsayi="3"),
     "expected": SONUC(EK(KESIN, [["9.33", "68.00"], ["3.67", "51.00"], ["-0.33", "39.00"]]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": E(YARI, k=8, taban="0", katsayi="0.5", nb=0, pb=1),
     "expected": SONUC(EK(YARI, [["3", "1.3"], ["-1", "-0.3"], ["1", "0.3"], ["2", "0.9"]]))},
    {"id": "negative-zero", "case": "edge", "covers": ["half-up-tie", "negative-zero"], "oracle": "negative-zero",
     "input": E(SIFIR, taban="0", katsayi="0.004", nb=0, pb=2),
     "expected": SONUC(EK(SIFIR, [["0", "0.00"], ["-1", "0.00"], ["-1", "0.00"], ["-1", "-0.01"]]))},
    {"id": "row-independence", "case": "edge", "covers": ["row-independence"], "oracle": "row-independence",
     "input": E(BAGIMSIZ, taban="0", katsayi="1"),
     "expected": SONUC(EK(BAGIMSIZ, [["10.00", "10.00"], ["4.50", "4.50"], ["2.75", "2.75"]]))},
    {"id": "other-columns-untouched", "case": "edge", "covers": ["other-columns-untouched"],
     "oracle": "other-columns-untouched", "input": E(DIGER, taban="0", katsayi="1", nb=1, pb=1, sutunlar=DIGER_S),
     "expected": SONUC(EK(DIGER, [["9.5", "9.5"], ["0.0", "0.0"], ["1.8", "1.8"]]), DIGER_S + ["net", "puan"])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": E(ADLAR, taban="0", katsayi="1", nb=0, pb=0, sutunlar=ADLAR_S, net="Net"),
     "expected": SONUC(EK(ADLAR, [["7", "7"]]), ADLAR_S + ["Net", "puan"])},
    {"id": "correct-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": E(KUCUK, dogru="DOGRU")},
    # ad koşulları ve şema
    {"id": "correct-equals-wrong", "case": "invalid", "oracle": "sozlesme",
     "input": E(KUCUK, yanlis="dogru")},
    {"id": "net-column-exists", "case": "invalid", "oracle": "sozlesme", "input": E(KUCUK, net="dogru")},
    {"id": "net-equals-score", "case": "invalid", "oracle": "sozlesme", "input": E(KUCUK, puan="net")},
    {"id": "score-column-whitespace", "case": "invalid", "oracle": "sozlesme", "input": E(KUCUK, puan=" ")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E(KUCUK), "clip_negative": True}},
]
