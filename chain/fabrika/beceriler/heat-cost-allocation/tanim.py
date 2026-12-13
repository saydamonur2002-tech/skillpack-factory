from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "heat-cost-allocation"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split one central heating cost into a common part (by a given ratio, allocated by a weight column) and a "
            "consumption part (allocated by a meter reading column) with the largest remainder method, in exact "
            "units of 10^-decimals, and append common, consumption and total cost columns.")
GOVDE = (
    "Tek bir toplam ısınma giderini (`amount`, T) verilen ortak oranla (`common_ratio`, r) ortak kısım ve tüketim "
    "kısmı olarak ikiye ayırır. Ortak kısım `weight_column` ağırlıklarına (m² ya da arsa payı), tüketim kısmı "
    "`reading_column` pay ölçer okumalarına (dönem tüketimi) göre, birbirinden bağımsız olarak en büyük kalan "
    "(Hamilton) yöntemiyle `decimals` (d) biriminin (10^−d) katları olarak satırlara dağıtılır. Tablonun sonuna "
    "sırasıyla `common_cost`, `consumption_cost`, `total_cost` sütunları eklenir; diğer sütunlar, hücreler ve satır "
    "sırası değişmez. Bir satır bir bağımsız bölümdür; tutar sütun değil tek parametredir. Gruplama, birden çok "
    "dönem, sıcak su ayrımı, tahmini tüketim, en az/en çok pay ve gömülü oran yoktur.\n\n"
    "Girdi: `table`, `weight_column`, `reading_column`, `amount`, `common_ratio`, `decimals`; altısı zorunlu, başka "
    "alan yok. Tutar, oran, ağırlık ve okuma ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` "
    "sıfırdır; baştaki sıfırlar geçerlidir). Oran yüzde değil orandır (%30 → `0.30`).\n\n"
    "Hesap (kesin kesir, kayan nokta yok): U = T × 10^d; ortak birim U_o = T × r × 10^d, `half_up` ile tam sayıya "
    "yuvarlanır (tam yarıda yukarı; becerinin tek yuvarlaması); tüketim birimi U_t = U − U_o. Her kısım için kota "
    "qᵢ = N × vᵢ / V, taban ⌊qᵢ⌋, artan L = N − Σ⌊qᵢ⌋ birim kalanı en büyük L satıra birer birim verilir; eşit "
    "kalanda tablo sırasında önce gelen önce alır; değeri sıfır olan satır birim almaz. Toplam pay = ortak pay + "
    "tüketim payı (yeniden yuvarlama yok). Sütun toplamları tam U_o/10^d, U_t/10^d ve T'dir. Değerler tam d kesir "
    "basamağıyla yazılır (d 0 ise nokta yok); `-0` yazılmaz.\n\n"
    "Önkoşullar: T ≥ 0 ve T × 10^d tam sayı; 0 ≤ r ≤ 1; `decimals` 0–8 JSON tam sayısı (satır olmasa da "
    "doğrulanır); her ağırlık ve okuma hücresi desene uyar ve ≥ 0; toplam ağırlık > 0 (r = 0 olsa da); toplam okuma "
    "> 0 (r = 1 ya da T = 0 olsa da); satırsız tablo geçersiz; iki sütun tabloda var ve birbirinden farklı; üç çıkış "
    "adından biri tabloda varsa geçersiz (harf duyarlı). Sütun adları birebir eşlenir (kırpma yok; boş ad "
    "geçersiz). Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "reading_column", "amount", "common_ratio", "decimals"],
    "description": ("Bölüm tablosu, ağırlık ve okuma sütunlarının adları, dağıtılacak tek gider tutarı, ortak oran "
                    "(0–1) ve birim kesir basamağı."),
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "reading_column": SUTUN_ADI,
        "amount": {"type": "string", "pattern": ONDALIK},
        "common_ratio": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["exact-quotas", "largest-remainder"]
SINIRLAR = ["amount-precision", "amount-sign", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "ratio-range", "reading-sign", "reading-sum", "row-count", "weight-sign", "weight-sum"]
UCLAR = ["column-name-exact", "common-half-up", "equal-decimal-forms", "max-leftover", "not-a-tie",
         "remainder-not-value", "tie-table-order", "untouched-columns", "zero-value-row"]
KAPSAM = {
    "largest-remainder": "Kotalar kesirli; iki kısımda da artan birimler kalanı en büyük satırlara gider "
                         "(dört bölümlü bina, oran 0.30).",
    "exact-quotas": "İki kısımda da bütün kotalar tam sayı; artan birim yok.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "ratio-range": "`common_ratio` `0` (her şey tüketime) ve `1` (her şey ortağa) geçerli; hemen dışı "
                   "`1.00000001` ve `-0.00000001` INVALID_INPUT.",
    "amount-sign": "`0` ve `-0` tutar geçerli (bütün paylar sıfır); hemen dışı `-0.01` INVALID_INPUT.",
    "amount-precision": "Tutar değerce en çok `decimals` kesir basamağı taşır: `1000.500` (d 2) geçerli; "
                        "`100.005` (d 2) INVALID_INPUT.",
    "weight-sign": "`0` ve `-0` ağırlık geçerli; hemen dışı `-0.00000001` INVALID_INPUT.",
    "reading-sign": "`0` ve `-0` okuma geçerli; hemen dışı `-0.00000001` INVALID_INPUT.",
    "weight-sum": "Bütün ağırlıklar sıfırsa (oran `0` olsa da) INVALID_INPUT; tek pozitif ağırlık `0.00000001` "
                  "bütün ortak kısmı alır.",
    "reading-sum": "Bütün okumalar sıfırsa (oran `1` ya da tutar `0` olsa da) INVALID_INPUT; tek pozitif okuma "
                   "`0.00000001` bütün tüketim kısmını alır.",
    "row-count": "Satırsız tablo (tutar `0` olsa da) INVALID_INPUT; tek satır bütün tutarı alır.",
    "integer-digits-max": "32 tam basamaklı tutar geçerli ve paylar 32 basamağa sığar; 33 tam basamaklı tutar "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı tutar, ağırlık ve okuma geçerli; 9 kesir basamaklı okuma "
                           "INVALID_INPUT.",
    "common-half-up": "Ortak kısım tam yarıda yukarı yuvarlanır: 50.025 → `50.03`, 3.5 → `4`.",
    "not-a-tie": "Yarının hemen altındaki ortak kısım (0.499999 birim) aşağı yuvarlanır: ortak kısım sıfır.",
    "tie-table-order": "Eşit kalanlarda tablo sırasında önce gelen satır birimi alır (1/2 ve 1/3 eşitlikleri).",
    "remainder-not-value": "Ek birim değere değil kalana göre gider; iki kısım birbirinden bağımsız dağıtılır.",
    "zero-value-row": "Sıfır ağırlıklı ya da sıfır okumalı satır, tabloda önce gelse ve eşitlik bulunsa da o "
                      "kısımdan pay almaz.",
    "max-leftover": "Tutar satır sayısından az birim: artan birim L = satır sayısı − 1.",
    "equal-decimal-forms": "`070`, `80.0`, `60.00000000`, `0.00`, `01000.00`, `0.300` gibi yazımlar değerleriyle "
                           "işlenir; hücreler olduğu gibi kalır.",
    "untouched-columns": "Diğer sütunlardaki boş ve sayı olmayan hücreler taşınır; yinelenen kimlikli satırlar "
                         "ayrı pay sahibidir; okuma sütunu ağırlık sütunundan önce gelebilir; `Total_Cost` aynen "
                         "taşınır.",
    "column-name-exact": "Sütun adları birebir eşlenir: yalnız boşluk `\" \"` ağırlık sütunu, `okuma` varken "
                         "`Okuma` okuma sütunu olarak geçerli.",
}
ORNEK_GECERLI = "building-heating"
ORNEK_GECERSIZ = "reading-sum-zero-ratio-one"
OGRETI = ("Gider önce en küçük birime (10^−decimals) çevrilir; ortak kısım tutar × oran olarak bir kez `half_up` "
          "ile tam birime yuvarlanır, kalan birimler tüketim kısmıdır. Her kısım kendi sütununa en büyük kalan "
          "yöntemiyle ayrı dağıtılır; eşit kalanda tablo sırası belirler, sıfır değerli satır birim almaz. Toplam "
          "pay iki payın toplamıdır ve sütun toplamı her zaman tam tutardır.")
KAYNAK = ("Gider paylaştırma tanımı: Heizkostenverordnung §7(1) (resmî mevzuat metni, UrhG §5) ve Türkiye'deki "
          "merkezi ısıtma giderlerinin paylaştırılmasına ilişkin yönetmelik (resmî mevzuat metni, FSEK md. 31); yalnız "
          "tanım alındı, oran aralıkları ve katsayılar alınmadı. Alt sayaçla paylaştırma kavramı: ABD Enerji "
          "Bakanlığı FEMP \"Metering Best Practices\" (kamu malı). En büyük kalan yöntemi: ABD Nüfus Sayım Bürosu "
          "\"Methods of Apportionment\" (kamu malı). Beklenen paylar beceri koşusundan önce elle (ortak birim, kota, "
          "taban, kalan, artan birim) hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile "
          "kotalar ve toplamlar karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: U = T × 10^d; U_o = T × r × 10^d, `half_up` ile tam sayıya; U_t = U − U_o. Her kısımda
qᵢ = N × vᵢ / V (kesin kesir); bᵢ = ⌊qᵢ⌋; ρᵢ = qᵢ − bᵢ; L = N − Σbᵢ; kalanı en büyük L satır birer birim alır,
eşit kalanda tablo sırasında önce gelen önce alır; sıfır değerli satır almaz. Ortak pay = birim / 10^d, tüketim
payı = birim / 10^d, toplam pay = ikisinin toplamı; tam d kesir basamağıyla yazılır. Her vektörde Σ ortak = U_o,
Σ tüketim = U_t, Σ toplam = T denetlendi.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız not):
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olarak serileşir ve girdi geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı, yerine metin `"2"` sınandı.
- `common_ratio` için `-0` sözleşmede adıyla geçerli sayılmıyor (tutar, ağırlık ve okuma için sayılıyor); bu
  yazımla oran vektörü yazılmadı.
- `-0.0`, `-0.00` gibi eksi işaretli kesirli sıfır yazımları sözleşmede adıyla geçmiyor (yalnız `-0`); bu
  yazımlarla vektör yazılmadı.
- "Yazılan değer desene uymazsa geçersiz" kuralına geçerli tutarla ulaşılamaz (her pay 0 ile T arasında); bu
  koşul için ayrıca vektör yazılmadı.

## building-heating
Sözleşme örnek 1. T = 1000, r = 0.30, d 2: U = 100000; U_o = 30000 (tam); U_t = 70000.
Ortak, W = 255: A 30000 × 70/255 = 8235 5/17; B 9411 13/17; C 7058 14/17; D 5294 2/17. Σb = 29998, L = 2 →
C (14/17), B (13/17). Birimler 8235, 9412, 7059, 5294 → 82.35, 94.12, 70.59, 52.94 (300.00).
Tüketim, R = 90: A 70000 × 55/90 = 42777 7/9; B 23333 1/3; C 3888 8/9; D 0. Σb = 69998, L = 2 → C (8/9),
A (7/9). Birimler 42778, 23333, 3889, 0 → 427.78, 233.33, 38.89, 0.00 (700.00).
Toplam: 510.13, 327.45, 109.48, 52.94 (1000.00).

## exact-quotas
T = 2000, r = 0.40, d 2: U = 200000; U_o = 80000; U_t = 120000. Ağırlık 50, 50, 100 (W = 200): 20000, 20000,
40000 tam. Okuma 10, 30, 60 (R = 100): 12000, 36000, 72000 tam. L = 0 iki kısımda.
Ortak 200.00, 200.00, 400.00; tüketim 120.00, 360.00, 720.00; toplam 320.00, 560.00, 1120.00 (2000.00).

## half-up-tie-order
Sözleşme örnek 2. T = 100.05, r = 0.5, d 2: U = 10005; T × r × 100 = 5002.5 → half_up → U_o = 5003; U_t = 5002.
Ortak: 2501 1/2 iki satırda, L = 1, eşit → X: 25.02, Y: 25.01. Tüketim R = 4: 1250 1/2, 3751 1/2; Σb = 5001,
L = 1, eşit (1/2) → X: 12.51, Y: 37.51. Toplam 37.53, 62.52 (100.05).

## decimals-range
d 0 (sözleşme örnek 3): T = 10, r = 0.35 → 3.5 → U_o = 4; U_t = 6. Ortak üç kota 1 1/3, L = 1 → ilk satır →
2, 1, 1. Tüketim okuma 0, 2, 2 (R = 4): 0, 3, 3 tam. Toplam 2, 4, 4 (nokta yazılmaz).
d 8: T = 1.00000001, r = 0.5 → U = 100000001; T × r × 10^8 = 50000000.5 → U_o = 50000001; U_t = 50000000.
Üç eşit ağırlık: 50000001/3 = 16666667 tam → 0.16666667 × 3. Üç eşit okuma: 16666666 2/3; Σb = 49999998,
L = 2 → ilk iki → 0.16666667, 0.16666667, 0.16666666. Toplam 0.33333334, 0.33333334, 0.33333333 (1.00000001).
d 9, d -1 ve metin `"2"` → INVALID_INPUT.

## ratio-range
Sözleşme örnek 4 (tablo örnek 2; T = 100, d 2, U = 10000).
r = 0: U_o = 0, U_t = 10000; okuma 1, 3 → 2500, 7500 → X 0.00 / 25.00 / 25.00, Y 0.00 / 75.00 / 75.00.
r = 1: U_o = 10000, U_t = 0; ağırlık 1, 1 → 5000, 5000 → X 50.00 / 0.00 / 50.00, Y 50.00 / 0.00 / 50.00.
r = 1.00000001 (1'in hemen üstü) ve r = -0.00000001 (0'ın hemen altı) → INVALID_INPUT.

## amount-sign
T = 0, r = 0.3, d 2, ağırlık 3, 1, okuma 1, 1 → U = 0; bütün paylar 0.00.
T = -0, r = 0.5, d 0, ağırlık 1, 2, okuma 2, 1 → U = 0; bütün paylar 0 (`-0` yazılmaz).
T = -0.01 (d 2) → INVALID_INPUT.

## amount-precision
T = 1000.500, d 2 → U = 100050 (değerce 2 kesir basamağı); r = 0.5 → U_o = 50025 tam; U_t = 50025.
Ağırlık 1, 1: 25012 1/2 iki satırda, L = 1 → ilk → 25013, 25012. Okuma 1, 1: aynı → 25013, 25012.
Ortak 250.13, 250.12; tüketim 250.13, 250.12; toplam 500.26, 500.24 (1000.50).
T = 100.005 (d 2) → T × 100 = 10000.5 tam değil → INVALID_INPUT.

## smallest-positive-sums
T = 12.34, r = 0.5, d 2: U = 1234; U_o = 617 (tam); U_t = 617. Ağırlık 0.00000001, 0, 0 (W = 0.00000001):
kota 617, 0, 0. Okuma 0, 0.00000001, 0 (R = 0.00000001): kota 0, 617, 0.
a: 6.17 / 0.00 / 6.17; b: 0.00 / 6.17 / 6.17; c: 0.00 / 0.00 / 0.00 (12.34).
Bütün ağırlıklar 0 (r = 0 iken), bütün okumalar 0 (r = 1 iken ve T = 0 iken) → INVALID_INPUT.
Ağırlık ya da okuma -0.00000001 → INVALID_INPUT.

## row-count
Satırsız tablo, T = 0 → INVALID_INPUT. Tek satır (ağırlık 5, okuma 7), T = 99.99, r = 0.3, d 2: U = 9999;
T × r × 100 = 2999.7 → half_up → 3000; U_t = 6999. Ortak 30.00, tüketim 69.99, toplam 99.99.

## integer-digits-max
T = 32 dokuz, r = 0.5, d 0: U = 10^32 − 1 (tek); T × r = 5×10^31 − 0.5 → half_up → U_o = 5×10^31;
U_t = 5×10^31 − 1. Ağırlık 1, 1: 2.5×10^31 tam iki satırda (`25` ve 30 sıfır). Okuma 1, 1: 2.5×10^31 − 1/2;
b = 2.5×10^31 − 1, ρ = 1/2 eşit; L = 1 → ilk satır → 2.5×10^31 (`25` ve 30 sıfır) ve 2.5×10^31 − 1 (`24` ve
30 dokuz). Toplam: 5×10^31 (`5` ve 31 sıfır, 32 basamak) ve 5×10^31 − 1 (`4` ve 31 dokuz); toplamları T.
T = 1 ve 32 sıfır (33 tam basamak) → desene uymaz → INVALID_INPUT.

## fraction-digits-max
T = 1.00000001 (d 8), ağırlık ve okuma 0.00000001 geçerli (yukarıdaki bölümler). Okuma 0.000000001 (9 kesir
basamağı) → INVALID_INPUT.

## not-a-tie
T = 1, r = 0.00499999, d 2: U = 100; T × r × 100 = 0.499999 → yarının altında → U_o = 0; U_t = 100.
Okuma 1, 3 (R = 4): 25, 75 tam. X: 0.00 / 0.25 / 0.25; Y: 0.00 / 0.75 / 0.75.

## zero-value-row
Satırlar z, a, b, c, y; ağırlık 0, 1, 1, 1, -0; okuma 1, 0, 1, 1, -0. T = 2, r = 0.5, d 0: U = 2; U_o = 1 (tam);
U_t = 1. Ortak W = 3: kota 0, 1/3, 1/3, 1/3, 0; L = 1; pozitif kalanlar eşit → ilk pozitif a (baştaki z almaz).
Tüketim R = 3: kota 1/3, 0, 1/3, 1/3, 0; L = 1 → z (a'nın okuması 0, almaz).
z: 0 / 1 / 1; a: 1 / 0 / 1; b, c, y: 0 / 0 / 0 (toplam 2).

## remainder-not-value
Ağırlık 10, 1, 1; okuma 1, 1, 10. T = 2, r = 0.5, d 1: U = 20; U_o = 10; U_t = 10.
Ortak W = 12: 8 1/3, 5/6, 5/6; Σb = 8, L = 2 → b, c (en büyük ağırlıklı a almaz) → 8, 1, 1.
Tüketim R = 12: 5/6, 5/6, 8 1/3; L = 2 → a, b → 1, 1, 8.
Ortak 0.8, 0.1, 0.1; tüketim 0.1, 0.1, 0.8; toplam 0.9, 0.2, 0.9 (2.0).

## below-unit-max-leftover
Üç satır, ağırlık ve okuma 1. T = 0.05, r = 0.4, d 2: U = 5; T × r × 100 = 2 → U_o = 2; U_t = 3.
Ortak: kota 2/3, b = 0, L = 2 (= satır sayısı − 1) → ilk ikisi → 0.01, 0.01, 0.00. Tüketim: kota 1 tam →
0.01 × 3. Toplam 0.02, 0.02, 0.01 (0.05).

## equal-decimal-forms
Örnek 1 değerlerinin başka yazımları: ağırlık 070, 80.0, 60.00000000, 045; okuma 55.0, 030, 5, 0.00; T = 01000.00;
r = 0.300. Değerler örnek 1 ile aynı → paylar building-heating ile aynı. Hücreler olduğu gibi kalır.

## untouched-columns
Sütunlar daire, okuma, not, Total_Cost, m2 (okuma sütunu önce). Satırlar D1 (okuma 2, m2 1), D1 (2, 1),
D2 (0, 2); not ve Total_Cost hücreleri boş, `abc`, ` - `, `x`, `-5` (denetlenmez, taşınır).
T = 0.10, r = 0.5, d 2: U = 10; U_o = 5; U_t = 5. Ortak W = 4: 1 1/4, 1 1/4, 2 1/2; Σb = 4, L = 1 → D2 (1/2) →
1, 1, 3. Tüketim R = 4: 2 1/2, 2 1/2, 0; Σb = 4, L = 1, eşit → ilk D1 → 3, 2, 0.
Ortak 0.01, 0.01, 0.03; tüketim 0.03, 0.02, 0.00; toplam 0.04, 0.03, 0.03 (0.10). İki D1 ayrı pay sahibi.

## column-name-exact
Sütunlar ` ` (tek boşluk, ağırlık), `okuma` (denetlenmez: `abc`, boş), `Okuma` (okuma). Ağırlık 1, 3; okuma 3, 1.
T = 2, r = 0.5, d 1: U = 20; U_o = 10; U_t = 10. Ortak W = 4: 2.5, 7.5; L = 1, eşit → ilk → 3, 7. Tüketim
R = 4: 7.5, 2.5; L = 1, eşit → ilk → 8, 2. Ortak 0.3, 0.7; tüketim 0.8, 0.2; toplam 1.1, 0.9 (2.0).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, agirlik, okuma, tutar, oran, ondalik: {  # noqa: E731
    "table": tablo, "weight_column": agirlik, "reading_column": okuma, "amount": tutar, "common_ratio": oran,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, paylar: [s + list(p) for s, p in zip(satirlar, paylar)]  # noqa: E731
CIK = ["common_cost", "consumption_cost", "total_cost"]
KWR = ["k", "w", "r"]
KWRC = KWR + CIK
UC = [["a", "1", "1"], ["b", "1", "1"], ["c", "1", "1"]]
IKI = [["X", "1", "1"], ["Y", "1", "3"]]
ORNEK1 = [["A", "70", "55"], ["B", "80", "30"], ["C", "60", "5"], ["D", "45", "0"]]
ORNEK1_PAY = [("82.35", "427.78", "510.13"), ("94.12", "233.33", "327.45"), ("70.59", "38.89", "109.48"),
              ("52.94", "0.00", "52.94")]
BICIM = [["A", "070", "55.0"], ["B", "80.0", "030"], ["C", "60.00000000", "5"], ["D", "045", "0.00"]]
TAM = [["K1", "50", "10"], ["K2", "50", "30"], ["K3", "100", "60"]]
UCD = [["a", "1", "0"], ["b", "1", "2"], ["c", "1", "2"]]
SIFIRLI = [["z", "0", "1"], ["a", "1", "0"], ["b", "1", "1"], ["c", "1", "1"], ["y", "-0", "-0"]]
ESIZ = [["a", "10", "1"], ["b", "1", "1"], ["c", "1", "10"]]
KUCUK = [["a", "0.00000001", "0"], ["b", "0", "0.00000001"], ["c", "0", "0"]]
DAIRE = [["D1", "2", "", "x", "1"], ["D1", "2", "abc", "", "1"], ["D2", "0", " - ", "-5", "2"]]
ADLAR = [["1", "abc", "3"], ["3", "", "1"]]
BOLUM = ["bolum", "m2", "okuma"]
VEKTORLER = [
    {"id": "building-heating", "case": "typical", "covers": ["largest-remainder", "zero-value-row"],
     "oracle": "building-heating", "input": B(T(BOLUM, ORNEK1), "m2", "okuma", "1000", "0.30", 2),
     "expected": SONUC(BOLUM + CIK, EK(ORNEK1, ORNEK1_PAY))},
    {"id": "exact-quotas", "case": "typical", "covers": ["exact-quotas"], "oracle": "exact-quotas",
     "input": B(T(["daire", "m2", "okuma"], TAM), "m2", "okuma", "2000", "0.40", 2),
     "expected": SONUC(["daire", "m2", "okuma"] + CIK,
                       EK(TAM, [("200.00", "120.00", "320.00"), ("200.00", "360.00", "560.00"),
                                ("400.00", "720.00", "1120.00")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["common-half-up", "decimals-range", "tie-table-order"],
     "oracle": "decimals-range", "input": B(T(KWR, UCD), "w", "r", "10", "0.35", 0),
     "expected": SONUC(KWRC, EK(UCD, [("2", "0", "2"), ("1", "3", "4"), ("1", "3", "4")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": B(T(KWR, UC), "w", "r", "1.00000001", "0.5", 8),
     "expected": SONUC(KWRC, EK(UC, [("0.16666667", "0.16666667", "0.33333334"),
                                     ("0.16666667", "0.16666667", "0.33333334"),
                                     ("0.16666667", "0.16666666", "0.33333333")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KWR, UC), "w", "r", "1", "0.5", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KWR, UC), "w", "r", "1", "0.5", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KWR, UC), "w", "r", "1", "0.5", "2")},
    {"id": "ratio-zero", "case": "boundary", "covers": ["ratio-range"], "oracle": "ratio-range",
     "input": B(T(KWR, IKI), "w", "r", "100", "0", 2),
     "expected": SONUC(KWRC, EK(IKI, [("0.00", "25.00", "25.00"), ("0.00", "75.00", "75.00")]))},
    {"id": "ratio-one", "case": "boundary", "covers": ["ratio-range"], "oracle": "ratio-range",
     "input": B(T(KWR, IKI), "w", "r", "100", "1", 2),
     "expected": SONUC(KWRC, EK(IKI, [("50.00", "0.00", "50.00"), ("50.00", "0.00", "50.00")]))},
    {"id": "ratio-over-smallest", "case": "invalid", "covers": ["ratio-range"], "oracle": "sozlesme",
     "input": B(T(KWR, IKI), "w", "r", "100", "1.00000001", 2)},
    {"id": "ratio-negative-smallest", "case": "invalid", "covers": ["ratio-range"], "oracle": "sozlesme",
     "input": B(T(KWR, IKI), "w", "r", "100", "-0.00000001", 2)},
    {"id": "amount-zero", "case": "boundary", "covers": ["amount-sign"], "oracle": "amount-sign",
     "input": B(T(["w", "r"], [["3", "1"], ["1", "1"]]), "w", "r", "0", "0.3", 2),
     "expected": SONUC(["w", "r"] + CIK, [["3", "1", "0.00", "0.00", "0.00"], ["1", "1", "0.00", "0.00", "0.00"]])},
    {"id": "amount-negative-zero", "case": "boundary", "covers": ["amount-sign"], "oracle": "amount-sign",
     "input": B(T(["w", "r"], [["1", "2"], ["2", "1"]]), "w", "r", "-0", "0.5", 0),
     "expected": SONUC(["w", "r"] + CIK, [["1", "2", "0", "0", "0"], ["2", "1", "0", "0", "0"]])},
    {"id": "amount-negative-smallest", "case": "invalid", "covers": ["amount-sign"], "oracle": "sozlesme",
     "input": B(T(KWR, UC), "w", "r", "-0.01", "0.5", 2)},
    {"id": "amount-trailing-zeros", "case": "boundary", "covers": ["amount-precision", "tie-table-order"],
     "oracle": "amount-precision", "input": B(T(KWR, UC[:2]), "w", "r", "1000.500", "0.5", 2),
     "expected": SONUC(KWRC, EK(UC[:2], [("250.13", "250.13", "500.26"), ("250.12", "250.12", "500.24")]))},
    {"id": "amount-precision-over", "case": "invalid", "covers": ["amount-precision"], "oracle": "sozlesme",
     "input": B(T(KWR, UC), "w", "r", "100.005", "0.5", 2)},
    {"id": "weight-negative-smallest", "case": "invalid", "covers": ["weight-sign"], "oracle": "sozlesme",
     "input": B(T(KWR, [["a", "1", "1"], ["b", "-0.00000001", "1"]]), "w", "r", "10", "0.5", 2)},
    {"id": "reading-negative-smallest", "case": "invalid", "covers": ["reading-sign"], "oracle": "sozlesme",
     "input": B(T(KWR, [["a", "1", "1"], ["b", "1", "-0.00000001"]]), "w", "r", "10", "0.5", 2)},
    {"id": "weight-sum-zero-ratio-zero", "case": "invalid", "covers": ["weight-sum"], "oracle": "sozlesme",
     "input": B(T(KWR, [["a", "0", "1"], ["b", "-0", "2"], ["c", "0.0", "3"]]), "w", "r", "10", "0", 2)},
    {"id": "reading-sum-zero-ratio-one", "case": "invalid", "covers": ["reading-sum"], "oracle": "sozlesme",
     "input": B(T(KWR, [["a", "1", "0"], ["b", "2", "0"]]), "w", "r", "100", "1", 2)},
    {"id": "reading-sum-zero-amount-zero", "case": "invalid", "covers": ["reading-sum"], "oracle": "sozlesme",
     "input": B(T(KWR, [["a", "1", "0"], ["b", "2", "-0"]]), "w", "r", "0", "0.5", 2)},
    {"id": "smallest-positive-sums", "case": "boundary",
     "covers": ["fraction-digits-max", "reading-sum", "weight-sum", "zero-value-row"],
     "oracle": "smallest-positive-sums", "input": B(T(KWR, KUCUK), "w", "r", "12.34", "0.5", 2),
     "expected": SONUC(KWRC, EK(KUCUK, [("6.17", "0.00", "6.17"), ("0.00", "6.17", "6.17"),
                                        ("0.00", "0.00", "0.00")]))},
    {"id": "no-rows", "case": "invalid", "covers": ["row-count"], "oracle": "sozlesme",
     "input": B(T(KWR, []), "w", "r", "0", "0.5", 2)},
    {"id": "single-row", "case": "boundary", "covers": ["common-half-up", "row-count"], "oracle": "row-count",
     "input": B(T(KWR, [["tek", "5", "7"]]), "w", "r", "99.99", "0.3", 2),
     "expected": SONUC(KWRC, [["tek", "5", "7", "30.00", "69.99", "99.99"]])},
    {"id": "integer-digits-max", "case": "boundary",
     "covers": ["common-half-up", "integer-digits-max", "tie-table-order"], "oracle": "integer-digits-max",
     "input": B(T(KWR, [["a", "1", "1"], ["b", "1", "1"]]), "w", "r", N32, "0.5", 0),
     "expected": SONUC(KWRC, [["a", "1", "1", "25" + "0" * 30, "25" + "0" * 30, "5" + "0" * 31],
                              ["b", "1", "1", "25" + "0" * 30, "24" + "9" * 30, "4" + "9" * 31]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(KWR, UC), "w", "r", "1" + "0" * 32, "0.5", 0)},
    {"id": "reading-fraction-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(KWR, [["a", "1", "1"], ["b", "1", "0.000000001"]]), "w", "r", "1", "0.5", 2)},
    # uçlar
    {"id": "half-up-tie-order", "case": "edge", "covers": ["common-half-up", "tie-table-order"],
     "oracle": "half-up-tie-order", "input": B(T(KWR, IKI), "w", "r", "100.05", "0.5", 2),
     "expected": SONUC(KWRC, EK(IKI, [("25.02", "12.51", "37.53"), ("25.01", "37.51", "62.52")]))},
    {"id": "common-not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(KWR, IKI), "w", "r", "1", "0.00499999", 2),
     "expected": SONUC(KWRC, EK(IKI, [("0.00", "0.25", "0.25"), ("0.00", "0.75", "0.75")]))},
    {"id": "zero-value-rows", "case": "edge",
     "covers": ["reading-sign", "tie-table-order", "weight-sign", "zero-value-row"], "oracle": "zero-value-row",
     "input": B(T(KWR, SIFIRLI), "w", "r", "2", "0.5", 0),
     "expected": SONUC(KWRC, EK(SIFIRLI, [("0", "1", "1"), ("1", "0", "1"), ("0", "0", "0"), ("0", "0", "0"),
                                          ("0", "0", "0")]))},
    {"id": "remainder-not-value", "case": "edge", "covers": ["remainder-not-value"],
     "oracle": "remainder-not-value", "input": B(T(KWR, ESIZ), "w", "r", "2", "0.5", 1),
     "expected": SONUC(KWRC, EK(ESIZ, [("0.8", "0.1", "0.9"), ("0.1", "0.1", "0.2"), ("0.1", "0.8", "0.9")]))},
    {"id": "below-unit-max-leftover", "case": "edge", "covers": ["max-leftover"],
     "oracle": "below-unit-max-leftover", "input": B(T(KWR, UC), "w", "r", "0.05", "0.4", 2),
     "expected": SONUC(KWRC, EK(UC, [("0.01", "0.01", "0.02"), ("0.01", "0.01", "0.02"),
                                     ("0.00", "0.01", "0.01")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(BOLUM, BICIM), "m2", "okuma", "01000.00", "0.300", 2),
     "expected": SONUC(BOLUM + CIK, EK(BICIM, ORNEK1_PAY))},
    {"id": "untouched-columns", "case": "edge", "covers": ["tie-table-order", "untouched-columns"],
     "oracle": "untouched-columns",
     "input": B(T(["daire", "okuma", "not", "Total_Cost", "m2"], DAIRE), "m2", "okuma", "0.10", "0.5", 2),
     "expected": SONUC(["daire", "okuma", "not", "Total_Cost", "m2"] + CIK,
                       EK(DAIRE, [("0.01", "0.03", "0.04"), ("0.01", "0.02", "0.03"), ("0.03", "0.00", "0.03")]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact", "tie-table-order"],
     "oracle": "column-name-exact", "input": B(T([" ", "okuma", "Okuma"], ADLAR), " ", "Okuma", "2", "0.5", 1),
     "expected": SONUC([" ", "okuma", "Okuma"] + CIK, EK(ADLAR, [("0.3", "0.8", "1.1"), ("0.7", "0.2", "0.9")]))},
    # önkoşullar ve şema
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KWR, UC), "w", "w", "10", "0.5", 2)},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["k", "w", "r", "total_cost"], [["a", "1", "1", ""], ["b", "1", "1", ""]]), "w", "r", "10", "0.5",
                2)},
    {"id": "reading-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KWR, [["a", "1", "1"], ["b", "1", ""]]), "w", "r", "10", "0.5", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(KWR, UC), "w", "r", "10", "0.5", 2), "output_column": "pay"}},
    {"id": "missing-ratio", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(KWR, UC), "weight_column": "w", "reading_column": "r", "amount": "10", "decimals": 2}},
]
