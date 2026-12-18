from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "readmission-30d"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Flag each admission row whose start falls within window_days calendar days after the same patient's "
            "previous discharge, and append the flag and the day gap as two new columns of the shared table.")
GOVDE = (
    "Her yatış satırında, aynı hastanın yatış tarihine göre bir önceki yatışının taburcu tarihinden bu yatışa "
    "geçen takvim günü farkını (d) hesaplar; 0 ≤ d ≤ `window_days` ise yatışı yeniden yatış olarak işaretler. "
    "İşaret (`readmit_column`) ve gün farkı (`days_since_column`) tablonun sonuna bu sırayla eklenir. Diğer "
    "sütunlar, hücreler, satır sayısı ve satır sırası değişmez. Bu beceri resmî bir kalite ölçüsü, tıbbi tanı, "
    "klinik karar ya da geri ödeme hesabı değildir; planlı/plansız ayrımı, transfer, ölüm, taburcu şekli, tanı "
    "ilişkisi, dışlama ve risk ayarı kapsam dışıdır.\n\n"
    "Girdi: `table`, `patient_column`, `admit_column`, `discharge_column`, `window_days` (JSON tam sayısı, "
    "1–365), `readmit_column`, `days_since_column`; yedisi zorunlu, başka alan yok.\n\n"
    "- Bir satır bir yatıştır. Sütun adları ve hasta kimlikleri birebir dizgi eşitliğiyle eşlenir (harf duyarlı, "
    "kırpma yok). Hasta kimliği boş ya da yalnız boşluk (`str.isspace()`) olamaz.\n"
    "- Yatış ve taburcu hücreleri `YYYY-MM-DD` (ASCII rakam) biçiminde, proleptik Gregoryen takvimde var olan, "
    "`0001-01-01`–`9999-12-31` aralığında günlerdir; saat, boşluk ya da başka ayraç yoktur. Her satırda "
    "taburcu ≥ yatış.\n"
    "- Önceki yatış: aynı hastanın, yatış tarihi bu satırınkinden kesin küçük satırları içinde yatış tarihi en "
    "büyük olanı; yoksa satır ilk yatıştır. Satırların tablodaki sırası etkisizdir. d = bu yatış tarihi − önceki "
    "yatışın taburcu tarihi (gün sırası farkı). Her yatış sonraki için önceki yatıştır.\n"
    "- İlk yatış: `\"false\"` ve `\"\"`. 0 ≤ d ≤ `window_days`: `\"true\"` ve d. d > `window_days`: `\"false\"` "
    "ve d. d baştaki sıfırsız tam sayı metnidir.\n\n"
    "Önkoşullar: `patient_column`, `admit_column`, `discharge_column` tabloda var ve birbirinden farklı; "
    "`readmit_column` ve `days_since_column` tabloda yok ve birbirinden farklı. Aynı hastanın aynı yatış tarihli "
    "iki satırı ve çakışan yatış (d < 0) girdiyi geçersiz kılar. Bütün hücreler JSON metnidir; adı geçmeyen "
    "sütunlar denetlenmez, aynen kopyalanır. Kurala uymayan tek bir hücre ya da satır çifti bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir; sütunlar ve `window_days` yine "
    "denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "patient_column", "admit_column", "discharge_column", "window_days", "readmit_column",
                 "days_since_column"],
    "description": "Yatış tablosu, hasta/yatış/taburcu sütun adları, gün penceresi ve eklenecek iki sütunun adı.",
    "properties": {
        "table": TABLO, "patient_column": SUTUN_ADI, "admit_column": SUTUN_ADI, "discharge_column": SUTUN_ADI,
        "window_days": {"type": "integer", "minimum": 1, "maximum": 365},
        "readmit_column": SUTUN_ADI, "days_since_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["first-only", "multi-patient"]
SINIRLAR = ["date-range", "discharge-order", "leap-day", "no-rows", "same-day-readmit", "window-days-range",
            "window-edge"]
UCLAR = ["chain-index", "exact-ids", "from-discharge", "same-date-patients", "unchecked-columns", "unsorted-rows"]
KAPSAM = {
    "multi-patient": "Üç hasta, satırlar karışık; yıl geçişi, pencere içi, pencere ucu (30) ve dışı (32, 35).",
    "first-only": "Her hastanın tek yatışı: hepsi `false` ve boş gün farkı.",
    "window-edge": "`window_days` 14: d = 13 ve 14 `true`, d = 15 `false`.",
    "same-day-readmit": "Aynı gün taburcu ve yatış d = 0 `true`; bir gün önce başlayan yatış (d = −1) "
                        "INVALID_INPUT.",
    "discharge-order": "Taburcu = yatış geçerli; taburcu yatıştan bir gün önce INVALID_INPUT.",
    "window-days-range": "`window_days` 1 ve 365 geçerli; 0 ve 366, metin, mantıksal değer ve eksik alan "
                         "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; `window_days` 0 ve olmayan sütun yine "
               "INVALID_INPUT.",
    "date-range": "`0001-01-01` ve `9999-12-31` geçerli (d = 3652058, yedi basamak); `0000-12-31` INVALID_INPUT.",
    "leap-day": "Proleptik Gregoryen: `2024-02-29` ve `2000-02-29` var, 1900 ve 2100 artık değil; `2025-02-29` "
                "ve `1900-02-29` INVALID_INPUT.",
    "unsorted-rows": "Ters ve araya karışık satırlar: önceki yatış satır sırasından değil yatış tarihinden bulunur.",
    "chain-index": "d yalnız hemen önceki yatışa göre; `false` işaretli yatış da sonraki için önceki yatıştır.",
    "from-discharge": "d önceki yatışın taburcu tarihinden sayılır, yatış tarihinden değil (uzun yatış).",
    "exact-ids": "`H-1`, `h-1`, `H-1 `, ` H-1` ayrı hastalar; yalnız boşluk sütun adı ` ` sıradan ad; "
                 "`Yeniden` ile `yeniden` farklı adlar.",
    "same-date-patients": "Farklı hastaların aynı tarihli ve çakışan yatışları serbesttir.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki tarih gibi görünen, boş, boşluk ya da `false` metinler "
                         "denetlenmez, aynen kopyalanır.",
}
ORNEK_GECERLI = "multi-patient"
ORNEK_GECERSIZ = "overlap-minus-one"
OGRETI = ("Her hasta için yatışlar yatış tarihine göre dizilmiş gibi düşünülür; her yatış yalnız hemen önceki "
          "yatışın taburcu gününe bakar. Gün farkı tam sayı gün sırası farkıdır (taburcu günü 0. gün); pencere iki "
          "ucuyla dahildir. İlk yatış işaretsizdir ve gün farkı boştur. Çakışan ya da aynı tarihli yatış, bozuk tarih "
          "ve boş hasta kimliği bütün girdiyi reddeder.")
KAYNAK = ("Kavram: ABD federal sağlık yayınlarındaki (AHRQ HCUP istatistik özetleri, CMS yeniden yatış ölçü "
          "açıklamaları; kamu malı) genel tüm nedenli yeniden yatış tanımı, sözleşmenin kendi sözleriyle; ölçü "
          "tabloları, dışlamalar ve kod alınmadı. Beklenen satırlar beceri koşusundan önce elle, ay uzunlukları "
          "toplanarak hesaplandı; ayrıca yalnız aritmetik denetimi için `datetime.date.toordinal` farkları "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her hastanın satırları yatış tarihine göre dizildi; her satırda d = yatış günü − hemen önceki
yatışın taburcu günü, ay sonuna kalan gün + sonraki ayların gün sayıları + yatış ayındaki gün olarak toplandı.
Ay uzunlukları: ocak 31, şubat 28 (artık yılda 29), mart 31, nisan 30, mayıs 31, haziran 30, temmuz 31, ağustos 31,
eylül 30, ekim 31, kasım 30, aralık 31. Artık yıl: 4'e bölünen, 100'e bölünüp 400'e bölünmeyenler hariç.
Sonuç: ilk yatış `false`/boş; 0 ≤ d ≤ pencere `true`/d; d > pencere `false`/d. Hesaplar ayrıca
`datetime.date.toordinal` farkıyla denetlendi (aritmetik denetimi; beceri kodu değil).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da şema dışı):
- Sonuç `{"table": {...}}` biçimindedir (ortak tablo sonucu).
- `readmit_column` ve `days_since_column` için boş ad `""` sözleşmede açıkça yasaklanmıyor; ortak sütun adı
  şeması (`minLength` 1) uygulandı, bunu sınayan vektör yazılmadı.
- `window_days` için `30.0` sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `30.0` `30` olur ve
  girdi geçerli hâle gelir; bu yüzden vektör yazılmadı. JSON şemasının `integer` tipi de `30.0`'ı kabul eder;
  reddi becerinin kendi denetimine kalır.
- Varsayılan sütun adları: hasta `hasta`, yatış `giris`, taburcu `cikis`, işaret `yeniden`, gün `gun`
  (vektör aksini söylemedikçe).

## multi-patient
Pencere 30. Satır sırası: K1 A-101 01-23, K2 B-202 02-04, K3 C-303, K4 A-101 2025-11-20, K5 B-202 03-14,
K6 A-101 03-01, K7 B-202 01-05, K8 A-101 2025-12-20.
- A-101 tarih sırasıyla: K4 (2025-11-20 → 2025-11-28), K8 (2025-12-20 → 2025-12-24), K1 (2026-01-23 →
  2026-01-25), K6 (2026-03-01 → 2026-03-03).
  K4 ilk → false, "". K8: 11-28'den 11-30'a 2 + 20 = 22 → true, 22.
  K1: 2025-12-24'ten 12-31'e 7 + 23 = 30 → 30 ≤ 30 → true, 30 (yıl geçişi, pencere ucu).
  K6: 01-25'ten 01-31'e 6 + şubat 28 + 1 = 35 → false, 35.
- B-202: K7 (01-05 → 01-05) ilk → false, "". K2 (02-04 → 02-10): 01-05'ten 26 + 4 = 30 → true, 30.
  K5 (03-14 → 03-15): 02-10'dan 02-28'e 18 + 14 = 32 → false, 32.
- C-303: K3 (02-01 → 02-28) tek → false, "".

## first-only
Pencere 30. P-1, P-2, P-3 aynı gün (2026-05-01) yatıyor, P-4 2026-04-30 → 2026-05-02 yatışı diğerleriyle çakışıyor;
hepsi farklı hasta ve her biri tek yatış → dört satır false, "".

## window-edge
Pencere 14. W: W1 (06-01 → 06-05) ilk; W2 (06-19 → 06-20): 06-05'ten 14 → true, 14; W3 (07-05 → 07-06):
06-20'den 06-30'a 10 + 5 = 15 → false, 15; W4 (07-19 → 07-19): 07-06'dan 13 → true, 13.
V: V1 (06-01 → 06-01) ilk; V2 (06-16 → 06-17): 15 → false, 15.

## same-day-readmit
Pencere 30. S1 (08-01 → 08-10) ilk; S2 (08-10 → 08-10): 08-10'dan 08-10'a 0 → true, 0 (aynı gün, ayrıca
taburcu = yatış); S3 (08-11 → 08-12): 1 → true, 1; S4 (08-12 → 08-14): S3'ün taburcu günü 08-12 → 0 → true, 0.
Geçersiz: 01-10 → 01-20 ve 01-19 → 01-25 (satırlar ters sırada): 01-19 − 01-20 = −1 → çakışma → INVALID_INPUT.

## discharge-order
Taburcu = yatış satırları (same-day-readmit, window-days-range, date-range vektörleri) geçerli.
Geçersiz: tek satır 2026-01-14 → 2026-01-13 (ilk yatış da denetlenir) → INVALID_INPUT.

## window-days-range
Pencere 1. M1 (09-01 → 09-02) ilk; M2 (09-02 → 09-03): 0 → true, 0; M3 (09-04 → 09-04): 1 → true, 1;
M4 (09-06 → 09-07): 2 → false, 2.
Pencere 365. Y1: 2024-01-01 → 2024-01-01 ilk; 2024-12-31 → 2025-01-02: 2024 artık yıl (366 gün), 12-31 yılın
366. günü, 01-01 1. günü → 365 → true, 365; 2026-01-03 → 2026-01-03: 2025-01-02'den 2026-01-02'ye 365 (2025
artık değil) + 1 = 366 → false, 366.
Y2: 2023-02-28 → 2023-02-28 ilk; 2024-02-28 → 2024-02-29: 2023-02-28'den 2024-02-28'e 365 (araya 2023-02-29
girmez) → true, 365; 2025-03-01 → 2025-03-01: 2024-02-29'dan 2024-12-31'e 306 (mart–aralık 31+30+31+30+31+31+30+
31+30+31) + 59 (2025 ocak 31 + şubat 28) = 365, + 1 = 366 → false, 366.
Geçersiz: 0, 366, "30", true, alan eksik.

## no-rows
columns [hasta, giris, cikis, not], rows [], pencere 1 → columns [hasta, giris, cikis, not, r, d], rows [].
Geçersiz: satırsız tabloda `window_days` 0; satırsız tabloda `patient_column` `hasta_no` (yok).

## date-range
Pencere 365. E: 0001-01-01 → 0001-01-01 ilk; 9999-12-31 → 9999-12-31: 1–9999 yıllarında artık yıl sayısı
⌊9999/4⌋ − ⌊9999/100⌋ + ⌊9999/400⌋ = 2499 − 99 + 24 = 2424; toplam gün 9999 × 365 + 2424 = 3649635 + 2424 =
3652059; d = 3652059 − 1 = 3652058 → false, 3652058.
G: 9999-12-30 → 9999-12-30 ilk; 9999-12-31 → 9999-12-31: 1 → true, 1.
Geçersiz: `0000-12-31` (yıl 0 aralık dışı).

## leap-day
Pencere 30. L: 2024-02-28 → 2024-02-29 ilk; 2024-03-01 → 2024-03-02: 02-29'dan 1 → true, 1.
C2000: 2000-02-29 → 2000-02-29 ilk (2000 400'e bölünür, artık); 2000-03-30 → 2000-03-31: 0 + 30 = 30 → true, 30.
C2100: 2100-02-28 → 2100-02-28 ilk; 2100-03-01 → 2100-03-01: 2100 artık değil → 1 → true, 1 (artık sayılsaydı 2).
C1900: 1900-02-01 → 1900-02-01 ilk; 1900-03-03 → 1900-03-03: 27 + 3 = 30 → true, 30 (artık sayılsaydı 31,
false olurdu).
Geçersiz: `2025-02-29` (taburcu) ve `1900-02-29` (yatış).

## unsorted-rows
Pencere 30. Satır sırası: U4, T2, U3, U2, T1, U1.
U tarih sırasıyla: U1 (09-01 → 09-03) ilk; U2 (10-05 → 10-10): 09-03'ten 09-30'a 27 + 5 = 32 → false, 32;
U3 (10-20 → 10-22): 10 → true, 10; U4 (10-30 → 10-31): 10-22'den 8 → true, 8.
T: T1 (10-01 → 10-02) ilk; T2 (10-15 → 10-16): 13 → true, 13.

## chain-index
Pencere 10. Z1 (01-01 → 01-02) ilk; Z2 (01-08 → 01-12): 6 → true, 6; Z3 (01-20 → 01-21): Z2'nin taburcusundan
8 → true, 8 (Z1'den sayılsaydı 18); Z4 (02-15 → 02-16): 01-21'den 10 + 15 = 25 → false, 25; Z5 (02-20 → 02-20):
false işaretli Z4'ün taburcusundan 4 → true, 4.

## from-discharge
Pencere 30. Q1 (01-01 → 03-15) ilk; Q2 (03-20 → 03-21): 03-15'ten 5 → true, 5 (yatıştan sayılsaydı 78);
Q3 (05-01 → 05-01): 03-21'den 10 + 30 + 1 = 41 → false, 41 (yatıştan sayılsaydı 42).

## exact-ids
Pencere 30; hasta sütunu adı ` ` (tek boşluk); tabloda `yeniden` var, `readmit_column` `Yeniden`.
`H-1` (02-01 → 02-03), `h-1` (02-05), `H-1 ` (02-07), ` H-1` (02-09), `H-1` (02-10 → 02-11).
Dört farklı kimlik; yalnız `H-1` iki yatışlı: ikinci yatış 02-03'ten 7 → true, 7. Diğerleri ilk → false, "".
Mevcut `yeniden` sütunu aynen kalır; yeni sütunlar `Yeniden`, `gun`.

## same-date-patients
first-only vektörü: farklı hastaların aynı yatış tarihi ve çakışan aralıkları geçersizlik doğurmaz.

## unchecked-columns
Pencere 30. K1 (03-01 → 03-02) ilk; K2 (03-10 → 03-10): 8 → true, 8; L (03-05 → 03-06) ilk → false, "".
`tani` (`2026/13/45`, boşluk, boş) ve `not` (boş, `false`, `-0`) hücreleri denetlenmez, aynen kopyalanır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
HGC = ["hasta", "giris", "cikis"]


def G(tablo, pencere=30, hasta="hasta", giris="giris", cikis="cikis", isaret="yeniden", gun="gun"):
    return {"table": tablo, "patient_column": hasta, "admit_column": giris, "discharge_column": cikis,
            "window_days": pencere, "readmit_column": isaret, "days_since_column": gun}


def SONUC(sutunlar, satirlar, ekler):
    assert len(satirlar) == len(ekler)
    return {"table": T(sutunlar, [list(s) + list(e) for s, e in zip(satirlar, ekler)])}


ILK = ("false", "")
E = lambda d: ("true", str(d))  # noqa: E731
H = lambda d: ("false", str(d))  # noqa: E731
GERI = lambda satirlar: G(T(HGC, satirlar))  # noqa: E731

COK = [["K1", "A-101", "2026-01-23", "2026-01-25", "Dahiliye"], ["K2", "B-202", "2026-02-04", "2026-02-10", ""],
       ["K3", "C-303", "2026-02-01", "2026-02-28", "Ortopedi"], ["K4", "A-101", "2025-11-20", "2025-11-28", ""],
       ["K5", "B-202", "2026-03-14", "2026-03-15", "Dahiliye"], ["K6", "A-101", "2026-03-01", "2026-03-03", "KVC"],
       ["K7", "B-202", "2026-01-05", "2026-01-05", ""], ["K8", "A-101", "2025-12-20", "2025-12-24", "Dahiliye"]]
TEK = [["P-1", "2026-05-01", "2026-05-03"], ["P-2", "2026-05-01", "2026-05-01"], ["P-3", "2026-05-01", "2026-06-15"],
       ["P-4", "2026-04-30", "2026-05-02"]]
KENAR = [["W", "2026-06-01", "2026-06-05"], ["W", "2026-06-19", "2026-06-20"], ["W", "2026-07-05", "2026-07-06"],
         ["W", "2026-07-19", "2026-07-19"], ["V", "2026-06-01", "2026-06-01"], ["V", "2026-06-16", "2026-06-17"]]
AYNI = [["S", "2026-08-01", "2026-08-10"], ["S", "2026-08-10", "2026-08-10"], ["S", "2026-08-11", "2026-08-12"],
        ["S", "2026-08-12", "2026-08-14"]]
BIR = [["M", "2026-09-01", "2026-09-02"], ["M", "2026-09-02", "2026-09-03"], ["M", "2026-09-04", "2026-09-04"],
       ["M", "2026-09-06", "2026-09-07"]]
YIL = [["Y1", "2024-01-01", "2024-01-01"], ["Y1", "2024-12-31", "2025-01-02"], ["Y1", "2026-01-03", "2026-01-03"],
       ["Y2", "2023-02-28", "2023-02-28"], ["Y2", "2024-02-28", "2024-02-29"], ["Y2", "2025-03-01", "2025-03-01"]]
UC = [["E", "0001-01-01", "0001-01-01"], ["G", "9999-12-30", "9999-12-30"], ["E", "9999-12-31", "9999-12-31"],
      ["G", "9999-12-31", "9999-12-31"]]
ARTIK = [["L", "2024-02-28", "2024-02-29"], ["L", "2024-03-01", "2024-03-02"], ["C2000", "2000-02-29", "2000-02-29"],
         ["C2000", "2000-03-30", "2000-03-31"], ["C2100", "2100-02-28", "2100-02-28"],
         ["C2100", "2100-03-01", "2100-03-01"], ["C1900", "1900-02-01", "1900-02-01"],
         ["C1900", "1900-03-03", "1900-03-03"]]
KARISIK = [["U", "2026-10-30", "2026-10-31"], ["T", "2026-10-15", "2026-10-16"], ["U", "2026-10-20", "2026-10-22"],
           ["U", "2026-10-05", "2026-10-10"], ["T", "2026-10-01", "2026-10-02"], ["U", "2026-09-01", "2026-09-03"]]
ZINCIR = [["Z", "2026-01-01", "2026-01-02"], ["Z", "2026-01-08", "2026-01-12"], ["Z", "2026-01-20", "2026-01-21"],
          ["Z", "2026-02-15", "2026-02-16"], ["Z", "2026-02-20", "2026-02-20"]]
UZUN = [["Q", "2026-01-01", "2026-03-15"], ["Q", "2026-03-20", "2026-03-21"], ["Q", "2026-05-01", "2026-05-01"]]
KIMLIK_SUT = [" ", "giris", "cikis", "yeniden"]
KIMLIK = [["H-1", "2026-02-01", "2026-02-03", "x"], ["h-1", "2026-02-05", "2026-02-06", "y"],
          ["H-1 ", "2026-02-07", "2026-02-08", ""], [" H-1", "2026-02-09", "2026-02-09", ""],
          ["H-1", "2026-02-10", "2026-02-11", "z"]]
SERBEST_SUT = ["hasta", "giris", "cikis", "tani", "not"]
SERBEST = [["K", "2026-03-01", "2026-03-02", "2026/13/45", ""], ["K", "2026-03-10", "2026-03-10", " ", "false"],
           ["L", "2026-03-05", "2026-03-06", "", "-0"]]
TEMEL = [["H-1", "2026-01-10", "2026-01-14"], ["H-1", "2026-02-13", "2026-02-20"]]
CIKTI = HGC + ["yeniden", "gun"]

VEKTORLER = [
    {"id": "multi-patient", "case": "typical", "covers": ["multi-patient", "unsorted-rows", "window-edge"],
     "oracle": "multi-patient",
     "input": G(T(["kayit", "hasta", "giris", "cikis", "servis"], COK)),
     "expected": SONUC(["kayit", "hasta", "giris", "cikis", "servis", "yeniden", "gun"], COK,
                       [E(30), E(30), ILK, ILK, H(32), H(35), ILK, E(22)])},
    {"id": "first-only", "case": "typical", "covers": ["first-only", "same-date-patients"], "oracle": "first-only",
     "input": G(T(HGC, TEK)), "expected": SONUC(CIKTI, TEK, [ILK] * 4)},
    # sınırlar
    {"id": "window-edge", "case": "boundary", "covers": ["window-edge"], "oracle": "window-edge",
     "input": G(T(HGC, KENAR), 14), "expected": SONUC(CIKTI, KENAR, [ILK, E(14), H(15), E(13), ILK, H(15)])},
    {"id": "same-day-readmit", "case": "boundary", "covers": ["discharge-order", "same-day-readmit"],
     "oracle": "same-day-readmit",
     "input": G(T(HGC, AYNI)), "expected": SONUC(CIKTI, AYNI, [ILK, E(0), E(1), E(0)])},
    {"id": "overlap-minus-one", "case": "invalid", "covers": ["same-day-readmit"], "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-19", "2026-01-25"], ["H-1", "2026-01-10", "2026-01-20"]])},
    {"id": "discharge-before-admit", "case": "invalid", "covers": ["discharge-order"], "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-14", "2026-01-13"]])},
    {"id": "window-days-one", "case": "boundary", "covers": ["same-day-readmit", "window-days-range"],
     "oracle": "window-days-range",
     "input": G(T(HGC, BIR), 1), "expected": SONUC(CIKTI, BIR, [ILK, E(0), E(1), H(2)])},
    {"id": "window-days-365", "case": "boundary", "covers": ["leap-day", "window-days-range"],
     "oracle": "window-days-range",
     "input": G(T(HGC, YIL), 365), "expected": SONUC(CIKTI, YIL, [ILK, E(365), H(366), ILK, E(365), H(366)])},
    {"id": "window-days-zero", "case": "invalid", "covers": ["window-days-range"], "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), 0)},
    {"id": "window-days-366", "case": "invalid", "covers": ["window-days-range"], "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), 366)},
    {"id": "window-days-string", "case": "invalid", "covers": ["window-days-range"], "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), "30")},
    {"id": "window-days-boolean", "case": "invalid", "covers": ["window-days-range"], "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), True)},
    {"id": "window-days-missing", "case": "invalid", "covers": ["window-days-range"], "oracle": "sozlesme",
     "input": {k: v for k, v in GERI(TEMEL).items() if k != "window_days"}},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(HGC + ["not"], []), 1, isaret="r", gun="d"),
     "expected": {"table": T(HGC + ["not", "r", "d"], [])}},
    {"id": "no-rows-window-zero", "case": "invalid", "covers": ["no-rows", "window-days-range"],
     "oracle": "sozlesme", "input": G(T(HGC, []), 0)},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(HGC, []), hasta="hasta_no")},
    {"id": "date-range", "case": "boundary", "covers": ["date-range"], "oracle": "date-range",
     "input": G(T(HGC, UC), 365), "expected": SONUC(CIKTI, UC, [ILK, ILK, H(3652058), E(1)])},
    {"id": "date-year-zero", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": GERI([["H-1", "0000-12-31", "0001-01-01"]])},
    {"id": "leap-day", "case": "boundary", "covers": ["leap-day"], "oracle": "leap-day",
     "input": G(T(HGC, ARTIK)), "expected": SONUC(CIKTI, ARTIK, [ILK, E(1), ILK, E(30), ILK, E(1), ILK, E(30)])},
    {"id": "feb-29-non-leap", "case": "invalid", "covers": ["leap-day"], "oracle": "sozlesme",
     "input": GERI([["H-1", "2025-02-28", "2025-02-29"]])},
    {"id": "feb-29-1900", "case": "invalid", "covers": ["leap-day"], "oracle": "sozlesme",
     "input": GERI([["H-1", "1900-02-29", "1900-03-01"]])},
    # uçlar
    {"id": "unsorted-rows", "case": "edge", "covers": ["unsorted-rows"], "oracle": "unsorted-rows",
     "input": G(T(HGC, KARISIK)), "expected": SONUC(CIKTI, KARISIK, [E(8), E(13), E(10), H(32), ILK, ILK])},
    {"id": "chain-index", "case": "edge", "covers": ["chain-index"], "oracle": "chain-index",
     "input": G(T(HGC, ZINCIR), 10), "expected": SONUC(CIKTI, ZINCIR, [ILK, E(6), E(8), H(25), E(4)])},
    {"id": "from-discharge", "case": "edge", "covers": ["from-discharge"], "oracle": "from-discharge",
     "input": G(T(HGC, UZUN)), "expected": SONUC(CIKTI, UZUN, [ILK, E(5), H(41)])},
    {"id": "exact-ids", "case": "edge", "covers": ["exact-ids"], "oracle": "exact-ids",
     "input": G(T(KIMLIK_SUT, KIMLIK), hasta=" ", isaret="Yeniden"),
     "expected": SONUC(KIMLIK_SUT + ["Yeniden", "gun"], KIMLIK, [ILK, ILK, ILK, ILK, E(7)])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": G(T(SERBEST_SUT, SERBEST)),
     "expected": SONUC(SERBEST_SUT + ["yeniden", "gun"], SERBEST, [ILK, E(8), ILK])},
    # önkoşullar ve şema
    {"id": "duplicate-admit-date", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-10", "2026-01-12"], ["H-2", "2026-01-10", "2026-01-11"],
                    ["H-1", "2026-01-10", "2026-01-14"]])},
    {"id": "date-unpadded", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-1-10", "2026-01-14"]])},
    {"id": "date-trailing-space", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-10", "2026-01-14 "]])},
    {"id": "date-empty", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-10", "2026-01-14"], ["H-2", "2026-01-11", ""]])},
    {"id": "date-non-ascii-digit", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-1\u0660", "2026-01-14"]])},
    {"id": "patient-id-empty", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-10", "2026-01-14"], ["", "2026-01-11", "2026-01-12"]])},
    {"id": "patient-id-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["\u00a0", "2026-01-10", "2026-01-14"]])},
    {"id": "patient-column-case", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), hasta="Hasta")},
    {"id": "admit-equals-discharge-column", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), cikis="giris")},
    {"id": "readmit-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), isaret="cikis")},
    {"id": "readmit-equals-days-column", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HGC, TEMEL), isaret="r", gun="r")},
    {"id": "null-cell", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(HGC + ["not"], [["H-1", "2026-01-10", "2026-01-14", None]]))},
    {"id": "row-short", "case": "invalid", "oracle": "sozlesme",
     "input": GERI([["H-1", "2026-01-10", "2026-01-14"], ["H-1", "2026-02-13"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**GERI(TEMEL), "planned_column": "p"}},
]
