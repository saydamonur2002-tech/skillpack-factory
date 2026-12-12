from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "line-balancing"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Assign tasks to stations with the Largest Candidate Rule from task times, precedence lists and a takt "
            "time, and write each task with its station number, station load and idle time. Use it for line balancing.")
GOVDE = (
    "Görev süreleri, öncelik ilişkileri ve takt süresinden görevleri istasyonlara en büyük aday kuralıyla (Largest "
    "Candidate Rule; Groover, Automation, Production Systems and CIM) atar.\n\n"
    "Girdi: `table`, `task_column`, `time_column`, `predecessors_column` (üç ad birbirinden farklı) ve `takt` "
    "(ondalık metin); başka alan yoktur.\n\n"
    "- Bir satır = bir görev. Görev adları boş değil ve birbirinden farklıdır (birebir dizgi eşitliği). Süre > 0. "
    "`takt` > 0 ve satır olmasa da doğrulanır.\n"
    "- Öncül hücresi boş (`\"\"`) ise öncül yoktur; değilse `;` ile ayrılmış görev adlarıdır (kırpma yok). Boş "
    "parça, tabloda olmayan ad ya da görevin kendisi geçersizdir; aynı ad iki kez yazılmışsa bir kez sayılır.\n"
    "- Öncül grafiğinde döngü varsa girdi geçersizdir. Süresi `takt`'tan büyük görev varsa girdi geçersizdir (süre "
    "= takt kabul edilir).\n"
    "- Aday listesi: görevler süreye göre azalan, eşit sürelerde tablo sırasıyla (kararlı) dizilir. İstasyon 1 "
    "açılır. Liste baştan taranır; atanmamış, bütün öncülleri atanmış (önceki istasyonlarda ya da bu istasyonda) ve "
    "süresi istasyonun kalan süresine (takt − yük) sığan (≤) ilk görev bu istasyona atanır ve tarama yeniden baştan "
    "başlar. Hiçbir görev sığmazsa yeni istasyon açılır. Bütün görevler atanınca biter.\n"
    "- Çıkış sütunları: `task_column`, `station` (1'den başlayan ondalıksız tam sayı), `station_load` (istasyonun "
    "toplam görev süresi), `station_idle` (takt − yük). Satırlar atanma sırasıyla; aynı istasyonun satırlarında yük "
    "ve boşta süre aynıdır.\n"
    "- Süreler kesindir, en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan nokta atılır: `4.50`→`4.5`, "
    "`6.0`→`6`); negatif sıfır yazılmaz (`station_idle` 0 ise `0`).\n"
    "- Satırsız tablo: dört sütunlu satırsız sonuç.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` "
    "yazılmaz).\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: sabit "
    "adların girdi tablosunda bulunması sorun değildir, ama `task_column` sabit adlardan biriyse girdi geçersizdir "
    "(çıkış sütunları birbirinden farklıdır). Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "task_column", "time_column", "predecessors_column", "takt"],
    "description": "Görev tablosu, görev, süre ve öncül sütunlarının adları, takt süresi.",
    "properties": {
        "table": TABLO, "task_column": SUTUN_ADI, "time_column": SUTUN_ADI, "predecessors_column": SUTUN_ADI,
        "takt": {"type": "string", "pattern": ONDALIK},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["mixed-precedence", "no-precedence"]
SINIRLAR = ["decimal-digits", "no-rows", "remaining-fit", "station-two-digits", "takt-positive", "time-positive",
            "time-vs-takt"]
UCLAR = ["cycle", "decimal-forms", "duplicate-predecessor", "exact-names", "fixed-name-columns", "forward-reference",
         "predecessor-parts", "rescan-from-start", "same-station-predecessor", "stable-tie"]
KAPSAM = {
    "mixed-precedence": "Yedi görev, öncüllü ve öncülsüz karışık, takt 10: üç istasyon, son istasyonda 7.5 yük.",
    "no-precedence": "Öncülsüz altı görev, takt 12: yalnız süre sırası ve kalan süre belirler.",
    "takt-positive": "`takt` 0.00000001 geçerli; `0` ve `-0` INVALID_INPUT; satırsız tabloda `0` da INVALID_INPUT.",
    "time-positive": "Süre 0.00000001 geçerli; `0` ve `-0` INVALID_INPUT.",
    "time-vs-takt": "Süre = takt geçerli (görev tek başına bir istasyon); takt + 0.00000001 INVALID_INPUT.",
    "remaining-fit": "Kalan süreye eşit süre sığar (≤); kalandan 0.00000001 büyük süre sığmaz, yeni istasyona kalır.",
    "decimal-digits": "32 tam basamaklı takt ve süre geçerli; 33 tam basamak ve 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört çıkış sütunu, `rows` boş; `takt` yine doğrulanır.",
    "station-two-digits": "On bir istasyon: `station` 1'den 11'e ondalıksız tam sayı.",
    "rescan-from-start": "Her atamadan sonra tarama baştan başlar: öncülü az önce atanan büyük görev küçüklerden önce "
                         "seçilir; satırlar atanma sırasıyla, süre sırasıyla değil.",
    "stable-tie": "Eşit sürelerde tablo sırası (`T3`, `T1`, `T2`), ada göre değil.",
    "same-station-predecessor": "Öncülü aynı istasyonda atanmış görev aynı istasyona alınabilir.",
    "forward-reference": "Öncül tabloda görevden sonraki satırda yazılı olabilir.",
    "duplicate-predecessor": "`A;A` bir öncül sayılır.",
    "predecessor-parts": "Sondaki `;` (boş parça), kırpılmayan boşluklu ad (` C`), tabloda olmayan ad ve görevin "
                         "kendisi INVALID_INPUT.",
    "cycle": "Ortak öncüllü elmas (A→B, A→C, B ve C→D) döngü değildir ve geçerlidir; iki ve üç görevlik döngü "
             "INVALID_INPUT.",
    "exact-names": "`a`, `A` ve `A ` ayrı görevlerdir; öncül `a` yalnız `a`'yı gösterir.",
    "decimal-forms": "`04.50`, `0003`, `2.0`, `010.0` sayısal değeriyle; yük ve boşta süre en kısa biçimde (`9.5`, "
                     "`0.5`, `1`).",
    "fixed-name-columns": "Süre ve öncül sütunları `station` ve `station_load` adını taşıyabilir; `task_column` "
                          "sabit addaysa INVALID_INPUT.",
}
ORNEK_GECERLI = "mixed-precedence"
ORNEK_GECERSIZ = "time-over-takt"
OGRETI = ("En büyük aday kuralı açgözlü bir atamadır: aday listesi bir kez, süreye göre azalan ve eşitlikte tablo "
          "sırasıyla dizilir. Açık istasyona, öncülleri atanmış ve kalan süreye sığan ilk aday konur; her atamadan "
          "sonra liste baştan taranır. Hiçbir aday sığmayınca yeni istasyon açılır. Takttan uzun görev ya da döngülü "
          "öncül listesi bütün girdiyi reddeder.")
KAYNAK = ("Kural: Groover, M. P., Automation, Production Systems, and Computer-Integrated Manufacturing, montaj hattı "
          "dengeleme bölümü, en büyük aday kuralı (Largest Candidate Rule). Beklenen atamalar beceri koşusundan önce "
          "elle, aday listesi adım adım taranarak bulundu; yük ve boşta süre toplamları yalnız aritmetik denetimi "
          "için ayrıca `fractions.Fraction` ile toplandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu. Her vektörde aday listesi önce süreye göre azalan, eşitlikte tablo sırasıyla yazıldı; sonra istasyon
istasyon liste baştan tarandı. Gösterim: `X(s)` süresi s olan görev; `kalan` = takt − yük.
Sütunlar (aksi yazılmadıkça) gorev, sure, oncul; çıkış gorev, station, station_load, station_idle.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; `station` baştaki sıfırsız tam sayı metni.
- Vektörlerde adı geçmeyen başka sütun yoktur; böyle sütunların hücrelerinin denetlenip denetlenmediği sınanmadı.

## mixed-precedence
takt 10. A 4 (-), B 3 (A), C 6 (-), D 5 (A;C), E 2 (B), F 4 (D;E), G 3.5 (F).
Aday listesi: C6, D5, A4, F4 (A tabloda önce), G3.5, B3, E2.
İstasyon 1: C (öncülsüz, 6 ≤ 10) → kalan 4. Baştan: D öncülü A atanmamış; A 4 ≤ 4 → kalan 0. Baştan: hiçbir süre 0'a
sığmaz.
İstasyon 2: D (A, C atanmış; 5 ≤ 10) → kalan 5. Baştan: F öncülü E atanmamış; G öncülü F yok; B (A atanmış) 3 ≤ 5 →
kalan 2. Baştan: F hâlâ E bekler; E (B bu istasyonda atandı) 2 ≤ 2 → kalan 0.
İstasyon 3: F (D, E atanmış) 4 → kalan 6; G (F atanmış) 3.5 ≤ 6 → kalan 2.5.
Satırlar: C 1 10 0; A 1 10 0; D 2 10 0; B 2 10 0; E 2 10 0; F 3 7.5 2.5; G 3 7.5 2.5.

## no-precedence
takt 12; a 5, b 7, c 4, d 3, e 6, f 2, hepsi öncülsüz. Liste: b7, e6, a5, c4, d3, f2.
İstasyon 1: b → kalan 5; e 6 > 5; a 5 ≤ 5 → kalan 0. İstasyon 2: e → kalan 6; c 4 → kalan 2; d 3 > 2; f 2 → kalan 0.
İstasyon 3: d → yük 3, boşta 9.
Satırlar: b 1 12 0; a 1 12 0; e 2 12 0; c 2 12 0; f 2 12 0; d 3 3 9.

## takt-positive
takt `0.00000001`, A 0.00000001 → A 1 0.00000001 0 (süre = takt). takt `0`, `-0` (A 1 ile) ve satırsız tabloda `0` →
INVALID_INPUT.

## time-positive
takt 1; A 0.00000001, B 0.99999999 öncülsüz. Liste B, A. B → kalan 0.00000001; A 0.00000001 ≤ 0.00000001 → kalan 0.
Yük 0.99999999 + 0.00000001 = 1 → `1`; boşta `0`. Satırlar B 1 1 0; A 1 1 0.
Süre `0` ve `-0` → INVALID_INPUT.

## time-vs-takt
takt 8; A 8 (-), B 3 (A), C 5 (B). Liste A8, C5, B3. İstasyon 1: A → kalan 0. İstasyon 2: C öncülü B atanmamış; B 3 →
kalan 5; baştan: C (B bu istasyonda) 5 ≤ 5 → kalan 0. Satırlar A 1 8 0; B 2 8 0; C 2 8 0.
Süre `8.00000001` > takt 8 → INVALID_INPUT.

## remaining-fit
takt 1; a 0.3, b 0.30000001, c 0.4. Liste c, b, a. İstasyon 1: c → kalan 0.6; b 0.30000001 ≤ 0.6 → kalan 0.29999999;
a 0.3 > 0.29999999 sığmaz. İstasyon 2: a. Yük 1: 0.70000001, boşta 0.29999999; yük 2: 0.3, boşta 0.7.
Satırlar c 1 0.70000001 0.29999999; b 1 0.70000001 0.29999999; a 2 0.3 0.7.
Eşit kalan: takt 1; a 0.3, b 0.3, c 0.4 → liste c, a, b; c → 0.6, a → 0.3, b 0.3 ≤ 0.3 → 0. Yük 1.0 → `1`, boşta `0`.
Satırlar c, a, b hepsi 1 1 0.

## decimal-digits
N = 99999999999999999999999999999999 (32 dokuz). takt N; A N, B 1. Liste A, B. İstasyon 1: A → kalan 0. İstasyon 2:
B → yük 1, boşta N − 1 = 99999999999999999999999999999998 (31 dokuz ve sonda 8).
takt `1` + 32 sıfır (33 basamak) ve süre `0.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
Satır yok, takt 10 → gorev, station, station_load, station_idle; rows [].

## station-two-digits
takt 5; K01…K11 her biri 5, öncülsüz. Eşit sürelerde tablo sırası; her görev bir istasyonu doldurur: K01 1 … K11 11,
hepsi yük 5, boşta 0.

## rescan-from-start
takt 10; P 1 (-), Q 6 (P), R 2 (-). Liste Q6, R2, P1. İstasyon 1: Q öncülü P yok; R → kalan 8; baştan: Q hâlâ yok;
P → kalan 7; baştan: Q (P bu istasyonda) 6 ≤ 7 → kalan 1. Satırlar R, P, Q hepsi 1 9 1 (atanma sırası; süre sırası
Q, R, P olurdu).

## stable-tie
takt 6; T3 3, T1 3, T2 3 (bu tablo sırasıyla). Liste T3, T1, T2. T3 ve T1 istasyon 1 (6, 0); T2 istasyon 2 (3, 3).

## forward-reference
takt 4; satır 1: B 2 (A); satır 2: A 3 (-). Liste A3, B2. İstasyon 1: A → kalan 1; B 2 > 1. İstasyon 2: B.
Satırlar A 1 3 1; B 2 2 2.

## duplicate-predecessor
takt 4; A 2 (-), B 2 (`A;A`). Liste A, B. A → kalan 2; B → kalan 0. Satırlar A 1 4 0; B 1 4 0.

## exact-names
takt 3; `a` 2 (-), `A` 3 (`a`), `A ` 1 (-). Liste A3, a2, `A `1. İstasyon 1: A öncülü `a` yok; a → kalan 1; baştan: A
3 > 1; `A ` → kalan 0. İstasyon 2: A. Satırlar a 1 3 0; `A ` 1 3 0; A 2 3 0.

## decimal-forms
takt `010.0` = 10; A `04.50` (-), B `2.0` (A), C `0003` (-). Liste A 4.5, C 3, B 2. A → kalan 5.5; C → 2.5; B → 0.5.
Yük 9.5, boşta 0.5. Satırlar A, C, B hepsi 1 9.5 0.5; görev adları olduğu gibi.

## fixed-name-columns
Sütunlar gorev, station (süre), station_load (öncül). takt 5; X 2 (-), Y 3 (X). Liste Y, X. Y öncülü yok; X → kalan 3;
Y 3 ≤ 3 → 0. Çıkış sütunları gorev, station, station_load, station_idle (yeni tablo). Satırlar X 1 5 0; Y 1 5 0.
`task_column` = `station` → INVALID_INPUT.

## cycle
Elmas: takt 6; A 1 (-), B 4 (A), C 3 (A), D 2 (B;C). Döngü yok. Liste B4, C3, D2, A1. İstasyon 1: B, C, D bekler; A →
kalan 5; B 4 → kalan 1; C 3 > 1; D öncülü C yok. İstasyon 2: C → kalan 3; D 2 → kalan 1.
Satırlar A 1 5 1; B 1 5 1; C 2 5 1; D 2 5 1.
A↔B ve A→B→C→A döngüleri → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S3 = ["gorev", "sure", "oncul"]
N = "9" * 32


def LB(satirlar, takt, sutunlar=S3, gorev="gorev", sure="sure", oncul="oncul"):
    return {"table": T(sutunlar, satirlar), "task_column": gorev, "time_column": sure, "predecessors_column": oncul,
            "takt": takt}


def SONUC(satirlar, ad="gorev"):
    return {"table": T([ad, "station", "station_load", "station_idle"],
                       [[g, str(s), y, b] for g, s, y, b in satirlar])}


KARISIK = [["A", "4", ""], ["B", "3", "A"], ["C", "6", ""], ["D", "5", "A;C"], ["E", "2", "B"], ["F", "4", "D;E"],
           ["G", "3.5", "F"]]
ONCULSUZ = [["a", "5", ""], ["b", "7", ""], ["c", "4", ""], ["d", "3", ""], ["e", "6", ""], ["f", "2", ""]]
ON_BIR = [[f"K{i:02d}", "5", ""] for i in range(1, 12)]
VEKTORLER = [
    {"id": "mixed-precedence", "case": "typical", "covers": ["mixed-precedence", "remaining-fit",
                                                             "same-station-predecessor"],
     "oracle": "mixed-precedence", "input": LB(KARISIK, "10"),
     "expected": SONUC([("C", 1, "10", "0"), ("A", 1, "10", "0"), ("D", 2, "10", "0"), ("B", 2, "10", "0"),
                        ("E", 2, "10", "0"), ("F", 3, "7.5", "2.5"), ("G", 3, "7.5", "2.5")])},
    {"id": "no-precedence", "case": "typical", "covers": ["no-precedence"], "oracle": "no-precedence",
     "input": LB(ONCULSUZ, "12"),
     "expected": SONUC([("b", 1, "12", "0"), ("a", 1, "12", "0"), ("e", 2, "12", "0"), ("c", 2, "12", "0"),
                        ("f", 2, "12", "0"), ("d", 3, "3", "9")])},
    # sınırlar
    {"id": "takt-min", "case": "boundary", "covers": ["takt-positive", "time-positive", "time-vs-takt"],
     "oracle": "takt-positive", "input": LB([["A", "0.00000001", ""]], "0.00000001"),
     "expected": SONUC([("A", 1, "0.00000001", "0")])},
    {"id": "takt-zero", "case": "invalid", "covers": ["takt-positive"], "oracle": "sozlesme",
     "input": LB([["A", "1", ""]], "0")},
    {"id": "takt-negative-zero", "case": "invalid", "covers": ["takt-positive"], "oracle": "sozlesme",
     "input": LB([["A", "1", ""]], "-0")},
    {"id": "time-min", "case": "boundary", "covers": ["decimal-digits", "time-positive"], "oracle": "time-positive",
     "input": LB([["A", "0.00000001", ""], ["B", "0.99999999", ""]], "1"),
     "expected": SONUC([("B", 1, "1", "0"), ("A", 1, "1", "0")])},
    {"id": "time-zero", "case": "invalid", "covers": ["time-positive"], "oracle": "sozlesme",
     "input": LB([["A", "1", ""], ["B", "0", ""]], "5")},
    {"id": "time-negative-zero", "case": "invalid", "covers": ["time-positive"], "oracle": "sozlesme",
     "input": LB([["A", "-0", ""]], "5")},
    {"id": "time-equals-takt", "case": "boundary",
     "covers": ["rescan-from-start", "same-station-predecessor", "time-vs-takt"], "oracle": "time-vs-takt",
     "input": LB([["A", "8", ""], ["B", "3", "A"], ["C", "5", "B"]], "8"),
     "expected": SONUC([("A", 1, "8", "0"), ("B", 2, "8", "0"), ("C", 2, "8", "0")])},
    {"id": "time-over-takt", "case": "invalid", "covers": ["time-vs-takt"], "oracle": "sozlesme",
     "input": LB([["A", "8", ""], ["B", "8.00000001", ""]], "8")},
    {"id": "remaining-just-over", "case": "boundary", "covers": ["decimal-digits", "remaining-fit"],
     "oracle": "remaining-fit",
     "input": LB([["a", "0.3", ""], ["b", "0.30000001", ""], ["c", "0.4", ""]], "1"),
     "expected": SONUC([("c", 1, "0.70000001", "0.29999999"), ("b", 1, "0.70000001", "0.29999999"),
                        ("a", 2, "0.3", "0.7")])},
    {"id": "remaining-exact", "case": "boundary", "covers": ["remaining-fit", "stable-tie"], "oracle": "remaining-fit",
     "input": LB([["a", "0.3", ""], ["b", "0.3", ""], ["c", "0.4", ""]], "1"),
     "expected": SONUC([("c", 1, "1", "0"), ("a", 1, "1", "0"), ("b", 1, "1", "0")])},
    {"id": "decimal-digits-max", "case": "boundary", "covers": ["decimal-digits"], "oracle": "decimal-digits",
     "input": LB([["A", N, ""], ["B", "1", ""]], N),
     "expected": SONUC([("A", 1, N, "0"), ("B", 2, "1", "9" * 31 + "8")])},
    {"id": "takt-33-digits", "case": "invalid", "covers": ["decimal-digits"], "oracle": "sozlesme",
     "input": LB([["A", "1", ""]], "1" + "0" * 32)},
    {"id": "time-9-fraction-digits", "case": "invalid", "covers": ["decimal-digits"], "oracle": "sozlesme",
     "input": LB([["A", "0.000000001", ""]], "1")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": LB([], "10"), "expected": SONUC([])},
    {"id": "no-rows-zero-takt", "case": "invalid", "covers": ["no-rows", "takt-positive"], "oracle": "sozlesme",
     "input": LB([], "0")},
    {"id": "station-two-digits", "case": "boundary", "covers": ["stable-tie", "station-two-digits", "time-vs-takt"],
     "oracle": "station-two-digits", "input": LB(ON_BIR, "5"),
     "expected": SONUC([(f"K{i:02d}", i, "5", "0") for i in range(1, 12)])},
    # uçlar
    {"id": "rescan-from-start", "case": "edge", "covers": ["rescan-from-start", "same-station-predecessor"],
     "oracle": "rescan-from-start", "input": LB([["P", "1", ""], ["Q", "6", "P"], ["R", "2", ""]], "10"),
     "expected": SONUC([("R", 1, "9", "1"), ("P", 1, "9", "1"), ("Q", 1, "9", "1")])},
    {"id": "stable-tie", "case": "edge", "covers": ["stable-tie"], "oracle": "stable-tie",
     "input": LB([["T3", "3", ""], ["T1", "3", ""], ["T2", "3", ""]], "6"),
     "expected": SONUC([("T3", 1, "6", "0"), ("T1", 1, "6", "0"), ("T2", 2, "3", "3")])},
    {"id": "forward-reference", "case": "edge", "covers": ["forward-reference"], "oracle": "forward-reference",
     "input": LB([["B", "2", "A"], ["A", "3", ""]], "4"),
     "expected": SONUC([("A", 1, "3", "1"), ("B", 2, "2", "2")])},
    {"id": "duplicate-predecessor", "case": "edge", "covers": ["duplicate-predecessor"],
     "oracle": "duplicate-predecessor", "input": LB([["A", "2", ""], ["B", "2", "A;A"]], "4"),
     "expected": SONUC([("A", 1, "4", "0"), ("B", 1, "4", "0")])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": LB([["a", "2", ""], ["A", "3", "a"], ["A ", "1", ""]], "3"),
     "expected": SONUC([("a", 1, "3", "0"), ("A ", 1, "3", "0"), ("A", 2, "3", "0")])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": LB([["A", "04.50", ""], ["B", "2.0", "A"], ["C", "0003", ""]], "010.0"),
     "expected": SONUC([("A", 1, "9.5", "0.5"), ("C", 1, "9.5", "0.5"), ("B", 1, "9.5", "0.5")])},
    {"id": "fixed-name-columns", "case": "edge", "covers": ["fixed-name-columns"], "oracle": "fixed-name-columns",
     "input": LB([["X", "2", ""], ["Y", "3", "X"]], "5", sutunlar=["gorev", "station", "station_load"],
                 sure="station", oncul="station_load"),
     "expected": SONUC([("X", 1, "5", "0"), ("Y", 1, "5", "0")])},
    {"id": "task-column-fixed-name", "case": "invalid", "covers": ["fixed-name-columns"], "oracle": "sozlesme",
     "input": LB([["X", "2", ""]], "5", sutunlar=["station", "sure", "oncul"], gorev="station")},
    {"id": "diamond-not-cycle", "case": "edge", "covers": ["cycle", "rescan-from-start"], "oracle": "cycle",
     "input": LB([["A", "1", ""], ["B", "4", "A"], ["C", "3", "A"], ["D", "2", "B;C"]], "6"),
     "expected": SONUC([("A", 1, "5", "1"), ("B", 1, "5", "1"), ("C", 2, "5", "1"), ("D", 2, "5", "1")])},
    {"id": "cycle-two", "case": "invalid", "covers": ["cycle"], "oracle": "sozlesme",
     "input": LB([["A", "1", "B"], ["B", "1", "A"]], "5")},
    {"id": "cycle-three", "case": "invalid", "covers": ["cycle"], "oracle": "sozlesme",
     "input": LB([["A", "1", "C"], ["B", "1", "A"], ["C", "1", "B"], ["D", "1", ""]], "5")},
    {"id": "predecessor-self", "case": "invalid", "covers": ["predecessor-parts"], "oracle": "sozlesme",
     "input": LB([["A", "1", "A"]], "5")},
    {"id": "predecessor-empty-part", "case": "invalid", "covers": ["predecessor-parts"], "oracle": "sozlesme",
     "input": LB([["A", "1", ""], ["B", "1", "A;"]], "5")},
    {"id": "predecessor-untrimmed", "case": "invalid", "covers": ["predecessor-parts"], "oracle": "sozlesme",
     "input": LB([["A", "1", ""], ["C", "1", ""], ["B", "1", "A; C"]], "5")},
    {"id": "predecessor-unknown", "case": "invalid", "covers": ["predecessor-parts"], "oracle": "sozlesme",
     "input": LB([["A", "1", ""], ["B", "1", "Z"]], "5")},
    # geçersiz
    {"id": "duplicate-task", "case": "invalid", "oracle": "sozlesme",
     "input": LB([["A", "1", ""], ["A", "2", ""]], "5")},
    {"id": "empty-task", "case": "invalid", "oracle": "sozlesme", "input": LB([["A", "1", ""], ["", "1", ""]], "5")},
    {"id": "time-exponent", "case": "invalid", "oracle": "sozlesme", "input": LB([["A", "1e0", ""]], "5")},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": LB([["A", "1", ""]], "5", sure="gorev")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": LB([["A", "1", ""]], "5", oncul="onculler")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": LB([["A", "1", ""], ["B", "1"]], "5")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**LB([], "5"), "rule": "rpw"}},
]
