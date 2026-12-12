from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pallet-load-count"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count identical cartons that fit on a pallet per row with a single-orientation grid, a height limit and "
            "a weight limit, exactly, and append orientation, per-layer, layer and limiting counts as new columns.")
GOVDE = (
    "Her satırda palet ve koli ölçüleriyle yükseklik ve ağırlık sınırlarından, tek yönlü ızgara yerleşimiyle "
    "palete sığan koli sayısını hesaplar ve sonucu yedi yeni sütun olarak en sona ekler. Kaynak: dikdörtgen taban "
    "üzerine eş dikdörtgen kutuların ızgara yerleşiminin geometrik tanımı; doğrulanmış bir kamu malı belge "
    "gösterilmemiştir.\n\n"
    "Girdi: `table` ve dokuz sütun adı alanı (`pallet_length_column`, `pallet_width_column`, "
    "`pallet_height_column`, `max_height_column`, `max_weight_column`, `carton_length_column`, "
    "`carton_width_column`, `carton_height_column`, `carton_weight_column`); dokuzu da zorunlu JSON dizgisidir, "
    "birbirinden farklıdır, başka alan yoktur.\n\n"
    "- Bir satır = bir palet ve bir koli tipi. Birimler mm ve kg; dönüşüm yok. Yinelenen satırlar ayrı ayrı "
    "hesaplanır.\n"
    "- Anlamlar: palet uzunluğu L, genişliği W, yüksekliği P; Hmaks zeminden yükün en üstüne izin verilen toplam "
    "yükseklik (palet dahil); Gmaks yalnız kolilerin toplam ağırlık sınırı; koli l, w, h, g.\n"
    "- Değer koşulları: L, W, l, w, h, g, Gmaks > 0; P ≥ 0; Hmaks ≥ P (Hmaks = P geçerlidir, kat 0).\n"
    "- Koli yüksekliği hep düşeydir. Düz n₁ = ⌊L/l⌋·⌊W/w⌋, döndürülmüş n₂ = ⌊L/w⌋·⌊W/l⌋; bütün koliler aynı "
    "yönde. `orientation`: n₁ ≥ n₂ ise `flat` (eşitlikte ve ikisi 0 iken de), n₂ > n₁ ise `rotated`; "
    "`cartons_per_layer` = max(n₁, n₂).\n"
    "- `layers` = ⌊(Hmaks − P)/h⌋; `count_by_height` = `cartons_per_layer`·`layers`; `count_by_weight` = "
    "⌊Gmaks/g⌋; `carton_count` = ikisinin küçüğü. `binding_limit`: yükseklik sayısı küçükse `height`, ağırlık "
    "sayısı küçükse `weight`, eşitse `equal`.\n"
    "- Optimum değildir: karışık yönlü desenler, katlar arası farklı desen, taşma, basma dayanımı ve istif "
    "kararlılığı hesaba katılmaz.\n"
    "- Hesap kesindir (kayan nokta yok); ⌊⌋ dışında yuvarlama yoktur. Altı sayısal sütun ondalıksız, işaretsiz, "
    "baştaki sıfırsız tam sayı metnidir. Yazılan herhangi bir sayı (ara sütunlar dahil) 32 tam basamağı aşarsa "
    "bütün girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri aynen, satır sırası aynen; sonuna `orientation`, `cartons_per_layer`, "
    "`layers`, `count_by_height`, `count_by_weight`, `carton_count`, `binding_limit`. Bu adlardan biri tabloda "
    "varsa girdi geçersizdir. Satırsız tablo: yalnız yedi ad eklenir.\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşleşir (kırpma yok); adı geçen sütunlar tabloda vardır; "
    "her satır başlık genişliğindedir; adı geçen sütunların hücreleri `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` desenine "
    "uyar (`-0` sıfırdır, `0400` 400'dür). Adı geçmeyen hücreler denetlenmez. Kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar.")
ALANLAR = ["pallet_length_column", "pallet_width_column", "pallet_height_column", "max_height_column",
           "max_weight_column", "carton_length_column", "carton_width_column", "carton_height_column",
           "carton_weight_column"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table"] + ALANLAR,
    "description": "Palet ve koli tablosu ile palet uzunluk/genişlik/yükseklik, azami yükseklik, azami ağırlık ve "
                   "koli uzunluk/genişlik/yükseklik/ağırlık sütunlarının adları.",
    "properties": {"table": TABLO, **{a: SUTUN_ADI for a in ALANLAR}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["flat-grid", "rotated-grid"]
SINIRLAR = ["cell-pattern", "integer-digits-max", "max-height-vs-pallet", "no-rows", "pallet-height-zero",
            "positive-values", "reserved-names", "weight-below-carton"]
UCLAR = ["binding-equal", "carton-does-not-fit", "decimal-forms", "duplicate-rows", "exact-floor", "exact-names",
         "orientation-tie", "pallet-axes-as-given", "tall-stack", "unreferenced-cells", "weight-partial-layer"]
KAPSAM = {
    "rotated-grid": "Sözleşme Örnek 1: 1200×800 palette 400×300 koli döndürülmüş 8'er; yükseklik ve ağırlık "
                    "bağlayan iki satır.",
    "flat-grid": "Düz yön kazanır: 600×400 (4 > 3), 300×200 (20 > 18), 400×250 (9 > 8); iki satırda yükseklik, "
                 "birinde ağırlık bağlar.",
    "max-height-vs-pallet": "Hmaks = P (kat 0) ve Hmaks − P = h (kat 1) geçerli; h'nin 0.00000001 altı kat 0; "
                            "Hmaks P'nin altında (100 ya da 143.99999999) INVALID_INPUT.",
    "pallet-height-zero": "P `0` ve `-0` geçerli (Hmaks 0 dahil); P `-0.00000001` INVALID_INPUT.",
    "positive-values": "0.00000001 palet uzunluğu, koli ağırlığı, azami ağırlık ve koli yüksekliği geçerli; "
                       "`0` ya da `-0` (L, w, Gmaks, g) INVALID_INPUT.",
    "weight-below-carton": "Gmaks g'nin 0.00000001 altında: ağırlıkla 0 koli; Gmaks = g: 1 koli.",
    "integer-digits-max": "32 basamaklı `cartons_per_layer`, `count_by_height`, `count_by_weight` geçerli; "
                          "yalnız `count_by_weight` ya da `cartons_per_layer` 33 basamak olursa INVALID_INPUT.",
    "cell-pattern": "32 tam ve 8 kesir basamaklı hücre geçerli; 33 tam, 9 kesir basamağı, boş hücre, virgül, baştaki "
                    "boşluk INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yedi ad eklenir; satırsızken de bilinmeyen sütun ya da ayrılmış ad "
               "INVALID_INPUT.",
    "reserved-names": "Tabloda `carton_count` ya da `orientation` sütunu INVALID_INPUT; `Orientation` ayrı addır.",
    "orientation-tie": "n₁ = n₂ (kare koli, 400×200) ve n₁ = n₂ = 0 iken `flat`.",
    "binding-equal": "Yükseklik ve ağırlık sayısı eşit (48 = 48) ya da ikisi de 0: `equal`.",
    "carton-does-not-fit": "Koli tabana iki yönde de sığmaz: kat başına 0, sonuç 0, `height`.",
    "weight-partial-layer": "Ağırlık bir katı bile doldurmaz (5 ve 7 < 8) ya da bir kat ve kısmi kat (9): sonuç "
                            "yalnız sayıdır.",
    "pallet-axes-as-given": "800×1200 palet ve 300×400 koli değerleri verildiği gibi kullanılır; düz yön kazanır.",
    "tall-stack": "h = 0.00000001: 165600000000 kat; çok büyük ara değerler kesin yazılır.",
    "exact-floor": "0.3/0.1, 0.6/0.2, 0.7/0.1 gibi bölümler kesin tam sayıdır (kayan noktada bir eksik çıkar).",
    "decimal-forms": "`1200.00`, `0800`, `-0`, `-0.0`, `250.00000000`, `12.50` sayısal değeriyle; hücreler aynen.",
    "exact-names": "` pl` ve `pl` ayrı sütunlar; yalnız boşluktan oluşan ad geçerli; `Orientation` aynen taşınır.",
    "duplicate-rows": "Aynı değerli iki satır ayrı ayrı hesaplanır.",
    "unreferenced-cells": "Adı geçmeyen sütunda boş ve `1,5 x` hücreleri denetlenmez, aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "max-height-below-pallet"
OGRETI = ("Taban ızgarası iki yönde denenir: koli uzunluğu palet uzunluğu boyunca (düz) ya da 90° döndürülmüş; "
          "büyük olan seçilir, eşitlikte düz. Kat sayısı paletin üstünde kalan yüksekliğin koli yüksekliğine tam "
          "bölümüdür. Sonuç, kat başına koli × kat ile ağırlık sınırının koli ağırlığına tam bölümünün küçüğüdür; "
          "hangisinin bağladığı ayrıca yazılır. Bütün bölümler kesin kesirlerin tabanıdır.")
KAYNAK = ("Dikdörtgen taban üzerine eş dikdörtgen kutuların tek yönlü ızgara yerleşiminin geometrik tanımı "
          "(sözleşmede verilen formüller); dış bir tablo ya da standart kullanılmadı. Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "taban bölümleri karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N16 = "1" + "0" * 16
N15N = "9" * 16
N32 = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda sırasıyla: n₁ = ⌊L/l⌋·⌊W/w⌋, n₂ = ⌊L/w⌋·⌊W/l⌋, yön ve kat başına koli, kat =
⌊(Hmaks − P)/h⌋, yükseklikle sayı = kat başına × kat, ağırlıkla sayı = ⌊Gmaks/g⌋, sonuç = küçüğü, bağlayan sınır.
Sütun eşlemesi (aksi yazılmadıkça): pl, pw, ph, hmax, wmax, cl, cw, ch, cwt. Satır gösterimi:
L×W, P, Hmaks, Gmaks, l×w×h, g → eklenen yedi hücre.

Sözleşme maddelerinden çıkarılan okumalar (vektörlerde kullanıldı; yeni kural değildir):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `Orientation` gibi büyük/küçük harfi farklı bir ad ayrılmış ad sayılmaz (sözleşmenin birebir eşleşme kuralı).
- Satırsız tabloda da adı geçen sütunların tabloda bulunması koşulu geçerlidir.

## contract-example-1
Sözleşme Örnek 1. A: 1200×800, 144, 1800, 1000, 400×300×250, 12.5. n₁ = 3·2 = 6; n₂ = ⌊1200/300⌋·⌊800/400⌋ =
4·2 = 8 → rotated 8. Kat ⌊1656/250⌋ = ⌊6.624⌋ = 6 → 48. ⌊1000/12.5⌋ = 80 → 48, height.
B: g 25 → ⌊1000/25⌋ = 40 → 40, weight.

## flat-grid
F1: 1200×800, 144, 1500, 1000, 600×400×300, 15. n₁ = 2·2 = 4; n₂ = ⌊1200/400⌋·⌊800/600⌋ = 3·1 = 3 → flat 4.
Kat ⌊1356/300⌋ = ⌊4.52⌋ = 4 → 16. ⌊1000/15⌋ = ⌊66.67⌋ = 66 → 16, height.
F2: 1200×1000, 150, 1350, 1500, 300×200×150, 8. n₁ = 4·5 = 20; n₂ = 6·⌊3.33⌋ = 6·3 = 18 → flat 20. Kat
⌊1200/150⌋ = 8 → 160. ⌊1500/8⌋ = ⌊187.5⌋ = 187 → 160, height.
F3: 1200×800, 144, 1144, 600, 400×250×200, 25. n₁ = 3·⌊3.2⌋ = 9; n₂ = ⌊4.8⌋·2 = 8 → flat 9. Kat ⌊1000/200⌋ = 5
→ 45. ⌊600/25⌋ = 24 → 24, weight.

## contract-example-2
Sözleşme Örnek 2. C: g 20.5 → 8·6 = 48; ⌊1000/20.5⌋ = ⌊48.78⌋ = 48 → 48, equal. D: 1300×900 koli: n₁ = 0·0 = 0,
n₂ = ⌊1200/900⌋·⌊800/1300⌋ = 1·0 = 0 → flat 0; kat 6; 0; ⌊1000/10⌋ = 100 → 0, height. E: 1200×1000, P 150,
Hmaks 150, 500, 400×250×200, 10: n₁ = 3·4 = 12, n₂ = 4·2 = 8 → flat 12; kat ⌊0/200⌋ = 0 → 0; ⌊500/10⌋ = 50 → 0,
height.

## max-height-vs-pallet
Hepsi 1200×800, P 144, Gmaks 1000, 400×300×250, g 10 → rotated 8, ağırlıkla 100.
H1 Hmaks 144: kat 0 → 0, height. H2 Hmaks 394: ⌊250/250⌋ = 1 → 8, height. H3 Hmaks 393.99999999:
⌊249.99999999/250⌋ = 0 → 0, height. H4 Hmaks 144.00000001: ⌊0.00000001/250⌋ = 0 → 0, height.
Hmaks 100 (sözleşme) ve 143.99999999 → Hmaks < P → INVALID_INPUT.

## pallet-height-zero
1200×800, Gmaks 1000, 400×300×250, g 10 → rotated 8, ağırlıkla 100.
Z1 P 0, Hmaks 0: kat 0 → 0, height. Z2 P -0, Hmaks 250: kat 1 → 8, height. Z3 P 0, Hmaks 1800: ⌊7.2⌋ = 7 → 56,
height. P -0.00000001 → INVALID_INPUT.

## positive-values
T1: L 0.00000001, W 800, P 144, Hmaks 1800, Gmaks 1000, 400×300×250, 10. n₁ = ⌊0.00000001/400⌋·2 = 0;
n₂ = 0·2 = 0 → flat 0; kat 6; 0; 100 → 0, height.
T2: 1200×800, 144, 1800, Gmaks 0.00000001, 400×300×250, g 0.00000001 → rotated 8, kat 6, 48; ⌊1⌋ = 1 → 1, weight.
L `0`, w `-0`, Gmaks `0`, g `0` → INVALID_INPUT.

## weight-below-carton
1200×800, 144, 1800, 400×300×250 → rotated 8, kat 6, 48.
W1 Gmaks 9.99999999, g 10: ⌊0.999999999⌋ = 0 → 0, weight. W2 Gmaks 10, g 10: 1 → 1, weight.
W3 koli 1300×900×250, Gmaks 5, g 10: kat başına 0 (flat), kat 6, 0; ⌊0.5⌋ = 0 → 0 = 0 → 0, equal.

## integer-digits-max
BIG: L = 10^16, W = 10^16 − 1 (16 dokuz), P 0, Hmaks 1, Gmaks = 32 dokuz, 1×1×1, g 1.
n₁ = n₂ = 10^16·(10^16 − 1) = 10^32 − 10^16 = 16 dokuz + 16 sıfır (32 basamak) → flat. Kat ⌊1/1⌋ = 1; yükseklikle
aynı 32 basamaklı sayı. Ağırlıkla 10^32 − 1 (32 dokuz). Küçüğü yükseklik → height.
W: 1200×800, 144, 1800, Gmaks 10^23, 400×300×250, g 0.00000001 → rotated 8, 6, 48; 10^23/10^−8 = 10^31 (1 ve 31
sıfır, 32 basamak) → 48, height.
Gmaks 10^24, g 0.00000001 → 10^32 (33 basamak) → INVALID_INPUT, sonuç 48 olsa bile. L = W = 10^16, 1×1 koli →
kat başına 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
Satırsız tablo → on sütun + yedi ad, rows []. Satırsızken `orientation` sütunu ya da tabloda olmayan sütun adı →
INVALID_INPUT.

## orientation-tie
S1: 1200×800, 144, 1800, 1000, 300×300×250, 10: n₁ = 4·2 = 8 = n₂ → flat 8; kat 6 → 48; 100 → 48, height.
S2: 400×200×200 koli: n₁ = 3·4 = 12; n₂ = 6·2 = 12 → flat 12; kat ⌊1656/200⌋ = 8 → 96; 100 → 96, height.
S3: 1000×1000, 100, 1100, 400, 1100×500×250, 10: n₁ = 0·2 = 0; n₂ = 2·0 = 0 → flat 0; kat 4 → 0; 40 → 0, height.

## exact-floor
X1: L 0.3, W 0.2, P 0.1, Hmaks 0.7, Gmaks 0.3, 0.1×0.1×0.2, g 0.1. n₁ = 3·2 = 6 = n₂ → flat 6. Kat
⌊0.6/0.2⌋ = 3 → 18. ⌊0.3/0.1⌋ = 3 → 3, weight.
X2: L 0.7, W 0.6, P 0, Hmaks 0.6, Gmaks 0.7, 0.1×0.2×0.3, g 0.1. n₁ = 7·3 = 21; n₂ = ⌊3.5⌋·6 = 18 → flat 21.
Kat ⌊0.6/0.3⌋ = 2 → 42. ⌊0.7/0.1⌋ = 7 → 7, weight. (İkili kayan noktada 0.6/0.2, 0.6/0.1, 0.7/0.1, 0.3/0.1
birer eksik verir; kesin hesapta tam sayıdır.)

## decimal-forms
DF: 1200.00 × 0800, P -0, Hmaks 1800.0, Gmaks 1000.000, 400 × 0300 × 250.00000000, 12.50 → rotated 8; kat
⌊1800/250⌋ = 7 → 56; 80 → 56, height. DG: 1200×800, P -0.0, Hmaks 250, Gmaks 10, 400×300×250, 10 → rotated 8;
kat 1 → 8; 1 → 1, weight. Hücreler yazıldığı gibi kalır.

## exact-names
Sütunlar pl, " pl", pw, hmax, wmax, cl, cw, ch, cwt, Orientation, "  ". Palet uzunluğu " pl", palet yüksekliği "  "
(iki boşluk). pl hücresi `abc` denetlenmez; Orientation hücresi `flat` aynen kalır. Değerler Örnek 1 B satırı →
rotated 8, 6, 48, 40, 40, weight.

## duplicate-rows
Örnek 1 A satırı iki kez, `not` sütununda "" ve "1,5 x" → her iki satır rotated 8, 6, 48, 80, 48, height.

## weight-partial-layer
1200×800, 144, 1800, 400×300×250, g 10 → rotated 8, kat 6, 48. Gmaks 50 → 5, weight; 70 → 7, weight;
90 → 9, weight.

## pallet-axes-as-given
Q1: 800×1200, 144, 1800, 1000, 400×300×250, 12.5: n₁ = ⌊800/400⌋·⌊1200/300⌋ = 2·4 = 8; n₂ = ⌊800/300⌋·⌊1200/400⌋
= 2·3 = 6 → flat 8; 48; 80 → 48, height. Q2: 1200×800, koli 300×400: n₁ = 4·2 = 8; n₂ = 3·2 = 6 → flat 8; aynı.

## tall-stack
1200×800, 144, 1800, 1000, 400×300, h 0.00000001, g 10 → rotated 8; kat 1656/10^−8 = 165600000000; yükseklikle
8·165600000000 = 1324800000000; 100 → 100, weight.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
STD = ["sku", "pl", "pw", "ph", "hmax", "wmax", "cl", "cw", "ch", "cwt"]
YENI = ["orientation", "cartons_per_layer", "layers", "count_by_height", "count_by_weight", "carton_count",
        "binding_limit"]
ESLEME = dict(zip(ALANLAR, ["pl", "pw", "ph", "hmax", "wmax", "cl", "cw", "ch", "cwt"]))


def PL(sutunlar, satirlar, **degisen):
    return {"table": T(sutunlar, satirlar), **ESLEME, **degisen}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar + YENI, satirlar)}


EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
A = ["A", "1200", "800", "144", "1800", "1000", "400", "300", "250", "12.5"]
B = ["B", "1200", "800", "144", "1800", "1000", "400", "300", "250", "25"]
ORN2 = [["C", "1200", "800", "144", "1800", "1000", "400", "300", "250", "20.5"],
        ["D", "1200", "800", "144", "1800", "1000", "1300", "900", "250", "10"],
        ["E", "1200", "1000", "150", "150", "500", "400", "250", "200", "10"]]
FLAT = [["F1", "1200", "800", "144", "1500", "1000", "600", "400", "300", "15"],
        ["F2", "1200", "1000", "150", "1350", "1500", "300", "200", "150", "8"],
        ["F3", "1200", "800", "144", "1144", "600", "400", "250", "200", "25"]]
HM = [["H1", "1200", "800", "144", "144", "1000", "400", "300", "250", "10"],
      ["H2", "1200", "800", "144", "394", "1000", "400", "300", "250", "10"],
      ["H3", "1200", "800", "144", "393.99999999", "1000", "400", "300", "250", "10"],
      ["H4", "1200", "800", "144", "144.00000001", "1000", "400", "300", "250", "10"]]
PZ = [["Z1", "1200", "800", "0", "0", "1000", "400", "300", "250", "10"],
      ["Z2", "1200", "800", "-0", "250", "1000", "400", "300", "250", "10"],
      ["Z3", "1200", "800", "0", "1800", "1000", "400", "300", "250", "10"]]
POZ = [["T1", "0.00000001", "800", "144", "1800", "1000", "400", "300", "250", "10"],
       ["T2", "1200", "800", "144", "1800", "0.00000001", "400", "300", "250", "0.00000001"]]
WB = [["W1", "1200", "800", "144", "1800", "9.99999999", "400", "300", "250", "10"],
      ["W2", "1200", "800", "144", "1800", "10", "400", "300", "250", "10"],
      ["W3", "1200", "800", "144", "1800", "5", "1300", "900", "250", "10"]]
BUYUK = [["BIG", N16, N15N, "0", "1", N32, "1", "1", "1", "1"],
         ["W", "1200", "800", "144", "1800", "1" + "0" * 23, "400", "300", "250", "0.00000001"]]
ESIT = [["S1", "1200", "800", "144", "1800", "1000", "300", "300", "250", "10"],
        ["S2", "1200", "800", "144", "1800", "1000", "400", "200", "200", "10"],
        ["S3", "1000", "1000", "100", "1100", "400", "1100", "500", "250", "10"]]
KESIN = [["X1", "0.3", "0.2", "0.1", "0.7", "0.3", "0.1", "0.1", "0.2", "0.1"],
         ["X2", "0.7", "0.6", "0", "0.6", "0.7", "0.1", "0.2", "0.3", "0.1"]]
BICIM = [["DF", "1200.00", "0800", "-0", "1800.0", "1000.000", "400", "0300", "250.00000000", "12.50"],
         ["DG", "1200", "800", "-0.0", "250", "10", "400", "300", "250", "10"]]
KISMI = [["P5", "1200", "800", "144", "1800", "50", "400", "300", "250", "10"],
         ["P7", "1200", "800", "144", "1800", "70", "400", "300", "250", "10"],
         ["P9", "1200", "800", "144", "1800", "90", "400", "300", "250", "10"]]
EKSEN = [["Q1", "800", "1200", "144", "1800", "1000", "400", "300", "250", "12.5"],
         ["Q2", "1200", "800", "144", "1800", "1000", "300", "400", "250", "12.5"]]
UZUN = [["U", "1200", "800", "144", "1800", "1000", "400", "300", "0.00000001", "10"]]
ADLAR = ["pl", " pl", "pw", "hmax", "wmax", "cl", "cw", "ch", "cwt", "Orientation", "  "]
NOT = STD + ["not"]
R8 = lambda kat, yuk, agr, sonuc, sinir: ["rotated", "8", kat, yuk, agr, sonuc, sinir]  # noqa: E731


def BOZ(satir, indeks, deger):
    s = list(satir)
    s[indeks] = deger
    return s


VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["rotated-grid"], "oracle": "contract-example-1",
     "input": PL(STD, [A, B]),
     "expected": SONUC(STD, EK([A, B], [R8("6", "48", "80", "48", "height"), R8("6", "48", "40", "40", "weight")]))},
    {"id": "flat-grid", "case": "typical", "covers": ["flat-grid"], "oracle": "flat-grid",
     "input": PL(STD, FLAT),
     "expected": SONUC(STD, EK(FLAT, [["flat", "4", "4", "16", "66", "16", "height"],
                                      ["flat", "20", "8", "160", "187", "160", "height"],
                                      ["flat", "9", "5", "45", "24", "24", "weight"]]))},
    {"id": "contract-example-2", "case": "edge",
     "covers": ["binding-equal", "carton-does-not-fit", "max-height-vs-pallet", "orientation-tie"],
     "oracle": "contract-example-2", "input": PL(STD, ORN2),
     "expected": SONUC(STD, EK(ORN2, [["rotated", "8", "6", "48", "48", "48", "equal"],
                                      ["flat", "0", "6", "0", "100", "0", "height"],
                                      ["flat", "12", "0", "0", "50", "0", "height"]]))},
    # sınırlar
    {"id": "max-height-boundary", "case": "boundary", "covers": ["max-height-vs-pallet"],
     "oracle": "max-height-vs-pallet", "input": PL(STD, HM),
     "expected": SONUC(STD, EK(HM, [R8("0", "0", "100", "0", "height"), R8("1", "8", "100", "8", "height"),
                                    R8("0", "0", "100", "0", "height"), R8("0", "0", "100", "0", "height")]))},
    {"id": "max-height-below-pallet", "case": "invalid", "covers": ["max-height-vs-pallet"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 4, "100")])},
    {"id": "max-height-below-pallet-tiny", "case": "invalid", "covers": ["max-height-vs-pallet"],
     "oracle": "sozlesme", "input": PL(STD, [BOZ(A, 4, "143.99999999")])},
    {"id": "pallet-height-zero", "case": "boundary", "covers": ["pallet-height-zero"], "oracle": "pallet-height-zero",
     "input": PL(STD, PZ),
     "expected": SONUC(STD, EK(PZ, [R8("0", "0", "100", "0", "height"), R8("1", "8", "100", "8", "height"),
                                    R8("7", "56", "100", "56", "height")]))},
    {"id": "pallet-height-negative", "case": "invalid", "covers": ["pallet-height-zero"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 3, "-0.00000001")])},
    {"id": "positive-values-tiny", "case": "boundary", "covers": ["cell-pattern", "positive-values"],
     "oracle": "positive-values", "input": PL(STD, POZ),
     "expected": SONUC(STD, EK(POZ, [["flat", "0", "6", "0", "100", "0", "height"],
                                     R8("6", "48", "1", "1", "weight")]))},
    {"id": "pallet-length-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 1, "0")])},
    {"id": "carton-width-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 7, "-0")])},
    {"id": "max-weight-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 5, "0")])},
    {"id": "carton-weight-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 9, "0")])},
    {"id": "weight-below-carton", "case": "boundary", "covers": ["binding-equal", "weight-below-carton"],
     "oracle": "weight-below-carton", "input": PL(STD, WB),
     "expected": SONUC(STD, EK(WB, [R8("6", "48", "0", "0", "weight"), R8("6", "48", "1", "1", "weight"),
                                    ["flat", "0", "6", "0", "0", "0", "equal"]]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["cell-pattern", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": PL(STD, BUYUK),
     "expected": SONUC(STD, EK(BUYUK, [["flat", N15N + "0" * 16, "1", N15N + "0" * 16, N32, N15N + "0" * 16,
                                        "height"],
                                       R8("6", "48", "1" + "0" * 31, "48", "height")]))},
    {"id": "count-by-weight-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": PL(STD, [["W", "1200", "800", "144", "1800", "1" + "0" * 24, "400", "300", "250", "0.00000001"]])},
    {"id": "cartons-per-layer-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": PL(STD, [["X", N16, N16, "0", "1", "1", "1", "1", "1", "1"]])},
    {"id": "cell-integer-digits-over", "case": "invalid", "covers": ["cell-pattern"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 4, "1" + "0" * 32)])},
    {"id": "cell-fraction-digits-over", "case": "invalid", "covers": ["cell-pattern"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 9, "12.123456789")])},
    {"id": "cell-empty", "case": "invalid", "covers": ["cell-pattern"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 6, "")])},
    {"id": "cell-comma-second-row", "case": "invalid", "covers": ["cell-pattern"], "oracle": "sozlesme",
     "input": PL(STD, [A, BOZ(B, 1, "1,200")])},
    {"id": "cell-leading-space", "case": "invalid", "covers": ["cell-pattern"], "oracle": "sozlesme",
     "input": PL(STD, [BOZ(A, 2, " 800")])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PL(STD, []), "expected": SONUC(STD, [])},
    {"id": "no-rows-reserved-name", "case": "invalid", "covers": ["no-rows", "reserved-names"], "oracle": "sozlesme",
     "input": PL(STD + ["orientation"], [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": PL(STD, [], carton_height_column="hh")},
    {"id": "reserved-carton-count", "case": "invalid", "covers": ["reserved-names"], "oracle": "sozlesme",
     "input": PL(STD + ["carton_count"], [A + ["7"]])},
    # uçlar
    {"id": "orientation-tie", "case": "edge", "covers": ["orientation-tie"], "oracle": "orientation-tie",
     "input": PL(STD, ESIT),
     "expected": SONUC(STD, EK(ESIT, [["flat", "8", "6", "48", "100", "48", "height"],
                                      ["flat", "12", "8", "96", "100", "96", "height"],
                                      ["flat", "0", "4", "0", "40", "0", "height"]]))},
    {"id": "exact-floor", "case": "edge", "covers": ["exact-floor"], "oracle": "exact-floor",
     "input": PL(STD, KESIN),
     "expected": SONUC(STD, EK(KESIN, [["flat", "6", "3", "18", "3", "3", "weight"],
                                       ["flat", "21", "2", "42", "7", "7", "weight"]]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "pallet-height-zero"],
     "oracle": "decimal-forms", "input": PL(STD, BICIM),
     "expected": SONUC(STD, EK(BICIM, [R8("7", "56", "80", "56", "height"), R8("1", "8", "1", "1", "weight")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "reserved-names", "unreferenced-cells"],
     "oracle": "exact-names",
     "input": PL(ADLAR, [["abc", "1200", "800", "1800", "1000", "400", "300", "250", "25", "flat", "144"]],
                 pallet_length_column=" pl", pallet_height_column="  "),
     "expected": SONUC(ADLAR, [["abc", "1200", "800", "1800", "1000", "400", "300", "250", "25", "flat", "144"]
                               + R8("6", "48", "40", "40", "weight")])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows", "unreferenced-cells"],
     "oracle": "duplicate-rows", "input": PL(NOT, [A + [""], A + ["1,5 x"]]),
     "expected": SONUC(NOT, [A + ["", *R8("6", "48", "80", "48", "height")],
                             A + ["1,5 x", *R8("6", "48", "80", "48", "height")]])},
    {"id": "weight-partial-layer", "case": "edge", "covers": ["weight-partial-layer"],
     "oracle": "weight-partial-layer", "input": PL(STD, KISMI),
     "expected": SONUC(STD, EK(KISMI, [R8("6", "48", "5", "5", "weight"), R8("6", "48", "7", "7", "weight"),
                                       R8("6", "48", "9", "9", "weight")]))},
    {"id": "pallet-axes-as-given", "case": "edge", "covers": ["pallet-axes-as-given"],
     "oracle": "pallet-axes-as-given", "input": PL(STD, EKSEN),
     "expected": SONUC(STD, EK(EKSEN, [["flat", "8", "6", "48", "80", "48", "height"],
                                       ["flat", "8", "6", "48", "80", "48", "height"]]))},
    {"id": "tall-stack", "case": "edge", "covers": ["positive-values", "tall-stack"], "oracle": "tall-stack",
     "input": PL(STD, UZUN),
     "expected": SONUC(STD, EK(UZUN, [R8("165600000000", "1324800000000", "100", "100", "weight")]))},
    # şema ve alanlar
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": PL(STD, [A], carton_weight_column="cw")},
    {"id": "extra-field-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {**PL(STD, [A]), "decimals": 2}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in PL(STD, [A]).items() if k != "carton_weight_column"}},
    {"id": "field-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": PL(STD, [A], pallet_height_column=3)},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": PL(STD, [A], carton_height_column="hh")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": PL(STD, [A, B[:9]])},
]
