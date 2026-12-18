from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "compound-interest"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute per row the exact future value of periodic compound interest with optional end-of-period "
            "contributions, the total interest and the effective annual rate, appended as three new columns.")
GOVDE = (
    "Her satırda anapara, yıllık nominal oran, yıl sayısı, bileşik sıklığı ve isteğe bağlı dönem sonu katkısından "
    "vade sonu değerini (FV), toplam faizi (I) ve efektif yıllık oranı (E) hesaplar; `future_value_column`, "
    "`interest_column` ve `effective_column` adlı üç yeni sütunu bu sırayla tablonun sonuna ekler. Diğer sütunlar, "
    "hücreler (bayt bayt) ve satır sırası değişmez. Beceri yatırım, vergi ya da hukuki görüş vermez.\n\n"
    "Girdi: `table`, `id_column`, `principal_column`, `rate_column`, `years_column`, `compounding` (1–365 JSON tam "
    "sayısı) ya da `compounding_column` (tam olarak biri; `null` verilmez), isteğe bağlı `contribution_column` "
    "(yoksa katkı 0; `null` verilmez), `future_value_column`, `interest_column`, `effective_column`, `decimals` ve "
    "`rate_decimals` (0–8 JSON tam sayısı); başka alan yoktur. İstek alanları satır olmasa da doğrulanır.\n\n"
    "- Adlar boş olmayan dizgidir; kırpılmaz, harf duyarlıdır, birebir eşleşir (`\" \"` geçerli bir addır). Girdi "
    "sütunları tabloda vardır ve birbirinden farklıdır; yeni sütunlar tabloda yoktur ve birbirinden farklıdır.\n"
    "- Kimlik hücresi boş olamaz, kırpılmaz, harf duyarlıdır; kimlikler birebir dizgi eşitliğiyle benzersizdir "
    "(yinelenen kimlik geçersiz). Kimlik hesaba katılmaz.\n"
    "- Ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Anapara P ≥ 0, katkı C ≥ 0. "
    "Oran r kesir olarak okunur (`0.45` = %45; `45` 45 katıdır); negatif olabilir ama r > −m olmalıdır "
    "(i = r/m > −1).\n"
    "- Yıl y tam sayı metni `^(0|[1-9][0-9]{0,2})$`, 0–100. Sıklık hücresi `^[1-9][0-9]{0,2}$`, 1–365; satırdan "
    "satıra değişebilir. Adı geçmeyen sütunlar denetlenmez.\n\n"
    "Hesap (kesin kesir, kayan nokta yok): i = r/m, n = m·y. i ≠ 0 ise FV = P(1+i)^n + C((1+i)^n − 1)/i; i = 0 "
    "ise FV = P + C·n; n = 0 ise FV = P. I = FV − P − C·n (kesin FV'den; r < 0 ise negatif olabilir). "
    "E = (1+i)^m − 1 (y = 0 olsa da), kesir olarak yazılır. FV ve I `decimals`, E `rate_decimals` basamağına kesin "
    "değerden tek adımda `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır; üçü bağımsız yuvarlanır. Tam basamak "
    "sayısıyla yazılır (0 basamakta nokta yok); `-0` yazılmaz. Yuvarlanmış bir sonucun tam kısmı 32 basamağı "
    "aşarsa (|değer| ≥ 10^32) bütün girdi geçersizdir.\n\n"
    "Kurala uymayan tek bir alan ya da hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Satırsız "
    "tablo: yalnız üç sütun adı eklenir, `rows` boş. Kapsam dışı: sürekli bileşik, kesirli yıl ya da dönem, "
    "değişken oran, dönem başı katkı, vergi/stopaj, enflasyon ve masraf.")
_TAMSAYI = lambda en_az, en_cok: {"type": "integer", "minimum": en_az, "maximum": en_cok}  # noqa: E731
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "principal_column", "rate_column", "years_column", "future_value_column",
                 "interest_column", "effective_column", "decimals", "rate_decimals"],
    "oneOf": [{"required": ["compounding"]}, {"required": ["compounding_column"]}],
    "description": "Tablo, kimlik/anapara/oran/yıl sütunları, bileşik sıklığı (istekte ya da sütunda), isteğe bağlı "
                   "katkı sütunu, üç yeni sütun adı ve iki kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "principal_column": SUTUN_ADI, "rate_column": SUTUN_ADI,
        "years_column": SUTUN_ADI, "compounding": _TAMSAYI(1, 365), "compounding_column": SUTUN_ADI,
        "contribution_column": SUTUN_ADI, "future_value_column": SUTUN_ADI, "interest_column": SUTUN_ADI,
        "effective_column": SUTUN_ADI, "decimals": _TAMSAYI(0, 8), "rate_decimals": _TAMSAYI(0, 8),
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-compounding", "contribution-column", "request-compounding"]
SINIRLAR = ["compounding-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "non-negative-values", "rate-lower-bound", "years-range"]
UCLAR = ["equal-decimal-forms", "exact-names", "half-up-tie", "independent-rounding", "negative-rate",
         "negative-zero", "rate-not-percent", "zero-rate"]
KAPSAM = {
    "request-compounding": "İstekte tek bileşik sıklığı, katkısız (sözleşme Örnek 1).",
    "column-compounding": "Satırdan satıra değişen sıklık sütunu (sözleşme Örnek 2); adı geçmeyen sütun denetlenmez.",
    "contribution-column": "Dönem sonu katkı sütunu: FV'ye anüite terimi eklenir, I'dan C·n düşülür.",
    "compounding-range": "Sıklık 1 ve 365 (istekte ve hücrede) geçerli; istekte 0 ve 366, hücrede `366` "
                         "INVALID_INPUT.",
    "years-range": "y = 0 (FV = P) ve y = 100 geçerli; `101`, `05`, `-0` INVALID_INPUT.",
    "decimals-range": "`decimals` ve `rate_decimals` 0 (noktasız) ve 8 geçerli; 9 (satırsız da) ve -1 INVALID_INPUT.",
    "rate-lower-bound": "r = −m + 0.00000001 (m = 1, 12, 365) geçerli, E −1'e yuvarlanabilir; r = −m (m = 1, "
                        "m = 12) INVALID_INPUT.",
    "non-negative-values": "Anapara ve katkı `0` ve `-0` geçerli; −0.00000001 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı FV geçerli; yuvarlamayla 10^32 olan FV ve 33 basamaklı negatif I "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı anapara ve oran kesin hesaplanır; 9 kesir basamaklı oran INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç sütun adı eklenir (sözleşme Örnek 3); `decimals` 9 satırsız da INVALID_INPUT.",
    "half-up-tie": "FV, I ve E tam yarıda sıfırdan uzağa: 0.045 → 0.05, −0.005 → −0.01, 0.0125 → 0.013, "
                   "−0.0125 → −0.013, 0.5 → 1.",
    "independent-rounding": "I kesin FV'den bulunur: yuvarlanmış FV − P, yuvarlanmış I'ya eşit olmayabilir.",
    "negative-rate": "Negatif oranda FV < P + C·n, I ve E negatif yazılır.",
    "negative-zero": "Sıfıra yuvarlanan negatif I ve E `0.00`, `0.0` yazılır; `-0` anapara ve oran sıfırdır.",
    "rate-not-percent": "Oran yüzdeye çevrilmez: `45` 45 katı, `1` %100 olarak işlenir.",
    "zero-rate": "r = 0 (ve `-0`, `-0.0`) için FV = P + C·n, I = 0, E = 0.",
    "equal-decimal-forms": "`0010000`, `0.100`, `000`, `00.05`, `100.0` gibi yazımlar sayısal değeriyle "
                           "hesaplanır; girdi hücreleri olduğu gibi kalır.",
    "exact-names": "Sütun adları harf duyarlı (`anapara` ile `Anapara`, `id` ile `ID` ayrı); yeni sütun adı `\" \"` "
                   "ve yalnız boşluktan oluşan kimlik geçerli; `a` ile `A` farklı kimliktir.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "compounding-both"
OGRETI = ("Dönem oranı i = r/m, dönem sayısı n = m·y'dir. Anapara n dönem bileşiklenir; dönem sonu katkıları "
          "sıradan anüite olarak eklenir. Toplam faiz kesin vade sonu değerinden anapara ve toplam katkı düşülerek "
          "bulunur; efektif yıllık oran (1+i)^m − 1'dir ve yıl sayısından bağımsızdır. Bütün hesap kesin kesirle "
          "yapılır, üç sonuç yalnız sonda ve birbirinden bağımsız `half_up` ile yuvarlanır. Tek bir kural dışı alan "
          "ya da hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Dönemsel bileşik faiz ve dönem sonu ödemeli düzenli birikimin (sıradan anüite) gelecek değer tanımları "
          "genel finans matematiğidir; başvuru olarak ABD SEC Investor.gov bileşik faiz açıklaması ve 12 CFR Part "
          "1030 (Regulation DD) Ek A'daki yıllık getiri (APY) kavramı (ABD hükümeti eserleri, kamu malı). Formüller "
          "kendi sözlerimizle yazıldı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (kuvvetler çarpım "
          "açılımıyla, yuvarlama kesilen kısmın yarıyla karşılaştırılmasıyla); yalnız aritmetik denetimi için ayrı "
          "bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin üç elle hesaplanmış "
          "başarı örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda i = r/m, n = m·y; i ≠ 0 ise FV = P(1+i)^n + C((1+i)^n − 1)/i, i = 0 ise
FV = P + C·n, n = 0 ise FV = P; I = FV − P − C·n (kesin FV'den); E = (1+i)^m − 1. FV ve I `decimals`, E
`rate_decimals` basamağına kesin değerden tek adımda `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o
kadar kesir basamağıyla yazılır; `-0` yazılmaz. Yeni sütunlar en sona: FV, I, E.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `N` = 32 dokuz (99999999999999999999999999999999).
- `decimals`, `rate_decimals` ya da `compounding` için JSON `2.0`/`12.0` değeri sözleşmeye göre geçersizdir; ama
  vectors.json JCS ile yazıldığından `12.0` `12` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum
  için vektör yazılmadı; yalnız burada not edildi.
- Sözleşme yalnız `-0` yazımının sıfır olduğunu söyler; `-0.0`, `-0.00` gibi yazımların anapara ve katkıda
  "P ≥ 0" sayılıp sayılmadığını ayrıca belirtmez. Bu yüzden anapara ve katkıda yalnız `-0` sınandı; `-0.0`
  yalnız işareti serbest olan oran sütununda kullanıldı.
- Sözleşme çok büyük dönem sayısı (ör. m = 365, y = 100, n = 36500) için süre sınırı vermez; böyle bir vektör
  yazılmadı. y = 100 sınırı m = 1 ile sınandı.

## contract-example-1
Sözleşme Örnek 1 aynen; m = 12, decimals 2, rate_decimals 4.
M1: i = 0.01, n = 12, 1.01^12 = 1.12682503…; FV = 11268.25030131… → `11268.25`; I = 1268.25030… → `1268.25`;
E = 0.12682503… → `0.1268`.
M2: i = 0.0375, n = 24, 1.0375^24 = 2.41943817…; FV = 12097.19088492… → `12097.19`; I → `7097.19`;
E = 1.0375^12 − 1 = 0.55545433… → `0.5555`.

## contract-example-2
Sözleşme Örnek 2 aynen (sıklık ve katkı sütunda; `not` denetlenmez).
B1: i = 0.015, n = 8, 1.015^8 = 1.12649258…; 1126.49258659… + 100 × 8.43283910… = 1969.77649723… → `1969.78`;
I = 1969.776… − 1000 − 800 = 169.776… → `169.78`; E = 1.015^4 − 1 = 0.061363550625 → `0.0614`.
B2: i = 0 → FV = 1000 + 50 × 12 = 1600 → `1600.00`; I `0.00`; E `0.0000`.
B3: FV = 1000.005 × 1.1 = 1100.0055 → `1100.01`; I = 100.0005 → `100.00` (yuvarlanmış FV'den 100.005 olurdu);
E `0.1000`.
B4: i = −0.01 → FV 990 → `990.00`; I `-10.00`; E `-0.0100`.
B5: y = 0 → FV = 2500 → `2500.00`; I `0.00`; E = (1 + 0.30/365)^365 − 1 = 0.34969248… → `0.3497`.

## contract-example-3
Sözleşme Örnek 3 aynen: satırsız tablo, yalnız `vade_sonu`, `faiz`, `efektif` sütun adları eklenir.

## compounding-column-limits
Sıklık sütunda; decimals 2, rate_decimals 4.
S1 m = 1: i = 0.12, n = 1 → FV 1120 → `1120.00`; I `120.00`; E `0.1200`.
S2 m = 365: i = 0.365/365 = 0.001, n = 365; 1.001^365 = 1.44025131342957…; FV = 1440.25131342… → `1440.25`;
I = 440.25131… → `440.25`; E = 0.44025131… → `0.4403`.

## compounding-request-max
İstekte m = 365; decimals 2, rate_decimals 4.
A: P 100, r 0.0365 → i = 0.0001, n = 730; 1.0001^730 = 1.07572661076714…; FV = 107.572661… → `107.57`;
I = 7.572661… → `7.57`; E = 1.0001^365 − 1 = 0.03717241130… → `0.0372`.
B: r = −364.99999999 = −365 + 0.00000001 → 1 + i = 0.00000001/365 > 0 (geçerli); n = 365, (1+i)^365 ≈ 10^−3855.
FV = 100 × (1+i)^365 → `0.00`; I = FV − 100 → −99.99… (−100'e 10^−3850'den yakın) → `-100.00`;
E = (1+i)^365 − 1 → −0.99999… → `-1.0000`.

## years-limits
m = 1; decimals 6, rate_decimals 4.
Y0: y = 0 → n = 0, FV = P = 250 → `250.000000`; I `0.000000`; E = 0.05 → `0.0500`.
Y100: P 1, r 0.01, n = 100; 1.01^100 = 2.70481382942152609… → 6. basamaktan sonra 8 → `2.704814`;
I = 1.70481382… → `1.704814`; E = 0.01 → `0.0100`.

## decimals-zero-rate-eight
m = 12; decimals 0, rate_decimals 8.
D1: P 1000, r 0.06 → i = 0.005, n = 12; 1.005^12 = 1.06167781186449956…; FV = 1061.6778… → `1062`;
I = 61.6778… → `62`; E = 0.06167781|186… → `0.06167781`.
D2: P 0.5, r 0 → FV 0.5 → tam yarı → `1`; I = 0 → `0`; E `0.00000000`.

## decimals-eight-rate-zero
m = 4; decimals 8, rate_decimals 0.
G1: P 1000, r 0.06, y 2 → 1000 × 1.015^8 = 1126.49258659|530693… → 9. basamak 5 → `1126.49258660`;
I = 126.49258659|53… → `126.49258660`; E = 0.0613… → `0`.
G2: r 2 → i = 0.5, y 1, n = 4: FV = 1000 × 1.5^4 = 5062.5 → `5062.50000000`; I `4062.50000000`;
E = 5.0625 − 1 = 4.0625 → `4`.
G3: r −2 → i = −0.5: FV = 1000 × 0.5^4 = 62.5 → `62.50000000`; I = −937.5 → `-937.50000000`;
E = 0.0625 − 1 = −0.9375 → `-1`.

## rate-lower-bound
Sıklık sütunda; decimals 8, rate_decimals 8.
L1 m = 1, r −0.99999999 → 1 + i = 0.00000001: FV = 1000 × 0.00000001 = 0.00001 → `0.00001000`;
I = −999.99999 → `-999.99999000`; E = −0.99999999 → `-0.99999999`.
L2 m = 12, r −11.99999999 → 1 + i = 0.00000001/12; (1+i)^12 = 1/(12^12 × 10^96) ≈ 1.12 × 10^−109;
FV ≈ 1.12 × 10^−106 → `0.00000000`; I = FV − 1000 → `-1000.00000000`; E = (1+i)^12 − 1 → `-1.00000000`.

## integer-digits-max
m = 1, r 0; decimals 2, rate_decimals 4.
X1: P = N, y 1 → i = 0 → FV = N → `N.00` (32 tam basamak, geçerli); I `0.00`; E `0.0000`.
X2: P = N.99, y 0 → FV = `N.99`; I `0.00`; E `0.0000`.
Geçersiz (sözleşme): P = N.995, decimals 2 → FV `half_up` ile N + 1 = 10^32 (33 basamak). Ayrıca m = 1, y = 2,
P = 5·10^31, C = 9·10^31, r = −0.99999999 (1 + i = 10^−8): FV = P·10^−16 + C(1 − 10^−16)/(1 − 10^−8)
= 5·10^15 + 9·10^31 × (1 + 10^−8) < 10^32 ama I = FV − P − 2C ≈ −1.4·10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
m = 1, y 1; decimals 8, rate_decimals 8.
F1: P 0.00000001, r 0.5 → FV 0.000000015 → tam yarı → `0.00000002`; I = 0.000000005 → tam yarı →
`0.00000001`; E `0.50000000`.
F2: P 12345678.12345678, r 0.00000001 → FV = 12345678.12345678 + 0.1234567812345678 =
12345678.24691356|12345678 → `12345678.24691356`; I = 0.12345678|12… → `0.12345678`; E `0.00000001`.

## half-up-tie
m = 1; decimals 2, rate_decimals 3.
H1: P 0.05, r −0.1, y 1 → FV 0.045 → `0.05`; I −0.005 → sıfırdan uzağa `-0.01`; E `-0.100`.
H2: P 2.5, r 0.0125, y 0 → FV `2.50`; I `0.00`; E 0.0125 → `0.013`.
H3: P 1, r −0.0125, y 0 → FV `1.00`; I `0.00`; E −0.0125 → `-0.013`.
H4: P 10.01, r 0.5, y 1 → FV 15.015 → `15.02`; I 5.005 → `5.01`; E `0.500`.
H5: P 2000.005, r 0.2, y 1 → FV 2400.006 → `2400.01`; I kesin FV'den 400.001 → `400.00` (yuvarlanmış FV'den
400.005 olurdu); E `0.200`.

## negative-zero
m = 1; decimals 2, rate_decimals 1.
Z1: P 0.4, r −0.01, y 1 → FV 0.396 → `0.40`; I −0.004 → `0.00` (eksi sıfır yazılmaz); E −0.01 → `0.0`.
Z2: P `-0`, r `-0` → i = 0, FV 0 → `0.00`; I `0.00`; E `0.0`.
Z3: P 1, r −0.04, y 0 → FV `1.00`; I `0.00`; E −0.04 → `0.0`.
Z4: P 1, r −0.05, y 0 → E −0.05 tam yarı → `-0.1`.

## equal-decimal-forms
m = 2; katkı sütunu; decimals 2, rate_decimals 4. Hücreler olduğu gibi kalır.
F1: P `0010000` = 10000, r `0.100` → i = 0.05, n = 2, C `000` = 0: FV = 10000 × 1.1025 = 11025 → `11025.00`;
I `1025.00`; E = 1.1025 − 1 → `0.1025`.
F2: P `-0` = 0, r `0.10000000`, C `100.0`: FV = 100 × (1.1025 − 1)/0.05 = 100 × 2.05 = 205 → `205.00`;
I = 205 − 0 − 200 = 5 → `5.00`; E `0.1025`.
F3: P `0`, r `-0.0` = 0, y 2, C `-0` = 0 → FV `0.00`; I `0.00`; E `0.0000`.
F4: P `0.00000000`, r `00.05` → i = 0.025, C `0` → FV `0.00`; I `0.00`; E = 1.025^2 − 1 = 0.050625 →
`0.0506`.

## exact-names
Sütunlar Anapara, anapara, ID, id, oran, yil; `principal_column` anapara, `id_column` id; yeni sütunlar `" "`,
`faiz`, `Efektif`. m = 1, r 0.1, y 1; decimals 2, rate_decimals 4. `Anapara` ve `ID` denetlenmez (`x`, boş,
`-5`, `?`).
Kimlik `" "`: P 100 → `110.00`, `10.00`, `0.1000`. Kimlik `a`: P 200 → `220.00`, `20.00`, `0.1000`.
Kimlik `A`: P 300 → `330.00`, `30.00`, `0.1000`.

## rate-not-percent
m = 1; decimals 2, rate_decimals 4.
R1: P 1, r `45` (45 katı, yüzde değil), y 1 → FV 46 → `46.00`; I `45.00`; E `45.0000`.
R2: P 100, r `1` (%100), y 2 → FV 100 × 2^2 = 400 → `400.00`; I `300.00`; E `1.0000`.
"""

N = "9" * 32
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
YOK = object()


def B(tablo, m=YOK, m_sutun=YOK, katki=YOK, kimlik="id", anapara="anapara", oran="oran", yil="yil",
      fv="vade_sonu", faiz="faiz", ef="efektif", d=2, rd=4):
    girdi = {"table": tablo, "id_column": kimlik, "principal_column": anapara, "rate_column": oran,
             "years_column": yil}
    if m is not YOK:
        girdi["compounding"] = m
    if m_sutun is not YOK:
        girdi["compounding_column"] = m_sutun
    if katki is not YOK:
        girdi["contribution_column"] = katki
    girdi.update({"future_value_column": fv, "interest_column": faiz, "effective_column": ef, "decimals": d,
                  "rate_decimals": rd})
    return girdi


IPRY = ["id", "anapara", "oran", "yil"]
YENI = ["vade_sonu", "faiz", "efektif"]
IPRYM = IPRY + ["m"]
IPRYK = IPRY + ["katki"]
TEK = [["A1", "1000", "0.1", "1"]]

ORNEK1 = [["M1", "10000", "0.12", "1"], ["M2", "5000", "0.4500", "2"]]
ORNEK1_SUT = ["hesap", "anapara", "oran", "yil"]
ORNEK2_SUT = ["kod", "anapara", "oran", "yil", "siklik", "katki", "not"]
ORNEK2 = [["B1", "1000", "0.06", "2", "4", "100", ""], ["B2", "1000", "0", "1", "12", "50", "x"],
          ["B3", "1000.005", "0.1", "1", "1", "0", ""], ["B4", "1000", "-0.01", "1", "1", "0", ""],
          ["B5", "2500", "0.30", "0", "365", "0", ""]]
ORNEK1_B = lambda satirlar: B(T(ORNEK1_SUT, satirlar), m=12, kimlik="hesap")  # noqa: E731
SIKLIK = [["S1", "1000", "0.12", "1", "1"], ["S2", "1000", "0.365", "1", "365"]]
GUNLUK = [["A", "100", "0.0365", "2"], ["B", "100", "-364.99999999", "1"]]
YILLAR = [["Y0", "250", "0.05", "0"], ["Y100", "1", "0.01", "100"]]
OND0 = [["D1", "1000", "0.06", "1"], ["D2", "0.5", "0", "1"]]
OND8 = [["G1", "1000", "0.06", "2"], ["G2", "1000", "2", "1"], ["G3", "1000", "-2", "1"]]
ALT = [["L1", "1000", "-0.99999999", "1", "1"], ["L2", "1000", "-11.99999999", "1", "12"]]
BUYUK = [["X1", N, "0", "1"], ["X2", N + ".99", "0", "0"]]
KESIR = [["F1", "0.00000001", "0.5", "1"], ["F2", "12345678.12345678", "0.00000001", "1"]]
YARI = [["H1", "0.05", "-0.1", "1"], ["H2", "2.5", "0.0125", "0"], ["H3", "1", "-0.0125", "0"],
        ["H4", "10.01", "0.5", "1"], ["H5", "2000.005", "0.2", "1"]]
EKSI = [["Z1", "0.4", "-0.01", "1"], ["Z2", "-0", "-0", "1"], ["Z3", "1", "-0.04", "0"], ["Z4", "1", "-0.05", "0"]]
BICIM = [["F1", "0010000", "0.100", "1", "000"], ["F2", "-0", "0.10000000", "1", "100.0"],
         ["F3", "0", "-0.0", "2", "-0"], ["F4", "0.00000000", "00.05", "1", "0"]]
ADLAR_SUT = ["Anapara", "anapara", "ID", "id", "oran", "yil"]
ADLAR = [["x", "100", "?", " ", "0.1", "1"], ["", "200", "", "a", "0.1", "1"], ["-5", "300", "1", "A", "0.1", "1"]]
KAT = [["R1", "1", "45", "1"], ["R2", "100", "1", "2"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["request-compounding"], "oracle": "contract-example-1",
     "input": ORNEK1_B(ORNEK1),
     "expected": SONUC(ORNEK1_SUT + YENI, EK(ORNEK1, [["11268.25", "1268.25", "0.1268"],
                                                      ["12097.19", "7097.19", "0.5555"]]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["column-compounding", "contribution-column", "independent-rounding", "negative-rate", "zero-rate"],
     "oracle": "contract-example-2",
     "input": B(T(ORNEK2_SUT, ORNEK2), m_sutun="siklik", katki="katki", kimlik="kod", fv="vs", ef="ear"),
     "expected": SONUC(ORNEK2_SUT + ["vs", "faiz", "ear"],
                       EK(ORNEK2, [["1969.78", "169.78", "0.0614"], ["1600.00", "0.00", "0.0000"],
                                   ["1100.01", "100.00", "0.1000"], ["990.00", "-10.00", "-0.0100"],
                                   ["2500.00", "0.00", "0.3497"]]))},
    # sınırlar
    {"id": "contract-example-3", "case": "boundary", "covers": ["no-rows"], "oracle": "contract-example-3",
     "input": ORNEK1_B([]), "expected": SONUC(ORNEK1_SUT + YENI, [])},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(IPRY, []), m=12, d=9)},
    {"id": "compounding-column-limits", "case": "boundary", "covers": ["column-compounding", "compounding-range"],
     "oracle": "compounding-column-limits", "input": B(T(IPRYM, SIKLIK), m_sutun="m"),
     "expected": SONUC(IPRYM + YENI, EK(SIKLIK, [["1120.00", "120.00", "0.1200"],
                                                 ["1440.25", "440.25", "0.4403"]]))},
    {"id": "compounding-request-max", "case": "boundary",
     "covers": ["compounding-range", "negative-rate", "rate-lower-bound", "request-compounding"],
     "oracle": "compounding-request-max", "input": B(T(IPRY, GUNLUK), m=365),
     "expected": SONUC(IPRY + YENI, EK(GUNLUK, [["107.57", "7.57", "0.0372"], ["0.00", "-100.00", "-1.0000"]]))},
    {"id": "compounding-request-zero", "case": "invalid", "covers": ["compounding-range"], "oracle": "sozlesme",
     "input": B(T(IPRY, TEK), m=0)},
    {"id": "compounding-request-over", "case": "invalid", "covers": ["compounding-range"], "oracle": "sozlesme",
     "input": B(T(IPRY, TEK), m=366)},
    {"id": "compounding-cell-over", "case": "invalid", "covers": ["compounding-range"], "oracle": "sozlesme",
     "input": B(T(IPRYM, [["A1", "1000", "0.1", "1", "12"], ["A2", "1000", "0.1", "1", "366"]]), m_sutun="m")},
    {"id": "years-limits", "case": "boundary", "covers": ["years-range"], "oracle": "years-limits",
     "input": B(T(IPRY, YILLAR), m=1, d=6),
     "expected": SONUC(IPRY + YENI, EK(YILLAR, [["250.000000", "0.000000", "0.0500"],
                                                ["2.704814", "1.704814", "0.0100"]]))},
    {"id": "years-over", "case": "invalid", "covers": ["years-range"], "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", "1", "0.01", "100"], ["A2", "1", "0.01", "101"]]), m=1)},
    {"id": "years-leading-zero", "case": "invalid", "covers": ["years-range"], "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", "1000", "0.1", "05"]]), m=1)},
    {"id": "years-negative-zero", "case": "invalid", "covers": ["years-range"], "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", "1000", "0.1", "-0"]]), m=1)},
    {"id": "decimals-zero-rate-eight", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-zero-rate-eight", "input": B(T(IPRY, OND0), m=12, d=0, rd=8),
     "expected": SONUC(IPRY + YENI, EK(OND0, [["1062", "62", "0.06167781"], ["1", "0", "0.00000000"]]))},
    {"id": "decimals-eight-rate-zero", "case": "boundary", "covers": ["decimals-range", "negative-rate"],
     "oracle": "decimals-eight-rate-zero", "input": B(T(IPRY, OND8), m=4, d=8, rd=0),
     "expected": SONUC(IPRY + YENI, EK(OND8, [["1126.49258660", "126.49258660", "0"],
                                              ["5062.50000000", "4062.50000000", "4"],
                                              ["62.50000000", "-937.50000000", "-1"]]))},
    {"id": "rate-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IPRY, TEK), m=1, rd=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IPRY, TEK), m=1, d=-1)},
    {"id": "rate-lower-bound", "case": "boundary", "covers": ["column-compounding", "negative-rate", "rate-lower-bound"],
     "oracle": "rate-lower-bound", "input": B(T(IPRYM, ALT), m_sutun="m", d=8, rd=8),
     "expected": SONUC(IPRYM + YENI, EK(ALT, [["0.00001000", "-999.99999000", "-0.99999999"],
                                              ["0.00000000", "-1000.00000000", "-1.00000000"]]))},
    {"id": "rate-minus-m-request", "case": "invalid", "covers": ["rate-lower-bound"], "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", "1000", "-1", "1"]]), m=1)},
    {"id": "rate-minus-m-column", "case": "invalid", "covers": ["rate-lower-bound"], "oracle": "sozlesme",
     "input": B(T(IPRYM, [["A1", "1000", "-11.99999999", "1", "12"], ["A2", "1000", "-12", "1", "12"]]),
                m_sutun="m")},
    {"id": "principal-below-zero", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", "1000", "0.1", "1"], ["A2", "-0.00000001", "0.1", "1"]]), m=1)},
    {"id": "contribution-below-zero", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IPRYK, [["A1", "1000", "0.1", "1", "-0.00000001"]]), m=1, katki="katki")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "zero-rate"],
     "oracle": "integer-digits-max", "input": B(T(IPRY, BUYUK), m=1),
     "expected": SONUC(IPRY + YENI, EK(BUYUK, [[N + ".00", "0.00", "0.0000"], [N + ".99", "0.00", "0.0000"]]))},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", N + ".995", "0", "1"]]), m=1)},
    {"id": "interest-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(IPRYK, [["A1", "5" + "0" * 31, "-0.99999999", "2", "9" + "0" * 31]]), m=1, katki="katki",
                d=0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max", "input": B(T(IPRY, KESIR), m=1, d=8, rd=8),
     "expected": SONUC(IPRY + YENI, EK(KESIR, [["0.00000002", "0.00000001", "0.50000000"],
                                               ["12345678.24691356", "0.12345678", "0.00000001"]]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", "1000", "0.123456789", "1"]]), m=1)},
    {"id": "equal-decimal-forms", "case": "boundary",
     "covers": ["contribution-column", "equal-decimal-forms", "non-negative-values", "zero-rate"],
     "oracle": "equal-decimal-forms", "input": B(T(IPRYK, BICIM), m=2, katki="katki"),
     "expected": SONUC(IPRYK + YENI, EK(BICIM, [["11025.00", "1025.00", "0.1025"], ["205.00", "5.00", "0.1025"],
                                                ["0.00", "0.00", "0.0000"], ["0.00", "0.00", "0.0506"]]))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "independent-rounding", "negative-rate"],
     "oracle": "half-up-tie", "input": B(T(IPRY, YARI), m=1, rd=3),
     "expected": SONUC(IPRY + YENI, EK(YARI, [["0.05", "-0.01", "-0.100"], ["2.50", "0.00", "0.013"],
                                              ["1.00", "0.00", "-0.013"], ["15.02", "5.01", "0.500"],
                                              ["2400.01", "400.00", "0.200"]]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-rate", "negative-zero", "zero-rate"],
     "oracle": "negative-zero", "input": B(T(IPRY, EKSI), m=1, rd=1),
     "expected": SONUC(IPRY + YENI, EK(EKSI, [["0.40", "0.00", "0.0"], ["0.00", "0.00", "0.0"],
                                              ["1.00", "0.00", "0.0"], ["1.00", "0.00", "-0.1"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(ADLAR_SUT, ADLAR), m=1, fv=" ", ef="Efektif"),
     "expected": SONUC(ADLAR_SUT + [" ", "faiz", "Efektif"],
                       EK(ADLAR, [["110.00", "10.00", "0.1000"], ["220.00", "20.00", "0.1000"],
                                  ["330.00", "30.00", "0.1000"]]))},
    {"id": "rate-not-percent", "case": "edge", "covers": ["rate-not-percent"], "oracle": "rate-not-percent",
     "input": B(T(IPRY, KAT), m=1),
     "expected": SONUC(IPRY + YENI, EK(KAT, [["46.00", "45.00", "45.0000"], ["400.00", "300.00", "1.0000"]]))},
    # önkoşullar ve şema
    {"id": "compounding-both", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRYM, [["A1", "1000", "0.1", "1", "12"]]), m=12, m_sutun="m")},
    {"id": "compounding-neither", "case": "invalid", "oracle": "sozlesme", "input": B(T(IPRY, TEK))},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRY, TEK), m=1, katki="anapara")},
    {"id": "duplicate-id", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRY, [["M1", "1000", "0.1", "1"], ["M1", "2000", "0.1", "1"]]), m=1)},
    {"id": "id-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRY, [["A1", "1000", "0.1", "1"], ["", "2000", "0.1", "1"]]), m=1)},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRY + ["vade_sonu"], [["A1", "1000", "0.1", "1", "x"]]), m=1)},
    {"id": "contribution-column-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRY, TEK), m=1, katki=None)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(IPRY, TEK), m=1), "rounding": "half_up"}},
]
