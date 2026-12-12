from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cutting-stock-1d"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Place a 1D cut list of named pieces onto bars of one stock length with saw kerf by First-Fit "
            "Decreasing, exactly, and return each bar's cuts and waste as a shared table. Not an optimizer.")
GOVDE = (
    "Parça adı, boyu ve adedi verilen kesim listesini tek bir stok boyundan ve testere payından (kerf) First-Fit "
    "Decreasing (FFD) kuralıyla çubuklara yerleştirir; her çubuğun kesimlerini ve firesini yeni bir ortak tablo "
    "olarak verir. **Sonuç optimum değildir**: en az çubuk ya da en az fire aranmaz, yalnız FFD adımları "
    "uygulanır.\n\n"
    "Girdi: `table`, `name_column`, `length_column`, `quantity_column` (üç ad farklı), `stock_length` ve `kerf` "
    "(ondalık metin); başka alan yoktur. Birim girdideki birimdir; dönüşüm yoktur.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). `stock_length` "
    "> 0; `kerf` ≥ 0 (`-0` = 0 geçerli; `kerf` ≥ stok geçerli). İkisi JSON metnidir, satır olmasa da denetlenir.\n"
    "- Parça adı boş ya da yalnız boşluk olamaz, birebir ve harf duyarlı; aynı ad iki satırda geçersiz. Boy > 0 ve "
    "≤ `stock_length` (adedi 0 satırda da). Adet tam sayı değerli, ≥ 0; adedi 0 satır çıkışa girmez. Toplam adet "
    "≤ 1000.\n"
    "- FFD: her satır adedi kadar parçaya açılır; parçalar boyun sayısal değerine göre azalan, eşitlikte tablo "
    "sırasıyla (kararlı) dizilir. Her parça, sığdığı numarası en küçük açık çubuğa konur; sığmazsa yeni çubuk "
    "açılır. Kerf yalnız aynı çubukta ardışık iki parça arasında düşülür: k parçalı çubuğun kullanılan boyu "
    "Σ boy + (k − 1) × kerf; yeni parça kullanılan + kerf + boy ≤ stok ise sığar (eşitlik sığar). Fire = stok − "
    "Σ boy − (k − 1) × kerf. Kesin aritmetik, yuvarlama yok.\n"
    "- Çıkış sütunları `bar`, `seq`, `type`, `piece`, `length`: her çubuk için yerleşme sırasıyla `cut` satırları, "
    "sonra `seq` = k + 1 olan tek `waste` satırı (`piece` boş, fire 0 olsa da yazılır). `bar` ve `seq` düz tam "
    "sayı; `length` üssüz en kısa ondalık (`1200.0` → `1200`, `0700` → `700`; `-0` yazılmaz). Girdi sütunları "
    "taşınmaz; çıkış adlarıyla çakışmaları sorun değildir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Adı geçen sütunlarda kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; adı geçmeyen sütunlar denetlenmez. Satırsız tablo ya "
    "da bütün adetler 0: satırsız beş sütunlu sonuç. Birden çok stok boyu, artık çubuklar, uç kırpma ve gönye payı "
    "kapsam dışıdır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "name_column", "length_column", "quantity_column", "stock_length", "kerf"],
    "description": "Kesim listesi tablosu; ad, boy ve adet sütun adları; stok boyu ve testere payı (aynı birimde).",
    "properties": {
        "table": TABLO, "name_column": SUTUN_ADI, "length_column": SUTUN_ADI, "quantity_column": SUTUN_ADI,
        "stock_length": {"type": "string", "pattern": ONDALIK}, "kerf": {"type": "string", "pattern": ONDALIK},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["decimal-lengths", "positive-kerf", "zero-kerf"]
SINIRLAR = ["exact-fit", "fraction-digits-max", "kerf-range", "no-rows", "piece-length-range", "quantity-range",
            "stock-length-range", "total-quantity-max"]
UCLAR = ["exact-names", "first-fit-not-best-fit", "first-fit-return", "length-format", "not-optimal",
         "output-name-collision", "stable-equal-lengths", "zero-waste"]
KAPSAM = {
    "positive-kerf": "Sözleşme Örnek 1: stok 6000, kerf 5; üç çubuk.",
    "zero-kerf": "Sözleşme Örnek 2: stok 10, kerf 0; eşit boylarda tablo sırası.",
    "decimal-lengths": "Kesirli boylar ve kerf (812.5, 600.25, kerf 3.2): fire 424.3, 208.35, 1839.75.",
    "exact-fit": "Kullanılan + kerf + boy = stok sığar (Örnek 3); 0.00000001 fazlası sığmaz, yeni çubuk açılır.",
    "piece-length-range": "Boy = stok ve 0.00000001 geçerli; stok + 0.00000001, adedi 0 satırda stoktan uzun boy ve "
                          "`-0` boy INVALID_INPUT.",
    "quantity-range": "Adet `0`, `-0`, `2.0`, `01` geçerli; `1.5` ve `-1` INVALID_INPUT.",
    "total-quantity-max": "Toplam adet 1000 geçerli; 1001 INVALID_INPUT.",
    "kerf-range": "Kerf `-0` (= 0) ve stoka eşit kerf geçerli; `-0.00000001` INVALID_INPUT.",
    "stock-length-range": "Stok `0.00000001` geçerli; `0`, `-0` ve JSON sayısı 6000 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı boy ve fire kesin; 9 kesir basamaklı boy INVALID_INPUT.",
    "no-rows": "Satırsız tablo ve bütün adetleri 0 tablo: satırsız beş sütunlu sonuç; kerf ve sütunlar yine "
               "denetlenir.",
    "first-fit-return": "Yeni çubuk açıldıktan sonra sığan parça numarası en küçük çubuğa geri döner (Örnek 1'de D).",
    "first-fit-not-best-fit": "İki çubuğa sığan parça daha dolu çubuğa değil, numarası küçük olana konur.",
    "stable-equal-lengths": "`300`, `0300.0`, `300.00` eşit; tablo sırası korunur, aynı satırın kopyaları ardışık.",
    "length-format": "`0700` → `700`, `250.250` → `250.25`, `4.0` → `4`; fire `48.75`.",
    "not-optimal": "FFD 3 çubuk kullanır, 2 çubuk yeterdir (Örnek 2); beceri iyileştirme yapmaz.",
    "zero-waste": "Tam dolu çubukta fire satırı `0` ile yazılır.",
    "exact-names": "`A`, `a`, `\" A\"` üç ayrı parça; ad çıkışa birebir yazılır.",
    "output-name-collision": "Girdi sütunları `bar`, `seq`, `type`, `piece` adlı olabilir; adı geçmeyen `piece` "
                             "sütununun boş hücresi denetlenmez ve çıkışa taşınmaz.",
}
ORNEK_GECERLI = "positive-kerf"
ORNEK_GECERSIZ = "piece-longer-than-stock"
OGRETI = ("First-Fit Decreasing: parçalar büyükten küçüğe dizilir ve her biri sığdığı ilk (numarası en küçük) açık "
          "çubuğa konur; hiçbirine sığmazsa yeni çubuk açılır, yerleşen parça taşınmaz. Testere payı yalnız aynı "
          "çubuktaki ardışık iki parça arasında düşülür; son kesimin kaybı fireye dahildir. Her çubukta Σ boy + "
          "(k − 1) × kerf + fire = stok boyu. Yöntem sezgiseldir; optimum yerleşimi garanti etmez.")
KAYNAK = ("Tek boyutlu kesim stoku problemi tanımı: Gilmore ve Gomory (1961); First-Fit Decreasing tanımı: NIST "
          "Dictionary of Algorithms and Data Structures, \"first fit decreasing\" ve \"bin packing problem\" maddeleri "
          "(ABD hükümeti eseri, kamu malı). Beklenen yerleşimler beceri koşusundan önce elle, parça parça yürünerek "
          "bulundu; yalnız aritmetik denetimi için her çubukta Σ boy + (k − 1) × kerf + fire = stok özdeşliği ayrı "
          "bir `decimal` hesabıyla doğrulandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: parçalar boy azalan (eşitlikte tablo sırası) dizildi; her parça için çubuklar 1'den sırayla
denendi, ilk sığana kondu (k ≥ 1 parçalı çubukta kullanılan + kerf + boy ≤ stok). Fire = stok − Σ boy −
(k − 1) × kerf. Sonuç `{"table": {...}}`, sütunlar bar, seq, type, piece, length; her çubukta cut satırları
sonra seq = k + 1 waste satırı. Her çubukta Σ boy + (k − 1) × kerf + fire = stok özdeşliği ayrıca bağımsız bir
`decimal` hesabıyla denetlendi.

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- Ad hücresinde yalnız boşluk sayılmayan görünmez karakterler (ör. U+200B, `str.isspace()` yanlış) kurala göre
  geçerlidir, ama ayrıca anılmadığından sınanmadı.
- Çıktı boyutu için ayrı bir sınır yok; 1000 parçalık en büyük sonuç künyenin 524288 baytlık çıktı sınırının
  altında kalır.
- Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor; `"2.0"` dışında JSON sayısı adet
  (`2`) şemayla değil hücre tipleriyle (metin) zaten dışlanıyor.
- Fire satırının `piece` hücresi her zaman `""`; parça adı `""` olamadığından karışma yok.

## positive-kerf
Sözleşme Örnek 1. Dizi A2500, A2500, B1800 ×3, C1200 ×2, D700. Çubuk 1: A, A (5005), D (5005 + 705 = 5710);
çubuk 2: B, B, B (5410); çubuk 3: C, C (2405). Fire 290, 590, 3595.

## zero-kerf
Sözleşme Örnek 2. Dizi L5, X4, Y4.0, M3, K2, K2. Çubuk 1: L, X (9); çubuk 2: Y, M, K (9); çubuk 3: K. Fire 1, 1,
8. `4.0` → `4`. 2 çubuklu yerleşim ({5, 3, 2}, {4, 4, 2}) vardır; FFD 3 çubuk verir.

## decimal-lengths
Stok 2440, kerf 3.2. Dizi Bölme1200, Raf812.5 ×3, Kapak600.25 ×2.
Bölme → çubuk 1 (1200). Raf: 1200 + 3.2 + 812.5 = 2015.7 → çubuk 1. Raf: 2015.7 + 815.7 = 2831.4 > 2440 → çubuk 2
(812.5). Raf: çubuk 1 sığmaz; 812.5 + 815.7 = 1628.2 → çubuk 2. Kapak: çubuk 1'de 2015.7 + 603.45 = 2619.15
sığmaz; çubuk 2'de 1628.2 + 603.45 = 2231.65 → çubuk 2. Kapak: 2619.15 ve 2835.1 sığmaz → çubuk 3 (600.25).
Fire: 1: 2440 − 2012.5 − 3.2 = 424.3; 2: 2440 − 2225.25 − 6.4 = 208.35; 3: 2440 − 600.25 = 1839.75.

## exact-fit
Sözleşme Örnek 3: Q3000 → çubuk 1, fire 0; P, P: 1498 + 4 + 1498 = 3000 ≤ 3000 → çubuk 2, fire 0; R adedi 0.
Hemen dışı: stok 3000, kerf 4, P 1498.00000001, Q 1498. P → çubuk 1; Q: 1498.00000001 + 4 + 1498 =
3000.00000001 > 3000 → çubuk 2. Fire 3000 − 1498.00000001 = 1501.99999999 ve 3000 − 1498 = 1502.

## piece-length-range
Boy = stok: Örnek 3'te Q 3000. En küçük boy: stok 1, kerf 0, t 0.00000001 × 2 → çubuk 1, iki parça, fire
1 − 0.00000002 = 0.99999998. Geçersiz: stok 3000'de boy 3000.00000001; Örnek 1'e eklenen adedi 0, boyu 6001
satır; boy `-0`.

## quantity-range
Stok 10, kerf 1. A 4 adet `2.0` (= 2), B 3 adet `0`, D 5 adet `-0` (= 0), C 2 adet `01` (= 1). Dizi A4, A4, C2.
A → 1 (4); A: 4 + 1 + 4 = 9 → 1; C: 9 + 1 + 2 = 12 > 10 → 2. Fire 1: 10 − 8 − 1 = 1; 2: 10 − 2 = 8.
Geçersiz: adet `1.5`, `-1`.

## total-quantity-max
Stok 1000, kerf 0. A boy 2 × 500, B boy 1 × 500 (toplam 1000). A'lar: çubuk 1'e 500 × 2 = 1000 tam sığar (eşitlik).
B'ler: çubuk 1'de 1001 > 1000 → çubuk 2; 500 B → 500. Çubuk 1: seq 1–500 A 2, seq 501 fire 0. Çubuk 2: seq 1–500
B 1, seq 501 fire 500. B adedi 501 (toplam 1001) → INVALID_INPUT.

## kerf-range
Kerf `-0` = 0: stok 10, A 5 × 2 → 5 + 0 + 5 = 10 → çubuk 1, fire 0.
Kerf = stok: stok 10, kerf 10, B 10 × 1, A 3 × 2. Dizi B, A, A. B → 1 (10); A: 10 + 10 + 3 > 10 → 2 (3);
A: çubuk 1 sığmaz; 3 + 10 + 3 = 16 > 10 → 3. Fire 0, 7, 7. Kerf `-0.00000001` → INVALID_INPUT.

## stock-length-range
Stok 0.00000001, kerf 0, A 0.00000001 × 1 → çubuk 1, fire 0. Stok `0`, `-0`, JSON sayısı 6000 → INVALID_INPUT.

## fraction-digits-max
8 kesirli boy ve fireler (1498.00000001, 1501.99999999, 0.99999998) yukarıda. Boy `1.000000001` → INVALID_INPUT.

## no-rows
Satırsız tablo → beş sütun, rows []. Bütün adetler 0 (ve -0) → aynı. Satırsızken kerf `-1` ve tabloda olmayan adet
sütunu → INVALID_INPUT.

## first-fit-not-best-fit
Stok 100, kerf 0; tablo sırası E5, F45, G60, H50. Dizi G60, H50, F45, E5. G → 1 (60); H: 110 > 100 → 2 (50);
F: 105 sığmaz; 95 → 2; E: çubuk 1'de 65 ve çubuk 2'de 100 ikisi de sığar → numarası küçük çubuk 1 (en iyi sığma
çubuk 2'yi seçerdi). Fire 1: 35; 2: 5.

## stable-equal-lengths
Stok 1000, kerf 0; Z 300, Y 0300.0, X 300.00 × 2, W 400. Dizi W, Z, Y, X, X. W → 1 (400); Z → 1 (700); Y → 1
(1000, eşitlik); X: 1300 > 1000 → 2 (300); X → 2 (600). Fire 0, 400. Bütün 300 biçimleri `300` yazılır.

## length-format
Stok `01000.50` (= 1000.5), kerf `0.5`; a `0700`, b `250.250`, c `0.5`. a → 1 (700); b: 700 + 0.5 + 250.25 =
950.75 → 1; c: 950.75 + 0.5 + 0.5 = 951.75 → 1. Fire 1000.5 − 951.75 = 48.75. Yazım 700, 250.25, 0.5, 48.75.

## exact-names
Stok 10, kerf 0; A, a, ` A` hepsi 5 × 1. Eşit boy, tablo sırası. A → 1; a → 1 (10); ` A` → 2. Fire 0, 5.
Geçersiz: iki satır `A` (ikincinin adedi 0 olsa da); ad `  `; adedi 0 satırda boş ad.

## output-name-collision
Sütunlar bar (ad), seq (boy), type (adet), piece (adı geçmiyor, boş hücre). Stok 10, kerf 1, P 4 × 2:
4 + 1 + 4 = 9 → çubuk 1; fire 10 − 8 − 1 = 1.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SO = ["bar", "seq", "type", "piece", "length"]
S3 = ["ad", "boy", "adet"]


def CS(satirlar, stok, kerf, sutunlar=S3, ad="ad", boy="boy", adet="adet"):
    return {"table": T(sutunlar, satirlar), "name_column": ad, "length_column": boy, "quantity_column": adet,
            "stock_length": stok, "kerf": kerf}


def SONUC(cubuklar):
    """cubuklar: [([(ad, boy), ...], fire), ...] çubuk sırasıyla."""
    satirlar = []
    for no, (parcalar, fire) in enumerate(cubuklar, 1):
        for sira, (ad, boy) in enumerate(parcalar, 1):
            satirlar.append([str(no), str(sira), "cut", ad, boy])
        satirlar.append([str(no), str(len(parcalar) + 1), "waste", "", fire])
    return {"table": T(SO, satirlar)}


R1 = [["A", "2500", "2"], ["B", "1800", "3"], ["C", "1200", "2"], ["D", "700", "1"]]
R3 = [["P", "1498", "2"], ["Q", "3000", "1"], ["R", "100", "0"]]
BOS = {"table": T(SO, [])}
VEKTORLER = [
    {"id": "positive-kerf", "case": "typical", "covers": ["first-fit-return", "positive-kerf"],
     "oracle": "positive-kerf", "input": CS(R1, "6000", "5"),
     "expected": SONUC([([("A", "2500"), ("A", "2500"), ("D", "700")], "290"),
                        ([("B", "1800")] * 3, "590"), ([("C", "1200")] * 2, "3595")])},
    {"id": "zero-kerf", "case": "typical", "covers": ["length-format", "not-optimal", "stable-equal-lengths",
                                                       "zero-kerf"],
     "oracle": "zero-kerf",
     "input": CS([["K", "2", "2"], ["X", "4", "1"], ["Y", "4.0", "1"], ["L", "5", "1"], ["M", "3", "1"]], "10", "0"),
     "expected": SONUC([([("L", "5"), ("X", "4")], "1"), ([("Y", "4"), ("M", "3"), ("K", "2")], "1"),
                        ([("K", "2")], "8")])},
    {"id": "decimal-lengths", "case": "typical", "covers": ["decimal-lengths"],
     "oracle": "decimal-lengths",
     "input": CS([["Raf", "812.5", "3"], ["Kapak", "600.25", "2"], ["Bölme", "1200", "1"]], "2440", "3.2"),
     "expected": SONUC([([("Bölme", "1200"), ("Raf", "812.5")], "424.3"),
                        ([("Raf", "812.5"), ("Raf", "812.5"), ("Kapak", "600.25")], "208.35"),
                        ([("Kapak", "600.25")], "1839.75")])},
    # sınırlar
    {"id": "exact-fit", "case": "boundary", "covers": ["exact-fit", "piece-length-range", "quantity-range",
                                                        "zero-waste"],
     "oracle": "exact-fit", "input": CS(R3, "3000", "4"),
     "expected": SONUC([([("Q", "3000")], "0"), ([("P", "1498"), ("P", "1498")], "0")])},
    {"id": "exact-fit-over", "case": "boundary", "covers": ["exact-fit", "fraction-digits-max"],
     "oracle": "exact-fit",
     "input": CS([["P", "1498.00000001", "1"], ["Q", "1498", "1"]], "3000", "4"),
     "expected": SONUC([([("P", "1498.00000001")], "1501.99999999"), ([("Q", "1498")], "1502")])},
    {"id": "piece-length-min", "case": "boundary", "covers": ["fraction-digits-max", "piece-length-range"],
     "oracle": "piece-length-range",
     "input": CS([["t", "0.00000001", "2"]], "1", "0"),
     "expected": SONUC([([("t", "0.00000001"), ("t", "0.00000001")], "0.99999998")])},
    {"id": "piece-longer-than-stock", "case": "invalid", "covers": ["piece-length-range"], "oracle": "sozlesme",
     "input": CS([["P", "1498", "1"], ["Q", "3000.00000001", "1"]], "3000", "4")},
    {"id": "piece-longer-quantity-zero", "case": "invalid", "covers": ["piece-length-range", "quantity-range"],
     "oracle": "sozlesme", "input": CS(R1 + [["E", "6001", "0"]], "6000", "5")},
    {"id": "piece-length-negative-zero", "case": "invalid", "covers": ["piece-length-range"], "oracle": "sozlesme",
     "input": CS([["A", "2500", "2"], ["B", "-0", "1"]], "6000", "5")},
    {"id": "quantity-forms", "case": "boundary", "covers": ["quantity-range"], "oracle": "quantity-range",
     "input": CS([["A", "4", "2.0"], ["B", "3", "0"], ["D", "5", "-0"], ["C", "2", "01"]], "10", "1"),
     "expected": SONUC([([("A", "4"), ("A", "4")], "1"), ([("C", "2")], "8")])},
    {"id": "quantity-fraction", "case": "invalid", "covers": ["quantity-range"], "oracle": "sozlesme",
     "input": CS([["A", "2500", "1.5"]], "6000", "5")},
    {"id": "quantity-negative", "case": "invalid", "covers": ["quantity-range"], "oracle": "sozlesme",
     "input": CS([["A", "2500", "2"], ["B", "1800", "-1"]], "6000", "5")},
    {"id": "total-quantity-max", "case": "boundary", "covers": ["exact-fit", "total-quantity-max", "zero-waste"],
     "oracle": "total-quantity-max",
     "input": CS([["A", "2", "500"], ["B", "1", "500"]], "1000", "0"),
     "expected": SONUC([([("A", "2")] * 500, "0"), ([("B", "1")] * 500, "500")])},
    {"id": "total-quantity-over", "case": "invalid", "covers": ["total-quantity-max"], "oracle": "sozlesme",
     "input": CS([["A", "2", "500"], ["B", "1", "501"]], "1000", "0")},
    {"id": "kerf-negative-zero", "case": "boundary", "covers": ["exact-fit", "kerf-range", "zero-waste"],
     "oracle": "kerf-range", "input": CS([["A", "5", "2"]], "10", "-0"),
     "expected": SONUC([([("A", "5"), ("A", "5")], "0")])},
    {"id": "kerf-equals-stock", "case": "boundary", "covers": ["kerf-range", "zero-waste"], "oracle": "kerf-range",
     "input": CS([["A", "3", "2"], ["B", "10", "1"]], "10", "10"),
     "expected": SONUC([([("B", "10")], "0"), ([("A", "3")], "7"), ([("A", "3")], "7")])},
    {"id": "kerf-negative", "case": "invalid", "covers": ["kerf-range"], "oracle": "sozlesme",
     "input": CS(R1, "6000", "-0.00000001")},
    {"id": "stock-length-min", "case": "boundary", "covers": ["stock-length-range", "zero-waste"],
     "oracle": "stock-length-range", "input": CS([["A", "0.00000001", "1"]], "0.00000001", "0"),
     "expected": SONUC([([("A", "0.00000001")], "0")])},
    {"id": "stock-length-zero", "case": "invalid", "covers": ["stock-length-range"], "oracle": "sozlesme",
     "input": CS([], "0", "5")},
    {"id": "stock-length-negative-zero", "case": "invalid", "covers": ["stock-length-range"], "oracle": "sozlesme",
     "input": CS(R1, "-0", "5")},
    {"id": "stock-length-number", "case": "invalid", "covers": ["stock-length-range"], "oracle": "sozlesme",
     "input": {**CS(R1, "6000", "5"), "stock_length": 6000}},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": CS([["A", "1.000000001", "1"]], "6000", "5")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CS([], "6000", "5"), "expected": BOS},
    {"id": "all-quantities-zero", "case": "boundary", "covers": ["no-rows", "quantity-range"], "oracle": "no-rows",
     "input": CS([["A", "2500", "0"], ["B", "1800", "-0"]], "6000", "5"), "expected": BOS},
    {"id": "no-rows-bad-kerf", "case": "invalid", "covers": ["kerf-range", "no-rows"], "oracle": "sozlesme",
     "input": CS([], "6000", "-1")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": CS([], "6000", "5", adet="miktar")},
    # uçlar
    {"id": "first-fit-not-best-fit", "case": "edge", "covers": ["first-fit-not-best-fit", "first-fit-return"],
     "oracle": "first-fit-not-best-fit",
     "input": CS([["E", "5", "1"], ["F", "45", "1"], ["G", "60", "1"], ["H", "50", "1"]], "100", "0"),
     "expected": SONUC([([("G", "60"), ("E", "5")], "35"), ([("H", "50"), ("F", "45")], "5")])},
    {"id": "stable-equal-lengths", "case": "edge", "covers": ["length-format", "stable-equal-lengths", "zero-waste"],
     "oracle": "stable-equal-lengths",
     "input": CS([["Z", "300", "1"], ["Y", "0300.0", "1"], ["X", "300.00", "2"], ["W", "400", "1"]], "1000", "0"),
     "expected": SONUC([([("W", "400"), ("Z", "300"), ("Y", "300")], "0"), ([("X", "300"), ("X", "300")], "400")])},
    {"id": "length-format", "case": "edge", "covers": ["length-format"], "oracle": "length-format",
     "input": CS([["a", "0700", "1"], ["b", "250.250", "1"], ["c", "0.5", "1"]], "01000.50", "0.5"),
     "expected": SONUC([([("a", "700"), ("b", "250.25"), ("c", "0.5")], "48.75")])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "stable-equal-lengths"], "oracle": "exact-names",
     "input": CS([["A", "5", "1"], ["a", "5", "1"], [" A", "5", "1"]], "10", "0"),
     "expected": SONUC([([("A", "5"), ("a", "5")], "0"), ([(" A", "5")], "5")])},
    {"id": "duplicate-name", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": CS([["A", "2500", "2"], ["B", "1800", "3"], ["A", "1200", "0"]], "6000", "5")},
    {"id": "blank-name", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": CS([["A", "2500", "2"], ["  ", "1800", "3"]], "6000", "5")},
    {"id": "empty-name-quantity-zero", "case": "invalid", "covers": ["exact-names", "quantity-range"],
     "oracle": "sozlesme", "input": CS([["A", "2500", "2"], ["", "1800", "0"]], "6000", "5")},
    {"id": "output-name-collision", "case": "edge", "covers": ["output-name-collision"],
     "oracle": "output-name-collision",
     "input": CS([["P", "4", "2", ""]], "10", "1", ["bar", "seq", "type", "piece"], "bar", "seq", "type"),
     "expected": SONUC([([("P", "4"), ("P", "4")], "1")])},
    # önkoşullar ve şema
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme", "input": CS(R1, "6000", "5", adet="boy")},
    {"id": "length-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": CS([["A", " 2500", "2"]], "6000", "5")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in CS(R1, "6000", "5").items() if k != "kerf"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**CS(R1, "6000", "5"), "trim": "0"}},
]
