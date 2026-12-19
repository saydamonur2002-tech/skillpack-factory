from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "item-analysis"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the item difficulty index p and the Kelley 27 percent upper-lower discrimination index D for "
            "selected 0/1 scored item columns, exactly, as a new shared table with one row per item.")
GOVDE = (
    "Puanlanmış (0/1) öğrenci cevaplarından seçilen her madde için madde güçlük indeksini (p) ve %27 üst-alt grup "
    "ayırt edicilik indeksini (D) hesaplar ve madde başına bir satırlık yeni tablo yazar. Bir satır = bir öğrenci. "
    "Beceri yalnız iki indeksin aritmetik hesabını yapar; madde seçme ya da atma kararı, eşik, not ya da öğrenci "
    "değerlendirmesi üretmez.\n\n"
    "Girdi: `table`, `item_columns` (en az 1 ad, yinelenmez), `decimals` (0–8 JSON tam sayısı), `item_column`, "
    "`difficulty_column`, `discrimination_column` (üç çıkış adı birbirinden farklı); altı alan zorunlu, başka alan "
    "yoktur.\n\n"
    "- İstekteki bütün adlar boş olamaz ve yalnız boşluk karakterlerinden (`str.isspace()`) oluşamaz. Eşleşme "
    "birebir dizgi eşitliğidir: harf duyarlı, kırpma ve Unicode normalleştirmesi yok. Madde adları tabloda "
    "bulunmalıdır; çıkış adlarının girdi tablosunda bulunması sorun değildir.\n"
    "- Madde hücresi tam olarak `\"0\"` ya da `\"1\"` metnidir (`\"\"`, `\"1.0\"`, `\"01\"`, `\"-0\"`, `\" 1\"`, "
    "`\"2\"` geçersiz). Adı geçmeyen sütunların hücreleri denetlenmez ve çıktıya aktarılmaz. Satır sayısı N ≥ 2.\n"
    "- Toplam puan: her satırda yalnız seçilen maddelerin 1 sayısı (madde kendisi dahil). g = round_half_up(N × "
    "27 / 100), kesin. Satırlar toplam puana göre azalan, eşitlikte girdi sırasıyla (kararlı) dizilir; ilk g satır "
    "üst, son g satır alt gruptur.\n"
    "- p = maddenin 1 sayısı / N; D = (üst gruptaki 1 sayısı − alt gruptaki 1 sayısı) / g. İkisi de kesin "
    "kesirden `decimals` basamağa tek adımda `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` "
    "kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz.\n"
    "- Çıkış sütunları `item_column`, `difficulty_column`, `discrimination_column`; satırlar `item_columns` "
    "sırasıyla, madde hücresi istekteki adın birebir kopyası.\n\n"
    "Önkoşullar: ortak tablo kuralları (benzersiz, boş olmayan sütun adları; başlık genişliğinde satırlar; bütün "
    "hücreler metin). Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_columns", "decimals", "item_column", "difficulty_column", "discrimination_column"],
    "description": "Öğrenci tablosu, madde sütun adları, kesir basamağı ve üç çıkış sütunu adı.",
    "properties": {
        "table": TABLO,
        "item_columns": {"type": "array", "minItems": 1, "items": SUTUN_ADI},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "item_column": SUTUN_ADI, "difficulty_column": SUTUN_ADI, "discrimination_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-item", "single-item"]
SINIRLAR = ["cell-domain", "decimals-range", "group-size-rounding", "index-extremes", "row-count-min"]
UCLAR = ["all-tied", "exact-fraction", "half-up-tie", "name-matching", "negative-zero", "output-names-in-table",
         "request-order", "selected-items-only", "tie-order", "unchecked-columns"]
KAPSAM = {
    "multi-item": "N = 10, g = 3, dört madde; grup sınırlarında eşitlik yok; D 1, 2/3 ve 1/3.",
    "single-item": "Tek madde: toplam puan maddenin kendisidir; seçilmeyen 0/1 sütunu toplama girmez.",
    "cell-domain": "Madde hücresi yalnız `0` ve `1`; `\"\"`, `1.0`, ` 1`, `2` INVALID_INPUT; seçilmeyen sütunda "
                   "her metin geçerli.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "group-size-rounding": "g = round_half_up(27N/100): N = 2, 3, 5 → 1; N = 6 → 2; 13 (3.51) → 4; 87 (23.49) → "
                           "23; 150 (40.5, tam yarı) → 41.",
    "index-extremes": "p = 0 ve p = 1 (D = 0), D = 1 ve D = −1.",
    "row-count-min": "N = 2 geçerli (g = 1, iki grup bütün satırlar); N = 1 ve N = 0 INVALID_INPUT.",
    "all-tied": "Bütün toplamlar eşit: gruplar yalnız girdi sırasından; D = 1 ve −1, ortalama alınmaz.",
    "exact-fraction": "D kesin kesirden yuvarlanır: 1/3 → `0.33` (yuvarlanmış oranlardan 0.34 olurdu), "
                      "`decimals` 1'de ±1/3 → `0.3`/`-0.3`.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: D = ±1/8 → `0.13`/`-0.13`; `decimals` 0'da p = 1/2 → `1`, "
                   "D = −1/2 → `-1`.",
    "name-matching": "`m1 ` ve `M1` tabloda varsa geçerli ve birebir yazılır; tabloda yoksa, yinelenirse ya da ad "
                     "yalnız boşluksa INVALID_INPUT.",
    "negative-zero": "Sıfıra yuvarlanan eksi D (−1/3 `decimals` 0, −1/21 `decimals` 1) `0`/`0.0` yazılır.",
    "output-names-in-table": "Çıkış adları girdi tablosundaki sütun adları ve madde adıyla aynı olabilir.",
    "request-order": "Çıkış satırları `item_columns` sırasıyla, tablo sırasıyla değil.",
    "selected-items-only": "Toplam yalnız seçilen maddelerden; seçilmeyen 0/1 sütunu sayılsaydı D değişirdi.",
    "tie-order": "Grup sınırındaki eşit toplamlarda girdi sırası belirler; iki satır yer değiştirince D değişir.",
    "unchecked-columns": "Seçilmeyen sütunlarda boş, `1.0`, `x` metinleri, yalnız boşluk adlı sütun ve yinelenen "
                         "öğrenci kodu sorun değildir.",
}
ORNEK_GECERLI = "multi-item"
ORNEK_GECERSIZ = "rows-one"
OGRETI = ("Güçlük indeksi p maddeyi doğru yapanların oranıdır. Ayırt edicilikte öğrenciler seçilen maddelerdeki "
          "toplam puana göre azalan sıraya, eşitlikte girdi sırasıyla dizilir; g = round_half_up(N × 27 / 100) "
          "kişilik üst ve alt grupların doğru oranları farkı D'dir. p ve D kesin kesirden tek adımda half_up ile "
          "yuvarlanır; D eksi olabilir, `-0` yazılmaz.")
KAYNAK = ("Madde güçlük indeksi: klasik test kuramında maddeyi doğru yapanların oranı. Üst-alt grup yöntemi: "
          "T. L. Kelley, 1939, Journal of Educational Psychology, üst ve alt %27'lik grupların seçimi üzerine "
          "makale (sözleşmedeki gibi atıf bellekten, doğrulanmadı). Beklenen değerler beceri koşusundan önce elle "
          "hesaplandı (sıralama, grup, sayım, kesin kesir); ayrıca yalnız aritmetik denetimi için ayrı bir küçük "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her vektörde: toplam = seçilen maddelerdeki 1 sayısı; g = round_half_up(27N/100); satırlar
toplama göre azalan, eşitlikte girdi sırasıyla; ilk g üst (Ü = üst gruptaki 1 sayısı), son g alt (A). p = 1'ler / N,
D = (Ü − A) / g, kesin; `decimals` basamağa half_up (tam yarıda sıfırdan uzağa), `-0` yazılmaz.
Satır kısaltmaları: T üst, M orta, B/L alt blok; anchor maddeler k1, k2, k3 sıralamayı belirler.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle yazılamıyor):
- Sonuç `{"table": {...}}` biçimindedir (ortak tablo sonucu, TABLO_SONUC).
- `decimals` için `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığında `2.0` `2` olur ve girdi
  geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir; bu yalnız burada not edilir.
- İstekte yinelenen anahtar (`INVALID_JSON`) vektörle yazılamaz (vectors.json girdisi JSON nesnesidir).
- Satır ya da madde sayısı için üst sınır sözleşmede yok (yalnız 65536 baytlık girdi zarfı); vektör yazılmadı.
- N = 50 (13.5 → 14) yerine N = 150 (40.5 → 41) seçildi: 13.5'te yarıda çift kuralı da 14 verir, 40.5'te
  çift kuralı 40 verir; half_up ile çift kuralını yalnız 150 ayırır.

## multi-item
N = 10, g = round_half_up(2.7) = 3, `decimals` 2. Satırlar (s1 s2 s3 s4 → toplam):
R01 1111→4, R02 1101→3, R03 1011→3, R04 0110→2, R05 0000→0, R06 0011→2, R07 1001→2, R08 0010→1, R09 0000→0,
R10 1010→2. Sıralı: R01, R02, R03, R04, R06, R07, R10, R08, R05, R09. Üst R01, R02, R03 (3. ile 4. sıra 3 > 2);
alt R08, R05, R09 (7. ile 8. sıra 2 > 1); sınırda eşitlik yok.
s2: 1'ler R01, R02, R04 → p 3/10 → 0.30; Ü 2, A 0 → 2/3 = 0.666… → 0.67.
s4: R01, R02, R03, R06, R07 → 5/10 → 0.50; Ü 3, A 0 → 1.00.
s1: R01, R02, R03, R07, R10 → 0.50; Ü 3, A 0 → 1.00.
s3: R01, R03, R04, R06, R08, R10 → 6/10 → 0.60; Ü 2, A 1 (R08) → 1/3 = 0.333… → 0.33 (yuvarlanmış oranlar
0.67 − 0.33 = 0.34 verirdi). Çıkış sırası istek sırası s2, s4, s1, s3. `sinif` sütunu denetlenmez, düşer.

## single-item
N = 6, g = round_half_up(1.62) = 2, `decimals` 1, madde q. q: 1, 0, 1, 1, 0, 0 (x sütunu 1, 1, 0, 0, 1, 1
seçilmedi). Toplam = q. Kararlı sıra R1, R3, R4, R2, R5, R6; üst R1, R3; alt R5, R6.
p = 3/6 = 0.5 → 0.5; Ü 2, A 0 → D 1 → 1.0.
Karşı hesaplar: madde toplamdan çıkarılsaydı (bütün toplamlar 0) üst R1, R2 → D 0.5; x de sayılsaydı toplamlar
2, 1, 1, 1, 1, 1 → üst R1, R2 → D 0.5. İkisi de yanlış.

## row-count-min
N = 2, g = round_half_up(0.54) = 1, `decimals` 3. R1 a1 b1 (2), R2 a0 b1 (1). Üst R1, alt R2 (bütün satırlar).
a: p 1/2 → 0.500; D (1 − 0)/1 → 1.000. b: p 2/2 → 1.000; D (1 − 1)/1 → 0.000.
N = 1 ve N = 0 → INVALID_INPUT.

## group-size-three
N = 3, g = round_half_up(0.81) = 1, `decimals` 2. R1 a1 b1 (2), R2 a1 b0 (1), R3 a0 b0 (0). Üst R1, alt R3,
R2 iki grupta da yok. a: p 2/3 → 0.67; D 1 → 1.00. b: p 1/3 → 0.33; D 1 → 1.00.
(Grup 2 alınsaydı a için Ü 2/2, A 1/2 → D 0.50 olurdu.)

## group-size-single-one
Tek madde m, tek `1` son satırda, diğerleri `0`. Kararlı sıralama `1`i başa alır: Ü = 1, A = 0, D = 1/g; p = 1/N.
- N = 5: 27·5/100 = 1.35 → g 1; `decimals` 2: p 0.2 → 0.20; D 1 → 1.00.
- N = 6: 1.62 → g 2; `decimals` 2: p 1/6 = 0.1666… → 0.17; D 1/2 → 0.50.
- N = 13: 3.51 → g 4 (yarının hemen üstü); `decimals` 8: p 1/13 = 0.07692307|69… → 0.07692308; D 1/4 →
  0.25000000 (g 3 olsaydı 0.33333333).
- N = 87: 23.49 → g 23 (yarının hemen altı); `decimals` 8: p 1/87 = 0.01149425|287… → 0.01149425; D 1/23 =
  0.04347826|086… → 0.04347826 (g 24 olsaydı 0.04166667).
- N = 150: 40.5 tam yarı → g 41; `decimals` 8: p 1/150 = 0.00666666|66… → 0.00666667; D 1/41 =
  0.02439024|39… → 0.02439024 (yarıda çift kuralıyla g 40 → 0.02500000).

## index-extremes
N = 10, g = 3, `decimals` 2. Maddeler a, r, d, e, f, h. Bloklar (a f h r d e):
T1–T3 1 1 1 0 1 0 (4); M1 1 0 0 1 1 0, M2 0 1 0 1 1 0, M3 0 0 1 1 1 0, M4 1 0 0 1 1 0 (3);
B1–B3 0 0 0 1 1 0 (2). Girdi sırası M1, B1, T1, M2, B2, T2, M3, B3, T3, M4; kararlı sıra T1–T3, M1–M4, B1–B3.
r: p 7/10 → 0.70; Ü 0, A 3 → −1.00. a: T×3, M1, M4 → 0.50; Ü 3, A 0 → 1.00. d: 10/10 → 1.00; D 0 → 0.00.
e: 0/10 → 0.00; 0.00. f: T×3, M2 → 0.40; 1.00. h: T×3, M3 → 0.40; 1.00.

## decimals-zero
N = 10, g = 3, `decimals` 0. Maddeler b, c, k1, k2, k3. T1–T3: k1 k2 k3 = 1, b = c = 0 (3).
M1 k1k2, M2 k1k3, M3 k2k3, M4 k1k2 (2). L1 b, L2 b, L3 c (1). Girdi sırası L1, M1, T1, M2, L2, T2, M3, T3, L3,
M4; üst T1–T3, alt L1–L3.
b: p 2/10 = 0.2 → 0; D (0 − 2)/3 = −0.666… → −1. c: p 0.1 → 0; D −1/3 = −0.333… → −0 → `0`.
k1: 3 + M1, M2, M4 = 6/10 → 1; D 3/3 → 1. k2: 3 + M1, M3, M4 = 6 → 1; 1. k3: 3 + M2, M3 = 5/10 = 0.5 tam yarı →
1; 1. Nokta yazılmaz.

## half-up-tie
N = 30, g = round_half_up(8.1) = 8, `decimals` 2. Maddeler x, y, k1, k2, k3.
T1–T8: k1 k2 k3 = 1; x T1, T2; y T3 (toplam 3–4). M1–M14: x = y = 0; M1–M5 k1k2, M6–M10 k1k3, M11–M14 k2k3
(2). B1–B8: k = 0; x B1; y B2, B3 (toplam ≤ 1). Girdi T, M, B bloklarından sırayla birer satır (T1 M1 B1 T2 M2
B2 …). Sınırlar 3 > 2 > 1, eşitlik yok.
x: p 3/30 → 0.10; D (2 − 1)/8 = 0.125 tam yarı → 0.13. y: p 0.10; D (1 − 2)/8 = −0.125 → −0.13.
k1: 8 + 10 = 18/30 → 0.60; D 1.00. k2: 8 + 5 + 4 = 17/30 = 0.5666… → 0.57; 1.00. k3: 8 + 5 + 4 = 17 → 0.57;
1.00.

## half-up-tie-integer
N = 6, g = 2, `decimals` 0. Maddeler u, w, z, q. U1 0111 (3), U2 1011 (3), M1 0110 (2), M2 1001 (2),
L1 1000 (1), L2 1000 (1). Girdi sırası M2, U1, L1, U2, M1, L2; kararlı sıra U1, U2, M2, M1, L1, L2.
u: 1'ler U2, M2, L1, L2 → 4/6 = 0.666… → 1; D (1 − 2)/2 = −0.5 tam yarı → −1.
w: U1, M1 → 2/6 = 0.333… → 0; D (1 − 0)/2 = 0.5 → 1.
z: U1, U2, M1 → 3/6 = 0.5 tam yarı → 1; D 2/2 → 1.
q: U1, U2, M2 → 0.5 → 1; D 1.

## negative-zero
N = 78, g = round_half_up(21.06) = 21, `decimals` 1. Maddeler t, n, k1, k2, k3.
T1–T21: k1 k2 k3 = 1 (3). M1–M36: M1–M12 k1k2, M13–M24 k1k3, M25–M36 k2k3 (2). B1–B21: k = 0; t B1; n B2,
B3, B4 (≤ 1). Girdi T, M, B bloklarından sırayla birer satır.
t: p 1/78 = 0.0128… → 0.0; D (0 − 1)/21 = −0.0476… → −0.0 → `0.0`.
n: p 3/78 = 0.0384… → 0.0; D −3/21 = −1/7 = −0.142… → −0.1.
k1, k2, k3: p (21 + 24)/78 = 45/78 = 0.5769… → 0.6; D 21/21 → 1.0.

## exact-fraction
N = 10, g = 3, `decimals` 1. Maddeler e1, e2, k1, k2, k3. T1–T3: k = 1; e1 T1, T2; e2 T3. M1 k1k2, M2 k1k3,
M3 k2k3, M4 k1k2 (e = 0). L1 e1, L2 e2, L3 e2. Girdi sırası T1, M1, L1, T2, M2, L2, T3, M3, L3, M4.
e1: p 3/10 → 0.3; D (2 − 1)/3 = 0.333… → 0.3 (yuvarlanmış oranlar 0.7 − 0.3 = 0.4 verirdi).
e2: p 0.3; D (1 − 2)/3 → −0.3 (oranlardan −0.4). k1 6/10 → 0.6, k2 6/10 → 0.6, k3 5/10 → 0.5; D hepsi 1.0.

## tie-order
N = 4, g = round_half_up(1.08) = 1, `decimals` 2. Girdi sırasıyla R1 a1 b0 (1), R2 a0 b1 (1), R3 a0 b0 (0),
R4 a0 b0 (0). Kararlı sıra R1, R2, R3, R4: üst R1, alt R4.
a: p 1/4 → 0.25; D 1 → 1.00. b: p 0.25; D 0 → 0.00.
Yer değiştirmiş (R2, R1, R3, R4): üst R2 → a: D 0.00; b: D 1.00. p değişmez.

## all-tied
N = 6, g = 2, `decimals` 2. Her satırda tek 1: R1 a, R2 a, R3 b, R4 b, R5 b, R6 b. Bütün toplamlar 1; üst R1, R2,
alt R5, R6. a: p 2/6 → 0.33; Ü 2, A 0 → 1.00. b: p 4/6 → 0.67; Ü 0, A 2 → −1.00. (Eşitleri bölüştüren ya da
ortalayan bir yöntem 0 verirdi.)

## selected-items-only
N = 4, g = 1, `decimals` 2, maddeler a, b; c seçilmedi. R1 a0 b1 c1, R2 a1 b1 c0, R3 a0 b0 c1, R4 a1 b0 c1.
Toplam (a + b): 1, 2, 0, 1 → sıra R2, R1, R4, R3; üst R2, alt R3.
a: p 2/4 → 0.50; D 1 − 0 → 1.00. b: p 0.50; D 1.00.
c sayılsaydı toplamlar 2, 2, 1, 2 → üst R1 → a için D 0.00 olurdu.

## unchecked-columns
N = 4, g = 1, `decimals` 2. Sütunlar kod, not, " " (yalnız boşluk adı), a, b; istek b, a.
Satırlar (a b): K-1 1 1 (2), K-1 0 1 (1), K-2 1 0 (1), K-3 0 0 (0). Kod K-1 iki kez (denetlenmez). not ve " "
sütunlarındaki `""`, `1.0`, `x`, `-`, `A`, `2`, iki boşluk denetlenmez. Üst 1. satır, alt 4. satır.
b: p 2/4 → 0.50; D 1 → 1.00. a: p 0.50; D 1 → 1.00.

## output-names-in-table
N = 3, g = 1, `decimals` 2. Sütunlar kod, a, b, p; `item_column` `a` (bir madde adı), `difficulty_column` `p`
(tablodaki seçilmeyen sütun), `discrimination_column` `kod`. Satırlar O-1 1 1 (2), O-2 0 1 (1), O-3 0 0 (0);
üst O-1, alt O-3. a: p 1/3 → 0.33; D 1.00. b: p 2/3 → 0.67; D 1.00. Çıkış sütunları a, p, kod.

## name-matching
N = 2, g = 1, `decimals` 2. Sütunlar kod, `m1`, `m1 ` (sonda boşluk), `M1`; istek `m1 `, `M1`. `m1` seçilmedi
(hücreleri `x`, boş). Satırlar O-1 `m1 `=1 `M1`=1 (2), O-2 0 1 (1); üst O-1, alt O-2.
`m1 `: p 1/2 → 0.50; D 1 → 1.00. `M1`: p 2/2 → 1.00; D 0 → 0.00. Madde hücreleri birebir `m1 ` ve `M1`.
Tabloda olmayan `M1` ya da `m1 ` (yalnız `m1` varken), yinelenen madde, yalnız boşluk ad → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda adlar, satirlar: {"table": T(adlar, satirlar)}  # noqa: E731
MPD = ["madde", "p", "D"]


def IA(tablo, maddeler, ondalik, adlar=MPD):
    return {"table": tablo, "item_columns": maddeler, "decimals": ondalik, "item_column": adlar[0],
            "difficulty_column": adlar[1], "discrimination_column": adlar[2]}


def KOD(i):
    return f"O-{i:03d}"


def SATIRLAR(desenler):
    """desen: madde değerleri '1011' gibi; başa öğrenci kodu eklenir."""
    return [[KOD(i + 1)] + list(d) for i, d in enumerate(desenler)]


def SIRALI(*bloklar):
    """Bloklardan sırayla birer desen alır (T1 M1 B1 T2 M2 B2 ...)."""
    cikti = []
    for i in range(max(len(b) for b in bloklar)):
        for b in bloklar:
            if i < len(b):
                cikti.append(b[i])
    return cikti


def TEKBIR(n):
    return T(["kod", "m"], [[KOD(i + 1), "1" if i == n - 1 else "0"] for i in range(n)])


# multi-item: s1 s2 s3 s4
COK = ["1111", "1101", "1011", "0110", "0000", "0011", "1001", "0010", "0000", "1010"]
COK_T = T(["ogrenci", "s1", "s2", "s3", "s4", "sinif"],
          [[f"R{i + 1:02d}"] + list(d) + [s] for i, (d, s) in
           enumerate(zip(COK, ["7-A", "7-A", "", "7-B", "?", "7-B", "7-A", "", "7-B", "x"]))])
# index-extremes: a f h r d e
UC = {"T": "111010", "M1": "100110", "M2": "010110", "M3": "001110", "M4": "100110", "B": "000110"}
UC_SIRA = [UC["M1"], UC["B"], UC["T"], UC["M2"], UC["B"], UC["T"], UC["M3"], UC["B"], UC["T"], UC["M4"]]
# decimals-zero: b c k1 k2 k3
DZ = {"T": "00111", "M1": "00110", "M2": "00101", "M3": "00011", "M4": "00110", "L1": "10000", "L2": "10000",
      "L3": "01000"}
DZ_SIRA = [DZ[k] for k in ["L1", "M1", "T", "M2", "L2", "T", "M3", "T", "L3", "M4"]]
# half-up-tie: x y k1 k2 k3
HU_T = ["10111", "10111", "01111"] + ["00111"] * 5
HU_M = ["00110"] * 5 + ["00101"] * 5 + ["00011"] * 4
HU_B = ["10000", "01000", "01000"] + ["00000"] * 5
# half-up-tie-integer: u w z q
HI = {"U1": "0111", "U2": "1011", "M1": "0110", "M2": "1001", "L1": "1000", "L2": "1000"}
HI_SIRA = [HI[k] for k in ["M2", "U1", "L1", "U2", "M1", "L2"]]
# negative-zero: t n k1 k2 k3
NZ_T = ["00111"] * 21
NZ_M = ["00110"] * 12 + ["00101"] * 12 + ["00011"] * 12
NZ_B = ["10000", "01000", "01000", "01000"] + ["00000"] * 17
# exact-fraction: e1 e2 k1 k2 k3
EF = {"T1": "10111", "T2": "10111", "T3": "01111", "M1": "00110", "M2": "00101", "M3": "00011", "M4": "00110",
      "L1": "10000", "L2": "01000", "L3": "01000"}
EF_SIRA = [EF[k] for k in ["T1", "M1", "L1", "T2", "M2", "L2", "T3", "M3", "L3", "M4"]]
K5 = ["k1", "k2", "k3"]
# geçersizler için temel
G_T = T(["kod", "m1", "m2"], [["O-1", "1", "0"], ["O-2", "0", "1"], ["O-3", "1", "1"]])
G = IA(G_T, ["m1", "m2"], 2)


def HUCRE(deger):
    return IA(T(["kod", "m1", "m2"], [["O-1", "1", "0"], ["O-2", "0", "1"], ["O-3", "1", deger]]), ["m1", "m2"], 2)


VEKTORLER = [
    {"id": "multi-item", "case": "typical", "covers": ["exact-fraction", "multi-item", "request-order"],
     "oracle": "multi-item",
     "input": IA(COK_T, ["s2", "s4", "s1", "s3"], 2, ["soru", "guclukp", "ayirtD"]),
     "expected": SONUC(["soru", "guclukp", "ayirtD"], [["s2", "0.30", "0.67"], ["s4", "0.50", "1.00"],
                                                      ["s1", "0.50", "1.00"], ["s3", "0.60", "0.33"]])},
    {"id": "single-item", "case": "typical", "covers": ["selected-items-only", "single-item"],
     "oracle": "single-item",
     "input": IA(T(["kod", "q", "x"], SATIRLAR(["11", "01", "10", "10", "01", "01"])), ["q"], 1,
                 ["item", "p", "d"]),
     "expected": SONUC(["item", "p", "d"], [["q", "0.5", "1.0"]])},
    # sınırlar
    {"id": "rows-two", "case": "boundary", "covers": ["group-size-rounding", "row-count-min"],
     "oracle": "row-count-min",
     "input": IA(T(["kod", "a", "b"], SATIRLAR(["11", "01"])), ["a", "b"], 3),
     "expected": SONUC(MPD, [["a", "0.500", "1.000"], ["b", "1.000", "0.000"]])},
    {"id": "rows-one", "case": "invalid", "covers": ["row-count-min"], "oracle": "sozlesme",
     "input": IA(T(["kod", "a", "b"], SATIRLAR(["11"])), ["a", "b"], 3)},
    {"id": "rows-zero", "case": "invalid", "covers": ["row-count-min"], "oracle": "sozlesme",
     "input": IA(T(["kod", "a", "b"], []), ["a", "b"], 3)},
    {"id": "group-size-three", "case": "boundary", "covers": ["group-size-rounding", "row-count-min"],
     "oracle": "group-size-three",
     "input": IA(T(["kod", "a", "b"], SATIRLAR(["11", "10", "00"])), ["a", "b"], 2),
     "expected": SONUC(MPD, [["a", "0.67", "1.00"], ["b", "0.33", "1.00"]])},
    {"id": "group-size-n5", "case": "boundary", "covers": ["group-size-rounding"], "oracle": "group-size-single-one",
     "input": IA(TEKBIR(5), ["m"], 2), "expected": SONUC(MPD, [["m", "0.20", "1.00"]])},
    {"id": "group-size-n6", "case": "boundary", "covers": ["group-size-rounding"], "oracle": "group-size-single-one",
     "input": IA(TEKBIR(6), ["m"], 2), "expected": SONUC(MPD, [["m", "0.17", "0.50"]])},
    {"id": "group-size-n13", "case": "boundary", "covers": ["decimals-range", "group-size-rounding"],
     "oracle": "group-size-single-one",
     "input": IA(TEKBIR(13), ["m"], 8), "expected": SONUC(MPD, [["m", "0.07692308", "0.25000000"]])},
    {"id": "group-size-n87", "case": "boundary", "covers": ["decimals-range", "group-size-rounding"],
     "oracle": "group-size-single-one",
     "input": IA(TEKBIR(87), ["m"], 8), "expected": SONUC(MPD, [["m", "0.01149425", "0.04347826"]])},
    {"id": "group-size-n150-tie", "case": "boundary", "covers": ["decimals-range", "group-size-rounding"],
     "oracle": "group-size-single-one",
     "input": IA(TEKBIR(150), ["m"], 8), "expected": SONUC(MPD, [["m", "0.00666667", "0.02439024"]])},
    {"id": "index-extremes", "case": "boundary", "covers": ["cell-domain", "index-extremes"],
     "oracle": "index-extremes",
     "input": IA(T(["kod", "a", "f", "h", "r", "d", "e"], SATIRLAR(UC_SIRA)), ["r", "a", "d", "e", "f", "h"], 2),
     "expected": SONUC(MPD, [["r", "0.70", "-1.00"], ["a", "0.50", "1.00"], ["d", "1.00", "0.00"],
                             ["e", "0.00", "0.00"], ["f", "0.40", "1.00"], ["h", "0.40", "1.00"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "negative-zero"],
     "oracle": "decimals-zero",
     "input": IA(T(["kod", "b", "c"] + K5, SATIRLAR(DZ_SIRA)), ["b", "c"] + K5, 0),
     "expected": SONUC(MPD, [["b", "0", "-1"], ["c", "0", "0"], ["k1", "1", "1"], ["k2", "1", "1"],
                             ["k3", "1", "1"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {**G, "decimals": 9}},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {**G, "decimals": -1}},
    {"id": "cell-empty", "case": "invalid", "covers": ["cell-domain"], "oracle": "sozlesme", "input": HUCRE("")},
    {"id": "cell-decimal-form", "case": "invalid", "covers": ["cell-domain"], "oracle": "sozlesme",
     "input": HUCRE("1.0")},
    {"id": "cell-padded", "case": "invalid", "covers": ["cell-domain"], "oracle": "sozlesme", "input": HUCRE(" 1")},
    {"id": "cell-two", "case": "invalid", "covers": ["cell-domain"], "oracle": "sozlesme", "input": HUCRE("2")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": IA(T(["kod", "x", "y"] + K5, SATIRLAR(SIRALI(HU_T, HU_M, HU_B))), ["x", "y"] + K5, 2),
     "expected": SONUC(MPD, [["x", "0.10", "0.13"], ["y", "0.10", "-0.13"], ["k1", "0.60", "1.00"],
                             ["k2", "0.57", "1.00"], ["k3", "0.57", "1.00"]])},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie-integer",
     "input": IA(T(["kod", "u", "w", "z", "q"], SATIRLAR(HI_SIRA)), ["u", "w", "z", "q"], 0),
     "expected": SONUC(MPD, [["u", "1", "-1"], ["w", "0", "1"], ["z", "1", "1"], ["q", "1", "1"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["group-size-rounding", "negative-zero"],
     "oracle": "negative-zero",
     "input": IA(T(["kod", "t", "n"] + K5, SATIRLAR(SIRALI(NZ_T, NZ_M, NZ_B))), ["t", "n"] + K5, 1),
     "expected": SONUC(MPD, [["t", "0.0", "0.0"], ["n", "0.0", "-0.1"], ["k1", "0.6", "1.0"], ["k2", "0.6", "1.0"],
                             ["k3", "0.6", "1.0"]])},
    {"id": "exact-fraction", "case": "edge", "covers": ["exact-fraction"], "oracle": "exact-fraction",
     "input": IA(T(["kod", "e1", "e2"] + K5, SATIRLAR(EF_SIRA)), ["e1", "e2"] + K5, 1),
     "expected": SONUC(MPD, [["e1", "0.3", "0.3"], ["e2", "0.3", "-0.3"], ["k1", "0.6", "1.0"],
                             ["k2", "0.6", "1.0"], ["k3", "0.5", "1.0"]])},
    {"id": "tie-order", "case": "edge", "covers": ["tie-order"], "oracle": "tie-order",
     "input": IA(T(["kod", "a", "b"], SATIRLAR(["10", "01", "00", "00"])), ["a", "b"], 2),
     "expected": SONUC(MPD, [["a", "0.25", "1.00"], ["b", "0.25", "0.00"]])},
    {"id": "tie-order-swapped", "case": "edge", "covers": ["tie-order"], "oracle": "tie-order",
     "input": IA(T(["kod", "a", "b"], SATIRLAR(["01", "10", "00", "00"])), ["a", "b"], 2),
     "expected": SONUC(MPD, [["a", "0.25", "0.00"], ["b", "0.25", "1.00"]])},
    {"id": "all-tied", "case": "edge", "covers": ["all-tied", "tie-order"], "oracle": "all-tied",
     "input": IA(T(["kod", "a", "b"], SATIRLAR(["10", "10", "01", "01", "01", "01"])), ["a", "b"], 2),
     "expected": SONUC(MPD, [["a", "0.33", "1.00"], ["b", "0.67", "-1.00"]])},
    {"id": "selected-items-only", "case": "edge", "covers": ["selected-items-only"],
     "oracle": "selected-items-only",
     "input": IA(T(["kod", "a", "b", "c"], SATIRLAR(["011", "110", "001", "101"])), ["a", "b"], 2),
     "expected": SONUC(MPD, [["a", "0.50", "1.00"], ["b", "0.50", "1.00"]])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["cell-domain", "unchecked-columns"],
     "oracle": "unchecked-columns",
     "input": IA(T(["kod", "not", " ", "a", "b"],
                   [["K-1", "", "A", "1", "1"], ["K-1", "1.0", "", "0", "1"], ["K-2", "x", "2", "1", "0"],
                    ["K-3", "-", "  ", "0", "0"]]), ["b", "a"], 2),
     "expected": SONUC(MPD, [["b", "0.50", "1.00"], ["a", "0.50", "1.00"]])},
    {"id": "output-names-in-table", "case": "edge", "covers": ["output-names-in-table"],
     "oracle": "output-names-in-table",
     "input": IA(T(["kod", "a", "b", "p"], [["O-1", "1", "1", "z"], ["O-2", "0", "1", ""], ["O-3", "0", "0", "q"]]),
                 ["a", "b"], 2, ["a", "p", "kod"]),
     "expected": SONUC(["a", "p", "kod"], [["a", "0.33", "1.00"], ["b", "0.67", "1.00"]])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unchecked-columns"],
     "oracle": "name-matching",
     "input": IA(T(["kod", "m1", "m1 ", "M1"], [["O-1", "x", "1", "1"], ["O-2", "", "0", "1"]]), ["m1 ", "M1"], 2),
     "expected": SONUC(MPD, [["m1 ", "0.50", "1.00"], ["M1", "1.00", "0.00"]])},
    # ad kuralları ve şema
    {"id": "item-case-mismatch", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": {**G, "item_columns": ["M1"]}},
    {"id": "item-untrimmed-mismatch", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": {**G, "item_columns": ["m1 "]}},
    {"id": "item-duplicate", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": {**G, "item_columns": ["m1", "m1"]}},
    {"id": "item-name-whitespace", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": IA(T(["kod", " ", "m1"], [["O-1", "1", "0"], ["O-2", "0", "1"]]), [" "], 2)},
    {"id": "output-name-whitespace", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": {**G, "item_column": " "}},
    {"id": "output-names-equal", "case": "invalid", "oracle": "sozlesme",
     "input": {**G, "difficulty_column": "D"}},
    {"id": "item-columns-empty", "case": "invalid", "oracle": "sozlesme", "input": {**G, "item_columns": []}},
    {"id": "other-column-non-string", "case": "invalid", "covers": ["unchecked-columns"], "oracle": "sozlesme",
     "input": IA(T(["kod", "m1", "m2"], [["O-1", "1", "0"], [None, "0", "1"]]), ["m1", "m2"], 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G.items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**G, "group_ratio": "0.33"}},
]
