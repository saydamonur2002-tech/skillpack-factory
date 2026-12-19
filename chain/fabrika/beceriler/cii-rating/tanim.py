from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cii-rating"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the attained and required carbon intensity indicator (CII) per ship-year row from fuel, capacity "
            "and distance with caller-given coefficients, their ratio and the A-E rating, as four new table columns.")
GOVDE = (
    "Her satırda (bir gemi-yıl) yakıt tüketimi, kapasite ve mesafeden elde edilen karbon yoğunluğu göstergesini "
    "(CII), istekte verilen katsayılarla gerekli CII'yi, ikisinin oranını ve A–E derecesini hesaplar ve dört yeni "
    "sütun olarak tablonun en sonuna ekler. Yöntemin genel yapısı IMO MARPOL Ek VI Kural 28 ve kamuya açık "
    "MEPC.352(78), MEPC.353(78), MEPC.338(76), MEPC.354(78) kararlarından kendi sözlerimizle özetlenmiştir; hiçbir "
    "katsayı sabit değildir, hepsi istekte verilir.\n\n"
    "Girdi: `table`, `ship_column`, `fuel_columns` (1–6 öğe, her biri tam olarak `column` ve `cf`), "
    "`capacity_column`, `distance_column`, `a`, `c`, `z`, `d1`, `d2`, `d3`, `d4` (ondalık metin), "
    "`attained_column`, `required_column`, `ratio_column`, `rating_column` ve `decimals` (0–8 JSON tam sayısı); "
    "bütün alanlar zorunludur, başka alan yoktur.\n\n"
    "Birimler: yakıt hücreleri ton yakıttır; ton yakıt × Cf = ton CO2. Kapasite DWT ya da GT'dir (seçim ve uygun "
    "katsayılar kullanıcının kararıdır), mesafe deniz milidir. Elde edilen ve gerekli CII gram CO2 / (kapasite "
    "birimi · deniz mili), oran birimsizdir. `d1`–`d4` doğrudan oran sınırlarıdır; üstel alma yapılmaz.\n\n"
    "Alan kuralları: her `cf` > 0; `a` > 0; 0 ≤ `c` ≤ 2; 0 ≤ `z` < 100; `d1` < `d2` < `d3` < `d4` sayısal "
    "değerce kesin artan ve her biri > 0. İstek alanları satır olmasa da doğrulanır. Girdi sütunları (gemi, "
    "kapasite, mesafe ve her yakıt sütunu) tabloda vardır ve birbirinden farklıdır; dört yeni sütun tabloda yoktur "
    "ve birbirinden farklıdır. Gemi kimliği hücresi boş olmayan metindir (yalnız boşluk geçerlidir, aynen "
    "taşınır; yinelenen kimlik serbesttir, satırlar birleştirilmez). Yakıt hücreleri ≥ 0, kapasite ve mesafe > 0 "
    "ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; `-0` sıfırdır).\n\n"
    "Hesap: toplam CO2 = Σ yakıt × Cf (kesin); E = CO2 × 10^6 / (kapasite × mesafe) (kesin kesir); "
    "G = (1 − z/100) × a × kapasite^(−c). Ara değer yolu `decimal` prec=50, ROUND_HALF_EVEN: K = (100 − z) × a / 100 "
    "kesin kesir, pay/payda bağlam bölmesiyle Decimal; P = `Context.power(Decimal(kapasite), -Decimal(c))` (c = 0 "
    "ise 1); G = K × P; E₅₀ = E'nin pay/payda bağlam bölmesi; O = E₅₀ / G. Derece yuvarlanmamış O ile: O < d1 → A; "
    "d1 ≤ O < d2 → B; d2 ≤ O < d3 → C; d3 ≤ O < d4 → D; O ≥ d4 → E (sınıra eşit oran üst derece). Bütün yakıtlar "
    "0 ise E 0, O 0, derece A.\n\n"
    "Yazım: E kesin değerden, G ve O 50 basamaklı değerden `decimals` kesir basamağına `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır ve tam `decimals` basamakla yazılır (0 ise nokta yok); `-0` yazılmaz. Derece büyük "
    "harf A–E. Yazılacak bir değer 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: dört sütun adı "
    "eklenir, `rows` boş.\n\n"
    "Kapsam dışı: düzeltme faktörleri, gemi tipine göre katsayı seçimi, yıllık Z takvimi, DCS raporlaması, resmi "
    "derece kararı ve uyum görüşü. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
_O = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "ship_column", "fuel_columns", "capacity_column", "distance_column", "a", "c", "z",
                 "d1", "d2", "d3", "d4", "attained_column", "required_column", "ratio_column", "rating_column",
                 "decimals"],
    "description": "Gemi-yıl tablosu, girdi sütun adları, yakıt sütunları ve Cf katsayıları, gerekli CII ve derece "
                   "katsayıları, dört yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "ship_column": SUTUN_ADI, "capacity_column": SUTUN_ADI, "distance_column": SUTUN_ADI,
        "fuel_columns": {"type": "array", "minItems": 1, "maxItems": 6, "items": {
            "type": "object", "additionalProperties": False, "required": ["column", "cf"],
            "properties": {"column": SUTUN_ADI, "cf": _O}}},
        "a": _O, "c": _O, "z": _O, "d1": _O, "d2": _O, "d3": _O, "d4": _O,
        "attained_column": SUTUN_ADI, "required_column": SUTUN_ADI, "ratio_column": SUTUN_ADI,
        "rating_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-fuel", "single-fuel"]
SINIRLAR = ["c-range", "capacity-distance-positive", "d-order", "decimals-range", "fuel-columns-count",
            "integer-digits-max", "no-rows", "positive-coefficients", "rating-thresholds", "z-range", "zero-fuel"]
UCLAR = ["c-zero", "duplicate-ship", "equal-decimal-forms", "fractional-exponent", "half-up-tie",
         "passthrough-columns", "rounded-ratio-vs-rating", "whitespace-ship"]
KAPSAM = {
    "single-fuel": "Tek yakıt, c = 1: satır başına kapasiteye göre değişen G ve beş derecenin her biri.",
    "multi-fuel": "İki ya da üç yakıt türü (Cf 3.114, 3.206, 2.75); sözleşmedeki Örnek 2 (c = 0.622) dahil.",
    "c-range": "`c` 0 ve 2 geçerli; 2.00000001 ve -0.00000001 INVALID_INPUT.",
    "capacity-distance-positive": "Kapasite ve mesafe 0.00000001 geçerli; kapasite `0` ve boş mesafe hücresi "
                                  "INVALID_INPUT.",
    "d-order": "0.86 < 0.86000001 < 0.86000002 < 0.86000003 geçerli (kesin artan); `0.94` ile `0.940` eşit sayılır "
               "→ INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fuel-columns-count": "1 ve 6 yakıt sütunu geçerli; 0 ve 7 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı elde edilen, gerekli ve oran değerleri geçerli; yuvarlamayla ya da "
                          "bölmeyle 33 basamak (elde edilen, oran, gerekli) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir; satırsızken `c` 2.5 yine INVALID_INPUT.",
    "positive-coefficients": "`a`, `cf` ve `d1` 0.00000001 geçerli; `a` 0, `cf` 0 ve `d1` 0 INVALID_INPUT.",
    "rating-thresholds": "Oran d1..d4'e tam eşitken üst derece, 0.00000001 altında alt derece.",
    "z-range": "`z` 0 ve 99.99999999 geçerli; 100 ve -0.00000001 INVALID_INPUT.",
    "zero-fuel": "Bütün yakıt hücreleri 0 (`0`, `-0`, `0.000`, `00`): elde edilen 0, oran 0, derece A; yakıt "
                 "-0.00000001 INVALID_INPUT.",
    "c-zero": "`c` = 0 (ve `-0`): P = 1, G = (1 − z/100) × a.",
    "fractional-exponent": "Kesirli üs: c = 0.5 (Örnek 1) ve c = 0.622 (Örnek 2) 50 basamaklı yolla.",
    "rounded-ratio-vs-rating": "Derece yuvarlanmamış oranla: yazılmış `0.86` ya da `1` iken derece A olabilir.",
    "half-up-tie": "Elde edilen, gerekli ve oran tam yarıda sıfırdan uzağa (`decimals` 0): 2.5 → 3, 0.5 → 1, "
                   "1.5 → 2, 3.75 → 4; 1.25 yarı değil → 1.",
    "duplicate-ship": "Aynı gemi kimliği iki satırda (iki yıl): satırlar birleştirilmez, ayrı hesaplanır.",
    "whitespace-ship": "Yalnız boşluktan oluşan gemi kimliği geçerlidir ve aynen taşınır.",
    "passthrough-columns": "Adı geçmeyen sütunlar (`yil`, `note`) denetlenmez ve aynen taşınır.",
    "equal-decimal-forms": "`001`, `-0`, `1.000`, `0.860`, `01.06`, `007`, `01000`, `1000.00000000` sayısal değeriyle "
                           "kullanılır; hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "single-fuel"
ORNEK_GECERSIZ = "cf-zero"
OGRETI = ("Elde edilen CII, yakıtlardan bulunan toplam CO2'nin (gram) kapasite × mesafeye bölümüdür ve kesin kesir "
          "olarak tutulur; gerekli CII, verilen a, c ve z ile 50 basamaklı ondalık yolla hesaplanır. Derece, "
          "yuvarlanmamış oranın d1..d4 sınırlarıyla karşılaştırılmasından çıkar; sınıra eşit oran üst dereceye "
          "girer. Üç sayı yalnız sonda `half_up` ile `decimals` basamağa yuvarlanarak yazılır.")
KAYNAK = ("Yöntem: IMO MARPOL Ek VI Kural 28; MEPC.352(78) CII hesabı, MEPC.353(78) referans çizgisi, MEPC.338(76) "
          "azaltım faktörü, MEPC.354(78) derece sınırlarının genel yapısı (katsayılar sabitlenmez, istekte verilir). "
          "Örnek 1 ve 2 sözleşmedeki elle hesaplanmış örneklerdir. Diğer beklenen değerler beceri koşusundan önce "
          "elle, G = 1 ya da tam kuvvet çıkan kapasitelerle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions`/`decimal` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. E = CO2 × 10^6 / (kapasite × mesafe) kesin; G = (100 − z) × a / 100 × kapasite^(−c); O = E / G;
derece O ile (sınıra eşit → üst derece). Yazım `half_up`, tam `decimals` kesir basamağı. Hesabı kolay tutmak için
çoğu vektörde a = 1, c = 0, z = 0 (G = 1), Cf = 1, kapasite = mesafe = 1000 seçildi; o zaman E = O = yakıt tonu.
Kesirli üslü G yalnız sözleşmenin kendi örneklerinde (c = 0.5 tam kare kapasiteyle, c = 0.622 Örnek 2) kullanıldı.
Standart d'ler: 0.86, 0.94, 1.06, 1.18.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir; dört yeni sütun en sona, verilen sırayla eklenir.
- `decimals` için JSON `2.0` sözleşmeye göre geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` → `2` olur
  ve girdi geçerli hâle gelir; bu yüzden `2.0` ile geçersiz vektör yazılmadı.
- `Context.power`'ın tam sayı olmayan üsteki son basamak davranışı ve bağlamın üs sınırları (Emax/Emin) sayıyla
  verilmemiştir; kesirli üs yalnız sözleşmede değeri verilmiş örneklerde sınanır.
- K'nin Decimal'e çevrilmesi (bağlam bölmesi) 50 anlamlı basamağı aşan a × (100 − z) çarpımlarında yuvarlanabilir;
  sözleşme bunu tarif eder ama örnek vermez, vektör yazılmadı.
- 50 basamaklı O'nun tam yarı görünüp gerçek oranın yarı olmadığı durum için vektör yazılmadı (bu vektörlerde
  bütün yarılar kesin yarıdır).
- `a`, `cf`, `d4` için üst sınır yoktur (yalnız 32 tam basamaklı desen); ayrıca sınanmadı.

## single-fuel
a 4000, c 1, z 0, Cf 3, d 0.8, 0.9, 1.1, 1.2, decimals 3. Kapasite 2000 → P = 1/2000, G = 2 → `2.000`.
K1: 100 × 3 = 300 t; 300 × 10^6 / (2000 × 100000) = 1.5; O 0.75 < 0.8 → A.
K2: 116 → 348 → 1.74; O 0.87 → B. K3: 130 → 390 → 1.95; O 0.975 → C. K4: 150 → 450 → 2.25; O 1.125 → D.
K5: 170 → 510 → 2.55; O 1.275 ≥ 1.2 → E.
K6: kapasite 4000 → G = 1 → `1.000`; 300 × 10^6 / (4000 × 50000) = 1.5; O 1.5 → E.

## multi-fuel
a 10, c 0, z 10 → G = 0.9 × 10 = 9 → `9.0000`; decimals 4; Cf hfo 3.114, mgo 3.206, lng 2.75.
M1: 3114 + 320.6 + 550 = 3984.6; 3984.6 × 10^6 / (50000 × 10000) = 7.9692; O = 0.885466… → `0.8855`; B.
M2: 1800 × 2.75 = 4950; 4950 × 10^6 / (25000 × 20000) = 9.9 → `9.9000`; O = 1.1 → `1.1000`; D.

## example-1
Sözleşme Örnek 1: G = 0.95 × 4745 × 0.01 = 45.0775 → `45.08`. S1: E 38.6504 → `38.65`; O 0.857421108… → `0.86`
ama < 0.86 → A. S2: E 47.78215 → `47.78`; O = 1.06 tam → D.

## example-2
Sözleşme Örnek 2 (c 0.622, decimals 4): G = 4.66412305783937734… → `4.6641`. 9000001: E 4671/1085 = 4.30506912… →
`4.3051`; O 0.92301791… → `0.9230`; B. 9000002: E 63883/13020 = 4.90652841… → `4.9065`; O 1.05197233… → `1.0520`; C.

## rating-thresholds
G = 1, E = O = yakıt; decimals 2. 0.85999999 → `0.86` A; 0.86 → B; 0.93999999 → `0.94` B; 0.94 → C;
1.05999999 → `1.06` C; 1.06 → D; 1.17999999 → `1.18` D; 1.18 → E; 1.18000001 → `1.18` E.

## d-order
G = 1, E = O = yakıt; d 0.86, 0.86000001, 0.86000002, 0.86000003; decimals 8. 0.85999999 A; 0.86 B;
0.86000001 C; 0.86000002 D; 0.86000003 E. Gerekli `1.00000000`.
d2 `0.94`, d3 `0.940`: sayısal olarak eşit → INVALID_INPUT.

## fuel-columns-count
Altı yakıt, Cf 1, 2, 3, 0.5, 0.25, 0.125; a 1, c 0, z 0 (G = 1), kapasite = mesafe = 1000, decimals 3.
S1 (2024): her yakıt 1 → 1 + 2 + 3 + 0.5 + 0.25 + 0.125 = 6.875 → O 6.875 → E.
S1 (2025): yalnız f6 0.8 → 0.8 × 0.125 = 0.1 → `0.100` A. Boşluk kimlik: yalnız f3 0.3 → 0.9 → `0.900` B.
Aynı `S1` iki satırda ayrı hesaplanır; `yil` ve `note` (`abc`, boş, `x`) denetlenmez. 0 ve 7 yakıt → INVALID_INPUT.

## c-range
a 1, c 2, z 0, d 0.5, 1, 1.5, 2.5, decimals 2. C2: kapasite 10 → P = 0.01 = G; E = 10^6 / (10 × 5000000) = 0.02;
O = 2 → D. C3: kapasite 100 → G = 0.0001 → `0.00`; E = 10^6 / (100 × 1000000) = 0.01; O = 100 → `100.00`; E.
C4: kapasite = mesafe = 0.00000001 (en küçük pozitif) → E = 10^6 / 10^-16 = 10^22; P = 10^16 = G (17 basamak);
O = 10^6 → `1000000.00`; E.
c 2.00000001 ve -0.00000001 → INVALID_INPUT.

## z-range
a 100000000000 (10^11), c 0, z 99.99999999 → K = 0.00000001 × 10^11 / 100 = 10 → G = 10 → `10.00`; yakıt 10, Cf 1,
kapasite = mesafe = 1000 → E = 10 → `10.00`; O = 1 → C (0.94 ≤ 1 < 1.06).
z 100 ve -0.00000001 → INVALID_INPUT.

## positive-coefficients
a 0.00000001, Cf 0.00000001, c 0, z 0, d 0.00000001, 0.5, 1, 2, decimals 8; kapasite = mesafe = 1000.
G = 10^-8; E = yakıt × 10^-8; O = yakıt.
P1 yakıt 1: E 10^-8 → `0.00000001`; O 1 = d3 → D. P2 yakıt 0: A. P3 yakıt 0.00000001: E 10^-16 → `0.00000000`;
O 10^-8 = d1 → B. P4 yakıt 0.5: E 5 × 10^-9 tam yarı → `0.00000001`; O 0.5 = d2 → C.
a 0, Cf 0, d1 0 → INVALID_INPUT.

## integer-digits-max
a 8·10^17, c 2, z 0, Cf 1, decimals 2.
D1: kapasite 10^-7, mesafe 10^-8 → E = 10^6 / 10^-15 = 10^21; P = 10^14, G = 8·10^31 (32 basamak);
O = 1.25·10^-11 → `0.00`; A. D2: yakıt 7.9999999992·10^26, kapasite 10^9, mesafe 10^-8 → E = 7.9999999992·10^26 ×
10^6 / 10 = 7.9999999992·10^31 (32 basamak); P = 10^-18, G = 0.8; O = 9.999999999·10^31 (32 basamak); E.
(16 ve 11 haneli sayı dizileri sır taramasına takılmasın diye bu büyüklükler seçildi.)
Geçersiz: a 1, c 0, z 0, kapasite = mesafe = 1, yakıt 99999999999999999999999999.9999995, decimals 0 →
E = 99999999999999999999999999999999.5 → yukarı 10^32 (33 basamak).
a 0.00000001, c 2, kapasite 10^8, mesafe 10^-8, yakıt 100 → E = 10^8, G = 10^-24, O = 10^32 (33 basamak).
a 3·10^16, c 2, kapasite = mesafe = 10^-8 → P = 10^16, G = 3·10^32 (33 basamak).

## no-rows
rows [] → girdi sütunları + cii_attained, cii_required, cii_ratio, cii_rating. Satırsızken c 2.5 → INVALID_INPUT.

## zero-fuel
Örnek 1 katsayıları, decimals 0: G 45.0775 → `45`. S1: 38.6504 → `39`, O 0.857… → `1`, A. S2: 47.78215 → `48`,
O 1.06 → `1`, D. Z1 (`0`, `-0`) ve Z2 (`0.000`, `00`): E 0 → `0`, O 0 → `0`, A. Yakıt -0.00000001 → INVALID_INPUT.

## half-up-tie
a 2.5, c 0, z 0 → G 2.5 → `3`; decimals 0. T1 yakıt 1.25 → E `1` (yarı değil); O 0.5 → `1`; A.
T2 2.5 → `3`; O 1 → `1`; C. T3 3.75 → `4`; O 1.5 → `2`; E.

## equal-decimal-forms
a `001`, c `-0`, z `-0`, Cf `1.000`, d `0.860`, `0.9400`, `01.06`, `1.180`; G = 1; decimals 2.
E1 `007` → 7 → E. E2 `-0` → 0 → A. E3 `0000.94` → 0.94 = d2 → C. Kapasite/mesafe `01000`, `1000.00000000`,
`0001000`, `1000.0` hepsi 1000.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
YENI = ["cii_attained", "cii_required", "cii_ratio", "cii_rating"]
DS = ("0.86", "0.94", "1.06", "1.18")


def CII(tablo, yakitlar, a="1", c="0", z="0", d=DS, decimals=2, gemi="ship", kap="dwt", mesafe="nm", yeni=YENI):
    return {"table": tablo, "ship_column": gemi,
            "fuel_columns": [{"column": s, "cf": cf} for s, cf in yakitlar],
            "capacity_column": kap, "distance_column": mesafe, "a": a, "c": c, "z": z,
            "d1": d[0], "d2": d[1], "d3": d[2], "d4": d[3],
            "attained_column": yeni[0], "required_column": yeni[1], "ratio_column": yeni[2],
            "rating_column": yeni[3], "decimals": decimals}


def SONUC(sutunlar, satirlar, ekler, yeni=YENI):
    return {"table": T(sutunlar + yeni, [s + e for s, e in zip(satirlar, ekler)])}


S1 = ["ship", "fuel", "dwt", "nm"]
F1 = [("fuel", "1")]
BIR = lambda yakit: ["R", yakit, "1000", "1000"]  # noqa: E731
EX1 = dict(a="4745", c="0.5", z="5")
EX1Y = [("hfo_t", "3.114"), ("mdo_t", "3.206")]
EX1S = ["ship", "hfo_t", "mdo_t", "dwt", "nm"]
EX1R = [["S1", "6000", "200", "10000", "50000"], ["S2", "477.8215", "0", "10000", "3114"]]
EX1N = ["cii_attained", "cii_required", "cii_ratio", "cii_rating"]
EX2S = ["imo", "yil", "hfo", "mgo", "dwt", "mil"]
EX2R = [["9000001", "2025", "5400", "0", "63000", "62000"], ["9000002", "2025", "6000", "150", "63000", "62000"]]
EX2N = ["attained", "required", "ratio", "rating"]
TEK = [["K1", "100", "2000", "100000"], ["K2", "116", "2000", "100000"], ["K3", "130", "2000", "100000"],
       ["K4", "150", "2000", "100000"], ["K5", "170", "2000", "100000"], ["K6", "100", "4000", "50000"]]
COK = [["M1", "1000", "100", "200", "50000", "10000"], ["M2", "0", "0", "1800", "25000", "20000"]]
ESIK = ["0.85999999", "0.86", "0.93999999", "0.94", "1.05999999", "1.06", "1.17999999", "1.18", "1.18000001"]
ESIK_E = [["0.86", "1.00", "0.86", "A"], ["0.86", "1.00", "0.86", "B"], ["0.94", "1.00", "0.94", "B"],
          ["0.94", "1.00", "0.94", "C"], ["1.06", "1.00", "1.06", "C"], ["1.06", "1.00", "1.06", "D"],
          ["1.18", "1.00", "1.18", "D"], ["1.18", "1.00", "1.18", "E"], ["1.18", "1.00", "1.18", "E"]]
YAKIN = ["0.85999999", "0.86", "0.86000001", "0.86000002", "0.86000003"]
ALTI_S = ["ship", "yil", "f1", "f2", "f3", "f4", "f5", "f6", "dwt", "nm", "note"]
ALTI_Y = [("f1", "1"), ("f2", "2"), ("f3", "3"), ("f4", "0.5"), ("f5", "0.25"), ("f6", "0.125")]
ALTI_R = [["S1", "2024", "1", "1", "1", "1", "1", "1", "1000", "1000", "abc"],
          ["S1", "2025", "0", "0", "0", "0", "0", "0.8", "1000", "1000", ""],
          [" ", "2025", "0", "0", "0.3", "0", "0", "0", "1000", "1000", "x"]]
YEDI_S = ["ship", "f1", "f2", "f3", "f4", "f5", "f6", "f7", "dwt", "nm"]
SIFIR_R = EX1R + [["Z1", "0", "-0", "10000", "50000"], ["Z2", "0.000", "00", "10000", "1"]]
BUYUK_R = [["D1", "1", "0.0000001", "0.00000001"], ["D2", "799999999920000000000000000", "1000000000", "0.00000001"]]
C_R = [["C2", "1", "10", "5000000"], ["C3", "1", "100", "1000000"], ["C4", "1", "0.00000001", "0.00000001"]]
ESIT_S = ["ship", "fuel", "dwt", "nm"]
ESIT_R = [["E1", "007", "01000", "1000.00000000"], ["E2", "-0", "1000", "0001000"], ["E3", "0000.94", "1000.0", "1000"]]
TABAN = T(EX1S, EX1R)


def GEC(**k):
    """Örnek 1 tabanı üzerinde tek alan değişikliği (geçersiz vektörler için)."""
    girdi = CII(k.pop("tablo", TABAN), k.pop("yakitlar", EX1Y), **{**EX1, **k})
    return girdi


VEKTORLER = [
    {"id": "single-fuel", "case": "typical", "covers": ["fuel-columns-count", "single-fuel", "z-range"],
     "oracle": "single-fuel",
     "input": CII(T(["ship", "hfo", "dwt", "nm"], TEK), [("hfo", "3")], a="4000", c="1", z="0",
                  d=("0.8", "0.9", "1.1", "1.2"), decimals=3),
     "expected": SONUC(["ship", "hfo", "dwt", "nm"], TEK, [
         ["1.500", "2.000", "0.750", "A"], ["1.740", "2.000", "0.870", "B"], ["1.950", "2.000", "0.975", "C"],
         ["2.250", "2.000", "1.125", "D"], ["2.550", "2.000", "1.275", "E"], ["1.500", "1.000", "1.500", "E"]])},
    {"id": "multi-fuel-three", "case": "typical", "covers": ["c-range", "c-zero", "multi-fuel"],
     "oracle": "multi-fuel",
     "input": CII(T(["gemi", "hfo", "mgo", "lng", "gt", "mil"], COK),
                  [("hfo", "3.114"), ("mgo", "3.206"), ("lng", "2.75")], a="10", c="0", z="10", decimals=4,
                  gemi="gemi", kap="gt", mesafe="mil"),
     "expected": SONUC(["gemi", "hfo", "mgo", "lng", "gt", "mil"], COK, [
         ["7.9692", "9.0000", "0.8855", "B"], ["9.9000", "9.0000", "1.1000", "D"]])},
    {"id": "example-1", "case": "edge", "covers": ["fractional-exponent", "multi-fuel", "rating-thresholds",
                                                   "rounded-ratio-vs-rating"],
     "oracle": "example-1",
     "input": CII(T(EX1S, EX1R), EX1Y, **EX1, decimals=2, gemi="ship", kap="dwt", mesafe="nm"),
     "expected": SONUC(EX1S, EX1R, [["38.65", "45.08", "0.86", "A"], ["47.78", "45.08", "1.06", "D"]])},
    {"id": "example-2", "case": "typical", "covers": ["fractional-exponent", "multi-fuel"], "oracle": "example-2",
     "input": CII(T(EX2S, EX2R), [("hfo", "3.114"), ("mgo", "3.206")], a="4745", c="0.622", z="5", decimals=4,
                  gemi="imo", kap="dwt", mesafe="mil", yeni=EX2N),
     "expected": SONUC(EX2S, EX2R, [["4.3051", "4.6641", "0.9230", "B"], ["4.9065", "4.6641", "1.0520", "C"]],
                       yeni=EX2N)},
    # sınırlar
    {"id": "rating-thresholds", "case": "boundary", "covers": ["rating-thresholds", "rounded-ratio-vs-rating"],
     "oracle": "rating-thresholds",
     "input": CII(T(S1, [BIR(y) for y in ESIK]), F1),
     "expected": SONUC(S1, [BIR(y) for y in ESIK], ESIK_E)},
    {"id": "d-order-close", "case": "boundary", "covers": ["d-order", "decimals-range"], "oracle": "d-order",
     "input": CII(T(S1, [BIR(y) for y in YAKIN]), F1, d=("0.86", "0.86000001", "0.86000002", "0.86000003"),
                  decimals=8),
     "expected": SONUC(S1, [BIR(y) for y in YAKIN], [
         ["0.85999999", "1.00000000", "0.85999999", "A"], ["0.86000000", "1.00000000", "0.86000000", "B"],
         ["0.86000001", "1.00000000", "0.86000001", "C"], ["0.86000002", "1.00000000", "0.86000002", "D"],
         ["0.86000003", "1.00000000", "0.86000003", "E"]])},
    {"id": "six-fuels-ship-identity", "case": "boundary",
     "covers": ["duplicate-ship", "fuel-columns-count", "passthrough-columns", "whitespace-ship"],
     "oracle": "fuel-columns-count",
     "input": CII(T(ALTI_S, ALTI_R), ALTI_Y, decimals=3),
     "expected": SONUC(ALTI_S, ALTI_R, [["6.875", "1.000", "6.875", "E"], ["0.100", "1.000", "0.100", "A"],
                                        ["0.900", "1.000", "0.900", "B"]])},
    {"id": "c-two", "case": "boundary", "covers": ["c-range", "capacity-distance-positive"], "oracle": "c-range",
     "input": CII(T(S1, C_R), F1, c="2", d=("0.5", "1", "1.5", "2.5")),
     "expected": SONUC(S1, C_R, [["0.02", "0.01", "2.00", "D"], ["0.01", "0.00", "100.00", "E"],
                                 ["10000000000000000000000.00", "10000000000000000.00", "1000000.00", "E"]])},
    {"id": "z-max", "case": "boundary", "covers": ["z-range"], "oracle": "z-range",
     "input": CII(T(S1, [["Z", "10", "1000", "1000"]]), F1, a="100000000000", z="99.99999999"),
     "expected": SONUC(S1, [["Z", "10", "1000", "1000"]], [["10.00", "10.00", "1.00", "C"]])},
    {"id": "positive-minimum", "case": "boundary", "covers": ["positive-coefficients", "rating-thresholds"],
     "oracle": "positive-coefficients",
     "input": CII(T(S1, [["P1", "1", "1000", "1000"], ["P2", "0", "1000", "1000"], ["P3", "0.00000001", "1000", "1000"],
                         ["P4", "0.5", "1000", "1000"]]), [("fuel", "0.00000001")], a="0.00000001",
                  d=("0.00000001", "0.5", "1", "2"), decimals=8),
     "expected": SONUC(S1, [["P1", "1", "1000", "1000"], ["P2", "0", "1000", "1000"],
                            ["P3", "0.00000001", "1000", "1000"], ["P4", "0.5", "1000", "1000"]], [
         ["0.00000001", "0.00000001", "1.00000000", "D"], ["0.00000000", "0.00000001", "0.00000000", "A"],
         ["0.00000000", "0.00000001", "0.00000001", "B"], ["0.00000001", "0.00000001", "0.50000000", "C"]])},
    {"id": "digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": CII(T(S1, BUYUK_R), F1, a="800000000000000000", c="2"),
     "expected": SONUC(S1, BUYUK_R, [
         ["1000000000000000000000.00", "80000000000000000000000000000000.00", "0.00", "A"],
         ["79999999992000000000000000000000.00", "0.80", "99999999990000000000000000000000.00", "E"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CII(T(EX1S, []), EX1Y, **EX1), "expected": {"table": T(EX1S + YENI, [])}},
    {"id": "decimals-zero-zero-fuel", "case": "boundary",
     "covers": ["decimals-range", "rounded-ratio-vs-rating", "zero-fuel"], "oracle": "zero-fuel",
     "input": CII(T(EX1S, SIFIR_R), EX1Y, **EX1, decimals=0),
     "expected": SONUC(EX1S, SIFIR_R, [["39", "45", "1", "A"], ["48", "45", "1", "D"], ["0", "45", "0", "A"],
                                       ["0", "45", "0", "A"]])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": CII(T(S1, [BIR("1.25"), BIR("2.5"), BIR("3.75")]), F1, a="2.5", decimals=0),
     "expected": SONUC(S1, [BIR("1.25"), BIR("2.5"), BIR("3.75")],
                       [["1", "3", "1", "A"], ["3", "3", "1", "C"], ["4", "3", "2", "E"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["c-zero", "equal-decimal-forms", "z-range"],
     "oracle": "equal-decimal-forms",
     "input": CII(T(ESIT_S, ESIT_R), [("fuel", "1.000")], a="001", c="-0", z="-0",
                  d=("0.860", "0.9400", "01.06", "1.180")),
     "expected": SONUC(ESIT_S, ESIT_R, [["7.00", "1.00", "7.00", "E"], ["0.00", "1.00", "0.00", "A"],
                                        ["0.94", "1.00", "0.94", "C"]])},
    # geçersiz: sınırların hemen dışı
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GEC(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GEC(decimals=-1)},
    {"id": "fuel-columns-empty", "case": "invalid", "covers": ["fuel-columns-count"], "oracle": "sozlesme",
     "input": GEC(yakitlar=[])},
    {"id": "fuel-columns-seven", "case": "invalid", "covers": ["fuel-columns-count"], "oracle": "sozlesme",
     "input": GEC(tablo=T(YEDI_S, [["S", "1", "1", "1", "1", "1", "1", "1", "1000", "1000"]]),
                  yakitlar=[(f"f{i}", "1") for i in range(1, 8)])},
    {"id": "c-over", "case": "invalid", "covers": ["c-range"], "oracle": "sozlesme", "input": GEC(c="2.00000001")},
    {"id": "c-negative", "case": "invalid", "covers": ["c-range"], "oracle": "sozlesme",
     "input": GEC(c="-0.00000001")},
    {"id": "z-hundred", "case": "invalid", "covers": ["z-range"], "oracle": "sozlesme", "input": GEC(z="100")},
    {"id": "z-negative", "case": "invalid", "covers": ["z-range"], "oracle": "sozlesme",
     "input": GEC(z="-0.00000001")},
    {"id": "a-zero", "case": "invalid", "covers": ["positive-coefficients"], "oracle": "sozlesme",
     "input": GEC(a="0")},
    {"id": "cf-zero", "case": "invalid", "covers": ["positive-coefficients"], "oracle": "sozlesme",
     "input": GEC(yakitlar=[("hfo_t", "0"), ("mdo_t", "3.206")])},
    {"id": "d1-zero", "case": "invalid", "covers": ["positive-coefficients"], "oracle": "sozlesme",
     "input": GEC(d=("0", "0.94", "1.06", "1.18"))},
    {"id": "d-equal-forms", "case": "invalid", "covers": ["d-order"], "oracle": "sozlesme",
     "input": GEC(d=("0.86", "0.94", "0.940", "1.18"))},
    {"id": "capacity-zero", "case": "invalid", "covers": ["capacity-distance-positive"], "oracle": "sozlesme",
     "input": GEC(tablo=T(EX1S, [EX1R[0], ["S2", "477.8215", "0", "0", "3114"]]))},
    {"id": "distance-empty", "case": "invalid", "covers": ["capacity-distance-positive"], "oracle": "sozlesme",
     "input": GEC(tablo=T(EX1S, [EX1R[0], ["S2", "477.8215", "0", "10000", ""]]))},
    {"id": "fuel-negative", "case": "invalid", "covers": ["zero-fuel"], "oracle": "sozlesme",
     "input": GEC(tablo=T(EX1S, [EX1R[0], ["S2", "-0.00000001", "0", "10000", "3114"]]))},
    {"id": "attained-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CII(T(S1, [["X", "99999999999999999999999999.9999995", "1", "1"]]), F1, decimals=0)},
    {"id": "ratio-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CII(T(S1, [["R", "100", "100000000", "0.00000001"]]), F1, a="0.00000001", c="2")},
    {"id": "required-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CII(T(S1, [["Q", "1", "0.00000001", "0.00000001"]]), F1, a="30000000000000000", c="2")},
    {"id": "no-rows-bad-c", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": GEC(tablo=T(EX1S, []), c="2.5")},
    # geçersiz: sütun kuralları, hücre, şema
    {"id": "ship-empty", "case": "invalid", "oracle": "sozlesme",
     "input": GEC(tablo=T(EX1S, [EX1R[0], ["", "477.8215", "0", "10000", "3114"]]))},
    {"id": "rating-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": GEC(tablo=T(EX1S + ["cii_rating"], [r + ["A"] for r in EX1R]))},
    {"id": "ratio-rating-same", "case": "invalid", "oracle": "sozlesme",
     "input": GEC(yeni=["cii_attained", "cii_required", "cii", "cii"])},
    {"id": "ship-fuel-same", "case": "invalid", "oracle": "sozlesme", "input": GEC(gemi="hfo_t")},
    {"id": "duplicate-fuel-column", "case": "invalid", "oracle": "sozlesme",
     "input": GEC(yakitlar=[("hfo_t", "3.114"), ("hfo_t", "3.206")])},
    {"id": "a-json-number", "case": "invalid", "oracle": "sozlesme", "input": {**GEC(), "a": 4745}},
]
