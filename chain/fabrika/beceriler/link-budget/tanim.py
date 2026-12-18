from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "link-budget"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute free-space path loss, received power and optional margin per row from transmit power, antenna "
            "gains, frequency and distance with the Friis formula, exactly, as new columns of the shared table.")
GOVDE = (
    "Her satırda verici gücü, anten kazançları, frekans ve mesafeden serbest uzay yol kaybını (FSPL) ve alınan "
    "gücü, alıcı duyarlılığı verilmişse payı hesaplar ve istekte adı verilen yeni sütunlar olarak tablonun sonuna "
    "sırasıyla `fspl_column`, `received_column`, (verilmişse) `margin_column` ekler. Girdi sütunları ve "
    "hücreleri, satır sayısı ve sırası değişmez. Kaynak: Friis iletim denklemi (H. T. Friis, Proc. IRE, 1946) ve "
    "ITU-R P.525 serbest uzay zayıflaması (atıf bellekten, doğrulanmadı).\n\n"
    "Girdi: `table`, `tx_power_column`, `tx_gain_column`, `rx_gain_column`, `frequency_column`, "
    "`distance_column`, `fspl_column`, `received_column` zorunlu; `loss_column` isteğe bağlı; "
    "`sensitivity_column` ve `margin_column` ya ikisi birlikte ya hiçbiri; başka alan yoktur.\n\n"
    "- Birimler sabittir ve dönüştürülmez: Pt dBm, Gt ve Gr dBi, L dB, S dBm, f MHz, d km.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Pt, Gt, Gr, L, S en "
    "çok 2 kesir basamağıyla yazılır (yazımdaki basamak sayılır: `20.125` ve `20.100` geçersiz, `20.10` geçerli) "
    "ve −1000 ≤ değer ≤ 1000; L ≥ 0. f ve d en çok 4 kesir basamağıyla yazılır; 0 < f ≤ 1000000, "
    "0 < d ≤ 100000. Boş hücre geçersizdir. `loss_column` verilmezse L = 0.\n"
    "- K = 32.44 sabittir. r = d·f kesin kesir; FSPL = 20·log10(r) + K; Pr = Pt + Gt + Gr − FSPL − L; "
    "Pay = Pr − S.\n"
    "- Kesin yuvarlama: m, 2000·log10(r)'ye en yakın tam sayıdır ve tamsayı karşılaştırmasıyla bulunur "
    "(10^(2m−1) ≤ r^4000 < 10^(2m+1)); yuvarlanmış FSPL = (m + 3244)/100. Yuvarlanmış Pr = Pt + Gt + Gr − L − "
    "yuvarlanmış FSPL, yuvarlanmış pay = yuvarlanmış Pr − S. Kayan nokta ve yaklaşık logaritma yoktur.\n"
    "- Her çıktı tam 2 kesir basamağıyla yazılır; `-0.00` yazılmaz, `0.00` yazılır. FSPL negatif olabilir "
    "(uzak alan denetimi yoktur).\n\n"
    "Önkoşullar: istekteki her ad en az bir boşluk dışı karakter içerir (Python `str.isspace()`); adlar kırpılmaz, "
    "karşılaştırma birebir ve harf duyarlıdır. Girdi sütunları birbirinden farklıdır ve tabloda vardır. Çıkış "
    "sütunları birbirinden farklıdır ve tabloda yoktur. Her satır başlık genişliğindedir; adı geçmeyen sütunlar "
    "denetlenmez ve aynen kopyalanır. Satırlar bağımsızdır; yinelenen bağlantı kimliği birleştirilmez. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun adları eklenir.\n\n"
    "Kapsam dışı: atmosfer ve gaz soğurması, yağmur zayıflaması, Fresnel bölgesi ve engel kaybı, çok yollu "
    "sönümleme, polarizasyon kaybı, uzak alan koşulu denetimi. Çıktı şebeke planlama ya da mühendislik onayı "
    "değildir; yalnız formülün sonucudur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "tx_power_column", "tx_gain_column", "rx_gain_column", "frequency_column",
                 "distance_column", "fspl_column", "received_column"],
    "description": "Tablo, beş girdi sütunu, isteğe bağlı ek kayıp sütunu, birlikte isteğe bağlı duyarlılık ve pay "
                   "sütunları, FSPL ve alınan güç sütun adları.",
    "properties": {
        "table": TABLO, "tx_power_column": SUTUN_ADI, "tx_gain_column": SUTUN_ADI, "rx_gain_column": SUTUN_ADI,
        "frequency_column": SUTUN_ADI, "distance_column": SUTUN_ADI, "loss_column": SUTUN_ADI,
        "sensitivity_column": SUTUN_ADI, "fspl_column": SUTUN_ADI, "received_column": SUTUN_ADI,
        "margin_column": SUTUN_ADI,
    },
    "dependentRequired": {"sensitivity_column": ["margin_column"], "margin_column": ["sensitivity_column"]},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["basic", "with-loss", "with-margin"]
SINIRLAR = ["db-fraction-digits", "db-range", "distance-range", "fd-fraction-digits", "frequency-range",
            "loss-nonnegative", "margin-pairing", "no-rows"]
UCLAR = ["decimal-forms", "duplicate-links", "exact-log-rounding", "exact-names", "fspl-sign", "negative-zero",
         "power-of-ten", "result-extremes"]
KAPSAM = {
    "basic": "Ek kayıp ve duyarlılık yok (sözleşme Örnek 1): FSPL ve alınan güç.",
    "with-loss": "Ek kayıp sütunu: Pr'den L düşülür; duyarlılıklı (Örnek 2) ve duyarlılıksız.",
    "with-margin": "Duyarlılık ve pay sütunu: pay = Pr − S; ek kayıplı (Örnek 2) ve ek kayıpsız.",
    "db-fraction-digits": "dB hücresinde 2 kesir basamağı (`20.10`, `10.00`, `-3.25`) geçerli; `20.125` ve `3.100` "
                          "INVALID_INPUT.",
    "db-range": "Pt, Gt, Gr, S için −1000 ve 1000, L için 1000 geçerli; Pt `1000.01`, S `-1000.01`, L `1000.01` "
                "INVALID_INPUT.",
    "loss-nonnegative": "L `0`, `-0` geçerli (sıfır); L `-0.01` INVALID_INPUT.",
    "frequency-range": "f `0.0001` ve `1000000` geçerli; `0` ve `1000000.0001` INVALID_INPUT.",
    "distance-range": "d `0.0001` ve `100000` geçerli; `-0` (sıfır) ve `100000.0001` INVALID_INPUT.",
    "fd-fraction-digits": "f ve d 4 kesir basamağıyla (`2400.1234`, `1.0000`) geçerli; d `1.00001` INVALID_INPUT.",
    "margin-pairing": "`sensitivity_column` ile `margin_column` ya ikisi birlikte ya hiçbiri; yalnız biri "
                      "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları (iki ya da üç), `rows` boş; tabloda olmayan girdi sütunu "
               "satırsızken de INVALID_INPUT.",
    "result-extremes": "Aralık uçlarında FSPL 252.44 ve −127.56, Pr −4252.44 ve 3127.56, pay −5252.44 ve 4127.56.",
    "fspl-sign": "d·f ≈ 0.0239 çevresinde FSPL işaret değiştirir: −0.01, `0.00`, 0.02; d·f < 0.024 negatif FSPL.",
    "negative-zero": "FSPL, Pr ya da pay sıfırsa `0.00` yazılır; `-0` girdiler sıfırdır.",
    "power-of-ten": "d·f 10'un kuvveti (1, 10, 0.1, 10^5, 10^-4): 2000·log10(r) tam, FSPL = 20k + 32.44.",
    "exact-log-rounding": "2000·log10(r) yarıya 10^-5'ten yakın (…68.4999988, …19.5000050, …96.4999968): tamsayı "
                          "karşılaştırmasıyla doğru tarafa yuvarlanır.",
    "decimal-forms": "`020`, `10.0`, `03`, `20.00`, `0900.0000`, `02.0`, `2.0000`, `-0` sayısal değeriyle; hücreler "
                     "olduğu gibi kalır.",
    "exact-names": "Boşluk içeren ve harf duyarlı adlar kırpılmadan eşlenir (`FSPL` ile `fspl`, `Pr ` ile `Pr` "
                   "farklı); yalnız boşluk karakterlerinden oluşan ad INVALID_INPUT.",
    "duplicate-links": "Aynı bağlantı kimlikli satırlar birleştirilmez; adı geçmeyen sütundaki boş, `abc`, `1e3` "
                       "denetlenmez ve aynen taşınır.",
}
ORNEK_GECERLI = "example-1-basic"
ORNEK_GECERSIZ = "db-three-fraction-digits"
OGRETI = ("Serbest uzay yol kaybı FSPL = 20·log10(d·f) + 32.44 (d km, f MHz); alınan güç Pr = Pt + Gt + Gr − FSPL − "
          "L, pay = Pr − S. Logaritma yaklaşık hesaplanmaz: 2000·log10(r)'ye en yakın tam sayı m, r^4000 ile 10'un "
          "kuvvetleri tamsayı olarak karşılaştırılarak bulunur ve FSPL = (m + 3244)/100 yazılır. Girdiler 2 kesir "
          "basamaklı olduğundan Pr ve pay yuvarlanmış FSPL'den kesin çıkar.")
KAYNAK = ("Friis iletim denklemi (H. T. Friis, \"A Note on a Simple Transmission Formula\", Proc. IRE, 1946) ve "
          "ITU-R P.525 serbest uzay zayıflaması; atıf sözleşmedeki gibi bellekten, doğrulanmadı. K = 32.44 "
          "sözleşmede sabitlenmiştir. Beklenen sonuçlar beceri koşusundan önce, beceri kodunu görmeden elle "
          "hesaplandı; yalnız aritmetik denetimi için her r için p^4000 ile 10^k·q^4000 tamsayı karşılaştırması, "
          "80 basamaklı `decimal` log10 ile çapraz denetim ve `fractions.Fraction` ile Pr ve pay ayrıca hesaplandı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: r = d·f kesin kesir. e = ⌊log10(r^4000)⌋ (10^e ≤ r^4000 < 10^(e+1)), m = ⌈e/2⌉, FSPL =
(m + 3244)/100. Pr = Pt + Gt + Gr − L − FSPL, pay = Pr − S (hepsi 2 kesir basamaklı kesin toplam). Aritmetik
denetimi: her r = p/q için p^4000 ile 10^(2m±1)·q^4000 tamsayı olarak karşılaştırıldı ve 80 basamaklı Decimal
log10 ile çapraz denetlendi (|2000·log10 r − m| < 0.5). Aşağıda x = 2000·log10(r) yaklaşık değeri bilgi amaçlıdır.

Notlar ve varsayımlar:
- Sözleşmedeki "m tektir" cümlesi genel olarak doğru değil (r = 2 için x = 602.06, m = 602 çift; Örnek 1'de
  m = 6000 çift). Sonucu etkilemez; m = ⌈e/2⌉ formülü kullanıldı, m'nin tekliği sınanmadı.
- Sözleşme girdi sütunlarının farklılığını "beş ya da yedi ad" için yazıyor; altı adlı durumlarda (yalnız ek
  kayıp ya da yalnız duyarlılık) farklılık ihlali vektörle sınanmadı, yalnız geçerli altı adlı vektörler var.
- İstek adlarının boşluk kuralı tablo sütun adlarına uygulanıyor mu, sözleşme söylemiyor; yalnız boşluk olan
  tablo sütun adı kullanılmadı.
- Yinelenen JSON anahtarı (INVALID_JSON) vectors.json nesnesiyle yazılamaz; vektör yok.
- Tam sayı alanı olmadığından JSON 2.0 → 2 sorunu bu beceride doğmuyor.

## basic
Sözleşme Örnek 1. AB-12: r = 1000, r^4000 = 10^12000, e = 12000, m = 6000 → FSPL 92.44; Pr = 33 − 92.44 = -59.44.
BZ-14: r = 1800, e = 13021 (1800^4000 13022 basamaklı), m = 6511 → 97.55; Pr = 33 − 97.55 = -64.55.

## with-loss
Örnek 2: AB-12 L 0 → -59.44, pay 25.56; BZ-14 L 3 → -67.55, pay 17.45.
loss-only vektörü (duyarlılık yok):
- L1 27/16/16, f 5800, d 12.5, L 2.5: r = 72500, x = 9720.676 → m = 9721 → 129.65; Pr = 59 − 2.5 − 129.65 = -73.15.
- L2 30/24.5/24.5, f 18000, d 3.2, L 4: r = 57600, x = 9520.845 → m = 9521 → 127.65; Pr = 79 − 4 − 127.65 = -52.65.
- L3 20/2.15/2.15, f 433.92, d 0.75, L 1.25: r = 325.44, x = 5024.942 → m = 5025 → 82.69; Pr = 24.30 − 1.25 −
  82.69 = -59.64.

## with-margin
Örnek 2 (yukarıda). margin-only vektörü (ek kayıp yok):
- W1 20/2/2, f 2412, d 0.1, S -82: r = 241.2, x = 4764.755 → m = 4765 → 80.09; Pr = 24 − 80.09 = -56.09; pay 25.91.
- W2 14/5/-1.5, f 868, d 2.4, S -120: r = 2083.2, x = 6637.462 → m = 6637 → 98.81; Pr = 17.5 − 98.81 = -81.31;
  pay 38.69.
- W3 43/17/17, f 1800, d 5, S -95: r = 9000, x = 7908.485 → m = 7908 → 111.52; Pr = 77 − 111.52 = -34.52; pay 60.48.

## db-fraction-digits
db-two-fraction-digits: A 20.10/-3.25/2.5, f 2400, d 1: r = 2400, x = 6760.422 → m = 6760 → 100.04; Pr = 19.35 −
100.04 = -80.69. B -0.01/0.99/10.00, f 100, d 10: r = 1000 → 92.44; Pr = 10.98 − 92.44 = -81.46.
Pt `20.125` (Örnek 3) ve Gr `3.100` (yazımda 3 kesir basamağı) → INVALID_INPUT.

## db-range, loss-nonnegative, frequency-range, distance-range, result-extremes
range-extremes (ek kayıp ve duyarlılık sütunlu):
- E1 Pt = Gt = Gr = -1000, f 1000000, d 100000, L 1000, S 1000: r = 10^11, e = 44000, m = 22000 → 252.44;
  Pr = -3000 − 1000 − 252.44 = -4252.44; pay = -4252.44 − 1000 = -5252.44.
- E2 Pt = Gt = Gr = 1000, f 0.0001, d 0.0001, L 0, S -1000: r = 10^-8, m = -16000 → -127.56; Pr = 3000 + 127.56 =
  3127.56; pay = 4127.56.
- E3 1000.00/-1000.00/0.00, f 1000000.0000, d 100000.0000, L `-0`, S -1000.00: 252.44; Pr = 0 − 0 − 252.44 =
  -252.44; pay = 747.56.
Pt `1000.01`, S `-1000.01`, L `1000.01`, L `-0.01`, f `0`, f `1000000.0001`, d `-0`, d `100000.0001` →
INVALID_INPUT.

## fd-fraction-digits
fd-four-fraction-digits, 20/10/3: f 2400.1234, d 0.0001: r = 0.24001234, x = -1239.533 → m = -1240 → 20.04;
Pr = 33 − 20.04 = 12.96. f 1000.0000, d 1.0000: r = 1000 → 92.44, -59.44. f 5800.0001, d 12.3456: r =
71604.48123456, x = 9709.880 → m = 9710 → 129.54; Pr = -96.54. d `1.00001` → INVALID_INPUT.

## margin-pairing
Yalnız `sensitivity_column` ya da yalnız `margin_column` → INVALID_INPUT.

## no-rows
Örnek 1 sütunları, rows [] → sütunlara fspl_db, rx_dbm eklenir. Örnek 2 sütunları, rows [] → fspl_db, rx_dbm,
margin_db eklenir. Satırsız, tabloda olmayan `tx_power_column` → INVALID_INPUT.

## fspl-sign
Pt = Gt = Gr = 0, d 0.1 (son satır d 1):
- f 0.2388: r = 0.02388, x = -3243.931 → m = -3244 → FSPL 0.00 (`-0.00` değil); Pr 0.00.
- f 0.2386: r = 0.02386, x = -3244.659 → m = -3245 → -0.01; Pr 0.01.
- f 0.2392: r = 0.02392, x = -3242.478 → m = -3242 → 0.02; Pr -0.02.
- f 0.24: r = 0.024, x = -3239.578 → m = -3240 → 0.04; Pr -0.04.
- f 0.1: r = 0.01, m = -4000 → -7.56; Pr 7.56.
- f 0.0001, d 1: r = 10^-4, m = -8000 → -47.56; Pr 47.56.

## negative-zero
zero-results (duyarlılıklı, ek kayıpsız), f 1, d 1 → r = 1, m = 0, FSPL 32.44:
- 32.44/-0/0, S 0: Pr = 32.44 − 32.44 = 0.00; pay 0.00.
- -0/30/2.44, S -0: Pr 0.00; pay 0.00.
- -10/0/32.44, S -10: Pr = 22.44 − 32.44 = -10.00; pay 0.00.
Ayrıca fspl-sign'da FSPL 0.00 ve Pr 0.00.

## power-of-ten
20/10/3 (toplam 33): r = 1 → 32.44, Pr 0.56; r = 10 → 52.44, -19.44; r = 0.1 → 12.44, 20.56; r = 10^5 (f 1000,
d 100) → m = 10000 → 132.44, -99.44; r = 10^-4 (f 0.01, d 0.01) → -47.56, 80.56.

## exact-log-rounding
20/10/3:
- f 10000, d 30.4965: r = 304965, 4000·log10 r = 21936.99999766… → e = 21936, m = 10968 (x = 10968.4999988,
  yarının 1.2·10^-6 altı) → 142.12; Pr -109.12.
- f 1000, d 911.486: r = 911486, 4000·log10 r = 23839.0000099… → e = 23839, m = 11920 (x = 11919.5000050,
  yarının 5·10^-6 üstü) → 151.64; Pr -118.64.
- f 6284.2, d 10: r = 62842, 4000·log10 r = 19192.9999935… → e = 19192, m = 9596 (x = 9596.4999968) → 128.40;
  Pr -95.40.
Her biri tamsayı karşılaştırmasıyla denetlendi: 10^(2m−1) ≤ r^4000 < 10^(2m+1).

## decimal-forms
Örnek 1 BZ-14 (r = 1800, FSPL 97.55) eşdeğer yazımlarla: (020, 10.0, 03, 900, 2) ve (20.00, 010, 3.00, 0900.0000,
02.0) → Pr -64.55. (20, 10, -0, 900.0, 2.0000) → Gr 0, Pr = 30 − 97.55 = -67.55. Hücreler olduğu gibi kalır.

## exact-names
Sütunlar link, ` pt`, `Gt dBi`, gr, f, d, fspl, Pr; istek: güç ` pt`, verici kazancı `Gt dBi`, çıkış `FSPL` ve
`Pr ` (sondaki boşlukla). `fspl` ve `Pr` tabloda var ama çıkış adlarından farklı (harf duyarlı, kırpılmaz) →
geçerli; adı geçmeyen `fspl`, `Pr` hücreleri aynen taşınır. N1 20/10/3, f 1000, d 1 → 92.44, -59.44. N2 0/0/0, f 1,
d 1 → 32.44, -32.44. Yalnız sekme ve bölünmez boşluktan (U+00A0) oluşan `received_column` → INVALID_INPUT.

## duplicate-links
Üç satır AB-12: (1000, 1) → 92.44, -59.44; (900, 2) → 97.55, -64.55; (1000, 1) → 92.44, -59.44. `not` sütunundaki
boş, `abc`, `1e3` denetlenmez.
"""

C5 = ["link", "pt_dbm", "gt_dbi", "gr_dbi", "f_mhz", "d_km"]
CL = C5 + ["loss_db"]
CS = C5 + ["sens_dbm"]
CLS = C5 + ["loss_db", "sens_dbm"]
O2 = ["fspl_db", "rx_dbm"]
O3 = O2 + ["margin_db"]
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def B(tablo, kayip=False, duyarlilik=False, **degis):
    girdi = {"table": tablo, "tx_power_column": "pt_dbm", "tx_gain_column": "gt_dbi", "rx_gain_column": "gr_dbi",
             "frequency_column": "f_mhz", "distance_column": "d_km", "fspl_column": "fspl_db",
             "received_column": "rx_dbm"}
    if kayip:
        girdi["loss_column"] = "loss_db"
    if duyarlilik:
        girdi["sensitivity_column"] = "sens_dbm"
        girdi["margin_column"] = "margin_db"
    for anahtar, deger in degis.items():
        if deger is None:
            girdi.pop(anahtar, None)
        else:
            girdi[anahtar] = deger
    return girdi


EX1 = [["AB-12", "20", "10", "3", "1000", "1"], ["BZ-14", "20", "10", "3", "900", "2"]]
EX2 = [["AB-12", "20", "10", "3", "1000", "1", "0", "-85"], ["BZ-14", "20", "10", "3", "900", "2", "3", "-85"]]
KAYIP = [["L1", "27", "16", "16", "5800", "12.5", "2.5"], ["L2", "30", "24.5", "24.5", "18000", "3.2", "4"],
         ["L3", "20", "2.15", "2.15", "433.92", "0.75", "1.25"]]
PAY = [["W1", "20", "2", "2", "2412", "0.1", "-82"], ["W2", "14", "5", "-1.5", "868", "2.4", "-120"],
       ["W3", "43", "17", "17", "1800", "5", "-95"]]
DB2 = [["A", "20.10", "-3.25", "2.5", "2400", "1"], ["B", "-0.01", "0.99", "10.00", "100", "10"]]
UC = [["E1", "-1000", "-1000", "-1000", "1000000", "100000", "1000", "1000"],
      ["E2", "1000", "1000", "1000", "0.0001", "0.0001", "0", "-1000"],
      ["E3", "1000.00", "-1000.00", "0.00", "1000000.0000", "100000.0000", "-0", "-1000.00"]]
FD4 = [["F1", "20", "10", "3", "2400.1234", "0.0001"], ["F2", "20", "10", "3", "1000.0000", "1.0000"],
       ["F3", "20", "10", "3", "5800.0001", "12.3456"]]
ISARET = [["S1", "0", "0", "0", "0.2388", "0.1"], ["S2", "0", "0", "0", "0.2386", "0.1"],
          ["S3", "0", "0", "0", "0.2392", "0.1"], ["S4", "0", "0", "0", "0.24", "0.1"],
          ["S5", "0", "0", "0", "0.1", "0.1"], ["S6", "0", "0", "0", "0.0001", "1"]]
SIFIR = [["Z1", "32.44", "-0", "0", "1", "1", "0"], ["Z2", "-0", "30", "2.44", "1", "1", "-0"],
         ["Z3", "-10", "0", "32.44", "1", "1", "-10"]]
ONUN = [["P0", "20", "10", "3", "1", "1"], ["P1", "20", "10", "3", "1", "10"], ["P2", "20", "10", "3", "1", "0.1"],
        ["P3", "20", "10", "3", "1000", "100"], ["P4", "20", "10", "3", "0.01", "0.01"]]
YARI = [["H1", "20", "10", "3", "10000", "30.4965"], ["H2", "20", "10", "3", "1000", "911.486"],
        ["H3", "20", "10", "3", "6284.2", "10"]]
BICIM = [["BZ-14a", "020", "10.0", "03", "900", "2"], ["BZ-14b", "20.00", "010", "3.00", "0900.0000", "02.0"],
         ["BZ-14c", "20", "10", "-0", "900.0", "2.0000"]]
AD_SUT = ["link", " pt", "Gt dBi", "gr", "f", "d", "fspl", "Pr"]
AD_SAT = [["N1", "20", "10", "3", "1000", "1", "x", ""], ["N2", "0", "0", "0", "1", "1", "", "y"]]
AD_ISTEK = {"tx_power_column": " pt", "tx_gain_column": "Gt dBi", "rx_gain_column": "gr", "frequency_column": "f",
            "distance_column": "d", "fspl_column": "FSPL", "received_column": "Pr "}
YIN = [["AB-12", "20", "10", "3", "1000", "1", ""], ["AB-12", "20", "10", "3", "900", "2", "abc"],
       ["AB-12", "20", "10", "3", "1000", "1", "1e3"]]


def DEGIS(satirlar, satir, sutun, deger):
    kopya = [list(s) for s in satirlar]
    kopya[satir][sutun] = deger
    return kopya


VEKTORLER = [
    # bölümler
    {"id": "example-1-basic", "case": "typical", "covers": ["basic"], "oracle": "basic",
     "input": B(T(C5, EX1)), "expected": SONUC(C5 + O2, EK(EX1, [("92.44", "-59.44"), ("97.55", "-64.55")]))},
    {"id": "example-2-loss-margin", "case": "typical", "covers": ["with-loss", "with-margin"], "oracle": "with-loss",
     "input": B(T(CLS, EX2), kayip=True, duyarlilik=True),
     "expected": SONUC(CLS + O3, EK(EX2, [("92.44", "-59.44", "25.56"), ("97.55", "-67.55", "17.45")]))},
    {"id": "loss-only", "case": "typical", "covers": ["with-loss"], "oracle": "with-loss",
     "input": B(T(CL, KAYIP), kayip=True),
     "expected": SONUC(CL + O2, EK(KAYIP, [("129.65", "-73.15"), ("127.65", "-52.65"), ("82.69", "-59.64")]))},
    {"id": "margin-only", "case": "typical", "covers": ["with-margin"], "oracle": "with-margin",
     "input": B(T(CS, PAY), duyarlilik=True),
     "expected": SONUC(CS + O3, EK(PAY, [("80.09", "-56.09", "25.91"), ("98.81", "-81.31", "38.69"),
                                          ("111.52", "-34.52", "60.48")]))},
    # sınırlar
    {"id": "db-two-fraction-digits", "case": "boundary", "covers": ["db-fraction-digits"],
     "oracle": "db-fraction-digits", "input": B(T(C5, DB2)),
     "expected": SONUC(C5 + O2, EK(DB2, [("100.04", "-80.69"), ("92.44", "-81.46")]))},
    {"id": "db-three-fraction-digits", "case": "invalid", "covers": ["db-fraction-digits"], "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 0, 1, "20.125")))},
    {"id": "db-trailing-zero-third-digit", "case": "invalid", "covers": ["db-fraction-digits"], "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 1, 3, "3.100")))},
    {"id": "range-extremes", "case": "boundary",
     "covers": ["db-range", "distance-range", "frequency-range", "loss-nonnegative", "result-extremes"],
     "oracle": "db-range", "input": B(T(CLS, UC), kayip=True, duyarlilik=True),
     "expected": SONUC(CLS + O3, EK(UC, [("252.44", "-4252.44", "-5252.44"), ("-127.56", "3127.56", "4127.56"),
                                          ("252.44", "-252.44", "747.56")]))},
    {"id": "tx-power-over-max", "case": "invalid", "covers": ["db-range"], "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 1, 1, "1000.01")))},
    {"id": "sensitivity-under-min", "case": "invalid", "covers": ["db-range"], "oracle": "sozlesme",
     "input": B(T(CLS, DEGIS(EX2, 1, 7, "-1000.01")), kayip=True, duyarlilik=True)},
    {"id": "loss-over-max", "case": "invalid", "covers": ["db-range"], "oracle": "sozlesme",
     "input": B(T(CL, DEGIS(KAYIP, 2, 6, "1000.01")), kayip=True)},
    {"id": "loss-negative", "case": "invalid", "covers": ["loss-nonnegative"], "oracle": "sozlesme",
     "input": B(T(CL, DEGIS(KAYIP, 0, 6, "-0.01")), kayip=True)},
    {"id": "frequency-zero", "case": "invalid", "covers": ["frequency-range"], "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 1, 4, "0")))},
    {"id": "frequency-over-max", "case": "invalid", "covers": ["frequency-range"], "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 0, 4, "1000000.0001")))},
    {"id": "distance-negative-zero", "case": "invalid", "covers": ["distance-range"], "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 1, 5, "-0")))},
    {"id": "distance-over-max", "case": "invalid", "covers": ["distance-range"], "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 0, 5, "100000.0001")))},
    {"id": "fd-four-fraction-digits", "case": "boundary", "covers": ["fd-fraction-digits"],
     "oracle": "fd-fraction-digits", "input": B(T(C5, FD4)),
     "expected": SONUC(C5 + O2, EK(FD4, [("20.04", "12.96"), ("92.44", "-59.44"), ("129.54", "-96.54")]))},
    {"id": "distance-five-fraction-digits", "case": "invalid", "covers": ["fd-fraction-digits"],
     "oracle": "sozlesme", "input": B(T(C5, DEGIS(EX1, 0, 5, "1.00001")))},
    {"id": "sensitivity-without-margin", "case": "invalid", "covers": ["margin-pairing"], "oracle": "sozlesme",
     "input": B(T(CLS, EX2), kayip=True, duyarlilik=True, margin_column=None)},
    {"id": "margin-without-sensitivity", "case": "invalid", "covers": ["margin-pairing"], "oracle": "sozlesme",
     "input": B(T(C5, EX1), margin_column="margin_db")},
    {"id": "no-rows-basic", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C5, [])), "expected": SONUC(C5 + O2, [])},
    {"id": "no-rows-loss-margin", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(CLS, []), kayip=True, duyarlilik=True), "expected": SONUC(CLS + O3, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(C5, []), tx_power_column="pt_w")},
    # uçlar
    {"id": "fspl-sign", "case": "edge", "covers": ["fspl-sign", "negative-zero"], "oracle": "fspl-sign",
     "input": B(T(C5, ISARET)),
     "expected": SONUC(C5 + O2, EK(ISARET, [("0.00", "0.00"), ("-0.01", "0.01"), ("0.02", "-0.02"),
                                           ("0.04", "-0.04"), ("-7.56", "7.56"), ("-47.56", "47.56")]))},
    {"id": "zero-results", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(CS, SIFIR), duyarlilik=True),
     "expected": SONUC(CS + O3, EK(SIFIR, [("32.44", "0.00", "0.00"), ("32.44", "0.00", "0.00"),
                                          ("32.44", "-10.00", "0.00")]))},
    {"id": "power-of-ten", "case": "edge", "covers": ["power-of-ten"], "oracle": "power-of-ten",
     "input": B(T(C5, ONUN)),
     "expected": SONUC(C5 + O2, EK(ONUN, [("32.44", "0.56"), ("52.44", "-19.44"), ("12.44", "20.56"),
                                         ("132.44", "-99.44"), ("-47.56", "80.56")]))},
    {"id": "near-half-log", "case": "edge", "covers": ["exact-log-rounding"], "oracle": "exact-log-rounding",
     "input": B(T(C5, YARI)),
     "expected": SONUC(C5 + O2, EK(YARI, [("142.12", "-109.12"), ("151.64", "-118.64"), ("128.40", "-95.40")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(C5, BICIM)),
     "expected": SONUC(C5 + O2, EK(BICIM, [("97.55", "-64.55"), ("97.55", "-64.55"), ("97.55", "-67.55")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(AD_SUT, AD_SAT), **AD_ISTEK),
     "expected": SONUC(AD_SUT + ["FSPL", "Pr "], EK(AD_SAT, [("92.44", "-59.44"), ("32.44", "-32.44")]))},
    {"id": "duplicate-links", "case": "edge", "covers": ["duplicate-links"], "oracle": "duplicate-links",
     "input": B(T(C5 + ["not"], YIN)),
     "expected": SONUC(C5 + ["not"] + O2, EK(YIN, [("92.44", "-59.44"), ("97.55", "-64.55"), ("92.44", "-59.44")]))},
    # önkoşullar ve şema
    {"id": "whitespace-only-name", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(C5, EX1), received_column="\t\u00a0")},
    {"id": "duplicate-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, EX1), rx_gain_column="gt_dbi")},
    {"id": "duplicate-output-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, EX1), received_column="fspl_db")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(CS + ["not"], [r + ["a"] for r in PAY]), duyarlilik=True, margin_column="not")},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 1, 1, "")))},
    {"id": "empty-loss-cell", "case": "invalid", "covers": ["with-loss"], "oracle": "sozlesme",
     "input": B(T(CL, DEGIS(KAYIP, 1, 6, "")), kayip=True)},
    {"id": "distance-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, DEGIS(EX1, 0, 5, "1e3")))},
    {"id": "missing-distance-field", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, EX1), distance_column=None)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(C5, EX1)), "fspl_constant": "32.45"}},
]
