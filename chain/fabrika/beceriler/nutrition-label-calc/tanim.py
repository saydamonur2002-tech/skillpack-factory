from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "nutrition-label-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each product's nutrient values per 100 g from recipe rows (ingredient amount in grams and the "
            "ingredient's values per 100 g) as an amount-weighted mean. Use it for nutrition label worksheets.")
GOVDE = (
    "Reçete satırlarından (ürün, bileşen miktarı gram, bileşenin 100 g'daki besin değerleri) her ürünün 100 g'daki "
    "besin değerlerini hesaplar. Bir satır = bir üründe bir bileşen.\n\n"
    "Girdi: `table`, `product_column`, `amount_column` ve `nutrient_columns` (en az 1 ad, tekrar yok; ürün ve miktar "
    "sütunlarıyla çakışmaz). Başka alan yoktur.\n\n"
    "- Miktar ve besin değerleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır) "
    "ve ≥ 0.\n"
    "- Ürün başına: toplam = Σ miktar; her besin için değer = Σ(miktar × besin) / toplam (100 g ürün başına). "
    "Toplamı 0 olan ürün bütün girdiyi geçersiz yapar.\n"
    "- Çıkış sütunları: `product_column`, `amount_column` (ürünün toplam miktarı), ardından `nutrient_columns` "
    "verilen sırayla. Diğer sütunlar düşer. Ürünler ilk görüldükleri sırayla; ürün eşitliği birebir dizgi "
    "eşitliğidir.\n"
    "- Toplam miktar kesin yazılır; kesir basamağı o ürünün miktar hücrelerindeki en uzun kesir basamağıdır. Besin "
    "değerleri kesin hesaplanır, 2 kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman "
    "2 kesir basamağıyla yazılır. Mevzuattaki etiket yuvarlama kuralları bu becerinin işi değildir.\n"
    "- Satırsız tablo: satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; yazılacak sütunlar birbirinden "
    "farklıdır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "product_column", "amount_column", "nutrient_columns"],
    "description": "Reçete tablosu, ürün ve miktar sütunlarının adları ve besin sütunlarının adları.",
    "properties": {
        "table": TABLO,
        "product_column": SUTUN_ADI,
        "amount_column": SUTUN_ADI,
        "nutrient_columns": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-product", "single-ingredient"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "no-rows", "zero-total", "zero-values"]
UCLAR = ["column-order", "half-up-rounding", "leading-zeros", "negative-zero", "product-exact-equality",
         "repeating-fraction", "total-fraction-digits"]
KAPSAM = {
    "multi-product": "Araya karışmış iki ürünün reçetesi; ürünler ilk görülme sırasıyla, bileşen ve tedarikçi "
                     "sütunları düşer.",
    "single-ingredient": "Tek bileşenli ürünün değerleri bileşenin değerleridir, 2 kesir basamağına yuvarlanır.",
    "no-rows": "Satırsız tablo: ürün, miktar ve besin sütunları, `rows` boş.",
    "zero-total": "Toplam miktarı 0 olan ürün (`0` ve `-0`) INVALID_INPUT; hemen içi toplam 0.00000001 geçerli.",
    "zero-values": "Miktarı 0 olan satır ve besini 0 olan satır geçerli; hemen dışı -0.00000001 ve -0.01 "
                   "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı miktar ve besin kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı miktar geçerli; 33 basamak INVALID_INPUT.",
    "half-up-rounding": "Tam yarıdaki değer yukarı yuvarlanır (0.005 → 0.01, 0.025 → 0.03, 2.675 → 2.68, "
                        "1.005 → 1.01).",
    "repeating-fraction": "Devirli ortalamalar (1/3, 2/3, 300/7, 4/7) kesin hesaplanıp yuvarlanır.",
    "total-fraction-digits": "Toplam miktar, ürünün en uzun kesir basamağıyla yazılır (`150.5`, `15.10`, `1.00`, "
                             "`3.0`).",
    "leading-zeros": "Baştaki sıfırlar değeri değiştirmez (`0100` = 100, `050.50` = 50.5); toplam sıfırsız yazılır.",
    "negative-zero": "`-0` ve `-0.0` sıfırdır; `-0.0` miktarı kesir basamağına sayılır, sonuçta eksi işareti yok.",
    "product-exact-equality": "`Kek`, `kek` ve `Kek ` ayrı ürünlerdir; aynı ürünün sonraki satırları ilk "
                              "görüldüğü yerde toplanır.",
    "column-order": "Besin sütunları tablodaki sırayla değil verilen sırayla yazılır; listede olmayan besin "
                    "sütunu düşer.",
}
ORNEK_GECERLI = "multi-product"
ORNEK_GECERSIZ = "zero-total"
OGRETI = ("Her ürünün 100 g'daki besin değeri, bileşen değerlerinin miktarla ağırlıklı ortalamasıdır: "
          "Σ(miktar × besin) / Σ miktar. Hesap kesindir; yalnız sonuçta 2 kesir basamağına tam yarıda yukarı "
          "yuvarlanır. Toplam miktar yuvarlanmaz. Toplamı sıfır olan ürün ya da tek bozuk hücre bütün girdiyi reddeder.")
KAYNAK = ("Ağırlıklı ortalama tanımı: reçete bileşenlerinin 100 g başına değerlerinden ürünün 100 g başına değeri "
          "(Σ miktar × değer / Σ miktar). Bileşen değerleri yaklaşık genel besin tablosu değerleridir, yalnız örnek "
          "verisidir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve yalnız aritmetik denetimi için ayrı "
          "bir kesin kesir hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Değer = Σ(miktar × besin) / Σ miktar, kesin; 2 kesir basamağı, tam yarıda yukarı (değerler ≥ 0).
Toplam miktar kesin, ürünün miktar hücrelerindeki en uzun kesir basamağıyla yazılır.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Adı geçmeyen sütunlar (bileşen, tedarikçi, listede olmayan besin) düşer ve denetlenmez; onlardaki ondalık
  olmayan metin girdiyi bozmaz.
- Toplam miktar baştaki sıfırsız yazılır (`0100` + `050.50` → `150.50`); kesir basamağı sayısı hücrede yazılan
  basamak sayısıdır (`-0.0` 1 basamak sayılır).
- `product_column` = `amount_column` ise çıkışta aynı ad iki kez yazılacağından ("yazılacak sütunlar birbirinden
  farklıdır") girdi geçersizdir.
- Besin değeri ondalık metin olarak ≥ 0 olmalıdır; boş hücre ondalık değildir → INVALID_INPUT.
- Satırsız tabloda da adı geçen sütunlar tabloda bulunmalıdır; besin sütunu ürün ya da miktar sütunuyla
  çakışırsa satır olmasa da INVALID_INPUT.
- Ürün hücresi için kural yoktur; boş ürün adı sınanmadı.

## multi-product
Sütunlar urun, bilesen, miktar_g, enerji_kcal, yag_g, karbonhidrat_g, protein_g, tuz_g, tedarikci; besinler bu
sırayla. Satırlar Kek ve Kurabiye araya karışık; çıkış Kek, Kurabiye (ilk görülme).
Kek: un 500 (364; 1.0; 76.3; 10.3; 0.00), şeker 200 (387; 0; 100; 0; 0), tereyağı 150 (717; 81.1; 0.1; 0.9;
0.02), yumurta 150 (143; 9.5; 0.7; 12.6; 0.36). Toplam 1000.
enerji (182000 + 77400 + 107550 + 21450) / 1000 = 388.4 → 388.40.
yağ (500 + 0 + 12165 + 1425) / 1000 = 14.09.
karbonhidrat (38150 + 20000 + 15 + 105) / 1000 = 58.27.
protein (5150 + 0 + 135 + 1890) / 1000 = 7.175 → tam yarı → 7.18.
tuz (0 + 0 + 3 + 54) / 1000 = 0.057 → 0.06.
Kurabiye: un 300, tereyağı 200, şeker 100. Toplam 600.
enerji (109200 + 143400 + 38700) / 600 = 485.5 → 485.50.
yağ (300 + 16220 + 0) / 600 = 27.5333… → 27.53.
karbonhidrat (22890 + 20 + 10000) / 600 = 54.85.
protein (3090 + 180 + 0) / 600 = 5.45.
tuz (0 + 4 + 0) / 600 = 0.00666… → 0.01.

## single-ingredient
Şeker 250 g, enerji 387, yağ 0 → 387.00, 0.00 (miktar × değer / miktar = değer).
Yağ 12.5 g, enerji 884.123 → 884.12; yağ 99.995 → tam yarı → 100.00. Toplam `12.5`.

## column-order
Tablo sütunları lif, yag, urun, enerji, miktar; nutrient_columns [yag, enerji]. Çıkış urun, miktar, yag, enerji.
P: 100 g, yağ 2, enerji 50 → 2.00, 50.00. `lif` listede değil: düşer, `yok` hücresi denetlenmez.

## no-rows
Sütunlar urun, bilesen, miktar, enerji, yag; satır yok → sütunlar urun, miktar, enerji, yag; rows [].

## zero-total
A: miktarlar `0` ve `-0` → toplam 0 → INVALID_INPUT (geçerli ikinci ürün kurtarmaz).
Hemen içi (min-total): A tek satır 0.00000001 g, enerji 123.456, yağ 0 → toplam `0.00000001`; enerji 123.456 →
123.46; yağ 0.00. B: 0.00000001 g (enerji 10, yağ 0) ve 0 g (enerji 999, yağ 0) → toplam `0.00000001`; enerji
(0.0000001 + 0) / 0.00000001 = 10 → 10.00; yağ 0.00.

## zero-values
C: (0 g; enerji 500; yağ 50), (200; 0; 0), (200; 100; 0.03). Toplam 400.
enerji (0 + 0 + 20000) / 400 = 50 → 50.00. yağ (0 + 0 + 6) / 400 = 0.015 → tam yarı → 0.02.
Hemen dışı: miktar -0.00000001 → INVALID_INPUT; enerji -0.01 → INVALID_INPUT.

## fraction-digits-max
X: 0.12345678 g, enerji 2.00499999, yağ 0 → 2.00499999 → 2.00 (yarının altında); toplam `0.12345678`.
Y: 1.00000001 g, enerji 2.00500000, yağ 0 → 2.005 → 2.01; toplam `1.00000001`.
Z: 0.12345678 g (enerji 1, yağ 0) ve 0.87654322 g (enerji 3, yağ 0.01). Toplam 1.00000000 → `1.00000000`
(8 kesir basamağı korunur). enerji 0.12345678 + 2.62962966 = 2.75308644 → 2.75. yağ 0.0087654322 → 0.01.
Hemen dışı: miktar 0.123456789 (9 kesir) → INVALID_INPUT.

## integer-digits-max
P: miktar 32 dokuz (10^32 − 1), enerji 1.5, yağ 0.004 → toplam aynı 32 dokuz; enerji 1.50; yağ 0.004 → 0.00.
Hemen dışı: miktar 1 ve 32 sıfır (33 basamak) → INVALID_INPUT.

## half-up-rounding
A: (1 g; enerji 0.01; yağ 0.05), (1; 0; 0). Toplam 2. enerji 0.005 → 0.01; yağ 0.025 → 0.03 (yarıda çifte
yuvarlama 0.02 verirdi).
B: (1; 2.67; 1.005), (1; 2.68; 1.005). Toplam 2. enerji 2.675 → 2.68 (ikili kayan noktada 2.67499… → 2.67 olurdu);
yağ 1.005 → 1.01 (kayan noktada 1.00).

## repeating-fraction
R1: (1 g; enerji 1; yağ 0), (2; 0; 1). Toplam 3. enerji 1/3 → 0.33; yağ 2/3 → 0.67.
R2: (3; 100; 0), (4; 0; 1). Toplam 7. enerji 300/7 = 42.857… → 42.86; yağ 4/7 = 0.571… → 0.57.

## total-fraction-digits
Her satırda enerji 100, yağ 10 → bütün ürünlerde 100.00 ve 10.00.
P1: 100 + 50.5 = 150.5 → `150.5`. P2: 10.10 + 5 = 15.1, en uzun 2 basamak → `15.10`.
P3: 0.25 + 0.75 = 1 → `1.00`. P4: 1.5 + 1.5 = 3 → `3.0`.

## leading-zeros
L: (0100 g; enerji 0010; yağ 0.0), (050.50; 20.0; 02). Toplam 150.5, en uzun 2 basamak → `150.50`.
enerji (1000 + 1010) / 150.5 = 13.3554… → 13.36. yağ (0 + 101) / 150.5 = 0.6710… → 0.67.

## negative-zero
N: (-0.0 g; enerji -0; yağ 0), (100; 50; -0.00). Toplam 100, en uzun 1 basamak (`-0.0`) → `100.0`.
enerji (0 + 5000) / 100 = 50.00. yağ 0 → 0.00 (eksi işaretsiz).

## product-exact-equality
Satırlar: Kek (100; 100; 10), kek (50; 200; 0), `Kek ` (10; 300; 1), Kek (300; 0; 2).
Kek: toplam 400; enerji 10000 / 400 = 25.00; yağ (1000 + 600) / 400 = 4.00.
kek: 50; 200.00; 0.00. `Kek ` (sonda boşluk): 10; 300.00; 1.00. Sıra: Kek, kek, `Kek `.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S5 = ["urun", "bilesen", "miktar", "enerji", "yag"]
SO = ["urun", "miktar", "enerji", "yag"]


def BES(satirlar, sutunlar=S5, urun="urun", miktar="miktar", besinler=("enerji", "yag")):
    return {"table": T(sutunlar, satirlar), "product_column": urun, "amount_column": miktar,
            "nutrient_columns": list(besinler)}


def SONUC(satirlar, sutunlar=SO):
    return {"table": T(sutunlar, satirlar)}


SB = ["urun", "bilesen", "miktar_g", "enerji_kcal", "yag_g", "karbonhidrat_g", "protein_g", "tuz_g", "tedarikci"]
BESIN5 = ["enerji_kcal", "yag_g", "karbonhidrat_g", "protein_g", "tuz_g"]
DOKUZ32 = "9" * 32
VEKTORLER = [
    {"id": "multi-product", "case": "typical", "covers": ["multi-product"], "oracle": "multi-product",
     "input": BES([["Kek", "un", "500", "364", "1.0", "76.3", "10.3", "0.00", "Değirmen A"],
                   ["Kurabiye", "un", "300", "364", "1.0", "76.3", "10.3", "0.00", "Değirmen A"],
                   ["Kek", "şeker", "200", "387", "0", "100", "0", "0", "-"],
                   ["Kek", "tereyağı", "150", "717", "81.1", "0.1", "0.9", "0.02", "Süthane"],
                   ["Kurabiye", "tereyağı", "200", "717", "81.1", "0.1", "0.9", "0.02", "Süthane"],
                   ["Kurabiye", "şeker", "100", "387", "0", "100", "0", "0", ""],
                   ["Kek", "yumurta", "150", "143", "9.5", "0.7", "12.6", "0.36", "Çiftlik B"]],
                  SB, miktar="miktar_g", besinler=BESIN5),
     "expected": SONUC([["Kek", "1000", "388.40", "14.09", "58.27", "7.18", "0.06"],
                        ["Kurabiye", "600", "485.50", "27.53", "54.85", "5.45", "0.01"]],
                       ["urun", "miktar_g"] + BESIN5)},
    {"id": "single-ingredient", "case": "typical", "covers": ["single-ingredient"], "oracle": "single-ingredient",
     "input": BES([["Şeker", "şeker", "250", "387", "0"], ["Yağ", "ayçiçek yağı", "12.5", "884.123", "99.995"]]),
     "expected": SONUC([["Şeker", "250", "387.00", "0.00"], ["Yağ", "12.5", "884.12", "100.00"]])},
    {"id": "column-order", "case": "edge", "covers": ["column-order"], "oracle": "column-order",
     "input": BES([["yok", "2", "P", "50", "100"]], ["lif", "yag", "urun", "enerji", "miktar"],
                  besinler=("yag", "enerji")),
     "expected": SONUC([["P", "100", "2.00", "50.00"]], ["urun", "miktar", "yag", "enerji"])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": BES([]), "expected": SONUC([])},
    {"id": "zero-total", "case": "invalid", "covers": ["zero-total"], "oracle": "sozlesme",
     "input": BES([["A", "su", "0", "0", "0"], ["B", "un", "100", "364", "1"], ["A", "tuz", "-0", "0", "0"]])},
    {"id": "min-total", "case": "boundary", "covers": ["zero-total"], "oracle": "zero-total",
     "input": BES([["A", "x", "0.00000001", "123.456", "0"], ["B", "y", "0.00000001", "10", "0"],
                   ["B", "z", "0", "999", "0"]]),
     "expected": SONUC([["A", "0.00000001", "123.46", "0.00"], ["B", "0.00000001", "10.00", "0.00"]])},
    {"id": "zero-values", "case": "boundary", "covers": ["zero-values"], "oracle": "zero-values",
     "input": BES([["C", "x", "0", "500", "50"], ["C", "y", "200", "0", "0"], ["C", "z", "200", "100", "0.03"]]),
     "expected": SONUC([["C", "400", "50.00", "0.02"]])},
    {"id": "negative-amount", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": BES([["C", "x", "100", "500", "50"], ["C", "y", "-0.00000001", "0", "0"]])},
    {"id": "negative-nutrient", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": BES([["C", "x", "100", "-0.01", "50"]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": BES([["X", "a", "0.12345678", "2.00499999", "0"], ["Y", "b", "1.00000001", "2.00500000", "0"],
                   ["Z", "c", "0.12345678", "1", "0"], ["Z", "d", "0.87654322", "3", "0.01"]]),
     "expected": SONUC([["X", "0.12345678", "2.00", "0.00"], ["Y", "1.00000001", "2.01", "0.00"],
                        ["Z", "1.00000000", "2.75", "0.01"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": BES([["X", "a", "0.123456789", "1", "0"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BES([["P", "a", DOKUZ32, "1.5", "0.004"]]),
     "expected": SONUC([["P", DOKUZ32, "1.50", "0.00"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BES([["P", "a", "1" + "0" * 32, "1.5", "0"]])},
    # uçlar
    {"id": "half-up-rounding", "case": "edge", "covers": ["half-up-rounding"], "oracle": "half-up-rounding",
     "input": BES([["A", "a1", "1", "0.01", "0.05"], ["A", "a2", "1", "0", "0"],
                   ["B", "b1", "1", "2.67", "1.005"], ["B", "b2", "1", "2.68", "1.005"]]),
     "expected": SONUC([["A", "2", "0.01", "0.03"], ["B", "2", "2.68", "1.01"]])},
    {"id": "repeating-fraction", "case": "edge", "covers": ["repeating-fraction"], "oracle": "repeating-fraction",
     "input": BES([["R1", "a", "1", "1", "0"], ["R1", "b", "2", "0", "1"],
                   ["R2", "c", "3", "100", "0"], ["R2", "d", "4", "0", "1"]]),
     "expected": SONUC([["R1", "3", "0.33", "0.67"], ["R2", "7", "42.86", "0.57"]])},
    {"id": "total-fraction-digits", "case": "edge", "covers": ["total-fraction-digits"],
     "oracle": "total-fraction-digits",
     "input": BES([["P1", "a", "100", "100", "10"], ["P1", "b", "50.5", "100", "10"],
                   ["P2", "a", "10.10", "100", "10"], ["P2", "b", "5", "100", "10"],
                   ["P3", "a", "0.25", "100", "10"], ["P3", "b", "0.75", "100", "10"],
                   ["P4", "a", "1.5", "100", "10"], ["P4", "b", "1.5", "100", "10"]]),
     "expected": SONUC([["P1", "150.5", "100.00", "10.00"], ["P2", "15.10", "100.00", "10.00"],
                        ["P3", "1.00", "100.00", "10.00"], ["P4", "3.0", "100.00", "10.00"]])},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": BES([["L", "a", "0100", "0010", "0.0"], ["L", "b", "050.50", "20.0", "02"]]),
     "expected": SONUC([["L", "150.50", "13.36", "0.67"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": BES([["N", "a", "-0.0", "-0", "0"], ["N", "b", "100", "50", "-0.00"]]),
     "expected": SONUC([["N", "100.0", "50.00", "0.00"]])},
    {"id": "product-exact-equality", "case": "edge", "covers": ["product-exact-equality"],
     "oracle": "product-exact-equality",
     "input": BES([["Kek", "a", "100", "100", "10"], ["kek", "b", "50", "200", "0"], ["Kek ", "c", "10", "300", "1"],
                   ["Kek", "d", "300", "0", "2"]]),
     "expected": SONUC([["Kek", "400", "25.00", "4.00"], ["kek", "50", "200.00", "0.00"],
                        ["Kek ", "10", "300.00", "1.00"]])},
    # hücre kuralları
    {"id": "nutrient-comma-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "1,5", "0"]])},
    {"id": "nutrient-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "", "0"]])},
    {"id": "amount-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "1e2", "10", "0"]])},
    {"id": "amount-with-unit", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100 g", "10", "0"]])},
    {"id": "bad-cell-other-product", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "10", "0"], ["B", "b", "100", "10", "abc"]])},
    # şema ve önkoşullar
    {"id": "nutrients-empty", "case": "invalid", "oracle": "sozlesme", "input": BES([], besinler=())},
    {"id": "nutrients-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "10", "0"]], besinler=("enerji", "enerji"))},
    {"id": "nutrient-is-product", "case": "invalid", "oracle": "sozlesme",
     "input": BES([], besinler=("enerji", "urun"))},
    {"id": "nutrient-is-amount", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "10", "0"]], besinler=("miktar",))},
    {"id": "product-is-amount", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["10", "a", "10", "10", "0"]], urun="miktar")},
    {"id": "unknown-nutrient-no-rows", "case": "invalid", "oracle": "sozlesme",
     "input": BES([], besinler=("enerji", "protein"))},
    {"id": "unknown-product-column", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "10", "0"]], urun="mamul")},
    {"id": "unknown-amount-column", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "10", "0"]], miktar="gram")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": BES([["A", "a", "100", "10", "0"], ["A", "b", "100", "10"]])},
    {"id": "missing-nutrients", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in BES([]).items() if k != "nutrient_columns"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**BES([]), "per_grams": "100"}},
]
