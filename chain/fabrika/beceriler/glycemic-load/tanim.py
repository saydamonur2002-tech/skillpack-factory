from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "glycemic-load"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute glycemic load per food portion as GI times available carbohydrate grams over 100, exactly, and "
            "append it rounded half-up with a low/medium/high class label. Arithmetic only, not dietary advice.")
GOVDE = (
    "**Kapsam:** bu beceri tıbbi tanı, diyet reçetesi, kilo verme ya da kalori kısıtlama hedefi, tedavi önerisi "
    "değildir. Çıktı yalnız hesaplanan sayı ve sınıf etiketidir; hedef ya da \"olması gereken\" değer üretilmez. "
    "Beceride besin tablosu ya da GI veritabanı yoktur: GI değerleri ve karbonhidrat miktarları girdiden gelir, "
    "beceri bunları doğrulamaz ya da tamamlamaz. Öğün ya da gün toplamı bu becerinin işi değildir (zincirde "
    "`table-group-sum`).\n\n"
    "Her satırda (bir besin porsiyonu) glisemik indeks ve porsiyondaki kullanılabilir karbonhidrattan glisemik "
    "yükü (GY) hesaplar, düşük/orta/yüksek sınıf etiketini belirler ve ikisini `load_column` ve `class_column` "
    "adlarıyla, bu sırayla tablonun sonuna ekler. Girdi sütunları, hücreleri ve satır sırası değişmez; satırlar "
    "bağımsızdır, yinelenen satır ayrı hesaplanır.\n\n"
    "Girdi: `table`, `gi_column`, `carb_column`, `load_column`, `class_column`, `decimals` (0–4 JSON tam sayısı); "
    "hepsi zorunludur, başka alan yoktur. `decimals` satır olmasa da doğrulanır.\n\n"
    "Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `+`, üs, binlik ayraç, boşluk yok; "
    "`-0` sıfırdır). GI (glikoz = 100 ölçeği) 0 ≤ GI ≤ 100, uçlar dahil. Karbonhidrat (gram) ≥ 0; üst sınırı "
    "yoktur. Adı geçen sütunda boş hücre geçersizdir.\n\n"
    "Hesap: GY = GI × karbonhidrat / 100, kesin kesirle (kayan nokta yok). Yazılan GY `decimals` kesir basamağına "
    "`half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 "
    "ise nokta yok); `-0` yazılmaz. Yazılan GY'nin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Sınıf kesin GY ile belirlenir, yuvarlanmış değerle değil: `low` GY ≤ 10; `medium` 10 < GY < 20; `high` "
    "GY ≥ 20. Etiketler bu sabit ASCII dizgileridir.\n\n"
    "Önkoşullar: istekteki dört ad boş değildir ve yalnız boşluk karakterlerinden oluşmaz; eşleşme birebir ve harf "
    "duyarlıdır, kırpma yoktur. `gi_column` ve `carb_column` tabloda vardır ve birbirinden farklıdır; "
    "`load_column` ve `class_column` tabloda yoktur ve birbirinden farklıdır; her satır başlık genişliğindedir; "
    "adı geçmeyen sütunlar denetlenmez ve aynen taşınır. Satırsız tablo: iki sütun adı eklenir, `rows` boş. "
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "gi_column", "carb_column", "load_column", "class_column", "decimals"],
    "description": "Tablo, GI ve karbonhidrat (g) sütunlarının adları, glisemik yük ve sınıf için yeni sütun "
                   "adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "gi_column": SUTUN_ADI, "carb_column": SUTUN_ADI, "load_column": SUTUN_ADI,
        "class_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 4},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["high", "low", "medium"]
SINIRLAR = ["carb-nonnegative", "class-boundaries", "decimals-range", "fraction-digits-max", "gi-range",
            "integer-digits-max", "no-rows"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-class-vs-rounded", "half-up-tie", "name-matching",
         "negative-zero", "not-a-tie", "untouched-columns"]
KAPSAM = {
    "low": "GY ≤ 10 olan porsiyonlar `low` (GY 0 ve tam 10 dahil).",
    "medium": "10 < GY < 20 olan porsiyonlar `medium`.",
    "high": "GY ≥ 20 olan porsiyonlar `high` (tam 20 dahil).",
    "class-boundaries": "Kesin GY tam 10 (`low`) ve tam 20 (`high`); hemen yanları 10.00000001 ve 19.99999999 "
                        "`medium`, 9.999999995 `low`, 20.000000004 `high`.",
    "gi-range": "GI `0`, `-0`, `99.99999999`, `100` geçerli; `100.00000001` ve `-0.00000001` INVALID_INPUT.",
    "carb-nonnegative": "Karbonhidrat `0`, `-0`, `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 4 geçerli; 5, -1, `\"2\"` ve satırsız tabloda 5 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı karbonhidrat ve GY geçerli; yuvarlamayla 33 basamak ve 33 basamaklı "
                          "hücre INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı GI ve karbonhidrat kesin çarpılır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir, `rows` boş; adlar ve `decimals` yine denetlenir.",
    "exact-class-vs-rounded": "Sınıf kesin GY ile: `10.00` yazılan 10.0035 `medium`, 9.995 `low`; `20` yazılan "
                              "19.5 `medium`.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 4.785 → 4.79, 0.25 → 0.3, 19.95 → 20.0, 2.5 → 3, 0.5 → 1.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan GY (4.78499999, 4.78500001, 0.0049999999, 0.0050000001) en "
                 "yakına.",
    "negative-zero": "`-0` GI ya da karbonhidrat GY 0 verir ve `0.00` gibi eksi işaretsiz yazılır.",
    "decimal-forms": "`072`, `030.50`, `0100`, `00.5`, `50.000` gibi yazımlar sayısal değeriyle hesaplanır; "
                     "hücreler olduğu gibi kalır.",
    "name-matching": "Birebir, harf duyarlı eşleşme: `GY` varken `gy` yeni ad; boşluk içeren ve sonda boşluklu "
                     "adlar olduğu gibi.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş ve sayı olmayan hücreler denetlenmez ve aynen taşınır.",
    "duplicate-rows": "Aynı besinin iki satırı ayrı ayrı hesaplanır, birleştirme yoktur.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "gi-above-max"
OGRETI = ("Glisemik yük GI × kullanılabilir karbonhidrat (g) / 100'dür; kesin kesirle hesaplanır ve yalnız yazarken "
          "bir kez `half_up` ile yuvarlanır. Sınıf yuvarlanmış değerle değil kesin değerle belirlenir: 10 ve altı "
          "`low`, 20 ve üstü `high`, arası `medium`. Bu bir aritmetik aracıdır; diyet önerisi değildir.")
KAYNAK = ("Tanım: GY = GI × kullanılabilir karbonhidrat (g) / 100 (Salmerón ve ark. 1997; Foster-Powell, Holt ve "
          "Brand-Miller 2002; sözleşmedeki atıf bellekten, doğrulanmadı); sınıf kesim noktaları sözleşmede olgu "
          "olarak verilir. Beklenen değerler beceri koşusundan önce elle çarpma ve bölmeyle hesaplandı; ayrıca "
          "yalnız aritmetik denetimi için `fractions.Fraction` ile kesin çarpım, yarıya uzaklık ve sınıf kesimi "
          "ayrı küçük bir betikte karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: GY = GI × karbonhidrat / 100 kesin (iki ondalığın çarpımı, sonra iki basamak sola kaydırma);
yazılan değer `decimals` basamağındaki kalanın yarıyla karşılaştırılmasıyla `half_up` yuvarlanır. Sınıf kesin
GY'den: ≤ 10 `low`, 10 < GY < 20 `medium`, ≥ 20 `high`. N = 32 tane 9 (10^32 − 1).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu `{"table": {...}}` biçimindedir; `load_column` sonra `class_column` en sona eklenir.
- `decimals` için JSON `2.0` sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur; bu yüzden `2.0` vektörü yazılmadı, yalnız `"2"` metni sınandı.
- İstek JSON'unda yinelenen anahtar (`INVALID_JSON`) vektör nesnesiyle ifade edilemez; vektör yok.
- `-0` dışındaki eksi sıfır yazımları (`-0.0`) yalnız karbonhidratta, sayısal değeri 0 olduğu için geçerli
  sayıldı (sözleşme "negatif geçersiz" der; `-0.0` negatif değildir).
- Tablo sütun adı olarak yalnız boşluktan oluşan ama istekte adı geçmeyen sütunun geçerliliği sözleşmede açık
  değil; bu durum sınanmadı. İstekte geçen yalnız-boşluk ad her durumda geçersizdir.
- Hata önceliği tek koddur (INVALID_INPUT); hangi kuralın önce denetlendiği sınanmaz.

## contract-example-1
Sözleşme Örnek 1, yeniden hesaplandı, decimals 1.
B-11 72 × 30 = 2160 → 21.6 → `21.6` high. B-12 50 × 20 = 1000 → 10 tam → `10.0` low.
B-13 40 × 50 = 2000 → 20 tam → `20.0` high. B-14 0 × 35 = 0 → `0.0` low.

## medium-rows
decimals 2. 55 × 20 = 1100 → 11 → `11.00`; 61 × 25 = 1525 → 15.25 → `15.25`; 70 × 27 = 1890 → 18.9 → `18.90`;
64 × 16.5 = 1056 → 10.56 → `10.56`. Hepsi 10 < GY < 20 → medium.

## mixed-classes
decimals 3. 38 × 12.6 = 478.8 → 4.788 low; 87 × 23.4 = 2035.8 → 20.358 high; 66 × 17 = 1122 → 11.220 medium;
59 × 33.3 = 1964.7 → 19.647 medium.

## class-boundaries
decimals 4. 100 × 10 → 10 tam → `10.0000` low. 25 × 40 → 10 tam → `10.0000` low.
100 × 10.00000001 = 10.00000001 → `10.0000` (5. basamak 0) medium.
50 × 19.99999999 = 999.9999995 → 9.999999995 → 4 basamak: 9.9999|99995, kalan > yarı → `10.0000`, sınıf low.
100 × 19.99999999 = 19.99999999 → `20.0000` (kalan 0.00009999 > yarı 0.00005), sınıf medium.
100 × 20 → 20 → `20.0000` high. 40 × 50.00000001 = 2000.0000004 → 20.000000004 → `20.0000` high.

## gi-range
decimals 2, karbonhidrat 30. GI 0 → 0 → `0.00` low. GI -0 → 0 → `0.00` low (eksi işaret yazılmaz).
GI 99.99999999 → 2999.9999997 / 100 = 29.999999997 → `30.00` high. GI 100 → 30 → `30.00` high.
GI `100.00000001` ve `-0.00000001` → INVALID_INPUT.

## carb-nonnegative
decimals 4, GI 100. Karbonhidrat 0 → `0.0000`; -0 → `0.0000`; -0.0 → `0.0000`; 0.00000001 → 0.00000001 →
`0.0000`. Hepsi low. `-0.00000001` → INVALID_INPUT.

## decimals-range
decimals 0: Örnek 3 satırı 55 × 18.2 = 1001 → 10.01 → `10` medium; 72 × 30 → 21.6 → `22` high;
50 × 9 = 450 → 4.5 tam yarı → `5` low.
decimals 4: 38 × 12.6 → 4.788 → `4.7880` low; 45 × 22.23 = 1000.35 → 10.0035 → `10.0035` medium;
1 × 0.00000001 → 0.0000000001 → `0.0000` low.
decimals 5, -1, `"2"` → INVALID_INPUT; satırsız tabloda decimals 5 → INVALID_INPUT.

## integer-digits-max
decimals 0. GI 100 × N / 100 = N → N (32 basamak) high. GI 100 × N.49999999 → N.49999999 → kalan < yarı → N.
GI 50 × N / 100 = N / 2 = 49999999999999999999999999999999.5 → tam yarı → 5 × 10^31 (`5` ve 31 sıfır, 32
basamak) high.
GI 100 × N.5 → N.5 → yukarı → 10^32 (33 basamak) → INVALID_INPUT. 33 basamaklı karbonhidrat (`1` ve 32 sıfır)
desene uymaz → INVALID_INPUT.

## fraction-digits-max
decimals 4. 12.34567891 × 98.76543219 / 100 = (1234567891 × 9876543219) / 10^18 ≈ 12.19326313 (kesin kesir Fraction ile
denetlendi) → 4 basamak: 12.1932|6313…, kalan 0.0000631… > yarı 0.00005 → `12.1933` medium. 0.00000001 × 0.00000001 / 100 = 10^-18 → `0.0000` low.
Karbonhidrat `10.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [gi, kh], rows [] → columns [gi, kh, gy, sinif], rows []. Satırsızken `class_column` tabloda varsa ya
da `gi_column` tabloda yoksa INVALID_INPUT.

## contract-example-2
Sözleşme Örnek 2, yeniden hesaplandı, decimals 2.
B-21 45 × 22.23 = 1000.35 → 10.0035 → 2 basamak: kalan 0.0035 < 0.005 → `10.00`; kesin > 10 → medium.
B-22 100 × 9.995 → 9.995 → tam yarı → `10.00`; kesin ≤ 10 → low.
B-23 38 × 12.6 = 478.8 → 4.788 → kalan 0.008 > 0.005 → `4.79` low.

## half-up-tie
decimals 1. 25 × 1 → 0.25 → tam yarı → `0.3` low. 50 × 0.5 → 0.25 → `0.3` low. 50 × 30.1 = 1505 → 15.05 →
`15.1` medium. 50 × 39.9 = 1995 → 19.95 → `20.0` ama kesin < 20 → medium. 50 × 19.9 = 995 → 9.95 → `10.0` low.
50 × 9.57 = 478.5 → 4.785 → 1 basamak: 4.7|85, kalan > yarı → `4.8` low.

## half-up-tie-integer
decimals 0. 50 × 1 → 0.5 → `1` low. 50 × 5 → 2.5 → `3` low. 50 × 39 → 19.5 → `20` medium. 50 × 21 → 10.5 →
`11` medium. 50 × 19 → 9.5 → `10` low.

## not-a-tie
decimals 2. 100 × 4.78499999 → 4.78499999 → `4.78`. 100 × 4.78500001 → `4.79`. 1 × 0.49999999 → 0.0049999999 →
`0.00`. 1 × 0.50000001 → 0.0050000001 → `0.01`. 50 × 9.57 → 4.785 tam yarı (karşılaştırma) → `4.79`.
Hepsi low.

## decimal-forms
decimals 1. `072` × `030.50` = 72 × 30.5 = 2196 → 21.96 → `22.0` high. `50.000` × `20.0` → 10 → `10.0` low.
`0100` × `00.5` → 0.5 → `0.5` low. `-0` × `35` → 0 → `0.0` low. `70` × `-0` → 0 → `0.0` low.
Hücreler olduğu gibi kalır.

## name-matching
Sütunlar `Gi`, `karb (g)`, `GY`. gi_column `Gi`, carb_column `karb (g)`, load_column `gy` (tabloda `GY` var ama
harf duyarlı), class_column `GY ` (sonda boşluk, yeni). decimals 2. 64 × 25 = 1600 → 16 → `16.00` medium.
`GY` sütunundaki `x` denetlenmez.

## untouched-and-duplicates
decimals 2. `not` sütununda boş, `abc`, `-5` denetlenmez. B-41 iki kez: 55 × 20 → 11 → `11.00` medium, iki
satırda ayrı ayrı. B-42 32 × 15 = 480 → 4.8 → `4.80` low.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, gi="gi", kh="kh", gy="gy", sinif="sinif": {  # noqa: E731
    "table": tablo, "gi_column": gi, "carb_column": kh, "load_column": gy, "class_column": sinif,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
GK = ["gi", "kh"]
GKS = ["gi", "kh", "gy", "sinif"]
N = "9" * 32
L, M, H = "low", "medium", "high"

ORNEK1 = [["kahvalti", "B-11", "72", "30"], ["kahvalti", "B-12", "50", "20"], ["ogle", "B-13", "40", "50"],
          ["ogle", "B-14", "0", "35"]]
ORNEK2 = [["B-21", "45", "22.23"], ["B-22", "100", "9.995"], ["B-23", "38", "12.6"]]
ORTA = [["B-31", "55", "20"], ["B-32", "61", "25"], ["B-33", "70", "27"], ["B-34", "64", "16.5"]]
KARMA = [["38", "12.6"], ["87", "23.4"], ["66", "17"], ["59", "33.3"]]
SINIR = [["100", "10"], ["25", "40"], ["100", "10.00000001"], ["50", "19.99999999"], ["100", "19.99999999"],
         ["100", "20"], ["40", "50.00000001"]]
GIA = [["0", "30"], ["-0", "30"], ["99.99999999", "30"], ["100", "30"]]
KHA = [["100", "0"], ["100", "-0"], ["100", "-0.0"], ["100", "0.00000001"]]
OND0 = [["55", "18.2"], ["72", "30"], ["50", "9"]]
OND4 = [["38", "12.6"], ["45", "22.23"], ["1", "0.00000001"]]
TAM = [["100", N], ["100", N + ".49999999"], ["50", N]]
KESIR = [["12.34567891", "98.76543219"], ["0.00000001", "0.00000001"]]
YARI1 = [["25", "1"], ["50", "0.5"], ["50", "30.1"], ["50", "39.9"], ["50", "19.9"], ["50", "9.57"]]
YARI0 = [["50", "1"], ["50", "5"], ["50", "39"], ["50", "21"], ["50", "19"]]
YAKIN = [["100", "4.78499999"], ["100", "4.78500001"], ["1", "0.49999999"], ["1", "0.50000001"], ["50", "9.57"]]
BICIM = [["072", "030.50"], ["50.000", "20.0"], ["0100", "00.5"], ["-0", "35"], ["70", "-0"]]
ADLAR = [["64", "25", "x"]]
TEKRAR = [["B-41", "55", "20", ""], ["B-41", "55", "20", "abc"], ["B-42", "32", "15", "-5"]]
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["class-boundaries", "high", "low"],
     "oracle": "contract-example-1",
     "input": B(T(["ogun", "besin", "gi", "karb_g"], ORNEK1), 1, kh="karb_g", sinif="gy_sinif"),
     "expected": SONUC(["ogun", "besin", "gi", "karb_g", "gy", "gy_sinif"],
                       EK(ORNEK1, [("21.6", H), ("10.0", L), ("20.0", H), ("0.0", L)]))},
    {"id": "medium-rows", "case": "typical", "covers": ["medium"], "oracle": "medium-rows",
     "input": B(T(["besin", "GI", "KH"], ORTA), 2, gi="GI", kh="KH", gy="GL", sinif="GL_class"),
     "expected": SONUC(["besin", "GI", "KH", "GL", "GL_class"],
                       EK(ORTA, [("11.00", M), ("15.25", M), ("18.90", M), ("10.56", M)]))},
    {"id": "mixed-classes", "case": "typical", "covers": ["high", "low", "medium"], "oracle": "mixed-classes",
     "input": B(T(GK, KARMA), 3),
     "expected": SONUC(GKS, EK(KARMA, [("4.788", L), ("20.358", H), ("11.220", M), ("19.647", M)]))},
    # sınırlar
    {"id": "class-boundaries", "case": "boundary", "covers": ["class-boundaries", "exact-class-vs-rounded"],
     "oracle": "class-boundaries", "input": B(T(GK, SINIR), 4),
     "expected": SONUC(GKS, EK(SINIR, [("10.0000", L), ("10.0000", L), ("10.0000", M), ("10.0000", L),
                                       ("20.0000", M), ("20.0000", H), ("20.0000", H)]))},
    {"id": "gi-range", "case": "boundary", "covers": ["gi-range", "negative-zero"], "oracle": "gi-range",
     "input": B(T(GK, GIA), 2),
     "expected": SONUC(GKS, EK(GIA, [("0.00", L), ("0.00", L), ("30.00", H), ("30.00", H)]))},
    {"id": "gi-above-max", "case": "invalid", "covers": ["gi-range"], "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"], ["100.00000001", "30"]]), 2)},
    {"id": "gi-negative", "case": "invalid", "covers": ["gi-range"], "oracle": "sozlesme",
     "input": B(T(GK, [["-0.00000001", "30"]]), 2)},
    {"id": "carb-nonnegative", "case": "boundary", "covers": ["carb-nonnegative", "negative-zero"],
     "oracle": "carb-nonnegative", "input": B(T(GK, KHA), 4),
     "expected": SONUC(GKS, EK(KHA, [("0.0000", L)] * 4))},
    {"id": "carb-negative", "case": "invalid", "covers": ["carb-nonnegative"], "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"], ["50", "-0.00000001"]]), 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(GK, OND0), 0),
     "expected": SONUC(GKS, EK(OND0, [("10", M), ("22", H), ("5", L)]))},
    {"id": "decimals-four", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(GK, OND4), 4),
     "expected": SONUC(GKS, EK(OND4, [("4.7880", L), ("10.0035", M), ("0.0000", L)]))},
    {"id": "decimals-five", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"]]), 5)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"]]), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"]]), "2")},
    {"id": "no-rows-decimals-five", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(GK, []), 5)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["high", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(GK, TAM), 0),
     "expected": SONUC(GKS, EK(TAM, [(N, H), (N, H), ("5" + "0" * 31, H)]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(GK, [["100", N + ".5"]]), 0)},
    {"id": "carb-33-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(GK, [["1", "1" + "0" * 32]]), 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "medium"],
     "oracle": "fraction-digits-max", "input": B(T(GK, KESIR), 4),
     "expected": SONUC(GKS, EK(KESIR, [("12.1933", M), ("0.0000", L)]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(GK, [["50", "10.123456789"]]), 4)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(GK, []), 2), "expected": SONUC(GKS, [])},
    {"id": "no-rows-class-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["gi", "kh", "sinif"], []), 2)},
    {"id": "no-rows-unknown-gi", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["GI", "kh"], []), 2)},
    # uçlar
    {"id": "contract-example-2", "case": "edge", "covers": ["exact-class-vs-rounded", "half-up-tie"],
     "oracle": "contract-example-2",
     "input": B(T(["besin", "GI", "KH"], ORNEK2), 2, gi="GI", kh="KH", gy="GL", sinif="GL_class"),
     "expected": SONUC(["besin", "GI", "KH", "GL", "GL_class"],
                       EK(ORNEK2, [("10.00", M), ("10.00", L), ("4.79", L)]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["exact-class-vs-rounded", "half-up-tie"],
     "oracle": "half-up-tie", "input": B(T(GK, YARI1), 1),
     "expected": SONUC(GKS, EK(YARI1, [("0.3", L), ("0.3", L), ("15.1", M), ("20.0", M), ("10.0", L),
                                       ("4.8", L)]))},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["exact-class-vs-rounded", "half-up-tie"],
     "oracle": "half-up-tie-integer", "input": B(T(GK, YARI0), 0),
     "expected": SONUC(GKS, EK(YARI0, [("1", L), ("3", L), ("20", M), ("11", M), ("10", L)]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(GK, YAKIN), 2),
     "expected": SONUC(GKS, EK(YAKIN, [("4.78", L), ("4.79", L), ("0.00", L), ("0.01", L), ("4.79", L)]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "negative-zero"], "oracle": "decimal-forms",
     "input": B(T(GK, BICIM), 1),
     "expected": SONUC(GKS, EK(BICIM, [("22.0", H), ("10.0", L), ("0.5", L), ("0.0", L), ("0.0", L)]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(["Gi", "karb (g)", "GY"], ADLAR), 2, gi="Gi", kh="karb (g)", gy="gy", sinif="GY "),
     "expected": SONUC(["Gi", "karb (g)", "GY", "gy", "GY "], EK(ADLAR, [("16.00", M)]))},
    {"id": "untouched-and-duplicates", "case": "edge", "covers": ["duplicate-rows", "untouched-columns"],
     "oracle": "untouched-and-duplicates", "input": B(T(["besin", "gi", "kh", "not"], TEKRAR), 2),
     "expected": SONUC(["besin", "gi", "kh", "not", "gy", "sinif"],
                       EK(TEKRAR, [("11.00", M), ("11.00", M), ("4.80", L)]))},
    # önkoşullar ve şema
    {"id": "gi-case-mismatch", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["GI", "kh"], [["50", "20"]]), 2)},
    {"id": "gi-trailing-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"]]), 2, gi="gi ")},
    {"id": "gi-equals-carb", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"]]), 2, kh="gi")},
    {"id": "load-equals-class", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"]]), 2, sinif="gy")},
    {"id": "class-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["gi", "kh", "sinif"], [["50", "20", "a"]]), 2)},
    {"id": "whitespace-only-name", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"]]), 2, gy="  ")},
    {"id": "empty-gi-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"], ["", "20"]]), 2)},
    {"id": "gi-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GK, [["+50", "20"]]), 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GK, [["50", "20"], ["50"]]), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(GK, [["50", "20"]]), 2), "meal_total": "gy_toplam"}},
]
