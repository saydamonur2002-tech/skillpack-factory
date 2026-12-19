from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "bmi-class"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute body mass index from weight in kg and height in cm exactly, round it half-up and append it with "
            "the WHO adult class label as two new columns of the shared table. Not a diagnosis or a weight target.")
GOVDE = (
    "Her satırda kilo (kg) ve boydan (cm) beden kütle indeksini (BKİ = 10000 × kilo / boy², kg/m²) kesin kesirle "
    "hesaplar, WHO yetişkin sınıf etiketini belirler ve ikisini `bmi_column` ve `class_column` adlarıyla tablonun "
    "sonuna ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Kapsam: tıbbi tanı, diyet reçetesi, kilo hedefi ya da tedavi önerisi değildir; hedef ya da \"olması gereken\" "
    "kilo üretilmez. Yalnız 18 yaş üstü yetişkin kesim noktaları uygulanır; çocuk, ergen, yaşlı, gebe ve etnik "
    "gruba özgü kesim noktaları kapsam dışıdır. Beceri yaşı bilmez; uygun satırları seçmek zincirin işidir.\n\n"
    "Girdi: `table`, `weight_column`, `height_column`, `bmi_column`, `class_column` ve `decimals` (0–4 JSON tam "
    "sayısı, satır olmasa da doğrulanır); başka alan yoktur.\n\n"
    "- Boy birimi santimetredir; beceri birimi tahmin etmez ve dönüştürmez (`1.75` 1.75 cm sayılır).\n"
    "- Kilo ve boy hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç) ve > 0'dır "
    "(`0`, `-0`, negatif, boş ya da yalnız boşluklu hücre geçersiz). Fizyolojik akla yatkınlık denetimi yoktur.\n"
    "- BKİ `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok). Yazılan değerin tam kısmı 32 basamağı aşarsa bütün girdi "
    "geçersizdir.\n"
    "- Sınıf yuvarlanmamış kesin BKİ ile belirlenir; alt sınır dahil, üst sınır hariç: `underweight` < 18.5 ≤ "
    "`normal` < 25 ≤ `overweight` < 30 ≤ `obese_class_1` < 35 ≤ `obese_class_2` < 40 ≤ `obese_class_3`.\n\n"
    "Önkoşullar: dört ad boş değildir ve yalnız boşluk karakterlerinden oluşmaz; eşleşme harf duyarlı, kırpmasız "
    "dizgi eşitliğidir. `weight_column` ve `height_column` tabloda vardır ve farklıdır; `bmi_column` ve "
    "`class_column` tabloda yoktur ve farklıdır; her satır başlık genişliğindedir. Adı geçmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız iki sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "height_column", "bmi_column", "class_column", "decimals"],
    "description": "Tablo, kilo (kg) ve boy (cm) sütunlarının adları, iki yeni sütun adı ve BKİ kesir basamağı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "height_column": SUTUN_ADI, "bmi_column": SUTUN_ADI,
        "class_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 4},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["mixed-table", "six-classes"]
SINIRLAR = ["class-boundaries", "class-boundaries-real-height", "decimals-range", "fraction-digits-max",
            "integer-digits-max", "no-rows", "positive-values"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-not-float", "half-up-tie", "height-in-metres", "names-exact-match",
         "no-plausibility-check", "rounding-not-class", "unnamed-columns"]
KAPSAM = {
    "mixed-table": "Danışan tablosu: tarih ve not sütunları, karışık sınıflar, aynı danışan iki satırda.",
    "six-classes": "Her WHO yetişkin sınıfından birer satır, farklı boylarla.",
    "class-boundaries": "Boy 200 cm: kesin 18.5, 25, 30, 35, 40 ve her birinin 0.01 kg altı ve üstü.",
    "class-boundaries-real-height": "Boy 150, 160, 170, 180 cm'de kesin sınır kiloları (78.75, 76.8, 72.25, 59.94, "
                                    "129.6) ve 0.01 kg altı.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 4 geçerli; 5 ve -1 (satırsız tabloda da), `\"2\"`, `true` "
                      "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı kilo ve boy kesin işlenir (sınırın hemen üstü ve altı); 9 kesir "
                           "basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yazılan BKİ geçerli; bölmeyle ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; ad kuralları ve `decimals` yine denetlenir.",
    "positive-values": "En küçük pozitif değer 0.00000001 geçerli; `0`, `-0`, negatif INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 22.85 → 22.9, 22.75 → 22.8, 22.50005 → 22.5001, 22.5 → 23; yarıya "
                   "yakın ama yarı olmayan 22.849999995 → 22.8.",
    "rounding-not-class": "Yazılan değer sınıra yuvarlansa da sınıf kesin değerle: 24.9975 → `25.00` `normal`, "
                          "24.5 → `25` `normal`, 29.95 → `30.0` `overweight`.",
    "exact-not-float": "Kayan noktada sınırın altına düşen kesin sınır değerleri (64 kg/160 cm = 25, 89.6/160 = 35, "
                       "47.36/160 = 18.5, 62.41/158 = 25, 104.976/162 = 40) üst sınıfa girer.",
    "height-in-metres": "Boy `1.75` santimetre sayılır: 70 kg → 228571.4, `obese_class_3`; dönüştürme yok.",
    "no-plausibility-check": "Akla yatkın olmayan değerler (500 kg/50 cm, 2 kg/250 cm) yine hesaplanır.",
    "decimal-forms": "`070.0`, `0175`, `74.000`, `200.0`, `0072.25` sayısal değeriyle hesaplanır; hücreler olduğu "
                     "gibi kalır.",
    "names-exact-match": "Harf duyarlı ve kırpmasız eşleşme: `BKI` varken `bki` yeni ad, `Kilo` ve `kilo` ayrı, "
                         "sondaki boşluklu `sinif ` geçerli yeni ad; `Kilo`, ` kilo` ve ` ` ad olarak "
                         "INVALID_INPUT.",
    "unnamed-columns": "Adı geçmeyen sütunlarda boş ve sayısal olmayan hücreler denetlenmez, değişmeden geçer.",
    "duplicate-rows": "Aynı danışan kodu iki satırda: her satır bağımsız hesaplanır.",
}
ORNEK_GECERLI = "mixed-table"
ORNEK_GECERSIZ = "height-zero"
OGRETI = ("BKİ = 10000 × kilo / boy² (kilo kg, boy cm) kesin kesir olarak hesaplanır ve yalnız sonda bir kez istenen "
          "kesir basamağına tam yarıda sıfırdan uzağa yuvarlanır. Sınıf yuvarlanmamış BKİ ile, alt sınır dahil üst "
          "sınır hariç WHO yetişkin aralıklarından seçilir; bu yüzden 24.9975 `25.00` yazılır ama `normal`dır. "
          "Beceri birim tahmin etmez, yaş bilmez ve tıbbi yorum yapmaz.")
KAYNAK = ("BKİ tanımı: Quetelet indeksi, kg/m²; sınıf sınırları: WHO yetişkin BKİ sınıflaması (18.5, 25, 30, 35, 40). "
          "Sözleşmeye göre sınırlar olgu olarak verilmiş, atıf bellekten yazılmış ve doğrulanmamıştır; bu paket "
          "sözleşmedeki sınırları uygular. Yuvarlama: ondalık basamağa uygulanmış roundTiesToAway. Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı ve yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: BKİ = 10000 × kilo / boy² kesin kesir; boy² elle çarpıldı, bölüm uzun bölmeyle bulundu. Yazılan
değer `decimals` basamağından sonraki kalanın yarıyla karşılaştırılmasıyla `half_up` yuvarlanır. Sınıf yuvarlanmamış
değerle seçilir (alt sınır dahil, üst hariç): < 18.5 underweight, < 25 normal, < 30 overweight, < 35 obese_class_1,
< 40 obese_class_2, ≥ 40 obese_class_3. Boy 200 cm'de BKİ = kilo / 4, boy 100 cm'de BKİ = kilo.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir; yazılan BKİ baştaki sıfırsızdır, 1'den küçükse tam kısmı `0` yazılır
  (ondalık metin deseni en az bir tam basamak ister).
- Tabloda adı geçmeyen ve yalnız boşluktan oluşan sütun adı (ör. `" "`) için sözleşme sessizdir; vektör yok.
- `decimals` için `2.0` sözleşmeye göre geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir; bu yüzden nesne vektörü yazılmadı (çağrı düzeyinde sınanmalı).
- İstekte yinelenen JSON anahtarı `INVALID_JSON`dur; nesne vektörüyle ifade edilemez, vektör yok.
- NBSP gibi `str.isspace()` doğru olan Unicode boşlukları da ad olarak geçersizdir (sözleşmeden çıkar); yer
  sınırı nedeniyle ayrı vektör yazılmadı, ` ` vektörü bu kuralı sınar.

## mixed-table
decimals 1. tarih ve not sütunları (boş, `kontrol`, `x`, `-`, `?`) denetlenmez. D-101 iki kez.
D-101 82.5/178: 178² = 31684; 825000/31684 = 26.0383… → 26.0 overweight.
D-102 54/165: 165² = 27225; 540000/27225 = 19.8347… → 19.8 normal.
D-103 47.3/168: 168² = 28224; 473000/28224 = 16.7587… → 16.8 underweight.
D-101 81.9/178: 819000/31684 = 25.8490… → 25.8 overweight.
D-104 103/172: 172² = 29584; 1030000/29584 = 34.8161… → 34.8 obese_class_1.

## six-classes
decimals 2. 45/160: 450000/25600 = 17.578125 → 17.58 underweight. 68/181: 181² = 32761; 680000/32761 = 20.7564… →
20.76 normal. 77/168: 770000/28224 = 27.2817… → 27.28 overweight. 95/175: 175² = 30625; 950000/30625 = 31.0204… →
31.02 obese_class_1. 112/176: 176² = 30976; 1120000/30976 = 36.1570… → 36.16 obese_class_2. 131/170: 170² = 28900;
1310000/28900 = 45.3287… → 45.33 obese_class_3.

## class-boundaries
Boy 200, decimals 2, BKİ = kilo / 4.
Tam: 74 → 18.5 → 18.50 normal; 100 → 25.00 overweight; 120 → 30.00 obese_class_1; 140 → 35.00 obese_class_2;
160 → 40.00 obese_class_3.
0.01 altı: 73.99 → 18.4975 → 18.50 underweight; 99.99 → 24.9975 → 25.00 normal; 119.99 → 29.9975 → 30.00
overweight; 139.99 → 34.9975 → 35.00 obese_class_1; 159.99 → 39.9975 → 40.00 obese_class_2. (yazılan değer sınıra
yuvarlanır, sınıf değişmez)
0.01 üstü: 74.01 → 18.5025 → 18.50 normal; 100.01 → 25.0025 → 25.00 overweight; 120.01 → 30.0025 → 30.00
obese_class_1; 140.01 → 35.0025 → 35.00 obese_class_2; 160.01 → 40.0025 → 40.00 obese_class_3.

## class-boundaries-real-height
decimals 3. 180² = 32400: 59.94 → 599400/32400 = 18.5 → 18.500 normal; 59.93 → 599300/32400 = 18.49691… → 18.497
underweight; 129.6 → 1296000/32400 = 40 → 40.000 obese_class_3; 129.59 → 39.99691… → 39.997 obese_class_2.
170² = 28900: 72.25 → 25 → 25.000 overweight; 72.24 → 722400/28900 = 24.99653… → 24.997 normal.
160² = 25600: 76.8 → 30 → 30.000 obese_class_1; 76.79 → 767900/25600 = 29.99609… → 29.996 overweight.
150² = 22500: 78.75 → 35 → 35.000 obese_class_2; 78.74 → 787400/22500 = 34.99555… → 34.996 obese_class_1.

## decimals-range
decimals 0 (nokta yok): 90/200 = 22.5 → 23 normal; 98/200 = 24.5 → 25 normal; 139.8/200 = 34.95 → 35
obese_class_1; 119.9/200 = 29.975 → 30 overweight; 70/175 = 22.857… → 23 normal; 50/170 = 500000/28900 =
17.301… → 17 underweight.
decimals 4: 70/175 = 700000/30625 = 22.857142857… → 22.8571 normal; 90.0002/200 = 22.50005 tam yarı → 22.5001
normal; 72.25/170 = 25 → 25.0000 overweight; 60/180 = 600000/32400 = 18.518518… → 18.5185 normal.
decimals 5, -1 (satırlı ve satırsız), `"2"`, `true` → INVALID_INPUT.

## half-up-tie
decimals 1, boy 200 (BKİ = kilo / 4): 91.4 → 22.85 → 22.9; 91 → 22.75 → 22.8; 74.2 → 18.55 → 18.6 normal;
66.2 → 16.55 → 16.6 underweight; 91.39999999 → 22.8499999975 (yarı değil) → 22.8. Boy 100: 29.95 → 29.95 → 30.0
ama overweight.

## integer-digits-max
N = 32 dokuz. Boy 100 → BKİ = kilo. decimals 1: N → N.0; N.5 → N.5; N.94 → N.9 (kalan 0.04 < 0.05). Hepsi
obese_class_3. N / 99.99 cm: 10000 × N / 9998.0001 > N ve ≥ 10^32 → 33 basamak → INVALID_INPUT. N.95 / 100,
decimals 1 → tam yarı → N + 1 = 10^32 → 33 basamak → INVALID_INPUT.

## positive-values
decimals 4. 0.00000001 / 100 → 0.00000001 → 0.0000 underweight. 0.00000001 / 0.00000001 → 10000 × 10^-8 / 10^-16 =
10^12 → 1000000000000.0000 obese_class_3. Kilo `-0`, `-70`, boy `0` → INVALID_INPUT.

## fraction-digits-max
decimals 4. 72.25000001 / 170 → 25 + 0.00000001 / 2.89 = 25.0000000034… → 25.0000 overweight (sınırın hemen
üstü). 100 / 200.00000001 → 1000000 / (40000.000004 + 10^-16) < 25 → ≈ 24.9999999975 → 25.0000 normal (sınırın
hemen altı). Kilo `70.123456789` (9 kesir) → INVALID_INPUT.

## height-in-metres
decimals 1. 70 / 1.75 → 700000 / 3.0625 = 228571.428571… → 228571.4 obese_class_3. 70 / 175 → 22.9 normal.

## no-plausibility-check
decimals 1. 500 / 50 → 5000000 / 2500 = 2000 → 2000.0 obese_class_3. 2 / 250 → 20000 / 62500 = 0.32 → 0.3
underweight. 0.5 / 30 → 5000 / 900 = 5.555… → 5.6 underweight.

## decimal-forms
decimals 2. `070.0` / `0175` → 22.857… → 22.86 normal; `74.000` / `200.0` → 18.50 normal; `0072.25` / `170.000` → 25.00
overweight. Hücreler olduğu gibi kalır.

## exact-not-float
decimals 2. 64 / 160 → 640000 / 25600 = 25 → 25.00 overweight; 89.6 / 160 → 35 → 35.00 obese_class_2; 47.36 / 160
→ 18.5 → 18.50 normal; 62.41 / 158 → 624100 / 24964 = 25 → 25.00 overweight; 104.976 / 162 → 1049760 / 26244 = 40
→ 40.00 obese_class_3. (kilo / (boy / 100)² kayan noktada bunların hepsini alt sınıfa düşürür.)

## names-exact-match
Sütunlar `Kilo`, `kilo`, `boy`, `BKI`; weight `kilo`, bmi `bki`, class `sinif ` (sondaki boşluk). decimals 1.
70 / 175 → 22.9 normal (`Kilo` = 90 kullanılmaz). Sütunlar sonra `bki`, `sinif `.
`Kilo` (tabloda yalnız `kilo`), ` kilo` → tabloda yok → INVALID_INPUT; class ` ` → yalnız boşluk → INVALID_INPUT.

## no-rows
Satır yok, decimals 4 → sütunlar kilo, boy, bki, sinif; rows []. Satırsızken decimals 5 ve tabloda var olan
`class_column` → INVALID_INPUT.

## Geçersiz (sözleşme)
Boy `0`; kilo `-0`; kilo `-70`; kilo 9 kesir; ikinci satırda kilo `""` (ilk satır geçerli, kısmi sonuç yok); boy
`"  "`; kilo `70,2`; `bmi_column` tabloda var; `bmi_column` = `class_column`; `weight_column` = `height_column`;
satır genişliği; fazladan `mode`; eksik `class_column`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
KB = ["kilo", "boy"]
KBO = ["kilo", "boy", "bki", "sinif"]
N = "9" * 32


def B(satirlar, ondalik=1, sutunlar=KB, kilo="kilo", boy="boy", bki="bki", sinif="sinif"):
    return {"table": T(sutunlar, satirlar), "weight_column": kilo, "height_column": boy, "bmi_column": bki,
            "class_column": sinif, "decimals": ondalik}


def SONUC(satirlar, sutunlar=KBO):
    return {"table": T(sutunlar, satirlar)}


def EK(satirlar, sonuclar):
    return [s + list(r) for s, r in zip(satirlar, sonuclar)]


KARISIK_S = ["danisan", "tarih", "kilo", "boy", "not"]
KARISIK = [["D-101", "2026-11-02", "82.5", "178", ""], ["D-102", "2026-11-02", "54", "165", "kontrol"],
           ["D-103", "", "47.3", "168", "x"], ["D-101", "2026-11-16", "81.9", "178", "-"],
           ["D-104", "2026-11-03", "103", "172", "?"]]
ALTI = [["45", "160"], ["68", "181"], ["77", "168"], ["95", "175"], ["112", "176"], ["131", "170"]]
SINIR = [[k, "200"] for k in ["74", "100", "120", "140", "160", "73.99", "99.99", "119.99", "139.99", "159.99",
                               "74.01", "100.01", "120.01", "140.01", "160.01"]]
GERCEK = [["59.94", "180"], ["59.93", "180"], ["129.6", "180"], ["129.59", "180"], ["72.25", "170"],
          ["72.24", "170"], ["76.8", "160"], ["76.79", "160"], ["78.75", "150"], ["78.74", "150"]]
SIFIR = [["90", "200"], ["98", "200"], ["139.8", "200"], ["119.9", "200"], ["70", "175"], ["50", "170"]]
DORT = [["70", "175"], ["90.0002", "200"], ["72.25", "170"], ["60", "180"]]
YARI = [["91.4", "200"], ["91", "200"], ["74.2", "200"], ["66.2", "200"], ["91.39999999", "200"], ["29.95", "100"]]
BUYUK = [[N, "100"], [N + ".5", "100"], [N + ".94", "100"]]
KUCUK = [["0.00000001", "100"], ["0.00000001", "0.00000001"]]
KESIR = [["72.25000001", "170"], ["100", "200.00000001"]]
METRE = [["70", "1.75"], ["70", "175"]]
AKIL = [["500", "50"], ["2", "250"], ["0.5", "30"]]
BICIM = [["070.0", "0175"], ["74.000", "200.0"], ["0072.25", "170.000"]]
KAYAN = [["64", "160"], ["89.6", "160"], ["47.36", "160"], ["62.41", "158"], ["104.976", "162"]]
U, NO, OV, O1, O2, O3 = "underweight", "normal", "overweight", "obese_class_1", "obese_class_2", "obese_class_3"
IKI = [["70", "175"]]
VEKTORLER = [
    {"id": "mixed-table", "case": "typical", "covers": ["duplicate-rows", "mixed-table", "unnamed-columns"],
     "oracle": "mixed-table", "input": B(KARISIK, 1, KARISIK_S),
     "expected": SONUC(EK(KARISIK, [("26.0", OV), ("19.8", NO), ("16.8", U), ("25.8", OV), ("34.8", O1)]),
                       KARISIK_S + ["bki", "sinif"])},
    {"id": "six-classes", "case": "typical", "covers": ["six-classes"], "oracle": "six-classes",
     "input": B(ALTI, 2, ["kg", "cm"], "kg", "cm", "BKI", "WHO"),
     "expected": SONUC(EK(ALTI, [("17.58", U), ("20.76", NO), ("27.28", OV), ("31.02", O1), ("36.16", O2),
                                 ("45.33", O3)]), ["kg", "cm", "BKI", "WHO"])},
    # sınırlar
    {"id": "class-boundaries", "case": "boundary", "covers": ["class-boundaries", "rounding-not-class"],
     "oracle": "class-boundaries", "input": B(SINIR, 2),
     "expected": SONUC(EK(SINIR, [("18.50", NO), ("25.00", OV), ("30.00", O1), ("35.00", O2), ("40.00", O3),
                                  ("18.50", U), ("25.00", NO), ("30.00", OV), ("35.00", O1), ("40.00", O2),
                                  ("18.50", NO), ("25.00", OV), ("30.00", O1), ("35.00", O2), ("40.00", O3)]))},
    {"id": "class-boundaries-real-height", "case": "boundary", "covers": ["class-boundaries-real-height"],
     "oracle": "class-boundaries-real-height", "input": B(GERCEK, 3),
     "expected": SONUC(EK(GERCEK, [("18.500", NO), ("18.497", U), ("40.000", O3), ("39.997", O2), ("25.000", OV),
                                   ("24.997", NO), ("30.000", O1), ("29.996", OV), ("35.000", O2),
                                   ("34.996", O1)]))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "rounding-not-class"],
     "oracle": "decimals-range", "input": B(SIFIR, 0),
     "expected": SONUC(EK(SIFIR, [("23", NO), ("25", NO), ("35", O1), ("30", OV), ("23", NO), ("17", U)]))},
    {"id": "decimals-four", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(DORT, 4),
     "expected": SONUC(EK(DORT, [("22.8571", NO), ("22.5001", NO), ("25.0000", OV), ("18.5185", NO)]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(BUYUK, 1),
     "expected": SONUC(EK(BUYUK, [(N + ".0", O3), (N + ".5", O3), (N + ".9", O3)]))},
    {"id": "smallest-positive", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-values",
     "input": B(KUCUK, 4),
     "expected": SONUC(EK(KUCUK, [("0.0000", U), ("1000000000000.0000", O3)]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["class-boundaries", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(KESIR, 4),
     "expected": SONUC(EK(KESIR, [("25.0000", OV), ("25.0000", NO)]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B([], 4), "expected": SONUC([])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "rounding-not-class"], "oracle": "half-up-tie",
     "input": B(YARI, 1),
     "expected": SONUC(EK(YARI, [("22.9", NO), ("22.8", NO), ("18.6", NO), ("16.6", U), ("22.8", NO),
                                 ("30.0", OV)]))},
    {"id": "height-in-metres", "case": "edge", "covers": ["height-in-metres"], "oracle": "height-in-metres",
     "input": B(METRE, 1), "expected": SONUC(EK(METRE, [("228571.4", O3), ("22.9", NO)]))},
    {"id": "no-plausibility-check", "case": "edge", "covers": ["no-plausibility-check"],
     "oracle": "no-plausibility-check", "input": B(AKIL, 1),
     "expected": SONUC(EK(AKIL, [("2000.0", O3), ("0.3", U), ("5.6", U)]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(BICIM, 2), "expected": SONUC(EK(BICIM, [("22.86", NO), ("18.50", NO), ("25.00", OV)]))},
    {"id": "exact-not-float", "case": "edge", "covers": ["exact-not-float"], "oracle": "exact-not-float",
     "input": B(KAYAN, 2),
     "expected": SONUC(EK(KAYAN, [("25.00", OV), ("35.00", O2), ("18.50", NO), ("25.00", OV), ("40.00", O3)]))},
    {"id": "names-exact-match", "case": "edge", "covers": ["names-exact-match"], "oracle": "names-exact-match",
     "input": B([["90", "70", "175", "eski"]], 1, ["Kilo", "kilo", "boy", "BKI"], sinif="sinif "),
     "expected": SONUC([["90", "70", "175", "eski", "22.9", NO]], ["Kilo", "kilo", "boy", "BKI", "bki", "sinif "])},
    # geçersiz: decimals
    {"id": "decimals-five", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(IKI, 5)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(IKI, -1)},
    {"id": "decimals-five-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B([], 5)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(IKI, "2")},
    {"id": "decimals-true", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(IKI, True)},
    # geçersiz: 32 tam basamak
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B([[N, "99.99"]], 1)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B([[N + ".95", "100"]], 1)},
    # geçersiz: hücreler
    {"id": "height-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": B([["70", "0"]], 1)},
    {"id": "weight-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": B([["-0", "175"]], 1)},
    {"id": "weight-negative", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": B([["-70", "175"]], 1)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B([["70.123456789", "175"]], 4)},
    {"id": "weight-empty-later-row", "case": "invalid", "oracle": "sozlesme",
     "input": B([["70", "175"], ["", "170"]], 1)},
    {"id": "height-whitespace-cell", "case": "invalid", "oracle": "sozlesme", "input": B([["70", "  "]], 1)},
    {"id": "weight-comma", "case": "invalid", "oracle": "sozlesme", "input": B([["70,2", "175"]], 1)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": B([["70", "175"], ["70"]], 1)},
    # geçersiz: adlar
    {"id": "bmi-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B([["70", "175", "x"]], 1, KB + ["bki"])},
    {"id": "bmi-equals-class", "case": "invalid", "oracle": "sozlesme", "input": B(IKI, 1, sinif="bki")},
    {"id": "weight-equals-height", "case": "invalid", "oracle": "sozlesme", "input": B(IKI, 1, boy="kilo")},
    {"id": "weight-column-case", "case": "invalid", "covers": ["names-exact-match"], "oracle": "sozlesme",
     "input": B(IKI, 1, kilo="Kilo")},
    {"id": "weight-column-leading-space", "case": "invalid", "covers": ["names-exact-match"], "oracle": "sozlesme",
     "input": B(IKI, 1, kilo=" kilo")},
    {"id": "class-column-whitespace", "case": "invalid", "covers": ["names-exact-match"], "oracle": "sozlesme",
     "input": B(IKI, 1, sinif=" ")},
    {"id": "no-rows-class-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B([], 1, sinif="boy")},
    # geçersiz: alanlar
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(IKI, 1), "mode": "adult"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(IKI, 1).items() if k != "class_column"}},
]
