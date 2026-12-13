from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-allocate-by-weight"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split one total amount across table rows in proportion to a weight column with the largest remainder "
            "(Hamilton) method, in exact units of 10^-decimals, and append the shares as a new column summing to the total.")
GOVDE = (
    "Tek bir toplam tutarı (`amount`) tablonun `weight_column` ağırlıklarına göre en büyük kalan (Hamilton) "
    "yöntemiyle `decimals` biriminin (10^−`decimals`) katları olarak satırlara dağıtır ve payı `output_column` "
    "adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez; payların toplamı her zaman tam tutardır. "
    "Bir satır bir pay sahibidir; tutar sütun değil tek parametredir. Gruplama, birden çok tutar, ağırlık hesabı ve "
    "en az/en çok pay sınırı yoktur.\n\n"
    "Birimler: paylar tutarın birimindedir; ağırlık birimsizdir (yalnız oranları önemlidir). Tutar ve ağırlıklar "
    "ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; baştaki sıfırlar geçerlidir).\n\n"
    "Hesap (kesin kesir, kayan nokta yok): U = T × 10^d; her satırda kota qᵢ = U × wᵢ / W, taban bᵢ = ⌊qᵢ⌋, kalan "
    "rᵢ = qᵢ − bᵢ; artan L = U − Σbᵢ birim, kalanı en büyük L satıra birer birim verilir; eşit kalanda tablo "
    "sırasında önce gelen satır önce alır; bir satır en çok bir ek birim alır. Sıfır ağırlıklı satırın payı her "
    "zaman sıfırdır. Pay tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz.\n\n"
    "Önkoşullar: `amount` metin, ≥ 0 ve değerce en çok `decimals` kesir basamaklı (T × 10^d tam sayı); `decimals` "
    "0–8 JSON tam sayısı; her ağırlık hücresi desene uyar ve ≥ 0; toplam ağırlık W > 0; satırsız tablo geçersiz; "
    "`weight_column` tabloda var, `output_column` tabloda yok; sütun adları birebir eşlenir (harf duyarlı, kırpma "
    "yok; boş ad geçersiz). Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "amount", "decimals", "output_column"],
    "description": "Tablo, ağırlık sütunu, dağıtılacak tek tutar, birim kesir basamağı ve yeni pay sütununun adı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "amount": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["exact-quotas", "largest-remainder"]
SINIRLAR = ["amount-precision", "amount-sign", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "row-count", "weight-sign", "weight-sum"]
UCLAR = ["amount-below-unit", "column-name-exact", "equal-decimal-forms", "extreme-ratio", "max-leftover",
         "remainder-not-weight", "scale-invariance", "tie-table-order", "untouched-columns", "zero-weight-row"]
KAPSAM = {
    "largest-remainder": "Kotalar kesirli; artan birimler kalanı en büyük satırlara birer birim gider "
                         "(ortak gider dağıtımı, tam birimli dağıtım).",
    "exact-quotas": "Bütün kotalar tam sayı; artan birim yok, pay kesin orandır.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "amount-precision": "Tutar değerce en çok `decimals` kesir basamağı taşır: `1000.500` (d 2) ve `10.0` (d 0) "
                        "geçerli; `100.005` (d 2) INVALID_INPUT.",
    "amount-sign": "`0` ve `-0` tutar geçerli (bütün paylar sıfır); hemen dışı `-0.01` ve JSON sayısı tutar "
                   "INVALID_INPUT.",
    "weight-sign": "`0` ve `-0` ağırlık geçerli; hemen dışı `-0.00000001` INVALID_INPUT.",
    "weight-sum": "Bütün ağırlıklar sıfırsa INVALID_INPUT; tek pozitif ağırlık `0.00000001` bütün tutarı alır.",
    "row-count": "Satırsız tablo (`amount` `0` olsa da) INVALID_INPUT; tek satır bütün tutarı alır.",
    "integer-digits-max": "32 tam basamaklı tutar geçerli ve paylar 32 basamağa sığar; 33 tam basamaklı tutar "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı tutar ve ağırlık geçerli; 9 kesir basamaklı ağırlık INVALID_INPUT.",
    "tie-table-order": "Eşit kalanlarda tablo sırasında önce gelen satır birimi alır (1/3, 1/2 ve 5/7 eşitlikleri).",
    "remainder-not-weight": "Ek birim ağırlığa değil kalana göre gider: en büyük ağırlıklı satır ek birim almayabilir.",
    "zero-weight-row": "Sıfır ağırlıklı satır tablonun başında olsa ve eşitlik bulunsa da pay `0` alır.",
    "amount-below-unit": "Tutar satır sayısından az birim: ilk satırlar birer birim, kalanlar sıfır alır.",
    "max-leftover": "Artan birim sayısı en büyük değeri L = satır sayısı − 1 alır.",
    "scale-invariance": "Ağırlıklar yalnız oranlarıyla etkilidir: `0.00000002`,`0.00000001` ile `2`,`1` aynı paylar.",
    "equal-decimal-forms": "`0120`, `085.50`, `94.50000000`, `0.00`, `01000.00` gibi yazımlar değerleriyle "
                           "işlenir; hücreler olduğu gibi kalır.",
    "untouched-columns": "Diğer sütunlardaki boş ve sayı olmayan hücreler taşınır; yinelenen kimlikli satırlar "
                         "ayrı pay sahibidir; ağırlık sütunu ortada olabilir.",
    "column-name-exact": "Sütun adları birebir eşlenir: yalnız boşluk `\" \"` ağırlık sütunu, `pay` varken `Pay` "
                         "yeni sütun olarak geçerli.",
    "extreme-ratio": "32 basamaklı ağırlık yanında `1` ağırlık: küçük kalan birim almaz.",
}
ORNEK_GECERLI = "building-service-charge"
ORNEK_GECERSIZ = "no-rows"
OGRETI = ("Tutar önce en küçük birime (10^−decimals) çevrilir, her satırın kesin kotası tabana indirilir ve "
          "artan birimler kalanı en büyük satırlara birer birim dağıtılır; eşit kalanda tablo sırası belirler. "
          "Paylar toplamı her zaman tam tutardır. Sıfır ağırlıklı satır hiçbir zaman birim almaz.")
KAYNAK = ("En büyük kalan (Hamilton/Vinton) yöntemi; ABD Nüfus Sayım Bürosu (U.S. Census Bureau) \"Methods of "
          "Apportionment\" açıklaması (federal hükümet yayını, kamu malı; 1850 tarihli 9 Stat. 428). Sandalyenin "
          "yerini en küçük para birimi alır; eşitlik bozma kuralı sözleşmenindir. Beklenen paylar beceri koşusundan "
          "önce elle (kota, taban, kalan, artan birim) hesaplandı; ayrıca yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile kotalar ve toplamlar karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

N32 = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: U = T × 10^d; W = Σwᵢ; qᵢ = U × wᵢ / W (kesin kesir); bᵢ = ⌊qᵢ⌋; rᵢ = qᵢ − bᵢ; L = U − Σbᵢ.
Kalanı en büyük L satır birer birim alır; eşit kalanda tablo sırasında önce gelen önce alır. Pay = (bᵢ + eᵢ) / 10^d,
tam d kesir basamağıyla yazılır. Her vektörde Σ pay = T denetlendi.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız not):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir (sözleşme örnekleriyle aynı).
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olarak serileşir ve girdi geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı, yerine metin `"2"` sınandı.
- `-0.0`, `-0.00` gibi eksi işaretli kesirli sıfır yazımları sözleşmede adıyla geçmiyor (yalnız `-0`); bu
  yazımlarla tutar ya da ağırlık vektörü yazılmadı.

## building-service-charge
Sözleşme örnek 1. W = 120 + 85.5 + 94.5 + 0 + 50 = 350; U = 1000 × 100 = 100000.
A: 100000 × 120 / 350 = 34285 5/7; B: 24428 4/7; C: 27000; D: 0; E: 14285 5/7.
Σb = 34285 + 24428 + 27000 + 0 + 14285 = 99998; L = 2. Kalanlar 5/7 (A), 4/7 (B), 0, 0, 5/7 (E): A ve E eşit,
ikisi de B'den büyük → A ve E birer birim. Paylar 342.86, 244.28, 270.00, 0.00, 142.86; toplam 1000.00.

## rent-exact-quotas
m² 45, 60, 75; W = 180; T = 1500.00, d 2 → U = 150000. q = 150000 × 45/180 = 37500; × 60/180 = 50000;
× 75/180 = 62500. Hepsi tam; L = 0. Paylar 375.00, 500.00, 625.00 (toplam 1500.00).

## integer-units
Ağırlık 3, 5, 7; W = 15; T = 250, d 0 → U = 250. q = 50; 83 1/3; 116 2/3. Σb = 249, L = 1; en büyük kalan
2/3 (H3). Paylar 50, 83, 117 (toplam 250).

## decimals-range
d 8, T = 1.00000001 → U = 100000001; üç eşit ağırlık: q = 33333333 2/3; Σb = 99999999; L = 2 → ilk iki satır.
Paylar 0.33333334, 0.33333334, 0.33333333 (toplam 1.00000001).
d 0, T = 10.0 (değeri 10) → U = 10; ağırlık 1, 3 → q = 2.5, 7.5; b = 2, 7; L = 1; kalanlar 1/2 eşit → ilk satır.
Paylar 3, 7 (nokta yazılmaz).
d 9, d -1 ve metin `"2"` → INVALID_INPUT.

## amount-precision
d 2, T = 1000.500 (değerce 2 kesir basamağı) → U = 100050; üç eşit ağırlık: q = 33350 tam; L = 0.
Paylar 333.50 × 3. T = 100.005 (d 2) → T × 100 = 10000.5 tam değil → INVALID_INPUT.

## amount-sign
T = 0, d 2, ağırlık 3, 1 → U = 0, bütün paylar 0.00 (sözleşme örnek 5).
T = -0, d 0, ağırlık 1, 2 → U = 0, paylar 0, 0 (`-0` yazılmaz).
T = -0.01 (d 2) negatif → INVALID_INPUT. T JSON sayısı 1000 → INVALID_INPUT.

## weight-sign
Ağırlık `-0.00000001` (en küçük negatif) → INVALID_INPUT. `0` ve `-0` geçerli: zero-weight-row bölümü.

## weight-sum
Ağırlıklar 0, -0, 0.0 → W = 0 → INVALID_INPUT.
Ağırlıklar 0, 0.00000001, 0; T = 12.34, d 2 → U = 1234; W = 0.00000001; q = 0, 1234, 0; L = 0.
Paylar 0.00, 12.34, 0.00.

## row-count
Satırsız tablo, T = 0 → INVALID_INPUT. Tek satır ağırlık 5, T = 99.99, d 2 → U = 9999, q = 9999 → 99.99.

## integer-digits-max
T = 32 dokuz ve `.99`, d 2 → U = 10^34 − 1 (tek). Ağırlık 1, 1: q = (10^34 − 1)/2 → b = 5×10^33 − 1 her satırda,
r = 1/2 eşit; Σb = 10^34 − 2, L = 1 → ilk satır. Pay 1 = 5×10^33 birim = 5 ve 31 sıfır, `.00` (32 tam basamak);
pay 2 = 5×10^33 − 1 birim = 4 ve 31 dokuz, `.99`. Toplam = 10^32 − 0.01 = T.
T = 1 ve 32 sıfır (33 tam basamak) → desene uymaz → INVALID_INPUT.

## fraction-digits-max
T = 1.00000001 (8 kesir basamağı, d 8) ve ağırlık 0.00000001 (weight-sum) geçerli.
Ağırlık 0.000000001 (9 kesir basamağı) → INVALID_INPUT.

## tie-table-order
Sözleşme örnek 2: W = 3, U = 10000, q = 3333 1/3 × 3; L = 1 → X: 33.34, Y: 33.33, Z: 33.33.

## half-remainders
Sözleşme örnek 3: W = 4, U = 10, q = 5, 2.5, 2.5, 0; L = 1; Q ve R eşit 1/2 → Q. Paylar 5, 3, 2, 0.

## remainder-not-weight
Ağırlık 10, 1, 1; W = 12; T = 1, d 1 → U = 10. q = 100/12 = 8 1/3; 10/12 = 5/6; 5/6. Σb = 8, L = 2.
Kalanlar 1/3, 5/6, 5/6 → b ve c alır; en büyük ağırlıklı a almaz. Paylar 0.8, 0.1, 0.1 (toplam 1.0).

## zero-weight-row
Ağırlık 0, 1, 1, 1, -0; W = 3; T = 1, d 0 → U = 1. q = 0, 1/3, 1/3, 1/3, 0; L = 1; pozitif kalanlar eşit →
ilk pozitif satır a. Baştaki z (0) ve sondaki y (-0) almaz. Paylar 0, 1, 0, 0, 0.

## amount-below-unit
Sözleşme örnek 4: yedi eşit ağırlık, T = 0.05, d 2 → U = 5; q = 5/7, b = 0, L = 5 → ilk beş 0.01, son iki 0.00.

## max-leftover
Üç eşit ağırlık, T = 0.02, d 2 → U = 2; q = 2/3, b = 0, L = 2 (= satır sayısı − 1) → 0.01, 0.01, 0.00.

## scale-invariance
Ağırlık 0.00000002, 0.00000001; W = 0.00000003; T = 10, d 0 → U = 10. q = 6 2/3, 3 1/3; L = 1 → ilk satır.
Paylar 7, 3 (ağırlık 2, 1 ya da 200, 100 ile de aynı: q oranı 2/3, 1/3).

## equal-decimal-forms
Örnek 1 değerlerinin başka yazımları: 0120 = 120, 085.50 = 85.5, 94.50000000 = 94.5, 0.00 = 0, 50.000 = 50;
T = 01000.00 = 1000, d 2. Hesap building-service-charge ile aynı: 342.86, 244.28, 270.00, 0.00, 142.86.
Ağırlık hücreleri olduğu gibi kalır.

## untouched-columns
Sütunlar daire, w, not; satırlar D1/1/boş, D1/1/abc, D2/1/` - `. T = 0.10, d 2 → U = 10; W = 3; q = 3 1/3 × 3;
L = 1 → ilk satır. Paylar 0.04, 0.03, 0.03. Yinelenen D1 iki ayrı pay sahibi; not sütunu denetlenmez.

## column-name-exact
Sütunlar `pay`, ` ` (tek boşluk), `Not`; weight_column ` `, output_column `Pay`. Ağırlık 1, 3; W = 4; T = 2, d 1
→ U = 20; q = 5, 15 tam. Paylar 0.5, 1.5; yeni sütun `Pay` sona eklenir (`pay` ile karışmaz).

## extreme-ratio
Ağırlık 32 dokuz ve 1; W = 10^32. T = 1, d 2 → U = 100. q_a = 100 − 10^−30 → b = 99, r = 1 − 10^−30;
q_b = 10^−30 → b = 0, r = 10^−30. L = 1 → a. Paylar 1.00, 0.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, agirlik, tutar, ondalik, cikti="s": {  # noqa: E731
    "table": tablo, "weight_column": agirlik, "amount": tutar, "decimals": ondalik, "output_column": cikti}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, paylar: [s + [p] for s, p in zip(satirlar, paylar)]  # noqa: E731
KW = ["k", "w"]
KWS = ["k", "w", "s"]
UC = [["a", "1"], ["b", "1"], ["c", "1"]]
ORNEK1 = [["A", "120"], ["B", "85.5"], ["C", "94.5"], ["D", "0"], ["E", "50"]]
ORNEK1_PAY = ["342.86", "244.28", "270.00", "0.00", "142.86"]
BICIM = [["A", "0120"], ["B", "085.50"], ["C", "94.50000000"], ["D", "0.00"], ["E", "50.000"]]
KIRA = [["K1", "45"], ["K2", "60"], ["K3", "75"]]
HAT = [["H1", "3"], ["H2", "5"], ["H3", "7"]]
YEDI = [[k, "1"] for k in "abcdefg"]
SIFIRLI = [["z", "0"], ["a", "1"], ["b", "1"], ["c", "1"], ["y", "-0"]]
DAIRE = [["D1", "1", ""], ["D1", "1", "abc"], ["D2", "1", " - "]]
ADLAR = [["x", "1", ""], ["y", "3", "n"]]
VEKTORLER = [
    {"id": "building-service-charge", "case": "typical", "covers": ["largest-remainder", "tie-table-order"],
     "oracle": "building-service-charge",
     "input": B(T(["bolum", "agirlik"], ORNEK1), "agirlik", "1000", 2, "pay"),
     "expected": SONUC(["bolum", "agirlik", "pay"], EK(ORNEK1, ORNEK1_PAY))},
    {"id": "rent-exact-quotas", "case": "typical", "covers": ["exact-quotas"], "oracle": "rent-exact-quotas",
     "input": B(T(["kiraci", "m2"], KIRA), "m2", "1500.00", 2, "kira"),
     "expected": SONUC(["kiraci", "m2", "kira"], EK(KIRA, ["375.00", "500.00", "625.00"]))},
    {"id": "integer-units", "case": "typical", "covers": ["largest-remainder"], "oracle": "integer-units",
     "input": B(T(["hat", "agirlik"], HAT), "agirlik", "250", 0, "pay"),
     "expected": SONUC(["hat", "agirlik", "pay"], EK(HAT, ["50", "83", "117"]))},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": B(T(KW, UC), "w", "1.00000001", 8),
     "expected": SONUC(KWS, EK(UC, ["0.33333334", "0.33333334", "0.33333333"]))},
    {"id": "decimals-zero-amount-form", "case": "boundary",
     "covers": ["amount-precision", "decimals-range", "tie-table-order"], "oracle": "decimals-range",
     "input": B(T(KW, [["a", "1"], ["b", "3"]]), "w", "10.0", 0),
     "expected": SONUC(KWS, [["a", "1", "3"], ["b", "3", "7"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KW, UC), "w", "1", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KW, UC), "w", "1", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KW, UC), "w", "1", "2")},
    {"id": "amount-trailing-zeros", "case": "boundary", "covers": ["amount-precision", "exact-quotas"],
     "oracle": "amount-precision", "input": B(T(KW, UC), "w", "1000.500", 2),
     "expected": SONUC(KWS, EK(UC, ["333.50", "333.50", "333.50"]))},
    {"id": "amount-precision-over", "case": "invalid", "covers": ["amount-precision"], "oracle": "sozlesme",
     "input": B(T(KW, UC), "w", "100.005", 2)},
    {"id": "amount-zero", "case": "boundary", "covers": ["amount-sign"], "oracle": "amount-sign",
     "input": B(T(["w"], [["3"], ["1"]]), "w", "0", 2),
     "expected": SONUC(["w", "s"], [["3", "0.00"], ["1", "0.00"]])},
    {"id": "amount-negative-zero", "case": "boundary", "covers": ["amount-sign"], "oracle": "amount-sign",
     "input": B(T(["w"], [["1"], ["2"]]), "w", "-0", 0),
     "expected": SONUC(["w", "s"], [["1", "0"], ["2", "0"]])},
    {"id": "amount-negative-smallest", "case": "invalid", "covers": ["amount-sign"], "oracle": "sozlesme",
     "input": B(T(KW, UC), "w", "-0.01", 2)},
    {"id": "amount-json-number", "case": "invalid", "covers": ["amount-sign"], "oracle": "sozlesme",
     "input": B(T(KW, UC), "w", 1000, 2)},
    {"id": "weight-negative-smallest", "case": "invalid", "covers": ["weight-sign"], "oracle": "sozlesme",
     "input": B(T(KW, [["a", "1"], ["b", "-0.00000001"]]), "w", "10", 2)},
    {"id": "weight-sum-zero", "case": "invalid", "covers": ["weight-sum"], "oracle": "sozlesme",
     "input": B(T(KW, [["a", "0"], ["b", "-0"], ["c", "0.0"]]), "w", "10", 2)},
    {"id": "weight-sum-smallest", "case": "boundary", "covers": ["fraction-digits-max", "weight-sum"],
     "oracle": "weight-sum", "input": B(T(KW, [["a", "0"], ["b", "0.00000001"], ["c", "0"]]), "w", "12.34", 2),
     "expected": SONUC(KWS, [["a", "0", "0.00"], ["b", "0.00000001", "12.34"], ["c", "0", "0.00"]])},
    {"id": "no-rows", "case": "invalid", "covers": ["row-count"], "oracle": "sozlesme",
     "input": B(T(KW, []), "w", "0", 2)},
    {"id": "single-row", "case": "boundary", "covers": ["row-count"], "oracle": "row-count",
     "input": B(T(KW, [["tek", "5"]]), "w", "99.99", 2),
     "expected": SONUC(KWS, [["tek", "5", "99.99"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "tie-table-order"],
     "oracle": "integer-digits-max", "input": B(T(KW, [["a", "1"], ["b", "1"]]), "w", N32 + ".99", 2),
     "expected": SONUC(KWS, [["a", "1", "5" + "0" * 31 + ".00"], ["b", "1", "4" + "9" * 31 + ".99"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(KW, UC), "w", "1" + "0" * 32, 0)},
    {"id": "weight-fraction-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(KW, [["a", "1"], ["b", "0.000000001"]]), "w", "1", 2)},
    # uçlar
    {"id": "tie-table-order", "case": "edge", "covers": ["tie-table-order"], "oracle": "tie-table-order",
     "input": B(T(KW, [["X", "1"], ["Y", "1"], ["Z", "1"]]), "w", "100", 2),
     "expected": SONUC(KWS, [["X", "1", "33.34"], ["Y", "1", "33.33"], ["Z", "1", "33.33"]])},
    {"id": "half-remainders", "case": "edge", "covers": ["tie-table-order", "zero-weight-row"],
     "oracle": "half-remainders",
     "input": B(T(KW, [["P", "2"], ["Q", "1"], ["R", "1"], ["S", "0"]]), "w", "10", 0),
     "expected": SONUC(KWS, [["P", "2", "5"], ["Q", "1", "3"], ["R", "1", "2"], ["S", "0", "0"]])},
    {"id": "remainder-not-weight", "case": "edge", "covers": ["remainder-not-weight"],
     "oracle": "remainder-not-weight", "input": B(T(KW, [["a", "10"], ["b", "1"], ["c", "1"]]), "w", "1", 1),
     "expected": SONUC(KWS, [["a", "10", "0.8"], ["b", "1", "0.1"], ["c", "1", "0.1"]])},
    {"id": "zero-weight-first", "case": "edge", "covers": ["tie-table-order", "weight-sign", "zero-weight-row"],
     "oracle": "zero-weight-row", "input": B(T(KW, SIFIRLI), "w", "1", 0),
     "expected": SONUC(KWS, EK(SIFIRLI, ["0", "1", "0", "0", "0"]))},
    {"id": "amount-below-unit", "case": "edge", "covers": ["amount-below-unit"], "oracle": "amount-below-unit",
     "input": B(T(KW, YEDI), "w", "0.05", 2),
     "expected": SONUC(KWS, EK(YEDI, ["0.01"] * 5 + ["0.00"] * 2))},
    {"id": "max-leftover", "case": "edge", "covers": ["max-leftover"], "oracle": "max-leftover",
     "input": B(T(KW, UC), "w", "0.02", 2), "expected": SONUC(KWS, EK(UC, ["0.01", "0.01", "0.00"]))},
    {"id": "scale-invariance", "case": "edge", "covers": ["scale-invariance"], "oracle": "scale-invariance",
     "input": B(T(KW, [["a", "0.00000002"], ["b", "0.00000001"]]), "w", "10", 0),
     "expected": SONUC(KWS, [["a", "0.00000002", "7"], ["b", "0.00000001", "3"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(["bolum", "agirlik"], BICIM), "agirlik", "01000.00", 2, "pay"),
     "expected": SONUC(["bolum", "agirlik", "pay"], EK(BICIM, ORNEK1_PAY))},
    {"id": "untouched-columns", "case": "edge", "covers": ["tie-table-order", "untouched-columns"],
     "oracle": "untouched-columns", "input": B(T(["daire", "w", "not"], DAIRE), "w", "0.10", 2, "pay"),
     "expected": SONUC(["daire", "w", "not", "pay"], EK(DAIRE, ["0.04", "0.03", "0.03"]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": B(T(["pay", " ", "Not"], ADLAR), " ", "2", 1, "Pay"),
     "expected": SONUC(["pay", " ", "Not", "Pay"], EK(ADLAR, ["0.5", "1.5"]))},
    {"id": "extreme-ratio", "case": "edge", "covers": ["extreme-ratio", "integer-digits-max"],
     "oracle": "extreme-ratio", "input": B(T(KW, [["a", N32], ["b", "1"]]), "w", "1", 2),
     "expected": SONUC(KWS, [["a", N32, "1.00"], ["b", "1", "0.00"]])},
    # önkoşullar ve şema
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["bolum", "agirlik"], ORNEK1), "agirlik", "1000", 2, "agirlik")},
    {"id": "weight-column-unknown", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KW, UC), "W", "1", 2)},
    {"id": "weight-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KW, [["a", "1"], ["b", ""]]), "w", "1", 2)},
    {"id": "weight-cell-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KW, [["a", "1"], ["b", " 2"]]), "w", "1", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(KW, UC), "w", "1", 2), "group_column": "k"}},
    {"id": "missing-output", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(KW, UC), "weight_column": "w", "amount": "1", "decimals": 2}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KW, [["a", "1"], ["b"]]), "w", "1", 2)},
]
