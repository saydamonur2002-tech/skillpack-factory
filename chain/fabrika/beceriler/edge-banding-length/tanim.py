from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "edge-banding-length"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the edge banding length in metres per row of rectangular parts from length, width, quantity, "
            "banded edge counts and an optional per-edge allowance, exactly, and append it as a new column.")
GOVDE = (
    "Her satırda parça boyu ve eni (mm), adet, bantlanacak boy ve en kenarı sayıları ve isteğe bağlı kenar başına "
    "ek paydan kenar bandı metrajını metre olarak hesaplar ve `output_column` adıyla tablonun sonuna ekler. Diğer "
    "sütunlar, hücreler ve satır sırası değişmez; satırlar bağımsızdır (birleştirme ya da toplama yok).\n\n"
    "Girdi: `table`, `length_column`, `width_column`, `quantity`, `length_edges`, `width_edges`, isteğe bağlı "
    "`allowance_mm` (her biri `{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir alan), "
    "`output_column` ve `decimals` (JSON tam sayısı 0–8); başka alan yok. Sütun olarak verilen bütün adlar "
    "birbirinden farklıdır.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç). Boy ve en > 0 mm. Adet tam sayı "
    "değerli ve ≥ 1 (`2.0` = 2; `-0` geçersiz). Kenar sayıları tam sayı değerli ve 0, 1 ya da 2 (`-0` = 0). Ek pay "
    "≥ 0 mm (`-0` sıfır); verilmemişse 0. Sabitler JSON metnidir ve satır olmasa da denetlenir.\n"
    "- Parça başına bant (mm) = boy kenarı sayısı × (boy + ek pay) + en kenarı sayısı × (en + ek pay); metraj (m) = "
    "adet × parça başına bant / 1000. Ek pay bantlanan her kenara bir kez eklenir. Ara adımlar kesin kesirdir.\n"
    "- Sonuç bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz). Yuvarlanmış sonucun tam kısmı 32 basamağı "
    "aşarsa girdi geçersizdir.\n"
    "- Kenar kodu dizgisi, bant eni/kalınlığı, rulo sayısı ve bant firesi oranı kapsam dışıdır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır (birebir dizgi eşitliği); "
    "`output_column` boş değildir ve tabloda yoktur. Adı geçmeyen sütunlar denetlenmez, aynen taşınır. Adı geçen "
    "sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı "
    "eklenir.")
SUTUN_YA_DA_SABIT = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "length_column", "width_column", "quantity", "length_edges", "width_edges",
                 "output_column", "decimals"],
    "description": "Parça tablosu, boy ve en sütun adları, adet, boy ve en kenarı sayıları, isteğe bağlı kenar başına "
                   "ek pay (her biri sütun ya da sabit), yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "length_column": SUTUN_ADI, "width_column": SUTUN_ADI, "quantity": SUTUN_YA_DA_SABIT,
        "length_edges": SUTUN_YA_DA_SABIT, "width_edges": SUTUN_YA_DA_SABIT, "allowance_mm": SUTUN_YA_DA_SABIT,
        "output_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["edges-column", "edges-constant", "quantity-constant"]
SINIRLAR = ["allowance-nonnegative", "decimals-range", "dimensions-positive", "edge-count-range",
            "fraction-digits-max", "integer-digits-max", "no-rows", "quantity-min"]
UCLAR = ["allowance-per-edge", "decimal-forms", "exact-names", "fixed-fraction-digits", "half-up-tie",
         "independent-rows", "swapped-dimensions", "unreferenced-cells", "zero-result"]
KAPSAM = {
    "edges-constant": "Sözleşme Örnek 1: kenar sayıları sabit, ek pay yok, adet sütundan, `decimals` 2.",
    "edges-column": "Sözleşme Örnek 2: kenar sayıları sütundan, ek pay sabit 20 mm, `decimals` 1.",
    "quantity-constant": "Adet sabit 10, boy kenarı ve ek pay sütundan, en kenarı sabit 2, `decimals` 3.",
    "dimensions-positive": "Boy ve en `0.00000001` geçerli; boy `0` INVALID_INPUT.",
    "quantity-min": "Adet `1`, `1.0`, `2.0`, `000003` geçerli; `0`, `-0`, `1.5` ve boş hücre INVALID_INPUT.",
    "edge-count-range": "Kenar sayısı 0, 1, 2 ve `2.0`, `-0`, `0.00`, `2.00000000` geçerli; `3` (satırsız tabloda "
                        "sabit olarak da) ve `1.5` INVALID_INPUT.",
    "allowance-nonnegative": "Ek pay `0`, `-0` ve `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 (satırsız tabloda) ve metin `\"1\"` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla ya da yuvarlamayla 10^32'ye ulaşan sonuç "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı ölçü kesin işlenir; 9 kesir basamağı hücrede ya da sabitte "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sütun adı eklenir; sabitler, sütun adları ve `decimals` yine denetlenir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.005 → 1.01, 2.675 → 2.68, 0.015 → 0.02; yarının altı aşağı.",
    "allowance-per-edge": "Ek pay bantlanan her kenara bir kez eklenir; kenarı bantlanmayan satıra eklenmez.",
    "zero-result": "Kenarsız satır ve sıfıra yuvarlanan metraj `decimals` 0 ile `0` yazılır.",
    "fixed-fraction-digits": "Sonuç her zaman tam `decimals` kesir basamağıyla: 3.68 → `3.680`, 1 → `1.000`.",
    "swapped-dimensions": "Boy enden küçük olabilir; boy kenarı sayısı boy değerine, en kenarı sayısı en değerine "
                          "uygulanır.",
    "decimal-forms": "`0720.0`, `560.000`, `02`, `1.0`, `00`, `0.0` sayısal değeriyle işlenir; hücreler aynen kalır.",
    "independent-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; birleştirme yok.",
    "unreferenced-cells": "Adı geçmeyen sütundaki boş ya da sayı olmayan hücreler denetlenmez, aynen taşınır.",
    "exact-names": "Yalnız boşluktan oluşan `\" \"` sütun adı geçerli; `Boy` ile `boy` farklıdır (yanlış harfli kaynak "
                   "adı INVALID_INPUT).",
}
ORNEK_GECERLI = "edges-constant"
ORNEK_GECERSIZ = "edge-count-three"
OGRETI = ("Dikdörtgen parçanın iki boy ve iki en kenarı vardır; bant metrajı bantlanan kenarların uzunlukları "
          "toplamıdır, ek pay her bantlanan kenara bir kez eklenir, adetle çarpılır ve 1000'e bölünerek metreye "
          "çevrilir. Hesap kesindir; sonuç yalnız sonda bir kez `half_up` ile yuvarlanır ve tam `decimals` kesir "
          "basamağıyla yazılır.")
KAYNAK = ("Formül: dikdörtgenin karşılıklı kenarları eşit uzunluktadır (tanım); bantlanan uzunluk bantlanan "
          "kenarların toplamıdır; 1 m = 1000 mm (NIST SP 811). Beklenen metrajlar beceri koşusundan önce sözleşmeden "
          "elle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile tek tek toplam ve yuvarlama "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Parça başına P = eL × (boy + pay) + eW × (en + pay) mm; metraj = adet × P / 1000 m; sonra bir kez
`decimals` basamağına `half_up`. Çıkış sütunu girdinin en sonuna eklenir; girdi hücreleri olduğu gibi kalır.

Varsayımlar ve sessiz noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için sözleşmedeki `2.0` örneği vektörle sınanamaz: vektör dosyası JCS ile yazılır ve `2.0` JSON sayısı
  `2` olarak kanonikleşir; bu yüzden yalnız `"1"` (metin) ve aralık dışı değerler sınandı.
- Sözleşmenin sessiz kaldığı bir noktayı sınayan vektör yazılmadı.

## edges-constant
eL 1, eW 0, pay yok. Yan 720 × 2 = 1440 mm → 1.44. Raf 764 × 3 = 2292 → 2.292 → 2.29. Kapak 1005 → 1.005 → 1.01
(tam yarı).

## edges-column
pay 20. K1 2 × 620 + 1 × 420 = 1660; × 4 = 6640 → 6.64 → 6.6. K2 `1.0` × 1050 = 1050 → 1.05 → 1.1 (tam yarı).
K3 kenar yok → 0.0.

## quantity-constant
adet 10, eW 2 sabit, `decimals` 3. A 2 × 597 + 2 × 397 = 1988; × 10 = 19 880 → 19.880. B pay 15: 1 × 731 + 2 × 575 =
1881; × 10 → 18.810. C eL 0, pay 2.5: 2 × 302.5 = 605; × 10 → 6.050. `renk` denetlenmez.

## dimensions-positive
adet 10^11, eL 2, eW 2, `decimals` 8. Boy 0.00000001, en 0.00000002: P = 6 × 10^-8; × 10^11 / 1000 = 6 → 6.00000000.
Boy 0.00000001, en 1: P = 2.00000002; × 10^11 / 1000 = 200 000 002 → 200000002.00000000.
Boy `0` (ikinci satırda) → INVALID_INPUT.

## quantity-min
boy 1000, eL 1, eW 0, `decimals` 2: adet 1 → 1.00; `1.0` → 1.00; `2.0` → 2.00; `000003` → 3.00.
Adet `0`, `-0`, `1.5`, `` → INVALID_INPUT.

## edge-count-range
boy 1000, en 500, adet 1, `decimals` 1: (0,0) → 0.0; (2,2) → 3000 → 3.0; (`2.0`,`-0`) → 2.0; (`-0`,`0.00`) → 0.0;
(1,`2.00000000`) → 1000 + 1000 → 2.0. eL `3`, eL `1.5` → INVALID_INPUT.

## allowance-nonnegative
boy 1000, en 500, eL 2, eW 2, adet 1000, `decimals` 8. pay 0 → 3000 × 1000 / 1000 = 3000 → 3000.00000000; `-0` →
aynı; 0.00000001 → P = 3000.00000004 → 3000.00000004. Sabit `-0.00000001` → INVALID_INPUT.

## decimals-range
`decimals` 0, eL 1, adet 1: 1005 → 1.005 → 1; 1500 → 1.5 → 2; 2499.99999999 → 2.49999999999 → 2; 500 → 0.5 → 1;
2500 → 2.5 → 3.
`decimals` 8: boy 1 → 0.001 → 0.00100000; 0.00000001 → 10^-11 → 0.00000000; 0.000005 → 5 × 10^-9 tam yarı →
0.00000001; 0.0000049 → 4.9 × 10^-9 → 0.00000000. `decimals` `"1"` ve (satırsız tabloda) 9 → INVALID_INPUT.

## integer-digits-max
adet 10^8, eL 1, eW 0, `decimals` 2. boy 999999999999999999999999999.99999994 → × 10^8 / 1000 = × 10^5 =
99999999999999999999999999999999.994 → 99999999999999999999999999999999.99 (32 tam basamak).
boy …99.99999995 → …99.995 → yuvarlamayla 10^32 → INVALID_INPUT. adet 32 dokuz, boy 1001 → 1.001 × (10^32 − 1) >
10^32 → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı ölçüler dimensions-positive ve decimals-range vektörlerinde kesin işlendi. Boy `720.000000001` ve
pay sabiti `0.000000001` → INVALID_INPUT.

## no-rows
Satırsız tablo: columns + `bant`, rows []. Satırsızken `decimals` 9 ve boy kenarı sabiti `3` → INVALID_INPUT.

## half-up-tie
eL 1, adet 1, `decimals` 2: 1005 → 1.01; 2675 → 2.675 → 2.68; 15 → 0.015 → 0.02; 1004.99999999 → 1.00499999999 → 1.00.

## allowance-per-edge
boy 600, en 400, pay 30, adet 1, `decimals` 2: (2,2) → 2 × 630 + 2 × 430 = 2120 → 2.12; (1,0) → 630 → 0.63;
(0,0) → 0 → 0.00 (pay eklenmez).

## zero-result
`decimals` 0, boy 400, adet 1: (0,0) → 0; (1,0) → 0.4 → 0; boy 499.99999999 (1,0) → 0.49999999999 → 0.

## fixed-fraction-digits
`decimals` 3, eL 1, adet 1: 3680 → 3.680; 1000 → 1.000; 1 → 0.001.

## swapped-dimensions
boy 300, en 1005, adet 1, `decimals` 2: (0,1) → 1005 → 1.01; (1,0) → 300 → 0.30.

## decimal-forms
boy `0720.0`, en `560.000`, adet `02`, eL `1.0`, eW `00`, pay `0.0`: 720 × 2 = 1440 → 1.44.

## independent-rows
Örnek 1 satırları, Yan iki kez: her biri 1.44; Raf 2.29. `not` sütunundaki `` ve `x` aynen taşınır.

## exact-names
Boy sütunu `" "`, en sütunu `Boy`; `boy` adı geçmeyen sütun (boş hücre). eL 2, eW 2, adet 1: 2 × 100 + 2 × 50 = 300 →
0.30. `length_column` `Boy` iken tabloda yalnız `boy` → INVALID_INPUT.

## Geçersiz girdiler (sözleşme)
Çıkış adı tabloda var; boy ve en aynı sütun; sabit sayı (metin değil); eksik `decimals`; fazla alan (kenar kodu)
→ INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, boy, en, adet, el, ew, ondalik, cikti="bant", pay=None):
    girdi = {"table": tablo, "length_column": boy, "width_column": en, "quantity": adet, "length_edges": el,
             "width_edges": ew, "output_column": cikti, "decimals": ondalik}
    if pay is not None:
        girdi["allowance_mm"] = pay
    return girdi


SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
LW = ["L", "W"]
LWB = ["L", "W", "bant"]
# yalnız boy kenarı, adet 1: boy sütunu tek başına
TEK = lambda satirlar, ondalik: B(T(LW, satirlar), "L", "W", SAB("1"), SAB("1"), SAB("0"), ondalik)  # noqa: E731
ORNEK1 = [["Yan", "720", "560", "2"], ["Raf", "764", "540", "3"], ["Kapak", "1005", "300", "1"]]
ORNEK2 = [["K1", "600", "400", "4", "2", "1"], ["K2", "1030", "300", "1", "1.0", "0"],
          ["K3", "500", "500", "2", "0", "0"]]
ADET10 = [["A", "597", "397", "2", "0", "beyaz"], ["B", "716", "560", "1", "15", ""], ["C", "400", "300", "0", "2.5", "x"]]
INCE = [["0.00000001", "0.00000002"], ["0.00000001", "1"]]
ADET = [["1000", "500", "1"], ["1000", "500", "1.0"], ["1000", "500", "2.0"], ["1000", "500", "000003"]]
KENAR = [["1000", "500", "0", "0"], ["1000", "500", "2", "2"], ["1000", "500", "2.0", "-0"],
         ["1000", "500", "-0", "0.00"], ["1000", "500", "1", "2.00000000"]]
PAY = [["1000", "500", "0"], ["1000", "500", "-0"], ["1000", "500", "0.00000001"]]
SIFIR_ONDALIK = [["1005", "1"], ["1500", "1"], ["2499.99999999", "1"], ["500", "1"], ["2500", "1"]]
SEKIZ_ONDALIK = [["1", "1"], ["0.00000001", "1"], ["0.000005", "1"], ["0.0000049", "1"]]
BUYUK = "9" * 27 + ".99999994"
YARI = [["1005", "1"], ["2675", "1"], ["15", "1"], ["1004.99999999", "1"]]
KENAR_PAY = [["600", "400", "2", "2"], ["600", "400", "1", "0"], ["600", "400", "0", "0"]]
SIFIR = [["400", "1", "0", "0"], ["400", "1", "1", "0"], ["499.99999999", "1", "1", "0"]]
SABIT_BASAMAK = [["3680", "1"], ["1000", "1"], ["1", "1"]]
TERS = [["300", "1005", "0", "1"], ["300", "1005", "1", "0"]]
YAZIM = [["0720.0", "560.000", "02", "1.0", "00"]]
AYNI = [["Yan", "720", "560", "2", ""], ["Yan", "720", "560", "2", "x"], ["Raf", "764", "540", "3", ""]]
LWEE = ["L", "W", "eL", "eW"]
VEKTORLER = [
    {"id": "edges-constant", "case": "typical", "covers": ["edges-constant", "half-up-tie"],
     "oracle": "edges-constant",
     "input": B(T(["parca", "boy", "en", "adet"], ORNEK1), "boy", "en", SUT("adet"), SAB("1"), SAB("0"), 2,
                "bant_m"),
     "expected": SONUC(["parca", "boy", "en", "adet", "bant_m"], EK(ORNEK1, ["1.44", "2.29", "1.01"]))},
    {"id": "edges-column", "case": "typical", "covers": ["edges-column"], "oracle": "edges-column",
     "input": B(T(["kod", "L", "W", "n", "eL", "eW"], ORNEK2), "L", "W", SUT("n"), SUT("eL"), SUT("eW"), 1,
                pay=SAB("20")),
     "expected": SONUC(["kod", "L", "W", "n", "eL", "eW", "bant"], EK(ORNEK2, ["6.6", "1.1", "0.0"]))},
    {"id": "quantity-constant", "case": "typical", "covers": ["quantity-constant", "unreferenced-cells"],
     "oracle": "quantity-constant",
     "input": B(T(["kod", "boy", "en", "eL", "pay", "renk"], ADET10), "boy", "en", SAB("10"), SUT("eL"), SAB("2"),
                3, pay=SUT("pay")),
     "expected": SONUC(["kod", "boy", "en", "eL", "pay", "renk", "bant"], EK(ADET10, ["19.880", "18.810", "6.050"]))},
    # sınırlar
    {"id": "dimensions-tiny", "case": "boundary", "covers": ["dimensions-positive", "fraction-digits-max"],
     "oracle": "dimensions-positive",
     "input": B(T(LW, INCE), "L", "W", SAB("100000000000"), SAB("2"), SAB("2"), 8),
     "expected": SONUC(LWB, EK(INCE, ["6.00000000", "200000002.00000000"]))},
    {"id": "length-zero", "case": "invalid", "covers": ["dimensions-positive"], "oracle": "sozlesme",
     "input": TEK([["720", "1"], ["0", "1"]], 2)},
    {"id": "quantity-min", "case": "boundary", "covers": ["quantity-min"], "oracle": "quantity-min",
     "input": B(T(["L", "W", "n"], ADET), "L", "W", SUT("n"), SAB("1"), SAB("0"), 2),
     "expected": SONUC(["L", "W", "n", "bant"], EK(ADET, ["1.00", "1.00", "2.00", "3.00"]))},
    {"id": "quantity-zero", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": B(T(["L", "W", "n"], [["1000", "500", "1"], ["1000", "500", "0"]]), "L", "W", SUT("n"), SAB("1"),
                SAB("0"), 2)},
    {"id": "quantity-negative-zero", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": B(T(LW, [["1000", "500"]]), "L", "W", SAB("-0"), SAB("1"), SAB("0"), 2)},
    {"id": "quantity-fraction", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": B(T(["L", "W", "n"], [["1000", "500", "1.5"]]), "L", "W", SUT("n"), SAB("1"), SAB("0"), 2)},
    {"id": "quantity-empty", "case": "invalid", "covers": ["quantity-min"], "oracle": "sozlesme",
     "input": B(T(["L", "W", "n"], [["1000", "500", ""]]), "L", "W", SUT("n"), SAB("1"), SAB("0"), 2)},
    {"id": "edge-count-range", "case": "boundary", "covers": ["edge-count-range"], "oracle": "edge-count-range",
     "input": B(T(LWEE, KENAR), "L", "W", SAB("1"), SUT("eL"), SUT("eW"), 1),
     "expected": SONUC(LWEE + ["bant"], EK(KENAR, ["0.0", "3.0", "2.0", "0.0", "2.0"]))},
    {"id": "edge-count-three", "case": "invalid", "covers": ["edge-count-range"], "oracle": "sozlesme",
     "input": B(T(["kod", "L", "W", "n", "eL", "eW"], [["K1", "600", "400", "4", "3", "1"]] + ORNEK2[1:]), "L", "W",
                SUT("n"), SUT("eL"), SUT("eW"), 1, pay=SAB("20"))},
    {"id": "edge-count-fraction", "case": "invalid", "covers": ["edge-count-range"], "oracle": "sozlesme",
     "input": B(T(LWEE, [["600", "400", "1.5", "0"]]), "L", "W", SAB("1"), SUT("eL"), SUT("eW"), 1)},
    {"id": "allowance-bounds", "case": "boundary", "covers": ["allowance-nonnegative"],
     "oracle": "allowance-nonnegative",
     "input": B(T(["L", "W", "p"], PAY), "L", "W", SAB("1000"), SAB("2"), SAB("2"), 8, pay=SUT("p")),
     "expected": SONUC(["L", "W", "p", "bant"], EK(PAY, ["3000.00000000", "3000.00000000", "3000.00000004"]))},
    {"id": "allowance-negative", "case": "invalid", "covers": ["allowance-nonnegative"], "oracle": "sozlesme",
     "input": B(T(LW, [["600", "400"]]), "L", "W", SAB("1"), SAB("1"), SAB("1"), 2, pay=SAB("-0.00000001"))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": TEK(SIFIR_ONDALIK, 0),
     "expected": SONUC(LWB, EK(SIFIR_ONDALIK, ["1", "2", "2", "1", "3"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": TEK(SEKIZ_ONDALIK, 8),
     "expected": SONUC(LWB, EK(SEKIZ_ONDALIK, ["0.00100000", "0.00000000", "0.00000001", "0.00000000"]))},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(["kod", "L", "W", "n", "eL", "eW"], ORNEK2), "L", "W", SUT("n"), SUT("eL"), SUT("eW"), "1",
                pay=SAB("20"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(LW, [[BUYUK, "1"]]), "L", "W", SAB("100000000"), SAB("1"), SAB("0"), 2),
     "expected": SONUC(LWB, [[BUYUK, "1", N + ".99"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": B(T(LW, [["9" * 27 + ".99999995", "1"]]), "L", "W", SAB("100000000"), SAB("1"), SAB("0"), 2)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(LW, [["1001", "1"]]), "L", "W", SAB(N), SAB("1"), SAB("0"), 0)},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK([["720.000000001", "1"]], 2)},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": TEK([["720", "1"]], 2) | {"allowance_mm": SAB("0.000000001")}},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["kod", "L", "W", "n"], []), "L", "W", SUT("n"), SAB("2"), SAB("2"), 2, pay=SAB("0")),
     "expected": SONUC(["kod", "L", "W", "n", "bant"], [])},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": TEK([], 9)},
    {"id": "no-rows-bad-edge-constant", "case": "invalid", "covers": ["edge-count-range", "no-rows"],
     "oracle": "sozlesme", "input": B(T(LW, []), "L", "W", SAB("1"), SAB("3"), SAB("0"), 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": TEK(YARI, 2), "expected": SONUC(LWB, EK(YARI, ["1.01", "2.68", "0.02", "1.00"]))},
    {"id": "allowance-per-edge", "case": "edge", "covers": ["allowance-per-edge"], "oracle": "allowance-per-edge",
     "input": B(T(LWEE, KENAR_PAY), "L", "W", SAB("1"), SUT("eL"), SUT("eW"), 2, pay=SAB("30")),
     "expected": SONUC(LWEE + ["bant"], EK(KENAR_PAY, ["2.12", "0.63", "0.00"]))},
    {"id": "zero-result", "case": "edge", "covers": ["zero-result"], "oracle": "zero-result",
     "input": B(T(LWEE, SIFIR), "L", "W", SAB("1"), SUT("eL"), SUT("eW"), 0),
     "expected": SONUC(LWEE + ["bant"], EK(SIFIR, ["0", "0", "0"]))},
    {"id": "fixed-fraction-digits", "case": "edge", "covers": ["fixed-fraction-digits"],
     "oracle": "fixed-fraction-digits", "input": TEK(SABIT_BASAMAK, 3),
     "expected": SONUC(LWB, EK(SABIT_BASAMAK, ["3.680", "1.000", "0.001"]))},
    {"id": "swapped-dimensions", "case": "edge", "covers": ["swapped-dimensions"], "oracle": "swapped-dimensions",
     "input": B(T(LWEE, TERS), "L", "W", SAB("1"), SUT("eL"), SUT("eW"), 2),
     "expected": SONUC(LWEE + ["bant"], EK(TERS, ["1.01", "0.30"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(["L", "W", "n", "eL", "eW"], YAZIM), "L", "W", SUT("n"), SUT("eL"), SUT("eW"), 2,
                pay=SAB("0.0")),
     "expected": SONUC(["L", "W", "n", "eL", "eW", "bant"], EK(YAZIM, ["1.44"]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows", "unreferenced-cells"],
     "oracle": "independent-rows",
     "input": B(T(["parca", "boy", "en", "adet", "not"], AYNI), "boy", "en", SUT("adet"), SAB("1"), SAB("0"), 2),
     "expected": SONUC(["parca", "boy", "en", "adet", "not", "bant"], EK(AYNI, ["1.44", "1.44", "2.29"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unreferenced-cells"], "oracle": "exact-names",
     "input": B(T([" ", "Boy", "boy"], [["100", "50", ""]]), " ", "Boy", SAB("1"), SAB("2"), SAB("2"), 2, "Bant"),
     "expected": SONUC([" ", "Boy", "boy", "Bant"], [["100", "50", "", "0.30"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["boy", "en"], [["720", "560"]]), "Boy", "en", SAB("1"), SAB("1"), SAB("0"), 2)},
    # önkoşullar ve şema
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["boy", "en", "bant"], [["720", "560", ""]]), "boy", "en", SAB("1"), SAB("1"), SAB("0"), 2)},
    {"id": "same-source-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["s"], [["500"]]), "s", "s", SAB("1"), SAB("2"), SAB("2"), 2)},
    {"id": "constant-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": TEK([["720", "1"]], 2) | {"length_edges": {"constant": 2}}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in TEK([["720", "1"]], 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": TEK([["720", "1"]], 2) | {"edge_code": "1L2W"}},
]
