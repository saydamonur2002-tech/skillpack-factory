from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "survey-margin-of-error"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Append each category share and its normal-approximation margin of error, in percent and percentage "
            "points, with an optional finite population correction, to the shared table. Use it for survey results.")
GOVDE = (
    "Her satırı bir kategori ve o kategorideki yanıt sayısı olan ortak tabloda her kategorinin payını (yüzde) ve "
    "bu payın hata payını (yüzde puan) hesaplar; `proportion_column` ve `margin_column` adlı iki yeni sütunu bu "
    "sırayla tablonun sonuna ekler. Girdi sütunları, satır sırası ve diğer hücreler değişmez. Kaynak: basit "
    "rastgele örneklemede oran için normal yaklaşımlı hata payı z·√(p(1−p)/n) ve sonlu evren düzeltmesi "
    "√((N−n)/(N−1)).\n\n"
    "Girdi: `table`, `count_column`, `z` (ondalık metin), isteğe bağlı `population` (JSON tam sayısı), "
    "`decimals` (0–8 JSON tam sayısı), `proportion_column`, `margin_column`; başka alan yoktur.\n\n"
    "- z, kullanıcının seçtiği güven düzeyinin kritik değeridir ve > 0 olmalıdır (`\"0\"`, `\"-0\"`, `\"-1.96\"` "
    "geçersiz; JSON sayısı geçersiz). Beceri güven düzeyinden z türetmez.\n"
    "- Sayı hücresi ondalık metin, tam sayı değerli ve ≥ 0 (`12.0` = 12, `-0` sıfır; `12.4`, `-3`, `\"\"`, "
    "`\" 12\"` geçersiz).\n"
    "- `population` (N) 2 ≤ N ≤ 10^32 − 1; verilmezse evren sonsuzdur ve düzeltme uygulanmaz.\n"
    "- n = sayıların toplamı; n = 0 (bütün sayılar 0 ya da satırsız tablo) geçersiz; N verilmişse n > N "
    "geçersiz, n = N geçerli ve bütün hata payları 0.\n"
    "- p = sayı / n kesin kesir. Pay = 100·p, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa); "
    "paylar toplamı 100'den sapabilir, düzeltilmez.\n"
    "- Hata payı M = 100·z·√(p(1−p)/n)·D, D = √((N−n)/(N−1)) (N yoksa D = 1). Q = M² kesin kesirdir; yazılan m, "
    "10^−d katı olan ve (m − h)² ≤ Q < (m + h)² koşulunu sağlayan tek negatif olmayan sayıdır (h = ½·10^−d); tam "
    "yarı yukarı gider. Eşdeğer: T = 4·10^(2d)·Q, r = ⌊√T⌋ (isqrt), k = ⌊(r + 1)/2⌋, m = k·10^−d. Kayan nokta, "
    "Decimal karekökü, kuvvet ya da logaritma kullanılmaz.\n"
    "- İki çıkış değeri tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. "
    "Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç). Sütun adları birebir, harf "
    "duyarlı eşleşir, kırpılmaz; `\" \"` geçerli addır. `count_column` tabloda vardır; `proportion_column` ve "
    "`margin_column` boş değil, birbirinden farklı ve tabloda yoktur. Adı geçmeyen sütunlar denetlenmez, aynen "
    "kopyalanır; aynı kategori adı iki satırda geçse de birleştirilmez. Her satır başlık genişliğindedir; kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: z seçimi, tasarım etkisi, ağırlıklı örneklem, küçük örneklem düzeltmeleri. Sonuç bilimsel ya da "
    "resmî bir sonuç, karar veya tavsiye değildir; yalnız tanımlanan hesaptır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "count_column", "z", "decimals", "proportion_column", "margin_column"],
    "description": "Kategori sayıları tablosu, sayı sütunu, z kritik değeri, isteğe bağlı evren büyüklüğü, kesir "
                   "basamağı ve iki yeni sütun adı.",
    "properties": {
        "table": TABLO, "count_column": SUTUN_ADI,
        "z": {"type": "string", "pattern": ONDALIK},
        "population": {"type": "integer", "minimum": 2},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "proportion_column": SUTUN_ADI, "margin_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["finite-population", "infinite-population"]
SINIRLAR = ["count-cell", "decimals-range", "input-digits-max", "integer-digits-max", "population-range",
            "sample-vs-population", "total-zero", "z-positive"]
UCLAR = ["duplicate-categories", "equal-decimal-forms", "exact-names", "exact-root", "half-up-proportion-tie",
         "half-up-root-tie", "not-a-tie", "shares-not-100", "single-row", "zero-count"]
KAPSAM = {
    "infinite-population": "`population` yok, üç kategori: D = 1, her pay ve hata payı ayrı hesaplanır.",
    "finite-population": "`population` 5000, n = 400: sonlu evren düzeltmesi √(4600/4999) hata payını küçültür.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "population-range": "N = 2 ve büyük N = 8·10^15 geçerli; N = 1 INVALID_INPUT; `\"2500\"` metni şemaya uymaz.",
    "sample-vs-population": "n = N geçerli, bütün hata payları 0; N = n + 1 geçerli ve çok küçük düzeltme çarpanı; "
                            "N = n − 1 (n > N) INVALID_INPUT.",
    "total-zero": "Bütün sayılar 0 ve satırsız tablo INVALID_INPUT; hemen yanı n = 1 geçerli.",
    "z-positive": "z `0.00000001` geçerli; `-0` (sıfır) ve JSON sayısı 1.96 INVALID_INPUT.",
    "count-cell": "Sayı hücresi `12.0` (= 12), `0` ve `-0` geçerli; `12.4`, `-1`, `\" 12\"` INVALID_INPUT.",
    "input-digits-max": "8 kesir basamaklı z ve 32 basamaklı sayı geçerli; 9 kesir basamaklı z INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı hata payı geçerli; 33 basamak (10^32) INVALID_INPUT.",
    "half-up-root-tie": "√Q tam yarı (2.5) yukarı gider; sonlu evrende D = 1/2 ile de tam yarı.",
    "not-a-tie": "√Q yarının çok az altı (2.49999971…) aşağı, çok az üstü (2.50000006…) yukarı gider.",
    "half-up-proportion-tie": "Pay tam yarıda sıfırdan uzağa: 12.125 → `12.13`, 87.875 → `87.88`.",
    "shares-not-100": "Üç eşit kategori: her pay `33.33`, toplam 99.99; düzeltme yapılmaz.",
    "single-row": "Tek satır: p = 1, pay `100.00`, hata payı `0.00`.",
    "zero-count": "Sayısı `0` ya da `-0` olan satırda pay ve hata payı `0.0`; `-0.0` yazılmaz.",
    "duplicate-categories": "Aynı kategori adı iki satırda: birleştirilmez; adı geçmeyen sütunlar aynen kopyalanır.",
    "equal-decimal-forms": "z `01.960`, sayılar `060` ve `040.0` sayısal değerleriyle hesaplanır; hücreler aynen "
                           "kalır.",
    "exact-names": "Harf duyarlı adlar (`Sayi` ≠ `sayi`, `oran` ≠ `Oran`) ve `\" \"` çıkış adı geçerli.",
    "exact-root": "Kök kesin yuvarlanır: 5/√2·10^13 sekiz kesir basamağıyla `35355339059327.37622004`.",
}
ORNEK_GECERLI = "infinite-population"
ORNEK_GECERSIZ = "sample-above-population"
OGRETI = ("Pay her satırın sayısının toplam n'ye kesin oranıdır. Hata payı yüzde puandır ve karesi Q kesin kesir "
          "olarak hesaplanır; yazılan değer, kökü 10^−d basamağında yarıda yukarı yuvarlanmış değerdir ve tam sayı "
          "karekökü (isqrt) ile kayan noktasız bulunur. Sonlu evren düzeltmesi yalnız `population` verildiğinde "
          "uygulanır; n = N ise bütün hata payları sıfırdır.")
KAYNAK = ("Formül: basit rastgele örneklemde oran için normal yaklaşımlı hata payı z·√(p(1−p)/n) ve sonlu evren "
          "düzeltmesi √((N−n)/(N−1)); kamu malı eşdeğer olarak U.S. Census Bureau örneklem doğruluğu belgeleri ve "
          "NIST/SEMATECH e-Handbook of Statistical Methods (sözleşmedeki atıf, bellekten). Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı (kesir, kare karşılaştırması); ayrıca yalnız aritmetik denetimi "
          "için `fractions.Fraction` ve `math.isqrt` ile tanımdaki (m − h)² ≤ Q < (m + h)² eşitsizliği "
          "sınandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda p = sayı / n kesin kesir; pay = 100·p, `half_up`. Hata payı için
Q = 10000·z²·p(1−p)/n·(N−n)/(N−1) (N yoksa son çarpan yok), T = 4·10^(2d)·Q, r = ⌊√T⌋, k = ⌊(r + 1)/2⌋,
m = k·10^−d; her değerde (m − h)² ≤ Q < (m + h)² ayrıca kare alınarak denetlendi (h = ½·10^−d).
Çıkış sütunları her vektörde girdi sütunları, sonra `proportion_column`, sonra `margin_column`.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- "Sonuç 32 tam basamağı aşarsa" yuvarlanmış, yazılacak değere uygulanır (sözleşmedeki desen dışına çıkma).
- `population` üst sınırı 10^32 − 1 vektörle sınanamaz: vectors.json ve girdi şeması JCS ile yazılır ve JCS
  2^53 − 1'i aşan tam sayıyı yazamaz. Bu yüzden şemada yalnız `minimum: 2` vardır, üst sınır beceri kuralıdır;
  sınanan en büyük N 8·10^15'tir.
- `decimals` 2.0 ve `population` 2500.0 geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından 2.0 → 2
  ve 2500.0 → 2500 olur ve girdi geçerli hâle gelir; bu iki durum için vektör yazılmadı.
- n'nin (sayılar toplamının) büyüklüğüne sözleşmede sınır yok; toplamı 32 basamağı aşan vektör yazılmadı.

## infinite-population
z 1.96 (z² = 3.8416), d 2, n = 120 + 50 + 30 = 200, N yok.
A: p = 3/5 → 60.00; p(1−p) = 6/25; Q = 10000·3.8416·0.24/200 = 46.0992 = 28812/625; T = 40000·Q = 1843968;
1357² = 1841449 ≤ 1843968 < 1358² = 1844164 → r = 1357, k = 679 → 6.79 (6.785² = 46.036225 ≤ Q < 6.795²).
B: p = 1/4 → 25.00; p(1−p) = 3/16; Q = 38416·0.1875/200 = 36.015; T = 1440600; r = 1200 (1200² = 1440000,
1201² = 1442401), k = 600 → 6.00.
C: p = 3/20 → 15.00; p(1−p) = 51/400; Q = 38416·0.1275/200 = 24.4902; T = 979608; r = 989 (989² = 978121,
990² = 980100), k = 495 → 4.95.

## finite-population
z 2.576 (z² = 6.635776), d 2, n = 220 + 140 + 40 = 400, N = 5000, D² = 4600/4999.
Evet: p = 11/20 → 55.00; p(1−p) = 99/400; Q = 10000·6.635776·(99/400)/400·4600/4999 = 37.7817…; T = 40000·Q =
7554830976/4999 = 1511268.4…; r = 1229 (1229² = 1510441, 1230² = 1512900), k = 615 → 6.15.
Hayir: p = 7/20 → 35.00; p(1−p) = 91/400; T = 6944339584/4999 = 1389145.7…; r = 1178 (1178² = 1387684,
1179² = 1390041), k = 589 → 5.89.
Bos: p = 1/10 → 10.00; p(1−p) = 9/100; T = 2747211264/4999 = 549552.1…; r = 741 (741² = 549081, 742² = 550564),
k = 371 → 3.71. Düzeltmesiz değerler 6.41, 6.14, 3.86 olurdu.

## population-range
N = 2, sayılar 1, 1: n = 2 = N → D = 0 → pay 50.00, hata payı 0.00 (iki satır).
N = 8·10^15, sayılar 120, 50, 30, z 1.96, d 8: D² = (8·10^15 − 200)/(8·10^15 − 1) = 1 − 199/(8·10^15 − 1);
düzeltmesiz değerler 6.789639166… (A), 6.001249870… (B), 4.948757420… (C); D ≈ 1 − 1.24·10^−14
yalnız 13. anlamlı basamaktan sonrasını değiştirir. T ile: A r = 1357927833 → k = 678963917 → 6.78963917;
B r = 1200249973 → k = 600124987 → 6.00124987; C r = 989751483 → k = 494875742 → 4.94875742.
Paylar 60.00000000, 25.00000000, 15.00000000.
N = 1 (tek satır sayısı 1, n ≤ N ama N < 2) → INVALID_INPUT. `"2500"` (metin) şemaya uymaz → INVALID_INPUT.

## sample-vs-population
Sayılar 60, 40, n = 100, z 1.96, d 2. N = 100: D = 0 → 60.00/0.00, 40.00/0.00.
N = 101: D² = 1/100; Q = 10000·3.8416·0.24/100·1/100 = 0.921984; T = 40000·Q = 36879.36; r = 192
(192² = 36864, 193² = 37249), k = 96 → 0.96 (her iki satır; p(1−p) aynı).
N = 99 (n > N) → INVALID_INPUT.

## total-zero
Bütün sayılar 0 → n = 0 → INVALID_INPUT. Satırsız tablo → INVALID_INPUT.

## z-positive
z 0.00000001, sayılar 2, 2, d 8: p = 1/2, √(p(1−p)/n) = √(1/16) = 1/4; M = 100·10^−8·1/4 = 2.5·10^−7 tam;
Q = 1/16·10^−12; T = 4·10^16·Q = 2500, r = 50, k = 25 → 0.00000025. Pay 50.00000000.
z `-0` (sıfır) → INVALID_INPUT. z JSON sayısı 1.96 → şemaya uymaz → INVALID_INPUT. z 9 kesir basamağı
(`1.959963985`) desene uymaz → INVALID_INPUT.

## count-cell
Sayılar `12.0`, `-0`, `0`, `8` → 12, 0, 0, 8; n = 20, z 1.96, d 2.
12: p = 3/5 → 60.00; Q = 38416·0.24/20 = 460.992; T = 18439680; r = 4294 (4294² = 18438436, 4295² = 18447025),
k = 2147 → 21.47. 8: p = 2/5 → 40.00, aynı p(1−p) → 21.47. `-0` ve `0`: p = 0 → 0.00, 0.00 (`-0.00` değil).
Sayı `12.4`, `-1`, `" 12"` → INVALID_INPUT.

## integer-digits-max
Sayılar 2, 2, d 0: p = 1/2, √(p(1−p)/n) = 1/4, M = 25·z tam (kök tam kare).
z = 3999999999999999999999999999999.96 → M = 25·4·10^30 − 25·0.04 = 10^32 − 1 = 32 dokuz → geçerli; pay 50.
z = 4000000000000000000000000000000 → M = 10^32 (33 basamak) → INVALID_INPUT.

## input-digits-max
Sayı 99999999999999999999999999999999 (32 basamak) ve 0, z 1.96, d 2: n = 10^32 − 1; birinci satır p = 1 →
100.00, 0.00; ikinci satır p = 0 → 0.00, 0.00. z 0.00000001 (8 kesir basamağı) z-positive'de geçerli;
`1.959963985` (9 kesir) INVALID_INPUT.

## decimals-range
decimals 0: half-up-root-tie vektörü (noktasız `50`, `3`). decimals 8: exact-root vektörü. 9 ve -1 şema dışı →
INVALID_INPUT.

## half-up-root-tie
Sayılar 2, 2 → M = 25·z. z 0.1, d 0: M = 2.5 tam yarı; Q = 25/4, T = 4·Q = 25, r = 5, k = 3 → `3` (yukarı);
pay `50`.
Sonlu evren: sayılar 2, 2, N = 5 → D² = 1/4, D = 1/2, M = 12.5·z; z 0.2, d 0 → M = 2.5; Q = 25/4, k = 3 → `3`.

## not-a-tie
Sayılar 1, 1: p = 1/2, n = 2, Q = 10000·z²/8 = 1250·z², d 0, T = 4·Q = 5000·z².
z 0.07071067: z² = 0.0049999988518489; T = 24.9999942…; r = 4, k = 2 → `2` (M = 2.49999971… < 2.5).
z 0.07071068: z² = 0.0050000002661124; T = 25.0000013…; r = 5, k = 3 → `3` (M = 2.50000006… > 2.5).

## half-up-proportion-tie
Sayılar 97, 703, n = 800, z 1.96, d 2. Pay 100·97/800 = 12.125 tam yarı → 12.13; 100·703/800 = 87.875 → 87.88.
p(1−p) = 68191/640000; Q = 38416·68191/640000/800 = 5.1164…; T = 163726591/800 = 204658.2…; r = 452
(452² = 204304, 453² = 205209), k = 226 → 2.26 (iki satır).

## shares-not-100
Sayılar 1, 1, 1, n = 3, z 1.96, d 2. p = 1/3 → 33.333… → 33.33 (üç kez; toplam 99.99, düzeltilmez).
p(1−p) = 2/9; Q = 38416·(2/9)/3 = 76832/27 = 2845.6296…; T = 40000·Q = 113825185.1…; r = 10668
(10668² = 113806224, 10669² = 113827561), k = 5334 → 53.34.

## single-row
Tek satır, sayı 1, z 1.96, d 2: n = 1, p = 1 → 100.00; p(1−p) = 0 → 0.00. n = 1, n = 0 sınırının hemen yanı.

## zero-count
Sayılar 30, 0, -0, 10, n = 40, z 1.96, d 1. 30: p = 3/4 → 75.0; Q = 38416·(3/16)/40 = 180.075; T = 400·Q =
72030; r = 268 (268² = 71824, 269² = 72361), k = 134 → 13.4. 10: p = 1/4 → 25.0, 13.4. `0` ve `-0`: 0.0, 0.0.

## duplicate-categories
Sütunlar bolge, cevap, sayi, not; z 1.645 (z² = 2.706025), d 1; cevap A iki satırda (10 ve 30), B 60; n = 100.
10: p = 1/10 → 10.0; Q = 27060.25·0.09/100 = 24.354225 = 4.935² (kök tam); T = 9741.69, r = 98, k = 49 → 4.9.
30: p = 3/10 → 30.0; Q = 27060.25·0.21/100 = 56.826525; T = 22730.61, r = 150 (150² = 22500, 151² = 22801),
k = 75 → 7.5. 60: p = 3/5 → 60.0; Q = 27060.25·0.24/100 = 64.9446; T = 25977.84, r = 161 (161² = 25921,
162² = 26244), k = 81 → 8.1. A satırları birleştirilmez; bolge ve not hücreleri (`abc`, boş, `x`) aynen.

## equal-decimal-forms
z `01.960` = 1.96; sayılar `060` = 60, `040.0` = 40; n = 100, d 2. p = 3/5 → 60.00; Q = 38416·0.24/100 =
92.1984; T = 3687936; r = 1920 (1920² = 3686400, 1921² = 3690241), k = 960 → 9.60. p = 2/5 → 40.00, 9.60.

## exact-names
Sütunlar cevap, Sayi, sayi, Oran; `count_column` sayi, `proportion_column` oran (tabloda `Oran` var, harf duyarlı
farklı), `margin_column` " ". Sayi sütunundaki `x` ve boş hücre denetlenmez. Sayılar 25, 15, n = 40, z 1.96, d 2.
25: p = 5/8 → 62.50; p(1−p) = 15/64; Q = 38416·(15/64)/40 = 225.09375; T = 9003750; r = 3000 (3000² = 9000000,
3001² = 9006001), k = 1500 → 15.00. 15: p = 3/8 → 37.50, 15.00.
`count_column` "Sayi" yerine "SAYI" → tabloda yok → INVALID_INPUT.

## exact-root
Sayılar 1, 1, n = 2, z 10^12, d 8. Q = 10000·10^24·(1/4)/2 = 1.25·10^27; √Q = 5/√2·10^13 = 2.5·√2·10^13 =
35355339059327.376220042218…; 8 kesir basamağında sonraki basamak 2 → 35355339059327.37622004. T = 4·10^16·Q =
5·10^43; r = 7071067811865475244008 (√2·5·10^21 = 7071067811865475244008.44…), k = 3535533905932737622004.
Pay 50.00000000. Kayan noktalı bir hesap bu kesir basamaklarını veremez.

## invalid
Şema ya da sözleşme ihlalleri (oracle sözleşme): decimals 9 ve -1; population 1, `"2500"`; n > N; bütün sayılar
0; satırsız tablo; sayı `12.4`, `-1`, `" 12"`; z `-0`, z JSON sayısı, 9 kesir basamaklı z; 33 basamaklı hata
payı; `proportion_column` tabloda var; iki çıkış adı aynı; `count_column` harf farkıyla yok; fazladan alan.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CS = ["cevap", "sayi"]
CSO = ["cevap", "sayi", "oran", "hata"]


def M(satirlar, z="1.96", ondalik=2, evren=None, sutunlar=CS, sayi="sayi", oran="oran", hata="hata"):
    girdi = {"table": T(sutunlar, satirlar), "count_column": sayi, "z": z, "decimals": ondalik,
             "proportion_column": oran, "margin_column": hata}
    if evren is not None:
        girdi["population"] = evren
    return girdi


def SONUC(satirlar, sonuclar, sutunlar=CSO):
    return {"table": T(sutunlar, [s + list(r) for s, r in zip(satirlar, sonuclar)])}


def SAYILAR(*sayilar):
    return [[chr(65 + i), s] for i, s in enumerate(sayilar)]


ABC = SAYILAR("120", "50", "30")
YANIT = [["Evet", "220"], ["Hayir", "140"], ["Bos", "40"]]
ALTMIS = [["Evet", "60"], ["Hayir", "40"]]
IKI = SAYILAR("2", "2")
BIR = SAYILAR("1", "1")
N32 = "9" * 32
DUP = [["K", "A", "10", "abc"], ["G", "A", "30", ""], ["K", "B", "60", "x"]]
ADLAR = [["Evet", "x", "25", "?"], ["Hayir", "", "15", "?"]]
VEKTORLER = [
    {"id": "infinite-population", "case": "typical", "covers": ["infinite-population"],
     "oracle": "infinite-population", "input": M(ABC),
     "expected": SONUC(ABC, [("60.00", "6.79"), ("25.00", "6.00"), ("15.00", "4.95")])},
    {"id": "finite-population", "case": "typical", "covers": ["finite-population"], "oracle": "finite-population",
     "input": M(YANIT, z="2.576", evren=5000),
     "expected": SONUC(YANIT, [("55.00", "6.15"), ("35.00", "5.89"), ("10.00", "3.71")])},
    # sınırlar
    {"id": "population-min", "case": "boundary", "covers": ["population-range", "sample-vs-population"],
     "oracle": "population-range", "input": M(BIR, evren=2),
     "expected": SONUC(BIR, [("50.00", "0.00"), ("50.00", "0.00")])},
    {"id": "population-large", "case": "boundary", "covers": ["finite-population", "population-range"],
     "oracle": "population-range", "input": M(ABC, ondalik=8, evren=8000000000000000),
     "expected": SONUC(ABC, [("60.00000000", "6.78963917"), ("25.00000000", "6.00124987"),
                             ("15.00000000", "4.94875742")])},
    {"id": "population-one", "case": "invalid", "covers": ["population-range"], "oracle": "sozlesme",
     "input": M([["Evet", "1"]], evren=1)},
    {"id": "population-string", "case": "invalid", "covers": ["population-range"], "oracle": "sozlesme",
     "input": M(ALTMIS, evren="2500")},
    {"id": "sample-equals-population", "case": "boundary", "covers": ["sample-vs-population"],
     "oracle": "sample-vs-population", "input": M(ALTMIS, evren=100),
     "expected": SONUC(ALTMIS, [("60.00", "0.00"), ("40.00", "0.00")])},
    {"id": "sample-below-population", "case": "boundary", "covers": ["sample-vs-population"],
     "oracle": "sample-vs-population", "input": M(ALTMIS, evren=101),
     "expected": SONUC(ALTMIS, [("60.00", "0.96"), ("40.00", "0.96")])},
    {"id": "sample-above-population", "case": "invalid", "covers": ["sample-vs-population"], "oracle": "sozlesme",
     "input": M(ALTMIS, evren=99)},
    {"id": "total-zero", "case": "invalid", "covers": ["total-zero"], "oracle": "sozlesme",
     "input": M([["Evet", "0"], ["Hayir", "0"]])},
    {"id": "no-rows", "case": "invalid", "covers": ["total-zero"], "oracle": "sozlesme", "input": M([])},
    {"id": "z-tiny", "case": "boundary", "covers": ["input-digits-max", "z-positive"], "oracle": "z-positive",
     "input": M(IKI, z="0.00000001", ondalik=8),
     "expected": SONUC(IKI, [("50.00000000", "0.00000025"), ("50.00000000", "0.00000025")])},
    {"id": "z-negative-zero", "case": "invalid", "covers": ["z-positive"], "oracle": "sozlesme",
     "input": M(ALTMIS, z="-0")},
    {"id": "z-json-number", "case": "invalid", "covers": ["z-positive"], "oracle": "sozlesme",
     "input": M(ALTMIS, z=1.96)},
    {"id": "z-nine-fraction-digits", "case": "invalid", "covers": ["input-digits-max"], "oracle": "sozlesme",
     "input": M(ALTMIS, z="1.959963985")},
    {"id": "count-cell-forms", "case": "boundary", "covers": ["count-cell", "zero-count"], "oracle": "count-cell",
     "input": M(SAYILAR("12.0", "-0", "0", "8")),
     "expected": SONUC(SAYILAR("12.0", "-0", "0", "8"),
                       [("60.00", "21.47"), ("0.00", "0.00"), ("0.00", "0.00"), ("40.00", "21.47")])},
    {"id": "count-fraction", "case": "invalid", "covers": ["count-cell"], "oracle": "sozlesme",
     "input": M([["Evet", "12"], ["Hayir", "12.4"]])},
    {"id": "count-negative", "case": "invalid", "covers": ["count-cell"], "oracle": "sozlesme",
     "input": M([["Evet", "12"], ["Hayir", "-1"]])},
    {"id": "count-leading-space", "case": "invalid", "covers": ["count-cell"], "oracle": "sozlesme",
     "input": M([["Evet", " 12"], ["Hayir", "8"]])},
    {"id": "count-digits-max", "case": "boundary", "covers": ["input-digits-max"], "oracle": "input-digits-max",
     "input": M([["Evet", N32], ["Hayir", "0"]]),
     "expected": SONUC([["Evet", N32], ["Hayir", "0"]], [("100.00", "0.00"), ("0.00", "0.00")])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": M(IKI, z="3999999999999999999999999999999.96", ondalik=0),
     "expected": SONUC(IKI, [("50", N32), ("50", N32)])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": M(IKI, z="4000000000000000000000000000000", ondalik=0)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": M(ALTMIS, ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": M(ALTMIS, ondalik=-1)},
    # uçlar
    {"id": "half-up-root-tie", "case": "edge", "covers": ["decimals-range", "half-up-root-tie"],
     "oracle": "half-up-root-tie", "input": M(IKI, z="0.1", ondalik=0),
     "expected": SONUC(IKI, [("50", "3"), ("50", "3")])},
    {"id": "half-up-root-tie-finite", "case": "edge", "covers": ["finite-population", "half-up-root-tie"],
     "oracle": "half-up-root-tie", "input": M(IKI, z="0.2", ondalik=0, evren=5),
     "expected": SONUC(IKI, [("50", "3"), ("50", "3")])},
    {"id": "not-a-tie-below", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": M(BIR, z="0.07071067", ondalik=0), "expected": SONUC(BIR, [("50", "2"), ("50", "2")])},
    {"id": "not-a-tie-above", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": M(BIR, z="0.07071068", ondalik=0), "expected": SONUC(BIR, [("50", "3"), ("50", "3")])},
    {"id": "half-up-proportion-tie", "case": "edge", "covers": ["half-up-proportion-tie"],
     "oracle": "half-up-proportion-tie", "input": M(SAYILAR("97", "703")),
     "expected": SONUC(SAYILAR("97", "703"), [("12.13", "2.26"), ("87.88", "2.26")])},
    {"id": "shares-not-100", "case": "edge", "covers": ["shares-not-100"], "oracle": "shares-not-100",
     "input": M(SAYILAR("1", "1", "1")),
     "expected": SONUC(SAYILAR("1", "1", "1"), [("33.33", "53.34")] * 3)},
    {"id": "single-row", "case": "edge", "covers": ["single-row", "total-zero"], "oracle": "single-row",
     "input": M([["Evet", "1"]]), "expected": SONUC([["Evet", "1"]], [("100.00", "0.00")])},
    {"id": "zero-count", "case": "edge", "covers": ["zero-count"], "oracle": "zero-count",
     "input": M(SAYILAR("30", "0", "-0", "10"), ondalik=1),
     "expected": SONUC(SAYILAR("30", "0", "-0", "10"),
                       [("75.0", "13.4"), ("0.0", "0.0"), ("0.0", "0.0"), ("25.0", "13.4")])},
    {"id": "duplicate-categories", "case": "edge", "covers": ["duplicate-categories"],
     "oracle": "duplicate-categories",
     "input": M(DUP, z="1.645", ondalik=1, sutunlar=["bolge", "cevap", "sayi", "not"]),
     "expected": SONUC(DUP, [("10.0", "4.9"), ("30.0", "7.5"), ("60.0", "8.1")],
                       ["bolge", "cevap", "sayi", "not", "oran", "hata"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": M([["Evet", "060"], ["Hayir", "040.0"]], z="01.960"),
     "expected": SONUC([["Evet", "060"], ["Hayir", "040.0"]], [("60.00", "9.60"), ("40.00", "9.60")])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": M(ADLAR, sutunlar=["cevap", "Sayi", "sayi", "Oran"], hata=" "),
     "expected": SONUC(ADLAR, [("62.50", "15.00"), ("37.50", "15.00")], ["cevap", "Sayi", "sayi", "Oran", "oran", " "])},
    {"id": "count-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": M(ADLAR, sutunlar=["cevap", "Sayi", "sayi", "Oran"], sayi="SAYI")},
    {"id": "exact-root", "case": "edge", "covers": ["decimals-range", "exact-root"], "oracle": "exact-root",
     "input": M(BIR, z="1000000000000", ondalik=8),
     "expected": SONUC(BIR, [("50.00000000", "35355339059327.37622004")] * 2)},
    # adlar ve şema
    {"id": "proportion-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": M(ALTMIS, oran="cevap")},
    {"id": "output-names-equal", "case": "invalid", "oracle": "sozlesme",
     "input": M(ALTMIS, oran="yuzde", hata="yuzde")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**M(ALTMIS), "confidence": "0.95"}},
]
