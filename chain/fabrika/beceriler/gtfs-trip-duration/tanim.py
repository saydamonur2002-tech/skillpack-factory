from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gtfs-trip-duration"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute first departure, last arrival, travel time in minutes and stop count per trip from a "
            "GTFS stop_times style shared table, exactly, with service-day times past 24:00. Use it for timetable checks.")
GOVDE = (
    "GTFS stop_times biçimine benzer bir tablodan (her satır bir sefer-durak) her sefer için ilk kalkışı, son "
    "varışı, dakika cinsinden seyir süresini ve durak sayısını hesaplar; sefer başına bir satırlık yeni tablo "
    "döndürür. Kaynak: kamuya açık GTFS Schedule başvuru belirtimi (gtfs.org); alan adları ve hizmet gününe göre "
    "saat:dakika:saniye yazımı ona atıfla kullanılır. Süre = son varış − ilk kalkış.\n\n"
    "Girdi: `table`, `trip_column`, `sequence_column`, `arrival_column`, `departure_column`, "
    "`first_departure_column`, `last_arrival_column`, `duration_column`, `stops_column` ve `decimals` (0–8 tam "
    "sayı); hepsi zorunlu, başka alan yoktur.\n\n"
    "- Sütun adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma yok); yalnız boşluktan oluşan ad boş "
    "sayılmaz, birebir kullanılır. Dört girdi sütunu tabloda vardır ve birbirinden farklıdır; adı geçmeyen "
    "sütunlar denetlenmez ve çıktıya alınmaz.\n"
    "- Çıkış yeni tablodur: sütunları `trip_column`, `first_departure_column`, `last_arrival_column`, "
    "`duration_column`, `stops_column` sırasıyla; bu beş ad birbirinden farklıdır. Yeni adların girdi tablosunda "
    "bulunması sorun değildir.\n"
    "- Sefer hücresi boş ya da yalnız boşluk (`str.strip()` sonrası boş) olamaz; seferler birebir dizgi eşitliğiyle "
    "gruplanır; satırların bitişik ya da sıralı olması gerekmez.\n"
    "- Sıra hücresi `^[0-9]{1,32}$` desenine uyan tam sayı metnidir, sayısal değeriyle alınır (`01` = `1`); aynı "
    "seferde aynı sıra değeri iki kez geçemez; sıralar ardışık olmak zorunda değildir.\n"
    "- Zaman hücresi ya tam `\"\"` ya da `H:MM:SS` / `HH:MM:SS`: saat bir ya da iki ASCII rakam ve 0–47, dakika ve "
    "saniye iki rakam ve 00–59. Saniye değeri = saat × 3600 + dakika × 60 + saniye.\n\n"
    "Hesap (sefer başına, kesin): satırlar sıra numarasına göre sayısal artan dizilir; seferde en az 2 satır "
    "olmalıdır. İlk kalkış = en küçük sıranın kalkışı, boşsa varışı; son varış = en büyük sıranın varışı, boşsa "
    "kalkışı; uç satırda iki zaman da boşsa girdi geçersizdir. Ara satırlarda boş zaman serbesttir. Dolu zamanlar "
    "sıra düzeninde, her satırda önce varış sonra kalkış dizildiğinde azalmamalıdır (eşitlik serbest). Süre "
    "(dakika) = saniye farkı / 60, `decimals` basamağına `half_up` ile yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok). İlk kalkış ve son varış iki basamaklı saatle `HH:MM:SS` "
    "yazılır. Durak sayısı = seferin satır sayısı.\n\n"
    "Çıkış: sefer başına bir satır, seferler girdide ilk görüldükleri sırayla. Satırsız tablo: beş sütunlu satırsız "
    "sonuç. Kapsam dışı: saat dilimi, yaz saati, takvim, `frequencies.txt`, aktarma ve gerçek zamanlı veri. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "trip_column", "sequence_column", "arrival_column", "departure_column",
                 "first_departure_column", "last_arrival_column", "duration_column", "stops_column", "decimals"],
    "description": "Sefer-durak tablosu, dört girdi sütununun ve beş çıkış sütununun adları, süre kesir basamağı.",
    "properties": {
        "table": TABLO, "trip_column": SUTUN_ADI, "sequence_column": SUTUN_ADI, "arrival_column": SUTUN_ADI,
        "departure_column": SUTUN_ADI, "first_departure_column": SUTUN_ADI, "last_arrival_column": SUTUN_ADI,
        "duration_column": SUTUN_ADI, "stops_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["interleaved-trips", "over-midnight", "sorted-trips"]
SINIRLAR = ["decimals-range", "hour-range", "min-stops", "minute-second-range", "no-rows", "non-decreasing-times",
            "sequence-digits", "time-digits"]
UCLAR = ["blank-intermediate-times", "endpoint-fallback", "exact-equality", "half-up-rounding",
         "numeric-sequence-order", "output-column-names", "single-digit-hour", "unreferenced-columns"]
KAPSAM = {
    "sorted-trips": "İki sefer, satırlar sefer ve sıra düzeninde; uçlarda boş zaman, saniyeli son varış.",
    "interleaved-trips": "İki sefer satırları karışık ve sırasız; çıkış seferlerin ilk görülme sırasıyla.",
    "over-midnight": "Hizmet günü 24:00 üstü saatler (`24:05:00`, `25:12:30`); süre saniye farkından.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "hour-range": "`0:00:00` ve `47:59:59` geçerli (en uzun süre 2879.98333333 dk); `48:00:00` INVALID_INPUT.",
    "minute-second-range": "Dakika ve saniye 59 geçerli; dakika 60 ya da saniye 60 INVALID_INPUT.",
    "time-digits": "Saat bir ya da iki ASCII rakam; üç basamaklı saat, tek basamaklı dakika, baştaki boşluk ve "
                   "ASCII olmayan rakam INVALID_INPUT.",
    "sequence-digits": "Sıra `0` ve 32 basamak geçerli, sayısal karşılaştırılır; 33 basamak INVALID_INPUT.",
    "min-stops": "İki satırlı sefer geçerli; tek satırlı sefer INVALID_INPUT.",
    "no-rows": "Satırsız tablo beş sütunlu satırsız sonuç verir; eksik girdi sütunu yine INVALID_INPUT.",
    "non-decreasing-times": "Eşit zamanlar serbest (süre 0); satırlar arasında ya da satır içinde azalan zaman "
                            "INVALID_INPUT.",
    "blank-intermediate-times": "Ara satırda iki zaman da boş olabilir ve durak sayısına girer; boş ara satırın "
                                "ötesindeki azalma yine yakalanır.",
    "endpoint-fallback": "Uçta iki zaman doluysa ilk satırın kalkışı, son satırın varışı; boşsa öbürü; uçta iki "
                         "zaman da boşsa INVALID_INPUT.",
    "exact-equality": "`T1`, `t1` ve ` T1` ayrı seferler; yalnız boşluklu sefer INVALID_INPUT.",
    "half-up-rounding": "Tam yarıda sıfırdan uzağa (30 s → `1`, 63 s → `1.1`); yarı olmayanlar en yakına.",
    "numeric-sequence-order": "Sıra sayısal (`007` < `9` < `10`); `01` ile `1` aynı seferde yinelenmiş sayılır.",
    "output-column-names": "Çıkış adları girdi sütun adlarıyla aynı olabilir; yalnız boşluk ad birebir; çıkış "
                           "adı `trip_column` ile aynıysa INVALID_INPUT.",
    "single-digit-hour": "`9:00:00` → `09:00:00` yazılır; `9:59:59` < `10:00:00` sayısal karşılaştırılır.",
    "unreferenced-columns": "Adı geçmeyen sütunlardaki metinler denetlenmez, çıktıya girmez; sütun konumu serbest; "
                            "metin olmayan hücre yine INVALID_INPUT.",
}
ORNEK_GECERLI = "sorted-trips"
ORNEK_GECERSIZ = "decreasing-across-rows"
OGRETI = ("Her zaman hücresi hizmet gününün başından saniyeye çevrilir; 24 ve üstü saat ertesi günün saatidir, "
          "ayrı tarih yoktur. Seferin satırları metin değil sayısal sıra numarasıyla dizilir; dolu zamanlar o düzende "
          "azalmamalıdır. Süre uç satırların zamanlarından kesin hesaplanır ve yalnız sonda bir kez `half_up` "
          "yuvarlanır. Kurala uymayan tek bir hücre bütün girdiyi reddeder.")
KAYNAK = ("Alan adları ve zaman yazımı: GTFS Schedule başvuru belirtimi, `stop_times.txt` (`trip_id`, "
          "`stop_sequence`, `arrival_time`, `departure_time`; gece yarısından sonraki zaman 24 ve üstü saatle), "
          "gtfs.org, Apache-2.0. Beklenen sonuçlar beceri koşusundan önce elle saniye farkı ve uzun bölmeyle "
          "hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ve `decimal` ROUND_HALF_UP ile ayrı küçük "
          "bir hesap yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her zaman saat × 3600 + dakika × 60 + saniye ile saniyeye çevrildi, seferin satırları sıra
numarasının sayısal değerine göre dizildi, dolu zamanların azalmadığı denetlendi, uç satırlardan ilk kalkış ve son
varış seçildi, saniye farkı 60'a kesin bölündü ve `decimals` basamağına `half_up` yuvarlandı.
Çoğu vektörde sütunlar trip_id, stop_sequence, arrival_time, departure_time, stop_id; çıkış sütunları trip_id,
first_departure, last_arrival, duration_min, stops. Satırlar `sefer sıra varış/kalkış` diye kısaltıldı (`-` boş).

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (vektör yazılmadı):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; çıkışın sefer hücresi girdideki sefer metnidir.
- `decimals` > 0 iken 1 dakikanın altındaki sürenin tam kısmının yazımı (`0.50` mı `.50` mi) sözleşmede açık
  değil; böyle bir vektör yazılmadı (yalnız `decimals` 0 ile `0` ve yuvarlanınca 1 ve üstü olan değerler sınandı).
- Sıra deseni `^[0-9]{1,32}$` için sondaki satır sonu (`"1\\n"`) davranışı düzenli ifade lehçesine bağlı; vektör
  yok.
- `decimals` için JSON `2.0` geçersiz sayılır, ama vectors.json JCS ile yazıldığında `2.0` `2` olur ve girdi
  geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı.
- Sütun varlığı ve ad farklılığı kuralları satır sayısına bağlı yazılmamış; satırsız tabloda da uygulandı.

## sorted-trips
decimals 2. A1: 1 -/06:00:00, 2 06:07:00/06:08:00, 3 06:21:30/06:22:00, 4 06:35:15/-. Dolu dizi 06:00:00,
06:07:00, 06:08:00, 06:21:30, 06:22:00, 06:35:15 azalmıyor. İlk kalkış 06:00:00, son varış 06:35:15;
2115 s / 60 = 35.25 → `35.25`; 4 durak.
B7: 1 -/07:15:00, 2 07:40:00/-; 1500 s / 60 = 25 → `25.00`; 2 durak.

## interleaved-trips
decimals 1. Satır sırası: K2 3, K1 20, K2 1, K1 5, K2 2, K1 12, K2 4. K2 ilk görülür (satır 0), K1 sonra.
K2 sıraları 1, 2, 3, 4: 1 -/9:00:00, 2 09:10:00/09:10:30, 3 09:20:00/09:21:00, 4 09:33:20/-. İlk kalkış
`09:00:00` (iki basamaklı yazım); 32400 s → 34400 s, 2000 s / 60 = 33.333… → `33.3`; 4 durak.
K1 sıraları sayısal 5, 12, 20 (metin sırası 12, 20, 5 olsaydı 08:20, 08:21, 08:45, 08:00 azalırdı): 5 -/08:00:00,
12 08:20:00/08:21:00, 20 08:45:00/-. 2700 s / 60 = 45 → `45.0`; 3 durak.

## over-midnight
decimals 0. N1: 1 -/23:40:00 (85200 s), 2 24:05:00/24:06:00, 3 25:12:30/- (90750 s). 5550 s / 60 = 92.5 → tam
yarı, sıfırdan uzağa → `93`; son varış `25:12:30` aynen; 3 durak.
N2: 1 -/23:59:30 (86370 s), 2 24:01:00/- (86460 s); 90 s / 60 = 1.5 → `2`; 2 durak.

## decimals-range
decimals 8, hepsi 08:00:00 kalkışlı iki duraklı seferler. D1 son varış 08:01:20: 80 / 60 = 1.33333333|33… →
`1.33333333`. D2 08:01:40: 100 / 60 = 1.66666666|66… → 9. basamak 6 ≥ 5 → `1.66666667`. D3 08:02:00:
120 / 60 = 2 → `2.00000000`.
decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT.

## hour-range
decimals 8. M1: 1 -/0:00:00, 2 24:00:00/24:00:00, 3 47:59:59/-. 47 × 3600 + 59 × 60 + 59 = 172799 s;
172799 / 60 = 2879.98333333|33… → `2879.98333333`. İlk kalkış `00:00:00`, son varış `47:59:59`; 3 durak.
Hemen dışı: son varış `48:00:00` → INVALID_INPUT.

## sequence-digits
decimals 0. S1 sıraları girdide 32 dokuz, `0`, 31 dokuz; sayısal düzen 0 < 31 dokuz < 32 dokuz.
0 -/12:00:00, 31 dokuz 12:10:00/12:11:00, 32 dokuz 12:30:00/-. 1800 s / 60 = 30 → `30`; 3 durak.
S2 (iki satırlı sefer, min-stops): 1 -/13:00:00, 2 13:05:00/-; 300 s → `5`; 2 durak.
Hemen dışı: 33 basamaklı sıra (1 ve 32 sıfır) → INVALID_INPUT.

## no-rows
columns trip_id, stop_sequence, arrival_time, departure_time, stop_id; rows []; decimals 3 → columns trip_id,
first_departure, last_arrival, duration_min, stops; rows [].
Satırsızken departure_time sütunu yoksa → INVALID_INPUT.

## non-decreasing-times
decimals 0. Z1: 1 08:00:00/08:00:00, 2 08:00:00/08:00:00, 3 08:00:00/-; hepsi eşit, serbest; süre 0 → `0`;
3 durak. Z2: 1 -/09:00:00, 2 09:00:00/09:05:00, 3 09:05:00/-; dizi 09:00, 09:00, 09:05, 09:05; 300 s → `5`;
3 durak.
Geçersiz: ara satır varışı 07:59:00 < ilk kalkış 08:00:00; ara satırda varış 08:11:00 > kalkış 08:10:00.

## numeric-sequence-order
decimals 0. Girdi sırası Q 10, Q 007, Q 9. Sayısal 7, 9, 10: 7 -/08:00:00, 9 08:10:00/08:12:00,
10 08:30:00/-. 1800 s → `30`; 3 durak. Metin sırası (007, 10, 9) olsaydı 08:00, 08:30, 08:10 azalırdı.
Geçersiz: aynı seferde `2` ve `02` → yinelenen sıra.

## endpoint-fallback
decimals 0. F1: 1 10:00:00/10:05:00, 2 -/-, 3 -/-, 4 10:30:00/10:40:00. İlk kalkış ilk satırın kalkışı 10:05:00
(varış 10:00:00 değil), son varış son satırın varışı 10:30:00 (kalkış 10:40:00 değil); 1500 s → `25`. İki boş
ara satır durak sayısına girer: 4 durak.
F2: 1 10:00:00/-, 2 -/10:12:00. İlk kalkış boş → varış 10:00:00; son varış boş → kalkış 10:12:00; 720 s → `12`;
2 durak.
Geçersiz: son satırda iki zaman da boş.

## exact-equality
decimals 0. `T1`: 06:00:00 → 06:10:00, `10`; `t1`: 07:00:00 → 07:20:00, `20`; ` T1`: 08:00:00 → 08:30:00, `30`.
Üç ayrı sefer, her biri 2 durak, ilk görülme sırasıyla T1, t1, ` T1`. (Harf duyarsız ya da kırpılarak gruplansa
aynı seferde yinelenen sıra 1 ve 2 olurdu.)
Geçersiz: sefer hücresi sekme ve boşluk (`str.strip()` sonrası boş).

## half-up-rounding
decimals 0, hepsi 08:00:00 kalkışlı iki duraklı seferler: H1 08:00:30 (30 s, 0.5) → `1`; H2 08:00:29
(0.4833…) → `0`; H3 08:02:30 (2.5) → `3`; H4 08:01:29 (1.4833…) → `1`; H5 08:01:31 (1.5166…) → `2`;
H6 08:01:30 (1.5) → `2`.
decimals 1: G1 08:01:03 (63 s, 1.05) → `1.1`; G2 08:01:09 (1.15) → `1.2`; G3 08:00:57 (0.95) → `1.0`;
G4 08:01:02 (1.0333…) → `1.0`; G5 08:01:04 (1.0666…) → `1.1`; G6 08:02:21 (141 s, 2.35) → `2.4`.
s / 60 en çok iki kesir basamağıyla biter ya da 3 ve 6 ile yinelenir; bu yüzden tam yarı yalnız decimals 0 ve 1'de
görülür.

## single-digit-hour
decimals 0. U: 1 -/9:00:00, 2 9:59:59/10:00:00, 3 10:15:00/-. Sayısal 32400, 35999, 36000, 36900 azalmıyor
(metin karşılaştırmada `9:59:59` > `10:00:00` olurdu). İlk kalkış `09:00:00`; 4500 s → `75`; 3 durak.

## output-column-names
decimals 0. Tablo sütunları ` ` (tek boşluk), seq, arr, dep, stop_id. trip_column ` `, sequence seq, arrival arr,
departure dep; çıkış adları first_departure_column arr, last_arrival_column dep, duration_column stop_id,
stops_column seq (beşi ` `, arr, dep, stop_id, seq farklı; girdi adlarıyla aynı olmaları serbest).
W: 1 -/11:00:00, 2 11:45:00/-; 2700 s → `45`; 2 durak. Çıkış sütunları ` `, arr, dep, stop_id, seq.
Geçersiz: duration_column = trip_id (beş çıkış adı farklı değil); arrival_column = departure_column.

## unreferenced-columns
decimals 0. Sütun sırası stop_id, arrival_time, departure_time, shape_dist_traveled, stop_sequence, trip_id.
stop_id hücreleri `48:00:00`, iki boşluk, boş; shape_dist_traveled `abc`, boş, `-1`: denetlenmez.
E1: 1 -/14:00:00, 2 14:05:00/14:06:00, 3 14:20:00/-; 1200 s → `20`; 3 durak. Çıkışta stop_id ve shape yok.
Geçersiz: stop_id hücresi JSON sayısı 7 (metin olmayan hücre).
"""

COLS = ["trip_id", "stop_sequence", "arrival_time", "departure_time", "stop_id"]
OUT = ["trip_id", "first_departure", "last_arrival", "duration_min", "stops"]
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
R = lambda sefer, sira, varis, kalkis, durak="S": [sefer, sira, varis, kalkis, durak]  # noqa: E731


def B(tablo, ondalik, **ad):
    istek = {"table": tablo, "trip_column": "trip_id", "sequence_column": "stop_sequence",
             "arrival_column": "arrival_time", "departure_column": "departure_time",
             "first_departure_column": "first_departure", "last_arrival_column": "last_arrival",
             "duration_column": "duration_min", "stops_column": "stops", "decimals": ondalik}
    istek.update(ad)
    return istek


SONUC = lambda satirlar, sutunlar=OUT: {"table": T(sutunlar, satirlar)}  # noqa: E731
IKI = lambda sefer, son, kalkis="08:00:00": [R(sefer, "1", "", kalkis), R(sefer, "2", son, "")]  # noqa: E731


def TABAN(degis=None):
    """Geçerli taban sefer: T1 08:00:00 → 08:20:00; degis = {(satır, sütun): yeni değer}."""
    satirlar = [R("T1", "1", "", "08:00:00", "A"), R("T1", "2", "08:10:00", "08:11:00", "B"),
                R("T1", "3", "08:20:00", "", "C")]
    for (i, j), deger in (degis or {}).items():
        satirlar[i][j] = deger
    return T(COLS, satirlar)


DOKUZ32 = "9" * 32
DOKUZ31 = "9" * 31
H0 = [("H1", "08:00:30"), ("H2", "08:00:29"), ("H3", "08:02:30"), ("H4", "08:01:29"), ("H5", "08:01:31"),
      ("H6", "08:01:30")]
G1 = [("G1", "08:01:03"), ("G2", "08:01:09"), ("G3", "08:00:57"), ("G4", "08:01:02"), ("G5", "08:01:04"),
      ("G6", "08:02:21")]
COK = lambda ciftler: [r for s, son in ciftler for r in IKI(s, son)]  # noqa: E731
UNREF_COLS = ["stop_id", "arrival_time", "departure_time", "shape_dist_traveled", "stop_sequence", "trip_id"]

VEKTORLER = [
    # bölümler
    {"id": "sorted-trips", "case": "typical", "covers": ["sorted-trips"], "oracle": "sorted-trips",
     "input": B(T(COLS, [R("A1", "1", "", "06:00:00", "S1"), R("A1", "2", "06:07:00", "06:08:00", "S2"),
                         R("A1", "3", "06:21:30", "06:22:00", "S3"), R("A1", "4", "06:35:15", "", "S4"),
                         R("B7", "1", "", "07:15:00", "S4"), R("B7", "2", "07:40:00", "", "S1")]), 2),
     "expected": SONUC([["A1", "06:00:00", "06:35:15", "35.25", "4"], ["B7", "07:15:00", "07:40:00", "25.00", "2"]])},
    {"id": "interleaved-trips", "case": "typical",
     "covers": ["interleaved-trips", "numeric-sequence-order", "single-digit-hour"], "oracle": "interleaved-trips",
     "input": B(T(COLS, [R("K2", "3", "09:20:00", "09:21:00", "P3"), R("K1", "20", "08:45:00", "", "Q3"),
                         R("K2", "1", "", "9:00:00", "P1"), R("K1", "5", "", "08:00:00", "Q1"),
                         R("K2", "2", "09:10:00", "09:10:30", "P2"), R("K1", "12", "08:20:00", "08:21:00", "Q2"),
                         R("K2", "4", "09:33:20", "", "P4")]), 1),
     "expected": SONUC([["K2", "09:00:00", "09:33:20", "33.3", "4"], ["K1", "08:00:00", "08:45:00", "45.0", "3"]])},
    {"id": "over-midnight", "case": "typical", "covers": ["half-up-rounding", "over-midnight"],
     "oracle": "over-midnight",
     "input": B(T(COLS, [R("N1", "1", "", "23:40:00"), R("N1", "2", "24:05:00", "24:06:00"),
                         R("N1", "3", "25:12:30", ""), R("N2", "1", "", "23:59:30"), R("N2", "2", "24:01:00", "")]), 0),
     "expected": SONUC([["N1", "23:40:00", "25:12:30", "93", "3"], ["N2", "23:59:30", "24:01:00", "2", "2"]])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(COLS, COK([("D1", "08:01:20"), ("D2", "08:01:40"), ("D3", "08:02:00")])), 8),
     "expected": SONUC([["D1", "08:00:00", "08:01:20", "1.33333333", "2"],
                        ["D2", "08:00:00", "08:01:40", "1.66666667", "2"],
                        ["D3", "08:00:00", "08:02:00", "2.00000000", "2"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TABAN(), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TABAN(), -1)},
    {"id": "hour-range-max", "case": "boundary",
     "covers": ["decimals-range", "hour-range", "minute-second-range", "single-digit-hour"], "oracle": "hour-range",
     "input": B(T(COLS, [R("M1", "1", "", "0:00:00"), R("M1", "2", "24:00:00", "24:00:00"),
                         R("M1", "3", "47:59:59", "")]), 8),
     "expected": SONUC([["M1", "00:00:00", "47:59:59", "2879.98333333", "3"]])},
    {"id": "hour-48", "case": "invalid", "covers": ["hour-range"], "oracle": "sozlesme",
     "input": B(TABAN({(2, 2): "48:00:00"}), 2)},
    {"id": "minute-60", "case": "invalid", "covers": ["minute-second-range"], "oracle": "sozlesme",
     "input": B(TABAN({(1, 2): "08:60:00"}), 2)},
    {"id": "second-60", "case": "invalid", "covers": ["minute-second-range"], "oracle": "sozlesme",
     "input": B(TABAN({(1, 3): "08:11:60"}), 2)},
    {"id": "hour-three-digits", "case": "invalid", "covers": ["time-digits"], "oracle": "sozlesme",
     "input": B(TABAN({(0, 3): "008:00:00"}), 2)},
    {"id": "minute-one-digit", "case": "invalid", "covers": ["time-digits"], "oracle": "sozlesme",
     "input": B(TABAN({(0, 3): "8:0:00"}), 2)},
    {"id": "time-leading-space", "case": "invalid", "covers": ["time-digits"], "oracle": "sozlesme",
     "input": B(TABAN({(1, 2): " 08:10:00"}), 2)},
    {"id": "time-non-ascii-digit", "case": "invalid", "covers": ["time-digits"], "oracle": "sozlesme",
     "input": B(TABAN({(0, 3): "\u0668:00:00"}), 2)},
    {"id": "sequence-digits-max", "case": "boundary", "covers": ["min-stops", "sequence-digits"],
     "oracle": "sequence-digits",
     "input": B(T(COLS, [R("S1", DOKUZ32, "12:30:00", ""), R("S1", "0", "", "12:00:00"),
                         R("S1", DOKUZ31, "12:10:00", "12:11:00"), R("S2", "1", "", "13:00:00"),
                         R("S2", "2", "13:05:00", "")]), 0),
     "expected": SONUC([["S1", "12:00:00", "12:30:00", "30", "3"], ["S2", "13:00:00", "13:05:00", "5", "2"]])},
    {"id": "sequence-33-digits", "case": "invalid", "covers": ["sequence-digits"], "oracle": "sozlesme",
     "input": B(TABAN({(2, 1): "1" + "0" * 32}), 2)},
    {"id": "single-stop-trip", "case": "invalid", "covers": ["min-stops"], "oracle": "sozlesme",
     "input": B(T(COLS, TABAN()["rows"] + [R("T2", "1", "", "09:00:00", "D")]), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(COLS, []), 3), "expected": SONUC([])},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["trip_id", "stop_sequence", "arrival_time", "stop_id"], []), 3)},
    {"id": "equal-times", "case": "boundary", "covers": ["non-decreasing-times"], "oracle": "non-decreasing-times",
     "input": B(T(COLS, [R("Z1", "1", "08:00:00", "08:00:00"), R("Z1", "2", "08:00:00", "08:00:00"),
                         R("Z1", "3", "08:00:00", ""), R("Z2", "1", "", "09:00:00"),
                         R("Z2", "2", "09:00:00", "09:05:00"), R("Z2", "3", "09:05:00", "")]), 0),
     "expected": SONUC([["Z1", "08:00:00", "08:00:00", "0", "3"], ["Z2", "09:00:00", "09:05:00", "5", "3"]])},
    {"id": "decreasing-across-rows", "case": "invalid", "covers": ["non-decreasing-times"], "oracle": "sozlesme",
     "input": B(TABAN({(1, 2): "07:59:00"}), 2)},
    {"id": "arrival-after-departure", "case": "invalid", "covers": ["non-decreasing-times"], "oracle": "sozlesme",
     "input": B(TABAN({(1, 2): "08:11:00", (1, 3): "08:10:00"}), 2)},
    # uçlar
    {"id": "numeric-sequence-order", "case": "edge", "covers": ["numeric-sequence-order"],
     "oracle": "numeric-sequence-order",
     "input": B(T(COLS, [R("Q", "10", "08:30:00", "", "C"), R("Q", "007", "", "08:00:00", "A"),
                         R("Q", "9", "08:10:00", "08:12:00", "B")]), 0),
     "expected": SONUC([["Q", "08:00:00", "08:30:00", "30", "3"]])},
    {"id": "duplicate-sequence", "case": "invalid", "covers": ["numeric-sequence-order"], "oracle": "sozlesme",
     "input": B(TABAN({(2, 1): "02"}), 2)},
    {"id": "endpoint-fallback", "case": "edge", "covers": ["blank-intermediate-times", "endpoint-fallback"],
     "oracle": "endpoint-fallback",
     "input": B(T(COLS, [R("F1", "1", "10:00:00", "10:05:00"), R("F1", "2", "", ""), R("F1", "3", "", ""),
                         R("F1", "4", "10:30:00", "10:40:00"), R("F2", "1", "10:00:00", ""),
                         R("F2", "2", "", "10:12:00")]), 0),
     "expected": SONUC([["F1", "10:05:00", "10:30:00", "25", "4"], ["F2", "10:00:00", "10:12:00", "12", "2"]])},
    {"id": "endpoint-both-empty", "case": "invalid", "covers": ["endpoint-fallback"], "oracle": "sozlesme",
     "input": B(TABAN({(2, 2): ""}), 2)},
    {"id": "decreasing-after-blank", "case": "invalid", "covers": ["blank-intermediate-times", "non-decreasing-times"],
     "oracle": "sozlesme",
     "input": B(T(COLS, [R("T1", "1", "", "08:10:00"), R("T1", "2", "", ""), R("T1", "3", "08:05:00", "08:30:00"),
                         R("T1", "4", "08:40:00", "")]), 2)},
    {"id": "exact-trip-equality", "case": "edge", "covers": ["exact-equality"], "oracle": "exact-equality",
     "input": B(T(COLS, [R("T1", "1", "", "06:00:00"), R("t1", "1", "", "07:00:00"), R(" T1", "1", "", "08:00:00"),
                         R("T1", "2", "06:10:00", ""), R("t1", "2", "07:20:00", ""), R(" T1", "2", "08:30:00", "")]), 0),
     "expected": SONUC([["T1", "06:00:00", "06:10:00", "10", "2"], ["t1", "07:00:00", "07:20:00", "20", "2"],
                        [" T1", "08:00:00", "08:30:00", "30", "2"]])},
    {"id": "whitespace-trip", "case": "invalid", "covers": ["exact-equality"], "oracle": "sozlesme",
     "input": B(T(COLS, TABAN()["rows"] + IKI("\t ", "09:10:00", "09:00:00")), 2)},
    {"id": "half-up-integer", "case": "edge", "covers": ["decimals-range", "half-up-rounding"],
     "oracle": "half-up-rounding", "input": B(T(COLS, COK(H0)), 0),
     "expected": SONUC([[s, "08:00:00", son, d, "2"] for (s, son), d in zip(H0, ["1", "0", "3", "1", "2", "2"])])},
    {"id": "half-up-tenth", "case": "edge", "covers": ["half-up-rounding"], "oracle": "half-up-rounding",
     "input": B(T(COLS, COK(G1)), 1),
     "expected": SONUC([[s, "08:00:00", son, d, "2"]
                        for (s, son), d in zip(G1, ["1.1", "1.2", "1.0", "1.0", "1.1", "2.4"])])},
    {"id": "single-digit-hour", "case": "edge", "covers": ["single-digit-hour"], "oracle": "single-digit-hour",
     "input": B(T(COLS, [R("U", "1", "", "9:00:00"), R("U", "2", "9:59:59", "10:00:00"),
                         R("U", "3", "10:15:00", "")]), 0),
     "expected": SONUC([["U", "09:00:00", "10:15:00", "75", "3"]])},
    {"id": "output-names-reuse", "case": "edge", "covers": ["output-column-names"], "oracle": "output-column-names",
     "input": B(T([" ", "seq", "arr", "dep", "stop_id"], [["W", "1", "", "11:00:00", "X"],
                                                          ["W", "2", "11:45:00", "", "Y"]]), 0,
                trip_column=" ", sequence_column="seq", arrival_column="arr", departure_column="dep",
                first_departure_column="arr", last_arrival_column="dep", duration_column="stop_id",
                stops_column="seq"),
     "expected": SONUC([["W", "11:00:00", "11:45:00", "45", "2"]], [" ", "arr", "dep", "stop_id", "seq"])},
    {"id": "output-name-equals-trip", "case": "invalid", "covers": ["output-column-names"], "oracle": "sozlesme",
     "input": B(TABAN(), 2, duration_column="trip_id")},
    {"id": "unreferenced-columns", "case": "edge", "covers": ["unreferenced-columns"],
     "oracle": "unreferenced-columns",
     "input": B(T(UNREF_COLS, [["48:00:00", "", "14:00:00", "abc", "1", "E1"],
                               ["  ", "14:05:00", "14:06:00", "", "2", "E1"],
                               ["", "14:20:00", "", "-1", "3", "E1"]]), 0),
     "expected": SONUC([["E1", "14:00:00", "14:20:00", "20", "3"]])},
    {"id": "non-text-cell", "case": "invalid", "covers": ["unreferenced-columns"], "oracle": "sozlesme",
     "input": B(T(COLS, [R("T1", "1", "", "08:00:00", 7), R("T1", "2", "08:20:00", "", "B")]), 2)},
    # önkoşullar ve şema
    {"id": "column-case-mismatch", "case": "invalid", "oracle": "sozlesme",
     "input": B(TABAN(), 2, trip_column="Trip_id")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(TABAN(), 2, departure_column="arrival_time")},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(TABAN(), 2), "service_date": "20261218"}},
]
