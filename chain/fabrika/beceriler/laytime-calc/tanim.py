from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "laytime-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute allowed, used and remaining laytime hours and the despatch/exact/demurrage status for each port "
            "call row from quantity, daily rate, NOR, completion time, turn time and excluded hours, exactly.")
GOVDE = (
    "Her satırda (bir liman çağrısı) yük miktarı ve günlük orandan izinli laytime saatini, hazırlık bildirimi (NOR) "
    "artı bildirim bekleme süresinden (`turn_time_hours`) operasyon bitişine kadar geçen süreden hariç saatleri "
    "düşerek kullanılan saati, aradaki farkı ve durumunu hesaplar; dört yeni sütun (`allowed_column`, "
    "`used_column`, `balance_column`, `status_column`) olarak tablonun sonuna ekler. Diğer sütunlar ve satır sırası "
    "değişmez. Bütün alanlar zorunludur; başka alan yoktur.\n\n"
    "Birimler: miktar ton, oran ton/gün, süreler saat. Hariç saat hücresi kullanıcının önceden hesapladığı tek "
    "değerdir; beceri takvime bakmaz. Zaman hücreleri `YYYY-MM-DDTHH:MM` (desen "
    "`^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}$`, büyük `T`; saniye, saat dilimi, kayma yok), yıl 0001–9999, "
    "gün o ayda geçerli (proleptik Gregoryen: 4'e bölünen yıl artık, 100'e bölünen değil, 400'e bölünen artık), "
    "saat 00–23, dakika 00–59; bütün zamanlar aynı yerel saattir.\n\n"
    "Hesap (kesin kesir): M = bitiş − NOR (dakika farkı / 60); g = M − `turn_time_hours`; g < 0 ise Ge = 0, değilse "
    "Ge = g. İzinli A = miktar / oran × 24; kullanılan K = Ge − hariç; kalan R = A − K. Durum kesin R ile: R > 0 "
    "`despatch`, R = 0 `exact`, R < 0 `demurrage`. A, K, R `decimals` (0–8) kesir basamağına `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanıp tam o kadar kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz; negatif "
    "sıfır `0.00` yazılır, durum yine `demurrage`'dır.\n\n"
    "Önkoşullar: ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (`-0` sıfırdır); miktar ve oran > 0; hariç ≥ 0; "
    "`turn_time_hours` ondalık metin ve ≥ 0 (JSON sayısı geçmez); kimlik hücresi boş olmayan metin (yinelenen "
    "kimlik serbest, satırlar bağımsız). Bitiş NOR'dan önce olamaz (eşit olabilir). Hariç saat Ge'den büyükse girdi "
    "geçersizdir (eşitse K = 0). Altı girdi sütunu tabloda vardır ve birbirinden farklıdır; dört yeni sütun "
    "tabloda yoktur ve birbirinden farklıdır; adlar birebir dizgi eşitliğiyle eşleşir. Yazılacak bir değer 32 tam "
    "basamağı aşarsa girdi geçersizdir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız "
    "tablo: dört sütun adı eklenir, alanlar yine doğrulanır.\n\n"
    "Kapsam dışı: takvim bazlı hariç tutma, \"bir kez demurajda hep demurajda\", tersinir laytime, NOR geçerliliği, "
    "despatch ve demuraj bedeli, saat dilimi çevirisi ve sözleşme yorumu.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "quantity_column", "rate_column", "nor_column", "completion_column",
                 "excluded_hours_column", "turn_time_hours", "allowed_column", "used_column", "balance_column",
                 "status_column", "decimals"],
    "description": "Liman çağrısı tablosu, altı girdi sütununun ve dört yeni sütunun adları, bildirim bekleme "
                   "süresi (saat, ondalık metin) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "quantity_column": SUTUN_ADI, "rate_column": SUTUN_ADI,
        "nor_column": SUTUN_ADI, "completion_column": SUTUN_ADI, "excluded_hours_column": SUTUN_ADI,
        "turn_time_hours": {"type": "string", "pattern": ONDALIK},
        "allowed_column": SUTUN_ADI, "used_column": SUTUN_ADI, "balance_column": SUTUN_ADI,
        "status_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["demurrage", "despatch", "exact"]
SINIRLAR = ["completion-vs-nor", "decimals-range", "excluded-nonnegative", "excluded-vs-elapsed",
            "fraction-digits-max", "integer-digits-max", "no-rows", "positive-quantity-rate",
            "start-after-completion", "time-range", "turn-time-range"]
UCLAR = ["column-order", "decimal-forms", "duplicate-ids", "exact-names", "half-up-tie", "leap-year",
         "minute-precision", "rounded-zero-status", "year-crossing"]
KAPSAM = {
    "despatch": "Kesin R > 0: izinli süre kullanılandan fazla (sözleşme Örnek 1 V1, Örnek 2).",
    "exact": "Kesin R = 0: izinli süre tam kullanılmış (Örnek 1 V2).",
    "demurrage": "Kesin R < 0: kullanılan süre izinliyi aşmış; büyük ve küçük aşımlar.",
    "completion-vs-nor": "Bitiş = NOR geçerli (M = 0); bitiş NOR'dan bir dakika önce INVALID_INPUT.",
    "start-after-completion": "Laytime başlangıcı bitişe eşit (g = 0), bir dakika sonra (g < 0 → Ge = 0) ve bir "
                              "dakika önce (Ge = 1/60).",
    "excluded-vs-elapsed": "Hariç = Ge geçerli (K = 0), Ge = 0 iken hariç 0 geçerli; Ge'yi 0.00000001 aşan hariç "
                           "INVALID_INPUT.",
    "excluded-nonnegative": "Hariç `0` ve `-0` geçerli; `-0.00000001` INVALID_INPUT.",
    "positive-quantity-rate": "Miktar `0.00000001` geçerli; miktar `0`, oran `-0` INVALID_INPUT.",
    "turn-time-range": "`turn_time_hours` `-0` (sıfır) ve `0.00000001` geçerli; `-0.00000001` ve satırsız "
                       "tabloda `-1` INVALID_INPUT; JSON sayısı `6` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yazılmaz) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "time-range": "`0001-01-01T00:00` ile `9999-12-31T23:59` arası tam aralık; yıl `0000`, saat `24:00` "
                  "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı miktar, hariç ve `turn_time_hours` kesin; 9 kesir basamağı "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı izinli ve kalan süre geçerli; bölmeyle ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir, `rows` boş; `turn_time_hours` `-1` yine INVALID_INPUT.",
    "leap-year": "1900 ve 2100 artık değil, 2000 ve 2024 artık; `2024-02-29` geçerli, `2026-02-29` ve "
                 "`1900-02-29` INVALID_INPUT.",
    "year-crossing": "31 Aralık'tan 1 Ocak'a geçen süre takvim dakika farkıyla.",
    "minute-precision": "Dakikalı süreler kesin kesir (7/60, 59/60) olarak hesaplanır, yalnız yazımda yuvarlanır.",
    "rounded-zero-status": "Yuvarlanınca `0.00` olan kesin negatif R `demurrage`, kesin pozitif R `despatch` kalır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: R −0.005 → `-0.01`, 0.005 → `0.01`, K 24.005 → `24.01`, A 37.5 → "
                   "`38`.",
    "decimal-forms": "`007000`, `12000.000`, `06.00`, `000.50`, `-0` sayısal değeriyle; hücreler aynen kalır.",
    "duplicate-ids": "Aynı kimlikli satırlar ayrı hesaplanır; yalnız boşluk olan kimlik `\" \"` geçerli ve aynen "
                     "taşınır.",
    "column-order": "Girdi sütunları tabloda herhangi sırada; adı geçmeyen sütun (boş ve metin hücreli) "
                    "denetlenmez ve yerinde kalır.",
    "exact-names": "Ad `\" \"` kimlik sütunu olarak bulunur; `ton` ile `Ton` ayrı; tabloda `durum` varken "
                   "`Durum` yeni sütun olarak geçerli, `durum` INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "completion-before-nor"
OGRETI = ("Laytime sayımı NOR artı bildirim bekleme süresinde başlar; bitişe kadar geçen süreden önceden hesaplanmış "
          "hariç saatler düşülür ve sonuç miktar / günlük oran × 24 saatlik izinli süreyle karşılaştırılır. Bütün "
          "aritmetik kesin kesirle yapılır, yalnız yazımda `half_up` yuvarlanır; durum yuvarlanmamış farktan "
          "belirlenir. Tek bir bozuk hücre ya da tutarsız satır bütün girdiyi reddeder.")
KAYNAK = ("Oran bazlı laytime'ın genel tanımı (izinli süre = yük miktarı / anlaşılan günlük oran; sayım hazırlık "
          "bildiriminden belirli bir bekleme süresi sonra başlar; hariç tutulan süreler düşülür), kendi sözlerimizle; "
          "BIMCO Laytime Definitions, çarter parti formları ya da ticari yazılımlardan metin veya tablo alınmadı. "
          "Takvim: proleptik Gregoryen artık yıl kuralı. Beklenen değerler beceri koşusundan önce elle hesaplandı "
          "(gün sayımı, dakika farkı, kesir); ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ve "
          "`datetime` ile ayrı bir kesin hesapla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

N32 = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. M = bitiş − NOR (gün × 24 + saat + dakika / 60, kesin), g = M − turn, Ge = max(g, 0) (g < 0 ise
0), A = miktar / oran × 24, K = Ge − hariç, R = A − K. Durum kesin R'nin işaretinden. Yazım `half_up` (tam yarıda
sıfırdan uzağa), tam `decimals` kesir basamağı, negatif sıfır yazılmaz.
Sütunlar aksi belirtilmedikçe sefer, ton, oran, nor, bitis, haric; yeni sütunlar izinli, kullanilan, kalan, durum.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunlar için vektör yazılmadı):
- NOR + `turn_time_hours` takvimde 9999-12-31T23:59'u aşarsa ne olacağı söylenmiyor (hesap M − turn ile
  yapılabildiğinden geçerli sayılması olası ama yazılı değil); sınanmadı.
- `turn_time_hours` için üst sınır yazılmamış; büyük değer (ör. 1000000) sınanmadı.
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- Not: `decimals` için JSON `2.0` geçersiz vektörü yazılmadı; vectors.json JCS ile yazıldığından `2.0`, `2` olur
  ve girdi geçerli hâle gelir. Bu kural yalnız burada not edilmiştir.

## contract-example-1
Sözleşme Örnek 1 aynen. turn 6, decimals 2.
V1: A = 30000 / 10000 × 24 = 72. 1 Mart 08:00 → 4 Mart 20:00 = 3 gün 12 saat = 84; Ge = 78; K = 68; R = 4 →
72.00, 68.00, 4.00, despatch.
V2: A = 25000 / 8000 × 24 = 75. 2026 artık değil: 27 Şubat 22:30 → 2 Mart 22:30 = 72, → 3 Mart 10:15 = 11.75;
M = 83.75; Ge = 77.75; K = 75; R = 0 → 75.00, 75.00, 0.00, exact.
V3: A = 288/7 = 41.142857… → 41.14. M = 48, Ge = 42, K = 41.146 → 41.15. R = −11/3500 = −0.00314… → 0.00,
demurrage (kesin R < 0).

## contract-example-2
Sözleşme Örnek 2 aynen. turn 12, decimals 0. Sütunlar id, q, r, nor, done, exc; yeni A, K, R, S.
L1: A = 24; M = 8, g = −4 → Ge = 0; K = 0; R = 24 → 24, 0, 24, despatch.
L2: A = 10000 / 6400 × 24 = 37.5 → 38. 2024 artık: 28 Şubat 12:00 → 1 Mart 12:00 = 48; Ge = 36; K = 36; R = 1.5 →
2; despatch.

## demurrage-typical
turn 6, decimals 2.
D1: A = 20000 / 10000 × 24 = 48. 10 Mayıs 06:00 → 13 Mayıs 06:00 = 72, → 18:30 = 12.5; M = 84.5; Ge = 78.5;
K = 78.5 − 12.25 = 66.25; R = −18.25 → 48.00, 66.25, -18.25, demurrage.
D2: A = 9000 / 6000 × 24 = 36. 30 Haziran 20:00 → 1 Temmuz 20:00 = 24, → 2 Temmuz 09:45 = 13.75; M = 37.75;
Ge = 31.75; K = 31.75; R = 4.25 → 36.00, 31.75, 4.25, despatch.
D3: A = 7500 / 5000 × 24 = 36. M = 48; Ge = 42; K = 42 − 5.5 = 36.5; R = −0.5 → 36.00, 36.50, -0.50, demurrage.

## decimals-eight
turn `-0` (= 0), decimals 8.
E1: A = 10000 / 7000 × 24 = 240/7 = 34.285714|285714… → 8 basamak 34.28571428, 9. basamak 5 ve ardı 714… >
yarı → 34.28571429. M = 1 gün 11 saat 7 dakika = 35 + 7/60; Ge = M; K = 35 + 7/60 − 0.75 = 34 + 11/30 =
34.3666666|6… → 34.36666667. R = 240/7 − 1031/30 = 2/7 − 11/30 = (60 − 77)/210 = −17/210 = −0.08095238|095… →
-0.08095238, demurrage.
E2 (tam zaman aralığı): 0001-01-01 → 9999-12-31 = 3652058 gün (gün sırası 3652059 − 1). M = 3652058 × 24 + 23 +
59/60 = 87649392 + 23 + 0.98333… = 87649415.98333333|3… → K = 87649415.98333333. A = 10000 / 1 × 24 = 240000 →
240000.00000000. R = 240000 − 87649415.98333… = −87409415.98333333|3… → -87409415.98333333, demurrage.

## start-vs-completion
turn 6, decimals 2. Hepsinde hariç 0.
E: NOR = bitiş (12:00) → M = 0, g = −6 → Ge = 0; A = 1000 / 1000 × 24 = 24; K = 0; R = 24 → 24.00, 0.00,
24.00, despatch.
S0: A = 2500 / 5000 × 24 = 12. M = 6 → g = 0 → Ge = 0; K = 0; R = 12 → 12.00, 0.00, 12.00, despatch.
S-: M = 5 + 59/60 → g = −1/60 < 0 → Ge = 0 → 12.00, 0.00, 12.00, despatch.
S+: M = 6 + 1/60 → Ge = 1/60 = 0.01666… → K 0.02; R = 12 − 1/60 = 11.98333… → 11.98; despatch.
Bitiş 11:59, NOR 12:00 → bitiş NOR'dan önce → INVALID_INPUT.

## excluded-equals-elapsed
turn 6, decimals 2, A = 3000 / 3000 × 24 = 24.
X1: M = 16, Ge = 10, hariç 10 = Ge → K = 0; R = 24 → 24.00, 0.00, 24.00, despatch.
X2: M = 5, g = −1 → Ge = 0, hariç 0 = Ge → K = 0; R = 24 → aynı.
X1 hariç 10.00000001 > Ge → INVALID_INPUT. X2 hariç 0.00000001 > Ge = 0 → INVALID_INPUT.

## fraction-digits-max
turn 0.00000001, decimals 8.
F1: A = 1.00000001 / 24 × 24 = 1.00000001. M = 1, Ge = 0.99999999, hariç 0.99999999 = Ge → K = 0;
R = 1.00000001 → 1.00000001, 0.00000000, 1.00000001, despatch.
F2: miktar 0.00000001, oran 8·10^15: A = 0.00000024 / 8·10^15 = 3·10^-23 → 0.00000000. M = 0, g = −0.00000001
→ Ge = 0; K = 0; R = 3·10^-23 > 0 → 0.00000000, despatch (yuvarlanmış sıfır, kesin pozitif).
Miktar 1.000000001 (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
turn 0, decimals 2, N = 32 dokuz. NOR = bitiş → Ge = 0, K = 0.
I1: miktar N.4, oran 24 → A = N.4 → N.40; K 0.00; R = N.4 → N.40; despatch (32 tam basamak).
Miktar 10^31 (1 ve 31 sıfır), oran 2.4 → A = 10^31 × 10 = 10^32 → 33 tam basamak → INVALID_INPUT.
Miktar N.995, oran 24 → A = N.995 → half_up → N + 0.01 = 10^32 → 33 basamak → INVALID_INPUT.

## no-rows
turn 6, decimals 2, rows [] → sütunlar + izinli, kullanilan, kalan, durum; rows [].
Satırsız, turn −1 → INVALID_INPUT.

## rounding-near-zero
turn 0, decimals 2, A = 1000 / 1000 × 24 = 24.00; M = 1 Ekim 00:00 → 2 Ekim 00:30 = 24.5 = Ge.
Z1: hariç 0.495 → K = 24.005 → tam yarı → 24.01; R = −0.005 → tam yarı, sıfırdan uzağa → -0.01, demurrage.
Z2: hariç 0.496 → K = 24.004 → 24.00; R = −0.004 → 0.00 (negatif sıfır yazılmaz), demurrage.
Z3: hariç 0.504 → K = 23.996 → 24.00; R = 0.004 → 0.00, despatch.
Z4: hariç 0.505 → K = 23.995 → tam yarı → 24.00; R = 0.005 → 0.01, despatch.

## leap-century
turn 0, decimals 0, A = 24, hariç 0.
C1: 1900 artık değil (100'e bölünür, 400'e bölünmez): 28 Şubat → 1 Mart = 24 → K 24, R 0, exact.
C2: 2000 artık (400'e bölünür): 28 Şubat → 1 Mart = 48 → K 48, R −24, demurrage.
C3: 2024-02-29T06:00 (geçerli) → 2024-03-01T06:00 = 24 → exact.
C4: 2100 artık değil: 28 Şubat → 1 Mart = 24 → exact.
`2026-02-29T10:00` ve `1900-02-29T00:00` → INVALID_INPUT.

## decimal-forms
turn `06.00` = 6, decimals 2.
P1: miktar 007000 = 7000, oran 0003500 = 3500 → A = 48. 31 Aralık 2025 23:30 → 3 Ocak 2026 05:30: 31 Ara 23:30
→ 2 Oca 23:30 = 48, → 3 Oca 05:30 = 6; M = 54; Ge = 48; hariç −0 = 0 → K = 48; R = 0 → 48.00, 48.00, 0.00,
exact.
P2: miktar 12000.000, oran 12000 → A = 24. 31 Ara 23:30 → 1 Oca 06:30 = 7; Ge = 1; hariç 000.50 → K = 0.5;
R = 23.5 → 24.00, 0.50, 23.50, despatch.
Hariç −0.00000001 → INVALID_INPUT.

## duplicate-ids
Sütunlar not, bitis, haric, sefer, nor, oran, ton (karışık sıra); turn 6, decimals 1. not sütunu denetlenmez.
Satır 1 (V1): A = 12000 / 24000 × 24 = 12. M = 24, Ge = 18, K = 18, R = −6 → 12.0, 18.0, -6.0, demurrage.
Satır 2 (V1 yine): M = 18, Ge = 12, hariç 2 → K = 10; R = 2 → 12.0, 10.0, 2.0, despatch.
Satır 3 (kimlik " "): A = 24; M = 6, g = 0 → Ge = 0; K = 0; R = 24 → 24.0, 0.0, 24.0, despatch.

## exact-names
Sütunlar " ", ton, Ton, oran, nor, bitis, haric, durum; kimlik sütunu " ", miktar ton (Ton değil), yeni durum
sütunu Durum (tablodaki durum'dan farklı ad). turn 6, decimals 2.
A = 1000 / 1000 × 24 = 24; 1 Kasım 00:00 → 2 Kasım 06:00 = 30; Ge = 24; K = 24; R = 0 → 24.00, 24.00, 0.00,
exact. status_column `durum` (tabloda var) → INVALID_INPUT.
"""

SUT = ["sefer", "ton", "oran", "nor", "bitis", "haric"]
YENI = ["izinli", "kullanilan", "kalan", "durum"]


def L(satirlar, turn="6", ondalik=2, sutunlar=SUT, ad=("sefer", "ton", "oran", "nor", "bitis", "haric"),
      yeni=("izinli", "kullanilan", "kalan", "durum")):
    return {"table": {"columns": sutunlar, "rows": satirlar}, "id_column": ad[0], "quantity_column": ad[1],
            "rate_column": ad[2], "nor_column": ad[3], "completion_column": ad[4], "excluded_hours_column": ad[5],
            "turn_time_hours": turn, "allowed_column": yeni[0], "used_column": yeni[1], "balance_column": yeni[2],
            "status_column": yeni[3], "decimals": ondalik}


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": {"columns": sutunlar, "rows": [s + r for s, r in zip(satirlar, sonuclar)]}}


def GECERSIZ(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


TEK = [["V1", "30000", "10000", "2026-03-01T08:00", "2026-03-04T20:00", "10"]]


def TEKH(**hucre):
    sira = {"id": 0, "q": 1, "r": 2, "nor": 3, "done": 4, "exc": 5}
    satir = list(TEK[0])
    for k, v in hucre.items():
        satir[sira[k]] = v
    return [satir]


ORNEK1 = [["V1", "30000", "10000", "2026-03-01T08:00", "2026-03-04T20:00", "10"],
          ["V2", "25000", "8000", "2026-02-27T22:30", "2026-03-03T10:15", "2.75"],
          ["V3", "12000", "7000", "2026-03-10T00:00", "2026-03-12T00:00", "0.854"]]
ORNEK2 = [["L1", "5000", "5000", "2026-01-05T10:00", "2026-01-05T18:00", "0"],
          ["L2", "10000", "6400", "2024-02-28T12:00", "2024-03-01T12:00", "0"]]
O2_SUT = ["id", "q", "r", "nor", "done", "exc"]
O2_AD = ("id", "q", "r", "nor", "done", "exc")
O2_YENI = ("A", "K", "R", "S")
DEM = [["D1", "20000", "10000", "2026-05-10T06:00", "2026-05-13T18:30", "12.25"],
       ["D2", "9000", "6000", "2026-06-30T20:00", "2026-07-02T09:45", "0"],
       ["D3", "7500", "5000", "2026-08-01T00:00", "2026-08-03T00:00", "5.5"]]
SEKIZ = [["E1", "10000", "7000", "2026-03-01T00:00", "2026-03-02T11:07", "0.75"],
         ["E2", "10000", "1", "0001-01-01T00:00", "9999-12-31T23:59", "0"]]
BASLA = [["E", "1000", "1000", "2026-04-01T12:00", "2026-04-01T12:00", "0"],
         ["S0", "2500", "5000", "2026-04-02T00:00", "2026-04-02T06:00", "0"],
         ["S-", "2500", "5000", "2026-04-02T00:00", "2026-04-02T05:59", "0"],
         ["S+", "2500", "5000", "2026-04-02T00:00", "2026-04-02T06:01", "0"]]
HARIC = [["X1", "3000", "3000", "2026-04-10T00:00", "2026-04-10T16:00", "10"],
         ["X2", "3000", "3000", "2026-04-10T00:00", "2026-04-10T05:00", "0"]]
KESIR = [["F1", "1.00000001", "24", "2026-09-01T00:00", "2026-09-01T01:00", "0.99999999"],
         ["F2", "0.00000001", "8000000000000000", "2026-09-01T00:00", "2026-09-01T00:00", "0"]]
BUYUK = [["I1", N32 + ".4", "24", "2026-10-10T10:00", "2026-10-10T10:00", "0"]]
SIFIR = [["Z1", "1000", "1000", "2026-10-01T00:00", "2026-10-02T00:30", "0.495"],
         ["Z2", "1000", "1000", "2026-10-01T00:00", "2026-10-02T00:30", "0.496"],
         ["Z3", "1000", "1000", "2026-10-01T00:00", "2026-10-02T00:30", "0.504"],
         ["Z4", "1000", "1000", "2026-10-01T00:00", "2026-10-02T00:30", "0.505"]]
ARTIK = [["C1", "1000", "1000", "1900-02-28T00:00", "1900-03-01T00:00", "0"],
         ["C2", "1000", "1000", "2000-02-28T00:00", "2000-03-01T00:00", "0"],
         ["C3", "1000", "1000", "2024-02-29T06:00", "2024-03-01T06:00", "0"],
         ["C4", "1000", "1000", "2100-02-28T00:00", "2100-03-01T00:00", "0"]]
BICIM = [["P1", "007000", "0003500", "2025-12-31T23:30", "2026-01-03T05:30", "-0"],
         ["P2", "12000.000", "12000", "2025-12-31T23:30", "2026-01-01T06:30", "000.50"]]
KARISIK_SUT = ["not", "bitis", "haric", "sefer", "nor", "oran", "ton"]
KARISIK = [["", "2026-03-02T00:00", "0", "V1", "2026-03-01T00:00", "24000", "12000"],
           ["abc", "2026-03-01T18:00", "2", "V1", "2026-03-01T00:00", "24000", "12000"],
           ["x", "2026-03-01T06:00", "0", " ", "2026-03-01T00:00", "1000", "1000"]]
AD_SUT = [" ", "ton", "Ton", "oran", "nor", "bitis", "haric", "durum"]
AD_SATIR = [["A", "1000", "x", "1000", "2026-11-01T00:00", "2026-11-02T06:00", "0", "eski"]]
AD_AD = (" ", "ton", "oran", "nor", "bitis", "haric")

VEKTORLER = [
    # tipik
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["demurrage", "despatch", "exact", "leap-year", "minute-precision", "rounded-zero-status"],
     "input": L(ORNEK1, "6", 2, yeni=("izinli_saat", "kullanilan_saat", "kalan_saat", "durum")),
     "expected": SONUC(SUT + ["izinli_saat", "kullanilan_saat", "kalan_saat", "durum"], ORNEK1,
                       [["72.00", "68.00", "4.00", "despatch"], ["75.00", "75.00", "0.00", "exact"],
                        ["41.14", "41.15", "0.00", "demurrage"]])},
    {"id": "contract-example-2", "case": "typical", "oracle": "contract-example-2",
     "covers": ["decimals-range", "despatch", "half-up-tie", "leap-year", "start-after-completion"],
     "input": L(ORNEK2, "12", 0, O2_SUT, O2_AD, O2_YENI),
     "expected": SONUC(O2_SUT + list(O2_YENI), ORNEK2,
                       [["24", "0", "24", "despatch"], ["38", "36", "2", "despatch"]])},
    {"id": "demurrage-typical", "case": "typical", "oracle": "demurrage-typical", "covers": ["demurrage", "despatch"],
     "input": L(DEM),
     "expected": SONUC(SUT + YENI, DEM, [["48.00", "66.25", "-18.25", "demurrage"],
                                         ["36.00", "31.75", "4.25", "despatch"],
                                         ["36.00", "36.50", "-0.50", "demurrage"]])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "oracle": "decimals-eight",
     "covers": ["decimals-range", "demurrage", "minute-precision", "time-range", "turn-time-range"],
     "input": L(SEKIZ, "-0", 8),
     "expected": SONUC(SUT + YENI, SEKIZ,
                       [["34.28571429", "34.36666667", "-0.08095238", "demurrage"],
                        ["240000.00000000", "87649415.98333333", "-87409415.98333333", "demurrage"]])},
    GECERSIZ("decimals-nine", L(TEK, "6", 9), ["decimals-range"]),
    GECERSIZ("decimals-negative", L(TEK, "6", -1), ["decimals-range"]),
    {"id": "start-vs-completion", "case": "boundary", "oracle": "start-vs-completion",
     "covers": ["completion-vs-nor", "despatch", "minute-precision", "start-after-completion"],
     "input": L(BASLA),
     "expected": SONUC(SUT + YENI, BASLA, [["24.00", "0.00", "24.00", "despatch"],
                                           ["12.00", "0.00", "12.00", "despatch"],
                                           ["12.00", "0.00", "12.00", "despatch"],
                                           ["12.00", "0.02", "11.98", "despatch"]])},
    GECERSIZ("completion-before-nor",
             L([["E", "1000", "1000", "2026-04-01T12:00", "2026-04-01T11:59", "0"]]), ["completion-vs-nor"]),
    {"id": "excluded-equals-elapsed", "case": "boundary", "oracle": "excluded-equals-elapsed",
     "covers": ["despatch", "excluded-vs-elapsed", "start-after-completion"],
     "input": L(HARIC),
     "expected": SONUC(SUT + YENI, HARIC, [["24.00", "0.00", "24.00", "despatch"],
                                           ["24.00", "0.00", "24.00", "despatch"]])},
    GECERSIZ("excluded-above-elapsed",
             L([["X1", "3000", "3000", "2026-04-10T00:00", "2026-04-10T16:00", "10.00000001"]]),
             ["excluded-vs-elapsed"]),
    GECERSIZ("excluded-with-zero-elapsed",
             L([["X2", "3000", "3000", "2026-04-10T00:00", "2026-04-10T05:00", "0.00000001"]]),
             ["excluded-vs-elapsed", "start-after-completion"]),
    {"id": "fraction-digits-max", "case": "boundary", "oracle": "fraction-digits-max",
     "covers": ["despatch", "excluded-vs-elapsed", "fraction-digits-max", "positive-quantity-rate",
                "rounded-zero-status", "turn-time-range"],
     "input": L(KESIR, "0.00000001", 8),
     "expected": SONUC(SUT + YENI, KESIR, [["1.00000001", "0.00000000", "1.00000001", "despatch"],
                                           ["0.00000000", "0.00000000", "0.00000000", "despatch"]])},
    GECERSIZ("fraction-digits-over", L(TEKH(q="1.000000001")), ["fraction-digits-max"]),
    GECERSIZ("quantity-zero", L(TEKH(q="0")), ["positive-quantity-rate"]),
    GECERSIZ("rate-negative-zero", L(TEKH(r="-0")), ["positive-quantity-rate"]),
    GECERSIZ("turn-negative-tiny", L(TEK, "-0.00000001"), ["turn-time-range"]),
    GECERSIZ("excluded-negative-tiny", L(TEKH(exc="-0.00000001")), ["excluded-nonnegative"]),
    {"id": "integer-digits-max", "case": "boundary", "oracle": "integer-digits-max",
     "covers": ["despatch", "integer-digits-max"],
     "input": L(BUYUK, "0", 2),
     "expected": SONUC(SUT + YENI, BUYUK, [[N32 + ".40", "0.00", N32 + ".40", "despatch"]])},
    GECERSIZ("integer-digits-over",
             L([["I2", "1" + "0" * 31, "2.4", "2026-10-10T10:00", "2026-10-10T10:00", "0"]], "0", 2),
             ["integer-digits-max"]),
    GECERSIZ("integer-digits-over-by-rounding",
             L([["I3", N32 + ".995", "24", "2026-10-10T10:00", "2026-10-10T10:00", "0"]], "0", 2),
             ["integer-digits-max"]),
    {"id": "no-rows", "case": "boundary", "oracle": "no-rows", "covers": ["no-rows"],
     "input": L([]), "expected": {"table": {"columns": SUT + YENI, "rows": []}}},
    GECERSIZ("no-rows-bad-turn", L([], "-1"), ["no-rows", "turn-time-range"]),
    GECERSIZ("time-hour-24", L(TEKH(done="2026-03-04T24:00")), ["time-range"]),
    GECERSIZ("time-year-zero", L(TEKH(nor="0000-12-31T23:59")), ["time-range"]),
    GECERSIZ("time-space-separator", L(TEKH(nor="2026-03-01 08:00")), ["time-range"]),
    GECERSIZ("time-empty", L(TEKH(done="")), ["time-range"]),
    # uçlar
    {"id": "rounding-near-zero", "case": "edge", "oracle": "rounding-near-zero",
     "covers": ["demurrage", "despatch", "half-up-tie", "rounded-zero-status"],
     "input": L(SIFIR, "0", 2),
     "expected": SONUC(SUT + YENI, SIFIR, [["24.00", "24.01", "-0.01", "demurrage"],
                                           ["24.00", "24.00", "0.00", "demurrage"],
                                           ["24.00", "24.00", "0.00", "despatch"],
                                           ["24.00", "24.00", "0.01", "despatch"]])},
    {"id": "leap-century", "case": "edge", "oracle": "leap-century",
     "covers": ["decimals-range", "demurrage", "exact", "leap-year"],
     "input": L(ARTIK, "0", 0),
     "expected": SONUC(SUT + YENI, ARTIK, [["24", "24", "0", "exact"], ["24", "48", "-24", "demurrage"],
                                           ["24", "24", "0", "exact"], ["24", "24", "0", "exact"]])},
    GECERSIZ("time-feb-29-non-leap", L(TEKH(nor="2026-02-29T10:00")), ["leap-year"]),
    GECERSIZ("time-century-feb-29", L(TEKH(nor="1900-02-28T08:00", done="1900-02-29T00:00")), ["leap-year"]),
    {"id": "decimal-forms", "case": "edge", "oracle": "decimal-forms",
     "covers": ["decimal-forms", "excluded-nonnegative", "exact", "year-crossing"],
     "input": L(BICIM, "06.00", 2),
     "expected": SONUC(SUT + YENI, BICIM, [["48.00", "48.00", "0.00", "exact"],
                                           ["24.00", "0.50", "23.50", "despatch"]])},
    {"id": "duplicate-ids", "case": "edge", "oracle": "duplicate-ids",
     "covers": ["column-order", "demurrage", "despatch", "duplicate-ids"],
     "input": L(KARISIK, "6", 1, KARISIK_SUT),
     "expected": SONUC(KARISIK_SUT + YENI, KARISIK, [["12.0", "18.0", "-6.0", "demurrage"],
                                                     ["12.0", "10.0", "2.0", "despatch"],
                                                     ["24.0", "0.0", "24.0", "despatch"]])},
    {"id": "exact-names", "case": "edge", "oracle": "exact-names", "covers": ["exact", "exact-names"],
     "input": L(AD_SATIR, "6", 2, AD_SUT, AD_AD, ("izinli", "kullanilan", "kalan", "Durum")),
     "expected": SONUC(AD_SUT + ["izinli", "kullanilan", "kalan", "Durum"], AD_SATIR,
                       [["24.00", "24.00", "0.00", "exact"]])},
    GECERSIZ("status-column-exists", L(AD_SATIR, "6", 2, AD_SUT, AD_AD), ["exact-names"]),
    # alanlar arası ve şema
    GECERSIZ("input-columns-same", L(TEK, ad=("sefer", "ton", "oran", "nor", "nor", "haric"))),
    GECERSIZ("new-columns-same", L(TEK, yeni=("izinli", "kalan", "kalan", "durum"))),
    GECERSIZ("id-empty", L(TEKH(id=""))),
    GECERSIZ("turn-number", {**L(TEK), "turn_time_hours": 6}, ["turn-time-range"]),
    GECERSIZ("missing-field", {k: v for k, v in L(TEK).items() if k != "excluded_hours_column"}),
    GECERSIZ("extra-field", {**L(TEK), "laytime_start_column": "baslangic"}),
]
