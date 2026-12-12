from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "carton-blank-size"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the blank length, blank width and board area in square metres of a FEFCO 0201 regular slotted "
            "carton per row from inner dimensions, given allowances, glue flap and quantity, exactly, as new columns.")
GOVDE = (
    "Her satırda FEFCO 0201 tipi düzenli oluklu kutunun (RSC) iç ölçülerinden ve verilen kalınlık paylarından "
    "açınım uzunluğunu, açınım genişliğini ve karton alanını (m²) hesaplar ve üç yeni sütun olarak en sona ekler. "
    "Kaynak: RSC'nin genel geometrik tanımı (dört gövde paneli ve bir yapıştırma kanadı; her panelin üstünde ve "
    "altında derinliği kutu genişliğinin yarısı olan kapaklar). FEFCO kodu yalnız tip adıdır; paylar ve kanat "
    "girdidir.\n\n"
    "Girdi: `table`, `length_column`, `width_column`, `height_column`, isteğe bağlı `quantity_column` (yazılmaz "
    "ya da ad verir; `null` geçersiz), `glue_flap`, `length_allowance`, `width_allowance`, `height_allowance` "
    "(JSON dizgisi ondalık metin) ve `decimals` (JSON tam sayısı 0–8); başka alan yok. Verilen sütun adları "
    "birbirinden farklıdır.\n\n"
    "- Bir satır = bir kutu; birim mm, alan m². Yinelenen satırlar ayrı ayrı hesaplanır.\n"
    "- L, W, H > 0 ve L ≥ W (L = W geçerli). G, aL, aW, aH ≥ 0. Adet Q tam sayı değerli (`100.0` = 100) ve ≥ 1; "
    "sütun verilmemişse 1. Sabitler ve `decimals` satır olmasa da doğrulanır.\n"
    "- `blank_length` = 2·(L + aL) + 2·(W + aW) + G; `blank_width` = H + aH + W + aW (iki kapak derinliği "
    "(W + aW)/2); `area_m2` = `blank_length`·`blank_width`·Q / 10⁶. Fire, oluk yönü ve yerleşim hesaba katılmaz.\n"
    "- Hesap kesindir. `blank_length` ve `blank_width` yuvarlanmaz, en kısa biçimde yazılır (`1447.50` → "
    "`1447.5`, `1000.0` → `1000`). `area_m2` `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Yazılan bir sayı 32 tam "
    "basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri aynen, satır sırası aynen; sonuna `blank_length`, `blank_width`, "
    "`area_m2`. Bu adlardan biri tabloda varsa girdi geçersizdir. Satırsız tablo: yalnız üç ad eklenir.\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşleşir; adı geçen sütunlar tabloda vardır; her satır "
    "başlık genişliğindedir; adı geçen hücreler ve dört sabit `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` desenine uyar "
    "(`-0` sıfırdır). Adı geçmeyen hücreler denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
SABIT = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "length_column", "width_column", "height_column", "glue_flap", "length_allowance",
                 "width_allowance", "height_allowance", "decimals"],
    "description": "Kutu tablosu, iç uzunluk/genişlik/yükseklik ve isteğe bağlı adet sütun adları, yapıştırma "
                   "kanadı ve üç kalınlık payı (mm, ondalık metin), alan için kesir basamağı.",
    "properties": {
        "table": TABLO, "length_column": SUTUN_ADI, "width_column": SUTUN_ADI, "height_column": SUTUN_ADI,
        "quantity_column": SUTUN_ADI, "glue_flap": SABIT, "length_allowance": SABIT, "width_allowance": SABIT,
        "height_allowance": SABIT, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-quantity", "without-quantity"]
SINIRLAR = ["allowance-min", "decimals-range", "integer-digits-max", "length-width-order", "no-rows",
            "positive-dimensions", "quantity-min", "reserved-names"]
UCLAR = ["allowance-count", "area-rounds-to-zero", "constant-forms", "duplicate-rows", "exact-names",
         "fixed-fraction-digits", "half-up-tie", "not-a-tie", "shortest-form", "unreferenced-cells"]
KAPSAM = {
    "with-quantity": "Sözleşme Örnek 1: adet sütunu (100 ve 1), paylar 3/3/6, kanat 35, `decimals` 2.",
    "without-quantity": "Sözleşme Örnek 2: adet yok (Q = 1), kesirli uzunluk, `0.325` → `0.33`.",
    "length-width-order": "L = W (300 = 300, 300.5 = 300.50) ve L, W'den 0.00000001 büyük geçerli; W, L'den "
                          "0.00000001 ya da 50 büyük INVALID_INPUT.",
    "positive-dimensions": "H `0.00000001` geçerli; H `0` ve L `-0` INVALID_INPUT.",
    "allowance-min": "Paylar ve kanat `0`, `-0`, `-0.0` geçerli; `-1` ve `-0.00000001` INVALID_INPUT (satırsız "
                     "tabloda da).",
    "quantity-min": "Adet `1`, `1.0`, `0100`, `2.00000000` geçerli; `0`, `0.99999999`, `1.5` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı `blank_length` ve `area_m2` geçerli; 33 basamak olursa INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç ad eklenir; sabitler yine doğrulanır.",
    "reserved-names": "Tabloda `area_m2` INVALID_INPUT; `Blank_Length` ayrı addır ve aynen taşınır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.325 → 0.33, 0.345 → 0.35, 0.005 → 0.01, 0.5 → 1, 1.5 → 2, 2.5 → 3.",
    "not-a-tie": "0.32499999 → 0.32 ve 0.32500001 → 0.33 (yarının hemen altı ve üstü).",
    "fixed-fraction-digits": "`decimals` 8: `1.30952300`, `0.00051000`; sondaki sıfırlar yazılır.",
    "shortest-form": "Açınım ölçüleri en kısa biçimde: `1403`, `551.75`, `1402.1`; girdi `400.10` ile `400.1` aynı.",
    "allowance-count": "aL 1, aW 10, aH 100, G 1000: aL iki, aW uzunlukta iki ve genişlikte bir, aH bir, G bir kez; "
                       "tek W + aW (311) kapakta yarım verir ama genişlik tam kalır.",
    "area-rounds-to-zero": "0.000008, 0.000032 ve 0.00499999 m² `0.00` yazılır; `-0.00` değil.",
    "constant-forms": "Sabitler `035`, `3.000`, `03`, `6.0` sayısal değeriyle: Örnek 1 ile aynı sonuç.",
    "exact-names": "` L` ve `L` ayrı; yalnız boşluktan oluşan ad yükseklik sütunu olarak geçerli.",
    "duplicate-rows": "Aynı değerli iki satır ayrı ayrı hesaplanır.",
    "unreferenced-cells": "Adı geçmeyen `L` sütununda `abc`, `Blank_Length` sütununda boş hücre aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "width-greater-than-length"
OGRETI = ("Açınımda dört gövde paneli yan yana durur: iki uzunluk paneli (L + aL), iki genişlik paneli (W + aW) ve "
          "yapıştırma kanadı; açınım genişliği gövde yüksekliği (H + aH) ile alt ve üst kapakların toplamıdır, her "
          "kapak (W + aW)/2 olduğundan toplam W + aW. Ölçüler kesin toplanır ve yuvarlanmaz; yalnız alan "
          "(uzunluk × genişlik × adet / 10⁶) istenen basamağa yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("FEFCO 0201 (RSC) kutunun genel geometrik tanımı, sözleşmedeki formüllerle; FEFCO kataloğundan ölçü ya da "
          "pay tablosu alınmadı. Beklenen sonuçlar beceri koşusundan önce elle, toplamlar ve çarpımlar yazılarak "
          "hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla toplam, çarpım ve "
          "yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda: uzunluk = 2·(L + aL) + 2·(W + aW) + G; genişlik = H + aH + W + aW;
alan = uzunluk·genişlik·Q / 10⁶, `decimals` basamağına yarımda sıfırdan uzağa. Satırlar L, W, H (ve varsa Q)
olarak yazıldı; sabitler başlıkta.

Sözleşme maddelerinden çıkarılan okumalar (vektörlerde kullanıldı; yeni kural değildir):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `Blank_Length` gibi büyük/küçük harfi farklı bir ad ayrılmış ad sayılmaz (birebir eşleşme kuralı).
- Sınanmadı: `decimals` 2.0 (JSON ondalık sayı) kanonik JSON'da (JCS) `2` olarak yazıldığından vektörle sınanamaz.

## contract-example-1
Sözleşme Örnek 1 (G 35, aL 3, aW 3, aH 6, decimals 2). K1 400, 300, 250, Q 100: 2·403 + 2·303 + 35 = 1447;
256 + 303 = 559; 1447·559·100 = 80887300 → 80.8873 → 80.89. K2 500, 400, 300, Q 1: 2·503 + 2·403 + 35 = 1847;
306 + 403 = 709; 1847·709 = 1309523 → 1.309523 → 1.31.

## contract-example-2
Sözleşme Örnek 2 (G 0, aL 0.5, aW 0, aH 1, decimals 2, Q yok). K3 374.5, 125, 199: 2·375 + 2·125 = 1000 (750.0 →
en kısa 1000); 200 + 125 = 325; 325000 / 10⁶ = 0.325 → tam yarı → 0.33.

## decimals-zero
Sabitler Örnek 2, decimals 0. K3 → 0.325 → 0. Y1 299.5, 200, 299: 2·300 + 2·200 = 1000; 300 + 200 = 500; 0.5 → 1.
Y2 449.5, 300, 699: 900 + 600 = 1500; 700 + 300 = 1000; 1.5 → 2. Y3 599.5, 400, 849: 2·600 + 2·400 = 2000;
850 + 400 = 1250; 2.5 → 3.

## decimals-eight
Sabitler Örnek 1, decimals 8, Q yok. K2 → 1.309523 → 1.30952300. M1 1, 1, 0.00000001: 2·4 + 2·4 + 35 = 51;
0.00000001 + 6 + 1 + 3 = 10.00000001; 51·10.00000001 = 510.00000051 → 0.00051000000051 → 0.00051000.

## length-width-order
Sabitler Örnek 1, decimals 2, Q yok. E1 300, 300, 300: 2·303 + 2·303 + 35 = 1247; 306 + 303 = 609; 759423 →
0.759423 → 0.76. E2 300.5, 300.50, 300: 2·303.5 + 2·303.5 + 35 = 1249; 306 + 303.5 = 609.5; 761265.5 → 0.7612655 →
0.76. E3 300.00000001, 300, 300: 2·303.00000001 + 606 + 35 = 1247.00000002; 609; 759423.00001218 → 0.76.
W 450 > L 400 ve W 300.00000001 > L 300 → INVALID_INPUT.

## allowance-min
G 0, aL -0, aW 0, aH -0.0, decimals 2, Q yok. 400, 300, 250: 800 + 600 = 1400; 250 + 300 = 550; 770000 → 0.77.

## quantity-min
Sabitler Örnek 1, decimals 2. K2 ölçüleri (1847 × 709 = 1309523): Q 1 → 1.31; Q 1.0 → 1.31; Q 0100 → 130.9523 →
130.95; Q 2.00000000 → 2.619046 → 2.62.

## integer-digits-max
Bütün sabitler 0, decimals 2. B1 L = 4·10^31, W 1, H 1, Q 1: 8·10^31 + 2 (32 basamak: 8, 30 sıfır, 2); genişlik 2;
alan (16·10^31 + 4)/10⁶ = 16·10^25 + 0.000004 → 160000000000000000000000000.00. B2 L = 3·10^15, W = H = 10^15, Q 5·10^6:
2·3·10^15 + 2·10^15 = 8·10^15; 2·10^15; 16·10^30·5·10^6/10⁶ = 8·10^31 (32 basamak) → 8 ve 31 sıfır, .00.
L = 5·10^31 → uzunluk 10^32 + 2 (33 basamak) → INVALID_INPUT. B2 ile Q 2·10^7 → 3.2·10^32 → INVALID_INPUT.

## no-rows
Satırsız, adet sütunu verilmiş → beş sütun + üç ad, rows []. Satırsızken `length_allowance` -1 → INVALID_INPUT.

## not-a-tie
Bütün sabitler 0, decimals 2, Q yok. L = W = 250 → uzunluk 1000, genişlik H + 250. N1 H 74.99999 → 324.99999 →
0.32499999 → 0.32. N2 H 75.00001 → 325.00001 → 0.32500001 → 0.33. N3 H 95 → 345 → 0.345 → tam yarı → 0.35.

## shortest-form
G 0.5, aL 0.25, aW 0.25, aH 0.5, decimals 4, Q yok. S1 400.50, 300.25, 250.75: 2·400.75 + 2·300.5 + 0.5 = 801.5 +
601 + 0.5 = 1403; 250.75 + 0.5 + 300.25 + 0.25 = 551.75; 1403·551.75 = 774105.25 → 0.77410525 → 0.7741.
S2 400.1, 300.2, 200.3: 800.7 + 600.9 + 0.5 = 1402.1; 200.3 + 0.5 + 300.2 + 0.25 = 501.25; 1402.1·501.25 =
702802.625 → 0.702802625 → 0.7028. S3 400.10, 300.20, 200.30 → S2 ile aynı.

## allowance-count
G 1000, aL 1, aW 10, aH 100, decimals 3, Q yok. A1 400, 300, 200: 2·401 + 2·310 + 1000 = 2422; 200 + 100 + 300 + 10
= 610; 2422·610 = 1477420 → 1.47742 → 1.477. A2 400, 301, 200: 802 + 622 + 1000 = 2424; 300 + 311 = 611 (kapak
155.5); 2424·611 = 1481064 → 1.481064 → 1.481.

## area-rounds-to-zero
Bütün sabitler 0, decimals 2, Q yok. R1 1, 1, 1: 4; 2; 0.000008 → 0.00. R2 2, 2, 2: 8; 4; 0.000032 → 0.00.
R3 25, 25, 24.9999: 100; 49.9999; 0.00499999 → 0.00. R4 25, 25, 25: 100; 50; 0.005 → tam yarı → 0.01.

## constant-forms
G 035, aL 3.000, aW 03, aH 6.0 (= 35, 3, 3, 6), decimals 2, adet sütunu: K1, K2 → Örnek 1 ile aynı: 1447, 559,
80.89; 1847, 709, 1.31.

## exact-names
Sütunlar " L", L, W, "  ", Blank_Length; uzunluk " L", yükseklik "  "; sabitler Örnek 1, decimals 2, Q yok.
400, 300, 250 → 1447; 559; 808873 → 0.808873 → 0.81. İki aynı satır; L hücresi `abc` ve Blank_Length hücresi boş
aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
YENI = ["blank_length", "blank_width", "area_m2"]
S4 = ["kod", "L", "W", "H"]
S5 = S4 + ["adet"]
ORN1 = {"glue_flap": "35", "length_allowance": "3", "width_allowance": "3", "height_allowance": "6"}
ORN2 = {"glue_flap": "0", "length_allowance": "0.5", "width_allowance": "0", "height_allowance": "1"}
SIFIR = {"glue_flap": "0", "length_allowance": "0", "width_allowance": "0", "height_allowance": "0"}


def CB(sutunlar, satirlar, sabitler, ondalik, adet="adet", **degisen):
    girdi = {"table": T(sutunlar, satirlar), "length_column": "L", "width_column": "W", "height_column": "H",
             **sabitler, "decimals": ondalik, **degisen}
    if adet is not None:
        girdi["quantity_column"] = adet
    return girdi


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + YENI, satirlar)}


EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
K1 = ["K1", "400", "300", "250", "100"]
K2 = ["K2", "500", "400", "300", "1"]
K2Q = ["K2", "500", "400", "300"]
K3 = ["K3", "374.5", "125", "199"]
SIFIR_D = [K3, ["Y1", "299.5", "200", "299"], ["Y2", "449.5", "300", "699"], ["Y3", "599.5", "400", "849"]]
SEKIZ = [K2Q, ["M1", "1", "1", "0.00000001"]]
SIRA = [["E1", "300", "300", "300"], ["E2", "300.5", "300.50", "300"], ["E3", "300.00000001", "300", "300"]]
ADET = [["Q1", "500", "400", "300", "1"], ["Q2", "500", "400", "300", "1.0"], ["Q3", "500", "400", "300", "0100"],
        ["Q4", "500", "400", "300", "2.00000000"]]
B1 = ["B1", "4" + "0" * 31, "1", "1", "1"]
B2 = ["B2", "3" + "0" * 15, "1" + "0" * 15, "1" + "0" * 15, "5" + "0" * 6]
YARI = [["N1", "250", "250", "74.99999"], ["N2", "250", "250", "75.00001"], ["N3", "250", "250", "95"]]
KISA = [["S1", "400.50", "300.25", "250.75"], ["S2", "400.1", "300.2", "200.3"], ["S3", "400.10", "300.20", "200.30"]]
SAYIM = [["A1", "400", "300", "200"], ["A2", "400", "301", "200"]]
SIFIRA = [["R1", "1", "1", "1"], ["R2", "2", "2", "2"], ["R3", "25", "25", "24.9999"], ["R4", "25", "25", "25"]]
ADLAR = [" L", "L", "W", "  ", "Blank_Length"]
AD_SATIR = ["400", "abc", "300", "250", ""]


def BOZ(satir, indeks, deger):
    s = list(satir)
    s[indeks] = deger
    return s


def SIL(girdi, anahtar):
    return {k: v for k, v in girdi.items() if k != anahtar}


VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["with-quantity"], "oracle": "contract-example-1",
     "input": CB(S5, [K1, K2], ORN1, 2),
     "expected": SONUC(S5, EK([K1, K2], [["1447", "559", "80.89"], ["1847", "709", "1.31"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["half-up-tie", "shortest-form", "without-quantity"],
     "oracle": "contract-example-2", "input": CB(S4, [K3], ORN2, 2, adet=None),
     "expected": SONUC(S4, [K3 + ["1000", "325", "0.33"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-zero", "input": CB(S4, SIFIR_D, ORN2, 0, adet=None),
     "expected": SONUC(S4, EK(SIFIR_D, [["1000", "325", "0"], ["1000", "500", "1"], ["1500", "1000", "2"],
                                        ["2000", "1250", "3"]]))},
    {"id": "decimals-eight", "case": "boundary",
     "covers": ["decimals-range", "fixed-fraction-digits", "positive-dimensions"], "oracle": "decimals-eight",
     "input": CB(S4, SEKIZ, ORN1, 8, adet=None),
     "expected": SONUC(S4, EK(SEKIZ, [["1847", "709", "1.30952300"], ["51", "10.00000001", "0.00051000"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CB(S5, [K1], ORN1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CB(S5, [K1], ORN1, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CB(S5, [K1], ORN1, "2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CB(S5, [K1], ORN1, True)},
    {"id": "length-width-order", "case": "boundary", "covers": ["length-width-order"],
     "oracle": "length-width-order", "input": CB(S4, SIRA, ORN1, 2, adet=None),
     "expected": SONUC(S4, EK(SIRA, [["1247", "609", "0.76"], ["1249", "609.5", "0.76"],
                                     ["1247.00000002", "609", "0.76"]]))},
    {"id": "width-greater-than-length", "case": "invalid", "covers": ["length-width-order"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(K1, 2, "450")], ORN1, 2)},
    {"id": "width-greater-than-length-tiny", "case": "invalid", "covers": ["length-width-order"],
     "oracle": "sozlesme", "input": CB(S4, [["E", "300", "300.00000001", "300"]], ORN1, 2, adet=None)},
    {"id": "height-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(K1, 3, "0")], ORN1, 2)},
    {"id": "length-negative-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(K1, 1, "-0")], ORN1, 2)},
    {"id": "allowance-min", "case": "boundary", "covers": ["allowance-min", "constant-forms"],
     "oracle": "allowance-min",
     "input": CB(S4, [["Z", "400", "300", "250"]], {"glue_flap": "0", "length_allowance": "-0",
                                                    "width_allowance": "0", "height_allowance": "-0.0"}, 2, adet=None),
     "expected": SONUC(S4, [["Z", "400", "300", "250", "1400", "550", "0.77"]])},
    {"id": "length-allowance-negative", "case": "invalid", "covers": ["allowance-min"], "oracle": "sozlesme",
     "input": CB(S5, [K1], {**ORN1, "length_allowance": "-1"}, 2)},
    {"id": "width-allowance-negative-tiny", "case": "invalid", "covers": ["allowance-min"], "oracle": "sozlesme",
     "input": CB(S5, [K1], {**ORN1, "width_allowance": "-0.00000001"}, 2)},
    {"id": "glue-flap-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": CB(S5, [K1], {**ORN1, "glue_flap": 35}, 2)},
    {"id": "height-allowance-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": CB(S5, [K1], {**ORN1, "height_allowance": "+6"}, 2)},
    {"id": "quantity-min", "case": "boundary", "covers": ["quantity-min"], "oracle": "quantity-min",
     "input": CB(S5, ADET, ORN1, 2),
     "expected": SONUC(S5, EK(ADET, [["1847", "709", "1.31"], ["1847", "709", "1.31"], ["1847", "709", "130.95"],
                                     ["1847", "709", "2.62"]]))},
    {"id": "quantity-zero", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(K1, 4, "0")], ORN1, 2)},
    {"id": "quantity-below-one", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(K1, 4, "0.99999999")], ORN1, 2)},
    {"id": "quantity-fraction", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(K1, 4, "1.5")], ORN1, 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": CB(S5, [B1, B2], SIFIR, 2),
     "expected": SONUC(S5, EK([B1, B2], [["8" + "0" * 30 + "2", "2", "16" + "0" * 25 + ".00"],
                                         ["8" + "0" * 15, "2" + "0" * 15, "8" + "0" * 31 + ".00"]]))},
    {"id": "blank-length-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(B1, 1, "5" + "0" * 31)], SIFIR, 2)},
    {"id": "area-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CB(S5, [BOZ(B2, 4, "2" + "0" * 7)], SIFIR, 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CB(S5, [], ORN1, 2), "expected": SONUC(S5, [])},
    {"id": "no-rows-bad-allowance", "case": "invalid", "covers": ["allowance-min", "no-rows"], "oracle": "sozlesme",
     "input": CB(S5, [], {**ORN1, "length_allowance": "-1"}, 2)},
    {"id": "reserved-area", "case": "invalid", "covers": ["reserved-names"], "oracle": "sozlesme",
     "input": CB(S5 + ["area_m2"], [K1 + ["1"]], ORN1, 2)},
    # uçlar
    {"id": "not-a-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "not-a-tie",
     "input": CB(S4, YARI, SIFIR, 2, adet=None),
     "expected": SONUC(S4, EK(YARI, [["1000", "324.99999", "0.32"], ["1000", "325.00001", "0.33"],
                                     ["1000", "345", "0.35"]]))},
    {"id": "shortest-form", "case": "edge", "covers": ["shortest-form"], "oracle": "shortest-form",
     "input": CB(S4, KISA, {"glue_flap": "0.5", "length_allowance": "0.25", "width_allowance": "0.25",
                            "height_allowance": "0.5"}, 4, adet=None),
     "expected": SONUC(S4, EK(KISA, [["1403", "551.75", "0.7741"], ["1402.1", "501.25", "0.7028"],
                                     ["1402.1", "501.25", "0.7028"]]))},
    {"id": "allowance-count", "case": "edge", "covers": ["allowance-count"], "oracle": "allowance-count",
     "input": CB(S4, SAYIM, {"glue_flap": "1000", "length_allowance": "1", "width_allowance": "10",
                             "height_allowance": "100"}, 3, adet=None),
     "expected": SONUC(S4, EK(SAYIM, [["2422", "610", "1.477"], ["2424", "611", "1.481"]]))},
    {"id": "area-rounds-to-zero", "case": "edge", "covers": ["area-rounds-to-zero", "half-up-tie"],
     "oracle": "area-rounds-to-zero", "input": CB(S4, SIFIRA, SIFIR, 2, adet=None),
     "expected": SONUC(S4, EK(SIFIRA, [["4", "2", "0.00"], ["8", "4", "0.00"], ["100", "49.9999", "0.00"],
                                       ["100", "50", "0.01"]]))},
    {"id": "constant-forms", "case": "edge", "covers": ["constant-forms"], "oracle": "constant-forms",
     "input": CB(S5, [K1, K2], {"glue_flap": "035", "length_allowance": "3.000", "width_allowance": "03",
                                "height_allowance": "6.0"}, 2),
     "expected": SONUC(S5, EK([K1, K2], [["1447", "559", "80.89"], ["1847", "709", "1.31"]]))},
    {"id": "exact-names", "case": "edge",
     "covers": ["duplicate-rows", "exact-names", "reserved-names", "unreferenced-cells"], "oracle": "exact-names",
     "input": CB(ADLAR, [AD_SATIR, AD_SATIR], ORN1, 2, adet=None, length_column=" L", height_column="  "),
     "expected": SONUC(ADLAR, [AD_SATIR + ["1447", "559", "0.81"], AD_SATIR + ["1447", "559", "0.81"]])},
    # şema ve alanlar
    {"id": "quantity-null", "case": "invalid", "oracle": "sozlesme",
     "input": CB(S5, [K1], ORN1, 2, adet=None) | {"quantity_column": None}},
    {"id": "quantity-same-as-width", "case": "invalid", "oracle": "sozlesme", "input": CB(S5, [K1], ORN1, 2, adet="W")},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme", "input": SIL(CB(S5, [K1], ORN1, 2), "decimals")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**CB(S5, [K1], ORN1, 2), "rounding": "half_up"}},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": CB(S5, [K1], ORN1, 2, height_column="Y")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": CB(S5, [K1, K2[:4]], ORN1, 2)},
]
