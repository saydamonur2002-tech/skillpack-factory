from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "day-count-accrual"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count days between two dates under ACT/360, ACT/365F or 30E/360, compute the year fraction and the exact "
            "simple-interest accrual rounded half-up, and append them as three new columns of the shared table.")
GOVDE = (
    "Her satırda (bir tahakkuk) anapara, yıllık oran ve tarih aralığından seçilen gün sayım kuralıyla (`ACT/360`, "
    "`ACT/365F`, `30E/360`) gün sayısını, yıl kesrini ve basit faiz tahakkukunu hesaplar ve `days_column`, "
    "`year_fraction_column`, `accrual_column` adlarıyla bu sırayla tablonun sonuna ekler. Girdi sütunları, satır "
    "sırası ve hücreler değişmez. Tahakkuk basit faizdir; oran yıllık ve kesir olarak yazılır (`0.4250` = %42,50). "
    "Kapsam dışı: ACT/ACT, 30/360 US, 30E+/360, 30/360 ISDA, Şubat sonu düzeltmeleri, iş günü ve tatil takvimi, "
    "bileşik faiz, kupon ve ödeme takvimi. Beceri kredi, yatırım, mevzuat ya da hukuki görüş vermez; hangi kuralın "
    "uygulanacağına karar vermez.\n\n"
    "Girdi: `table`, `id_column`, `amount_column`, `rate_column`, `start_column`, `end_column`, `days_column`, "
    "`year_fraction_column`, `accrual_column`, `decimals` zorunlu; `convention` (istek düzeyinde tek kural) ile "
    "`convention_column` (satır başına kural sütunu) alanlarından tam olarak biri bulunur; başka alan yok.\n\n"
    "- Adlar birebir dizgidir (kırpma yok, harf duyarlı; `\" \"` geçerli bir addır). Girdi sütunları tabloda vardır "
    "ve birbirinden farklıdır; üç yeni sütun tabloda yoktur ve birbirinden farklıdır. Bütün hücreler JSON metnidir; "
    "adı geçmeyen sütunlar denetlenmez ve olduğu gibi kopyalanır.\n"
    "- Kimlik hücresi `\"\"` olamaz; kimlikler birebir dizgi olarak birbirinden farklıdır.\n"
    "- Anapara ve oran ondalık metindir: `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Anapara "
    "≥ 0; oran negatif olabilir.\n"
    "- Tarih `YYYY-MM-DD` deseninde geçerli Gregoryen gündür: yıl 0001–9999, ay 01–12, gün ayın gün sayısını "
    "aşmaz; artık yıl 4'e bölünen yıldır, 100'e bölünüp 400'e bölünmeyen yıl artık değildir. Bitiş ≥ başlangıç.\n"
    "- Kural tam olarak `ACT/360`, `ACT/365F` ya da `30E/360`dir (harf duyarlı, kırpma yok). `convention` ve "
    "`decimals` (0–8 JSON tam sayısı) satır olmasa da doğrulanır.\n\n"
    "Hesap: gün sayısında başlangıç günü dahil değil, bitiş günü dahildir (aynı gün → 0). ACT kurallarında gün "
    "takvim günü farkıdır. 30E/360: D1 31 ise 30, D2 31 ise 30 alınır; gün = 360 × (Y2 − Y1) + 30 × (M2 − M1) + "
    "(D2 − D1); Şubat sonu düzeltmesi yoktur. Taban ACT/360 ve 30E/360 için 360, ACT/365F için 365 (artık yılda "
    "da). Yıl kesri = gün / taban, kesin, 10 kesir basamağına `half_up` yuvarlanır ve her zaman 10 kesir "
    "basamağıyla yazılır. Tahakkuk = anapara × oran × gün / taban, kesin; `decimals` basamağa `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır, tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok), `-0` "
    "yazılmaz. Gün ondalıksız tam sayı metnidir. Yazılacak değer 32 tam basamağı aşarsa girdi geçersizdir. Kayan "
    "nokta yoktur.\n\n"
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız üç sütun adı eklenir.")
KURAL = {"enum": ["ACT/360", "ACT/365F", "30E/360"]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "amount_column", "rate_column", "start_column", "end_column", "days_column",
                 "year_fraction_column", "accrual_column", "decimals"],
    "oneOf": [{"required": ["convention"]}, {"required": ["convention_column"]}],
    "description": "Tablo, kimlik, anapara, oran, başlangıç ve bitiş sütunları, kural (istekte ya da sütunda), üç "
                   "yeni sütun adı ve tahakkukun kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "amount_column": SUTUN_ADI, "rate_column": SUTUN_ADI,
        "start_column": SUTUN_ADI, "end_column": SUTUN_ADI, "convention": KURAL, "convention_column": SUTUN_ADI,
        "days_column": SUTUN_ADI, "year_fraction_column": SUTUN_ADI, "accrual_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-convention", "request-convention"]
SINIRLAR = ["date-order", "date-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "leap-year",
            "month-length", "no-rows", "non-negative-amount"]
UCLAR = ["act365f-leap", "equal-decimal-forms", "exact-names", "half-up-tie", "negative-rate", "negative-zero",
         "thirty-e-31st", "thirty-e-feb-end"]
KAPSAM = {
    "request-convention": "İstekte tek kural: ACT/360 (sözleşme Örnek 1), ACT/365F ve 30E/360; adı geçmeyen sütun "
                          "denetlenmez ve aynen taşınır.",
    "column-convention": "Satır başına kural sütunu; aynı tarih aralığı üç kuralla (sözleşme Örnek 2).",
    "date-order": "Aynı gün geçerli (0 gün), ertesi gün 1 gün; bitiş başlangıçtan bir gün önce INVALID_INPUT.",
    "date-range": "0001-01-01 → 9999-12-31 üç kuralla geçerli; yıl 0000 INVALID_INPUT.",
    "leap-year": "2024-02-29 ve 2000-02-29 geçerli, 2100 artık değil; 2023-02-29 ve 1900-02-29 INVALID_INPUT.",
    "month-length": "30 Nisan, 30 Haziran, 30 Kasım, 28 Şubat 2023 ve 31'ler geçerli; 2024-04-31 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız, tam yarı sıfırdan uzağa) ve 8 geçerli; 9 ve `\"2\"` INVALID_INPUT. "
                      "Yıl kesri `decimals`'tan bağımsız 10 basamak.",
    "fraction-digits-max": "8 kesir basamaklı anapara ve oran kesin çarpılır; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı tahakkuk geçerli; 33 basamak ve yuvarlamayla 10^32 INVALID_INPUT.",
    "no-rows": "Satırsız tablo (istekte kural ya da kural sütunu): yalnız üç sütun adı eklenir; satırsızken geçersiz "
               "kural INVALID_INPUT.",
    "non-negative-amount": "Anapara `0`, `-0`, `0.00` ve `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "thirty-e-31st": "30E/360'ta 31 → 30: 30 → 31 Ocak 0 gün, 31 Ocak → 31 Mart 60, 31 Aralık → 31 Ocak 30, "
                     "31 Ocak → 1 Şubat 1 gün.",
    "thirty-e-feb-end": "30E/360'ta Şubat sonu düzeltmesi yok: 28 ve 29 Şubat olduğu gibi kalır.",
    "act365f-leap": "ACT/365F tabanı artık yılda da 365: 366 gün → `1.0027397260`.",
    "half-up-tie": "Tahakkuk tam yarıda sıfırdan uzağa: `0.125` → `0.13`, `-2.125` → `-2.13`, `-0.005` → `-0.01`; "
                   "yarı olmayan `0.12499999` → `0.12`.",
    "negative-zero": "Sıfıra yuvarlanan negatif tahakkuk ve `-0.0` oran `0.00` yazılır, `-0.00` değil.",
    "negative-rate": "Negatif oran serbest, tahakkuk negatif çıkar.",
    "exact-names": "Yalnız boşluk olan `\" \"` sütun adı, harfi farklı `Bas`/`bas` ve `gun`/`Gun` ayrı adlardır; "
                   "`K1` ile `k1` ayrı kimliklerdir.",
    "equal-decimal-forms": "`0360.00`, `0.10`, `00001000`, `0.050000`, `-0.0` gibi yazımlar değeriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "request-act360"
ORNEK_GECERSIZ = "both-conventions"
OGRETI = ("Gün sayısı yalnız takvimden ya da 30E/360 formülünden gelir; yıl kesri ve tahakkuk bu tam sayıdan kesin "
          "kesirle hesaplanır ve yalnız sonda, yıl kesri 10 basamağa, tahakkuk `decimals` basamağa `half_up` "
          "yuvarlanır. Tahakkukta yuvarlanmış yıl kesri kullanılmaz. Tek bir hatalı hücre bütün girdiyi geçersiz "
          "kılar.")
KAYNAK = ("Gün sayım kuralları sözleşmedeki kendi tanımlarından (gerçek takvim günü / 360, gerçek takvim günü / 365 "
          "sabit taban, 30E/360: ayın 31'i 30 sayılır) ve basit faiz formülünden elle uygulandı. Beklenen değerler "
          "beceri koşusundan önce elle hesaplandı: takvim günleri ay ay toplandı, kesirler uzun bölmeyle "
          "yuvarlandı. Yalnız aritmetik denetimi için `datetime.date` gün farkı ve `fractions.Fraction` ile kesin "
          "kesir karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Gün: ACT kurallarında ay ay takvim günü toplamı (başlangıç günü hariç, bitiş günü dahil); 30E/360'ta
D1 ve D2 31 ise 30 alınır, gün = 360 × (Y2 − Y1) + 30 × (M2 − M1) + (D2 − D1). Taban ACT/360 ve 30E/360'ta 360,
ACT/365F'te 365. Yıl kesri gün / taban, 11. basamağa bakılarak 10 basamağa `half_up`. Tahakkuk
anapara × oran × gün / taban kesin kesir, `decimals` basamağa `half_up` (tam yarıda sıfırdan uzağa), `-0` yazılmaz.

Notlar:
- Yıl kesrinde tam yarı oluşamaz: gün/360 ancak 9 | gün ise sonludur ve o zaman en çok 3 kesir basamağı taşır;
  gün/365 ancak 73 | gün ise sonludur ve en çok 1 kesir basamağı taşır. Bu yüzden yıl kesri için yarı vektörü yok.
- Yıl kesri 32 tam basamağı aşamaz (en büyük aralık 3652058 gün / 360 ≈ 10144.6).
- `decimals` için `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığında `2.0`, `2` olur ve girdi
  geçerli hâle gelir. `"2"` (metin) vektörü yazıldı; `true` için vektör yazılmadı.
- Sözleşmede sessiz kalan noktalar için vektör yazılmadı: yalnız boşluktan oluşan kimlik hücresi (`" "`) geçerli
  mi; hatalı girdide hangi denetimin önce çalıştığı (sonuç her durumda aynı hata zarfı).

## request-act360
Sözleşme Örnek 1, ACT/360, decimals 2.
T1 15 Ocak → 15 Nisan 2024: 16 + 29 + 31 + 15 = 91 gün. 91/360 = 0.2527777777|7… → 0.2527777778.
1000000 × 0.0425 × 91 / 360 = 3867500 / 360 = 10743.0555… → 10743.06.
T2 aynı gün → 0, 0.0000000000, 0.00.

## request-act365f
ACT/365F, decimals 2.
A1: sözleşmedeki T1, 91 gün; 91/365 = 0.2493150684|9… → 0.2493150685; 3867500 / 365 = 10595.8904… → 10595.89.
A2: 250000, 0.18, 1 Temmuz → 31 Aralık 2023: 30 + 31 + 30 + 31 + 30 + 31 = 183 gün. 183/365 =
0.5013698630|1… → 0.5013698630. 250000 × 0.18 = 45000; 45000 × 183 / 365 = 8235000 / 365 = 22561.6438… → 22561.64.
A3: 1, 0, aynı gün → 0, 0.0000000000, 0.00.
`not` sütunu (`x/y`, boş, `1e5`) denetlenmez.

## request-30e360
30E/360, decimals 2.
B1: sözleşmedeki T1: D1 = 15, D2 = 15, 30 × 3 = 90 gün, 0.2500000000, 42500 × 90 / 360 = 10625.00.
B2: 120000, 0.30, 2023-01-31 → 2023-07-31: D1 31 → 30, D2 31 → 30; 30 × 6 = 180; 180/360 = 0.5000000000;
120000 × 0.3 × 180 / 360 = 18000.00.
B3: 5000, 0.12, 2023-11-15 → 2024-02-10: 360 × 1 + 30 × (2 − 11) + (10 − 15) = 360 − 270 − 5 = 85;
85/360 = 0.2361111111|1… → 0.2361111111; 600 × 85 / 360 = 141.666… → 141.67.

## column-convention
Sözleşme Örnek 2 (kural sütunu `kural`, decimals 2).
N1 30E/360 2023-02-28 → 2023-03-31: D1 = 28, D2 → 30; 30 + 2 = 32; 0.0888888889; 5000 × −0.005 × 32 / 360 =
−800/360 = −2.222… → −2.22.
N2 ACT/360: 1 + 30 = 31 gün; 0.0861111111; −775/360 = −2.1527… → −2.15.
N3 ACT/365F: 31 gün; 31/365 = 0.0849315068|49… → 0.0849315068; −775/365 = −2.1232… → −2.12.
N4 ACT/360 1 gün: 0.0027777778; 1 × −0.001 / 360 = −0.0000027… → 0.00 (−0 yazılmaz).

## date-order
ACT/360, 1000, 0.36, decimals 2. S1 2024-05-10 → 2024-05-10: 0 gün, 0.0000000000, 0.00.
S2 2024-05-10 → 2024-05-11: 1 gün, 1/360 → 0.0027777778, 360 × 1 / 360 = 1.00.
Bitiş 2024-05-10, başlangıç 2024-05-11 (ilk satır geçerli) → INVALID_INPUT.

## date-range
Kural sütunu, anapara 1, oran 1, 0001-01-01 → 9999-12-31, decimals 2.
ACT: 0001-01-01 → 10000-01-01 = 9999 × 365 + artık yıl sayısı (2499 − 99 + 24 = 2424) = 3649635 + 2424 = 3652059;
bir gün eksik → 3652058.
ACT/360: 3652058 = 360 × 10144 + 218; 218/360 = 0.6055555555|5… → 10144.6055555556; tahakkuk 10144.6055… → 10144.61.
ACT/365F: 3652058 = 365 × 10005 + 233; 233/365 = 0.6383561643|8… → 10005.6383561644; tahakkuk → 10005.64.
30E/360: D2 31 → 30; 360 × 9998 + 30 × 11 + (30 − 1) = 3599280 + 330 + 29 = 3599639; 3599639 = 360 × 9998 + 359;
359/360 = 0.9972222222|2… → 9998.9972222222; tahakkuk 9998.99722… → 9999.00.
Başlangıç 0000-01-01 → INVALID_INPUT.

## leap-year
ACT/360, 3600, 0.1 (tahakkuk = gün × 360 / 360 = gün), decimals 2.
L1 2024-02-28 → 2024-03-01: 2024 artık, 2 gün, 0.0055555556, 2.00.
L2 2023-02-28 → 2023-03-01: 1 gün, 0.0027777778, 1.00.
L3 2000-02-28 → 2000-03-01: 2000 artık (400'e bölünür), 2 gün, 0.0055555556, 2.00.
L4 2100-02-28 → 2100-03-01: 2100 artık değil, 1 gün, 1.00.
L5 2024-02-29 → 2025-02-28: 1 + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 31 + 31 + 28 = 365 gün;
365/360 = 1.01388888888… → 1.0138888889; 365.00.
L6 2000-02-29 → 2000-03-01: 1 gün, 1.00.
2023-02-29 ve 1900-02-29 → INVALID_INPUT.

## month-length
ACT/360, 3600, 0.1, decimals 2 (tahakkuk = gün).
M1 2024-04-30 → 2024-05-31: 31 gün, 0.0861111111, 31.00.
M2 2024-06-30 → 2024-09-30: 31 + 31 + 30 = 92 gün, 92/360 = 0.25555… → 0.2555555556, 92.00.
M3 2024-11-30 → 2024-12-31: 31 gün, 0.0861111111, 31.00.
M4 2023-01-31 → 2023-02-28: 28 gün, 0.0777777778, 28.00.
2024-04-31 → INVALID_INPUT.

## decimals-range
decimals 0, ACT/360: T1 10743.0555… → 10743 (nokta yok). 1000, 0.18, 10 gün: 180 × 10 / 360 = 5 → 5.
100, 0.09, 2024-01-01 → 2024-03-01 = 31 + 29 = 60 gün: 9 × 60 / 360 = 1.5 tam yarı → 2; oran −0.09 → −1.5 → −2.
Yıl kesirleri yine 10 basamak: 0.2527777778, 0.0277777778, 0.1666666667.
decimals 8, ACT/360: T1 193375/18 = 10743.05555555|55… → 10743.05555556. 7, 0.1, 1 gün: 0.7/360 =
0.00194444|44… → 0.00194444. 1, 0.00000001, 1 gün: 0.0000000000277… → 0.00000000; oran −0.00000001 → 0.00000000.
decimals 9 ve `"2"` → INVALID_INPUT.

## fraction-digits-max
ACT/360, 2023-01-01 → 2023-12-27 = 360 gün (27 Aralık yılın 361. günü), decimals 8: tahakkuk = anapara × oran.
1234.56789012 × 0.12345678 = 152.41577640|5609… → 8. basamaktan sonra 56… → 152.41577641. Yıl kesri 1.0000000000.
Anapara `1234.567890123` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
ACT/360, 360 gün (2023-01-01 → 2023-12-27), decimals 0: tahakkuk = anapara × oran.
N = 32 dokuz. I1: 3·10^31 × 3 = 9·10^31 (32 basamak) geçerli. I2: N × 1 = N. I3: N.4 × 1 = N.4 → N.
I4: N × −1 = −N.
3·10^31 × 4 = 1.2·10^32 (33 basamak) → INVALID_INPUT. N.5 × 1 → half_up → 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
columns [no, anapara, oran, bas, bit], rows [], ACT/365F → yalnız gun, yk, faiz eklenir.
Kural sütunu `kural` ile aynısı. Satırsızken `"convention":"ACT/365"` → INVALID_INPUT.

## non-negative-amount
ACT/360, oran 0.5, 2024-01-01 → 2024-07-01 = 31 + 29 + 31 + 30 + 31 + 30 = 182 gün; 182/360 = 0.50555… →
0.5055555556. Anapara 0, -0, 0.00 → 0.00; 0.00000001 × 0.5 × 182/360 ≈ 0.0000000025 → 0.00.
Anapara -0.00000001 → INVALID_INPUT.

## thirty-e-31st
30E/360, 1000, 0.1, decimals 2.
C1 2023-01-30 → 2023-01-31: D2 → 30; 0 gün; 0.0000000000; 0.00.
C2 2023-01-31 → 2023-03-31: 30 × 2 = 60; 0.1666666667; 100 × 60/360 = 16.666… → 16.67.
C3 2023-12-31 → 2024-01-31: 360 − 330 + 0 = 30; 0.0833333333; 8.333… → 8.33.
C4 2023-03-31 → 2023-04-30: 30; 0.0833333333; 8.33.
C5 2023-01-31 → 2023-02-01: 30 + (1 − 30) = 1; 0.0027777778; 100/360 = 0.2777… → 0.28.

## thirty-e-feb-end
30E/360, 3600, 0.1 (tahakkuk = gün), decimals 2.
D1 2024-01-31 → 2024-02-29: 30 + (29 − 30) = 29; 0.0805555556; 29.00.
D2 2024-02-29 → 2024-03-31: 30 + (30 − 29) = 31; 0.0861111111; 31.00.
D3 2023-02-28 → 2023-03-01: 30 + (1 − 28) = 3; 0.0083333333; 3.00.
D4 2023-02-28 → 2023-08-31: 30 × 6 + (30 − 28) = 182; 0.5055555556; 182.00.

## act365f-leap
ACT/365F, 365000, 0.1 (tahakkuk = 36500 × gün / 365 = 100 × gün), decimals 2.
E1 2024-01-01 → 2025-01-01: 366 gün; 366/365 = 1.00273972602|7… → 1.0027397260; 36600.00.
E2 2023-01-01 → 2024-01-01: 365 gün; 1.0000000000; 36500.00.
E3 2024-02-28 → 2024-03-01: 2 gün; 2/365 = 0.00547945205|47… → 0.0054794521; 200.00.

## half-up-tie
30E/360, 2023-01-01 → 2024-01-01 = 360 gün, anapara 1: tahakkuk = oran; yıl kesri 1.0000000000; decimals 2.
0.125 → 0.13; −0.125 → −0.13; −2.125 → −2.13; 0.135 → 0.14; −0.005 → −0.01; 0.12499999 → 0.12;
−0.004 → 0.00 (−0 yazılmaz).

## exact-names
columns [" ", "Bas", "bas", "a", "r", "bit"]; id " ", start "bas", yeni sütunlar gun, Gun ve "  " (iki boşluk);
ACT/360, decimals 2. `Bas` sütunu (`dün`, boş) denetlenmez.
K1: 91 gün, 0.2527777778, 10743.06 (Örnek 1). k1 (K1'den farklı kimlik): 2024-03-01 → 2024-03-02, 1 gün,
0.0027777778, 720 × 0.5 / 360 = 1.00.

## equal-decimal-forms
ACT/360, decimals 2.
E1 `0360.00`, `0.10`, 2024-01-01 → 2024-01-11 = 10 gün: 0.0277777778; 36 × 10 / 360 = 1.00.
E2 `1000`, `-0.0`, 2024-01-01 → 2024-12-31 = 365 gün: 1.0138888889; 0 → 0.00.
E3 `00001000`, `0.050000`, 2024-01-01 → 2024-02-01 = 31 gün: 0.0861111111; 50 × 31 / 360 = 4.3055… → 4.31.
Hücreler olduğu gibi kalır.

## Geçersiz (sözleşme)
İkisi birden `convention` ve `convention_column`; ikisi de yok; kural sütununda `act/360`; yinelenen kimlik; boş
kimlik; `days_column` tabloda var; fazladan alan; `decimals` `"2"`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + list(e) for s, e in zip(satirlar, ekler)]  # noqa: E731
C5 = ["no", "anapara", "oran", "bas", "bit"]
C6 = C5 + ["kural"]
YENI = ["gun", "yk", "faiz"]


def B(tablo, kural=None, ondalik=2, kural_sutunu=None, **ek):
    girdi = {"table": tablo, "id_column": "no", "amount_column": "anapara", "rate_column": "oran",
             "start_column": "bas", "end_column": "bit", "days_column": "gun", "year_fraction_column": "yk",
             "accrual_column": "faiz", "decimals": ondalik}
    if kural is not None:
        girdi["convention"] = kural
    if kural_sutunu is not None:
        girdi["convention_column"] = kural_sutunu
    girdi.update(ek)
    return girdi


def R(satirlar, kural, ondalik, ekler, sutunlar=C5):
    return {"input": B(T(sutunlar, satirlar), kural, ondalik), "expected": SONUC(sutunlar + YENI, EK(satirlar, ekler))}


N = "9" * 32
UC = "3" + "0" * 31
DOKUZ_UC = "9" + "0" * 31
ORN1 = [["T1", "1000000", "0.0425", "2024-01-15", "2024-04-15"], ["T2", "750", "0.1", "2024-03-31", "2024-03-31"]]
ORN2 = [["N1", "5000", "-0.005", "2023-02-28", "2023-03-31", "30E/360"],
        ["N2", "5000", "-0.005", "2023-02-28", "2023-03-31", "ACT/360"],
        ["N3", "5000", "-0.005", "2023-02-28", "2023-03-31", "ACT/365F"],
        ["N4", "1", "-0.001", "2024-01-01", "2024-01-02", "ACT/360"]]
A365 = [["A1", "1000000", "0.0425", "2024-01-15", "2024-04-15", "x/y"],
        ["A2", "250000", "0.18", "2023-07-01", "2023-12-31", ""], ["A3", "1", "0", "2024-01-01", "2024-01-01", "1e5"]]
E30 = [["B1", "1000000", "0.0425", "2024-01-15", "2024-04-15"], ["B2", "120000", "0.30", "2023-01-31", "2023-07-31"],
       ["B3", "5000", "0.12", "2023-11-15", "2024-02-10"]]
SIRA = [["S1", "1000", "0.36", "2024-05-10", "2024-05-10"], ["S2", "1000", "0.36", "2024-05-10", "2024-05-11"]]
ARALIK = [["R1", "1", "1", "0001-01-01", "9999-12-31", "ACT/360"],
          ["R2", "1", "1", "0001-01-01", "9999-12-31", "ACT/365F"],
          ["R3", "1", "1", "0001-01-01", "9999-12-31", "30E/360"]]
ARTIK = [["L1", "3600", "0.1", "2024-02-28", "2024-03-01"], ["L2", "3600", "0.1", "2023-02-28", "2023-03-01"],
         ["L3", "3600", "0.1", "2000-02-28", "2000-03-01"], ["L4", "3600", "0.1", "2100-02-28", "2100-03-01"],
         ["L5", "3600", "0.1", "2024-02-29", "2025-02-28"], ["L6", "3600", "0.1", "2000-02-29", "2000-03-01"]]
AY = [["M1", "3600", "0.1", "2024-04-30", "2024-05-31"], ["M2", "3600", "0.1", "2024-06-30", "2024-09-30"],
      ["M3", "3600", "0.1", "2024-11-30", "2024-12-31"], ["M4", "3600", "0.1", "2023-01-31", "2023-02-28"]]
OND0 = [["T1", "1000000", "0.0425", "2024-01-15", "2024-04-15"], ["P1", "1000", "0.18", "2024-01-01", "2024-01-11"],
        ["P2", "100", "0.09", "2024-01-01", "2024-03-01"], ["P3", "100", "-0.09", "2024-01-01", "2024-03-01"]]
OND8 = [["T1", "1000000", "0.0425", "2024-01-15", "2024-04-15"], ["Q1", "7", "0.1", "2024-01-01", "2024-01-02"],
        ["Q2", "1", "0.00000001", "2024-01-01", "2024-01-02"], ["Q3", "1", "-0.00000001", "2024-01-01", "2024-01-02"]]
YIL = ("2023-01-01", "2023-12-27")
TAM = [["I1", UC, "3", *YIL], ["I2", N, "1", *YIL], ["I3", N + ".4", "1", *YIL], ["I4", N, "-1", *YIL]]
SIFIR = [["Z1", "0", "0.5", "2024-01-01", "2024-07-01"], ["Z2", "-0", "0.5", "2024-01-01", "2024-07-01"],
         ["Z3", "0.00", "0.5", "2024-01-01", "2024-07-01"], ["Z4", "0.00000001", "0.5", "2024-01-01", "2024-07-01"]]
OTUZ = [["C1", "1000", "0.1", "2023-01-30", "2023-01-31"], ["C2", "1000", "0.1", "2023-01-31", "2023-03-31"],
        ["C3", "1000", "0.1", "2023-12-31", "2024-01-31"], ["C4", "1000", "0.1", "2023-03-31", "2023-04-30"],
        ["C5", "1000", "0.1", "2023-01-31", "2023-02-01"]]
SUBAT = [["D1", "3600", "0.1", "2024-01-31", "2024-02-29"], ["D2", "3600", "0.1", "2024-02-29", "2024-03-31"],
         ["D3", "3600", "0.1", "2023-02-28", "2023-03-01"], ["D4", "3600", "0.1", "2023-02-28", "2023-08-31"]]
F365 = [["E1", "365000", "0.1", "2024-01-01", "2025-01-01"], ["E2", "365000", "0.1", "2023-01-01", "2024-01-01"],
        ["E3", "365000", "0.1", "2024-02-28", "2024-03-01"]]
YARI = [[f"H{i}", "1", oran, "2023-01-01", "2024-01-01"] for i, oran in
        enumerate(["0.125", "-0.125", "-2.125", "0.135", "-0.005", "0.12499999", "-0.004"], 1)]
BICIM = [["E1", "0360.00", "0.10", "2024-01-01", "2024-01-11"], ["E2", "1000", "-0.0", "2024-01-01", "2024-12-31"],
         ["E3", "00001000", "0.050000", "2024-01-01", "2024-02-01"]]
AD_SUT = [" ", "Bas", "bas", "a", "r", "bit"]
AD_SAT = [["K1", "dün", "2024-01-15", "1000000", "0.0425", "2024-04-15"],
          ["k1", "", "2024-03-01", "720", "0.5", "2024-03-02"]]
GECERLI_SATIR = ["T1", "1000000", "0.0425", "2024-01-15", "2024-04-15"]


def GEC(satirlar, kural="ACT/360", ondalik=2, sutunlar=C5, **ek):
    return B(T(sutunlar, satirlar), kural, ondalik, **ek)


VEKTORLER = [
    {"id": "request-act360", "case": "typical", "covers": ["request-convention"], "oracle": "request-act360",
     **R(ORN1, "ACT/360", 2, [("91", "0.2527777778", "10743.06"), ("0", "0.0000000000", "0.00")])},
    {"id": "request-act365f", "case": "typical", "covers": ["request-convention"], "oracle": "request-act365f",
     **R(A365, "ACT/365F", 2, [("91", "0.2493150685", "10595.89"), ("183", "0.5013698630", "22561.64"),
                               ("0", "0.0000000000", "0.00")], C5 + ["not"])},
    {"id": "request-30e360", "case": "typical", "covers": ["request-convention", "thirty-e-31st"],
     "oracle": "request-30e360",
     **R(E30, "30E/360", 2, [("90", "0.2500000000", "10625.00"), ("180", "0.5000000000", "18000.00"),
                             ("85", "0.2361111111", "141.67")])},
    {"id": "column-convention", "case": "typical", "covers": ["column-convention", "negative-rate", "negative-zero",
                                                               "thirty-e-feb-end"],
     "oracle": "column-convention",
     "input": B(T(C6, ORN2), None, 2, "kural"),
     "expected": SONUC(C6 + YENI, EK(ORN2, [("32", "0.0888888889", "-2.22"), ("31", "0.0861111111", "-2.15"),
                                             ("31", "0.0849315068", "-2.12"), ("1", "0.0027777778", "0.00")]))},
    # sınırlar
    {"id": "same-day-and-next", "case": "boundary", "covers": ["date-order"], "oracle": "date-order",
     **R(SIRA, "ACT/360", 2, [("0", "0.0000000000", "0.00"), ("1", "0.0027777778", "1.00")])},
    {"id": "end-before-start", "case": "invalid", "covers": ["date-order"], "oracle": "sozlesme",
     "input": GEC([SIRA[0], ["S2", "1000", "0.36", "2024-05-11", "2024-05-10"]])},
    {"id": "full-date-range", "case": "boundary", "covers": ["date-range"], "oracle": "date-range",
     "input": B(T(C6, ARALIK), None, 2, "kural"),
     "expected": SONUC(C6 + YENI, EK(ARALIK, [("3652058", "10144.6055555556", "10144.61"),
                                               ("3652058", "10005.6383561644", "10005.64"),
                                               ("3599639", "9998.9972222222", "9999.00")]))},
    {"id": "year-zero", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": GEC([["Y1", "1", "1", "0000-01-01", "2024-01-01"]])},
    {"id": "leap-days", "case": "boundary", "covers": ["leap-year"], "oracle": "leap-year",
     **R(ARTIK, "ACT/360", 2, [("2", "0.0055555556", "2.00"), ("1", "0.0027777778", "1.00"),
                               ("2", "0.0055555556", "2.00"), ("1", "0.0027777778", "1.00"),
                               ("365", "1.0138888889", "365.00"), ("1", "0.0027777778", "1.00")])},
    {"id": "feb29-non-leap", "case": "invalid", "covers": ["leap-year"], "oracle": "sozlesme",
     "input": GEC([GECERLI_SATIR, ["X1", "3600", "0.1", "2023-02-28", "2023-02-29"]])},
    {"id": "feb29-century", "case": "invalid", "covers": ["leap-year"], "oracle": "sozlesme",
     "input": GEC([["X1", "3600", "0.1", "1900-02-29", "1900-03-01"]])},
    {"id": "month-ends", "case": "boundary", "covers": ["month-length"], "oracle": "month-length",
     **R(AY, "ACT/360", 2, [("31", "0.0861111111", "31.00"), ("92", "0.2555555556", "92.00"),
                            ("31", "0.0861111111", "31.00"), ("28", "0.0777777778", "28.00")])},
    {"id": "april-31", "case": "invalid", "covers": ["month-length"], "oracle": "sozlesme",
     "input": GEC([["X1", "3600", "0.1", "2024-04-30", "2024-04-31"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     **R(OND0, "ACT/360", 0, [("91", "0.2527777778", "10743"), ("10", "0.0277777778", "5"),
                              ("60", "0.1666666667", "2"), ("60", "0.1666666667", "-2")])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "negative-zero"],
     "oracle": "decimals-range",
     **R(OND8, "ACT/360", 8, [("91", "0.2527777778", "10743.05555556"), ("1", "0.0027777778", "0.00194444"),
                              ("1", "0.0027777778", "0.00000000"), ("1", "0.0027777778", "0.00000000")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GEC([GECERLI_SATIR], ondalik=9)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GEC([GECERLI_SATIR], ondalik="2")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     **R([["F1", "1234.56789012", "0.12345678", *YIL]], "ACT/360", 8, [("360", "1.0000000000", "152.41577641")])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": GEC([["F1", "1234.567890123", "0.12345678", *YIL]], ondalik=8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     **R(TAM, "ACT/360", 0, [("360", "1.0000000000", DOKUZ_UC), ("360", "1.0000000000", N),
                             ("360", "1.0000000000", N), ("360", "1.0000000000", "-" + N)])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": GEC([["I1", UC, "4", *YIL]], ondalik=0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": GEC([["I1", N + ".5", "1", *YIL]], ondalik=0)},
    {"id": "no-rows-request", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": GEC([], "ACT/365F"), "expected": SONUC(C5 + YENI, [])},
    {"id": "no-rows-column", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C6, []), None, 2, "kural"), "expected": SONUC(C6 + YENI, [])},
    {"id": "no-rows-bad-convention", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": GEC([], "ACT/365")},
    {"id": "amount-zero", "case": "boundary", "covers": ["non-negative-amount"], "oracle": "non-negative-amount",
     **R(SIFIR, "ACT/360", 2, [("182", "0.5055555556", "0.00")] * 4)},
    {"id": "amount-negative", "case": "invalid", "covers": ["non-negative-amount"], "oracle": "sozlesme",
     "input": GEC([["Z1", "-0.00000001", "0.5", "2024-01-01", "2024-07-01"]])},
    # uçlar
    {"id": "thirty-e-31st", "case": "edge", "covers": ["thirty-e-31st"], "oracle": "thirty-e-31st",
     **R(OTUZ, "30E/360", 2, [("0", "0.0000000000", "0.00"), ("60", "0.1666666667", "16.67"),
                              ("30", "0.0833333333", "8.33"), ("30", "0.0833333333", "8.33"),
                              ("1", "0.0027777778", "0.28")])},
    {"id": "thirty-e-feb-end", "case": "edge", "covers": ["thirty-e-feb-end"], "oracle": "thirty-e-feb-end",
     **R(SUBAT, "30E/360", 2, [("29", "0.0805555556", "29.00"), ("31", "0.0861111111", "31.00"),
                               ("3", "0.0083333333", "3.00"), ("182", "0.5055555556", "182.00")])},
    {"id": "act365f-leap", "case": "edge", "covers": ["act365f-leap"], "oracle": "act365f-leap",
     **R(F365, "ACT/365F", 2, [("366", "1.0027397260", "36600.00"), ("365", "1.0000000000", "36500.00"),
                               ("2", "0.0054794521", "200.00")])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-rate", "negative-zero"],
     "oracle": "half-up-tie",
     **R(YARI, "30E/360", 2, [("360", "1.0000000000", f) for f in
                              ["0.13", "-0.13", "-2.13", "0.14", "-0.01", "0.12", "0.00"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": {"table": T(AD_SUT, AD_SAT), "id_column": " ", "amount_column": "a", "rate_column": "r",
               "start_column": "bas", "end_column": "bit", "convention": "ACT/360", "days_column": "gun",
               "year_fraction_column": "Gun", "accrual_column": "  ", "decimals": 2},
     "expected": SONUC(AD_SUT + ["gun", "Gun", "  "], EK(AD_SAT, [("91", "0.2527777778", "10743.06"),
                                                                 ("1", "0.0027777778", "1.00")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "negative-zero"],
     "oracle": "equal-decimal-forms",
     **R(BICIM, "ACT/360", 2, [("10", "0.0277777778", "1.00"), ("365", "1.0138888889", "0.00"),
                               ("31", "0.0861111111", "4.31")])},
    # önkoşullar ve şema
    {"id": "both-conventions", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C6, ORN2), "ACT/360", 2, "kural")},
    {"id": "no-convention", "case": "invalid", "oracle": "sozlesme", "input": B(T(C5, ORN1), None, 2)},
    {"id": "convention-cell-lowercase", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C6, ORN2[:3] + [["N4", "1", "-0.001", "2024-01-01", "2024-01-02", "act/360"]]), None, 2, "kural")},
    {"id": "duplicate-ids", "case": "invalid", "oracle": "sozlesme",
     "input": GEC([GECERLI_SATIR, ["T1", "750", "0.1", "2024-03-31", "2024-03-31"]])},
    {"id": "empty-id", "case": "invalid", "oracle": "sozlesme",
     "input": GEC([GECERLI_SATIR, ["", "750", "0.1", "2024-03-31", "2024-03-31"]])},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": GEC([GECERLI_SATIR], days_column="oran")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": GEC([GECERLI_SATIR], business_day="following")},
]
