from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "volumetric-weight"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the total volumetric weight in kg per row of cartons from dimensions in cm, quantity and a "
            "volume divisor, and the chargeable weight when actual weights are given, exactly, as new columns.")
GOVDE = (
    "Her satırda koli ölçüleri (cm), adet ve hacim böleninden satırın toplam hacimsel ağırlığını kg olarak hesaplar "
    "ve `volumetric_kg` adıyla tablonun sonuna ekler; `actual_weight_column` verilmişse ardından faturalanan "
    "ağırlığı `chargeable_kg` adıyla ekler. Diğer sütunlar, hücreler ve satır sırası değişmez; satırlar bağımsızdır "
    "(birleştirme ya da toplama yok).\n\n"
    "Girdi: `table`, `length_column`, `width_column`, `height_column`, `quantity`, `divisor` (ikisi "
    "`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir alan), isteğe bağlı "
    "`actual_weight_column` ve `decimals` (JSON tam sayısı 0–8); başka alan yok. Sütun olarak verilen bütün adlar "
    "birbirinden farklıdır.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç). Boy, en, yükseklik > 0 cm; adet "
    "tam sayı değerli ve ≥ 1 (`3.0` = 3); bölen > 0 cm³/kg; gerçek ağırlık (koli başına) > 0 kg ve boş olamaz. "
    "`-0` bunların hiçbirinde geçerli değildir. Sabitler JSON metnidir ve satır olmasa da denetlenir.\n"
    "- V = adet × boy × en × yükseklik / bölen; gerçek ağırlık verilmişse G = adet × gerçek ağırlık ve C = max(V, G). "
    "Ara adımlar ve karşılaştırma kesindir.\n"
    "- Her sonuç bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` "
    "kesir basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz). Yuvarlanmış sonuçlardan birinin tam "
    "kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Taşıyıcıya özgü yuvarlamalar, asgari ağırlık, inç/lb dönüşümü ve bölen seçimi modellenmez.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır (birebir dizgi eşitliği); "
    "`volumetric_kg` (ve gerçek ağırlık verilmişse `chargeable_kg`) tabloda yoktur. Gerçek ağırlık verilmemişse "
    "tablodaki `chargeable_kg` sütunu aynen taşınır. Adı geçmeyen sütunlar denetlenmez. Adı geçen sütunlarda kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adları eklenir.")
SUTUN_YA_DA_SABIT = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "length_column", "width_column", "height_column", "quantity", "divisor", "decimals"],
    "description": "Koli tablosu, boy/en/yükseklik sütun adları, adet ve bölen (sütun ya da sabit), isteğe bağlı "
                   "gerçek ağırlık sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "length_column": SUTUN_ADI, "width_column": SUTUN_ADI, "height_column": SUTUN_ADI,
        "quantity": SUTUN_YA_DA_SABIT, "divisor": SUTUN_YA_DA_SABIT, "actual_weight_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["actual-weight", "divisor-column-actual", "volumetric-only"]
SINIRLAR = ["actual-weight-positive", "decimals-range", "dimensions-positive", "divisor-positive",
            "fraction-digits-max", "integer-digits-max", "no-rows", "quantity-min", "reserved-names"]
UCLAR = ["chargeable-equal", "decimal-forms", "exact-names", "fixed-fraction-digits", "half-up-tie",
         "independent-rows", "quantity-times-actual", "unreferenced-cells", "zero-after-rounding"]
KAPSAM = {
    "actual-weight": "Sözleşme Örnek 1: bölen sabit 5000, adet ve gerçek ağırlık sütundan, `decimals` 2.",
    "volumetric-only": "Sözleşme Örnek 2: gerçek ağırlık yok, bölen sütundan, adet sabit, `decimals` 0.",
    "divisor-column-actual": "Bölen sütundan (5000, 6000, 4000), adet sabit 2, gerçek ağırlık sütundan, "
                             "`decimals` 3.",
    "dimensions-positive": "Ölçülerde `0.00000001` geçerli; yükseklik `0` ve boy `-0` INVALID_INPUT.",
    "quantity-min": "Adet `1`, `1.0`, `3.0`, `0001` geçerli; `0` ve `1.5` INVALID_INPUT.",
    "divisor-positive": "Bölen `0.00000001`, `1`, `6000.5` geçerli; sabit `0` ve hücre `-0` INVALID_INPUT.",
    "actual-weight-positive": "Gerçek ağırlık `0.00000001` geçerli; `0` ve boş hücre INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; yuvarlamayla 10^32'ye ulaşan V, ya da V küçükken yalnız "
                          "C'nin aşması INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı ölçü ve bölen kesin işlenir; 9 kesir basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `volumetric_kg` (ve verilmişse `chargeable_kg`) eklenir; bölen sabiti yine "
               "denetlenir.",
    "reserved-names": "Gerçek ağırlık verilmemişken tablodaki `chargeable_kg` aynen taşınır; `volumetric_kg` "
                      "tabloda varsa, ya da gerçek ağırlıkla birlikte `chargeable_kg` varsa INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.005 → 1.01, 0.125 → 0.13, 2.675 → 2.68; `decimals` 0'da 0.5 → 1, "
                   "2.5 → 3, 3.5 → 4.",
    "quantity-times-actual": "Gerçek ağırlık koli başınadır; G = adet × gerçek ağırlık V'nin toplamıyla "
                             "karşılaştırılır.",
    "chargeable-equal": "V = G iken C aynı değerdir.",
    "zero-after-rounding": "Sıfıra yuvarlanan V ve C `0` (`decimals` 0) ya da `0.00` yazılır.",
    "fixed-fraction-digits": "Sonuçlar her zaman tam `decimals` kesir basamağıyla: 160 → `160.0000`, 5.46 → "
                             "`5.4600`.",
    "decimal-forms": "`060.0`, `40.00`, `0040`, `01`, `012.50`, `05000.0` sayısal değeriyle işlenir; hücreler aynen "
                     "kalır.",
    "independent-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; gruplama ve toplama yok.",
    "unreferenced-cells": "Adı geçmeyen sütundaki boş ya da sayı olmayan hücreler denetlenmez, aynen taşınır.",
    "exact-names": "Yalnız boşluktan oluşan `\" \"` sütun adı geçerli; `Boy` ile `boy` farklıdır (yanlış harfli "
                   "kaynak adı INVALID_INPUT).",
}
ORNEK_GECERLI = "actual-weight"
ORNEK_GECERSIZ = "divisor-zero"
OGRETI = ("Hacimsel ağırlık, koli hacminin (cm³) bölene (cm³/kg) kesin bölümüdür ve adetle çarpılır. Gerçek ağırlık "
          "verilmişse adetle çarpılıp hacimsel ağırlıkla karşılaştırılır; büyük olan faturalanır. Her sonuç yalnız "
          "sonda bir kez `half_up` ile yuvarlanır ve tam `decimals` kesir basamağıyla yazılır; taşıyıcıya özgü "
          "yukarı yuvarlamalar uygulanmaz.")
KAYNAK = ("Formül: taşıyıcıların kamuya açık hacimsel ağırlık tanımı, hacimsel ağırlık = boy × en × yükseklik / "
          "bölen; faturalanan ağırlık = max(gerçek, hacimsel). Beklenen değerler beceri koşusundan önce sözleşmeden "
          "elle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile tek tek çarpım, bölüm ve "
          "yuvarlama karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. V = adet × boy × en × yükseklik / bölen; G = adet × gerçek ağırlık; C = max(V, G); her biri bir kez
`decimals` basamağına `half_up`. `volumetric_kg` (ve varsa `chargeable_kg`) girdinin en sonuna eklenir.

Varsayımlar ve sessiz noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- "Karşılaştırma yuvarlanmamış kesin V ve G ile yapılır" kuralı çıktıda gözlenemez: aynı basamağa `half_up`
  yuvarlama azalmayan bir işlev olduğundan yuvarla(max(V, G)) = max(yuvarla(V), yuvarla(G)). Bu yüzden ayrı vektör
  yazılmadı.
- `decimals` için sözleşmedeki `2.0` örneği vektörle sınanamaz (JCS `2.0`'ı `2` yazar).
- Sözleşme, gerçek ağırlık verilmemişken `chargeable_kg` adlı sütunun aynı zamanda bir ölçü ya da adet sütunu olarak
  adı geçerse ne olacağını söylemiyor ("adı geçmeyen sütundur" diyor); bu durum için vektör yazılmadı.

## actual-weight
K1: V = 60 × 40 × 40 / 5000 = 96 000 / 5000 = 19.2 → 19.20; G 12.5; C 19.20. K2: V = 3 × 6000 / 5000 = 3.6 → 3.60;
G = 3 × 2.5 = 7.5; C 7.50. K3: V = 5025 / 5000 = 1.005 → 1.01 (tam yarı); G 1; C 1.005 → 1.01.

## volumetric-only
P1 960 000 / 6000 = 160 → 160. P2 27 300 / 5000 = 5.46 → 5. P3 2500 / 5000 = 0.5 → 1 (tam yarı).

## divisor-column-actual
adet 2, `decimals` 3. A: 40 × 30 × 20 = 24 000; × 2 = 48 000 / 5000 = 9.6 → 9.600; G 6; C 9.600.
B: 48 000 / 6000 = 8 → 8.000; G 10; C 10.000. C: 33 × 22 × 11 = 7986; × 2 = 15 972 / 4000 = 3.993; G 3; C 3.993.
`not` sütunu denetlenmez.

## dimensions-positive
bölen sabit 0.00000001, adet 1, `decimals` 2. (0.00000001, 1, 1) → 10^-8 / 10^-8 = 1 → 1.00.
(0.00000001, 0.00000001, 0.00000001) → 10^-24 / 10^-8 = 10^-16 → 0.00. (0.00000005, 1, 0.1) → 5 × 10^-9 / 10^-8 =
0.5 → 0.50. Yükseklik `0`, boy `-0` → INVALID_INPUT.

## quantity-min
50 × 40 × 25 = 50 000 / 5000 = 10 koli başına, `decimals` 2: adet 1 → 10.00; `1.0` → 10.00; `3.0` → 30.00;
`0001` → 10.00. Adet `0`, `1.5` → INVALID_INPUT.

## divisor-positive
60 × 40 × 40 = 96 000, `decimals` 2: / 5000 = 19.2 → 19.20; / 0.00000001 = 9 600 000 000 000 → 9600000000000.00;
/ 1 → 96000.00; / 6000.5 = 192 000 / 12 001 = 15.99866… → 16.00. Sabit `0`, hücre `-0` → INVALID_INPUT.

## actual-weight-positive
10 × 10 × 10 / 5000 = 0.2, `decimals` 8. G 0.00000001 → C 0.20000000; G 0.2 → C 0.20000000 (eşit);
G 0.20000001 → C 0.20000001. Gerçek ağırlık `0`, `` → INVALID_INPUT.

## decimals-range
`decimals` 0, bölen sütundan: (25, 20, 5) / 5000 = 0.5 → 1; 1.49999999 / 1 → 1; 2.5 / 1 → 3; 7 / 2 = 3.5 → 4.
`decimals` 8, gerçek ağırlıkla: 1 / 3 = 0.333… → V 0.33333333, G 0.1 → C 0.33333333; 1 / 6 = 0.1666… → V 0.16666667,
G 0.16666667 > V → C 0.16666667; 2 / 3 = 0.666… → V 0.66666667, G 1 → C 1.00000000.
`decimals` 9 → INVALID_INPUT.

## integer-digits-max
boy 99999999999999999999999999999999.994, en 1, yükseklik 1, bölen 1, `decimals` 2 →
99999999999999999999999999999999.99. boy …99.995 → yuvarlamayla 10^32 → INVALID_INPUT. V = 1 × 1 × 1 / 5000 küçükken gerçek ağırlık 32 dokuz, adet 2 → G = C 33 basamak →
INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı ölçü ve bölen dimensions-positive ve divisor-positive vektörlerinde kesin işlendi. Yükseklik
`10.000000001` → INVALID_INPUT.

## no-rows
Gerçek ağırlıksız: columns + `volumetric_kg`; gerçek ağırlıkla: columns + `volumetric_kg`, `chargeable_kg`; rows [].
Satırsızken bölen sabiti `0` → INVALID_INPUT.

## reserved-names
Gerçek ağırlık yok, tabloda `chargeable_kg` (boş hücre) var: 1000 / 5000 = 0.2 → 0.20; `chargeable_kg` aynen
taşınır, `volumetric_kg` en sona eklenir. Tabloda `volumetric_kg` var → INVALID_INPUT. Gerçek ağırlık verilmişken
tabloda `chargeable_kg` var → INVALID_INPUT.

## half-up-tie
`decimals` 2: 50.25 × 10 × 10 / 5000 = 1.005 → 1.01; 62.5 × 10 × 1 / 5000 = 0.125 → 0.13; 133.75 × 10 × 10 / 5000 =
2.675 → 2.68.

## quantity-times-actual
30 × 20 × 10 = 6000, bölen 5000, `decimals` 1. adet 3, koli 2.5 → V 3.6, G 7.5 → C 7.5. adet 4, koli 1 → V 4.8,
G 4 → C 4.8. adet 10, koli 1.2 → V 12, G 12 → 12.0 ve 12.0 (chargeable-equal).

## zero-after-rounding
bölen 5000, `decimals` 0. (1, 1, 1) → V 0.0002 → 0; G 0.0001 → C 0.0002 → 0. (10, 10, 24) → V 0.48 → 0; G 0.4 →
C 0.48 → 0. Aynı ölçü, G 0.49999999 → C 0.49999999 → 0.

## fixed-fraction-digits
Örnek 2 tablosu `decimals` 4: 160 → 160.0000; 5.46 → 5.4600; 0.5 → 0.5000.

## decimal-forms
`060.0` × `40.00` × `0040` × `01` / `05000.0` = 19.2 → 19.20; G `012.50` → C 19.20.

## independent-rows
Örnek 1 K1 iki kez ve K2: [19.20, 19.20], [19.20, 19.20], [3.60, 7.50]. `sevk` sütunundaki `` aynen taşınır.

## exact-names
Boy sütunu `" "`, yükseklik `H`; `Yuk` adı geçmeyen sütun (`abc`). 60 × 40 × 40 / 5000 = 19.2 → `decimals` 1 → 19.2.
`length_column` `Boy` iken tabloda yalnız `boy` → INVALID_INPUT.

## Geçersiz girdiler (sözleşme)
Boy ve en aynı sütun; sabit sayı (metin değil); eksik `decimals`; fazla alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, boy, en, yuk, adet, bolen, ondalik, gercek=None):
    girdi = {"table": tablo, "length_column": boy, "width_column": en, "height_column": yuk, "quantity": adet,
             "divisor": bolen, "decimals": ondalik}
    if gercek is not None:
        girdi["actual_weight_column"] = gercek
    return girdi


SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, *sutunlar: [s + list(r) for s, r in zip(satirlar, zip(*sutunlar))]  # noqa: E731
N = "9" * 32
LWH = ["L", "W", "H"]
V = "volumetric_kg"
C = "chargeable_kg"
# L, W, H sütunları; adet sabit 1; bölen sabit
U = lambda satirlar, bolen, ondalik: B(T(LWH, satirlar), "L", "W", "H", SAB("1"), SAB(bolen), ondalik)  # noqa: E731
# L, W, H, kg sütunları; adet sabit 1; bölen sabit
UG = lambda satirlar, bolen, ondalik: B(T(LWH + ["kg"], satirlar), "L", "W", "H", SAB("1"), SAB(bolen),  # noqa: E731
                                        ondalik, "kg")
ORNEK1 = [["K1", "S1", "60", "40", "40", "1", "12.5"], ["K2", "S1", "30", "20", "10", "3", "2.5"],
          ["K3", "S2", "50.25", "10", "10", "1", "1"]]
ORNEK1_SUT = ["koli", "sevk", "boy", "en", "yuk", "adet", "kg"]
O1 = lambda satirlar, **k: B(T(ORNEK1_SUT, satirlar), "boy", "en", "yuk", SUT("adet"), SAB("5000"), 2,  # noqa: E731
                             "kg")
ORNEK2 = [["P1", "120", "80", "100", "6000"], ["P2", "45.5", "30", "20", "5000"], ["P3", "25", "20", "5", "5000"]]
O2 = lambda ondalik: B(T(["koli", "L", "W", "H", "bolen"], ORNEK2), "L", "W", "H", SAB("1"), SUT("bolen"),  # noqa: E731
                       ondalik)
BOLEN_SUT = [["A", "40", "30", "20", "5000", "3", ""], ["B", "40", "30", "20", "6000", "5", "x"],
             ["C", "33", "22", "11", "4000", "1.5", ""]]
INCE = [["0.00000001", "1", "1"], ["0.00000001", "0.00000001", "0.00000001"], ["0.00000005", "1", "0.1"]]
ADET = [["50", "40", "25", "1"], ["50", "40", "25", "1.0"], ["50", "40", "25", "3.0"], ["50", "40", "25", "0001"]]
BOLEN = [["60", "40", "40", "5000"], ["60", "40", "40", "0.00000001"], ["60", "40", "40", "1"],
         ["60", "40", "40", "6000.5"]]
GERCEK = [["10", "10", "10", "0.00000001"], ["10", "10", "10", "0.2"], ["10", "10", "10", "0.20000001"]]
SIFIR_ONDALIK = [["25", "20", "5", "5000"], ["1.49999999", "1", "1", "1"], ["2.5", "1", "1", "1"],
                 ["7", "1", "1", "2"]]
SEKIZ_ONDALIK = [["1", "1", "1", "3", "0.1"], ["1", "1", "1", "6", "0.16666667"], ["2", "1", "1", "3", "1"]]
YARI = [["50.25", "10", "10"], ["62.5", "10", "1"], ["133.75", "10", "10"]]
ADET_GERCEK = [["30", "20", "10", "3", "2.5"], ["30", "20", "10", "4", "1"], ["30", "20", "10", "10", "1.2"]]
SIFIR = [["1", "1", "1", "0.0001"], ["10", "10", "24", "0.4"], ["10", "10", "24", "0.49999999"]]
YAZIM = [["060.0", "40.00", "0040", "01", "012.50"]]
AYNI = [ORNEK1[0], ["K1", "", "60", "40", "40", "1", "12.5"], ORNEK1[1]]
LWHB = LWH + ["bolen"]
LWHN = LWH + ["n"]
VEKTORLER = [
    {"id": "actual-weight", "case": "typical", "covers": ["actual-weight", "half-up-tie", "quantity-times-actual"],
     "oracle": "actual-weight", "input": O1(ORNEK1),
     "expected": SONUC(ORNEK1_SUT + [V, C], EK(ORNEK1, ["19.20", "3.60", "1.01"], ["19.20", "7.50", "1.01"]))},
    {"id": "volumetric-only", "case": "typical", "covers": ["half-up-tie", "volumetric-only"],
     "oracle": "volumetric-only", "input": O2(0),
     "expected": SONUC(["koli", "L", "W", "H", "bolen", V], EK(ORNEK2, ["160", "5", "1"]))},
    {"id": "divisor-column-actual", "case": "typical", "covers": ["divisor-column-actual", "unreferenced-cells"],
     "oracle": "divisor-column-actual",
     "input": B(T(["koli", "L", "W", "H", "bolen", "kg", "not"], BOLEN_SUT), "L", "W", "H", SAB("2"), SUT("bolen"),
                3, "kg"),
     "expected": SONUC(["koli", "L", "W", "H", "bolen", "kg", "not", V, C],
                       EK(BOLEN_SUT, ["9.600", "8.000", "3.993"], ["9.600", "10.000", "3.993"]))},
    # sınırlar
    {"id": "dimensions-tiny", "case": "boundary",
     "covers": ["dimensions-positive", "divisor-positive", "fraction-digits-max"], "oracle": "dimensions-positive",
     "input": U(INCE, "0.00000001", 2), "expected": SONUC(LWH + [V], EK(INCE, ["1.00", "0.00", "0.50"]))},
    {"id": "height-zero", "case": "invalid", "covers": ["dimensions-positive"], "oracle": "sozlesme",
     "input": U([["60", "40", "40"], ["60", "40", "0"]], "5000", 2)},
    {"id": "length-negative-zero", "case": "invalid", "covers": ["dimensions-positive"], "oracle": "sozlesme",
     "input": U([["-0", "40", "40"]], "5000", 2)},
    {"id": "quantity-min", "case": "boundary", "covers": ["quantity-min"], "oracle": "quantity-min",
     "input": B(T(LWHN, ADET), "L", "W", "H", SUT("n"), SAB("5000"), 2),
     "expected": SONUC(LWHN + [V], EK(ADET, ["10.00", "10.00", "30.00", "10.00"]))},
    {"id": "quantity-zero", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": B(T(LWHN, [["50", "40", "25", "0"]]), "L", "W", "H", SUT("n"), SAB("5000"), 2)},
    {"id": "quantity-fraction", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": O1([["K1", "S1", "60", "40", "40", "1.5", "12.5"]] + ORNEK1[1:])},
    {"id": "divisor-bounds", "case": "boundary", "covers": ["divisor-positive"], "oracle": "divisor-positive",
     "input": B(T(LWHB, BOLEN), "L", "W", "H", SAB("1"), SUT("bolen"), 2),
     "expected": SONUC(LWHB + [V], EK(BOLEN, ["19.20", "9600000000000.00", "96000.00", "16.00"]))},
    {"id": "divisor-zero", "case": "invalid", "covers": ["divisor-positive"], "oracle": "sozlesme",
     "input": O1(ORNEK1) | {"divisor": SAB("0")}},
    {"id": "divisor-negative-zero-cell", "case": "invalid", "covers": ["divisor-positive"], "oracle": "sozlesme",
     "input": B(T(LWHB, [["60", "40", "40", "5000"], ["60", "40", "40", "-0"]]), "L", "W", "H", SAB("1"),
                SUT("bolen"), 2)},
    {"id": "actual-weight-bounds", "case": "boundary", "covers": ["actual-weight-positive", "chargeable-equal"],
     "oracle": "actual-weight-positive", "input": UG(GERCEK, "5000", 8),
     "expected": SONUC(LWH + ["kg", V, C], EK(GERCEK, ["0.20000000"] * 3,
                                              ["0.20000000", "0.20000000", "0.20000001"]))},
    {"id": "actual-weight-zero", "case": "invalid", "covers": ["actual-weight-positive"], "oracle": "sozlesme",
     "input": O1([ORNEK1[0], ["K2", "S1", "30", "20", "10", "3", "0"], ORNEK1[2]])},
    {"id": "actual-weight-empty", "case": "invalid", "covers": ["actual-weight-positive"], "oracle": "sozlesme",
     "input": O1([ORNEK1[0], ["K2", "S1", "30", "20", "10", "3", ""], ORNEK1[2]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(LWHB, SIFIR_ONDALIK), "L", "W", "H", SAB("1"), SUT("bolen"), 0),
     "expected": SONUC(LWHB + [V], EK(SIFIR_ONDALIK, ["1", "1", "3", "4"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(LWHB + ["kg"], SEKIZ_ONDALIK), "L", "W", "H", SAB("1"), SUT("bolen"), 8, "kg"),
     "expected": SONUC(LWHB + ["kg", V, C], EK(SEKIZ_ONDALIK, ["0.33333333", "0.16666667", "0.66666667"],
                                                ["0.33333333", "0.16666667", "1.00000000"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": U([["60", "40", "40"]], "5000", 9)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": U([[N + ".994", "1", "1"]], "1", 2), "expected": SONUC(LWH + [V], [[N + ".994", "1", "1", N + ".99"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": U([[N + ".995", "1", "1"]], "1", 2)},
    {"id": "integer-digits-over-chargeable", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": B(T(LWH + ["kg"], [["1", "1", "1", N]]), "L", "W", "H", SAB("2"), SAB("5000"), 2, "kg")},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": U([["60", "40", "10.000000001"]], "5000", 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": U([], "5000", 2), "expected": SONUC(LWH + [V], [])},
    {"id": "no-rows-actual", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(LWH + ["n", "kg"], []), "L", "W", "H", SUT("n"), SAB("6000"), 2, "kg"),
     "expected": SONUC(LWH + ["n", "kg", V, C], [])},
    {"id": "no-rows-zero-divisor", "case": "invalid", "covers": ["divisor-positive", "no-rows"],
     "oracle": "sozlesme", "input": U([], "0", 2)},
    {"id": "chargeable-name-passthrough", "case": "boundary", "covers": ["reserved-names"],
     "oracle": "reserved-names",
     "input": B(T(LWH + [C], [["10", "10", "10", ""]]), "L", "W", "H", SAB("1"), SAB("5000"), 2),
     "expected": SONUC(LWH + [C, V], [["10", "10", "10", "", "0.20"]])},
    {"id": "volumetric-name-exists", "case": "invalid", "covers": ["reserved-names"], "oracle": "sozlesme",
     "input": B(T(LWH + [V], [["10", "10", "10", ""]]), "L", "W", "H", SAB("1"), SAB("5000"), 2)},
    {"id": "chargeable-name-exists-with-actual", "case": "invalid", "covers": ["reserved-names"],
     "oracle": "sozlesme",
     "input": B(T(LWH + ["kg", C], [["10", "10", "10", "1", ""]]), "L", "W", "H", SAB("1"), SAB("5000"), 2, "kg")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": U(YARI, "5000", 2), "expected": SONUC(LWH + [V], EK(YARI, ["1.01", "0.13", "2.68"]))},
    {"id": "quantity-times-actual", "case": "edge", "covers": ["chargeable-equal", "quantity-times-actual"],
     "oracle": "quantity-times-actual",
     "input": B(T(LWHN + ["kg"], ADET_GERCEK), "L", "W", "H", SUT("n"), SAB("5000"), 1, "kg"),
     "expected": SONUC(LWHN + ["kg", V, C], EK(ADET_GERCEK, ["3.6", "4.8", "12.0"], ["7.5", "4.8", "12.0"]))},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["zero-after-rounding"],
     "oracle": "zero-after-rounding", "input": UG(SIFIR, "5000", 0),
     "expected": SONUC(LWH + ["kg", V, C], EK(SIFIR, ["0", "0", "0"], ["0", "0", "0"]))},
    {"id": "fixed-fraction-digits", "case": "edge", "covers": ["fixed-fraction-digits"],
     "oracle": "fixed-fraction-digits", "input": O2(4),
     "expected": SONUC(["koli", "L", "W", "H", "bolen", V], EK(ORNEK2, ["160.0000", "5.4600", "0.5000"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(LWHN + ["kg"], YAZIM), "L", "W", "H", SUT("n"), SAB("05000.0"), 2, "kg"),
     "expected": SONUC(LWHN + ["kg", V, C], EK(YAZIM, ["19.20"], ["19.20"]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows", "unreferenced-cells"],
     "oracle": "independent-rows", "input": O1(AYNI),
     "expected": SONUC(ORNEK1_SUT + [V, C], EK(AYNI, ["19.20", "19.20", "3.60"], ["19.20", "19.20", "7.50"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unreferenced-cells"], "oracle": "exact-names",
     "input": B(T([" ", "W", "H", "Yuk"], [["60", "40", "40", "abc"]]), " ", "W", "H", SAB("1"), SAB("5000"), 1),
     "expected": SONUC([" ", "W", "H", "Yuk", V], [["60", "40", "40", "abc", "19.2"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["boy", "en", "yuk"], [["60", "40", "40"]]), "Boy", "en", "yuk", SAB("1"), SAB("5000"), 2)},
    # önkoşullar ve şema
    {"id": "same-source-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["s", "H"], [["40", "40"]]), "s", "s", "H", SAB("1"), SAB("5000"), 2)},
    {"id": "constant-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": O1(ORNEK1) | {"divisor": {"constant": 5000}}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in U([["60", "40", "40"]], "5000", 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": U([["60", "40", "40"]], "5000", 2) | {"min_weight": "1"}},
]
