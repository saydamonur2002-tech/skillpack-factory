from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "late-interest-simple"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute simple late-payment interest per row as principal x annual rate x days / day basis, exactly, "
            "rounded half-up, and append interest and total columns. Use it for overdue dues and invoice tables.")
GOVDE = (
    "Her satırda anapara ve gecikme gün sayısından, istekte verilen yıllık oran ve gün tabanıyla basit gecikme "
    "faizini (faiz = anapara × oran × gün / gün tabanı) hesaplar ve `interest` ile `total` sütunlarını bu sırayla "
    "tablonun sonuna ekler. Bir satır bir gecikmiş borç kalemidir; tek oranla, tek dönem için basit faiz "
    "uygulanır (bileşik faiz, dönemlere bölme, oran değişimi, kısmi ödeme mahsubu, asgari/azami sınır, vergi ve "
    "masraf yoktur). Gün sayısı hazır verilir; tarihten gün hesabı yapılmaz. Hiçbir kanuni ya da temerrüt faizi "
    "oranı gömülü değildir; oran ve gün tabanı girdidir.\n\n"
    "Girdi: `table`, `principal_column`, `days_column`, `annual_rate` (ondalık metin), `day_basis` (JSON tam sayısı) "
    "ve `decimals` (0–8 JSON tam sayısı); altı alan zorunlu, başka alan yok; `principal_column` ile `days_column` "
    "birbirinden farklıdır.\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerlidir). Boş hücre, boşluk, `+`, `.5`, `5.`, virgül, binlik ayraç, `%` ve üslü gösterim geçersizdir.\n"
    "- `annual_rate` (r) oran olarak verilir, yüzde değil (%24 → `0.24`); r ≥ 0, üst sınır yok. `day_basis` (B) "
    "≥ 1; 360, 365 dışındaki değerler de geçerlidir. `annual_rate`, `day_basis` ve `decimals` satır olmasa da "
    "doğrulanır.\n"
    "- Anapara (P) ≥ 0 ve değerce en çok `decimals` kesir basamağı taşır (d = 2 iken `2250.5` geçerli, `10.005` "
    "geçersiz; d = 0 iken `1500.00` geçerli). Gün (n) değerce tam sayıdır ve ≥ 0 (`030`, `30.0`, `-0` geçerli; "
    "`30.5` ve `-1` geçersiz); üst sınır yok.\n"
    "- Hesap kesindir: I = P × r × n / B; yazılan faiz I'nın `decimals` basamağa `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanmışıdır; toplam = P + yazılan faiz, yeniden yuvarlama yok. Yazılan faizin ya da toplamın tam "
    "kısmı 32 basamağı aşarsa (≥ 10^32, yuvarlamayla ulaşma dahil) bütün girdi geçersizdir.\n"
    "- `interest` ve `total` her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); tam "
    "kısımda baştaki sıfır ve negatif sıfır yazılmaz.\n"
    "- Girdi sütunları, satırları ve hücreleri aynen kalır; adı geçmeyen sütunlar denetlenmez; aynı değerli "
    "satırlar ayrı işlenir. Sütun adları birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma yok). Tabloda "
    "`interest` ya da `total` adlı sütun varsa girdi geçersizdir. Satırsız tablo: alanlar ve adlar doğrulanır, yalnız "
    "iki ad eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen iki sütun tabloda vardır. Kurala uymayan tek bir hücre "
    "ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "principal_column", "days_column", "annual_rate", "day_basis", "decimals"],
    "description": "Borç tablosu, anapara ve gün sütunlarının adları, yıllık oran (oran olarak), gün tabanı ve kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "principal_column": SUTUN_ADI, "days_column": SUTUN_ADI,
        "annual_rate": {"type": "string", "pattern": ONDALIK},
        "day_basis": {"type": "integer", "minimum": 1},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["basis-360", "basis-365"]
SINIRLAR = ["day-basis-min", "days-zero", "decimals-range", "integer-digits-max", "no-rows",
            "principal-fraction-digits", "principal-zero", "rate-zero"]
UCLAR = ["any-day-basis", "column-name-exact", "decimal-forms", "half-up-tie", "no-upper-bound", "not-a-tie",
         "untouched-columns"]
KAPSAM = {
    "basis-360": "Gün tabanı 360, yıllık 0.60 (aylık 0.05'in yıllığı): 30 gün tam %5 eder; gün 0 ve `7.0`.",
    "basis-365": "Gün tabanı 365, yıllık 0.24: 1 gün, 73 gün ve tam yıl.",
    "day-basis-min": "`day_basis` 1 geçerli; 0 (satırsız tabloda da) ve `\"365\"` metni INVALID_INPUT.",
    "days-zero": "Gün `0`, `-0`, `0.0`, `-0.0` faizi sıfırlar; `-1` ve `30.5` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve satırsız tabloda `\"2\"` INVALID_INPUT.",
    "integer-digits-max": "Toplamın tam kısmı tam 32 basamak (32 dokuz) geçerli; toplam 10^32'ye ulaşırsa, "
                          "faizin yuvarlanmasıyla ulaşma dahil, INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `interest` ve `total` adları eklenir; negatif oran, sıfır gün tabanı, "
               "metin `decimals` ve var olan `interest` sütunu satırsızken de INVALID_INPUT.",
    "principal-fraction-digits": "Anapara değerce en çok `decimals` kesir basamağı: d = 2'de `2250.5`, `10.010`, "
                                 "d = 0'da `1500.00`, d = 8'de `1.12345678` geçerli; d = 2'de `10.005`, d = 0'da "
                                 "`1500.5` INVALID_INPUT.",
    "principal-zero": "Anapara `0`, `-0`, `0.00` geçerli (faiz sıfır); `-0.01` INVALID_INPUT.",
    "rate-zero": "Oran `0` bütün faizleri sıfırlar; en küçük pozitif `0.00000001` uygulanır; `-0.00000001` "
                 "(satırsız tabloda da) INVALID_INPUT.",
    "any-day-basis": "360 ve 365 dışındaki büyük gün tabanı (8·10^15) uygulanır.",
    "column-name-exact": "Yalnız boşluktan oluşan ad (`\" \"`) birebir eşlenir; `Interest`, `Total` aynen taşınır; "
                         "`Gun` ≠ `gun`, `\"Gun \"` eşleşmez; tabloda `total` varsa INVALID_INPUT.",
    "decimal-forms": "`01500`, `-0`, `0000.50` anapara; `030`, `30.0`, `-0.0` gün; `00.600` oran sayısal değerle "
                     "kullanılır; hücreler aynen kalır; toplamda baştaki sıfır ve `-0` yazılmaz.",
    "half-up-tie": "Faiz tam yarıda sıfırdan uzağa: 0.125 → 0.13, 0.375 → 0.38, 0.025 → 0.03 (d = 0'da 4.5 → 5, "
                   "d = 4'te 0.00005 → 0.0001, B = 1'de 0.005 → 0.01).",
    "no-upper-bound": "Oranın ve günün üst sınırı yok: oran 3, gün 3·10^15 uygulanır.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan faizler en yakına: 0.12499999 → 0.12, 0.024999998 → 0.02, "
                 "0.24999998 → 0.25, 0.12465753… → 0.12.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `%5`, `1,5`, tarih hücreleri denetlenmez; aynı "
                         "değerli satırlar ayrı ayrı işlenir.",
}
ORNEK_GECERLI = "basis-360"
ORNEK_GECERSIZ = "days-negative"
OGRETI = ("Basit faiz yalnız anaparaya işler: I = P × r × n / B. Faiz kesin hesaplanır ve yalnız sonda bir kez "
          "`half_up` ile yuvarlanır; toplam, anapara ile yazılan faizin kesin toplamıdır, böylece her satırda "
          "toplam − anapara = yazılan faiz. Oran yüzde değil orandır; oran ve gün tabanı her çağrıda girdidir.")
KAYNAK = ("Basit faizin genel tanımı I = P × r × t (faiz yalnız anaparaya işler), t = gün / gün tabanı; gün tabanı "
          "uzlaşımları (gerçek/365, gerçek/360) genel finans bilgisidir. Resmî dayanak olarak yalnız tanım: 3095 "
          "sayılı Kanuni Faiz ve Temerrüt Faizine İlişkin Kanun md. 1–2 (resmî mevzuat metni; FSEK md. 31). Hiçbir "
          "resmî oran kullanılmadı; vektörlerdeki oranlar yalnız örnek değerleridir. Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı ve yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: kesin faiz I = P × r × n / B; sonra `decimals` basamağında kalan kısım yarıyla karşılaştırılır,
tam yarıda sıfırdan uzağa (`half_up`). Toplam = P + yazılan faiz (kesin). İki sütun da tam `decimals` kesir
basamağıyla. Aksi yazılmadıkça sütunlar p (anapara) ve n (gün), `decimals` 2.

Notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- `decimals` için JSON `2.0` ve `day_basis` için `365.0` sözleşmeye göre geçersizdir, ama vectors.json JCS ile
  yazıldığından `2.0` `2`, `365.0` `365` olur ve girdi geçerli hâle gelir; bu yüzden vektör yazılmadı, yalnız
  burada not edildi. Metin `"2"` ve `"365"` vektörle sınandı.
- `day_basis` üst sınırı yalnız JSON tam sayı sınırıdır (standart §5.2, |değer| ≤ 2^53 − 1); bu sınırın aşılması
  JSON katmanına aittir ve vektörle sınanmadı. 8·10^15 (sınırın altında) geçerli olarak sınandı.
- Oran `-0`: desen kuralı gereği sıfırdır ve r ≥ 0'ı sağlar; ayrı vektör yazılmadı.
- JSON'da yinelenen anahtar (`INVALID_JSON`) vektör nesnesiyle ifade edilemediğinden sınanmadı.
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.

## basis-360
Sözleşmedeki Örnek 1 (sütunlar daire, borc, gun; r 0.60, B 360). A: 1500 × 0.60 × 30 / 360 = 75 → `75.00`,
`1575.00`. B: 2250.50 × 0.60 × 45 / 360 = 1350.30 × 0.125 = 168.7875 → `168.79`, `2419.29`. C: gün 0 → `0.00`,
`800.00`. D: `7.0` = 7; 4200 / 360 = 11.666… → `11.67`, `1011.67`.

## basis-365
Sözleşmedeki Örnek 2 (sütunlar k, p, n; r 0.24, B 365). X: 240 / 365 = 0.6575… → `0.66`, `1000.66`. Y: 500 × 0.24 ×
73 / 365 = 8760 / 365 = 24 → `24.00`, `524.00`. Z: 1 × 0.24 × 365 / 365 = 0.24 → `0.24`, `1.24`.

## decimals-range
`decimals` 0, r 0.18, B 365 (Örnek 4 genişletilmiş). 1000 × 0.18 × 10 / 365 = 1800 / 365 = 4.93… → `5`, `1005`.
250 × 0.18 × 30 / 365 = 1350 / 365 = 3.69… → `4`, `254`. `1500.00` (d = 0'da geçerli) × 0.18 × 10 / 365 = 2700 /
365 = 7.397… → `7`, `1507`. 2 × 0.18 × 365 / 365 = 0.36 → `0`, `2`. 25 × 0.18 × 365 / 365 = 4.5 → tam yarı → `5`,
`30`. Nokta yazılmaz.
`decimals` 8, r 0.24, B 365. 1 × 0.24 / 365 = 0.00065753|42… → `0.00065753`, `1.00065753`. 0.00000001 × 0.24 =
0.0000000024 → `0.00000000`, `0.00000001`. 12.34567891 × 0.24 × 73 / 365 = 12.34567891 × 0.048 = 0.59259258|768 →
`0.59259259`; toplam 12.34567891 + 0.59259259 = `12.93827150`. 1.12345678 × 0.24 = 0.26962962|72 → `0.26962963`;
toplam `1.39308641`.
`decimals` 9 → INVALID_INPUT; satırsız tabloda `decimals` `"2"` (metin) → INVALID_INPUT.

## day-basis-min
B 1, r 0.05. 100 × 0.05 × 3 / 1 = 15 → `15.00`, `115.00`. 0.01 × 0.05 = 0.0005 → `0.00`, `0.01`. 0.10 × 0.05 =
0.005 → tam yarı → `0.01`, `0.11`. B 0 (satırsız) ve B `"365"` (metin) → INVALID_INPUT.

## rate-zero
r `0`, B 365: 1500 / 30 → `0.00`, `1500.00`; 0 / 0 → `0.00`, `0.00`; 99999.99 / 1000 → `0.00`, `99999.99`.
r `0.00000001`, B 365, `decimals` 4: 36500000 × 0.00000001 × 1 / 365 = 0.365 / 365 = 0.001 → `0.0010`,
`36500000.0010`. 1 × 0.00000001 / 365 = 2.7…×10^-11 → `0.0000`, `1.0000`. 1825000 × 0.00000001 / 365 =
0.01825 / 365 = 0.00005 → 4. basamakta tam yarı → `0.0001`, `1825000.0001`.
r `-0.00000001` (satırsız) → INVALID_INPUT.

## days-zero
r 0.24, B 365, anapara 1000. Gün `0`, `-0`, `0.0`, `-0.0` → `0.00`, `1000.00`. Hemen yanı gün 1 → 240 / 365 →
`0.66`, `1000.66`. Gün `-1` ve `30.5` → INVALID_INPUT.

## principal-zero
r 0.24, B 365. Anapara `0`, `-0`, `0.00` (gün 30) → `0.00`, `0.00`. 0.01 × 0.24 × 365 / 365 = 0.0024 → `0.00`,
`0.01`. Anapara `-0.01` → INVALID_INPUT.

## principal-fraction-digits
r 0.24, B 365, `decimals` 2, gün 365 (faiz = 0.24 × P). 2250.5 → 540.12 → `540.12`, `2790.62`. `10.010` (değerce
10.01) → 2.4024 → `2.40`, `12.41`. 10.01 → `2.40`, `12.41`. `1500.000`, gün 0 → `0.00`, `1500.00` (toplam d
basamakla). d = 2'de `10.005` ve d = 0'da `1500.5` → INVALID_INPUT.

## integer-digits-max
`decimals` 0, B 1, r = 31 dokuz + `8.4`. P 1, gün 1: I = 31 dokuz + `8.4` → `0.4` < yarı → 31 dokuz + `8`; toplam
1 + bu = 32 dokuz (tam 32 basamak, geçerli). P 32 dokuz, gün 0 → `0`, toplam 32 dokuz.
r 32 dokuz, P 1, gün 1: faiz 32 dokuz, toplam 10^32 (33 basamak) → INVALID_INPUT. r = 31 dokuz + `8.5`: faiz tam
yarı → 32 dokuz; toplam 1 + 32 dokuz = 10^32 → INVALID_INPUT (yuvarlanmamış faizle toplam sınırın altında
kalırdı; sözleşme toplamı yazılan faizle kurar).

## no-rows
Sözleşmedeki Örnek 5: sütunlar p, n, satır yok, r 0.24, B 365 → sütunlar p, n, interest, total; rows [].
Satırsızken tabloda `interest` sütunu → INVALID_INPUT.

## half-up-tie
r 0.125, B 365. 1 × 0.125 × 365 / 365 = 0.125 → `0.13`, `1.13`. 3 → 0.375 → `0.38`, `3.38`. 1, gün 73 → 0.125 / 5
= 0.025 → `0.03`, `1.03`. 1, gün 146 → 0.05 → `0.05`, `1.05`. 1, gün 364 → 45.5 / 365 = 0.12465… → `0.12`,
`1.12` (yarı değil).

## not-a-tie
r 0.12499999, B 365. 1, gün 365 → 0.12499999 → `0.12`, `1.12`. 2, gün 365 → 0.24999998 → 3. basamak 9 → `0.25`,
`2.25`. 1, gün 73 → 0.024999998 → yarının altında → `0.02`, `1.02`.

## decimal-forms
r `00.600` (= 0.6), B 360. `01500`, gün `030` → 1500 × 0.6 × 30 / 360 = 75 → `75.00`, toplam `1575.00` (baştaki
sıfır yok). `-0`, 30 → `0.00`, `0.00` (`-0.00` değil). `0000.50`, 360 → 0.3 → `0.30`, `0.80`. 1000, `30.0` → 50 →
`50.00`, `1050.00`. 1500, `-0.0` → `0.00`, `1500.00`. 1000, 1 → 600 / 360 = 1.666… → `1.67`, `1001.67`. Girdi
hücreleri aynen kalır.

## column-name-exact
Sütunlar ` ` (tek boşluk), Interest, Total, gun, Gun; anapara sütunu ` `, gün sütunu Gun; r 0.60, B 360. 1500, 30 →
`75.00`, `1575.00`. gun sütunundaki `abc` denetlenmez; Interest ve Total aynen taşınır. Gün sütunu adı `"Gun "` →
tabloda yok → INVALID_INPUT. Tabloda `total` → INVALID_INPUT.

## untouched-columns
Sütunlar daire, not, borc, gun, vade; r 0.24, B 360. 1000 × 0.24 × 30 / 360 = 20 → `20.00`, `1020.00` (A1, üç kez,
ikisi bayt bayt aynı). 2000 × 0.24 × 15 / 360 = 20 → `20.00`, `2020.00`. not ve vade sütunlarındaki boş, `%5`,
`1,5`, `abc`, tarih metinleri denetlenmez.

## any-day-basis
B 8000000000000000 (8·10^15), r 1, `decimals` 8. 80000000 × 1 × 1 / (8·10^15) = 10^-8 → `0.00000001`, toplam
`80000000.00000001`. Anapara 8, gün 10^15: 8 × 1 × 10^15 / (8·10^15) = 1 → `1.00000000`, toplam `9.00000000`.

## no-upper-bound
r 3 (%300), B 365. 1000, gün 1000 → 3000000 / 365 = 8219.178… → `8219.18`, `9219.18`. 1, gün 3000000000000000
(3·10^15) → 9·10^15 / 365 = 24657534246575.342… → `24657534246575.34`, toplam `24657534246576.34`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = ["interest", "total"]
PN = ["p", "n"]


def LI(tablo, oran, taban, ondalik=2, anapara="p", gun="n"):
    return {"table": tablo, "principal_column": anapara, "days_column": gun, "annual_rate": oran,
            "day_basis": taban, "decimals": ondalik}


def LP(satirlar, oran="0.24", taban=365, ondalik=2):
    return LI(T(PN, satirlar), oran, taban, ondalik)


N = "9" * 32
R84 = "9" * 31 + "8.4"
R85 = "9" * 31 + "8.5"
ORNEK1_S = ["daire", "borc", "gun"]
ORNEK1 = [["A", "1500", "30"], ["B", "2250.50", "45"], ["C", "800", "0"], ["D", "1000", "7.0"]]
ORNEK2_S = ["k", "p", "n"]
ORNEK2 = [["X", "1000", "1"], ["Y", "500", "73"], ["Z", "1", "365"]]
ONDALIK0 = [["1000", "10"], ["250", "30"], ["1500.00", "10"], ["2", "365"], ["25", "365"]]
ONDALIK8 = [["1", "1"], ["0.00000001", "365"], ["12.34567891", "73"], ["1.12345678", "365"]]
TABAN1 = [["100", "3"], ["0.01", "1"], ["0.10", "1"]]
ORAN0 = [["1500", "30"], ["0", "0"], ["99999.99", "1000"]]
ORANMIN = [["36500000", "1"], ["1", "1"], ["1825000", "1"]]
GUN0 = [["1000", "0"], ["1000", "-0"], ["1000", "0.0"], ["1000", "-0.0"], ["1000", "1"]]
ANA0 = [["0", "30"], ["-0", "30"], ["0.00", "30"], ["0.01", "365"]]
KESIR = [["2250.5", "365"], ["10.010", "365"], ["10.01", "365"], ["1500.000", "0"]]
BUYUK = [["1", "1"], [N, "0"]]
YARI = [["1", "365"], ["3", "365"], ["1", "73"], ["1", "146"], ["1", "364"]]
YAKIN = [["1", "365"], ["2", "365"], ["1", "73"]]
BICIM = [["01500", "030"], ["-0", "30"], ["0000.50", "360"], ["1000", "30.0"], ["1500", "-0.0"], ["1000", "1"]]
ADLAR = [" ", "Interest", "Total", "gun", "Gun"]
AD_SATIR = [["1500", "x", "y", "abc", "30"]]
S5 = ["daire", "not", "borc", "gun", "vade"]
DOKUNMA = [["A1", "", "1000", "30", "2026-01-31"], ["A1", "%5", "1000", "30", ""],
           ["A2", "1,5", "2000", "15", "31.01.2026"], ["A1", "", "1000", "30", "2026-01-31"]]
GENIS_TABAN = [["80000000", "1"], ["8", "1000000000000000"]]
SINIRSIZ = [["1000", "1000"], ["1", "3000000000000000"]]

VEKTORLER = [
    {"id": "basis-360", "case": "typical", "covers": ["basis-360", "days-zero", "decimal-forms"],
     "oracle": "basis-360", "input": LI(T(ORNEK1_S, ORNEK1), "0.60", 360, 2, "borc", "gun"),
     "expected": SONUC(ORNEK1_S + YENI, EK(ORNEK1, [("75.00", "1575.00"), ("168.79", "2419.29"),
                                                   ("0.00", "800.00"), ("11.67", "1011.67")]))},
    {"id": "basis-365", "case": "typical", "covers": ["basis-365"], "oracle": "basis-365",
     "input": LI(T(ORNEK2_S, ORNEK2), "0.24", 365),
     "expected": SONUC(ORNEK2_S + YENI, EK(ORNEK2, [("0.66", "1000.66"), ("24.00", "524.00"), ("0.24", "1.24")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie",
                                                            "principal-fraction-digits"],
     "oracle": "decimals-range", "input": LP(ONDALIK0, "0.18", 365, 0),
     "expected": SONUC(PN + YENI, EK(ONDALIK0, [("5", "1005"), ("4", "254"), ("7", "1507"), ("0", "2"),
                                               ("5", "30")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "principal-fraction-digits"],
     "oracle": "decimals-range", "input": LP(ONDALIK8, "0.24", 365, 8),
     "expected": SONUC(PN + YENI, EK(ONDALIK8, [("0.00065753", "1.00065753"), ("0.00000000", "0.00000001"),
                                               ("0.59259259", "12.93827150"), ("0.26962963", "1.39308641")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": LP([["1000", "1"]], "0.24", 365, 9)},
    {"id": "decimals-string-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": LP([], "0.24", 365, "2")},
    {"id": "day-basis-one", "case": "boundary", "covers": ["day-basis-min", "half-up-tie"],
     "oracle": "day-basis-min", "input": LP(TABAN1, "0.05", 1),
     "expected": SONUC(PN + YENI, EK(TABAN1, [("15.00", "115.00"), ("0.00", "0.01"), ("0.01", "0.11")]))},
    {"id": "day-basis-zero-no-rows", "case": "invalid", "covers": ["day-basis-min", "no-rows"],
     "oracle": "sozlesme", "input": LP([], "0.24", 0)},
    {"id": "day-basis-string", "case": "invalid", "covers": ["day-basis-min"], "oracle": "sozlesme",
     "input": LP([["1000", "1"]], "0.24", "365")},
    {"id": "rate-zero", "case": "boundary", "covers": ["principal-zero", "rate-zero"], "oracle": "rate-zero",
     "input": LP(ORAN0, "0", 365),
     "expected": SONUC(PN + YENI, EK(ORAN0, [("0.00", "1500.00"), ("0.00", "0.00"), ("0.00", "99999.99")]))},
    {"id": "rate-min", "case": "boundary", "covers": ["half-up-tie", "rate-zero"], "oracle": "rate-zero",
     "input": LP(ORANMIN, "0.00000001", 365, 4),
     "expected": SONUC(PN + YENI, EK(ORANMIN, [("0.0010", "36500000.0010"), ("0.0000", "1.0000"),
                                              ("0.0001", "1825000.0001")]))},
    {"id": "rate-below-zero-no-rows", "case": "invalid", "covers": ["no-rows", "rate-zero"], "oracle": "sozlesme",
     "input": LP([], "-0.00000001", 365)},
    {"id": "days-zero", "case": "boundary", "covers": ["days-zero"], "oracle": "days-zero", "input": LP(GUN0),
     "expected": SONUC(PN + YENI, EK(GUN0, [("0.00", "1000.00")] * 4 + [("0.66", "1000.66")]))},
    {"id": "days-negative", "case": "invalid", "covers": ["days-zero"], "oracle": "sozlesme",
     "input": LP([["1000", "30"], ["1000", "-1"]])},
    {"id": "days-fraction", "case": "invalid", "covers": ["days-zero"], "oracle": "sozlesme",
     "input": LP([["1000", "30.5"]])},
    {"id": "principal-zero", "case": "boundary", "covers": ["principal-zero"], "oracle": "principal-zero",
     "input": LP(ANA0),
     "expected": SONUC(PN + YENI, EK(ANA0, [("0.00", "0.00")] * 3 + [("0.00", "0.01")]))},
    {"id": "principal-below-zero", "case": "invalid", "covers": ["principal-zero"], "oracle": "sozlesme",
     "input": LP([["-0.01", "30"]])},
    {"id": "principal-fraction-digits", "case": "boundary", "covers": ["principal-fraction-digits"],
     "oracle": "principal-fraction-digits", "input": LP(KESIR),
     "expected": SONUC(PN + YENI, EK(KESIR, [("540.12", "2790.62"), ("2.40", "12.41"), ("2.40", "12.41"),
                                            ("0.00", "1500.00")]))},
    {"id": "principal-fraction-over", "case": "invalid", "covers": ["principal-fraction-digits"],
     "oracle": "sozlesme", "input": LP([["1000", "1"], ["10.005", "30"]])},
    {"id": "principal-fraction-over-decimals-zero", "case": "invalid", "covers": ["principal-fraction-digits"],
     "oracle": "sozlesme", "input": LP([["1500.5", "30"]], "0.18", 365, 0)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "not-a-tie"],
     "oracle": "integer-digits-max", "input": LP(BUYUK, R84, 1, 0),
     "expected": SONUC(PN + YENI, EK(BUYUK, [("9" * 31 + "8", N), ("0", N)]))},
    {"id": "integer-digits-over-total", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": LP([["1", "1"]], N, 1, 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": LP([["1", "1"]], R85, 1, 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": LP([]),
     "expected": SONUC(PN + YENI, [])},
    {"id": "no-rows-interest-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": LI(T(PN + ["interest"], []), "0.24", 365)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "half-up-tie",
     "input": LP(YARI, "0.125", 365),
     "expected": SONUC(PN + YENI, EK(YARI, [("0.13", "1.13"), ("0.38", "3.38"), ("0.03", "1.03"),
                                           ("0.05", "1.05"), ("0.12", "1.12")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": LP(YAKIN, "0.12499999", 365),
     "expected": SONUC(PN + YENI, EK(YAKIN, [("0.12", "1.12"), ("0.25", "2.25"), ("0.02", "1.02")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "days-zero", "principal-zero"],
     "oracle": "decimal-forms", "input": LP(BICIM, "00.600", 360),
     "expected": SONUC(PN + YENI, EK(BICIM, [("75.00", "1575.00"), ("0.00", "0.00"), ("0.30", "0.80"),
                                            ("50.00", "1050.00"), ("0.00", "1500.00"), ("1.67", "1001.67")]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": LI(T(ADLAR, AD_SATIR), "0.60", 360, 2, " ", "Gun"),
     "expected": SONUC(ADLAR + YENI, EK(AD_SATIR, [("75.00", "1575.00")]))},
    {"id": "days-name-trailing-space", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": LI(T(ADLAR, AD_SATIR), "0.60", 360, 2, " ", "Gun ")},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": LI(T(S5, DOKUNMA), "0.24", 360, 2, "borc", "gun"),
     "expected": SONUC(S5 + YENI, EK(DOKUNMA, [("20.00", "1020.00"), ("20.00", "1020.00"), ("20.00", "2020.00"),
                                              ("20.00", "1020.00")]))},
    {"id": "any-day-basis", "case": "edge", "covers": ["any-day-basis", "decimals-range"],
     "oracle": "any-day-basis", "input": LP(GENIS_TABAN, "1", 8000000000000000, 8),
     "expected": SONUC(PN + YENI, EK(GENIS_TABAN, [("0.00000001", "80000000.00000001"),
                                                  ("1.00000000", "9.00000000")]))},
    {"id": "no-upper-bound", "case": "edge", "covers": ["no-upper-bound"], "oracle": "no-upper-bound",
     "input": LP(SINIRSIZ, "3", 365),
     "expected": SONUC(PN + YENI, EK(SINIRSIZ, [("8219.18", "9219.18"),
                                               ("24657534246575.34", "24657534246576.34")]))},
    # önkoşullar ve şema
    {"id": "total-exists", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": LI(T(PN + ["total"], [["1000", "1", "x"]]), "0.24", 365)},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": LI(T(PN, [["1000", "30"]]), "0.24", 365, 2, "n", "n")},
    {"id": "rate-json-number", "case": "invalid", "oracle": "sozlesme", "input": LP([["1000", "1"]], 0.24, 365)},
    {"id": "days-empty", "case": "invalid", "oracle": "sozlesme", "input": LP([["1000", "1"], ["1000", ""]])},
    {"id": "principal-comma", "case": "invalid", "oracle": "sozlesme", "input": LP([["1.500,50", "30"]])},
    {"id": "missing-day-basis", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in LP([["1000", "1"]]).items() if k != "day_basis"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**LP([["1000", "1"]]), "compound": False}},
]
