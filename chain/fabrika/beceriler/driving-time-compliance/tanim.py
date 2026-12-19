from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "driving-time-compliance"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check driver activity records against continuous driving break, daily, ISO-week and two-week driving "
            "limits in the style of Regulation (EC) No 561/2006, with all limits given per request in minutes.")
GOVDE = (
    "Sürücü etkinlik kayıtlarından (sürüş, mola, dinlenme, diğer) sürücü ve takvim günü başına günlük sürüş, "
    "kesintisiz sürüş molası, ISO haftası ve ardışık iki ISO haftası sürüş sınırlarının durumunu tek yeni tabloda "
    "verir. Kaynak: AB Tüzüğü (AT) No 561/2006 Madde 4, 6 ve 7, kendi sözlerimizle özetlendi. Yorum ya da hukuki "
    "değerlendirme aracı değildir; \"24 saatlik dönem\" takvim günüyle yaklaşıklanır.\n\n"
    "Girdi: `table`, `driver_column`, `date_column`, `activity_column`, `minutes_column` (dört farklı ad) ve dakika "
    "cinsinden dokuz JSON tam sayısı: `max_continuous` 1–20160; `break_full`, `break_split_first`, "
    "`break_split_second` 1–1440; `daily_max`, `daily_ext` 1–1440 ve `daily_max` ≤ `daily_ext`; `ext_per_week` 0–7; "
    "`weekly_max` 1–10080; `fortnight_max` 1–20160. On dört alan zorunlu, başka alan yok. Sınırlar ve sütun adları "
    "satırsız tabloda da doğrulanır.\n\n"
    "Hücreler: sürücü boş değil ve U+0020, U+0009, U+000A, U+000D çıkarılınca boş kalmaz (kırpma yok, birebir ve "
    "harf duyarlı eşitlik); tarih `YYYY-MM-DD`, Gregoryen takvimde var ve 1900-01-01 – 9999-12-31; etkinlik tam "
    "olarak `drive`, `break`, `rest` ya da `other`; süre `^[1-9][0-9]{0,3}$` ve 1–1440. Adı geçmeyen sütunlar "
    "denetlenmez. Aynı sürücünün tarihi girdi sırasında geri gidemez (eşit tarih serbest); beceri sıralamaz, "
    "kayıtları birleştirmez, gün toplamının 1440'ı aşmasını denetlemez.\n\n"
    "Kurallar (her sürücü ayrı, tam sayı dakika, yuvarlama yok):\n"
    "1. Mola: sayaç `c`, ilk parça bayrağı, ihlal bayrağı. `drive m`: c += m; c > `max_continuous` ve ihlal "
    "bayrağı yanlışsa o kaydın tarihine ihlal, bayrak doğru. `break m`: m ≥ `break_full` → sıfırla; değilse ilk "
    "parça varken m ≥ `break_split_second` → sıfırla; değilse m ≥ `break_split_first` → ilk parça bayrağı doğru; "
    "değilse değişiklik yok. `rest` her süreyle sıfırlar; `other` hiçbir şeyi değiştirmez. Sıfırla: c = 0, iki "
    "bayrak yanlış. İhlal yazılan sürücü-tarih `missing`, diğerleri `ok`; bir kesintisiz dönemde en çok bir ihlal.\n"
    "2. Günlük: d = günün `drive` toplamı. d ≤ `daily_max` → `ok`; d > `daily_ext` → `over` (uzatma sayılmaz); "
    "arası uzatmadır: aynı ISO haftasında tarih sırasıyla ilk `ext_per_week` tanesi `extended`, sonrakiler `over`.\n"
    "3. Haftalık: w = sürücünün ISO haftası `drive` toplamı; w > `weekly_max` → haftanın bütün satırlarında `over`.\n"
    "4. İki haftalık: w(H) + w(H'den 7 gün önceki ISO haftası) > `fortnight_max` → H'nin satırlarında `over`; "
    "önceki haftada kayıt yoksa 0.\n\n"
    "Çıkış sütunları: `driver`, `date`, `iso_week` (`YYYY-Www`), `drive_minutes`, `daily_status`, `break_status`, "
    "`week_minutes`, `week_status`, `fortnight_status`. Kaydı olan her sürücü-tarih için bir satır; sürücüler ilk "
    "görülme sırasıyla, tarih artan. Satırsız tablo: dokuz sütunlu satırsız sonuç. Kurala uymayan tek bir hücre "
    "bütün girdiyi INVALID_INPUT yapar.")


def _tam(alt, ust):
    return {"type": "integer", "minimum": alt, "maximum": ust}


SINIR_ADLARI = ["max_continuous", "break_full", "break_split_first", "break_split_second", "daily_max", "daily_ext",
                "ext_per_week", "weekly_max", "fortnight_max"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "driver_column", "date_column", "activity_column", "minutes_column"] + SINIR_ADLARI,
    "description": "Etkinlik tablosu, dört sütun adı ve dakika cinsinden dokuz sınır.",
    "properties": {
        "table": TABLO, "driver_column": SUTUN_ADI, "date_column": SUTUN_ADI, "activity_column": SUTUN_ADI,
        "minutes_column": SUTUN_ADI,
        "max_continuous": _tam(1, 20160), "break_full": _tam(1, 1440), "break_split_first": _tam(1, 1440),
        "break_split_second": _tam(1, 1440), "daily_max": _tam(1, 1440), "daily_ext": _tam(1, 1440),
        "ext_per_week": _tam(0, 7), "weekly_max": _tam(1, 10080), "fortnight_max": _tam(1, 20160),
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["daily-extensions", "split-break", "week-fortnight"]
SINIRLAR = ["break-limits", "continuous-limit", "daily-limits", "date-range", "ext-per-week", "fortnight-limit",
            "limit-ranges", "minutes-cell", "no-rows", "weekly-limit"]
UCLAR = ["break-sequence", "chronology", "duplicate-rows", "exact-driver", "iso-week-year", "one-violation-per-period",
         "over-not-extension", "reversed-split", "unnamed-columns", "week-pairing"]
KAPSAM = {
    "split-break": "561/2006 değerleri: 15 + 30 bölünmüş mola sıfırlar, aradaki `drive` ve `other` ilk parçayı "
                   "silmez; ertesi gün 30 + 15 sıfırlamaz ve sayaç 300'e çıkar.",
    "daily-extensions": "İki sürücü: üçüncü uzatma günü `over`, 610 dakikalık gün uzatma sayılmaz; yalnız `other` "
                        "kaydı olan sürücü 0 dakikalık satır alır.",
    "week-fortnight": "ISO yılı geçişi (2024-12-30 → 2025-W01); 690 + 520 iki haftalık aşım; 2025-W03'ün önceki "
                      "haftası 2025-W02'dir.",
    "continuous-limit": "Sayaç = `max_continuous` ihlal değil, bir fazlası `missing`; 20160 üst sınırında 14 gün "
                        "kesintisiz 1440 dakika ihlal değil.",
    "break-limits": "`break_full` 45 sıfırlar, 44 yalnız ilk parça olur; `break_split_first` 15 ilk parça, 14 "
                    "değil; `break_split_second` 30 sıfırlar, 29 sıfırlamaz.",
    "daily-limits": "Günlük 540 `ok`, 541 ve 600 `extended`, 601 `over`.",
    "ext-per-week": "`ext_per_week` 7'de yedi uzatma günü `extended`; 0'da uzatma günü `over`; uzatma sayımı yeni "
                    "ISO haftasında sıfırdan başlar; -1 ve 8 INVALID_INPUT.",
    "weekly-limit": "Haftalık toplam `weekly_max`'e eşit `ok`, bir fazlası `over`; 10080 üst sınırında tam 10080.",
    "fortnight-limit": "İki hafta toplamı `fortnight_max`'e eşit `ok`, bir fazlası `over`; 20160 üst sınırında tam "
                       "20160.",
    "limit-ranges": "Bütün sınırlar en küçük değerde (1, `ext_per_week` 0) ve en büyük değerde geçerli; her sınır "
                    "alanının hemen dışı (0, 1441, 10081, 20161, -1, 8) ve `daily_max` > `daily_ext` INVALID_INPUT, "
                    "satırsız tabloda da.",
    "minutes-cell": "Süre `1` ve `1440` geçerli; `0`, `1441`, `030`, `30.0` INVALID_INPUT.",
    "date-range": "1900-01-01, 9999-12-31 ve 2024-02-29 geçerli; 1899-12-31, 2023-02-29 ve sonunda satır sonu olan "
                  "tarih INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dokuz sütunlu satırsız sonuç; sınırlar ve sütun adları yine doğrulanır.",
    "reversed-split": "Önce 30 sonra 15: 30 ilk parça sayılır, 15 ikinci parça koşulunu karşılamaz.",
    "one-violation-per-period": "Sıfırlama olmadan ertesi güne uzayan dönemde ikinci gün `ok`; dinlenmeden sonraki "
                                "yeni dönem yeni ihlal yazar.",
    "over-not-extension": "`daily_ext`'i aşan gün uzatma sayacını tüketmez: ardından gelen uzatma günü hâlâ "
                          "`extended`.",
    "break-sequence": "1 dakikalık `rest` sıfırlar; sürüşten önceki 15 dakikalık mola ilk parçadır; kısa mola ve "
                      "`other` ilk parçayı silmez; tam mola ilk parça bayrağını da siler.",
    "iso-week-year": "53 haftalı ISO yılı: 2020-12-28 ve 2021-01-03 `2020-W53`, 2021-01-04 `2021-W01`; 1900-01-01 "
                     "`1900-W01`, 9999-12-31 `9999-W52`.",
    "week-pairing": "Her hafta yalnız kendinden önceki haftayla eşlenir: aşım sonraki haftaya yazılır, önceki "
                    "haftanın satırları değişmez; arada boş hafta varsa önceki hafta 0'dır.",
    "exact-driver": "`A`, `a` ve `A ` üç sürücü; yalnız U+00A0 olan sürücü geçerli; yalnız boşluk, sekme ve satır "
                    "sonu olan sürücü INVALID_INPUT.",
    "chronology": "Farklı sürücülerin satırları karışık ve tarihleri birbirine göre geri gidebilir; aynı sürücüde "
                  "eşit tarih serbest, geri giden tarih INVALID_INPUT.",
    "duplicate-rows": "Bütün hücreleri aynı iki `drive 1440` satırı iki kayıttır: gün 2880 dakika (1440'ı aşan gün "
                      "denetlenmez).",
    "unnamed-columns": "Adı geçmeyen sütunlardaki boş ve rastgele değerler denetlenmez; girdide `iso_week` adlı "
                       "sütun bulunması sorun değildir.",
}
ORNEK_GECERLI = "split-break"
ORNEK_GECERSIZ = "date-backwards"
OGRETI = ("Her sürücünün kayıtları girdi sırasıyla bir kez yürünür: `drive` sürekli sürüş sayacını artırır, yeterli "
          "mola (tam ya da sırayla iki parça) ya da herhangi bir dinlenme sayacı sıfırlar; sayaç sınırı ilk aştığı "
          "kaydın tarihi `missing` olur. Günlük, haftalık ve iki haftalık toplamlar yalnız `drive` dakikalarıdır; "
          "günlük sınırla uzatılmış sınır arasındaki günler ISO haftası başına sayılan uzatmalardır. İki haftalık "
          "denetim her haftayı yalnız kendinden önceki ISO haftasıyla toplar.")
KAYNAK = ("Kurallar: AB Tüzüğü (AT) No 561/2006 Madde 4, 6 ve 7'nin genel yapısı, sözleşmede kendi sözlerimizle "
          "özetlendiği biçimde (AB mevzuatı 2011/833/AB yeniden kullanım kararı kapsamında). ISO haftası: ISO 8601 "
          "hafta tarihi. Beklenen sonuçlar beceri koşusundan önce elle, kayıtlar tek tek yürünerek hesaplandı; "
          "yalnız aritmetik denetimi için toplamlar ve hafta günleri ayrı bir küçük hesapla (`datetime.date."
          "isocalendar`) karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her sürücünün kayıtları girdi sırasıyla yüründü; `c` sürekli sürüş sayacı, `ilk` ilk parça
bayrağı, `ihlal` dönem ihlal bayrağı. d günlük, w haftalık `drive` toplamıdır. Çıkış sütunları her vektörde
driver, date, iso_week, drive_minutes, daily_status, break_status, week_minutes, week_status, fortnight_status.
"561 değerleri": max_continuous 270, break_full 45, break_split_first 15, break_split_second 30, daily_max 540,
daily_ext 600, ext_per_week 2, weekly_max 3360, fortnight_max 5400. Hafta günleri ve ISO haftaları ayrıca
`datetime.date.isocalendar` ile denetlendi.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `270.0` gibi kesirli yazılmış tam sayı sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `270.0`
  `270` olur ve girdi geçerli hâle gelir; bu yüzden bu durum için vektör yazılmadı.
- Tarih üst sınırının hemen dışı (`10000-01-01`) zaten biçime uymaz; ayrı bir aralık vektörü olarak sınanmadı.
- Sürücü sütunu tek hücre kuralı dışında (ör. U+000B gibi diğer denetim karakterleri) sözleşme ek bir şey
  söylemez; yalnız sözleşmede adı geçen U+00A0 örneği sınandı.
- Sözleşmenin `^...$` desenleri tam eşleşme olarak okundu; tarih için sözleşme ayrıca "boşluk içeremez" dediğinden
  sonunda `\\n` olan tarih geçersizdir. Süre hücresinde sonda satır sonu için vektör yazılmadı.
- Desenlerdeki `[0-9]` ASCII rakam olarak okundu; ASCII dışı rakamlar (ör. Arap-Hint rakamlı süre) için
  sözleşme açık bir şey söylemediğinden vektör yazılmadı.

## split-break
Sözleşmedeki Örnek 1 (561 değerleri). 2024-03-04 pazartesi → 2024-W10.
03-04: drive 120 → c 120; break 15 (< 45, ≥ 15) → ilk; drive 100 → c 220; break 30 (ilk var, ≥ 30) → sıfır;
drive 200 → c 200; other 60 → değişmez; drive 60 → c 260 ≤ 270; rest 660 → sıfır. d = 120+100+200+60 = 480 → ok.
03-05: drive 150 → c 150; break 30 (ilk yok, ≥ 15) → ilk; drive 60 → c 210; break 15 (ilk var ama 15 < 30;
≥ 15 → ilk zaten doğru) → sıfırlamaz; drive 90 → c 300 > 270 → ihlal 03-05. d = 150+60+90 = 300 → ok.
w = 480+300 = 780 ≤ 3360 → ok; 2024-W09 yok → 780 ≤ 5400 → ok. `plate` sütunu denetlenmez.

## daily-extensions
Sözleşmedeki Örnek 2 (561 değerleri). Bütün tarihler 2024-W02 (2024-01-08 pazartesi).
A molası: drive 600 → c 600 > 270 → ihlal 01-08; drive 570 → c 1170, aynı dönem → 01-09'a ihlal yok; rest → sıfır;
drive 610 → ihlal 01-10; rest → sıfır; drive 270 → c 270 (eşit, ihlal değil); break 45 → sıfır; drive 270;
break 45 → sıfır; drive 20 → c 20.
A günlük: 01-08 d 600 (540 < 600 ≤ 600) → 1. uzatma extended; 01-09 570 → 2. uzatma extended; 01-10 610 > 600 →
over (uzatma sayılmaz); 01-11 270+270+20 = 560 → 3. uzatma, ext_per_week 2 → over.
A: w = 600+570+610+560 = 2340 → ok; 2024-W01 yok → ok. B: yalnız other → d 0, w 0, hepsi ok. Sıra A, B.

## week-fortnight
Sözleşmedeki Örnek 3 (561 değerleri; weekly_max 700, fortnight_max 1200).
2024-12-28 (cumartesi), 12-29 (pazar) → 2024-W52; 12-30 (pazartesi), 12-31, 2025-01-01 → 2025-W01; 2025-01-13,
01-14, 01-15 → 2025-W03. Her drive ≤ 270 ve ardından rest → mola ok; günler ≤ 540 → ok.
2024-W52: w 270+250 = 520 ≤ 700 ok; W51 yok → ok. 2025-W01: w 270+270+150 = 690 ≤ 700 ok; 690 + 520 = 1210 > 1200 →
over. 2025-W03: 270+270+200 = 740 > 700 → over; önceki 2025-W02 yok → 740 ≤ 1200 → ok.

## break-limits
561 değerleri, sürücü R, 2024-03-04 (pzt) – 2024-03-10 (paz), hepsi 2024-W10. Her gün sonunda rest 660 → sıfır.
- 03-04: drive 135, drive 135 → c 270 = sınır → ihlal yok. d 270 → ok, mola ok.
- 03-05: drive 271 → c 271 > 270 → ihlal. d 271, missing.
- 03-06: drive 200; break 45 (= break_full) → sıfır; drive 270 → c 270 → ok. d 470.
- 03-07: drive 200; break 44 (< 45; ilk yok; ≥ 15) → yalnız ilk; drive 71 → c 271 → ihlal. d 271, missing.
- 03-08: drive 200; break 15 (= break_split_first) → ilk; drive 50 → c 250; break 30 (ilk var, = break_split_second)
  → sıfır; drive 270 → c 270 → ok. d 520.
- 03-09: drive 200; break 14 (< 15) → değişiklik yok; drive 50 → c 250; break 30 (ilk yok) → yalnız ilk;
  drive 21 → c 271 → ihlal. d 271, missing.
- 03-10: drive 200; break 15 → ilk; drive 50 → c 250; break 29 (< 30 → sıfırlamaz; ≥ 15 → ilk kalır); drive 21 →
  c 271 → ihlal. d 271, missing.
Bütün d ≤ 540 → ok. w = 270+271+470+271+520+271+271 = 2344 ≤ 3360 → ok; 2024-W09 yok → ok.

## daily-limits
561 değerleri, sürücü G. Günler 270 + break 45 + 270 (+ break 45 + kalan) + rest 660 biçiminde; her parça ≤ 270
ve araları tam mola → mola hep ok.
- 2024-03-11 (pzt, W11): d 540 = daily_max → ok.
- 03-12: d 541 → 1. uzatma → extended.
- 03-13: d 601 > 600 → over; uzatma sayılmaz, sayaç 1'de kalır.
- 03-14: d 600 = daily_ext → 2. uzatma → extended (601'lik gün sayılsaydı 3. olur, over olurdu).
- 03-15: d 541 → 3. uzatma → over.
- 2024-03-18 (pzt, W12): d 541 → W12'nin 1. uzatması → extended (sayım haftada sıfırdan).
W11: w = 540+541+601+600+541 = 2823 ≤ 3360 ok; W10 yok → ok. W12: w 541 ok; 541 + 2823 = 3364 ≤ 5400 → ok.

## ext-per-week
Sınırlar: max_continuous 270, break 45/15/30, daily_max 100, daily_ext 200, ext_per_week 7, weekly_max 3360,
fortnight_max 5400. Sürücü E, 2024-03-11 (pzt) – 03-17 (paz), her gün drive 150 + rest 660.
Her gün 100 < 150 ≤ 200 → uzatma; 1.–7. uzatma ≤ 7 → yedisi de extended. c 150 ≤ 270 → mola ok.
w = 7 × 150 = 1050 ≤ 3360 ok; W10 yok → ok.

## weekly-fortnight-limits
Sınırlar: max_continuous 20160, break 45/15/30, daily_max 540, daily_ext 600, ext_per_week 0, weekly_max 1000,
fortnight_max 2001. Mola kaydı yok; sayaç bütün kayıtlar boyunca birikir ama ≤ 2002 < 20160 → mola ok.
H: 2024-03-04 500, 03-05 500 (W10) → w 1000 = weekly_max → ok; W09 yok → 1000 ok. 03-11 500, 03-12 501 (W11) →
w 1001 > 1000 → over; 1001 + 1000 = 2001 = fortnight_max → ok. Günler ≤ 540 → ok.
J: 03-04 460, 03-05 541 (W10) → w 1001 → over; 541: 540 < 541 ≤ 600 uzatma, ext_per_week 0 → over; iki hafta
1001 ≤ 2001 → ok. 03-11 500, 03-12 501 (W11) → w 1001 → over; 1001 + 1001 = 2002 > 2001 → over.
Sıra H, J.

## limit-ranges
limits-min: bütün sınırlar 1, ext_per_week 0. Sürücü M, 2024-W10.
03-04: drive 1 → c 1 = sınır → ok; break 1 (≥ break_full 1) → sıfır. d 1 = daily_max → ok.
03-05: other 1 → değişmez; drive 1 → c 1; rest 1 → sıfır; drive 1 → c 1; drive 1 → c 2 > 1 → ihlal. d 3 > daily_ext
1 → over. w = 1 + 3 = 4 > 1 → over; W09 yok → 4 > 1 → over.
limits-max: max_continuous 20160, üç mola alanı 1440, daily_max = daily_ext = 1440 (uzatma yok), ext_per_week 7,
weekly_max 10080, fortnight_max 20160.
X: 2024-03-04 – 03-17 (14 gün, W10 ve W11) her gün tek drive 1440, mola ya da dinlenme yok → c 14 × 1440 = 20160 =
sınır → ihlal yok. d 1440 = daily_max → ok. W10 w 7 × 1440 = 10080 = weekly_max → ok; W09 yok → 10080 ≤ 20160 ok.
W11 w 10080 → ok; 10080 + 10080 = 20160 = fortnight_max → ok.
Y: 2024-03-04 iki özdeş drive 1440 satırı → iki kayıt, d 2880 > daily_ext 1440 → over; c 2880 ≤ 20160 → ok;
w 2880 ≤ 10080 ok; iki hafta 2880 ok. Sıra X, Y.

## date-range
561 değerleri, sürücü Z, kayıtlar sırayla: 1900-01-01 drive 1, 1900-01-01 other 1440, 2024-02-29 rest 1440,
9999-12-31 drive 1440.
1900-01-01 pazartesi → 1900-W01; d 1 → ok; c 1 → ok; w 1 ok; önceki hafta (1899-W52) kayıtsız → ok.
2024-02-29 perşembe (artık yıl) → 2024-W09; rest → sıfır; d 0, w 0 → ok.
9999-12-31 cuma → 9999-W52 (perşembesi 9999-12-30, ISO yılı 9999); drive 1440 → c 1440 > 270 → ihlal → missing;
d 1440 > 600 → over; w 1440 ≤ 3360 ok; 9999-W51 yok → ok.

## no-rows
Sözleşmedeki Örnek 4: satır yok, sınırlar Örnek 3'teki gibi → dokuz sütun, rows [].

## break-sequence
561 değerleri, sürücü Q, 2024-W12.
- 03-18: drive 270 → c 270; rest 1 → sıfır (süresi önemsiz); drive 270 → c 270 → ok; rest 660. d 540 → ok.
- 03-19: break 15 (henüz sürüş yok; < 45, ≥ 15) → ilk; drive 200 → c 200; break 30 (ilk var) → sıfır; drive 10 →
  c 10; break 15 → ilk; break 10 (< 15) → değişiklik yok, ilk kalır; other 60 → değişmez; drive 100 → c 110;
  break 30 (ilk var) → sıfır; drive 200 → c 200 → ok; rest 660. d 200+10+100+200 = 510 → ok.
  (İlk parça yalnız sürüşten sonra sayılsaydı ya da kısa mola veya other bayrağı silseydi sayaç 300'ü geçerdi.)
- 03-20: drive 100; break 15 → ilk; break 45 → sıfır (ilk de silinir); drive 100 → c 100; break 30 (ilk yok) →
  yalnız ilk; drive 171 → c 271 > 270 → ihlal → missing; rest 660. d 371 → ok.
w = 540+510+371 = 1421 → ok; W11 yok → ok.

## iso-week-year
Sınırlar: max_continuous 20160, break 45/15/30, daily_max 540, daily_ext 600, ext_per_week 2, weekly_max 1200,
fortnight_max 1500. Sürücü N, yalnız drive; c en çok 1601 → mola ok; günler ≤ 540 → ok.
2020 artık yıl ve 1 Ocak çarşamba → 53 ISO haftası. 2020-12-28 (pzt) 400, 2020-12-31 (perş) 400, 2021-01-03 (paz)
400 → 2020-W53, w 1200 = weekly_max → ok; önceki 2020-W52 yok → 1200 ≤ 1500 ok.
2021-01-04 (pzt) 301 → 2021-W01, w 301 ok; önceki hafta 2020-W53 (2020-W52 değil): 301 + 1200 = 1501 > 1500 → over.
2020-W53 satırları ok kalır. 2021-01-11 (pzt) 100 → 2021-W02: w 100; 100 + 301 = 401 → ok.

## exact-driver
561 değerleri. Sütunlar iso_week, driver, date, note, act, min; iso_week ve note adı geçmeyen sütunlardır (boş ve
`?` değerleri denetlenmez). Kayıtlar sırayla: A 03-06 drive 100; a 03-05 drive 200; `A ` 03-04 drive 300;
A 03-06 drive 100; U+00A0 03-04 other 5; a 03-07 drive 71; A 03-08 break 45. Hepsi 2024-W10.
Farklı sürücülerin tarihleri birbirine göre geri gider (geçerli); A'nın iki 03-06 kaydı eşit tarih (geçerli).
A: 03-06 d 200, c 200 → ok; 03-08 yalnız break → d 0, ok. w 200.
a: 03-05 d 200, c 200 → ok; 03-07 drive 71 → c 271 > 270 → ihlal → missing; d 71. w 271.
`A `: 03-04 drive 300 → c 300 > 270 → missing; d 300 ≤ 540 → ok. w 300.
U+00A0: 03-04 yalnız other → d 0, ok. w 0.
Bütün haftalar ≤ 3360 ve ≤ 5400 → ok. Sıra A, a, `A `, U+00A0 (ilk görülme).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C4 = ["driver", "date", "activity", "minutes"]
CO = ["driver", "date", "iso_week", "drive_minutes", "daily_status", "break_status", "week_minutes", "week_status",
      "fortnight_status"]
S561 = {"max_continuous": 270, "break_full": 45, "break_split_first": 15, "break_split_second": 30, "daily_max": 540,
        "daily_ext": 600, "ext_per_week": 2, "weekly_max": 3360, "fortnight_max": 5400}
SMIN = {"max_continuous": 1, "break_full": 1, "break_split_first": 1, "break_split_second": 1, "daily_max": 1,
        "daily_ext": 1, "ext_per_week": 0, "weekly_max": 1, "fortnight_max": 1}
SMAX = {"max_continuous": 20160, "break_full": 1440, "break_split_first": 1440, "break_split_second": 1440,
        "daily_max": 1440, "daily_ext": 1440, "ext_per_week": 7, "weekly_max": 10080, "fortnight_max": 20160}


def DT(satirlar, sutunlar=C4, ad=("driver", "date", "activity", "minutes"), **sinir):
    return {"table": T(sutunlar, satirlar), "driver_column": ad[0], "date_column": ad[1], "activity_column": ad[2],
            "minutes_column": ad[3], **{**S561, **sinir}}


def SONUC(satirlar):
    return {"table": T(CO, satirlar)}


def GUN(surucu, tarih, kayitlar):
    """kayitlar: "drive 270 break 45 ..." biçiminde etkinlik-dakika çiftleri."""
    p = kayitlar.split()
    return [[surucu, tarih, p[i], p[i + 1]] for i in range(0, len(p), 2)]


ORNEK1 = [["S1", "34ABC01", "2024-03-04", "drive", "120"], ["S1", "34ABC01", "2024-03-04", "break", "15"],
          ["S1", "34ABC01", "2024-03-04", "drive", "100"], ["S1", "34ABC01", "2024-03-04", "break", "30"],
          ["S1", "34ABC01", "2024-03-04", "drive", "200"], ["S1", "34ABC01", "2024-03-04", "other", "60"],
          ["S1", "34ABC01", "2024-03-04", "drive", "60"], ["S1", "34ABC01", "2024-03-04", "rest", "660"],
          ["S1", "34ABC01", "2024-03-05", "drive", "150"], ["S1", "34ABC01", "2024-03-05", "break", "30"],
          ["S1", "34ABC01", "2024-03-05", "drive", "60"], ["S1", "34ABC01", "2024-03-05", "break", "15"],
          ["S1", "34ABC01", "2024-03-05", "drive", "90"]]
ORNEK2 = [["A", "2024-01-08", "drive", "600"], ["A", "2024-01-09", "drive", "570"], ["B", "2024-01-09", "other", "120"],
          ["A", "2024-01-09", "rest", "660"], ["A", "2024-01-10", "drive", "610"], ["A", "2024-01-10", "rest", "660"],
          ["A", "2024-01-11", "drive", "270"], ["A", "2024-01-11", "break", "45"], ["A", "2024-01-11", "drive", "270"],
          ["A", "2024-01-11", "break", "45"], ["A", "2024-01-11", "drive", "20"]]
ORNEK3 = (GUN("K", "2024-12-28", "drive 270 rest 660") + GUN("K", "2024-12-29", "drive 250 rest 660")
          + GUN("K", "2024-12-30", "drive 270 rest 660") + GUN("K", "2024-12-31", "drive 270 rest 660")
          + GUN("K", "2025-01-01", "drive 150 rest 660") + GUN("K", "2025-01-13", "drive 270 rest 660")
          + GUN("K", "2025-01-14", "drive 270 rest 660") + GUN("K", "2025-01-15", "drive 200"))
S3 = {"weekly_max": 700, "fortnight_max": 1200}
KISA = [["K", "2024-03-04", "drive", "100"], ["K", "2024-03-05", "drive", "100"]]


def KISA_DEGIS(i, j, deger):
    satirlar = [list(s) for s in KISA]
    satirlar[i][j] = deger
    return DT(satirlar)


BREAK_LIMITS = (GUN("R", "2024-03-04", "drive 135 drive 135 rest 660") + GUN("R", "2024-03-05", "drive 271 rest 660")
                + GUN("R", "2024-03-06", "drive 200 break 45 drive 270 rest 660")
                + GUN("R", "2024-03-07", "drive 200 break 44 drive 71 rest 660")
                + GUN("R", "2024-03-08", "drive 200 break 15 drive 50 break 30 drive 270 rest 660")
                + GUN("R", "2024-03-09", "drive 200 break 14 drive 50 break 30 drive 21 rest 660")
                + GUN("R", "2024-03-10", "drive 200 break 15 drive 50 break 29 drive 21 rest 660"))
IKI = "drive 270 break 45 drive 270"
DAILY = (GUN("G", "2024-03-11", IKI + " rest 660") + GUN("G", "2024-03-12", IKI + " break 45 drive 1 rest 660")
         + GUN("G", "2024-03-13", IKI + " break 45 drive 61 rest 660")
         + GUN("G", "2024-03-14", IKI + " break 45 drive 60 rest 660")
         + GUN("G", "2024-03-15", IKI + " break 45 drive 1 rest 660")
         + GUN("G", "2024-03-18", IKI + " break 45 drive 1 rest 660"))
EXT7 = [r for g in range(11, 18) for r in GUN("E", f"2024-03-{g}", "drive 150 rest 660")]
WF = (GUN("H", "2024-03-04", "drive 500") + GUN("H", "2024-03-05", "drive 500") + GUN("H", "2024-03-11", "drive 500")
      + GUN("H", "2024-03-12", "drive 501") + GUN("J", "2024-03-04", "drive 460") + GUN("J", "2024-03-05", "drive 541")
      + GUN("J", "2024-03-11", "drive 500") + GUN("J", "2024-03-12", "drive 501"))
LMIN = GUN("M", "2024-03-04", "drive 1 break 1") + GUN("M", "2024-03-05", "other 1 drive 1 rest 1 drive 1 drive 1")
LMAX_X = [["X", f"2024-03-{g:02d}", "drive", "1440"] for g in range(4, 18)]
LMAX = LMAX_X + [["Y", "2024-03-04", "drive", "1440"], ["Y", "2024-03-04", "drive", "1440"]]
DRANGE = [["Z", "1900-01-01", "drive", "1"], ["Z", "1900-01-01", "other", "1440"], ["Z", "2024-02-29", "rest", "1440"],
          ["Z", "9999-12-31", "drive", "1440"]]
BSEQ = (GUN("Q", "2024-03-18", "drive 270 rest 1 drive 270 rest 660")
        + GUN("Q", "2024-03-19", "break 15 drive 200 break 30 drive 10 break 15 break 10 other 60 drive 100 break 30 "
                                 "drive 200 rest 660")
        + GUN("Q", "2024-03-20", "drive 100 break 15 break 45 drive 100 break 30 drive 171 rest 660"))
ISO = (GUN("N", "2020-12-28", "drive 400") + GUN("N", "2020-12-31", "drive 400") + GUN("N", "2021-01-03", "drive 400")
       + GUN("N", "2021-01-04", "drive 301") + GUN("N", "2021-01-11", "drive 100"))
NBSP = "\u00a0"
EXD_SUT = ["iso_week", "driver", "date", "note", "act", "min"]
EXD = [["", "A", "2024-03-06", "", "drive", "100"], ["x", "a", "2024-03-05", "?", "drive", "200"],
       ["", "A ", "2024-03-04", "", "drive", "300"], ["", "A", "2024-03-06", "", "drive", "100"],
       ["", NBSP, "2024-03-04", "", "other", "5"], ["", "a", "2024-03-07", "", "drive", "71"],
       ["", "A", "2024-03-08", "", "break", "45"]]

VEKTORLER = [
    # bölümler (sözleşme örnekleri 1–3)
    {"id": "split-break", "case": "typical", "covers": ["reversed-split", "split-break", "unnamed-columns"],
     "oracle": "split-break",
     "input": DT(ORNEK1, ["driver", "plate", "day", "act", "min"], ("driver", "day", "act", "min")),
     "expected": SONUC([["S1", "2024-03-04", "2024-W10", "480", "ok", "ok", "780", "ok", "ok"],
                        ["S1", "2024-03-05", "2024-W10", "300", "ok", "missing", "780", "ok", "ok"]])},
    {"id": "daily-extensions", "case": "typical",
     "covers": ["daily-extensions", "one-violation-per-period", "over-not-extension"], "oracle": "daily-extensions",
     "input": DT(ORNEK2, ["sofor", "tarih", "etkinlik", "dakika"], ("sofor", "tarih", "etkinlik", "dakika")),
     "expected": SONUC([["A", "2024-01-08", "2024-W02", "600", "extended", "missing", "2340", "ok", "ok"],
                        ["A", "2024-01-09", "2024-W02", "570", "extended", "ok", "2340", "ok", "ok"],
                        ["A", "2024-01-10", "2024-W02", "610", "over", "missing", "2340", "ok", "ok"],
                        ["A", "2024-01-11", "2024-W02", "560", "over", "ok", "2340", "ok", "ok"],
                        ["B", "2024-01-09", "2024-W02", "0", "ok", "ok", "0", "ok", "ok"]])},
    {"id": "week-fortnight", "case": "typical", "covers": ["iso-week-year", "week-fortnight", "week-pairing"],
     "oracle": "week-fortnight", "input": DT(ORNEK3, **S3),
     "expected": SONUC([["K", "2024-12-28", "2024-W52", "270", "ok", "ok", "520", "ok", "ok"],
                        ["K", "2024-12-29", "2024-W52", "250", "ok", "ok", "520", "ok", "ok"],
                        ["K", "2024-12-30", "2025-W01", "270", "ok", "ok", "690", "ok", "over"],
                        ["K", "2024-12-31", "2025-W01", "270", "ok", "ok", "690", "ok", "over"],
                        ["K", "2025-01-01", "2025-W01", "150", "ok", "ok", "690", "ok", "over"],
                        ["K", "2025-01-13", "2025-W03", "270", "ok", "ok", "740", "over", "ok"],
                        ["K", "2025-01-14", "2025-W03", "270", "ok", "ok", "740", "over", "ok"],
                        ["K", "2025-01-15", "2025-W03", "200", "ok", "ok", "740", "over", "ok"]])},
    # sınırlar
    {"id": "break-limits", "case": "boundary", "covers": ["break-limits", "continuous-limit"],
     "oracle": "break-limits", "input": DT(BREAK_LIMITS),
     "expected": SONUC([["R", f"2024-03-{g:02d}", "2024-W10", d, "ok", b, "2344", "ok", "ok"]
                        for g, d, b in [(4, "270", "ok"), (5, "271", "missing"), (6, "470", "ok"),
                                        (7, "271", "missing"), (8, "520", "ok"), (9, "271", "missing"),
                                        (10, "271", "missing")]])},
    {"id": "daily-limits", "case": "boundary", "covers": ["daily-limits", "ext-per-week", "over-not-extension"],
     "oracle": "daily-limits", "input": DT(DAILY),
     "expected": SONUC([["G", "2024-03-11", "2024-W11", "540", "ok", "ok", "2823", "ok", "ok"],
                        ["G", "2024-03-12", "2024-W11", "541", "extended", "ok", "2823", "ok", "ok"],
                        ["G", "2024-03-13", "2024-W11", "601", "over", "ok", "2823", "ok", "ok"],
                        ["G", "2024-03-14", "2024-W11", "600", "extended", "ok", "2823", "ok", "ok"],
                        ["G", "2024-03-15", "2024-W11", "541", "over", "ok", "2823", "ok", "ok"],
                        ["G", "2024-03-18", "2024-W12", "541", "extended", "ok", "541", "ok", "ok"]])},
    {"id": "ext-per-week-max", "case": "boundary", "covers": ["ext-per-week"], "oracle": "ext-per-week",
     "input": DT(EXT7, daily_max=100, daily_ext=200, ext_per_week=7),
     "expected": SONUC([["E", f"2024-03-{g}", "2024-W11", "150", "extended", "ok", "1050", "ok", "ok"]
                        for g in range(11, 18)])},
    {"id": "weekly-fortnight-limits", "case": "boundary", "covers": ["ext-per-week", "fortnight-limit", "weekly-limit"],
     "oracle": "weekly-fortnight-limits",
     "input": DT(WF, max_continuous=20160, ext_per_week=0, weekly_max=1000, fortnight_max=2001),
     "expected": SONUC([["H", "2024-03-04", "2024-W10", "500", "ok", "ok", "1000", "ok", "ok"],
                        ["H", "2024-03-05", "2024-W10", "500", "ok", "ok", "1000", "ok", "ok"],
                        ["H", "2024-03-11", "2024-W11", "500", "ok", "ok", "1001", "over", "ok"],
                        ["H", "2024-03-12", "2024-W11", "501", "ok", "ok", "1001", "over", "ok"],
                        ["J", "2024-03-04", "2024-W10", "460", "ok", "ok", "1001", "over", "ok"],
                        ["J", "2024-03-05", "2024-W10", "541", "over", "ok", "1001", "over", "ok"],
                        ["J", "2024-03-11", "2024-W11", "500", "ok", "ok", "1001", "over", "over"],
                        ["J", "2024-03-12", "2024-W11", "501", "ok", "ok", "1001", "over", "over"]])},
    {"id": "limits-min", "case": "boundary", "covers": ["continuous-limit", "limit-ranges"], "oracle": "limit-ranges",
     "input": DT(LMIN, **SMIN),
     "expected": SONUC([["M", "2024-03-04", "2024-W10", "1", "ok", "ok", "4", "over", "over"],
                        ["M", "2024-03-05", "2024-W10", "3", "over", "missing", "4", "over", "over"]])},
    {"id": "limits-max", "case": "boundary",
     "covers": ["continuous-limit", "duplicate-rows", "fortnight-limit", "limit-ranges", "weekly-limit"],
     "oracle": "limit-ranges", "input": DT(LMAX, **SMAX),
     "expected": SONUC([["X", f"2024-03-{g:02d}", "2024-W10" if g < 11 else "2024-W11", "1440", "ok", "ok", "10080",
                         "ok", "ok"] for g in range(4, 18)]
                       + [["Y", "2024-03-04", "2024-W10", "2880", "over", "ok", "2880", "ok", "ok"]])},
    {"id": "date-range", "case": "boundary", "covers": ["date-range", "iso-week-year", "minutes-cell"],
     "oracle": "date-range", "input": DT(DRANGE),
     "expected": SONUC([["Z", "1900-01-01", "1900-W01", "1", "ok", "ok", "1", "ok", "ok"],
                        ["Z", "2024-02-29", "2024-W09", "0", "ok", "ok", "0", "ok", "ok"],
                        ["Z", "9999-12-31", "9999-W52", "1440", "over", "missing", "1440", "ok", "ok"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": DT([], **S3),
     "expected": SONUC([])},
    # uç durumlar
    {"id": "break-sequence", "case": "edge", "covers": ["break-sequence"], "oracle": "break-sequence",
     "input": DT(BSEQ),
     "expected": SONUC([["Q", "2024-03-18", "2024-W12", "540", "ok", "ok", "1421", "ok", "ok"],
                        ["Q", "2024-03-19", "2024-W12", "510", "ok", "ok", "1421", "ok", "ok"],
                        ["Q", "2024-03-20", "2024-W12", "371", "ok", "missing", "1421", "ok", "ok"]])},
    {"id": "iso-53-weeks", "case": "edge", "covers": ["iso-week-year", "week-pairing"], "oracle": "iso-week-year",
     "input": DT(ISO, max_continuous=20160, weekly_max=1200, fortnight_max=1500),
     "expected": SONUC([["N", "2020-12-28", "2020-W53", "400", "ok", "ok", "1200", "ok", "ok"],
                        ["N", "2020-12-31", "2020-W53", "400", "ok", "ok", "1200", "ok", "ok"],
                        ["N", "2021-01-03", "2020-W53", "400", "ok", "ok", "1200", "ok", "ok"],
                        ["N", "2021-01-04", "2021-W01", "301", "ok", "ok", "301", "ok", "over"],
                        ["N", "2021-01-11", "2021-W02", "100", "ok", "ok", "100", "ok", "ok"]])},
    {"id": "exact-driver", "case": "edge", "covers": ["chronology", "exact-driver", "unnamed-columns"],
     "oracle": "exact-driver", "input": DT(EXD, EXD_SUT, ("driver", "date", "act", "min")),
     "expected": SONUC([["A", "2024-03-06", "2024-W10", "200", "ok", "ok", "200", "ok", "ok"],
                        ["A", "2024-03-08", "2024-W10", "0", "ok", "ok", "200", "ok", "ok"],
                        ["a", "2024-03-05", "2024-W10", "200", "ok", "ok", "271", "ok", "ok"],
                        ["a", "2024-03-07", "2024-W10", "71", "ok", "missing", "271", "ok", "ok"],
                        ["A ", "2024-03-04", "2024-W10", "300", "ok", "missing", "300", "ok", "ok"],
                        [NBSP, "2024-03-04", "2024-W10", "0", "ok", "ok", "0", "ok", "ok"]])},
    # geçersiz: hücreler ve kronoloji
    {"id": "date-backwards", "case": "invalid", "covers": ["chronology"], "oracle": "sozlesme",
     "input": DT([["K", "2024-01-09", "drive", "100"], ["K", "2024-01-08", "drive", "100"]], **S3)},
    {"id": "activity-capitalized", "case": "invalid", "oracle": "sozlesme", "input": KISA_DEGIS(1, 2, "Drive")},
    {"id": "minutes-zero", "case": "invalid", "covers": ["minutes-cell"], "oracle": "sozlesme",
     "input": KISA_DEGIS(1, 3, "0")},
    {"id": "minutes-over", "case": "invalid", "covers": ["minutes-cell"], "oracle": "sozlesme",
     "input": KISA_DEGIS(1, 3, "1441")},
    {"id": "minutes-leading-zero", "case": "invalid", "covers": ["minutes-cell"], "oracle": "sozlesme",
     "input": KISA_DEGIS(0, 3, "030")},
    {"id": "minutes-decimal", "case": "invalid", "covers": ["minutes-cell"], "oracle": "sozlesme",
     "input": KISA_DEGIS(1, 3, "30.0")},
    {"id": "driver-whitespace-only", "case": "invalid", "covers": ["exact-driver"], "oracle": "sozlesme",
     "input": DT([["K", "2024-03-04", "drive", "100"], [" \t\r\n", "2024-03-05", "drive", "100"]])},
    {"id": "date-nonexistent", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": KISA_DEGIS(1, 1, "2023-02-29")},
    {"id": "date-before-min", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": DT([["K", "1899-12-31", "drive", "100"], ["K", "1900-01-01", "drive", "100"]])},
    {"id": "date-trailing-newline", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": KISA_DEGIS(1, 1, "2024-03-05\n")},
    # geçersiz: sınırlar (çoğu satırsız tabloda)
    {"id": "daily-max-over-ext", "case": "invalid", "covers": ["limit-ranges", "no-rows"], "oracle": "sozlesme",
     "input": DT([], daily_max=600, daily_ext=540)},
    {"id": "limit-as-string", "case": "invalid", "covers": ["limit-ranges"], "oracle": "sozlesme",
     "input": DT(KISA, max_continuous="270")},
    {"id": "max-continuous-over", "case": "invalid", "covers": ["limit-ranges", "no-rows"], "oracle": "sozlesme",
     "input": DT([], max_continuous=20161)},
    {"id": "break-full-over", "case": "invalid", "covers": ["limit-ranges"], "oracle": "sozlesme",
     "input": DT([], break_full=1441)},
    {"id": "split-first-zero", "case": "invalid", "covers": ["limit-ranges"], "oracle": "sozlesme",
     "input": DT(KISA, break_split_first=0)},
    {"id": "split-second-over", "case": "invalid", "covers": ["limit-ranges"], "oracle": "sozlesme",
     "input": DT([], break_split_second=1441)},
    {"id": "daily-max-zero", "case": "invalid", "covers": ["limit-ranges"], "oracle": "sozlesme",
     "input": DT(KISA, daily_max=0)},
    {"id": "daily-ext-over", "case": "invalid", "covers": ["limit-ranges"], "oracle": "sozlesme",
     "input": DT([], daily_ext=1441)},
    {"id": "ext-per-week-negative", "case": "invalid", "covers": ["ext-per-week", "limit-ranges"],
     "oracle": "sozlesme", "input": DT(KISA, ext_per_week=-1)},
    {"id": "ext-per-week-over", "case": "invalid", "covers": ["ext-per-week", "limit-ranges"], "oracle": "sozlesme",
     "input": DT([], ext_per_week=8)},
    {"id": "weekly-max-over", "case": "invalid", "covers": ["limit-ranges", "weekly-limit"], "oracle": "sozlesme",
     "input": DT([], weekly_max=10081)},
    {"id": "fortnight-max-over", "case": "invalid", "covers": ["fortnight-limit", "limit-ranges"],
     "oracle": "sozlesme", "input": DT([], fortnight_max=20161)},
    # geçersiz: alanlar ve sütun adları
    {"id": "same-column-names", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DT([], ad=("driver", "driver", "activity", "minutes"))},
    {"id": "missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DT([], ad=("driver", "date", "activity", "Minutes"))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in DT(KISA).items() if k != "fortnight_max"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**DT(KISA), "time_zone": "UTC"}},
]
