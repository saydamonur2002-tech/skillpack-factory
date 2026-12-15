from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "forest-carbon-stock"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute live biomass carbon stock per row as C = V x D x BEF x (1 + R) x CF in exact fractions, "
            "round half-up and append it as carbon_t to the shared table.")
GOVDE = (
    "Her satırda gövde hacmi V (m³), odun yoğunluğu D (t kuru madde / m³), biyokütle genişletme çarpanı BEF, "
    "kök/gövde oranı R ve karbon oranı CF'den (t C / t kuru madde, kesir) canlı biyokütle karbon stokunu "
    "C = V × D × BEF × (1 + R) × CF (t C) hesaplar ve sabit adlı `carbon_t` sütunu olarak tablonun sonuna ekler. "
    "Kaynak: IPCC GPG-LULUCF (2003) Bölüm 3.2 ve 2006 IPCC Guidelines Cilt 4'teki genel denklem; IPCC varsayılan "
    "değer tabloları gömülmez, D, BEF, R ve CF her satırda sütun olarak gelir.\n\n"
    "Girdi: `table`, `volume_column`, `density_column`, `bef_column`, `root_shoot_column`, "
    "`carbon_fraction_column` (beşi tabloda var ve birbirinden farklı) ve `decimals` (0–8 JSON tam sayısı); altı "
    "alan zorunlu, başka alan yok.\n\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). V ≥ 0; D > 0; "
    "BEF > 0; R ≥ 0; 0 < CF ≤ 1. Üst sınır yalnız CF için vardır. Birim dönüşümü yapılmaz (CF `47` geçersizdir).\n"
    "- Hesap yolu bağlayıcıdır: kayan nokta yasak; hücreler kesin kesre çevrilir, beş çarpan kesin çarpılır (ara "
    "yuvarlama yok), sonuç yalnız sonda `decimals` kesir basamağına `half_up` ile (tam yarıda yukarı) yuvarlanır.\n"
    "- Her zaman tam `decimals` kesir basamağı yazılır (`decimals` 0 ise nokta yok); C = 0 ya da sıfıra yuvarlanan "
    "sonuç `0`, `0.00` gibi yazılır; `-0` ve üslü biçim yazılmaz.\n"
    "- Yuvarlanmış C'nin tam kısmı 32 basamağı aşarsa (≥ 10^32, yuvarlamayla ulaşma dahil) girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `carbon_t`; satır sayısı ve sırası değişmez; satırlar "
    "bağımsızdır. Satırsız tablo: yalnız `carbon_t` adı eklenir.\n\n"
    "Önkoşullar: `carbon_t` tabloda yoktur (birebir dizgi); ad eşleşmesi birebir dizgi eşitliğidir; her satır "
    "başlık genişliğindedir; adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün "
    "girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "volume_column", "density_column", "bef_column", "root_shoot_column",
                 "carbon_fraction_column", "decimals"],
    "description": "Bölme tablosu, hacim, yoğunluk, BEF, kök/gövde oranı ve karbon oranı sütunlarının adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "volume_column": SUTUN_ADI, "density_column": SUTUN_ADI, "bef_column": SUTUN_ADI,
        "root_shoot_column": SUTUN_ADI, "carbon_fraction_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["bcef-unit-density", "stand-rows"]
SINIRLAR = ["bef-positive", "carbon-fraction-range", "decimals-range", "density-positive", "integer-digits-max",
            "no-rows", "root-shoot-nonnegative", "volume-nonnegative"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-name-match", "exact-product", "half-up-tie",
         "negative-zero", "rounds-to-zero"]
KAPSAM = {
    "stand-rows": "Bölme satırları: V, D, BEF, R, CF sütunlardan; tür sütunu denetlenmez ve aynen taşınır.",
    "bcef-unit-density": "BCEF biçimi D = 1 ve BEF = BCEF verilerek aynı denklemle alınır.",
    "volume-nonnegative": "V `0`, `-0` ve `0.00000001` geçerli (C = 0 `0.00000000` yazılır); `-0.00000001` "
                          "INVALID_INPUT.",
    "density-positive": "D = 0.00000001 geçerli; `0` ve `-0` INVALID_INPUT.",
    "bef-positive": "BEF = 0.00000001 ve BEF < 1 (0.8) geçerli; `0` INVALID_INPUT.",
    "root-shoot-nonnegative": "R `0`, `-0` ve `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "carbon-fraction-range": "CF `1`, `1.00000000` ve `0.00000001` geçerli; `1.00000001`, `0` ve `-0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı C geçerli (99999999900000000000000000000000, 32 dokuz.99999999); "
                          "C = 10^32 ve yuvarlamayla 10^32'ye ulaşma INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `carbon_t` eklenir; `decimals` 9, olmayan sütun ve var olan `carbon_t` yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarılar yukarı: 94.705 → 94.71, 0.125 → 0.13, 0.225 → 0.23, 2.5 → 3, 0.5 → 1; "
                   "0.12499999 → 0.12, 0.12500001 → 0.13.",
    "exact-product": "Kesin çarpım 50 basamağı aşar ve yarının 2E-24 altındadır: `...0.00000000`; 50 basamaklı "
                     "Decimal çarpma tam yarı görüp `...0.00000001` verirdi.",
    "negative-zero": "V ve R için `-0` sıfır gibi hesaplanır; sonuç `0.00000000`/`6.00000000`, hücre `-0` kalır.",
    "rounds-to-zero": "Sıfıra yuvarlanan pozitif stok (1E-32, 0.0817 `decimals` 0) `0.00000000` ve `0` yazılır.",
    "equal-decimal-forms": "`0250.0`, `0.50`, `1.30`, `0.240`, `0.4700` sayısal değeriyle hesaplanır; hücreler "
                           "aynen kalır.",
    "exact-name-match": "Yalnız boşluk adı ` `, `bef` ile `BEF` ve `v` ayrı sütunlardır; `Carbon_t` sütunu engel "
                        "değildir; adı geçmeyen sütunlar denetlenmez.",
    "duplicate-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır.",
}
ORNEK_GECERLI = "stand-rows"
ORNEK_GECERSIZ = "carbon-fraction-over"
OGRETI = ("Karbon stoku gövde hacminden zincirle bulunur: hacim × yoğunluk gövde biyokütlesini, × BEF yer üstü "
          "biyokütleyi, × (1 + R) toplam canlı biyokütleyi, × CF karbonu verir. Beş çarpan kesin kesirle çarpılır; "
          "yuvarlama yalnız sonda bir kez ve `half_up` ile yapılır. Tür değerleri beceriye gömülmez, her satırda "
          "sütun olarak gelir.")
KAYNAK = ("Denklem: IPCC Good Practice Guidance for LULUCF (2003) Bölüm 3.2 ve 2006 IPCC Guidelines for National "
          "Greenhouse Gas Inventories, Cilt 4, Bölüm 2 ve 4'teki genel denklem (genel bilgi); değer tabloları "
          "kullanılmadı, vektörlerdeki değerler gösterim amaçlıdır. Beklenen stoklar beceri koşusundan önce elle "
          "ara çarpımlarla hesaplandı ve yalnız aritmetik denetimi için ayrı, küçük bir `fractions.Fraction` "
          "hesabıyla kesin değer ve yarıya uzaklık karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: C = V × D × BEF × (1 + R) × CF kesin (ara yuvarlama yok), sonra `decimals` basamağına `half_up`
(tam yarıda yukarı; C ≥ 0). Ara çarpımlar soldan sağa yazıldı; işlem sırası kesin çarpımda sonucu değiştirmez.

Varsayımlar ve notlar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ancak vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- Girdide yinelenen anahtar standart §5.2 gereği INVALID_JSON'dur; nesne vektörü olarak yazılamadığından vektör yok.

## stand-rows
decimals 2. K1: 180 × 0.45 = 81; × 1.2 = 97.2; × 1.25 = 121.5; × 0.5 = 60.75 → 60.75.
K2: 95.5 × 0.38 = 36.29; × 1.35 = 48.9915; × 1.29 = 63.199035; × 0.47 = 29.70354645 → 29.70.
K3: 312.8 × 0.52 = 162.656; × 1.18 = 191.93408; × 1.22 = 234.1595776; × 0.48 = 112.396597248 → 112.40.
`tur` sütunu (`kayin`, ``, `cam`) denetlenmez, taşınır.

## bcef-unit-density
decimals 1, D = 1, BEF sütununda BCEF. S1: 200 × 1 × 0.65 = 130; × 1.2 = 156; × 0.47 = 73.32 → 73.3.
S2: 48.25 × 0.72 = 34.74; × 1.28 = 44.4672; × 0.5 = 22.2336 → 22.2. S3: 1 × 1.05 = 1.05; × 1.35 = 1.4175;
× 0.49 = 0.694575 → 0.7.

## contract-example-two
Sözleşmenin Örnek 2'si, decimals 0: N1 10 × 0.6 = 6 → 6; N2 3 × 0.55 × 1.4 × 1.3 × 0.48 = 1.44144 → 1;
N3 5 × 0.5 = 2.5 → 3 (tam yarı); N4 0.3 × 0.35 × 1.25 × 1.27 × 0.49 = 0.081676875 → 0.

## volume-nonnegative
decimals 8, D = BEF = CF = 1, R = 0: V 0 → 0.00000000; V -0 → 0.00000000; V 0.00000001 → 0.00000001.
V `-0.00000001` → INVALID_INPUT.

## density-positive
decimals 2: 100000000 × 0.00000001 × 1 × 1 × 1 = 1 → 1.00. D `0` ve `-0` → INVALID_INPUT.

## bef-positive
decimals 8: 40 × 0.5 × 0.8 × 1.2 × 0.5 = 9.6 → 9.60000000; 40 × 0.5 × 0.00000001 × 1.2 × 0.5 = 0.00000012 →
0.00000012. BEF `0` → INVALID_INPUT.

## root-shoot-nonnegative
decimals 8, V 10, D 0.6, BEF 1, CF 1: R 0 → 6 → 6.00000000; R -0 → 6.00000000; R 0.00000001 → 6 × 1.00000001
= 6.00000006 → 6.00000006. R `-0.00000001` → INVALID_INPUT.

## carbon-fraction-range
decimals 8, V 10, D 0.5, BEF 1.2, R 0.25 (10 × 0.5 × 1.2 × 1.25 = 7.5): CF 1 → 7.50000000; CF 1.00000000 →
7.50000000; CF 0.00000001 → 0.000000075 (tam yarı) → 0.00000008. CF `1.00000001`, `0`, `-0` → INVALID_INPUT.

## decimals-range
decimals 0: 5 × 0.5 = 2.5 → 3; 9 × 0.5 = 4.5 → 5; 1 × 0.5 = 0.5 → 1; 0.081676875 → 0. Nokta yazılmaz.
decimals 8: 95.5 satırı 29.70354645 → 29.70354645 (kesin, 8 basamak); 0.00000001 × 0.00000001 × 0.00000001 × 1
× 0.00000001 = 1E-32 → 0.00000000. decimals 9, -1 ve `"2"` → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). decimals 0: 10^31 × 9.99999999 = 99999999900000000000000000000000
(32 basamak) → geçerli; N × 1 → N. decimals 8: N.99999999 → N.99999999.
10^31 × 10 = 10^32 → INVALID_INPUT. N.99999999 decimals 0 → yuvarlamayla 10^32 → INVALID_INPUT.

## no-rows
columns [bolme, V, D, BEF, R, CF], rows [] → columns + [carbon_t], rows []. Satırsızken decimals 9, tabloda
olmayan `bef_column` ve tabloda var olan `carbon_t` → INVALID_INPUT.

## half-up-tie
decimals 2: 250 × 0.5 × 1.3 × 1.24 × 0.47 = 94.705 (18941/200) → 94.71; 0.25 × 0.5 = 0.125 → 0.13;
1 × 0.5 × 0.5 × 1.5 × 0.6 = 0.225 → 0.23; 0.12499999 → 0.12; 0.12500001 → 0.13 (`half_even` ilk üçte 94.70,
0.12, 0.22 verirdi).

## exact-product
decimals 8. V = 10^18 + 0.50000001, D = 10^18 + 0.49999999, BEF 0.00000002, R 0, CF 1.
V × D = (10^18 + 0.5)² − 0.00000001² = 10^36 + 10^18 + 0.25 − 10^-16 (53 anlamlı basamak).
× 0.00000002 = 2·10^28 + 2·10^10 + 0.000000005 − 2·10^-24 =
20000000000000000020000000000.000000004999999999999999998 → yarının altında → 20000000000000000020000000000.00000000.
(50 basamaklı Decimal çarpma V × D'yi ...0.2500000000000'a yuvarlar, sonuç tam yarı olur ve `half_up`
...0.00000001 verir; sözleşme kesin kesir ister.)

## negative-zero
V `-0` ve R `-0` sıfır gibi hesaplanır (volume-nonnegative ve root-shoot-nonnegative vektörleri); `-0.00000000`
yazılmaz. Hücreler `-0` kalır.

## rounds-to-zero
decimals 8'de 1E-32 → 0.00000000; decimals 0'da 0.081676875 → 0.

## equal-decimal-forms
decimals 2. `0250.0`, `0.50`, `1.30`, `0.240`, `0.4700` → 250 × 0.5 × 1.3 × 1.24 × 0.47 = 94.705 → 94.71;
`250`, `0.5`, `1.3`, `0.24`, `0.47` → 94.71. Hücreler olduğu gibi kalır.

## exact-name-match
Sütunlar `v`, ` `, `D`, `bef`, `BEF`, `R`, `CF`, `Carbon_t`; volume ` `, density `D`, bef `bef`, root `R`, cf `CF`.
decimals 2. 250 × 0.5 × 1.3 × 1.24 × 0.47 = 94.705 → 94.71; 10 × 0.6 × 1 × 1 × 1 = 6 → 6.00. `v` (`x`, ``),
`BEF` (`abc`, ``) ve `Carbon_t` (`?`, ``) denetlenmez; `Carbon_t` varken `carbon_t` eklenir. bef_column `BEF`
seçilirse `abc` → INVALID_INPUT.

## duplicate-rows
decimals 2. B1 (250, 0.5, 1.3, 0.24, 0.47) iki kez → 94.71, 94.71; B3 (120.5, 0.42, 1.15, 0.2, 0.5):
120.5 × 0.42 = 50.61; × 1.15 = 58.2015; × 1.2 = 69.8418; × 0.5 = 34.9209 → 34.92.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C6 = ["bolme", "V", "D", "BEF", "R", "CF"]
N = "9" * 32
E31 = "1" + "0" * 31


def G(satirlar, ondalik, sutunlar=C6, v="V", d="D", b="BEF", r="R", cf="CF"):
    return {"table": T(sutunlar, satirlar), "volume_column": v, "density_column": d, "bef_column": b,
            "root_shoot_column": r, "carbon_fraction_column": cf, "decimals": ondalik}


def S(satirlar, sonuclar, sutunlar=C6):
    return {"table": T(sutunlar + ["carbon_t"], [s + [c] for s, c in zip(satirlar, sonuclar)])}


def R(*hucreler):
    return [[f"P{i + 1}", *h] for i, h in enumerate(hucreler)]


def BOZ(v="250", d="0.5", b="1.3", r="0.24", cf="0.47", ondalik=2):
    return G([["B1", "120.5", "0.42", "1.15", "0.2", "0.5"], ["B2", v, d, b, r, cf]], ondalik)


CT = ["bolme", "tur", "V", "D", "BEF", "R", "CF"]
TIP1 = [["K1", "kayin", "180", "0.45", "1.2", "0.25", "0.5"], ["K2", "", "95.5", "0.38", "1.35", "0.29", "0.47"],
        ["K3", "cam", "312.8", "0.52", "1.18", "0.22", "0.48"]]
CB = ["no", "hacim", "yog", "bcef", "kok", "cf"]
TIP2 = [["S1", "200", "1", "0.65", "0.2", "0.47"], ["S2", "48.25", "1", "0.72", "0.28", "0.5"],
        ["S3", "1", "1", "1.05", "0.35", "0.49"]]
CO = ["no", "tur", "hacim", "yogunluk", "bef", "kok", "cf"]
ORN2 = [["N1", "", "10", "0.6", "1", "0", "1"], ["N2", "kayin", "3", "0.55", "1.4", "0.3", "0.48"],
        ["N3", "x", "5", "0.5", "1", "0", "1"], ["N4", "cam", "0.3", "0.35", "1.25", "0.27", "0.49"]]
HAC = R(["0", "1", "1", "0", "1"], ["-0", "1", "1", "0", "1"], ["0.00000001", "1", "1", "0", "1"])
YOG = R(["100000000", "0.00000001", "1", "0", "1"])
BEFS = R(["40", "0.5", "0.8", "0.2", "0.5"], ["40", "0.5", "0.00000001", "0.2", "0.5"])
KOK = R(["10", "0.6", "1", "0", "1"], ["10", "0.6", "1", "-0", "1"], ["10", "0.6", "1", "0.00000001", "1"])
CFS = R(["10", "0.5", "1.2", "0.25", "1"], ["10", "0.5", "1.2", "0.25", "1.00000000"],
        ["10", "0.5", "1.2", "0.25", "0.00000001"])
OND0 = R(["5", "0.5", "1", "0", "1"], ["9", "0.5", "1", "0", "1"], ["1", "0.5", "1", "0", "1"],
         ["0.3", "0.35", "1.25", "0.27", "0.49"])
OND8 = R(["95.5", "0.38", "1.35", "0.29", "0.47"],
         ["0.00000001", "0.00000001", "0.00000001", "0", "0.00000001"])
TAM = R([E31, "9.99999999", "1", "0", "1"], [N, "1", "1", "0", "1"])
TAMK = R([N + ".99999999", "1", "1", "0", "1"])
YARI = R(["250", "0.5", "1.3", "0.24", "0.47"], ["0.25", "0.5", "1", "0", "1"], ["1", "0.5", "0.5", "0.5", "0.6"],
         ["0.12499999", "1", "1", "0", "1"], ["0.12500001", "1", "1", "0", "1"])
KESIN = R(["1000000000000000000.50000001", "1000000000000000000.49999999", "0.00000002", "0", "1"])
ESIT = R(["0250.0", "0.50", "1.30", "0.240", "0.4700"], ["250", "0.5", "1.3", "0.24", "0.47"])
CAD = ["v", " ", "D", "bef", "BEF", "R", "CF", "Carbon_t"]
AD_SAT = [["x", "250", "0.5", "1.3", "abc", "0.24", "0.47", "?"], ["", "10", "0.6", "1", "", "0", "1", ""]]
YIN = [["B1", "250", "0.5", "1.3", "0.24", "0.47"], ["B1", "250", "0.5", "1.3", "0.24", "0.47"],
       ["B3", "120.5", "0.42", "1.15", "0.2", "0.5"]]
ADLAR = dict(v="hacim", d="yogunluk", b="bef", r="kok", cf="cf")

VEKTORLER = [
    {"id": "stand-rows", "case": "typical", "covers": ["stand-rows"], "oracle": "stand-rows",
     "input": G(TIP1, 2, CT), "expected": S(TIP1, ["60.75", "29.70", "112.40"], CT)},
    {"id": "bcef-unit-density", "case": "typical", "covers": ["bcef-unit-density"], "oracle": "bcef-unit-density",
     "input": G(TIP2, 1, CB, "hacim", "yog", "bcef", "kok", "cf"), "expected": S(TIP2, ["73.3", "22.2", "0.7"], CB)},
    {"id": "contract-example-two", "case": "typical",
     "covers": ["carbon-fraction-range", "half-up-tie", "rounds-to-zero", "stand-rows"],
     "oracle": "contract-example-two", "input": G(ORN2, 0, CO, **ADLAR), "expected": S(ORN2, ["6", "1", "3", "0"], CO)},
    # sınırlar
    {"id": "volume-zero-and-min", "case": "boundary", "covers": ["negative-zero", "volume-nonnegative"],
     "oracle": "volume-nonnegative", "input": G(HAC, 8),
     "expected": S(HAC, ["0.00000000", "0.00000000", "0.00000001"])},
    {"id": "volume-negative", "case": "invalid", "covers": ["volume-nonnegative"], "oracle": "sozlesme",
     "input": BOZ(v="-0.00000001")},
    {"id": "density-min", "case": "boundary", "covers": ["density-positive"], "oracle": "density-positive",
     "input": G(YOG, 2), "expected": S(YOG, ["1.00"])},
    {"id": "density-zero", "case": "invalid", "covers": ["density-positive"], "oracle": "sozlesme",
     "input": BOZ(d="0")},
    {"id": "density-negative-zero", "case": "invalid", "covers": ["density-positive"], "oracle": "sozlesme",
     "input": BOZ(d="-0")},
    {"id": "bef-min-and-below-one", "case": "boundary", "covers": ["bef-positive"], "oracle": "bef-positive",
     "input": G(BEFS, 8), "expected": S(BEFS, ["9.60000000", "0.00000012"])},
    {"id": "bef-zero", "case": "invalid", "covers": ["bef-positive"], "oracle": "sozlesme", "input": BOZ(b="0")},
    {"id": "root-shoot-zero-and-min", "case": "boundary", "covers": ["negative-zero", "root-shoot-nonnegative"],
     "oracle": "root-shoot-nonnegative", "input": G(KOK, 8),
     "expected": S(KOK, ["6.00000000", "6.00000000", "6.00000006"])},
    {"id": "root-shoot-negative", "case": "invalid", "covers": ["root-shoot-nonnegative"], "oracle": "sozlesme",
     "input": BOZ(r="-0.00000001")},
    {"id": "carbon-fraction-limits", "case": "boundary", "covers": ["carbon-fraction-range", "half-up-tie"],
     "oracle": "carbon-fraction-range", "input": G(CFS, 8),
     "expected": S(CFS, ["7.50000000", "7.50000000", "0.00000008"])},
    {"id": "carbon-fraction-over", "case": "invalid", "covers": ["carbon-fraction-range"], "oracle": "sozlesme",
     "input": BOZ(cf="1.00000001")},
    {"id": "carbon-fraction-zero", "case": "invalid", "covers": ["carbon-fraction-range"], "oracle": "sozlesme",
     "input": BOZ(cf="0")},
    {"id": "carbon-fraction-negative-zero", "case": "invalid", "covers": ["carbon-fraction-range"],
     "oracle": "sozlesme", "input": BOZ(cf="-0")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "rounds-to-zero"],
     "oracle": "decimals-range", "input": G(OND0, 0), "expected": S(OND0, ["3", "5", "1", "0"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "rounds-to-zero"],
     "oracle": "decimals-range", "input": G(OND8, 8), "expected": S(OND8, ["29.70354645", "0.00000000"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(OND8, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(OND8, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(OND8, "2")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(TAM, 0), "expected": S(TAM, ["99999999900000000000000000000000", N])},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(TAMK, 8), "expected": S(TAMK, [N + ".99999999"])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(R([E31, "10", "1", "0", "1"]), 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(TAMK, 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G([], 2), "expected": {"table": T(C6 + ["carbon_t"], [])}},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G([], 9)},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], 2, b="bef")},
    {"id": "no-rows-carbon-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], 2, C6 + ["carbon_t"])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(YARI, 2), "expected": S(YARI, ["94.71", "0.13", "0.23", "0.12", "0.13"])},
    {"id": "exact-product", "case": "edge", "covers": ["exact-product"], "oracle": "exact-product",
     "input": G(KESIN, 8), "expected": S(KESIN, ["20000000000000000020000000000.00000000"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": G(ESIT, 2), "expected": S(ESIT, ["94.71", "94.71"])},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match"], "oracle": "exact-name-match",
     "input": G(AD_SAT, 2, CAD, " ", "D", "bef", "R", "CF"), "expected": S(AD_SAT, ["94.71", "6.00"], CAD)},
    {"id": "exact-name-uppercase-bef", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": G(AD_SAT, 2, CAD, " ", "D", "BEF", "R", "CF")},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": G(YIN, 2), "expected": S(YIN, ["94.71", "94.71", "34.92"])},
    # önkoşullar ve şema
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme", "input": BOZ(d=" 0.5")},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": BOZ(cf="5e-1")},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme", "input": G(YIN, 2, d="CF")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**G(YIN, 2), "co2": True}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G(YIN, 2).items() if k != "decimals"}},
]
