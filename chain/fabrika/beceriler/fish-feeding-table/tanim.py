from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "fish-feeding-table"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each pond or cage's fish biomass (kg) and daily feed (kg/day) from count, mean weight (g) and "
            "water temperature, using the one matching band of a caller-given feeding rate table, exactly.")
GOVDE = (
    "Her satırda (havuz/kafes) balık sayısı N, ortalama ağırlık W (gram/balık) ve su sıcaklığı t (°C) değerlerinden, "
    "istekte verilen `feeding_table` oran tablosunda W ve t'yi içeren tek bandın oranıyla (r, biyokütlenin "
    "yüzdesi/gün) biyokütleyi ve günlük yemi hesaplar; `biomass_kg`, `feeding_rate`, `feed_kg_day` sütunlarını bu "
    "sırayla tablonun sonuna ekler. Beceriye hiçbir oran gömülü değildir. Kaynak: Piper ve diğ., Fish Hatchery "
    "Management, U.S. Fish and Wildlife Service, 1982 (kamu malı) genel yöntemi: günlük yem = biyokütle × oran / 100.\n\n"
    "Girdi: `table`, `count_column`, `weight_column`, `temperature_column` (üç ad birbirinden farklı), "
    "`feeding_table` (ortak tablo), `decimals` (JSON tam sayısı 0–8); altısı da zorunludur, başka alan yoktur.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). N tam sayı "
    "değerli ve ≥ 0 (`12000.0` geçerli, `12000.5` geçersiz); W > 0; t işaretli olabilir.\n"
    "- `feeding_table` sütunları birebir `weight_min`, `weight_max`, `temp_min`, `temp_max`, `rate` (sıra serbest; "
    "başka sütunlar bulunabilir ve denetlenmez). Her bant satırında 0 ≤ `weight_min` < `weight_max`, "
    "`temp_min` < `temp_max`, 0 ≤ `rate` ≤ 100.\n"
    "- Bantlar yarı açıktır: `weight_min` ≤ W < `weight_max` ve `temp_min` ≤ t < `temp_max`; karşılaştırma sayısal "
    "değerle. İki bant hem ağırlıkta hem sıcaklıkta kesişirse (uç uca değme kesişme değildir; birebir aynı iki bant "
    "kesişir) girdi geçersizdir; bu denetim ana tablo satırsız olsa da yapılır. Bantlar arasında boşluk olabilir, "
    "ama her ana tablo satırı tam bir bantla eşleşmelidir (N = 0 olsa da); eşleşmeyen tek satır girdiyi geçersiz "
    "yapar. Bant sırası sonucu değiştirmez.\n"
    "- Kesin hesap (kayan nokta yok): B = N × W / 1000 (kg); F = B × r / 100 (kg/gün, yuvarlanmamış B'den). B ve F "
    "ayrı ayrı `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz). Yuvarlanmış B ya da F ≥ 10^32 ise girdi "
    "geçersizdir.\n"
    "- `feeding_rate`, eşleşen bandın `rate` hücresinin olduğu gibi kopyasıdır (`1.50`, `007`, `-0` değişmez).\n"
    "- Çıkış: ana tablonun sütunları ve hücreleri değişmeden, ardından üç yeni sütun; satır sayısı ve sırası aynı; "
    "satırlar bağımsızdır (yinelenen satır ayrı hesaplanır). `feeding_table` çıkışa yazılmaz.\n\n"
    "Önkoşullar: her satır (iki tabloda da) başlık genişliğindedir; adı geçen üç sütun ana tabloda vardır; "
    "`biomass_kg`, `feeding_rate`, `feed_kg_day` ana tabloda yoktur. Ad eşleşmesi birebir dizgi eşitliğidir "
    "(kırpma yok, harf duyarlı; `\" \"` geçerli ad). Adı geçmeyen sütunların hücreleri denetlenmez. Kurala uymayan "
    "tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız ana tablo: yalnız üç sütun adı eklenir; "
    "oran tablosu, `decimals`, sütun varlığı ve ad çakışmaları yine denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "count_column", "weight_column", "temperature_column", "feeding_table", "decimals"],
    "description": "Havuz/kafes tablosu, balık sayısı, ortalama ağırlık (g) ve su sıcaklığı (°C) sütunlarının adları, "
                   "yemleme oranı bant tablosu ve kesir basamağı.",
    "properties": {
        "table": TABLO, "count_column": SUTUN_ADI, "weight_column": SUTUN_ADI, "temperature_column": SUTUN_ADI,
        "feeding_table": TABLO,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-order-extra", "multi-band"]
SINIRLAR = ["band-conditions", "count-zero", "decimals-range", "integer-digits-max", "no-match", "no-rows",
            "overlap", "rate-range", "temp-band-edges", "weight-band-edges", "weight-positive"]
UCLAR = ["band-order", "duplicate-rows", "equal-decimal-forms", "exact-names", "half-up-tie", "negative-temperature",
         "negative-zero", "not-a-tie", "rate-text-copy", "unchecked-cells", "unrounded-biomass"]
KAPSAM = {
    "multi-band": "Sözleşme örneği 1: dört kafes, beş bantlı tablo; W = 50 ve t = 20 alt sınır olarak üst banda gider.",
    "column-order-extra": "Sözleşme örneği 2: oran tablosunun sütun sırası farklı ve fazladan açıklama sütunu var; "
                          "`12000.0` tam sayı sayılır.",
    "weight-band-edges": "W = `weight_min` banda dahil, W = `weight_max` sonraki banda gider, `weight_max` − "
                         "0.00000001 aynı bantta kalır; son bandın üst sınırı (1000) INVALID_INPUT.",
    "temp-band-edges": "t = `temp_min` dahil, t = `temp_max` sonraki banda, `temp_max` − 0.00000001 aynı bantta; "
                       "en alt bandın 0.00000001 altı (9.99999999) INVALID_INPUT.",
    "count-zero": "N `0`, `-0` geçerli (yem 0); `12000.0` tam sayı; N `-1` ve `12000.00000001` INVALID_INPUT.",
    "weight-positive": "W 0.00000001 geçerli; W `0` ve `-0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "Yuvarlanmış 32 tam basamaklı `biomass_kg` geçerli; yuvarlamayla 10^32'ye ulaşma ve "
                          "33 basamaklı biyokütle INVALID_INPUT.",
    "rate-range": "`rate` 0 ve 100 geçerli; 100.00000001 ve -0.00000001 INVALID_INPUT.",
    "band-conditions": "`weight_min` `-0` (= 0) geçerli, -0.00000001 INVALID_INPUT; 0.00000001 genişliğinde "
                       "ağırlık ve sıcaklık bandı geçerli; `weight_min` = `weight_max` ya da `temp_min` = "
                       "`temp_max` INVALID_INPUT.",
    "overlap": "Uç uca ve köşeden değen bantlar geçerli; 0.00000001 kesişme, birebir aynı bant ve satırsız ana "
               "tabloda kesişme INVALID_INPUT.",
    "no-match": "Bantlar arası boşluk serbest; boşluğa düşen satır (N = 0 olsa da) ve ana tabloda satır varken "
                "satırsız oran tablosu INVALID_INPUT.",
    "no-rows": "Satırsız ana tablo: üç sütun adı eklenir, `rows` boş; oran tablosu da satırsız olabilir; "
               "kesişen bant ve `Rate` adı yine INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: B 0.125 → 0.13, F 0.005 → 0.01, F 0.075 → 0.08.",
    "unrounded-biomass": "F yuvarlanmamış B'den: B 12.345 → 12.35 ama F 1.2345 → 1.23 (yuvarlanmış B'den 1.24 "
                         "olurdu).",
    "not-a-tie": "Yarıya en yakın ama yarı olmayan değerler: 0.12499999 → 0.12, 0.12500001 → 0.13.",
    "rate-text-copy": "`feeding_rate` hücre metninin kopyası: `1.50`, `007`, `-0`, `100.00000000`, `0.0`.",
    "negative-zero": "N `-0`, `rate` `-0` ve t `-0` sıfırdır; hesaplanan sütunlarda `-0.00` değil `0.00`.",
    "equal-decimal-forms": "`050.0`, `0200`, `020.00`, `01000`, `1000.000`, `50.00000000`, `050` sayısal değeriyle "
                           "karşılaştırılır ve hesaplanır; ana tablo hücreleri olduğu gibi kalır.",
    "negative-temperature": "Eksi sıcaklık bantları; `-0` üst sınırlı bant ile `0` alt sınırlı bant uç uca değer; "
                            "t `-0` ikinci banda gider.",
    "duplicate-rows": "Birebir aynı iki satır ayrı ayrı hesaplanır.",
    "unchecked-cells": "Adı geçmeyen ana tablo sütunlarında ve oran tablosunun fazladan sütununda `\"\"`, `abc`, "
                       "`1e2` denetlenmez.",
    "exact-names": "`\" \"` sütun adı geçerli; `Biomass_kg` ve `rate` adlı ana tablo sütunları sorun değil; `N` ile "
                   "`n` ayrı sütun.",
    "band-order": "Oran tablosu satırları ters sırada verildiğinde sonuç aynı.",
}
ORNEK_GECERLI = "multi-band"
ORNEK_GECERSIZ = "row-in-gap"
OGRETI = ("Biyokütle N × W / 1000 kg, günlük yem biyokütle × oran / 100 kg'dır; oran, istekteki tablodan W ve t'yi "
          "içeren tek yarı açık banttan okunur. Bantlar kesişemez; boşluğa düşen tek satır bütün girdiyi geçersiz "
          "yapar, en yakın bant seçilmez. Hesap kesindir ve yalnız sonda, B ve F ayrı ayrı `half_up` ile yuvarlanır; "
          "F yuvarlanmamış B'den hesaplanır.")
KAYNAK = ("Yöntem: R. G. Piper ve diğ., Fish Hatchery Management, U.S. Fish and Wildlife Service, 1982 (kamu malı), "
          "yemleme bölümündeki genel tanım: günlük yem = biyokütle × vücut ağırlığı yüzdesi / 100, oran büyüklük ve "
          "sıcaklığa göre tablodan. Vektörlerdeki bütün oranlar sözleşme için uydurulmuştur; hiçbir yemleme "
          "tablosundan alınmamıştır. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (bant seçimi elle, "
          "çarpma ve yuvarlama elle); yalnız aritmetik denetimi için `fractions.Fraction` ile B, F ve yarım farkı "
          "ayrıca karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda: önce yarı açık kurala göre bant (weight_min ≤ W < weight_max, temp_min ≤ t <
temp_max), sonra B = N × W / 1000 ve F = B × r / 100 kesin olarak, en sonda B ve F ayrı ayrı `decimals` basamağına
`half_up` (tam yarıda sıfırdan uzağa). Çıkış satırı = ana tablo satırı + [biomass_kg, feeding_rate, feed_kg_day].

Ortak oran tablosu BANT (sözleşme örneği 1), sütunlar weight_min, weight_max, temp_min, temp_max, rate:
b1 0–50 / 10–20 / `4`; b2 0–50 / 20–30 / `6`; b3 50–200 / 10–20 / `2.5`; b4 50–200 / 20–30 / `3.5`;
b5 200–1000 / 10–30 / `1.50`.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunları sınayan vektör yok):
- Hesaplanan sayılar kanonik yazılır: tam kısımda baştaki sıfır yok, 1'den küçük değerde `0.` ile başlar
  (sözleşme örnekleri böyle; açık kural yok).
- `feeding_table`'ın fazladan bir sütununun adı `biomass_kg`, `feeding_rate` ya da `feed_kg_day` olursa ne olacağı
  yazılı değil (ad çakışması kuralı yalnız ana tabloyu anar); vektör yok.
- F ≤ B olduğundan (r ≤ 100) yalnız `feed_kg_day`'in 32 tam basamağı aştığı bir girdi kurulamaz; F için ayrı sınır
  vektörü yok.
- Yinelenen JSON anahtarı (`INVALID_JSON`) vektör girdisi bir JSON nesnesi olduğundan yazılamaz.
- `decimals` için JSON `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığında `2.0` → `2` olur ve
  girdi geçerli hâle gelir. Sözleşmedeki `decimals` `2.0` kuralı bu yüzden vektörle sınanmıyor.
- Sözleşme girdi satırında "beş alanın hepsi zorunludur" der ama altı alan sayar (table, üç sütun adı,
  feeding_table, decimals); altısı da zorunlu sayıldı. Eksik `decimals` vektörü yazılmadı.
- `weight_min` `-0`: sözleşme karşılaştırmanın sayısal olduğunu ve `-0` = 0 olduğunu söyler; bu yüzden 0 ≤ `-0`
  sağlanır ve geçerli sayıldı.

## multi-band
Sözleşme örneği 1 (decimals 2), tablo BANT.
K1 N 10000, W 35, t 18 → b1 (0 ≤ 35 < 50, 10 ≤ 18 < 20) → r `4`; B = 350 → 350.00; F = 350 × 4 / 100 = 14 → 14.00.
K2 N 5000, W 50, t 20 → b4 (W = 50 alt sınır, t = 20 alt sınır) → r `3.5`; B = 250 → 250.00; F = 8.75 → 8.75.
K3 N 1234, W 333.3, t 25.5 → b5 → r `1.50`; B = 411.2922 → 411.29; F = 6.169383 → 6.17.
K4 N 0, W 120, t 12 → b3 → r `2.5`; B 0 → 0.00; F 0 → 0.00.

## column-order-extra
Sözleşme örneği 2 (decimals 2). Oran tablosu sütunları rate, weight_min, weight_max, temp_min, temp_max, aciklama.
P1 N 5, W 25, t 15 → bant 0–50/10–20, r `4`; B = 0.125 → tam yarı → 0.13; F = 0.125 × 4 / 100 = 0.005 → 0.01.
P2 N `12000.0` = 12000, W 199.99, t 29.99 → bant 50–200/20–30, r `3.5`; B = 2399.88 → 2399.88;
F = 2399.88 × 3.5 / 100 = 83.9958 → 84.00. Hücre `12000.0` çıkışta değişmez.

## band-edges
Tablo BANT, decimals 2. Ağırlık kenarları t = 15 ve N = 1000 ile (B = W):
A1 W 0.00000001 → b1, r `4`; B 0.00000001 → 0.00; F 0.0000000004 → 0.00.
A2 W 49.99999999 → b1; B → 50.00; F = 1.9999999996 → 2.00.
A3 W 50 → b3 (`weight_max` 50 dahil değil), r `2.5`; B 50.00; F 1.25.
A4 W 199.99999999 → b3; B → 200.00; F = 4.99999999975 → 5.00.
A5 W 200 → b5, r `1.50`; B 200.00; F 3 → 3.00.
A6 W 999.99999999 → b5; B → 1000.00; F = 14.99999999985 → 15.00.
Sıcaklık kenarları W = 100 ile (b3/b4) ve N sıfır biçimleri:
B1 N 0, t 10 → b3, r `2.5`; B 0.00; F 0.00. B2 N `-0`, t 19.99999999 → b3, r `2.5`; 0.00; 0.00.
B3 N `12000.0`, t 20 → b4, r `3.5`; B = 1200 → 1200.00; F = 42 → 42.00.
B4 N 1000, t 29.99999999 → b4, r `3.5`; B 100.00; F 3.50.
Dış: W 1000 (b5 üst sınırı dahil değil, sonrası bant yok) ve t 9.99999999 (en alt temp_min 10) → INVALID_INPUT.

## decimals-zero
Sözleşme örneği 1, BANT satırları ters sırada (b5, b4, b3, b2, b1), decimals 0 (nokta yok).
K1 B 350 → 350; F 14 → 14. K2 B 250 → 250; F 8.75 → 9. K3 B 411.2922 → 411; F 6.169383 → 6. K4 0; 0.
Bant seçimi sıradan bağımsız: oranlar `4`, `3.5`, `1.50`, `2.5` örnek 1 ile aynı.

## decimals-eight
Tablo BANT, decimals 8.
D1 N 1234, W 333.3, t 25.5 → b5, r `1.50`; B = 411.2922 → 411.29220000; F = 6.169383 → 6.16938300.
D2 N 3, W 0.33333333, t 15 → b1, r `4`; B = 0.99999999 / 1000 = 0.00099999999 → 8. basamaktan sonra 999 →
yukarı → 0.00100000; F = 0.00099999999 × 0.04 = 0.0000399999996 → 0.00004000.
decimals 9 ve -1 → INVALID_INPUT (şema).

## integer-digits-max
Tek bant: weight_min 0, weight_max 99999999999999999999999999999999.99999999, temp_min 0, temp_max 30, rate `1`.
decimals 0. Q = 99999999999999999999999999999999 (32 dokuz).
X1 N 1000, W Q.4 → B = Q.4 → Q (32 tam basamak, geçerli); F = Q.4 / 100 = 999…999.994 (30 dokuz) → yukarı →
10^30 = 1 ve 30 sıfır.
X2 N Q, W 1 → B = Q / 1000 = 29 dokuz .999 → 10^29 = 1 ve 29 sıfır; F = B / 100 = 27 dokuz .99999 → 10^27.
Dış: X1'de W Q.5 → B = Q.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT. N Q, W 5000 → B = 5 × Q =
499999999999999999999999999999995 (33 basamak) → INVALID_INPUT.

## band-min-width
Oran tablosu: m1 `-0`–0.00000001 / 10–20 / `9`; m2 0.00000001–1000 / -0.00000001–0 / `100`;
m3 0.00000001–1000 / 0–40 / `0`. m1 ile m2/m3 ağırlıkta uç uca (0.00000001), m2 ile m3 sıcaklıkta uç uca (0):
kesişme yok. m1'e hiçbir satır düşmez (W > 0 ve 0.00000001 basamağında W < 0.00000001 olamaz); geçerli bant
olarak bulunması yeter. decimals 2, N 1000 (B = W).
M1 W 10, t -0.00000001 → m2, r `100`; B 10.00; F = 10 × 100 / 100 = 10 → 10.00.
M2 W 10, t `-0` (= 0) → m3, r `0`; B 10.00; F 0.00.
M3 W 0.00000001, t 15 → m3 (weight_min 0.00000001 dahil), r `0`; B 0.00000001 → 0.00; F 0.00.
Dış: weight_min -0.00000001, `rate` 100.00000001 ya da -0.00000001, weight_min = weight_max (1000–1000) ya da
temp_min = temp_max (10–10) → INVALID_INPUT.

## no-rows
Sözleşme örnek 3: örnek 2 ana tablosu satırsız → yedi sütun, rows [].

## no-rows-empty-feeding
Örnek 3'ün devamı: ana tablo ve oran tablosu satırsız → aynı yedi sütun, rows [].
Satırsızken kesişen bant ya da `Rate` sütun adı → INVALID_INPUT.

## touching-and-gaps
Oran tablosu: g1 0–50/10–20 `4`; g2 50–100/10–20 `3` (g1 ile ağırlıkta uç uca); g3 0–50/20–30 `5` (g1 ile
sıcaklıkta uç uca); g4 100–200/20–30 `7` (g2 ile yalnız köşe 100/20'de değer); g5 300–400/10–30 `2`. Boşluklar:
50–100/20–30, 100–200/10–20, 200–300. Kesişme yok. decimals 2, N 1000 (B = W).
G1 W 50, t 19.99999999 → g2; B 50.00; F 1.50. G2 W 49.99999999, t 20 → g3; B 50.00; F 2.4999999995 → 2.50.
G3 W 100, t 20 → g4; B 100.00; F 7.00. G4 W 99.99999999, t 19.99999999 → g2; B → 100.00; F 2.9999999997 → 3.00.
G5 W 300, t 10 → g5; B 300.00; F 6.00.
Dış: N 0, W 50, t 20 (boşluk 50–100/20–30) → INVALID_INPUT (N 0 olsa da eşleşmeli).
Kesişme dışı: 0–50/10–20 ile 49.99999999–100/10–20 (0.00000001 kesişir) → INVALID_INPUT.

## unrounded-biomass
Tek bant 0–1000 / 0–40 / `10`, decimals 2, t 15.
U1 N 12345, W 1 → B = 12.345 → 12.35; F = 12.345 × 10 / 100 = 1.2345 → 1.23 (yuvarlanmış 12.35'ten 1.235 → 1.24
olurdu).
U2 N 1, W 124.99999 → B = 0.12499999 → 0.12; F = 0.012499999 → 0.01.
U3 N 1, W 125.00001 → B = 0.12500001 → 0.13; F = 0.012500001 → 0.01.
U4 N 1, W 125 → B = 0.125 → tam yarı → 0.13; F = 0.0125 → 0.01.

## rate-text-copy
Oran tablosu (sıcaklık hep 0–40): 0–10 `1.50`; 10–20 `007`; 20–30 `-0`; 30–40 `100.00000000`; 40–50 `0.0`.
decimals 2, N 1000 (B = W), t 15.
R1 W 5 → `1.50`; B 5.00; F = 5 × 1.5 / 100 = 0.075 → tam yarı → 0.08.
R2 W 15 → `007` (= 7); B 15.00; F 1.05.
R3 W 25 → `-0`; B 25.00; F 0 → 0.00 (`-0.00` değil).
R4 W 35 → `100.00000000`; B 35.00; F 35.00.
R5 W 45 → `0.0`; B 45.00; F 0.00.
`feeding_rate` her satırda hücre metni olduğu gibi.

## equal-decimal-forms
Oran tablosu BANT'ın b1 weight_max'ı `50.00000000`, b3 weight_min'i `050` yazılmış hâli (değerler aynı, b1 ile b3
uç uca). decimals 2.
E1 N `01000` = 1000, W `050.0` = 50, t 15 → b3, r `2.5`; B 50.00; F 1.25.
E2 N `1000.000` = 1000, W `0200` = 200, t `020.00` = 20 → b5, r `1.50`; B 200.00; F 3.00.
E3 N `-0.0` = 0, W 49.99999999, t `10.0` = 10 → b1 (< 50.00000000), r `4`; B 0.00; F 0.00.
Ana tablo hücreleri olduğu gibi kalır.

## negative-temperature
Oran tablosu (ağırlık hep 0–1000): -20 – -5 `0.5`; -5 – `-0` `1`; 0–10 `2`. İkinci ve üçüncü bant 0'da uç uca
(`-0` = 0). decimals 2, N 1000, W 100 → B 100.00.
t -20 → `0.5`, F 0.50. t -5 → `1` (alt sınır dahil), F 1.00. t -0.00000001 → `1`, F 1.00. t `-0` (= 0, ikinci
bandın üst sınırı dahil değil) → `2`, F 2.00. t 9.99999999 → `2`, F 2.00.

## exact-names
Ana tablo sütunları `" "`, `n`, `N`, `W`, `t`, `Biomass_kg`, `rate`; count_column `" "`. Oran tablosu BANT ve
sonda fazladan `not` sütunu (`1e2`, `""`, `abc`, `" "`, `-`; denetlenmez). İki birebir aynı satır:
N (`" "`) 2000, W 35, t 18 → b1, r `4`; B = 70 → 70.00; F = 2.8 → 2.80. `n`, `N`, `Biomass_kg`, `rate`
sütunlarındaki `abc`, `""`, `x` denetlenmez; çıkışta olduğu gibi. İki satır ayrı ayrı aynı sonucu alır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
FTC = ["weight_min", "weight_max", "temp_min", "temp_max", "rate"]
YENI = ["biomass_kg", "feeding_rate", "feed_kg_day"]
ANA = ["kafes", "N", "W", "t"]
Q = "9" * 32
BANT = [["0", "50", "10", "20", "4"], ["0", "50", "20", "30", "6"], ["50", "200", "10", "20", "2.5"],
        ["50", "200", "20", "30", "3.5"], ["200", "1000", "10", "30", "1.50"]]
K = [["K1", "10000", "35", "18"], ["K2", "5000", "50", "20"], ["K3", "1234", "333.3", "25.5"],
     ["K4", "0", "120", "12"]]


def G(satirlar, bantlar=None, ondalik=2, sutunlar=ANA, ft_sutunlar=FTC, n="N", w="W", t="t"):
    return {"table": T(sutunlar, satirlar), "count_column": n, "weight_column": w, "temperature_column": t,
            "feeding_table": T(ft_sutunlar, BANT if bantlar is None else bantlar), "decimals": ondalik}


def S(satirlar, sonuclar, sutunlar=ANA):
    return {"table": T(sutunlar + YENI, [s + r for s, r in zip(satirlar, sonuclar)])}


def DEGIS(satirlar, i, j, deger):
    yeni = [list(s) for s in satirlar]
    yeni[i][j] = deger
    return yeni


E1 = G(K)
P = [["P1", "5", "25", "15"], ["P2", "12000.0", "199.99", "29.99"]]
PC = ["havuz", "adet", "gram", "sicaklik"]
PFC = ["rate", "weight_min", "weight_max", "temp_min", "temp_max", "aciklama"]
PF = [["4", "0", "50", "10", "20", ""], ["3.5", "50", "200", "20", "30", "yaz"]]
EP = lambda satirlar, bantlar=PF: G(satirlar, bantlar, 2, PC, PFC, "adet", "gram", "sicaklik")  # noqa: E731
KENAR = [["A1", "1000", "0.00000001", "15"], ["A2", "1000", "49.99999999", "15"], ["A3", "1000", "50", "15"],
         ["A4", "1000", "199.99999999", "15"], ["A5", "1000", "200", "15"], ["A6", "1000", "999.99999999", "15"],
         ["B1", "0", "100", "10"], ["B2", "-0", "100", "19.99999999"], ["B3", "12000.0", "100", "20"],
         ["B4", "1000", "100", "29.99999999"]]
BUYUK = [["0", Q + ".99999999", "0", "30", "1"]]
X = [["X1", "1000", Q + ".4", "15"], ["X2", Q, "1", "15"]]
MW = [["-0", "0.00000001", "10", "20", "9"], ["0.00000001", "1000", "-0.00000001", "0", "100"],
      ["0.00000001", "1000", "0", "40", "0"]]
M = [["M1", "1000", "10", "-0.00000001"], ["M2", "1000", "10", "-0"], ["M3", "1000", "0.00000001", "15"]]
GB = [["0", "50", "10", "20", "4"], ["50", "100", "10", "20", "3"], ["0", "50", "20", "30", "5"],
      ["100", "200", "20", "30", "7"], ["300", "400", "10", "30", "2"]]
GR = [["G1", "1000", "50", "19.99999999"], ["G2", "1000", "49.99999999", "20"], ["G3", "1000", "100", "20"],
      ["G4", "1000", "99.99999999", "19.99999999"], ["G5", "1000", "300", "10"]]
KES = [["0", "50", "10", "20", "4"], ["49.99999999", "100", "10", "20", "3"]]
U = [["U1", "12345", "1", "15"], ["U2", "1", "124.99999", "15"], ["U3", "1", "125.00001", "15"],
     ["U4", "1", "125", "15"]]
RT = [["0", "10", "0", "40", "1.50"], ["10", "20", "0", "40", "007"], ["20", "30", "0", "40", "-0"],
      ["30", "40", "0", "40", "100.00000000"], ["40", "50", "0", "40", "0.0"]]
R = [["R1", "1000", "5", "15"], ["R2", "1000", "15", "15"], ["R3", "1000", "25", "15"], ["R4", "1000", "35", "15"],
     ["R5", "1000", "45", "15"]]
EB = [["0", "50.00000000", "10", "20", "4"], ["0", "50", "20", "30", "6"], ["050", "200", "10", "20", "2.5"],
      ["50", "200", "20", "30", "3.5"], ["200", "1000", "10", "30", "1.50"]]
ER = [["E1", "01000", "050.0", "15"], ["E2", "1000.000", "0200", "020.00"], ["E3", "-0.0", "49.99999999", "10.0"]]
NB = [["0", "1000", "-20", "-5", "0.5"], ["0", "1000", "-5", "-0", "1"], ["0", "1000", "0", "10", "2"]]
NR = [["T1", "1000", "100", "-20"], ["T2", "1000", "100", "-5"], ["T3", "1000", "100", "-0.00000001"],
      ["T4", "1000", "100", "-0"], ["T5", "1000", "100", "9.99999999"]]
AC = [" ", "n", "N", "W", "t", "Biomass_kg", "rate"]
AR = [["2000", "abc", "", "35", "18", "", "x"], ["2000", "abc", "", "35", "18", "", "x"]]
NOTLU = [b + [n] for b, n in zip(BANT, ["1e2", "", "abc", " ", "-"])]
TEK = lambda oran: [["0", "1000", "0", "40", oran]]  # noqa: E731

VEKTORLER = [
    {"id": "multi-band", "case": "typical", "covers": ["multi-band", "overlap", "temp-band-edges",
                                                        "weight-band-edges"], "oracle": "multi-band",
     "input": E1,
     "expected": S(K, [["350.00", "4", "14.00"], ["250.00", "3.5", "8.75"], ["411.29", "1.50", "6.17"],
                       ["0.00", "2.5", "0.00"]])},
    {"id": "column-order-extra", "case": "typical", "covers": ["column-order-extra", "half-up-tie",
                                                                "unchecked-cells"],
     "oracle": "column-order-extra", "input": EP(P),
     "expected": S(P, [["0.13", "4", "0.01"], ["2399.88", "3.5", "84.00"]], PC)},
    # sınırlar
    {"id": "band-edges", "case": "boundary", "covers": ["count-zero", "negative-zero", "temp-band-edges",
                                                         "weight-band-edges", "weight-positive"],
     "oracle": "band-edges", "input": G(KENAR),
     "expected": S(KENAR, [["0.00", "4", "0.00"], ["50.00", "4", "2.00"], ["50.00", "2.5", "1.25"],
                           ["200.00", "2.5", "5.00"], ["200.00", "1.50", "3.00"], ["1000.00", "1.50", "15.00"],
                           ["0.00", "2.5", "0.00"], ["0.00", "2.5", "0.00"], ["1200.00", "3.5", "42.00"],
                           ["100.00", "3.5", "3.50"]])},
    {"id": "weight-above-last-band", "case": "invalid", "covers": ["no-match", "weight-band-edges"],
     "oracle": "sozlesme", "input": G(DEGIS(K, 0, 2, "1000"))},
    {"id": "temp-below-band", "case": "invalid", "covers": ["no-match", "temp-band-edges"], "oracle": "sozlesme",
     "input": G(DEGIS(K, 0, 3, "9.99999999"))},
    {"id": "count-negative", "case": "invalid", "covers": ["count-zero"], "oracle": "sozlesme",
     "input": G(DEGIS(K, 0, 1, "-1"))},
    {"id": "count-not-integer", "case": "invalid", "covers": ["count-zero"], "oracle": "sozlesme",
     "input": G(DEGIS(K, 0, 1, "12000.00000001"))},
    {"id": "weight-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": G(DEGIS(K, 0, 2, "0"))},
    {"id": "weight-negative-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": G(DEGIS(K, 0, 2, "-0"))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["band-order", "decimals-range"], "oracle": "decimals-zero",
     "input": G(K, BANT[::-1], 0),
     "expected": S(K, [["350", "4", "14"], ["250", "3.5", "9"], ["411", "1.50", "6"], ["0", "2.5", "0"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": G([["D1", "1234", "333.3", "25.5"], ["D2", "3", "0.33333333", "15"]], ondalik=8),
     "expected": S([["D1", "1234", "333.3", "25.5"], ["D2", "3", "0.33333333", "15"]],
                   [["411.29220000", "1.50", "6.16938300"], ["0.00100000", "4", "0.00004000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(K, ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(K, ondalik=-1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(X, BUYUK, 0),
     "expected": S(X, [[Q, "1", "1" + "0" * 30], ["1" + "0" * 29, "1", "1" + "0" * 27]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G([["X1", "1000", Q + ".5", "15"]], BUYUK, 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G([["X3", Q, "5000", "15"]], BUYUK, 0)},
    {"id": "band-min-width", "case": "boundary", "covers": ["band-conditions", "negative-zero", "rate-range",
                                                             "temp-band-edges"],
     "oracle": "band-min-width", "input": G(M, MW),
     "expected": S(M, [["10.00", "100", "10.00"], ["10.00", "0", "0.00"], ["0.00", "0", "0.00"]])},
    {"id": "weight-min-negative", "case": "invalid", "covers": ["band-conditions"], "oracle": "sozlesme",
     "input": G(K, DEGIS(BANT, 0, 0, "-0.00000001"))},
    {"id": "band-weight-equal", "case": "invalid", "covers": ["band-conditions"], "oracle": "sozlesme",
     "input": G(K, BANT + [["1000", "1000", "10", "20", "2"]])},
    {"id": "band-temp-equal", "case": "invalid", "covers": ["band-conditions"], "oracle": "sozlesme",
     "input": G(K, BANT + [["1000", "2000", "10", "10", "1"]])},
    {"id": "rate-above-max", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": G(K, DEGIS(BANT, 4, 4, "100.00000001"))},
    {"id": "rate-below-zero", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": G(K, DEGIS(BANT, 2, 4, "-0.00000001"))},
    {"id": "touching-and-gaps", "case": "boundary", "covers": ["no-match", "overlap", "temp-band-edges",
                                                                "weight-band-edges"],
     "oracle": "touching-and-gaps", "input": G(GR, GB),
     "expected": S(GR, [["50.00", "3", "1.50"], ["50.00", "5", "2.50"], ["100.00", "7", "7.00"],
                        ["100.00", "3", "3.00"], ["300.00", "2", "6.00"]])},
    {"id": "row-in-gap", "case": "invalid", "covers": ["count-zero", "no-match"], "oracle": "sozlesme",
     "input": G(GR + [["G0", "0", "50", "20"]], GB)},
    {"id": "feeding-empty-with-rows", "case": "invalid", "covers": ["no-match"], "oracle": "sozlesme",
     "input": G(K, [])},
    {"id": "overlap-weight", "case": "invalid", "covers": ["overlap"], "oracle": "sozlesme",
     "input": G([["O1", "1000", "10", "15"]], KES)},
    {"id": "overlap-identical", "case": "invalid", "covers": ["overlap"], "oracle": "sozlesme",
     "input": G(K, BANT + [BANT[0]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": EP([]), "expected": S([], [], PC)},
    {"id": "no-rows-empty-feeding", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows-empty-feeding",
     "input": EP([], []), "expected": S([], [], PC)},
    {"id": "overlap-no-rows", "case": "invalid", "covers": ["no-rows", "overlap"], "oracle": "sozlesme",
     "input": G([], KES)},
    {"id": "rate-capitalized-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], ft_sutunlar=FTC[:4] + ["Rate"])},
    # uçlar
    {"id": "unrounded-biomass", "case": "edge", "covers": ["half-up-tie", "not-a-tie", "unrounded-biomass"],
     "oracle": "unrounded-biomass", "input": G(U, TEK("10")),
     "expected": S(U, [["12.35", "10", "1.23"], ["0.12", "10", "0.01"], ["0.13", "10", "0.01"],
                       ["0.13", "10", "0.01"]])},
    {"id": "rate-text-copy", "case": "edge", "covers": ["half-up-tie", "negative-zero", "rate-text-copy"],
     "oracle": "rate-text-copy", "input": G(R, RT),
     "expected": S(R, [["5.00", "1.50", "0.08"], ["15.00", "007", "1.05"], ["25.00", "-0", "0.00"],
                       ["35.00", "100.00000000", "35.00"], ["45.00", "0.0", "0.00"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "negative-zero"],
     "oracle": "equal-decimal-forms", "input": G(ER, EB),
     "expected": S(ER, [["50.00", "2.5", "1.25"], ["200.00", "1.50", "3.00"], ["0.00", "4", "0.00"]])},
    {"id": "negative-temperature", "case": "edge", "covers": ["negative-temperature", "negative-zero"],
     "oracle": "negative-temperature", "input": G(NR, NB),
     "expected": S(NR, [["100.00", "0.5", "0.50"], ["100.00", "1", "1.00"], ["100.00", "1", "1.00"],
                        ["100.00", "2", "2.00"], ["100.00", "2", "2.00"]])},
    {"id": "exact-names", "case": "edge", "covers": ["duplicate-rows", "exact-names", "unchecked-cells"],
     "oracle": "exact-names", "input": G(AR, NOTLU, 2, AC, FTC + ["not"], " "),
     "expected": S(AR, [["70.00", "4", "2.80"], ["70.00", "4", "2.80"]], AC)},
    # önkoşullar ve şema
    {"id": "output-name-exists", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": G([s + ["1"] for s in K], sutunlar=ANA + ["feed_kg_day"])},
    {"id": "same-column-two-params", "case": "invalid", "oracle": "sozlesme",
     "input": G([["S1", "100", "100", "15"]], n="W")},
    {"id": "weight-cell-space", "case": "invalid", "oracle": "sozlesme",
     "input": G(DEGIS(K, 0, 2, " 35"))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**E1, "rate_column": "rate"}},
]
