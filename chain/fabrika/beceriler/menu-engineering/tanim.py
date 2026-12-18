from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "menu-engineering"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Classify menu items into star, plowhorse, puzzle and dog from sales count and unit contribution margin, "
            "exactly, and append share percent, total contribution and class columns to the shared table.")
GOVDE = (
    "Her satırı bir menü kalemi olan tabloda satış adedi ve birim katkı payından kalemleri popülerlik ve "
    "kârlılığa göre dört sınıfa (yıldız, at, bulmaca, köpek) ayırır; pay yüzdesi, toplam katkı ve sınıf "
    "sütunlarını tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Hiçbir çıktı ticari karar ya da "
    "tavsiye değildir.\n\n"
    "Girdi: `table`, `quantity_column`, `contribution_column`, `popularity_factor` (ondalık metin), `decimals` "
    "(0–8 JSON tam sayısı), `labels` (tam olarak `star`, `plowhorse`, `puzzle`, `dog`), `share_column`, "
    "`total_contribution_column`, `class_column`; bütün alanlar zorunludur, başka alan yoktur.\n\n"
    "- Bir satır = bir menü kalemi; aynı ad iki satırda geçerse iki ayrı kalemdir. Sütun adları birebir dizgi "
    "eşitliğiyle (harf duyarlı, kırpma yok) eşlenir. Adet ve katkı sütunları tabloda vardır ve farklıdır.\n"
    "- Üç yeni sütun adı boş değildir, tabloda yoktur ve birbirinden farklıdır; yalnız boşluktan oluşan ad kabul "
    "edilir.\n"
    "- Adet hücresi ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`), tam sayı değerli (`12.0` = 12) ve ≥ 0 "
    "(`-0` sıfır). Katkı hücresi ondalık metindir; eksi ya da sıfır olabilir. Boş hücre, baş ya da sondaki boşluk, "
    "virgül ayraç geçersizdir. Adı geçmeyen sütunlar denetlenmez, aynen kopyalanır.\n"
    "- `popularity_factor` k için 0 < k ≤ 1. `labels` dört dizgisi boş değildir ve birbirinden farklıdır (harf "
    "duyarlı); yalnız boşluktan oluşan etiket kabul edilir. Bu kurallar satır olmasa da doğrulanır.\n\n"
    "Hesap (kesin kesir): n satır sayısı (adedi 0 olan da sayılır), Q = Σ adet; satır varken Q = 0 geçersizdir. "
    "Popüler ⇔ adet × n ≥ k × Q. Kârlı ⇔ katkı × Q ≥ Σ(adet × katkı). Eşitlik yüksek sayılır. Popüler ve kârlı → "
    "`labels.star`; popüler, düşük → `labels.plowhorse`; az popüler, kârlı → `labels.puzzle`; az popüler, düşük → "
    "`labels.dog`. Karşılaştırmalar yuvarlanmamış değerlerle yapılır. Tek kalem her zaman `labels.star` olur.\n\n"
    "Çıkış: `share_column` = 100 × adet / Q (yüzde), `total_contribution_column` = adet × katkı; ikisi `decimals` "
    "kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar basamakla yazılır; `-0` "
    "yazılmaz; paylar toplamı 100'e düzeltilmez. Sütun sırası: girdi sütunları, sonra üç yeni sütun. Eşikler "
    "yazılmaz. Yuvarlanmış bir değer 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: üç sütun adı "
    "eklenir, `rows` boş.\n\n"
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
_ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "quantity_column", "contribution_column", "popularity_factor", "decimals", "labels",
                 "share_column", "total_contribution_column", "class_column"],
    "description": "Menü tablosu, adet ve katkı sütunları, popülerlik çarpanı, kesir basamağı, dört sınıf etiketi ve "
                   "üç yeni sütun adı.",
    "properties": {
        "table": TABLO, "quantity_column": SUTUN_ADI, "contribution_column": SUTUN_ADI,
        "popularity_factor": _ONDALIK,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "labels": {"type": "object", "additionalProperties": False, "required": ["star", "plowhorse", "puzzle", "dog"],
                   "properties": {"star": _ETIKET, "plowhorse": _ETIKET, "puzzle": _ETIKET, "dog": _ETIKET}},
        "share_column": SUTUN_ADI, "total_contribution_column": SUTUN_ADI, "class_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["four-classes", "loss-items", "passthrough-columns"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "popularity-factor-range",
            "popularity-threshold", "profitability-threshold", "quantity-integer", "single-item",
            "zero-total-quantity"]
UCLAR = ["duplicate-names", "equal-contributions", "equal-decimal-forms", "exact-names", "half-up-tie",
         "negative-mean", "negative-zero", "rounded-values-not-used", "shares-not-adjusted", "whitespace-names",
         "zero-quantity-items"]
KAPSAM = {
    "four-classes": "Dört sınıfın hepsi (sözleşme Örnek 1, k 0.70) ve k 0.80 ile beş kalemli, sütun sırası farklı "
                    "menü.",
    "loss-items": "Eksi katkılı kalem aynı kuralla sınıflanır; katkısı ağırlıklı ortalamaya eşit kalem kârlı "
                  "(sözleşme Örnek 2).",
    "passthrough-columns": "Kısa etiketler; adı geçmeyen sütundaki boş ve yalnız boşluklu hücreler aynen kopyalanır "
                           "(sözleşme Örnek 4).",
    "popularity-threshold": "adet × n = k × Q olan kalem popüler; bir adet eksiği az popüler.",
    "profitability-threshold": "Katkısı C'ye eşit kalem kârlı, C − 0.00000001 düşük; C = 10/3 iken 3.33333333 düşük, "
                               "3.33333334 kârlı.",
    "popularity-factor-range": "k 1 ve 0.00000001 geçerli; 0 (satırsız tabloda) ve 1.00000001 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı katkı hücresi kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı toplam katkı (eksi de) geçerli; çarpımla ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "quantity-integer": "`12.0`, `8.00000000`, `-0`, `0.0` tam sayı değerli adetler; `35.00000001` ve `-1` "
                        "INVALID_INPUT.",
    "single-item": "Tek kalem eksi katkıyla da `labels.star`, pay 100 (sözleşme Örnek 3).",
    "zero-total-quantity": "Satır varken Q = 0 INVALID_INPUT; Q = 1 geçerli.",
    "no-rows": "Satırsız tablo: üç sütun adı eklenir; k ve etiket kuralları satırsız da doğrulanır.",
    "half-up-tie": "Pay ve toplam katkı tam yarıda sıfırdan uzağa: 5.625 → 5.63, 12.5 → 13, -2.125 → -2.13.",
    "negative-zero": "-0.004 ve 4 × `-0` toplam katkısı `0.00` yazılır; -0.005 → `-0.01`.",
    "rounded-values-not-used": "Yazılan pay eşiğe eşit görünse de (17.46 → `17.5`) kesin pay eşiğin altındaysa "
                               "kalem az popüler; yazılan toplam katkılar aynı ama sınıflar farklı.",
    "zero-quantity-items": "Adedi 0 olan kalem n'ye sayılır, hiçbir zaman popüler değildir (k çok küçük olsa da).",
    "duplicate-names": "Aynı adlı iki satır iki ayrı kalemdir; birleştirilmez.",
    "whitespace-names": "Yalnız boşluktan oluşan adet sütunu, yeni sütun adları ve etiketler olduğu gibi.",
    "exact-names": "`Adet` ve `adet` ayrı sütunlar; `Yıldız`, `yıldız`, `YILDIZ`, `yildiz` ayrı etiketler.",
    "equal-decimal-forms": "`030`, `20.0`, `06`, `-3.0`, k `00.700` sayısal değeriyle; hücreler olduğu gibi kalır.",
    "negative-mean": "Bütün katkılar eksi: C eksi, katkısı C'nin üstündeki eksi kalem kârlı.",
    "equal-contributions": "Bütün katkılar eşit: C hepsine eşit, hepsi kârlı.",
    "shares-not-adjusted": "Yuvarlanmış paylar toplamı 101 ya da 99.99 olabilir; düzeltilmez.",
}
ORNEK_GECERLI = "four-classes"
ORNEK_GECERSIZ = "zero-total-quantity"
OGRETI = ("Kalem, satış payı k / n eşiğine ulaşıyorsa popüler, katkısı adetle ağırlıklı ortalama katkıya ulaşıyorsa "
          "kârlıdır; iki eşitlik de yüksek sayılır. Karşılaştırmalar kesin kesirle, yuvarlamadan önce yapılır: "
          "adet × n ≥ k × Q ve katkı × Q ≥ Σ(adet × katkı). Pay yüzdesi ve toplam katkı yalnız yazılırken "
          "`half_up` ile yuvarlanır.")
KAYNAK = ("Menü mühendisliği sınıflaması (Kasavana ve Smith, 1982; sözleşmedeki atıf, doğrulanmadı): popülerlik "
          "eşiği k / n, kârlılık eşiği ağırlıklı ortalama katkı. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her vektörde: n satır sayısı, Q = Σ adet, popüler ⇔ adet × n ≥ k × Q, S = Σ(adet × katkı),
kârlı ⇔ katkı × Q ≥ S (C = S / Q). Pay = 100 × adet / Q, toplam = adet × katkı; ikisi `decimals` basamağına
half_up. Sınıflar: Y = star, A = plowhorse, B = puzzle, K = dog (etiketin istekteki yazımı yazılır).
Yeni sütunlar aksi yazılmadıkça pay, toplam, sinif; etiketler yıldız, at, bulmaca, köpek.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- "32 tam basamak" işareti saymaz: -N (32 dokuz) geçerli sayıldı.
- `decimals` için JSON `2.0` geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi
  geçerli hâle gelir; bu yüzden vektör yazılmadı.
- Etiketin bir sütun adıyla aynı olması, yeni sütun adlarının etiketlerle aynı olması için sözleşmede kural yok;
  vektör yazılmadı.

## four-classes
Sözleşme Örnek 1 girdisi, ayrıca hesaplandı. n 4, Q 200, k × Q = 140: popüler ⇔ 4 × adet ≥ 140 ⇔ adet ≥ 35.
Pilav 35 eşit → popüler. S = 1320 + 210 + 475 + 120 = 2125; C = 10.625. Mercimek 12 ≥ C Y; Pilav 6 < C A;
Kebap 19 ≥ C, 25 < 35 B; Salata 4 < C, 30 < 35 K. Pay 55.00, 17.50, 12.50, 15.00; toplam 1320.00, 210.00,
475.00, 120.00.

## four-classes-k080
Sütunlar grup, urun, birim_kar, satis (adet sütunu satis, katkı birim_kar); k 0.80, decimals 2.
n 5, Q = 48 + 62 + 9 + 15 + 26 = 160; k × Q = 128; popüler ⇔ 5 × adet ≥ 128 ⇔ adet ≥ 25.6: Köfte 48, Tavuk 62,
Sütlaç 26 popüler; Balık 9, Makarna 15 değil.
S = 348 + 316.2 + 102.6 + 56.25 + 104 = 927.05; C = 927.05 / 160 = 5.7940625.
Köfte 7.25 ≥ C → Y; Tavuk 5.10 < C → A; Balık 11.40 ≥ C → B; Makarna 3.75 < C → K; Sütlaç 4.00 < C → A.
Pay: 48/160 = 30 → 30.00; 62/160 = 38.75; 9/160 = 5.625 (tam yarı) → 5.63; 15/160 = 9.375 (tam yarı) → 9.38;
26/160 = 16.25. Toplam 348.00, 316.20, 102.60, 56.25, 104.00. grup ve urun sütunları aynen.

## loss-items
Sözleşme Örnek 2, ayrıca hesaplandı. n 3, Q 60, k × Q = 42: popüler ⇔ 3 × adet ≥ 42 ⇔ adet ≥ 14.
S = 270 + 120 − 30 = 360, C = 6. Ezogelin 30, 9 → Y; Lahmacun 20, 6 = C → Y; Ayran 10, −3 → K.
decimals 1: pay 50.0, 100/3 = 33.33… → 33.3, 50/3 = 16.66… → 16.7; toplam 270.0, 120.0, -30.0.

## passthrough-columns
Sözleşme Örnek 4, ayrıca hesaplandı. n 2, Q 8, k × Q = 5.6: popüler ⇔ 2 × adet ≥ 5.6: MK-12 (1) değil,
MK-14 (7) popüler. S = 3 + 14 = 17, C = 2.125. MK-12 3 ≥ C → B; MK-14 2 < C → A. decimals 0: pay 12.5 → 13,
87.5 → 88 (toplam 101, düzeltilmez); toplam 3, 14. not sütunu `""` ve `"  "` aynen. Yeni sütunlar pay, toplam,
sinif; etiketler Y, A, B, K.

## popularity-threshold
k 0.50, decimals 2, bütün katkılar 2. n 4, Q = 5 + 4 + 20 + 11 = 40, k × Q = 20: popüler ⇔ 4 × adet ≥ 20.
adet 5: 20 = 20 eşit → popüler; adet 4: 16 < 20 → az popüler (hemen dışı); 20 ve 11 popüler.
S = 80, C = 2: bütün katkılar C'ye eşit → hepsi kârlı. Sınıflar Y, B, Y, Y.
Pay 12.50, 10.00, 50.00, 27.50; toplam 10.00, 8.00, 40.00, 22.00.

## profitability-threshold
decimals 8, dört kalem, her biri adet 1: n 4, Q 4, k × Q = 2.8; 4 × 1 = 4 ≥ 2.8 → hepsi popüler.
Katkı 3, 2.99999999, 1, 5.00000001: S = 12, C = 3. 3 = C → Y; 2.99999999 < C → A; 1 → A; 5.00000001 → Y.
Pay 25.00000000 (dördü); toplam 3.00000000, 2.99999999, 1.00000000, 5.00000001.

## profitability-thirds
decimals 2, üç kalem, her biri adet 1: n 3, Q 3, 3 × 1 ≥ 2.1 → hepsi popüler.
Katkı 3.33333333, 3.33333334, 3.33333333: S = 10, C = 10/3 = 3.3333333333…
3.33333333 < C → A; 3.33333334 > C → Y; 3.33333333 → A. Yazılan toplamlar üçü de 3.33 (3.33333334 → 3.33)
ama sınıflar farklı. Pay 100/3 → 33.33 (üçü; toplam 99.99, düzeltilmez).

## popularity-factor-range
k 1, decimals 2, bütün katkılar 1: n 3, Q = 4 + 3 + 2 = 9, k × Q = 9: popüler ⇔ 3 × adet ≥ 9 ⇔ adet ≥ 3.
4 → popüler; 3 eşit → popüler; 2 → değil. C = 1, hepsi kârlı → Y, Y, B.
Pay 400/9 = 44.44…, 300/9 = 33.33…, 200/9 = 22.22… → 44.44, 33.33, 22.22 (toplam 99.99); toplam 4.00, 3.00, 2.00.
k 0.00000001, decimals 2: kalemler (adet 0, katkı 9) ve (7, 2). n 2, Q 7, k × Q = 0.00000007; 2 × 0 = 0 <
0.00000007 → adedi 0 olan az popüler; 2 × 7 = 14 → popüler. S = 14, C = 2: 9 ≥ 2 → B; 2 = C → Y.
Pay 0.00, 100.00; toplam 0 × 9 = 0 → 0.00, 14.00.
Geçersiz: k 0 (satırsız tabloda), k 1.00000001 (hemen dışı).

## single-item
Sözleşme Örnek 3, ayrıca hesaplandı: n 1, Q 12; 1 × 12 ≥ 0.70 × 12 → popüler; S = −24, C = −2 = katkı →
kârlı → Y. decimals 0: pay 100, toplam -24.

## no-rows
Sözleşme Örnek 5: columns kalem, adet, katki + pay_yuzde, toplam_katki, sinif; rows [].
Geçersiz: satırsız tabloda k 0; satırsız tabloda iki etiket aynı.

## zero-total-quantity
Geçersiz: Örnek 1 tablosunda bütün adetler `0` → Q = 0.
Hemen içi: kalemler (adet 1, katkı 2), (0, 5), (0, −1); n 3, Q 1, k × Q = 0.7: 3 × 1 = 3 ≥ 0.7 popüler;
3 × 0 = 0 < 0.7 az popüler. S = 2, C = 2: 2 = C → Y; 5 → B; −1 → K.
Pay 100.00, 0.00, 0.00; toplam 2.00, 0.00, 0 × (−1) = 0 → 0.00 (eksi sıfır yazılmaz).

## quantity-integer
Adet `12.0`, `-0`, `8.00000000`, `0.0` → 12, 0, 8, 0; katkı 1, 4, 3, 0. n 4, Q 20, k × Q = 14:
popüler ⇔ 4 × adet ≥ 14: 12 ve 8 popüler, iki sıfır değil. S = 12 + 0 + 24 + 0 = 36, C = 1.8.
12, 1 < C → A; -0, 4 ≥ C → B; 8, 3 ≥ C → Y; 0.0, 0 < C → K. Pay 60.00, 0.00, 40.00, 0.00; toplam 12.00, 0.00,
24.00, 0.00. Adet hücreleri olduğu gibi kopyalanır.
Geçersiz: Pilav adedi `35.00000001` (tam sayı değil, hemen dışı), `-1`, `""`, ` 35`.

## integer-digits-max
N = 32 dokuz. decimals 0, kalemler (1, N), (1, −N), (1, N.4). n 3, Q 3 → hepsi popüler (3 ≥ 2.1).
S = N.4, C = N.4 / 3. N ≥ C → Y; −N < C → A; N.4 ≥ C → Y. Pay 100/3 → 33 (üçü). Toplam N, -N, N.4 → N
(0.4 < 0.5). Geçersiz: (10, 10^31) → toplam 10^32 = 33 basamak; (1, N.5), decimals 0 → half_up 10^32.

## fraction-digits-max
Geçerli: profitability-threshold vektöründe 8 kesir basamaklı katkılar. Geçersiz: katkı `2.999999999` (9 kesir).

## decimals-range
decimals 0: single-item, integer-digits-max; decimals 8: profitability-threshold. Geçersiz: decimals 9.

## negative-tie
decimals 2: kalemler (1, −2.125), (3, 0.5). n 2, Q 4, k × Q = 2.8: 2 × 1 = 2 < 2.8 az popüler; 2 × 3 = 6
popüler. S = −2.125 + 1.5 = −0.625, C = −0.15625. −2.125 < C → K; 0.5 ≥ C → Y.
Pay 25.00, 75.00; toplam −2.125 tam yarı → sıfırdan uzağa -2.13; 1.50.

## negative-zero
decimals 2: kalemler (1, −0.004), (1, −0.005), (2, 0.01), (4, −0). n 4, Q 8, k × Q = 5.6: popüler ⇔ 4 × adet
≥ 5.6: adet 1 → 4 değil; 2 → 8 ve 4 → 16 popüler. S = −0.004 − 0.005 + 0.02 + 0 = 0.011, C = 0.001375.
(1, −0.004) → K; (1, −0.005) → K; (2, 0.01) ≥ C → Y; (4, −0): 0 < C → A.
Pay 12.50, 12.50, 25.00, 50.00. Toplam −0.004 → 0.00 (eksi sıfır yazılmaz); −0.005 tam yarı → -0.01;
0.02; 4 × −0 = 0 → 0.00.

## rounded-share-threshold
k 0.70, decimals 1. Kalemler (1746, 3), (1750, 3), (3504, 1), (3000, 2). n 4, Q 10000, k × Q = 7000:
popüler ⇔ 4 × adet ≥ 7000 ⇔ adet ≥ 1750. 1746 → 6984 < 7000 az popüler (pay 17.46 → yazılan 17.5 = eşik
yüzdesi 17.5, ama karşılaştırma kesin değerle); 1750 eşit → popüler; 3504 ve 3000 popüler.
S = 5238 + 5250 + 3504 + 6000 = 19992, C = 1.9992. 3 → kârlı; 1 → düşük; 2 ≥ 1.9992 → kârlı.
Sınıflar B, Y, A, Y. Pay 17.5, 17.5, 35.0, 30.0; toplam 5238.0, 5250.0, 3504.0, 6000.0.

## duplicate-names
Ayran (10, 2), Ayran (10, 2), Su (5, 1). n 3, Q 25, k × Q = 17.5: 3 × 10 = 30 popüler; 3 × 5 = 15 değil.
S = 45, C = 1.8. Ayran 2 → Y (iki satır); Su 1 → K. Pay 40.00, 40.00, 20.00; toplam 20.00, 20.00, 5.00.
Birleştirilseydi tek Ayran satırı ve iki kalemli menü olurdu.

## whitespace-names
Sütunlar kalem, " " (tek boşluk, adet), katki. Yeni sütunlar "  ", "   ", "    " (2, 3, 4 boşluk); etiketler
star " ", plowhorse "  ", puzzle "x", dog "y". decimals 0. Kalemler a (3, 2), b (1, 5). n 2, Q 4, k × Q = 2.8:
2 × 3 = 6 popüler; 2 × 1 = 2 değil. S = 11, C = 2.75: a 2 < C → A ("  "); b 5 ≥ C → B ("x").
Pay 75, 25; toplam 6, 5.

## exact-names
Sütunlar kalem, Adet, adet, katki; quantity_column `adet`; `Adet` sütununda sayı olmayan hücreler (denetlenmez,
aynen). Değerler Örnek 1 ile aynı → sınıflar star, plowhorse, puzzle, dog sırasıyla; etiketler `Yıldız`,
`yıldız`, `YILDIZ`, `yildiz` (dördü farklı). Yeni sütunlar `pay`, `Pay`, `PAY` (üçü farklı). Pay ve toplam
four-classes ile aynı.
Geçersiz: tabloda yalnız `adet` varken quantity_column `Adet`.

## equal-decimal-forms
Örnek 2 değerleri başka yazımla: k `00.700`; adet `030`, `20.0`, `10`; katkı `9.00`, `06`, `-3.0`. Sonuç
loss-items ile aynı (50.0/270.0/Y, 33.3/120.0/Y, 16.7/-30.0/K); hücreler olduğu gibi.

## negative-mean
decimals 2: (5, −1), (5, −3), (2, −10). n 3, Q 12, k × Q = 8.4: 3 × 5 = 15 popüler; 3 × 2 = 6 değil.
S = −5 − 15 − 20 = −40, C = −10/3 = −3.33…: −1 ≥ C → Y; −3 ≥ C → Y; −10 < C → K.
Pay 500/12 = 41.66… → 41.67, 41.67, 200/12 = 16.66… → 16.67 (toplam 100.01); toplam -5.00, -15.00, -20.00.

## Diğer geçersizler (sözleşme maddeleri)
İki etiket aynı (satırsız); `labels` içinde fazla alan; toplam sütunu adı geçmeyen `not`
sütunuyla aynı; share_column = class_column; quantity_column = contribution_column; fazla alan `mode`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
LB = {"star": "yıldız", "plowhorse": "at", "puzzle": "bulmaca", "dog": "köpek"}
KS = ["kalem", "adet", "katki"]
KO = KS + ["pay", "toplam", "sinif"]
Y, A, B, K = "yıldız", "at", "bulmaca", "köpek"


def ME(satirlar, k="0.70", d=2, sutunlar=KS, adet="adet", katki="katki", etiket=LB, pay="pay", toplam="toplam",
       sinif="sinif"):
    return {"table": T(sutunlar, satirlar), "quantity_column": adet, "contribution_column": katki,
            "popularity_factor": k, "decimals": d, "labels": etiket, "share_column": pay,
            "total_contribution_column": toplam, "class_column": sinif}


def SONUC(sutunlar, satirlar, ekler):
    return {"table": T(sutunlar, [s + e for s, e in zip(satirlar, ekler)])}


def KAL(*ikililer):
    return [[f"K{i + 1}", a, c] for i, (a, c) in enumerate(ikililer)]


N = "9" * 32
O1 = [["Mercimek", "110", "12"], ["Pilav", "35", "6"], ["Kebap", "25", "19"], ["Salata", "30", "4"]]
O1_EK = [["55.00", "1320.00", Y], ["17.50", "210.00", A], ["12.50", "475.00", B], ["15.00", "120.00", K]]
O2 = [["Ezogelin", "30", "9"], ["Lahmacun", "20", "6"], ["Ayran", "10", "-3"]]
O2_EK = [["50.0", "270.0", Y], ["33.3", "120.0", Y], ["16.7", "-30.0", K]]
O4 = [["MK-12", "1", "3", ""], ["MK-14", "7", "2", "  "]]
O4C = ["kod", "adet", "katki", "not"]
LB4 = {"star": "Y", "plowhorse": "A", "puzzle": "B", "dog": "K"}
K80C = ["grup", "urun", "birim_kar", "satis"]
K80 = [["Ana", "Köfte", "7.25", "48"], ["Ana", "Tavuk", "5.10", "62"], ["Ara", "Balık", "11.40", "9"],
       ["Ara", "Makarna", "3.75", "15"], ["Tatlı", "Sütlaç", "4.00", "26"]]
PT = KAL(("5", "2"), ("4", "2"), ("20", "2"), ("11", "2"))
PR = KAL(("1", "3"), ("1", "2.99999999"), ("1", "1"), ("1", "5.00000001"))
P3 = KAL(("1", "3.33333333"), ("1", "3.33333334"), ("1", "3.33333333"))
F1 = KAL(("4", "1"), ("3", "1"), ("2", "1"))
FT = KAL(("0", "9"), ("7", "2"))
ZT = KAL(("1", "2"), ("0", "5"), ("0", "-1"))
QI = KAL(("12.0", "1"), ("-0", "4"), ("8.00000000", "3"), ("0.0", "0"))
ID = KAL(("1", N), ("1", "-" + N), ("1", N + ".4"))
NT = KAL(("1", "-2.125"), ("3", "0.5"))
NZ = KAL(("1", "-0.004"), ("1", "-0.005"), ("2", "0.01"), ("4", "-0"))
RS = KAL(("1746", "3"), ("1750", "3"), ("3504", "1"), ("3000", "2"))
DN = [["Ayran", "10", "2"], ["Ayran", "10", "2"], ["Su", "5", "1"]]
WSC = ["kalem", " ", "katki"]
WS = [["a", "3", "2"], ["b", "1", "5"]]
WSL = {"star": " ", "plowhorse": "  ", "puzzle": "x", "dog": "y"}
ENC = ["kalem", "Adet", "adet", "katki"]
EN = [["Mercimek", "x", "110", "12"], ["Pilav", "", "35", "6"], ["Kebap", "-", "25", "19"], ["Salata", " ", "30", "4"]]
ENL = {"star": "Yıldız", "plowhorse": "yıldız", "puzzle": "YILDIZ", "dog": "yildiz"}
EF = [["Ezogelin", "030", "9.00"], ["Lahmacun", "20.0", "06"], ["Ayran", "10", "-3.0"]]
NM = KAL(("5", "-1"), ("5", "-3"), ("2", "-10"))


def DEGIS(satirlar, i, j, deger):
    kopya = [list(s) for s in satirlar]
    kopya[i][j] = deger
    return kopya


VEKTORLER = [
    # bölümler
    {"id": "four-classes", "case": "typical", "covers": ["four-classes", "popularity-threshold"],
     "oracle": "four-classes", "input": ME(O1), "expected": SONUC(KO, O1, O1_EK)},
    {"id": "four-classes-k080", "case": "typical", "covers": ["four-classes", "half-up-tie"],
     "oracle": "four-classes-k080",
     "input": ME(K80, k="0.80", sutunlar=K80C, adet="satis", katki="birim_kar", pay="pay_yuzde",
                 toplam="toplam_katki"),
     "expected": SONUC(K80C + ["pay_yuzde", "toplam_katki", "sinif"], K80,
                       [["30.00", "348.00", Y], ["38.75", "316.20", A], ["5.63", "102.60", B],
                        ["9.38", "56.25", K], ["16.25", "104.00", A]])},
    {"id": "loss-items", "case": "typical", "covers": ["loss-items", "profitability-threshold"],
     "oracle": "loss-items", "input": ME(O2, d=1), "expected": SONUC(KO, O2, O2_EK)},
    {"id": "passthrough-columns", "case": "typical",
     "covers": ["half-up-tie", "passthrough-columns", "shares-not-adjusted"], "oracle": "passthrough-columns",
     "input": ME(O4, d=0, sutunlar=O4C, etiket=LB4),
     "expected": SONUC(O4C + ["pay", "toplam", "sinif"], O4, [["13", "3", "B"], ["88", "14", "A"]])},
    # sınırlar
    {"id": "popularity-threshold", "case": "boundary", "covers": ["equal-contributions", "popularity-threshold"],
     "oracle": "popularity-threshold", "input": ME(PT, k="0.50"),
     "expected": SONUC(KO, PT, [["12.50", "10.00", Y], ["10.00", "8.00", B], ["50.00", "40.00", Y],
                                ["27.50", "22.00", Y]])},
    {"id": "profitability-threshold", "case": "boundary",
     "covers": ["decimals-range", "fraction-digits-max", "profitability-threshold"],
     "oracle": "profitability-threshold", "input": ME(PR, d=8),
     "expected": SONUC(KO, PR, [["25.00000000", "3.00000000", Y], ["25.00000000", "2.99999999", A],
                                ["25.00000000", "1.00000000", A], ["25.00000000", "5.00000001", Y]])},
    {"id": "profitability-thirds", "case": "boundary",
     "covers": ["profitability-threshold", "rounded-values-not-used", "shares-not-adjusted"],
     "oracle": "profitability-thirds", "input": ME(P3),
     "expected": SONUC(KO, P3, [["33.33", "3.33", A], ["33.33", "3.33", Y], ["33.33", "3.33", A]])},
    {"id": "factor-one", "case": "boundary", "covers": ["equal-contributions", "popularity-factor-range"],
     "oracle": "popularity-factor-range", "input": ME(F1, k="1"),
     "expected": SONUC(KO, F1, [["44.44", "4.00", Y], ["33.33", "3.00", Y], ["22.22", "2.00", B]])},
    {"id": "factor-tiny", "case": "boundary", "covers": ["popularity-factor-range", "zero-quantity-items"],
     "oracle": "popularity-factor-range", "input": ME(FT, k="0.00000001"),
     "expected": SONUC(KO, FT, [["0.00", "0.00", B], ["100.00", "14.00", Y]])},
    {"id": "factor-zero-no-rows", "case": "invalid", "covers": ["no-rows", "popularity-factor-range"],
     "oracle": "sozlesme", "input": ME([], k="0")},
    {"id": "factor-just-over", "case": "invalid", "covers": ["popularity-factor-range"], "oracle": "sozlesme",
     "input": ME(O1, k="1.00000001")},
    {"id": "single-item", "case": "boundary", "covers": ["decimals-range", "loss-items", "single-item"],
     "oracle": "single-item", "input": ME([["Corba", "12", "-2"]], d=0),
     "expected": SONUC(KO, [["Corba", "12", "-2"]], [["100", "-24", Y]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": ME([], pay="pay_yuzde", toplam="toplam_katki"),
     "expected": {"table": T(KS + ["pay_yuzde", "toplam_katki", "sinif"], [])}},
    {"id": "no-rows-duplicate-labels", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": ME([], etiket={**LB, "plowhorse": "yıldız"})},
    {"id": "zero-total-quantity", "case": "invalid", "covers": ["zero-total-quantity"], "oracle": "sozlesme",
     "input": ME([[s[0], "0", s[2]] for s in O1])},
    {"id": "total-quantity-one", "case": "boundary",
     "covers": ["negative-zero", "zero-quantity-items", "zero-total-quantity"], "oracle": "zero-total-quantity",
     "input": ME(ZT), "expected": SONUC(KO, ZT, [["100.00", "2.00", Y], ["0.00", "0.00", B], ["0.00", "0.00", K]])},
    {"id": "quantity-integer-forms", "case": "boundary",
     "covers": ["equal-decimal-forms", "quantity-integer", "zero-quantity-items"], "oracle": "quantity-integer",
     "input": ME(QI),
     "expected": SONUC(KO, QI, [["60.00", "12.00", A], ["0.00", "0.00", B], ["40.00", "24.00", Y],
                                ["0.00", "0.00", K]])},
    {"id": "quantity-just-fractional", "case": "invalid", "covers": ["quantity-integer"], "oracle": "sozlesme",
     "input": ME(DEGIS(O1, 1, 1, "35.00000001"))},
    {"id": "quantity-negative", "case": "invalid", "covers": ["quantity-integer"], "oracle": "sozlesme",
     "input": ME(DEGIS(O1, 1, 1, "-1"))},
    {"id": "quantity-empty", "case": "invalid", "oracle": "sozlesme", "input": ME(DEGIS(O1, 1, 1, ""))},
    {"id": "quantity-leading-space", "case": "invalid", "oracle": "sozlesme", "input": ME(DEGIS(O1, 1, 1, " 35"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": ME(ID, d=0), "expected": SONUC(KO, ID, [["33", N, Y], ["33", "-" + N, A], ["33", N, Y]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": ME([["Tek", "10", "1" + "0" * 31]], d=0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": ME([["Tek", "1", N + ".5"]], d=0)},
    {"id": "contribution-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": ME(DEGIS(O1, 1, 2, "2.999999999"))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ME(O1, d=9)},
    # uçlar
    {"id": "negative-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "negative-tie",
     "input": ME(NT), "expected": SONUC(KO, NT, [["25.00", "-2.13", K], ["75.00", "1.50", Y]])},
    {"id": "negative-zero", "case": "edge", "covers": ["half-up-tie", "negative-zero"], "oracle": "negative-zero",
     "input": ME(NZ),
     "expected": SONUC(KO, NZ, [["12.50", "0.00", K], ["12.50", "-0.01", K], ["25.00", "0.02", Y],
                                ["50.00", "0.00", A]])},
    {"id": "rounded-share-threshold", "case": "edge", "covers": ["rounded-values-not-used"],
     "oracle": "rounded-share-threshold", "input": ME(RS, d=1),
     "expected": SONUC(KO, RS, [["17.5", "5238.0", B], ["17.5", "5250.0", Y], ["35.0", "3504.0", A],
                                ["30.0", "6000.0", Y]])},
    {"id": "duplicate-names", "case": "edge", "covers": ["duplicate-names"], "oracle": "duplicate-names",
     "input": ME(DN), "expected": SONUC(KO, DN, [["40.00", "20.00", Y], ["40.00", "20.00", Y], ["20.00", "5.00", K]])},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": ME(WS, d=0, sutunlar=WSC, adet=" ", etiket=WSL, pay="  ", toplam="   ", sinif="    "),
     "expected": SONUC(WSC + ["  ", "   ", "    "], WS, [["75", "6", "  "], ["25", "5", "x"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": ME(EN, sutunlar=ENC, etiket=ENL, pay="pay", toplam="Pay", sinif="PAY"),
     "expected": SONUC(ENC + ["pay", "Pay", "PAY"], EN,
                       [["55.00", "1320.00", "Yıldız"], ["17.50", "210.00", "yıldız"], ["12.50", "475.00", "YILDIZ"],
                        ["15.00", "120.00", "yildiz"]])},
    {"id": "quantity-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": ME(O1, adet="Adet")},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": ME(EF, k="00.700", d=1), "expected": SONUC(KO, EF, O2_EK)},
    {"id": "negative-mean", "case": "edge", "covers": ["negative-mean", "shares-not-adjusted"],
     "oracle": "negative-mean", "input": ME(NM),
     "expected": SONUC(KO, NM, [["41.67", "-5.00", Y], ["41.67", "-15.00", Y], ["16.67", "-20.00", K]])},
    # önkoşullar ve şema
    {"id": "labels-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": ME(O1, etiket={**LB, "other": "diğer"})},
    {"id": "new-column-is-unnamed-column", "case": "invalid", "oracle": "sozlesme",
     "input": ME(O4, d=0, sutunlar=O4C, etiket=LB4, toplam="not")},
    {"id": "new-columns-equal", "case": "invalid", "oracle": "sozlesme", "input": ME(O1, pay="sinif")},
    {"id": "same-quantity-contribution", "case": "invalid", "oracle": "sozlesme", "input": ME(O1, katki="adet")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**ME(O1), "mode": "x"}},
]
