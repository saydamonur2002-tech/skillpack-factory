from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "epef-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute broiler flock livability percent, feed conversion ratio and European Production Efficiency "
            "Factor per row, exactly, and append them as new columns of the shared table. Use it for flock reports.")
GOVDE = (
    "Her satırda (bir sürü/kümes partisi) konulan civciv sayısı (`placed_column`), kesimde canlı hayvan sayısı "
    "(`alive_column`), ortalama canlı ağırlık (`weight_column`), kesim yaşı (`age_column`) ve toplam tüketilen yemden "
    "(`feed_column`) yaşama gücünü (%), yem dönüşüm oranını (FCR) ve Avrupa verim faktörünü (EPEF) hesaplar; sabit "
    "adlı `livability`, `fcr` ve `epef` sütunlarını bu sırayla tablonun sonuna ekler. Girdi sütunları, hücreleri ve "
    "satır sırası değişmez. Kaynak: etlik piliç yetiştiriciliğinde yaygın yayımlanmış genel tanımlar (EPEF, "
    "\"European Production Efficiency Factor\"); ırk tablosu ya da hedef değer gömülü değildir.\n\n"
    "Girdi: `table`, beş sütun adı ve `decimals` (0–8 JSON tam sayısı); yedisi zorunlu, başka alan yok. Beş sütun adı "
    "tabloda vardır ve birbirinden farklıdır.\n\n"
    "Birimler: konulan ve canlı adet; ağırlık kg/hayvan; yaş gün; yem kg (partinin toplam yemi). Beceri birim "
    "dönüşümü yapmaz; ağırlık gram verilirse sonuç yanlış çıkar. `livability` yüzdedir (`96.00` = %96); `fcr` ve "
    "`epef` birimsizdir.\n\n"
    "Değerler: ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır). Konulan tam sayı değerli ve ≥ 1 (`20000.0` geçerli, `20000.5` geçersiz); canlı tam sayı değerli ve "
    "1 ≤ canlı ≤ konulan (canlı `0` ya da `-0` geçersizdir: FCR'nin paydası sıfır olur); ağırlık > 0; yaş tam sayı "
    "değerli ve ≥ 1; yem > 0. Boş, boşluklu, `+`, üslü ya da virgüllü hücre geçersizdir. Adı geçmeyen sütunların "
    "hücreleri denetlenmez.\n\n"
    "Hesap: kayan nokta yok, kesin kesir. L = canlı / konulan × 100; FCR = yem / (canlı × ağırlık); EPEF = L × ağırlık "
    "× 100 / (yaş × FCR), L ve FCR'nin yuvarlanmamış kesin değerleriyle. Üç değer ayrı ayrı, tek adımda `decimals` "
    "basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok); sıfıra yuvarlanan değer `0.00` gibi yazılır, `-0` yazılmaz. Yuvarlanmış değerlerden "
    "birinin tam kısmı 10^32'ye ulaşırsa girdi geçersizdir.\n\n"
    "Önkoşullar: `livability`, `fcr` ya da `epef` adlı sütun tabloda varsa (birebir, harf duyarlı) girdi geçersizdir. "
    "Ad eşleşmesi birebir dizgi eşitliğidir (kırpma ve normalleştirme yok). Satırlar bağımsızdır; toplama ya da teklik "
    "denetimi yoktur. Satırsız tablo: yalnız üç ad eklenir; `decimals`, sütun varlığı ve ad çakışmaları yine "
    "denetlenir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "placed_column", "alive_column", "weight_column", "age_column", "feed_column", "decimals"],
    "description": "Tablo; konulan, canlı, ortalama ağırlık, kesim yaşı ve toplam yem sütunlarının adları; kesir basamağı.",
    "properties": {
        "table": TABLO, "placed_column": SUTUN_ADI, "alive_column": SUTUN_ADI, "weight_column": SUTUN_ADI,
        "age_column": SUTUN_ADI, "feed_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["batches-with-notes", "multi-flock", "single-flock"]
SINIRLAR = ["age-min", "alive-range", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "integer-valued", "no-rows", "placed-min", "positive-weight-feed"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-epef", "half-up-tie", "names-exact", "unnamed-cells",
         "zero-rounded"]
KAPSAM = {
    "multi-flock": "Sözleşme Örnek 1: üç kümes, decimals 2, sonsuz ondalıklı EPEF, yaşama gücü 100.",
    "batches-with-notes": "Sözleşme Örnek 2: decimals 0, tam yarı, `1000.0` ve `38.0` tam sayı, adı geçmeyen boş hücre.",
    "single-flock": "Sözleşme Örnek 3: tek parti, decimals 3.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `\"2\"` ve eksik alan INVALID_INPUT.",
    "alive-range": "Canlı 1 ve canlı = konulan geçerli; canlı `0`, `-0` ve konulan + 1 INVALID_INPUT.",
    "placed-min": "Konulan 1 geçerli; konulan 0 INVALID_INPUT.",
    "age-min": "Yaş 1 geçerli; yaş 0 INVALID_INPUT.",
    "integer-valued": "`100.00000000`, `97.0`, `20000.0`, `19200.00`, `42.0` tam sayı sayılır; `100.00000001`, "
                      "`96.5`, `42.5` INVALID_INPUT.",
    "positive-weight-feed": "Ağırlık ve yem `0.00000001` geçerli; ağırlık `0`, yem `-0.0` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamaklı ağırlık INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `fcr` ve `epef` geçerli; FCR tam 10^32, yuvarlamayla 10^32 ve EPEF tam "
                          "10^32 INVALID_INPUT.",
    "no-rows": "Sözleşme Örnek 4: yalnız üç ad eklenir; satırsızken decimals 9 ve `epef` sütunu INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: L 0.125 → 0.13, FCR 2.125 → 2.13, EPEF 1.125 → 1.13, FCR 5·10^-9 → "
                   "0.00000001; yarının hemen altı aşağı.",
    "exact-epef": "EPEF yuvarlanmış L ya da FCR'den değil kesin değerlerden: 202.02 (yanlış yol 202.03), 599.40 "
                  "(yanlış yol 598.80).",
    "zero-rounded": "Sıfıra yuvarlanan FCR ya da EPEF `0.00000000` yazılır.",
    "decimal-forms": "`020000`, `02.450`, `077616.0`, `1000.00`, `2.35000000` sayısal değerleriyle; hücreler aynen.",
    "duplicate-rows": "Aynı kümes adı ve birebir aynı satırlar ayrı ayrı hesaplanır.",
    "names-exact": "`Canli` ile `canli` farklı; `\" \"` geçerli ad; `EPEF` ve `Livability` girdi sütunları sorun değil.",
    "unnamed-cells": "Adı geçmeyen sütunlarda `abc`, boş, `1e3`, `-`, `\" \"` denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "multi-flock"
ORNEK_GECERSIZ = "alive-zero"
OGRETI = ("Yaşama gücü kesimde canlı hayvanın konulan civcive oranıdır; FCR toplam yemin kesimde canlı hayvanların "
          "toplam ağırlığına oranıdır; EPEF yaşama gücü × ortalama ağırlık × 100'ün yaş × FCR'ye bölümüdür. Üçü kesin "
          "kesirle hesaplanır ve yalnız sonda ayrı ayrı bir kez yuvarlanır; EPEF yuvarlanmış L ya da FCR'den "
          "hesaplanmaz. Kesimde canlı hayvan yoksa FCR tanımsızdır ve girdi reddedilir.")
KAYNAK = ("Tanımlar: etlik piliç yetiştiriciliğinde yaygın yayımlanmış genel formüller (yaşama gücü %, FCR, EPEF / "
          "European Broiler Index); ırk performans tablosu ya da hedef değer kopyalanmadı. Beklenen sonuçlar beceri "
          "koşusundan önce elle bölme ve çarpmayla hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32
BIR31 = "1" + "0" * 31          # 10^31
W14 = "9" * 14                  # 10^14 − 1
ON14 = "1" + "0" * 14           # 10^14
E_W14 = "99999999999998" + "0" * 13 + "10000"   # (10^14 − 1)² × 10^4 = 10^32 − 2·10^18 + 10^4

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: L = canlı / konulan × 100; FCR = yem / (canlı × ağırlık); EPEF = L × ağırlık × 100 / (yaş × FCR),
L ve FCR kesin (yuvarlanmamış). Üçü ayrı ayrı `decimals` basamağına half_up (tam yarıda sıfırdan uzağa) yuvarlanır ve
tam o kadar kesir basamağıyla yazılır. Kesin EPEF ayrıca canlı² × ağırlık² × 10000 / (konulan × yaş × yem) olarak
denetlendi. Çıkış sütunları: girdi sütunları, sonra `livability`, `fcr`, `epef`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor, yalnız örnekle gösteriyor ya da çelişiyor):
- Sözleşmenin "Hesap yolu" bölümündeki ayraç içi eşitlik "EPEF kesin olarak canlı × ağırlık² × 10000 / (konulan ×
  yaş × yem)" yanlıştır; 1–3. adımlardan çıkan eşitlik canlı² × ağırlık² × 10000 / (konulan × yaş × yem)'dir.
  Sözleşmenin örnekleri (339.39, 403.03, 857.14, 304, 371, 329.736) 1–3. adımlarla tutar; vektörler bağlayıcı
  1–3. adımlarla yazıldı. Canlı ≠ 1 olan her satır iki formülü ayırır (ör. alive-range 7/7 satırı: 277.78; yanlış
  eşitlik 39.68 verirdi).
- Yazılan sayıların tam kısmı baştaki sıfırsızdır, 1'den küçük değer `0` ile başlar (`0.70`, `0.00000000`);
  sözleşme bunu yalnız örneklerle gösteriyor.
- `decimals` için JSON `2.0` geçersizdir (sözleşmede açık), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- Konulan alt sınırının hemen dışı (0) canlı ≥ 1 ile birlikte canlı ≤ konulan kuralını da bozar; konulan < 1'i tek
  başına sınayan geçerli bir girdi yoktur.
- Yinelenen JSON anahtarı (`INVALID_JSON`) vectors.json'da ifade edilemez; vektörlenmedi.

## multi-flock
Sözleşme Örnek 1, decimals 2.
K1: L = 19200/20000 × 100 = 96 → 96.00; FCR = 77616 / 47040 = 1.65 → 1.65; EPEF = 96 × 2.45 × 100 / (42 × 1.65) =
23520 / 69.3 = 11200/33 = 339.3939… → 339.39.
K2: L = 95 → 95.00; FCR = 43890 / 26600 = 1.65; EPEF = 26600 / 66 = 13300/33 = 403.0303… → 403.03.
K3: L = 100 → 100.00; FCR = 7350 / 10500 = 0.7 → 0.70; EPEF = 21000 / 24.5 = 6000/7 = 857.142857… → 857.14.

## batches-with-notes
Sözleşme Örnek 2, decimals 0.
T1: L = 7/8 × 100 = 87.5 → 88 (tam yarı); FCR = 31.5 / 17.5 = 1.8 → 2; EPEF = 87.5 × 2.5 × 100 / (40 × 1.8) =
21875/72 = 303.819… → 304 (yuvarlanmışlardan 275 çıkardı).
T2: `1000.0` = 1000, `38.0` = 38. L = 97 → 97; FCR = 3841.2 / 2328 = 1.65 → 2; EPEF = 23280 / 62.7 = 77600/209 =
371.29… → 371. `not` sütunu (boş, `x`) aynen.

## single-flock
Sözleşme Örnek 3, decimals 3. L = 98.5 → 98.500; FCR = 4166.55 / 2314.75 = 1.8 → 1.800; EPEF = 23147.5 / 70.2 =
231475/702 = 329.736467… → 329.736.

## decimals-range
decimals 0, Örnek 1 girdisi: K1 96, FCR 1.65 → 2, EPEF 339.39… → 339; K2 95, 2, 403.03… → 403; K3 100, 0.7 → 1,
857.14… → 857. Nokta yazılmaz.
decimals 8, Örnek 1 girdisi: K1 96.00000000, 1.65000000, 11200/33 = 339.39393939|39… → 339.39393939;
K2 95.00000000, 1.65000000, 13300/33 = 403.03030303|03… → 403.03030303; K3 100.00000000, 0.70000000,
6000/7 = 857.14285714|2857… → 857.14285714.
decimals 9, -1, `"2"`, eksik `decimals` → INVALID_INPUT. Satırsızken decimals 9 → INVALID_INPUT.

## alive-range
decimals 2. Kapsar: alive-range, placed-min, age-min.
A: konulan 3, canlı 1 (alt sınır), ağırlık 3, yaş 1 (alt sınır), yem 1. L = 100/3 = 33.333… → 33.33; FCR = 1/3 →
0.33; EPEF = (100/3) × 3 × 100 / (1 × 1/3) = 10000 × 3 = 30000 → 30000.00.
B: konulan 7 = canlı 7, ağırlık 2, yaş 40, yem 25.2. L = 100 → 100.00; FCR = 25.2 / 14 = 1.8 → 1.80;
EPEF = 100 × 2 × 100 / (40 × 1.8) = 20000/72 = 277.777… → 277.78.
C: konulan 1 (alt sınır) = canlı 1, ağırlık 2.5, yaş 40, yem 4.5. L 100.00; FCR = 4.5 / 2.5 = 1.8 → 1.80;
EPEF = 25000/72 = 347.222… → 347.22.
Dışı: canlı `0`, canlı `-0`, canlı 20001 > konulan 20000 → INVALID_INPUT. Konulan `0` → INVALID_INPUT. Yaş `0` →
INVALID_INPUT.

## integer-valued
decimals 2. Satır 1: konulan `100.00000000` = 100, canlı `97.0` = 97, ağırlık 2.4, yaş `38.00000000` = 38, yem
384.12. L = 97 → 97.00; FCR = 384.12 / 232.8 = 1.65; EPEF = 97 × 2.4 × 100 / (38 × 1.65) = 23280 / 62.7 = 77600/209
= 371.2918… → 371.29.
Satır 2: `20000.0`, `19200.00`, 2.45, `42.0`, 77616 → Örnek 1 K1: 96.00, 1.65, 339.39. Hücreler aynen kalır.
Dışı: konulan `100.00000001`, canlı `96.5`, yaş `42.5` → INVALID_INPUT.

## positive-weight-feed
decimals 8. Kapsar: positive-weight-feed, fraction-digits-max, half-up-tie, zero-rounded.
1: 1, 1, ağırlık 0.00000001, yaş 1, yem 0.00000001. L 100.00000000; FCR = 1 → 1.00000000; EPEF = 100 × 10^-8 × 100
/ (1 × 1) = 0.0001 → 0.00010000.
2: 1, 1, ağırlık 2, yaş 1, yem 0.00000001. FCR = 10^-8 / 2 = 0.000000005 → tam yarı → 0.00000001; EPEF = 100 × 2 ×
100 / (5·10^-9) = 4·10^12 → 4000000000000.00000000.
3: 1, 1, ağırlık 0.00000001, yaş 1, yem 1. FCR = 10^8 → 100000000.00000000; EPEF = 10^-4 / 10^8 = 10^-12 →
0.00000000.
4: konulan 3, canlı 2, ağırlık 1.23456789, yaş 1, yem 1.23456789. L = 200/3 = 66.66666666|67 → 66.66666667;
FCR = 1.23456789 / 2.46913578 = 0.5 → 0.50000000; EPEF = (200/3) × 1.23456789 × 100 / 0.5 = 40000 × 1.23456789 / 3
= 49382.7156 / 3 = 16460.9052 → 16460.90520000.
Dışı: ağırlık `0`, yem `-0.0` → INVALID_INPUT; ağırlık `2.123456789` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
decimals 8. Tümünde konulan 1, canlı 1, yaş 1 → L 100.00000000.
1: ağırlık 1, yem N32.99999999 (N32 = 32 dokuz) → FCR = N32.99999999 (32 tam basamak, yuvarlama yok); EPEF = 10^4 /
yem ≈ 10^-28 → 0.00000000.
2: ağırlık 10^14 − 1 (14 dokuz), yem 1 → FCR = 1/(10^14 − 1) ≈ 10^-14 → 0.00000000; EPEF = 100 × w × 100 / (1 / w) =
w² × 10^4 = (10^28 − 2·10^14 + 1) × 10^4 = 10^32 − 2·10^18 + 10^4 = 99999999999998000000000000010000 (32 basamak)
→ .00000000 ekiyle.
3: ağırlık 1, yem 10^31 → FCR = 10^31 (32 basamak) → 10000000000000000000000000000000.00000000; EPEF = 10^-27 →
0.00000000.
Dışı: yem 10^31, ağırlık 0.1 → FCR = 10^32 → INVALID_INPUT. Satır 1 girdisi decimals 7 → FCR N32.99999999 → 8.
basamak 9 → yukarı → 10^32 → INVALID_INPUT. Ağırlık 10^14, yem 1 → EPEF = 10^28 × 10^4 = 10^32 → INVALID_INPUT.

## no-rows
Sözleşme Örnek 4: Örnek 1 sütunları, rows [] → sütunlar + livability, fcr, epef; rows []. Satırsızken decimals 9 ve
tabloda `epef` sütunu → INVALID_INPUT.

## half-up-tie
decimals 2.
1: konulan 800, canlı 1, ağırlık 2, yaş 1, yem 4.25. L = 0.125 → 0.13 (tam yarı); FCR = 4.25 / 2 = 2.125 → 2.13 (tam
yarı); EPEF = 0.125 × 2 × 100 / (1 × 2.125) = 25 / 2.125 = 11.7647… → 11.76.
2: 1, 1, ağırlık 0.03, yaş 8, yem 1. L 100.00; FCR = 1 / 0.03 = 33.333… → 33.33; EPEF = 100 × 0.03 × 100 / (8 ×
100/3) = 300 / (800/3) = 9/8 = 1.125 → 1.13 (tam yarı).
3: aynı, yem 1.00000001. FCR = 33.3333336… → 33.33; EPEF = 9 / (8 × 1.00000001) = 1.1249999887… → 1.12 (yarının
altı).

## exact-epef
decimals 2.
1: konulan 3, canlı 2, ağırlık 2, yaş 40, yem 6.6. L = 66.666… → 66.67; FCR = 6.6 / 4 = 1.65; EPEF = (200/3) × 2 ×
100 / (40 × 1.65) = (40000/3) / 66 = 40000/198 = 202.0202… → 202.02. Yuvarlanmış L ile 66.67 × 200 / 66 =
202.0303… → 202.03 (yanlış yol).
2: 1, 1, ağırlık 3, yaş 30, yem 5.005. L 100.00; FCR = 5.005 / 3 = 1.668333… → 1.67; EPEF = 100 × 3 × 100 / (30 ×
5.005/3) = 30000 / 50.05 = 599.4005994… → 599.40. Yuvarlanmış FCR ile 30000 / 50.1 = 598.80 (yanlış yol).

## decimal-forms
decimals 2. `020000`, `019200`, `02.450`, `042`, `077616.0` = Örnek 1 K1 → 96.00, 1.65, 339.39.
`1000.00`, `0985`, `2.35000000`, `39.0`, `4166.550` = Örnek 3 → L 98.5 → 98.50; FCR 1.8 → 1.80; EPEF
329.736467… → 329.74. Girdi hücreleri olduğu gibi kalır.

## duplicate-rows
decimals 2. İki birebir aynı K1 satırı (Örnek 1): her biri 96.00, 1.65, 339.39. Üçüncü K1: canlı 18000, yem 72765:
L = 90 → 90.00; FCR = 72765 / (18000 × 2.45) = 72765 / 44100 = 1.65; EPEF = 90 × 2.45 × 100 / (42 × 1.65) =
22050 / 69.3 = 220500/693 = 318.1818… → 318.18.

## names-exact
decimals 2. Sütunlar Canli, canli, konulan, " ", yas, yem, EPEF, Livability, not; alive_column `canli`,
weight_column `" "`. Satır 1 = Örnek 1 K2 değerleri → 95.00, 1.65, 403.03. Satır 2 = Örnek 1 K3 → 100.00, 0.70,
857.14. `Canli`, `EPEF`, `Livability`, `not` hücreleri (`abc`, boş, `x`, `-`, `1e3`, `" "`) denetlenmez, aynen
taşınır; `EPEF` ve `Livability` sabit adlarla çakışmaz.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIK = ["livability", "fcr", "epef"]
S1 = ["kumes", "konulan", "canli", "agirlik", "yas", "yem"]
S5 = ["konulan", "canli", "agirlik", "yas", "yem"]


def EP(satirlar, ondalik=2, sutunlar=S1, p="konulan", a="canli", w="agirlik", g="yas", f="yem"):
    return {"table": T(sutunlar, satirlar), "placed_column": p, "alive_column": a, "weight_column": w,
            "age_column": g, "feed_column": f, "decimals": ondalik}


def VEK(kimlik, durum, covers, kehanet, satirlar, sonuclar, ondalik, **kw):
    girdi = EP(satirlar, ondalik, **kw)
    return {"id": kimlik, "case": durum, "covers": covers, "oracle": kehanet, "input": girdi,
            "expected": SONUC(girdi["table"]["columns"] + CIK, EK(satirlar, sonuclar))}


def GEC(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


ORNEK1 = [["K1", "20000", "19200", "2.45", "42", "77616"], ["K2", "10000", "9500", "2.8", "40", "43890"],
          ["K3", "5000", "5000", "2.1", "35", "7350"]]
ORNEK2_S = ["parti", "P", "A", "W", "G", "Y", "not"]
ORNEK2 = [["T1", "8", "7", "2.5", "40", "31.5", ""], ["T2", "1000.0", "970", "2.4", "38.0", "3841.2", "x"]]
ORNEK2_AD = {"sutunlar": ORNEK2_S, "p": "P", "a": "A", "w": "W", "g": "G", "f": "Y"}
ORNEK3_S = ["k", "p", "a", "w", "g", "y"]
ORNEK3_AD = {"sutunlar": ORNEK3_S, "p": "p", "a": "a", "w": "w", "g": "g", "f": "y"}
K1 = ORNEK1[0]
K2 = ORNEK1[1]
BIR = lambda w, f: ["1", "1", w, "1", f]  # noqa: E731  konulan 1, canlı 1, yaş 1


def BOZ(indeks, deger):
    """Örnek 1 K2 satırından sonra K1'in bir hücresi bozulmuş ikinci satır."""
    satir = list(K1)
    satir[indeks] = deger
    return EP([K2, satir])


ADLAR_S = ["Canli", "canli", "konulan", " ", "yas", "yem", "EPEF", "Livability", "not"]

VEKTORLER = [
    VEK("multi-flock", "typical", ["alive-range", "multi-flock"], "multi-flock", ORNEK1,
        [("96.00", "1.65", "339.39"), ("95.00", "1.65", "403.03"), ("100.00", "0.70", "857.14")], 2),
    VEK("batches-with-notes", "typical", ["batches-with-notes", "exact-epef", "half-up-tie", "integer-valued",
                                          "unnamed-cells"], "batches-with-notes", ORNEK2,
        [("88", "2", "304"), ("97", "2", "371")], 0, **ORNEK2_AD),
    VEK("single-flock", "typical", ["single-flock"], "single-flock",
        [["S1", "1000", "985", "2.35", "39", "4166.55"]], [("98.500", "1.800", "329.736")], 3, **ORNEK3_AD),
    # sınırlar
    VEK("decimals-zero", "boundary", ["decimals-range"], "decimals-range", ORNEK1,
        [("96", "2", "339"), ("95", "2", "403"), ("100", "1", "857")], 0),
    VEK("decimals-eight", "boundary", ["decimals-range"], "decimals-range", ORNEK1,
        [("96.00000000", "1.65000000", "339.39393939"), ("95.00000000", "1.65000000", "403.03030303"),
         ("100.00000000", "0.70000000", "857.14285714")], 8),
    GEC("decimals-nine", EP(ORNEK1, 9), ["decimals-range"]),
    GEC("decimals-negative", EP(ORNEK1, -1), ["decimals-range"]),
    GEC("decimals-string", EP(ORNEK1, "2"), ["decimals-range"]),
    GEC("decimals-missing", {k: v for k, v in EP(ORNEK1).items() if k != "decimals"}, ["decimals-range"]),
    VEK("alive-range", "boundary", ["age-min", "alive-range", "placed-min"], "alive-range",
        [["3", "1", "3", "1", "1"], ["7", "7", "2", "40", "25.2"], ["1", "1", "2.5", "40", "4.5"]],
        [("33.33", "0.33", "30000.00"), ("100.00", "1.80", "277.78"), ("100.00", "1.80", "347.22")], 2,
        sutunlar=S5),
    GEC("alive-zero", BOZ(2, "0"), ["alive-range"]),
    GEC("alive-negative-zero", BOZ(2, "-0"), ["alive-range"]),
    GEC("alive-over-placed", BOZ(2, "20001"), ["alive-range"]),
    GEC("placed-zero", BOZ(1, "0"), ["placed-min"]),
    GEC("age-zero", BOZ(4, "0"), ["age-min"]),
    VEK("integer-valued", "boundary", ["decimal-forms", "integer-valued"], "integer-valued",
        [["100.00000000", "97.0", "2.4", "38.00000000", "384.12"], ["20000.0", "19200.00", "2.45", "42.0", "77616"]],
        [("97.00", "1.65", "371.29"), ("96.00", "1.65", "339.39")], 2, sutunlar=S5),
    GEC("placed-fraction", EP([["T", "100.00000001", "97", "2.4", "38", "384.12"]]), ["integer-valued"]),
    GEC("alive-fraction", BOZ(2, "96.5"), ["integer-valued"]),
    GEC("age-fraction", BOZ(4, "42.5"), ["integer-valued"]),
    VEK("positive-weight-feed", "boundary", ["fraction-digits-max", "half-up-tie", "positive-weight-feed",
                                             "zero-rounded"], "positive-weight-feed",
        [BIR("0.00000001", "0.00000001"), BIR("2", "0.00000001"), BIR("0.00000001", "1"),
         ["3", "2", "1.23456789", "1", "1.23456789"]],
        [("100.00000000", "1.00000000", "0.00010000"), ("100.00000000", "0.00000001", "4000000000000.00000000"),
         ("100.00000000", "100000000.00000000", "0.00000000"), ("66.66666667", "0.50000000", "16460.90520000")], 8,
        sutunlar=S5),
    GEC("weight-zero", BOZ(3, "0"), ["positive-weight-feed"]),
    GEC("feed-negative-zero", BOZ(5, "-0.0"), ["positive-weight-feed"]),
    GEC("fraction-digits-over", BOZ(3, "2.123456789"), ["fraction-digits-max"]),
    VEK("integer-digits-max", "boundary", ["integer-digits-max", "zero-rounded"], "integer-digits-max",
        [BIR("1", N32 + ".99999999"), BIR(W14, "1"), BIR("1", BIR31)],
        [("100.00000000", N32 + ".99999999", "0.00000000"), ("100.00000000", "0.00000000", E_W14 + ".00000000"),
         ("100.00000000", BIR31 + ".00000000", "0.00000000")], 8, sutunlar=S5),
    GEC("fcr-over", EP([BIR("0.1", BIR31)], 8, sutunlar=S5), ["integer-digits-max"]),
    GEC("fcr-over-by-rounding", EP([BIR("1", N32 + ".99999999")], 7, sutunlar=S5), ["integer-digits-max"]),
    GEC("epef-over", EP([BIR(ON14, "1")], 0, sutunlar=S5), ["integer-digits-max"]),
    VEK("no-rows", "boundary", ["no-rows"], "no-rows", [], [], 2),
    GEC("no-rows-bad-decimals", EP([], 9), ["decimals-range", "no-rows"]),
    GEC("no-rows-fixed-name", EP([], 2, sutunlar=S1 + ["epef"]), ["no-rows"]),
    # uçlar
    VEK("half-up-tie", "edge", ["half-up-tie"], "half-up-tie",
        [["800", "1", "2", "1", "4.25"], ["1", "1", "0.03", "8", "1"], ["1", "1", "0.03", "8", "1.00000001"]],
        [("0.13", "2.13", "11.76"), ("100.00", "33.33", "1.13"), ("100.00", "33.33", "1.12")], 2, sutunlar=S5),
    VEK("exact-epef", "edge", ["exact-epef"], "exact-epef",
        [["3", "2", "2", "40", "6.6"], ["1", "1", "3", "30", "5.005"]],
        [("66.67", "1.65", "202.02"), ("100.00", "1.67", "599.40")], 2, sutunlar=S5),
    VEK("decimal-forms", "edge", ["decimal-forms"], "decimal-forms",
        [["020000", "019200", "02.450", "042", "077616.0"], ["1000.00", "0985", "2.35000000", "39.0", "4166.550"]],
        [("96.00", "1.65", "339.39"), ("98.50", "1.80", "329.74")], 2, sutunlar=S5),
    VEK("duplicate-rows", "edge", ["duplicate-rows"], "duplicate-rows",
        [K1, list(K1), ["K1", "20000", "18000", "2.45", "42", "72765"]],
        [("96.00", "1.65", "339.39"), ("96.00", "1.65", "339.39"), ("90.00", "1.65", "318.18")], 2),
    VEK("names-exact", "edge", ["names-exact", "unnamed-cells"], "names-exact",
        [["abc", "9500", "10000", "2.8", "40", "43890", "x", "", "1e3"],
         ["", "5000", "5000", "2.1", "35", "7350", "-", "abc", " "]],
        [("95.00", "1.65", "403.03"), ("100.00", "0.70", "857.14")], 2, sutunlar=ADLAR_S, w=" "),
    # önkoşullar ve şema
    GEC("same-column", EP(ORNEK1, a="konulan")),
    GEC("unknown-column", EP(ORNEK1, g="Yas")),
    GEC("fixed-name-livability", EP([K1 + ["x"]], sutunlar=S1 + ["livability"])),
    GEC("feed-empty-cell", BOZ(5, "")),
    GEC("extra-field", {**EP(ORNEK1), "output_column": "x"}),
]
