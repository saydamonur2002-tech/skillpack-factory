from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "u-value-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute total thermal resistance Rsi + sum(d/lambda) + Rse and thermal transmittance U = 1/R per "
            "building element group of layer rows, exactly, as a new one-row-per-group table. Use it for U-value "
            "and heat loss inputs.")
GOVDE = (
    "Her satırı bir yapı katmanı olan tablodan, grup (yapı elemanı) başına toplam ısıl direnci "
    "R_toplam = Rsi + Σ d/λ + Rse ve ısıl geçirgenliği U = 1/R_toplam hesaplar; grup başına bir satırlık yeni tablo "
    "çıkarır. Rsi ve Rse istekte verilir, gömülü varsayılan yoktur; aynı çağrıdaki bütün gruplara aynı değerler "
    "uygulanır. Birimler: d m, λ W/(m·K), R m²·K/W, U W/(m²·K); birim dönüşümü yoktur.\n\n"
    "Girdi: `table`, `group_column`, `thickness_column`, `conductivity_column`, `rsi`, `rse` (ondalık metin, JSON "
    "sayısı değil), isteğe bağlı `carry_columns` (sütun adları dizisi, yoksa `[]`) ve `decimals` (JSON tam sayısı "
    "0–8); başka alan yoktur, `null` geçersizdir.\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). d > 0, λ > 0, "
    "Rsi ≥ 0, Rse ≥ 0; `rsi`, `rse` ve `decimals` satır olmasa da denetlenir.\n"
    "- Grup anahtarı boş olmayan metindir; eşitlik birebir dizgi eşitliğidir (kırpma yok, harf duyarlı). Aynı "
    "anahtar tablonun herhangi bir yerinde tekrar gelebilir; satırların hepsi toplanır.\n"
    "- `carry_columns` öğeleri farklıdır, tabloda vardır ve grup, kalınlık ya da iletkenlik sütunu değildir; bir "
    "grubun bütün satırlarında taşınan hücreler birebir aynı dizgi olmalıdır, başka denetim yoktur.\n"
    "- R_toplam kesin kesirle; U = 1/R_toplam yuvarlanmamış kesin R'den. `r_total` ve `u_value` `decimals` "
    "basamağına bir kez `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla "
    "yazılır (0 ise nokta yok). Yuvarlanmış değerlerden birinin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış sütunları: `group_column`, `carry_columns` verilen sırayla, `r_total`, `u_value`; gruplar ilk "
    "görüldükleri sırayla; grup ve taşınan hücreler aynen. `group_column` ya da bir taşınan sütun `r_total` veya "
    "`u_value` ise girdi geçersizdir; bu adların girdi tablosunda taşınmayan sütun olarak bulunması sorun değildir. "
    "Satırsız tablo: satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; grup, kalınlık ve iletkenlik "
    "sütunları birbirinden farklıdır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Isı "
    "köprüleri, homojen olmayan katmanlar, hava boşlukları, düzeltme terimleri ve Φ = U·A·ΔT kapsam dışıdır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "group_column", "thickness_column", "conductivity_column", "rsi", "rse", "decimals"],
    "description": "Katman tablosu; grup, kalınlık (m) ve iletkenlik (W/(m·K)) sütunları; iç ve dış yüzey ısıl "
                   "dirençleri (m²·K/W); isteğe bağlı taşınan sütunlar; kesir basamağı.",
    "properties": {
        "table": TABLO, "group_column": SUTUN_ADI, "thickness_column": SUTUN_ADI, "conductivity_column": SUTUN_ADI,
        "rsi": {"type": "string", "pattern": ONDALIK}, "rse": {"type": "string", "pattern": ONDALIK},
        "carry_columns": {"type": "array", "uniqueItems": True, "items": SUTUN_ADI},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["no-carry", "with-carry"]
SINIRLAR = ["conductivity-positive", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "surface-resistance-range", "thickness-positive"]
UCLAR = ["carry-consistency", "carry-order", "decimal-forms", "duplicate-layer", "exact-keys", "first-seen-order",
         "half-up-tie", "reserved-output-names", "rounds-to-zero", "u-from-exact"]
KAPSAM = {
    "with-carry": "Sözleşme Örnek 1: iki eleman, satırları karışık; alan ve sıcaklık farkı taşınır.",
    "no-carry": "Sözleşme Örnek 2 (`carry_columns` yok) ve Örnek 1 tablosu `carry_columns` `[]` ile.",
    "thickness-positive": "Kalınlık `0.00000001` geçerli; `0` ve `-0.02` INVALID_INPUT.",
    "conductivity-positive": "İletkenlik `0.00000001` geçerli; `-0` (sıfır) INVALID_INPUT.",
    "surface-resistance-range": "`rsi` `0` ve `rse` `-0` geçerli; `-0.00000001` (satırlı ve satırsız tabloda) ve "
                                "JSON sayısı INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"3\"` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `r_total` ve `u_value` geçerli; toplamla ya da tersle 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: satırsız sonuç; `rse` ve taşınan sütun adları yine denetlenir.",
    "first-seen-order": "Gruplar ilk görüldükleri sırayla, ada göre sıralanmaz; satırları karışık gelir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: U 1.25 → `1.3`, R 0.125 → `0.13`, U 0.125 → `0.13`; yarıya yakın "
                   "0.12499999 → `0.12`.",
    "u-from-exact": "U kesin R'den: R 0.849 → `0.8` yazılır ama U = 1/0.849 → `1.2` (yuvarlanmış R'den 1.3).",
    "rounds-to-zero": "Artı değer sıfıra yuvarlanırsa işaretsiz `0` ya da `0.00` yazılır.",
    "exact-keys": "`DUVAR`, `Duvar`, `DUVAR ` ve `\" \"` dört ayrı gruptur.",
    "carry-consistency": "Taşınan hücreler grup içinde birebir aynı olmalı; boş ya da sayı olmayan değer geçerli; "
                         "`120` ile `120.0` INVALID_INPUT.",
    "carry-order": "Taşınan sütunlar `carry_columns` sırasıyla yazılır, tablo sırasıyla değil.",
    "reserved-output-names": "Tabloda taşınmayan `r_total` ve `u_value` sütunları sorun değil; `carry_columns` "
                             "ya da `group_column` bu adlardan biriyse INVALID_INPUT.",
    "duplicate-layer": "Aynı katman iki kez yazılırsa iki kez toplanır.",
    "decimal-forms": "`0.020`, `000.19`, `0.05000000`, `00.04` gibi yazımlar sayısal değeriyle hesaplanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "thickness-zero"
OGRETI = ("Düzlemsel, homojen katmanların ısıl dirençleri seri toplanır: her katman d/λ, üstüne iç ve dış yüzey "
          "dirençleri. U toplam direncin tersidir ve yuvarlanmamış kesin R'den hesaplanır; iki değer yalnız sonda "
          "bir kez half_up yuvarlanır. Grup anahtarı birebir eşleşir; taşınan sütunlar grup içinde aynı olmalıdır.")
KAYNAK = ("Formül: genel yapı fiziği tanımı (seri ısıl dirençler R = d/λ toplamı, iç ve dış yüzey dirençleri "
          "eklenir, U = 1/R); ISO 6946 metni ya da tabloları kullanılmadı, Rsi ve Rse vektörlerde verilir. "
          "Yuvarlama: ondalık basamağa uygulanan roundTiesToAway (IEEE 754-2008) tanımı. Beklenen sonuçlar beceri "
          "koşusundan önce elle kesir hesabıyla bulundu; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` "
          "ile sayılar karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Grup başına önce her katmanın d/λ kesri, sonra R = Rsi + Σ d/λ + Rse, U = 1/R (kesin R'den).
İki değer `decimals` basamağına bir kez `half_up` (tam yarıda sıfırdan uzağa) yuvarlandı.
E31 = 10^31 (1 ve 31 sıfır, 32 basamak). Örnek tablo (Sözleşme Örnek 1): eleman, katman, d, lambda, alan, dT.

Varsayımlar (sözleşme açıkça söylemiyor):
- `decimals` için `2.0` sözleşmede geçersiz yazılıdır; vektörler JCS ile yazıldığında `2.0` `2` olur ve JSON şeması
  `2.0`'ı tam sayı sayar. Bu yüzden `2.0` vektörü yazılmadı; `"3"` sınandı.
- Yuvarlamayla 10^32'ye çıkan `r_total` (ör. 32 dokuzlu değer + .5) vektörle sınanmadı; 33 basamak toplamla ve
  tersle sınandı.

## with-carry
Sözleşme Örnek 1, `decimals` 3. DUVAR: 0.04 + 0.5 + 1.25 + 0.02 = 1.81; R = 1.98 → 1.980; U = 1/1.98 = 0.50505…
→ 0.505. CATI: 0.12/0.035 = 24/7 = 3.428571…; + 0.1; R = 0.17 + 3.528571… = 2589/700 = 3.698571… → 3.699;
U = 700/2589 = 0.270374… → 0.270. Sıra DUVAR (satır 1), CATI (satır 3).

## no-carry
Sözleşme Örnek 2, `decimals` 1. A: 0.126/0.2 = 0.63; R 0.8 → 0.8; U 1.25 → tam yarı → 1.3. B: 0.0679/0.1 = 0.679;
R 0.849 → 0.8; U = 1/0.849 = 1.17785… → 1.2 (yuvarlanmış 0.8'den 1.3 olurdu).
Örnek 1 tablosu `carry_columns` [] ve `decimals` 2: DUVAR R 1.98 → 1.98, U 0.50505… → 0.51 (kesilen 505… > yarı);
CATI R 3.698571… → 3.70, U 0.270374… → 0.27. Sütunlar eleman, r_total, u_value.

## no-rows
Sözleşme Örnek 3: Örnek 1, rows [] → sütunlar eleman, alan, dT, r_total, u_value; rows []. Satırsızken
`rse` `-0.00000001` ve `carry_columns` ["yok"] → INVALID_INPUT.

## min-values
thickness-positive, conductivity-positive, fraction-digits-max, decimals-range. Sütunlar grup, d, lambda;
Rsi 0.13, Rse 0.04; `decimals` 8.
G: 0.00000001/0.00000001 = 1; R = 1.17 → 1.17000000; U = 100/117 = 0.85470085|47… → 0.85470085.
H: 0.00000001/1 = 10⁻⁸; R = 0.17000001 → 0.17000001; U = 100000000/17000001 = 5.88235259|515… → 5.88235260.
Hemen dışı: d `0`, d `-0.02`, λ `-0`, d `0.020000001` (9 kesir) → INVALID_INPUT; decimals 9, -1, "3" → INVALID_INPUT.

## surface-zero
Örnek 1, `rsi` `0`, `rse` `-0` (= 0), `decimals` 3. DUVAR: R = 1.81 → 1.810; U = 1/1.81 = 0.552486… → 0.552.
CATI: R = 24/7 + 0.1 = 247/70 = 3.528571… → 3.529; U = 70/247 = 0.283400… → 0.283.
Hemen dışı: `rsi` `-0.00000001`; `rse` JSON sayısı 0.04; `rsi` alanı yok → INVALID_INPUT.

## decimals-zero
Örnek 1, `decimals` 0. DUVAR: R 1.98 → 2; U 0.50505… → 1 (0.5'ten büyük). CATI: R 3.698… → 4; U 0.270… → 0
(artı değer, işaretsiz `0`).

## integer-digits-max
Sütunlar grup, d, lambda; Rsi 0, Rse 0; `decimals` 2.
A: d E31, λ 1 → R = E31 → E31.00; U = 10⁻³¹ → 0.00.
B: d 0.0000001, λ 8×10^24 → R = 10⁻⁷ / (8×10^24) = 1.25×10⁻³² → 0.00; U = 8×10^31 (32 basamak) → 8 ve 31 sıfır, .00.
Hemen dışı: tek grupta d 8×10^31 ve 3×10^31 (λ 1) → R = 1.1×10^32 (33 basamak) → INVALID_INPUT;
d 0.00000001, λ 8×10^24 → U = 8×10^32 (33 basamak) → INVALID_INPUT.

## half-up-ties
Sütunlar grup, d, lambda; Rsi 0.1, Rse 0; `decimals` 2.
T1: d 0.025, λ 1 → R 0.125 → 0.13; U 8 → 8.00. T2: d 7.9 → R 8 → 8.00; U 0.125 → 0.13.
T3: d 0.02499999 → R 0.12499999 → 0.12 (yarı değil); U = 8.00000064… → 8.00.

## exact-keys
Sütunlar eleman, d, lambda, alan; Rsi 0, Rse 0; taşınan alan; `decimals` 2. Satırlar: DUVAR 0.25/1 "10";
" " 0.4/0.5 "x"; Duvar 0.5/1 ""; "DUVAR " 2/1 "5"; DUVAR 0.75/1 "10".
DUVAR: R 0.25 + 0.75 = 1 → 1.00; U 1.00. " ": R 0.8 → 0.80; U 1.25. Duvar: 0.50; 2.00. "DUVAR ": 2.00; 0.50.
Sıra: DUVAR, " ", Duvar, "DUVAR " (ilk görülme). Taşınan "x" ve "" denetlenmez.
İkinci DUVAR satırında alan `120.0` (Örnek 1'de) → INVALID_INPUT.

## carry-order
Örnek 1, `carry_columns` [dT, alan], `decimals` 3 → sütunlar eleman, dT, alan, r_total, u_value;
DUVAR 20, 120, 1.980, 0.505; CATI 20, 80.5, 3.699, 0.270.

## reserved-name-in-table
Sütunlar grup, d, lambda, r_total, u_value; satır A, 0.126, 0.2, abc, "" ; taşınan yok; `decimals` 1 → R 0.8, U 1.3
(Örnek 2 A); girdideki r_total ve u_value sütunları çıkışa alınmaz, hücreleri denetlenmez.
`carry_columns` [r_total] ve `group_column` u_value → INVALID_INPUT.

## duplicate-layer
Sütunlar grup, d, lambda; Rsi 0.13, Rse 0.04; `decimals` 3. W iki kez 0.1/0.04 = 2.5 → Σ 5; R = 5.17 → 5.170;
U = 1/5.17 = 0.193423… → 0.193.

## decimal-forms
Sütunlar grup, d, lambda; `rsi` `0.13000000`, `rse` `00.04`; `decimals` 3. G: 0.020/0.50 = 0.04; 000.19/0.380 = 0.5;
0.05000000/0.04 = 1.25; 0.02/1.0 = 0.02 → R 1.98 → 1.980; U → 0.505.

## Sözleşme maddesi vektörleri
`carry_columns` [alan, alan], [d], [eleman], "alan" (dizi değil), `null`; `group_column` lambda; boş grup
anahtarı; fazla alan; başlık genişliğinde olmayan satır → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
UC = ["eleman", "katman", "d", "lambda", "alan", "dT"]
GDL = ["grup", "d", "lambda"]
SO = ["r_total", "u_value"]
YOK = object()
E31 = "1" + "0" * 31
L8E24 = "8" + "0" * 24


def UV(satirlar, sutunlar=UC, grup="eleman", rsi="0.13", rse="0.04", carry=("alan", "dT"), dec=3, **ek):
    girdi = {"table": T(sutunlar, satirlar), "group_column": grup, "thickness_column": "d",
             "conductivity_column": "lambda", "rsi": rsi, "rse": rse, "decimals": dec}
    if carry is not YOK:
        girdi["carry_columns"] = list(carry) if isinstance(carry, tuple) else carry
    girdi.update(ek)
    return girdi


def SONUC(satirlar, sutunlar):
    return {"table": T(sutunlar, satirlar)}


def DEGIS(satirlar, sira, sutun, deger):
    yeni = [list(s) for s in satirlar]
    yeni[sira][sutun] = deger
    return yeni


R1 = [["DUVAR", "ic siva", "0.02", "0.5", "120", "20"], ["DUVAR", "tugla", "0.19", "0.38", "120", "20"],
      ["CATI", "yalitim", "0.12", "0.035", "80.5", "20"], ["DUVAR", "yalitim", "0.05", "0.04", "120", "20"],
      ["CATI", "beton", "0.2", "2", "80.5", "20"], ["DUVAR", "dis siva", "0.02", "1", "120", "20"]]
CIK1 = ["eleman", "alan", "dT"] + SO
ORNEK2 = [["A", "0.126", "0.2"], ["B", "0.0679", "0.1"]]
ENAZ = [["G", "0.00000001", "0.00000001"], ["H", "0.00000001", "1"]]
BUYUK = [["A", E31, "1"], ["B", "0.0000001", L8E24]]
YARI = [["T1", "0.025", "1"], ["T2", "7.9", "1"], ["T3", "0.02499999", "1"]]
ANAHTAR = [["DUVAR", "0.25", "1", "10"], [" ", "0.4", "0.5", "x"], ["Duvar", "0.5", "1", ""],
           ["DUVAR ", "2", "1", "5"], ["DUVAR", "0.75", "1", "10"]]
AYRILMIS = ["grup", "d", "lambda", "r_total", "u_value"]
BICIM = [["G", "0.020", "0.50"], ["G", "000.19", "0.380"], ["G", "0.05000000", "0.04"], ["G", "0.02", "1.0"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["first-seen-order", "with-carry"],
     "oracle": "with-carry", "input": UV(R1),
     "expected": SONUC([["DUVAR", "120", "20", "1.980", "0.505"], ["CATI", "80.5", "20", "3.699", "0.270"]], CIK1)},
    {"id": "contract-example-2", "case": "typical", "covers": ["half-up-tie", "no-carry", "u-from-exact"],
     "oracle": "no-carry", "input": UV(ORNEK2, GDL, "grup", carry=YOK, dec=1),
     "expected": SONUC([["A", "0.8", "1.3"], ["B", "0.8", "1.2"]], ["grup"] + SO)},
    {"id": "carry-empty-list", "case": "typical", "covers": ["no-carry"], "oracle": "no-carry",
     "input": UV(R1, carry=[], dec=2),
     "expected": SONUC([["DUVAR", "1.98", "0.51"], ["CATI", "3.70", "0.27"]], ["eleman"] + SO)},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": UV([]),
     "expected": SONUC([], CIK1)},
    {"id": "no-rows-bad-rse", "case": "invalid", "covers": ["no-rows", "surface-resistance-range"],
     "oracle": "sozlesme", "input": UV([], rse="-0.00000001")},
    {"id": "no-rows-unknown-carry", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": UV([], carry=["yok"])},
    {"id": "min-values", "case": "boundary",
     "covers": ["conductivity-positive", "decimals-range", "fraction-digits-max", "thickness-positive"],
     "oracle": "min-values", "input": UV(ENAZ, GDL, "grup", carry=YOK, dec=8),
     "expected": SONUC([["G", "1.17000000", "0.85470085"], ["H", "0.17000001", "5.88235260"]], ["grup"] + SO)},
    {"id": "thickness-zero", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": UV(DEGIS(R1, 1, 2, "0"))},
    {"id": "thickness-negative", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": UV(DEGIS(R1, 0, 2, "-0.02"))},
    {"id": "conductivity-negative-zero", "case": "invalid", "covers": ["conductivity-positive"],
     "oracle": "sozlesme", "input": UV(DEGIS(R1, 4, 3, "-0"))},
    {"id": "surface-zero", "case": "boundary", "covers": ["decimal-forms", "surface-resistance-range"],
     "oracle": "surface-zero", "input": UV(R1, rsi="0", rse="-0"),
     "expected": SONUC([["DUVAR", "120", "20", "1.810", "0.552"], ["CATI", "80.5", "20", "3.529", "0.283"]], CIK1)},
    {"id": "rsi-negative", "case": "invalid", "covers": ["surface-resistance-range"], "oracle": "sozlesme",
     "input": UV(R1, rsi="-0.00000001")},
    {"id": "rse-number", "case": "invalid", "covers": ["surface-resistance-range"], "oracle": "sozlesme",
     "input": UV(R1, rse=0.04)},
    {"id": "rsi-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in UV(R1).items() if k != "rsi"}},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "rounds-to-zero"],
     "oracle": "decimals-zero", "input": UV(R1, dec=0),
     "expected": SONUC([["DUVAR", "120", "20", "2", "1"], ["CATI", "80.5", "20", "4", "0"]], CIK1)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": UV(R1, dec=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": UV(R1, dec=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": UV(R1, dec="3")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "rounds-to-zero"],
     "oracle": "integer-digits-max", "input": UV(BUYUK, GDL, "grup", rsi="0", rse="0", carry=YOK, dec=2),
     "expected": SONUC([["A", E31 + ".00", "0.00"], ["B", "0.00", "8" + "0" * 31 + ".00"]], ["grup"] + SO)},
    {"id": "r-digits-over-by-sum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": UV([["A", "8" + "0" * 31, "1"], ["A", "3" + "0" * 31, "1"]], GDL, "grup", rsi="0", rse="0",
                 carry=YOK, dec=2)},
    {"id": "u-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": UV([["B", "0.00000001", L8E24]], GDL, "grup", rsi="0", rse="0", carry=YOK, dec=2)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": UV(DEGIS(R1, 0, 2, "0.020000001"))},
    # uçlar
    {"id": "half-up-ties", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-ties",
     "input": UV(YARI, GDL, "grup", rsi="0.1", rse="0", carry=YOK, dec=2),
     "expected": SONUC([["T1", "0.13", "8.00"], ["T2", "8.00", "0.13"], ["T3", "0.12", "8.00"]], ["grup"] + SO)},
    {"id": "exact-keys", "case": "edge", "covers": ["carry-consistency", "exact-keys", "first-seen-order"],
     "oracle": "exact-keys",
     "input": UV(ANAHTAR, ["eleman", "d", "lambda", "alan"], rsi="0", rse="0", carry=["alan"], dec=2),
     "expected": SONUC([["DUVAR", "10", "1.00", "1.00"], [" ", "x", "0.80", "1.25"], ["Duvar", "", "0.50", "2.00"],
                        ["DUVAR ", "5", "2.00", "0.50"]], ["eleman", "alan"] + SO)},
    {"id": "carry-mismatch", "case": "invalid", "covers": ["carry-consistency"], "oracle": "sozlesme",
     "input": UV(DEGIS(R1, 1, 4, "120.0"))},
    {"id": "carry-order", "case": "edge", "covers": ["carry-order"], "oracle": "carry-order",
     "input": UV(R1, carry=["dT", "alan"]),
     "expected": SONUC([["DUVAR", "20", "120", "1.980", "0.505"], ["CATI", "20", "80.5", "3.699", "0.270"]],
                       ["eleman", "dT", "alan"] + SO)},
    {"id": "reserved-name-in-table", "case": "edge", "covers": ["reserved-output-names"],
     "oracle": "reserved-name-in-table",
     "input": UV([["A", "0.126", "0.2", "abc", ""]], AYRILMIS, "grup", carry=YOK, dec=1),
     "expected": SONUC([["A", "0.8", "1.3"]], ["grup"] + SO)},
    {"id": "carry-reserved", "case": "invalid", "covers": ["reserved-output-names"], "oracle": "sozlesme",
     "input": UV([["A", "0.126", "0.2", "abc", ""]], AYRILMIS, "grup", carry=["r_total"], dec=1)},
    {"id": "group-reserved", "case": "invalid", "covers": ["reserved-output-names"], "oracle": "sozlesme",
     "input": UV([["A", "0.126", "0.2", "abc", "G1"]], AYRILMIS, "u_value", carry=YOK, dec=1)},
    {"id": "duplicate-layer", "case": "edge", "covers": ["duplicate-layer"], "oracle": "duplicate-layer",
     "input": UV([["W", "0.1", "0.04"], ["W", "0.1", "0.04"]], GDL, "grup", carry=YOK, dec=3),
     "expected": SONUC([["W", "5.170", "0.193"]], ["grup"] + SO)},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": UV(BICIM, GDL, "grup", rsi="0.13000000", rse="00.04", carry=YOK, dec=3),
     "expected": SONUC([["G", "1.980", "0.505"]], ["grup"] + SO)},
    # sözleşme maddeleri ve şema
    {"id": "carry-duplicate", "case": "invalid", "oracle": "sozlesme", "input": UV(R1, carry=["alan", "alan"])},
    {"id": "carry-calc-column", "case": "invalid", "oracle": "sozlesme", "input": UV(R1, carry=["d"])},
    {"id": "carry-group-column", "case": "invalid", "oracle": "sozlesme", "input": UV(R1, carry=["eleman"])},
    {"id": "carry-not-array", "case": "invalid", "oracle": "sozlesme", "input": UV(R1, carry="alan")},
    {"id": "carry-null", "case": "invalid", "oracle": "sozlesme", "input": UV(R1, carry=None)},
    {"id": "group-equals-conductivity", "case": "invalid", "oracle": "sozlesme", "input": UV(R1, grup="lambda")},
    {"id": "empty-group-key", "case": "invalid", "oracle": "sozlesme", "input": UV(DEGIS(R1, 2, 0, ""))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**UV(R1), "area_column": "alan"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": UV([["A", "0.126", "0.2"], ["B", "0.0679"]], GDL, "grup", carry=YOK, dec=1)},
]
