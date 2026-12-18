from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "unearned-premium"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split each policy premium into unearned and earned parts by the daily pro rata method from start, end "
            "and valuation dates, appending term days, unexpired days, unearned and earned as four new columns.")
GOVDE = (
    "Her satırda (poliçede) başlangıç, bitiş ve değerleme tarihinden süre gününü (T) ve kalan günü (K) bulur, primi "
    "gün esasıyla (günlük oransal yöntem) kazanılmamış ve kazanılmış parçalara ayırır ve `term_days_column`, "
    "`unexpired_days_column`, `unearned_column`, `earned_column` adlı dört yeni sütunu bu sırayla tablonun sonuna "
    "ekler. Diğer sütunlar, girdi hücreleri ve satır sırası değişmez. Bu beceri aktüer görüşü, rezerv yeterlilik "
    "raporu, yasal karşılık hesabı ya da hukuki görüş değildir; yalnız verilen tarihler ve primle aritmetik yapar.\n\n"
    "Girdi: `table`, `id_column`, `start_column`, `end_column`, `premium_column`, `valuation_date` (tarih metni; "
    "bütün satırlar için tek), `term_days_column`, `unexpired_days_column`, `unearned_column`, `earned_column`, "
    "`decimals` (0–8 JSON tam sayısı); bütün alanlar zorunlu, başka alan yok, `null` verilmez. `valuation_date`, "
    "`decimals` ve bütün adlar satır olmasa da doğrulanır.\n\n"
    "- Adlar boş olmayan metindir; kırpılmaz, harf duyarlı birebir eşleşir; yalnız boşluktan oluşan ad geçerlidir. "
    "Dört girdi sütunu tabloda vardır ve birbirinden farklıdır; dört yeni sütun tabloda yoktur ve birbirinden "
    "farklıdır.\n"
    "- Kimlik hücresi boş olamaz, kırpılmaz; kimlikler birebir dizgi eşitliğiyle birbirinden farklıdır; kimlik "
    "hesaba katılmaz.\n"
    "- Tarih: `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`, takvimde var olan gün (proleptik Gregoryen), `0001-01-01`–"
    "`9999-12-31`. Bitiş başlangıçtan kesin sonradır. Değerleme tarihi için sıra koşulu yoktur.\n"
    "- Prim: `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır), değer ≥ 0; prim × 10^`decimals` "
    "değerce tam sayı olmalıdır (`decimals` 0 iken `1200.00` geçerli, `1200.40` geçersiz).\n"
    "- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır.\n\n"
    "Hesap (kesin kesir, kayan nokta yok): T = bitiş − başlangıç (takvim gün farkı); K = min(max(bitiş − değerleme, "
    "0), T). Başlangıç günü kapsamda, bitiş günü dışında; değerleme günü kazanılmamış sayılır. U = prim × K / T, "
    "`decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) ile tek adımda yuvarlanır (U_y); kazanılmış "
    "E = prim − U_y, ayrıca yuvarlanmaz, böylece U_y + E = prim. Ara yuvarlama yoktur.\n\n"
    "Çıkış: T ve K ondalıksız tam sayı metni; kazanılmamış ve kazanılmış tam `decimals` kesir basamağıyla "
    "(`decimals` 0 ise nokta yok), negatif sıfır yazılmaz. Satırsız tablo: dört sütun adı eklenir, `rows` boş. "
    "Kurala uymayan tek bir alan ya da hücre bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: 1/24 ve 1/8 yöntemleri, 365 ya da 360 günlük sabit yıl, komisyon ve gider indirimi, devam eden "
    "riskler karşılığı, reasürans payı, döviz ve kur çevrimi.")
_TARIH = {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "start_column", "end_column", "premium_column", "valuation_date",
                 "term_days_column", "unexpired_days_column", "unearned_column", "earned_column", "decimals"],
    "description": "Poliçe tablosu, kimlik, başlangıç, bitiş ve prim sütunlarının adları, tek değerleme tarihi, dört "
                   "yeni sütun adı ve tutarların kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "start_column": SUTUN_ADI, "end_column": SUTUN_ADI,
        "premium_column": SUTUN_ADI, "valuation_date": _TARIH,
        "term_days_column": SUTUN_ADI, "unexpired_days_column": SUTUN_ADI, "unearned_column": SUTUN_ADI,
        "earned_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["valuation-after-end", "valuation-before-start", "valuation-within-term"]
SINIRLAR = ["date-range", "decimals-range", "end-after-start", "fraction-digits-max", "leap-day", "no-rows",
            "premium-integer-digits", "premium-non-negative", "premium-precision", "valuation-at-end",
            "valuation-at-start"]
UCLAR = ["earned-from-rounded", "equal-decimal-forms", "exact-ids", "exact-names", "half-up-tie", "leap-year-term",
         "not-a-tie", "unchecked-columns"]
KAPSAM = {
    "valuation-within-term": "Değerleme süre içinde: K = bitiş − değerleme, prim oransal bölünür.",
    "valuation-before-start": "Değerleme başlangıçtan önce: bitiş − değerleme > T, K = T'ye kırpılır, bütün prim "
                              "kazanılmamış.",
    "valuation-after-end": "Değerleme bitişten sonra: bitiş − değerleme < 0, K = 0'a kırpılır, bütün prim kazanılmış.",
    "valuation-at-start": "Değerleme tam başlangıçta K = T; bir gün önce yine K = T (kırpılır); bir gün sonra "
                          "K = T − 1.",
    "valuation-at-end": "Değerleme tam bitişte K = 0; bir gün önce K = 1; bir gün sonra K = 0 (kırpılır).",
    "end-after-start": "Bir günlük poliçe (T = 1) geçerli; bitiş başlangıçla aynı gün ya da önce INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 (satırsız tabloda da) ve -1 INVALID_INPUT.",
    "premium-precision": "Prim × 10^`decimals` değerce tam: `decimals` 0 ile `100.00`, 1 ile `12.30` geçerli; "
                         "`1200.40` (0) ve `12.34` (1) INVALID_INPUT.",
    "premium-non-negative": "Prim `0`, `-0`, `-0.00` ve hemen üstü `0.01` geçerli; `-0.01` INVALID_INPUT.",
    "premium-integer-digits": "32 tam basamaklı prim geçerli ve kesin bölünür; 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı prim `decimals` 8 ile kesin bölünür; 9 kesir basamağı INVALID_INPUT.",
    "date-range": "`0001-01-01` ve `9999-12-31` geçerli (T = 3652058); `0000-12-31` INVALID_INPUT.",
    "leap-day": "`2000-02-29`, `2024-02-29` ve değerleme `2028-02-29` geçerli; `1900-02-29` hücrede ve "
                "`2026-02-29` değerlemede (satırsız tabloda da) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört yeni sütun adı, `rows` boş; geçersiz değerleme, `decimals` ve tabloda var "
               "olan yeni sütun adı satırsız tabloda da INVALID_INPUT.",
    "half-up-tie": "Kazanılmamış tam yarıda sıfırdan uzağa: 1.5 → 2, 0.025 → 0.03, 50.005 → 50.01, 0.05 → 0.1.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan değerler en yakına: 2/401 = 0.0049875… → 0.00, 2/399 = "
                 "0.0050125… → 0.01; 1000/3 ve 2000/3.",
    "earned-from-rounded": "Kazanılmış, yuvarlanmış kazanılmamıştan çıkarılır: 0.05 primde U 0.03, E 0.02 "
                           "(kesin E 0.025 ayrıca yuvarlansaydı toplam 0.06 olurdu).",
    "leap-year-term": "29 şubatı içeren süre 366 ya da 1096 gün; 2100 ve 1900 artık yıl değil.",
    "exact-names": "Sütun adları harf duyarlı (`Prim` ≠ `prim`, `Police` ≠ `police`); yalnız boşluktan oluşan "
                   "girdi ve yeni sütun adı geçerli; `PRIM` tabloda yok → INVALID_INPUT.",
    "exact-ids": "`P1`, `p1`, `P1 `, ` `, `Ç` ve `C` + birleşen çengel ayrı kimliklerdir; yinelenen `P1` ve boş "
                 "kimlik INVALID_INPUT.",
    "equal-decimal-forms": "`0730`, `1200.0000`, `000.50`, `-0.0`, `00` sayısal değeriyle bölünür; prim hücreleri "
                           "aynen kalır.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `abc` gibi hücreler denetlenmez ve aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "end-same-day"
OGRETI = ("Süre günü bitiş ile başlangıcın takvim gün farkıdır: başlangıç günü kapsamda, bitiş günü dışında. Kalan "
          "gün bitiş ile değerleme arasındaki farktır ve 0 ile süre günü arasına kırpılır; değerleme günü "
          "kazanılmamış sayılır. Kazanılmamış prim = prim × kalan gün / süre günü, kesin hesaplanır ve yalnız bir kez "
          "`half_up` ile yuvarlanır; kazanılmış prim, primden yuvarlanmış kazanılmamış çıkarılarak bulunur, böylece "
          "iki parça primi tam verir. Prim, `decimals` basamağa tam oturmalıdır.")
KAYNAK = ("Gün esaslı oransal kazanılmamış prim tanımı genel sigorta muhasebesi aritmetiğidir (kazanılmamış = prim × "
          "kalan gün / süre günü); kazanılmış ile kazanılmamış ilişkisi için kamu malı başvuru 26 U.S.C. §832(b)(4). "
          "Tanım kendi sözlerimizle yazıldı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (takvim gün "
          "farkları ay uzunluklarıyla sayılarak); yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` ve "
          "`datetime.date` hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin üç elle hesaplanmış örneği, "
          "hesapları yeniden yapılarak vektör olarak alındı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda T = bitiş − başlangıç (takvim gün farkı), K = min(max(bitiş − değerleme, 0), T),
U = prim × K / T kesin, `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır (U_y),
E = prim − U_y. Gün farkları ay uzunlukları toplanarak sayıldı (ocak 31, şubat 28 ya da artık yılda 29, mart 31,
nisan 30, mayıs 31, haziran 30, temmuz 31, ağustos 31, eylül 30, ekim 31, kasım 30, aralık 31). Yeni sütunlar en
sona: süre günü, kalan gün, kazanılmamış, kazanılmış.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü); 1'den küçük tutarlar baştaki sıfırla
  (`0.66`) yazılır, sözleşme örneklerindeki `0.00` gibi.
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not
  edildi.
- Tarih ve prim desenlerinin `$` çapasının sondaki satır sonunu (`"2026-01-01\\n"`) kabul edip etmediği
  sözleşmede açık değildir; bu nokta için vektör yazılmadı.
- `N9` = 32 dokuz (99999999999999999999999999999999).

## contract-example-1
Sözleşme Örnek 1; hesap yeniden yapıldı. Değerleme 2026-06-30, decimals 2. `sube` denetlenmez.
P1: T = 2026-01-01→2027-01-01 = 365 (2026 artık değil). Bitiş − değerleme = 30 haziran 1 + temmuz–aralık
(31+31+30+31+30+31 = 184) = 185 → K 185. U = 1200 × 185 / 365 = 222000 / 365 = 608.219178… → 608.22;
E = 1200.00 − 608.22 = 591.78.
P2: T = 2026-09-01→2027-09-01 = 365. Bitiş − değerleme = 185 + (ocak–ağustos 2027: 31+28+31+30+31+30+31+31 =
243) = 428 > 365 → K 365. U = 730 → 730.00; E 0.00.
P3: T = 2025-03-01→2026-03-01 = 365 (şubat 2026 28). Bitiş − değerleme = −(mart 31 + nisan 30 + mayıs 31 +
haziran 29) = −121 → K 0. U 0.00; E 480.40.

## within-term
Değerleme 2026-12-31, decimals 2. `acente` denetlenmez.
W1: 2026-07-01→2027-07-01: T 365. K = 31 aralık 1 + ocak–haziran 2027 (31+28+31+30+31+30 = 181) = 182.
U = 3650 × 182 / 365 = 10 × 182 = 1820 → 1820.00; E = 3650.00 − 1820.00 = 1830.00.
W2: 2026-10-15→2027-04-15: T = ekim 17 (15–31) + 30 + 31 + 31 + 28 + 31 + nisan 14 = 182.
K = 1 + 31 + 28 + 31 + 14 = 105. U = 1000 × 105 / 182 = 105000 / 182 = 576.923076… (182 × 576 = 104832,
kalan 168) → 576.92; E = 1000 − 576.92 = 423.08.
W3: 2026-12-30→2027-01-02: T 3, K 2. U = 0.99 × 2 / 3 = 0.66 (kesin) → 0.66; E 0.33.
W4: 2026-01-01→2027-01-01: T 365, K = 2027-01-01 − 2026-12-31 = 1. U = 100.10 / 365 = 0.274246… → 0.27;
E = 100.10 − 0.27 = 99.83.

## contract-example-2
Sözleşme Örnek 2; hesap yeniden yapıldı. Değerleme 2026-03-31, decimals 0.
A1: 2023-04-01→2026-04-01: 2023-04-01→2024-04-01 366 (29 şubat 2024 içeride) + 365 + 365 = 1096. K = 1.
U = 1000 / 1096 = 0.912408… → 1; E 999.
A2: T 2, K 1. U = 3 / 2 = 1.5 tam yarı → 2; E = 3 − 2 = 1 (kesin E 1.5 ayrıca yuvarlansaydı 2, toplam 4).
A3: 2026-01-31→2026-03-31: T = şubat 28 + mart 31 = 59; değerleme tam bitişte K 0 → U 0; E 59.
A4: 2026-03-31→2026-07-01: T = 1 + 30 + 31 + 30 = 92; değerleme tam başlangıçta K = 92 = T → U 100;
E = 100.00 − 100 = 0. Prim `100.00` decimals 0 ile geçerli (değeri tam) ve hücre aynen kalır.

## no-rows
Örnek 1'in isteği `rows` boş: dokuz sütun adı, `rows` []. Satırsızken değerleme `2026-02-29`, decimals 9 ve
tabloda var olan `earned_column` (`prim`) → INVALID_INPUT.

## valuation-at-start
Değerleme 2026-05-10, decimals 2, her prim 100.00, her T 10.
S1 2026-05-10→2026-05-20: tam başlangıçta, K = 10 = T → 100.00 / 0.00.
S2 2026-05-11→2026-05-21: bir gün önce, bitiş − değerleme = 11 > 10 → K 10 → 100.00 / 0.00.
S3 2026-05-09→2026-05-19: bir gün sonra, K 9 → 90.00 / 10.00.

## valuation-at-end
Değerleme 2026-05-10, decimals 2, her prim 100.00, her T 10 (30 nisan + 9 mayıs = 10).
E1 2026-04-30→2026-05-10: tam bitişte K 0 → 0.00 / 100.00.
E2 2026-05-01→2026-05-11: bir gün önce K 1 → 10.00 / 90.00.
E3 2026-04-29→2026-05-09: bir gün sonra −1 → K 0 → 0.00 / 100.00.

## end-after-start
Değerleme 2026-06-02, decimals 0. T = 1 her satırda.
D1 2026-06-01→2026-06-02 prim 5: tam bitişte K 0 → 0 / 5. D2 2026-06-02→2026-06-03 prim 7: tam başlangıçta
K 1 → 7 / 0. D3 2026-12-31→2027-01-01 prim 9: değerleme önce, K 1'e kırpılır → 9 / 0.
Bitiş 2026-06-01 (D1'de başlangıçla aynı gün) ve 2026-05-31 (önce) → INVALID_INPUT.

## decimals-eight
Değerleme 2026-01-02, decimals 8.
R1 2026-01-01→2026-01-04: T 3, K 2. U = 2/3 = 0.66666666|66… → 0.66666667; E = 1 − 0.66666667 = 0.33333333.
R2 2026-01-02→2026-01-05: tam başlangıçta K 3 → 1.00000000 / 0.00000000.
R3 2025-12-31→2026-01-03: T 3, K 1. U = 1/3 → 0.33333333; E 0.66666667.
R4 2026-01-01→2026-01-03 prim 0.00000003: T 2, K 1. U = 0.000000015, 9. basamakta tam yarı → 0.00000002;
E = 0.00000003 − 0.00000002 = 0.00000001.
R5 2026-01-01→2026-01-08 prim 0.99999999: T 7, K 6. U = 5.99999994 / 7 = 0.85714284|857… → 9. basamak 8 →
0.85714285; E = 0.99999999 − 0.85714285 = 0.14285714.
decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT.

## premium-precision
Değerleme 2026-01-02, decimals 1.
P1 2026-01-01→2026-01-05 prim 12.30 (değerce 12.3, decimals 1'e tam): T 4, K 3. U = 36.9 / 4 = 9.225 →
1 basamak: 9.2 (sonraki basamak 2); E = 12.3 − 9.2 = 3.1.
P2 2026-01-01→2026-01-03 prim 0.1: T 2, K 1. U = 0.05 tam yarı → 0.1; E = 0.0.
P3 2026-01-01→2026-01-05 prim 7: T 4, K 3. U = 21 / 4 = 5.25 tam yarı → 5.3; E = 1.7.
`1200.40` decimals 0 ile (1200.4 tam değil) ve `12.34` decimals 1 ile (123.4 tam değil) → INVALID_INPUT.

## premium-zero
Değerleme 2026-03-01, decimals 2, her satır 2026-01-01→2027-01-01: T 365, K = mart–aralık (31+30+31+30+31+31+30+
31+30+31) = 306.
Prim 0, -0, -0.00 → U 0 → 0.00, E 0.00 (negatif sıfır yok). Prim 0.01 → 0.01 × 306 / 365 = 0.0083835… → 0.01;
E 0.00. Prim -0.01 → INVALID_INPUT.

## premium-integer-digits
Değerleme 2026-01-02, decimals 0.
I1 2026-01-01→2026-01-04 prim N9: T 3, K 2. N9 / 3 = 32 üç; × 2 = 32 altı (66666666666666666666666666666666),
kesin; E = N9 − U = 32 üç (33333333333333333333333333333333).
I2 2025-12-31→2026-01-03 prim 9 × 10^31 (90000000000000000000000000000000): T 3, K 1 → U = 3 × 10^31
(30000000000000000000000000000000); E = 6 × 10^31 (60000000000000000000000000000000).
33 basamaklı prim 10^32 desene uymaz → INVALID_INPUT. 9 kesir basamaklı `0.000000001` → INVALID_INPUT.

## date-range
Değerleme 5000-01-01, decimals 0.
G1 0001-01-01→9999-12-31: T = 9998 tam yıl (0001–9998) + 9999 yılı 364 gün. 0001–9998 artık yıl sayısı:
⌊9998/4⌋ − ⌊9998/100⌋ + ⌊9998/400⌋ = 2499 − 99 + 24 = 2424 → 9998 × 365 + 2424 = 3649270 + 2424 = 3651694;
+ 364 = 3652058. K = 9999-12-31 − 5000-01-01: 5000–9998 yılları 4999 yıl, artık yıl sayısı (5000–9998)
= (2499 − 99 + 24) − (⌊4999/4⌋ − ⌊4999/100⌋ + ⌊4999/400⌋ = 1249 − 49 + 12 = 1212) = 1212; 4999 × 365 + 1212 =
1824635 + 1212 = 1825847; + 364 = 1826211. Prim = T = 3652058 → U = K = 1826211 (kesin); E = 3652058 − 1826211 =
1825847.
G2 9999-12-30→9999-12-31 prim 1: T 1, değerleme önce → K 1 → 1 / 0.
G3 0001-01-01→0001-01-02 prim 1: T 1, değerleme sonra → K 0 → 0 / 1.
`0000-12-31` desene uyar ama aralık dışı → INVALID_INPUT.

## leap-days
Değerleme 2028-02-29 (artık yıl, geçerli), decimals 2.
L1 2028-02-28→2028-03-01 prim 1.00: T 2 (28 ve 29 şubat), K 1 → 0.50 / 0.50.
L2 2027-03-01→2028-03-01 prim 366.00: T 366 (29 şubat 2028 içeride), K 1 → 1.00 / 365.00.
L3 2100-02-28→2100-03-01 prim 7.77: 2100 artık değil, T 1; değerleme önce → K 1 → 7.77 / 0.00.
L4 2000-02-29→2001-02-28 prim 100: 2000 artık (400'e bölünür), 29 şubat 2000 geçerli; T = 1 (→ 2000-03-01) +
365 (→ 2001-03-01) − 1 = 365; değerleme sonra → K 0 → 0.00 / 100.00.
L5 1900-02-28→1900-03-01 prim 2: 1900 artık değil, T 1; K 0 → 0.00 / 2.00.
`1900-02-29` hücrede ve `2026-02-29` değerlemede → INVALID_INPUT.

## half-up-tie
Değerleme 2026-01-02, decimals 2.
H1 2026-01-01→2026-01-03 prim 0.05: T 2, K 1 → 0.025 → 0.03; E = 0.05 − 0.03 = 0.02 (kesin E 0.025 ayrıca
yuvarlansaydı 0.03, toplam 0.06 olurdu).
H2 aynı tarihler prim 2.25 → 1.125 → 1.13; E 1.12. H3 prim 100.01 → 50.005 → 50.01; E 50.00.
H4 2026-01-01→2026-01-09 prim 0.20: T 8, değerleme 2026-01-02 → K 7. U = 0.20 × 7 / 8 = 0.175 → tam yarı →
0.18; E = 0.02.

## not-a-tie
Değerleme 2026-07-01, decimals 2.
N1 2026-06-30→2026-07-03 prim 1000: T 3, K 2 → 666.666… → 666.67; E 333.33.
N2 2026-06-29→2026-07-02 prim 1000: T 3, K 1 → 333.333… → 333.33; E 666.67.
N3 2025-05-28→2026-07-03 prim 1.00: T = 2025-05-28→2025-07-03 (3 + 30 + 3 = 36) + 2025-07-03→2026-07-03 (365) =
401; K 2. U = 2 / 401 = 0.0049875… < 0.005 → 0.00; E 1.00.
N4 2025-05-30→2026-07-03 prim 1.00: T = 34 + 365 = 399; K 2. U = 2 / 399 = 0.0050125… > 0.005 → 0.01; E 0.99.

## exact-names
Sütunlar ` ` (tek boşluk; kimlik), `Police`, `bas`, `bit`, `Prim`, `prim`. Prim sütunu `prim`; `Police` ve
`Prim` adı geçmediği için denetlenmez (`Police` hücreleri aynı, `Prim` hücreleri `abc` ve boş). Yeni sütunlar
`T`, `t`, `  ` (iki boşluk), `police` (tablodaki `Police`'ten farklı). Değerleme 2026-01-02, decimals 0.
X1 2026-01-01→2026-01-03 prim 4: T 2, K 1 → 2 / 2. X2 2026-01-01→2026-01-05 prim 8: T 4, K 3 → 6 / 2.
`premium_column` `PRIM` tabloda yok → INVALID_INPUT.

## exact-ids
Kimlikler `P1`, `p1`, `P1 `, ` `, `Ç` (U+00C7), `C` + U+0327: birebir dizgi olarak hepsi farklı. Her satır
2026-01-01→2026-01-03 prim 2, değerleme 2026-01-02, decimals 0: T 2, K 1 → 1 / 1.
İki satırda `P1` ve boş kimlik → INVALID_INPUT.

## equal-decimal-forms
Değerleme 2026-01-02, decimals 2, her satır 2026-01-01→2026-01-03 (T 2, K 1).
`0730` = 730 → 365.00 / 365.00. `1200.0000` = 1200 (decimals 2'ye tam) → 600.00 / 600.00. `000.50` = 0.5 →
0.25 / 0.25. `-0.0` = 0 → 0.00 / 0.00. `00` = 0 → 0.00 / 0.00. Prim hücreleri aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
YENI = ["sure_gun", "kalan_gun", "kazanilmamis", "kazanilmis"]
C4 = ["no", "bas", "bit", "prim"]


def B(tablo, degerleme, ondalik, ad=("no", "bas", "bit", "prim"), yeni=tuple(YENI)):
    return {"table": tablo, "id_column": ad[0], "start_column": ad[1], "end_column": ad[2], "premium_column": ad[3],
            "valuation_date": degerleme, "term_days_column": yeni[0], "unexpired_days_column": yeni[1],
            "unearned_column": yeni[2], "earned_column": yeni[3], "decimals": ondalik}


def SONUC(sutunlar, satirlar, ekler, yeni=tuple(YENI)):
    return {"table": T(sutunlar + list(yeni), [s + list(e) for s, e in zip(satirlar, ekler)])}


ORNEK1_C = ["police", "baslangic", "bitis", "prim", "sube"]
ORNEK1_R = [["P1", "2026-01-01", "2027-01-01", "1200.00", "A"], ["P2", "2026-09-01", "2027-09-01", "730", "B"],
            ["P3", "2025-03-01", "2026-03-01", "480.40", ""]]
ORNEK1_AD = ("police", "baslangic", "bitis", "prim")
ORNEK2_R = [["A1", "2023-04-01", "2026-04-01", "1000"], ["A2", "2026-03-30", "2026-04-01", "3"],
            ["A3", "2026-01-31", "2026-03-31", "59"], ["A4", "2026-03-31", "2026-07-01", "100.00"]]
WC = ["police", "baslangic", "bitis", "prim", "acente"]
WR = [["W1", "2026-07-01", "2027-07-01", "3650.00", "X"], ["W2", "2026-10-15", "2027-04-15", "1000", ""],
      ["W3", "2026-12-30", "2027-01-02", "0.99", "Y"], ["W4", "2026-01-01", "2027-01-01", "100.10", "Z"]]
BAS_R = [["S1", "2026-05-10", "2026-05-20", "100.00"], ["S2", "2026-05-11", "2026-05-21", "100.00"],
         ["S3", "2026-05-09", "2026-05-19", "100.00"]]
BIT_R = [["E1", "2026-04-30", "2026-05-10", "100.00"], ["E2", "2026-05-01", "2026-05-11", "100.00"],
         ["E3", "2026-04-29", "2026-05-09", "100.00"]]
GUN_R = [["D1", "2026-06-01", "2026-06-02", "5"], ["D2", "2026-06-02", "2026-06-03", "7"],
         ["D3", "2026-12-31", "2027-01-01", "9"]]
SEKIZ_R = [["R1", "2026-01-01", "2026-01-04", "1"], ["R2", "2026-01-02", "2026-01-05", "1"],
           ["R3", "2025-12-31", "2026-01-03", "1"], ["R4", "2026-01-01", "2026-01-03", "0.00000003"],
           ["R5", "2026-01-01", "2026-01-08", "0.99999999"]]
KES_R = [["P1", "2026-01-01", "2026-01-05", "12.30"], ["P2", "2026-01-01", "2026-01-03", "0.1"],
         ["P3", "2026-01-01", "2026-01-05", "7"]]
SIFIR_R = [[k, "2026-01-01", "2027-01-01", p] for k, p in (("Z1", "0"), ("Z2", "-0"), ("Z3", "-0.00"), ("Z4", "0.01"))]
N9 = "9" * 32
BUYUK_R = [["I1", "2026-01-01", "2026-01-04", N9], ["I2", "2025-12-31", "2026-01-03", "9" + "0" * 31]]
ARALIK_R = [["G1", "0001-01-01", "9999-12-31", "3652058"], ["G2", "9999-12-30", "9999-12-31", "1"],
            ["G3", "0001-01-01", "0001-01-02", "1"]]
ARTIK_R = [["L1", "2028-02-28", "2028-03-01", "1.00"], ["L2", "2027-03-01", "2028-03-01", "366.00"],
           ["L3", "2100-02-28", "2100-03-01", "7.77"], ["L4", "2000-02-29", "2001-02-28", "100"],
           ["L5", "1900-02-28", "1900-03-01", "2"]]
YARI_R = [["H1", "2026-01-01", "2026-01-03", "0.05"], ["H2", "2026-01-01", "2026-01-03", "2.25"],
          ["H3", "2026-01-01", "2026-01-03", "100.01"], ["H4", "2026-01-01", "2026-01-09", "0.20"]]
YAKIN_R = [["N1", "2026-06-30", "2026-07-03", "1000"], ["N2", "2026-06-29", "2026-07-02", "1000"],
           ["N3", "2025-05-28", "2026-07-03", "1.00"], ["N4", "2025-05-30", "2026-07-03", "1.00"]]
AD_C = [" ", "Police", "bas", "bit", "Prim", "prim"]
AD_R = [["A", "dup", "2026-01-01", "2026-01-03", "abc", "4"], ["B", "dup", "2026-01-01", "2026-01-05", "", "8"]]
AD_YENI = ("T", "t", "  ", "police")
KIM_R = [[k, "2026-01-01", "2026-01-03", "2"] for k in ("P1", "p1", "P1 ", " ", "\u00c7", "C\u0327")]
BICIM_R = [[k, "2026-01-01", "2026-01-03", p] for k, p in
           (("F1", "0730"), ("F2", "1200.0000"), ("F3", "000.50"), ("F4", "-0.0"), ("F5", "00"))]


def TEK(bas, bit, prim, kimlik="K1"):
    return T(C4, [[kimlik, bas, bit, prim]])


GECERLI_TEK = TEK("2026-01-01", "2026-01-03", "2")

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["unchecked-columns", "valuation-after-end", "valuation-before-start", "valuation-within-term"],
     "oracle": "contract-example-1",
     "input": B(T(ORNEK1_C, ORNEK1_R), "2026-06-30", 2, ORNEK1_AD),
     "expected": SONUC(ORNEK1_C, ORNEK1_R, [("365", "185", "608.22", "591.78"), ("365", "365", "730.00", "0.00"),
                                            ("365", "0", "0.00", "480.40")])},
    {"id": "within-term", "case": "typical", "covers": ["unchecked-columns", "valuation-within-term"],
     "oracle": "within-term",
     "input": B(T(WC, WR), "2026-12-31", 2, ORNEK1_AD),
     "expected": SONUC(WC, WR, [("365", "182", "1820.00", "1830.00"), ("182", "105", "576.92", "423.08"),
                                ("3", "2", "0.66", "0.33"), ("365", "1", "0.27", "99.83")])},
    {"id": "contract-example-2", "case": "edge",
     "covers": ["decimals-range", "earned-from-rounded", "equal-decimal-forms", "half-up-tie", "leap-year-term",
                "premium-precision", "valuation-at-end", "valuation-at-start"],
     "oracle": "contract-example-2",
     "input": B(T(C4, ORNEK2_R), "2026-03-31", 0, yeni=("T", "K", "U", "E")),
     "expected": SONUC(C4, ORNEK2_R, [("1096", "1", "1", "999"), ("2", "1", "2", "1"), ("59", "0", "0", "59"),
                                      ("92", "92", "100", "0")], yeni=("T", "K", "U", "E"))},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(ORNEK1_C, []), "2026-06-30", 2, ORNEK1_AD), "expected": SONUC(ORNEK1_C, [], [])},
    {"id": "valuation-at-start", "case": "boundary", "covers": ["valuation-at-start", "valuation-before-start"],
     "oracle": "valuation-at-start", "input": B(T(C4, BAS_R), "2026-05-10", 2),
     "expected": SONUC(C4, BAS_R, [("10", "10", "100.00", "0.00"), ("10", "10", "100.00", "0.00"),
                                   ("10", "9", "90.00", "10.00")])},
    {"id": "valuation-at-end", "case": "boundary", "covers": ["valuation-after-end", "valuation-at-end"],
     "oracle": "valuation-at-end", "input": B(T(C4, BIT_R), "2026-05-10", 2),
     "expected": SONUC(C4, BIT_R, [("10", "0", "0.00", "100.00"), ("10", "1", "10.00", "90.00"),
                                   ("10", "0", "0.00", "100.00")])},
    {"id": "term-one-day", "case": "boundary", "covers": ["end-after-start"], "oracle": "end-after-start",
     "input": B(T(C4, GUN_R), "2026-06-02", 0),
     "expected": SONUC(C4, GUN_R, [("1", "0", "0", "5"), ("1", "1", "7", "0"), ("1", "1", "9", "0")])},
    {"id": "end-same-day", "case": "invalid", "covers": ["end-after-start"], "oracle": "sozlesme",
     "input": B(TEK("2026-06-01", "2026-06-01", "5"), "2026-06-02", 0)},
    {"id": "end-before-start", "case": "invalid", "covers": ["end-after-start"], "oracle": "sozlesme",
     "input": B(TEK("2026-06-01", "2026-05-31", "5"), "2026-06-02", 0)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-eight", "input": B(T(C4, SEKIZ_R), "2026-01-02", 8),
     "expected": SONUC(C4, SEKIZ_R, [("3", "2", "0.66666667", "0.33333333"), ("3", "3", "1.00000000", "0.00000000"),
                                     ("3", "1", "0.33333333", "0.66666667"), ("2", "1", "0.00000002", "0.00000001"),
                                     ("7", "6", "0.85714285", "0.14285714")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(C4, []), "2026-01-02", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GECERLI_TEK, "2026-01-02", -1)},
    {"id": "premium-precision", "case": "boundary", "covers": ["half-up-tie", "premium-precision"],
     "oracle": "premium-precision", "input": B(T(C4, KES_R), "2026-01-02", 1),
     "expected": SONUC(C4, KES_R, [("4", "3", "9.2", "3.1"), ("2", "1", "0.1", "0.0"), ("4", "3", "5.3", "1.7")])},
    {"id": "premium-precision-over-zero", "case": "invalid", "covers": ["premium-precision"], "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-01-03", "1200.40"), "2026-01-02", 0)},
    {"id": "premium-precision-over-one", "case": "invalid", "covers": ["premium-precision"], "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-01-03", "12.34"), "2026-01-02", 1)},
    {"id": "premium-zero", "case": "boundary", "covers": ["premium-non-negative"], "oracle": "premium-zero",
     "input": B(T(C4, SIFIR_R), "2026-03-01", 2),
     "expected": SONUC(C4, SIFIR_R, [("365", "306", "0.00", "0.00")] * 3 + [("365", "306", "0.01", "0.00")])},
    {"id": "premium-negative", "case": "invalid", "covers": ["premium-non-negative"], "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-01-03", "-0.01"), "2026-01-02", 2)},
    {"id": "premium-integer-digits", "case": "boundary", "covers": ["premium-integer-digits"],
     "oracle": "premium-integer-digits", "input": B(T(C4, BUYUK_R), "2026-01-02", 0),
     "expected": SONUC(C4, BUYUK_R, [("3", "2", "6" * 32, "3" * 32), ("3", "1", "3" + "0" * 31, "6" + "0" * 31)])},
    {"id": "premium-integer-over", "case": "invalid", "covers": ["premium-integer-digits"], "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-01-03", "1" + "0" * 32), "2026-01-02", 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-01-03", "0.000000001"), "2026-01-02", 8)},
    {"id": "date-range", "case": "boundary", "covers": ["date-range"], "oracle": "date-range",
     "input": B(T(C4, ARALIK_R), "5000-01-01", 0),
     "expected": SONUC(C4, ARALIK_R, [("3652058", "1826211", "1826211", "1825847"), ("1", "1", "1", "0"),
                                      ("1", "0", "0", "1")])},
    {"id": "date-year-zero", "case": "invalid", "covers": ["date-range"], "oracle": "sozlesme",
     "input": B(TEK("0000-12-31", "0001-01-02", "1"), "2026-01-02", 0)},
    {"id": "leap-days", "case": "boundary", "covers": ["leap-day", "leap-year-term"], "oracle": "leap-days",
     "input": B(T(C4, ARTIK_R), "2028-02-29", 2),
     "expected": SONUC(C4, ARTIK_R, [("2", "1", "0.50", "0.50"), ("366", "1", "1.00", "365.00"),
                                     ("1", "1", "7.77", "0.00"), ("365", "0", "0.00", "100.00"),
                                     ("1", "0", "0.00", "2.00")])},
    {"id": "leap-day-cell-1900", "case": "invalid", "covers": ["leap-day"], "oracle": "sozlesme",
     "input": B(TEK("1900-02-29", "1900-03-02", "1"), "2026-01-02", 0)},
    {"id": "leap-day-valuation-no-rows", "case": "invalid", "covers": ["leap-day", "no-rows"], "oracle": "sozlesme",
     "input": B(T(C4, []), "2026-02-29", 2)},
    {"id": "new-column-exists-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK1_C, []), "2026-06-30", 2, ORNEK1_AD, ("sure_gun", "kalan_gun", "kazanilmamis", "prim"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["earned-from-rounded", "half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(C4, YARI_R), "2026-01-02", 2),
     "expected": SONUC(C4, YARI_R, [("2", "1", "0.03", "0.02"), ("2", "1", "1.13", "1.12"),
                                    ("2", "1", "50.01", "50.00"), ("8", "7", "0.18", "0.02")])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(C4, YAKIN_R), "2026-07-01", 2),
     "expected": SONUC(C4, YAKIN_R, [("3", "2", "666.67", "333.33"), ("3", "1", "333.33", "666.67"),
                                     ("401", "2", "0.00", "1.00"), ("399", "2", "0.01", "0.99")])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": B(T(AD_C, AD_R), "2026-01-02", 0, (" ", "bas", "bit", "prim"), AD_YENI),
     "expected": SONUC(AD_C, AD_R, [("2", "1", "2", "2"), ("4", "3", "6", "2")], AD_YENI)},
    {"id": "premium-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(AD_C, AD_R), "2026-01-02", 0, (" ", "bas", "bit", "PRIM"), AD_YENI)},
    {"id": "exact-ids", "case": "edge", "covers": ["exact-ids"], "oracle": "exact-ids",
     "input": B(T(C4, KIM_R), "2026-01-02", 0),
     "expected": SONUC(C4, KIM_R, [("2", "1", "1", "1")] * 6)},
    {"id": "duplicate-id", "case": "invalid", "covers": ["exact-ids"], "oracle": "sozlesme",
     "input": B(T(C4, [["P1", "2026-01-01", "2026-01-03", "2"], ["P1", "2026-01-01", "2026-01-05", "4"]]),
                "2026-01-02", 0)},
    {"id": "empty-id", "case": "invalid", "covers": ["exact-ids"], "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-01-03", "2", ""), "2026-01-02", 0)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(C4, BICIM_R), "2026-01-02", 2),
     "expected": SONUC(C4, BICIM_R, [("2", "1", "365.00", "365.00"), ("2", "1", "600.00", "600.00"),
                                     ("2", "1", "0.25", "0.25"), ("2", "1", "0.00", "0.00"),
                                     ("2", "1", "0.00", "0.00")])},
    # önkoşullar ve şema
    {"id": "date-single-digit", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-1-3", "2"), "2026-01-02", 0)},
    {"id": "premium-comma", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK("2026-01-01", "2026-01-03", "1,5"), "2026-01-02", 1)},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(GECERLI_TEK, "2026-01-02", 0, yeni=("sure_gun", "kalan_gun", "tutar", "tutar"))},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(GECERLI_TEK, "2026-01-02", 0, ("no", "bas", "bas", "prim"))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(GECERLI_TEK, "2026-01-02", 0), "method": "1/24"}},
    {"id": "missing-valuation", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(GECERLI_TEK, "2026-01-02", 0).items() if k != "valuation_date"}},
]
