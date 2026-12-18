from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pert-estimate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the PERT three-point expected duration (o + 4m + p) / 6 and standard deviation (p - o) / 6, "
            "optionally the variance, exactly per row and append them rounded half-up as new table columns.")
GOVDE = (
    "Her satırda iyimser (o), olası (m) ve kötümser (p) sürelerden PERT beklenen süresini te = (o + 4m + p) / 6 ve "
    "standart sapmasını σ = (p − o) / 6 hesaplar; istenirse varyansı σ² = (p − o)² / 36 da hesaplar. Sonuçlar "
    "sırasıyla `expected_column`, `stdev_column` ve verilmişse `variance_column` adlarıyla tablonun sonuna eklenir. "
    "Girdi sütunları, hücreleri ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `optimistic_column`, `most_likely_column`, `pessimistic_column`, `expected_column`, "
    "`stdev_column`, `variance_column`, `decimals` (0–8 JSON tam sayısı); `variance_column` isteğe bağlıdır, "
    "diğerleri zorunludur; başka alan yoktur.\n\n"
    "- Bir satır = bir görev. Birim girdideki birimdir; birim dönüşümü yoktur.\n"
    "- o, m, p hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır) ve "
    "≥ 0. Her satırda sayısal değerce o ≤ m ≤ p zorunludur (eşitlik kabul). Boş hücre, yalnız boşluklu hücre ve "
    "metin olmayan hücre geçersizdir.\n"
    "- Hesap kesin kesirle yapılır; kayan nokta yoktur. Varyans kesin kesirden hesaplanır, yuvarlanmış σ'nın "
    "karesi alınmaz.\n"
    "- Her sonuç ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır ve "
    "tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). `-0` hiçbir zaman yazılmaz. "
    "Yuvarlanmış bir sonuç 32 tam basamağı aşarsa bütün girdi geçersizdir.\n"
    "- `decimals` satır olmasa da doğrulanır. Satırsız tablo: yalnız yeni sütun adları eklenir.\n"
    "- Sütun adları birebir dizgi eşitliğiyle, harf duyarlı eşleşir; kırpma yoktur. İstekteki her ad yalnız "
    "U+0020, sekme, U+000A ya da U+000D karakterlerinden oluşamaz. Üç girdi sütunu birbirinden farklıdır ve "
    "tabloda vardır; çıktı sütunları birbirinden farklıdır ve tabloda yoktur.\n"
    "- Adı geçmeyen sütunların hücreleri denetlenmez ve olduğu gibi taşınır.\n\n"
    "Kapsam dışı: toplam satırı, proje ya da kritik yol toplamı, olasılık ve güven aralığı, görevler arası "
    "bağımlılık. Çıktı bir süre taahhüdü, sözleşme taahhüdü ya da performans değerlendirmesi değildir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "optimistic_column", "most_likely_column", "pessimistic_column", "expected_column",
                 "stdev_column", "decimals"],
    "description": "Tablo, iyimser, olası ve kötümser süre sütunlarının adları, eklenecek beklenen süre, standart "
                   "sapma ve isteğe bağlı varyans sütunlarının adları ve kesir basamağı.",
    "properties": {
        "table": TABLO, "optimistic_column": SUTUN_ADI, "most_likely_column": SUTUN_ADI,
        "pessimistic_column": SUTUN_ADI, "expected_column": SUTUN_ADI, "stdev_column": SUTUN_ADI,
        "variance_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-variance", "without-variance"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "non-negative",
            "order-equality", "variance-digits-max"]
UCLAR = ["equal-decimal-forms", "half-up-tie", "name-matching", "negative-zero", "not-a-tie",
         "untouched-columns", "variance-from-exact"]
KAPSAM = {
    "without-variance": "`variance_column` verilmez: yalnız beklenen süre ve standart sapma eklenir.",
    "with-variance": "`variance_column` verilir: üçüncü sütun olarak varyans eklenir (sözleşme Örnek 4 ve 3 "
                     "kesir basamağı).",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, `true` ve satırsız tabloda `\"2\"` "
                      "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamaklı hücre INVALID_INPUT.",
    "integer-digits-max": "32 dokuzlu süreler geçerli; yuvarlamayla 10^32 olan beklenen süre INVALID_INPUT.",
    "variance-digits-max": "p − o = 59999999999999999 iken varyans 32 tam basamakla geçerli; p − o = 6·10^16 "
                           "iken varyans 10^32 olur, INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni adlar eklenir (varyanslı ve varyanssız); çıkış adı tabloda varsa ya "
               "da `decimals` metinse INVALID_INPUT.",
    "non-negative": "`0` ve `-0` süreler geçerli; `-0.00000001` INVALID_INPUT.",
    "order-equality": "o = m, m = p ve o = m = p geçerli; o m'yi 0.00000001 aşarsa (ikinci satırda) ya da m p'yi "
                      "0.00000001 aşarsa INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.05 → 1.1, 0.005 → 0.01, 1.515 → 1.52, 0.05 → 0.1.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (0.004999998…, 0.005000001…) ve 1/3, 5/6 en "
                 "yakına.",
    "variance-from-exact": "σ 0.665 ve 2.235 tam yarıdadır: varyans yuvarlanmış σ'nın karesinden (0.45, 5.02) "
                           "değil kesin değerden (0.44, 5.00) yuvarlanır.",
    "negative-zero": "`-0`, `-0.0` hücreli satırlarda sonuçlar `0.00`, `-0.00` yazılmaz.",
    "equal-decimal-forms": "`02.0`, `003`, `010.00` gibi yazımlar ve dizgi sırası sayısal sıradan farklı olan "
                           "`9.5`/`010` değerce karşılaştırılır; hücreler olduğu gibi kalır.",
    "name-matching": "`iyimser ` (sonda boşluk) birebir eşleşir; tabloda `beklenen` varken `Beklenen` çıkış adı "
                     "geçerli; `Olasi` ile `olasi` eşleşmez; yalnız boşluk/sekme/satır sonu adlar ve yinelenen "
                     "adlar INVALID_INPUT.",
    "untouched-columns": "Adı geçmeyen `not` sütunundaki `\"\"`, `abc`, ` ` hücreleri denetlenmez ve aynen "
                         "taşınır.",
}
ORNEK_GECERLI = "typical-days"
ORNEK_GECERSIZ = "order-m-above-p"
OGRETI = ("PERT üç nokta tahmini her görevi kendi başına ele alır: te = (o + 4m + p) / 6, σ = (p − o) / 6. Hesap "
          "kesin kesirle yapılır ve yalnız sonda bir kez yuvarlanır; varyans yuvarlanmış σ'dan değil kesin kesirden "
          "gelir. o ≤ m ≤ p sırası bozuk tek bir satır bütün girdiyi geçersiz kılar.")
KAYNAK = ("Formüller: PERT üç nokta tahmini, te = (o + 4m + p) / 6, σ = (p − o) / 6 (Malcolm, Roseboom, Clark, "
          "Fazar 1959, Operations Research; sözleşmedeki atıf, bellekten, doğrulanmadı). Beklenen değerler beceri "
          "koşusundan önce elle (pay toplamı, 6'ya bölme, yarımla karşılaştırma) hesaplandı; ayrıca yalnız aritmetik "
          "denetimi için `fractions.Fraction` ile kesin değer ve yarım farkı karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce pay toplamı S = o + 4m + p ve fark D = p − o kesin olarak; te = S/6, σ = D/6, σ² = D²/36.
Sonra `decimals` basamağında kesilen kısım yarıyla karşılaştırılır; tam yarıda sıfırdan uzağa (`half_up`).
Bütün değerler ≥ 0 olduğundan işaret yalnız `-0` yazımında rol oynar.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir; yeni sütunlar sırasıyla beklenen, sapma, (varyans) olarak en sona eklenir.
- "Yuvarlanmış bir sonuç 32 tam basamağı aşarsa" yazılacak, yuvarlanmış değere uygulanır (sözleşme metni).
- σ = 0 olan satırlar yalnız `decimals` 2 ile sınandı (`0.00`); sözleşmedeki "`0.00` biçiminde" ifadesi başka
  `decimals` değerinde belirsiz kaldığından o durum sınanmadı.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığında `2.0` → `2` olur ve
  girdi geçerli hâle gelir; bu yüzden vektör olarak yazılmadı.

## without-variance
Sütunlar gorev, iyimser, olasi, kotumser, not; decimals 2. not sütunu denetlenmez (`temel`, `""`, `abc`, ` `).
A: o 2, m 4, p 6 → S = 2 + 16 + 6 = 24 → te 4 → 4.00; D = 4 → σ = 0.6666… → 0.67.
B: o 1, m 3, p 8 → S = 1 + 12 + 8 = 21 → 3.5 → 3.50; D = 7 → 1.1666… → 1.17.
C: o 0.5, m 1, p 2 → S = 0.5 + 4 + 2 = 6.5 → 1.08333… → 1.08; D = 1.5 → 0.25 → 0.25.
D: o 10, m 12, p 20 → S = 10 + 48 + 20 = 78 → 13 → 13.00; D = 10 → 1.6666… → 1.67.

## with-variance
Sözleşme Örnek 4, decimals 2: GT-6 o 3, m 6, p 15 → S 42 → 7.00; D 12 → 2.00; D² = 144 → /36 = 4 → 4.00.
GT-7 o 0, m 1, p 4 → S 8 → 1.3333… → 1.33; D 4 → 0.6666… → 0.67; 16/36 = 0.4444… → 0.44.
decimals 3 (sütunlar is, o, m, p; çıkış te, sd, var):
K1 o 1, m 2, p 9 → S = 18 → 3.000; D 8 → 1.33333… → 1.333; 64/36 = 1.77777… → 1.778.
K2 o 4, m 5, p 5 → S = 29 → 4.833333… → 4.833; D 1 → 0.166666… → 0.167; 1/36 = 0.027777… → 0.028.
K3 o 0, m 0, p 12 → S 12 → 2.000; D 12 → 2.000; 144/36 = 4 → 4.000.

## decimals-range
decimals 0 (nokta yok), varyanssız:
GT-4 o 2, m 2, p 11 → S 21 → 3.5 → 4; D 9 → 1.5 → 2 (sözleşme Örnek 3).
o 1, m 2, p 4 → S 13 → 2.1666… → 2; D 3 → 0.5 → 1 (tam yarı).
o 0, m 1, p 3 → S 7 → 1.1666… → 1; D 3 → 0.5 → 1.
o 3, m 4, p 8 → S 27 → 4.5 → 5; D 5 → 0.8333… → 1.
decimals 8, varyanslı:
o 0, m 1, p 2 → S 6 → 1.00000000; D 2 → 0.33333333|33… → 0.33333333; 4/36 = 1/9 = 0.11111111|11… → 0.11111111.
o 1, m 2, p 5 → S 14 → 2.33333333|33… → 2.33333333; D 4 → 0.66666666|66… → 0.66666667;
16/36 = 4/9 = 0.44444444|44… → 0.44444444.
o 0, m 0, p 1 → S 1 → 0.16666666|66… → 0.16666667; σ aynı → 0.16666667; 1/36 = 0.02777777|77… → 0.02777778.
decimals 9 ve `true` şemada geçersiz → INVALID_INPUT. Satırsız tabloda `"decimals":"2"` → INVALID_INPUT
(sözleşme Örnek 7).

## fraction-digits-max
decimals 8.
o 0.00000001, m 0.00000002, p 0.00000009 → S = 0.00000001 + 0.00000008 + 0.00000009 = 0.00000018 → /6 =
0.00000003; D = 0.00000008 → 0.0000000133… → 0.00000001.
o 1.12345678, m 2.5, p 3.87654322 → S = 1.12345678 + 10 + 3.87654322 = 15 → 2.50000000; D = 2.75308644 →
/6 = 0.45884774 (6 × 0.45884774 = 2.75308644, kalan yok).
p 0.000000009 (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. decimals 2, varyanssız.
o = m = p = N → te = 6N/6 = N → N.00; D 0 → 0.00.
o 0, m 0, p N → te = N/6 = 16666666666666666666666666666666.5 → .50 (iki basamakta kesin); σ aynı → .50.
decimals 8: o N.9999999, m = p = N.99999999 → S = 6·N.99999999 − 0.00000009 → te = N.99999999 − 0.000000015 =
N.999999975 → 8. basamakta tam yarı → N.99999998; D = 0.00000009 → σ 0.000000015 → tam yarı → 0.00000002.
Dışı: o = m = p = N.99999999, decimals 2 → te = N.99999999 → yukarı yuvarlanır → 10^32 (33 basamak) →
INVALID_INPUT.

## variance-digits-max
decimals 2, varyanslı. o 0, m 0, p 59999999999999999 (= 6·10^16 − 1).
te = p/6 = 9999999999999999.8333… → 9999999999999999.83; σ aynı → 9999999999999999.83.
σ² = (6·10^16 − 1)² / 36 = (36·10^32 − 12·10^16 + 1)/36 = 10^32 − 10^16/3 + 1/36
= 99999999999999996666666666666666.6666… + 0.02777… = 99999999999999996666666666666666.69444… →
99999999999999996666666666666666.69 (32 tam basamak, geçerli).
Dışı: p = 60000000000000000 → σ² = 36·10^32/36 = 10^32 → 33 basamak → INVALID_INPUT.

## no-rows
Sütunlar gorev, iyimser, olasi, kotumser, rows [] → çıkış sütunlarına beklenen, sapma eklenir (sözleşme Örnek 6);
variance_column varyans verilirse beklenen, sapma, varyans eklenir; satır yok.
Satırsız tabloda expected_column `gorev` (tabloda var) → INVALID_INPUT; decimals `"2"` → INVALID_INPUT.

## non-negative
decimals 2, varyanslı.
o 0, m 0, p 6 → S 6 → 1.00; D 6 → 1.00; 36/36 → 1.00.
o -0, m 0, p 0.6 → S 0.6 → 0.1 → 0.10; D 0.6 → 0.10; 0.36/36 = 0.01 → 0.01.
o 0, m -0, p 0 → hepsi 0 → 0.00, 0.00, 0.00.
o -0.00000001 → INVALID_INPUT.

## order-equality
decimals 2.
o 2 = m 2, p 5 → S 15 → 2.5 → 2.50; D 3 → 0.5 → 0.50.
o 1, m 4 = p 4 → S 21 → 3.5 → 3.50; D 3 → 0.50.
o = m = p = 3 → 3.00; σ 0 → 0.00.
İkinci satırda o 2.00000001 > m 2 → INVALID_INPUT. m 5 > p 4.99999999 → INVALID_INPUT.

## half-up-tie
decimals 1: GT-3 o 1.5, m 2, p 4 → S 13.5 → 2.25 → 2.3; D 2.5 → 0.41666… → 0.4 (sözleşme Örnek 2).
o 1, m 1, p 1.3 → S = 1 + 4 + 1.3 = 6.3 → 1.05 → tam yarı → 1.1; D 0.3 → 0.05 → tam yarı → 0.1.
decimals 2, varyanslı:
o 0, m 0, p 0.03 → te 0.005 → 0.01; σ 0.005 → 0.01; σ² = 0.0009/36 = 0.000025 → 0.00.
o 1, m 1.5, p 2.09 → S = 1 + 6 + 2.09 = 9.09 → 1.515 → tam yarı → 1.52; D 1.09 → 0.181666… → 0.18;
1.1881/36 = 0.0330027… → 0.03.

## not-a-tie
decimals 2.
o 0, m 0, p 0.02999999 → te = σ = 0.004999998333… → yarının altında → 0.00 ve 0.00.
o 0, m 0, p 0.03000001 → te = σ = 0.005000001666… → yarının üstünde → 0.01 ve 0.01.
o 1, m 2, p 3 → S 12 → 2.00; D 2 → 0.3333… → 0.33.
o 0, m 1, p 5 → S 9 → 1.5 → 1.50; D 5 → 0.8333… → 0.83.

## variance-from-exact
decimals 2, varyanslı.
o 0, m 1, p 3.99 → S 7.99 → 1.331666… → 1.33; D 3.99 → σ 0.665 → tam yarı → 0.67;
σ² = 15.9201/36 = 0.442225 → 0.44 (0.67² = 0.4489 → 0.45 olurdu).
o 1, m 5, p 14.41 → S = 1 + 20 + 14.41 = 35.41 → 5.901666… → 5.90; D 13.41 → σ 2.235 → 2.24;
σ² = 179.8281/36 = 4.995225 → 5.00 (2.24² = 5.0176 → 5.02 olurdu).
GT-7 o 0, m 1, p 4 → 1.33, 0.67, 0.44 (sözleşme Örnek 4).

## negative-zero
decimals 2, varyanslı.
o = m = p = -0 → 0.00, 0.00, 0.00.
o -0.0, m -0, p 3 → S 3 → 0.5 → 0.50; D 3 → 0.50; 9/36 = 0.25 → 0.25.
o -0, m 0.00, p 0.0 → 0.00, 0.00, 0.00.

## equal-decimal-forms
decimals 2.
o 02.0, m 003, p 4.000 → S = 2 + 12 + 4 = 18 → 3.00; D 2 → 0.33.
o -0.0, m 0.50, p 001 → S = 0 + 2 + 1 = 3 → 0.5 → 0.50; D 1 → 0.1666… → 0.17.
o 10, m 010.00, p 10.0 → S 60 → 10.00; σ 0 → 0.00.
o 9.5, m 010, p 10.0 → dizgi olarak "9.5" > "010" ama değerce 9.5 ≤ 10 ≤ 10 → geçerli; S = 9.5 + 40 + 10 = 59.5 →
9.91666… → 9.92; D 0.5 → 0.08333… → 0.08.
o 2, m 10, p 100 → S 142 → 23.666… → 23.67; D 98 → 16.333… → 16.33.

## name-matching
Tablo gorev, `iyimser ` (sonda boşluk), Olasi, kotumser, beklenen; istek `iyimser `, Olasi, kotumser, çıkış
Beklenen ve ` sapma`; decimals 2. Satır N1: o 1, m 2, p 3 → S 12 → 2.00; D 2 → 0.33; beklenen hücresi `x` aynen.
Çıkış sütunları: gorev, `iyimser `, Olasi, kotumser, beklenen, Beklenen, ` sapma`.
Geçersizler: tabloda `olasi` varken `Olasi` istenir; çıkış adı ` \\t`; tabloda var olan `\\r\\n` adlı sütun girdi
olarak istenir; iyimser ve olası aynı ad; sapma ve varyans aynı ad.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
G = ["gorev", "iyimser", "olasi", "kotumser"]
GB = G + ["beklenen", "sapma"]
GBV = GB + ["varyans"]


def B(satirlar, ondalik, varyans=None, sutunlar=None, **ek):
    istek = {"table": T(sutunlar or G, satirlar), "optimistic_column": "iyimser", "most_likely_column": "olasi",
             "pessimistic_column": "kotumser", "expected_column": "beklenen", "stdev_column": "sapma",
             "decimals": ondalik}
    if varyans:
        istek["variance_column"] = varyans
    istek.update(ek)
    return istek


S = lambda ad, o, m, p: [ad, o, m, p]  # noqa: E731
N = "9" * 32
GUNLER = [["A", "2", "4", "6", "temel"], ["B", "1", "3", "8", ""], ["C", "0.5", "1", "2", "abc"],
          ["D", "10", "12", "20", " "]]
GTV = [S("GT-6", "3", "6", "15"), S("GT-7", "0", "1", "4")]
K = [["K1", "1", "2", "9"], ["K2", "4", "5", "5"], ["K3", "0", "0", "12"]]
D0 = [S("GT-4", "2", "2", "11"), S("R2", "1", "2", "4"), S("R3", "0", "1", "3"), S("R4", "3", "4", "8")]
D8 = [S("E1", "0", "1", "2"), S("E2", "1", "2", "5"), S("E3", "0", "0", "1")]
F8 = [S("F1", "0.00000001", "0.00000002", "0.00000009"), S("F2", "1.12345678", "2.5", "3.87654322")]
IM = [S("M1", N, N, N), S("M2", "0", "0", N)]
IMF = [S("M3", N + ".9999999", N + ".99999999", N + ".99999999")]
VM = [S("V1", "0", "0", "59999999999999999")]
NN = [S("Z1", "0", "0", "6"), S("Z2", "-0", "0", "0.6"), S("Z3", "0", "-0", "0")]
OE = [S("O1", "2", "2", "5"), S("O2", "1", "4", "4"), S("O3", "3", "3", "3")]
HU1 = [S("GT-3", "1.5", "2", "4"), S("H2", "1", "1", "1.3")]
HU2 = [S("H3", "0", "0", "0.03"), S("H4", "1", "1.5", "2.09")]
NT = [S("Y1", "0", "0", "0.02999999"), S("Y2", "0", "0", "0.03000001"), S("Y3", "1", "2", "3"),
      S("Y4", "0", "1", "5")]
VE = [S("W1", "0", "1", "3.99"), S("W2", "1", "5", "14.41"), S("GT-7", "0", "1", "4")]
NZ = [S("Q1", "-0", "-0", "-0"), S("Q2", "-0.0", "-0", "3"), S("Q3", "-0", "0.00", "0.0")]
EF = [S("P1", "02.0", "003", "4.000"), S("P2", "-0.0", "0.50", "001"), S("P3", "10", "010.00", "10.0"),
      S("P4", "9.5", "010", "10.0"), S("P5", "2", "10", "100")]
AD_SUT = ["gorev", "iyimser ", "Olasi", "kotumser", "beklenen"]
VEKTORLER = [
    # bölümler
    {"id": "typical-days", "case": "typical", "covers": ["untouched-columns", "without-variance"],
     "oracle": "without-variance", "input": B(GUNLER, 2, sutunlar=G + ["not"]),
     "expected": SONUC(G + ["not", "beklenen", "sapma"],
                       EK(GUNLER, [("4.00", "0.67"), ("3.50", "1.17"), ("1.08", "0.25"), ("13.00", "1.67")]))},
    {"id": "with-variance-contract", "case": "typical", "covers": ["variance-from-exact", "with-variance"],
     "oracle": "with-variance", "input": B(GTV, 2, "varyans"),
     "expected": SONUC(GBV, EK(GTV, [("7.00", "2.00", "4.00"), ("1.33", "0.67", "0.44")]))},
    {"id": "with-variance-three-digits", "case": "typical", "covers": ["with-variance"], "oracle": "with-variance",
     "input": {"table": T(["is", "o", "m", "p"], K), "optimistic_column": "o", "most_likely_column": "m",
               "pessimistic_column": "p", "expected_column": "te", "stdev_column": "sd", "variance_column": "var",
               "decimals": 3},
     "expected": SONUC(["is", "o", "m", "p", "te", "sd", "var"],
                       EK(K, [("3.000", "1.333", "1.778"), ("4.833", "0.167", "0.028"),
                              ("2.000", "2.000", "4.000")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(D0, 0),
     "expected": SONUC(GB, EK(D0, [("4", "2"), ("2", "1"), ("1", "1"), ("5", "1")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "with-variance"],
     "oracle": "decimals-range", "input": B(D8, 8, "varyans"),
     "expected": SONUC(GBV, EK(D8, [("1.00000000", "0.33333333", "0.11111111"),
                                    ("2.33333333", "0.66666667", "0.44444444"),
                                    ("0.16666667", "0.16666667", "0.02777778")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3")], 9)},
    {"id": "decimals-bool", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3")], True)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(F8, 8),
     "expected": SONUC(GB, EK(F8, [("0.00000003", "0.00000001"), ("2.50000000", "0.45884774")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B([S("T1", "0", "0", "0.000000009")], 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(IM, 2),
     "expected": SONUC(GB, EK(IM, [(N + ".00", "0.00"),
                                   ("1" + "6" * 31 + ".50", "1" + "6" * 31 + ".50")]))},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(IMF, 8),
     "expected": SONUC(GB, EK(IMF, [(N + ".99999998", "0.00000002")]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B([S("M4", N + ".99999999", N + ".99999999", N + ".99999999")], 2)},
    {"id": "variance-digits-max", "case": "boundary", "covers": ["variance-digits-max", "with-variance"],
     "oracle": "variance-digits-max", "input": B(VM, 2, "varyans"),
     "expected": SONUC(GBV, EK(VM, [("9999999999999999.83", "9999999999999999.83",
                                     "99999999999999996666666666666666.69")]))},
    {"id": "variance-digits-over", "case": "invalid", "covers": ["variance-digits-max"], "oracle": "sozlesme",
     "input": B([S("V2", "0", "0", "60000000000000000")], 2, "varyans")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows", "without-variance"], "oracle": "no-rows",
     "input": B([], 2), "expected": SONUC(GB, [])},
    {"id": "no-rows-variance", "case": "boundary", "covers": ["no-rows", "with-variance"], "oracle": "no-rows",
     "input": B([], 2, "varyans"), "expected": SONUC(GBV, [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B([], 2, expected_column="gorev")},
    {"id": "no-rows-decimals-string", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": B([], "2")},
    {"id": "non-negative", "case": "boundary", "covers": ["negative-zero", "non-negative"],
     "oracle": "non-negative", "input": B(NN, 2, "varyans"),
     "expected": SONUC(GBV, EK(NN, [("1.00", "1.00", "1.00"), ("0.10", "0.10", "0.01"),
                                    ("0.00", "0.00", "0.00")]))},
    {"id": "negative-cell", "case": "invalid", "covers": ["non-negative"], "oracle": "sozlesme",
     "input": B([S("T1", "-0.00000001", "0", "1")], 2)},
    {"id": "order-equality", "case": "boundary", "covers": ["order-equality"], "oracle": "order-equality",
     "input": B(OE, 2), "expected": SONUC(GB, EK(OE, [("2.50", "0.50"), ("3.50", "0.50"), ("3.00", "0.00")]))},
    {"id": "order-o-above-m", "case": "invalid", "covers": ["order-equality"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3"), S("T2", "2.00000001", "2", "5")], 2)},
    {"id": "order-m-above-p", "case": "invalid", "covers": ["order-equality"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "5", "4.99999999")], 2)},
    # uçlar
    {"id": "half-up-tie-one", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(HU1, 1), "expected": SONUC(GB, EK(HU1, [("2.3", "0.4"), ("1.1", "0.1")]))},
    {"id": "half-up-tie-two", "case": "edge", "covers": ["half-up-tie", "with-variance"], "oracle": "half-up-tie",
     "input": B(HU2, 2, "varyans"),
     "expected": SONUC(GBV, EK(HU2, [("0.01", "0.01", "0.00"), ("1.52", "0.18", "0.03")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie", "input": B(NT, 2),
     "expected": SONUC(GB, EK(NT, [("0.00", "0.00"), ("0.01", "0.01"), ("2.00", "0.33"), ("1.50", "0.83")]))},
    {"id": "variance-from-exact", "case": "edge", "covers": ["variance-from-exact", "with-variance"],
     "oracle": "variance-from-exact", "input": B(VE, 2, "varyans"),
     "expected": SONUC(GBV, EK(VE, [("1.33", "0.67", "0.44"), ("5.90", "2.24", "5.00"),
                                    ("1.33", "0.67", "0.44")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(NZ, 2, "varyans"),
     "expected": SONUC(GBV, EK(NZ, [("0.00", "0.00", "0.00"), ("0.50", "0.50", "0.25"),
                                    ("0.00", "0.00", "0.00")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": B(EF, 2),
     "expected": SONUC(GB, EK(EF, [("3.00", "0.33"), ("0.50", "0.17"), ("10.00", "0.00"), ("9.92", "0.08"),
                                   ("23.67", "16.33")]))},
    {"id": "name-exact", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": {"table": T(AD_SUT, [["N1", "1", "2", "3", "x"]]), "optimistic_column": "iyimser ",
               "most_likely_column": "Olasi", "pessimistic_column": "kotumser", "expected_column": "Beklenen",
               "stdev_column": " sapma", "decimals": 2},
     "expected": SONUC(AD_SUT + ["Beklenen", " sapma"], [["N1", "1", "2", "3", "x", "2.00", "0.33"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3")], 2, most_likely_column="Olasi")},
    {"id": "name-blank-output", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3")], 2, stdev_column=" \t")},
    {"id": "name-blank-input", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3")], 2, sutunlar=["gorev", "\r\n", "olasi", "kotumser"],
                optimistic_column="\r\n")},
    {"id": "same-input-columns", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "1", "3")], 2, most_likely_column="iyimser")},
    {"id": "same-output-columns", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3")], 2, "sapma")},
    # önkoşullar ve şema
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3"), S("T2", "", "2", "3")], 2)},
    {"id": "blank-cell", "case": "invalid", "oracle": "sozlesme", "input": B([S("T1", "1", " ", "3")], 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3"), ["T2", "1", "2"]], 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B([S("T1", "1", "2", "3")], 2).items() if k != "stdev_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": B([S("T1", "1", "2", "3")], 2, rounding="half_up")},
]
