from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "sales-comparison-adjust"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply the sum of percentage adjustments to each comparable sale price, exactly, and append the adjusted "
            "price (and unit value when a quantity is given) rounded half-up as new columns of the shared table.")
GOVDE = (
    "Her satır bir emsaldir. Satırdaki emsal fiyatına (P), `adjustment_columns` sütunlarındaki yüzdelik düzeltme "
    "kalemlerinin toplamını (T = Σaᵢ) uygular: düzeltilmiş fiyat A = P × (1 + T/100). `quantity_column` verilmişse "
    "birim değer U = A / Q, yuvarlanmamış kesin A'dan hesaplanır. Kaynak: IRS Publication 561, karşılaştırmalı "
    "satışlar (comparable sales) yöntemi; düzeltmelerin toplamsal yüzde olarak uygulanması bu sözleşmenin "
    "seçimidir.\n\n"
    "Girdi: `table`, `price_column`, `adjustment_columns` (1–10 öğe, birbirinden farklı), `adjusted_column`, "
    "`decimals` (0–8 JSON tam sayısı) zorunlu; `quantity_column` ve `unit_value_column` isteğe bağlıdır ve ikisi "
    "birlikte verilir ya da ikisi birlikte verilmez; başka alan yoktur.\n\n"
    "- Adlar: `price_column`, düzeltme sütunları ve (verilmişse) `quantity_column` birbirinden farklıdır ve "
    "tabloda vardır; `adjusted_column` ve (verilmişse) `unit_value_column` boş değildir, tabloda yoktur ve "
    "birbirinden farklıdır. Adlar birebir, harf duyarlı ve kırpılmadan eşleşir; yalnız boşluktan oluşan ad "
    "geçerlidir.\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; `%` yazılmaz). "
    "P > 0; her düzeltme −100 < aᵢ ≤ 100; satırın toplamı T > −100; Q > 0. Boş hücre 0 sayılmaz, geçersizdir.\n"
    "- Kalemler toplanır, bileşik uygulanmaz. Hesap kesin kesirle yapılır; A ve U `decimals` kesir basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise "
    "nokta yok); sıfıra inen değer `0.00` biçiminde yazılır. Yazılan her değer en çok 32 tam basamaklıdır.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmez; `adjusted_column`, sonra (verilmişse) `unit_value_column` en "
    "sona eklenir. Adı geçmeyen sütunlar denetlenmez; yinelenen satırlar ayrı ayrı hesaplanır. Satırsız tablo: "
    "yalnız yeni sütun adları eklenir; `decimals` ve ad kuralları yine doğrulanır.\n\n"
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "price_column", "adjustment_columns", "adjusted_column", "decimals"],
    "dependentRequired": {"quantity_column": ["unit_value_column"], "unit_value_column": ["quantity_column"]},
    "description": ("Emsal tablosu, fiyat ve yüzdelik düzeltme sütunları, isteğe bağlı miktar sütunu, yeni "
                    "sütun adları ve kesir basamağı."),
    "properties": {
        "table": TABLO, "price_column": SUTUN_ADI,
        "adjustment_columns": {"type": "array", "minItems": 1, "maxItems": 10, "uniqueItems": True,
                               "items": SUTUN_ADI},
        "quantity_column": SUTUN_ADI, "adjusted_column": SUTUN_ADI, "unit_value_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-quantity", "without-quantity"]
SINIRLAR = ["adjustment-count", "adjustment-range", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "no-rows", "positive-price", "positive-quantity", "total-adjustment"]
UCLAR = ["additive-not-compound", "duplicate-rows", "equal-decimal-forms", "half-up-tie", "name-matching",
         "rounds-to-zero", "unit-from-exact", "unnamed-columns"]
KAPSAM = {
    "without-quantity": "Üç emsal, üç düzeltme kalemi; yalnız düzeltilmiş fiyat sütunu eklenir.",
    "with-quantity": "Fiyat, iki düzeltme ve alan: düzeltilmiş fiyat ve birim değer sütunları eklenir.",
    "adjustment-range": "Tek kalem `100` ve `-99.99999999` geçerli; `-100` ve `100.00000001` INVALID_INPUT.",
    "total-adjustment": "Her kalemi geçerli satırda T = −99.99999999 geçerli; T = −100 (`-60`, `-40`) ve T = −105 "
                        "(`-70`, `-35`) INVALID_INPUT; 10 kalemle T = 1000 geçerli.",
    "adjustment-count": "10 düzeltme sütunu geçerli; boş dizi, 11 öğe ve aynı adın iki kez yazılması "
                        "INVALID_INPUT.",
    "positive-price": "Fiyat `0.00000001` geçerli; `0` INVALID_INPUT.",
    "positive-quantity": "Miktar `0.00000001` ve `0.00000003` geçerli; `0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı A geçerli; çarpımla, yuvarlamayla ya da birim değerde 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "Fiyat, düzeltme ve miktarda 8 kesir basamağı geçerli; düzeltmede 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları eklenir; ad kuralı satırsız tabloda da denetlenir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 2.125 → 2.13, 200.125 → 200.13, 0.995 → 1.00, 2.5 → 3; yarıya "
                   "yakın ama yarı olmayan 2.12499999 → 2.12, 0.4999999999 → 0.",
    "unit-from-exact": "Birim değer yuvarlanmamış A'dan: 10.006 / 2 → 5.00 (yazılmış 10.01'den 5.01 olurdu), "
                       "100.0045 / 0.5 → 200.01, 1234.5 / 2 → 617 (decimals 0).",
    "rounds-to-zero": "A ya da U yuvarlamayla sıfıra inerse `0.00` yazılır; sıfıra inen A'dan U `4.40` çıkabilir.",
    "additive-not-compound": "`10`, `10`, `-10` toplamı 10 → × 1.10; bileşik çarpım (× 1.089) değil.",
    "equal-decimal-forms": "`0250000.00`, `-0`, `05`, `-0.0`, `002.50`, `000`, `-00.5` sayısal değeriyle "
                           "hesaplanır; hücreler olduğu gibi kalır.",
    "name-matching": "`Fiyat` ile `fiyat` farklı; `fiyat ` (sondaki boşluk) yeni ad olabilir; `\" \"` ve `\"  \"` "
                     "geçerli adlar; tabloda olmayan `fiyat` adı INVALID_INPUT.",
    "unnamed-columns": "Adı geçmeyen sütunlardaki boş hücre, `abc` ve `1e3` denetlenmez ve olduğu gibi kalır.",
    "duplicate-rows": "Aynı emsal iki kez yer alır; her satır ayrı hesaplanır, aynı sonucu verir.",
}
ORNEK_GECERLI = "without-quantity"
ORNEK_GECERSIZ = "total-minus-100"
OGRETI = ("Karşılaştırmalı satış yönteminde emsal fiyatı, değerlenen malla farkları için yüzdelik kalemlerle "
          "düzeltilir. Bu pakette kalemler toplanır ve fiyat bir kez (1 + T/100) ile çarpılır; bileşik uygulanmaz. "
          "Birim değer, yuvarlanmamış düzeltilmiş fiyattan hesaplanır. Toplam düzeltme −%100'e ulaşırsa ya da tek "
          "bir hücre kurala uymazsa bütün girdi reddedilir.")
KAYNAK = ("Yöntem: ABD Gelir İdaresi IRS Publication 561 \"Determining the Value of Donated Property\", "
          "karşılaştırmalı satışlar (comparable sales) bölümü (ABD devlet eseri, kamu malı); toplamsal yüzde "
          "düzeltme sözleşmenin seçimidir. Beklenen değerler beceri koşusundan önce elle hesaplandı; yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: T = Σaᵢ; A = P × (1 + T/100) kesin; U = A / Q kesin A'dan; sonra `decimals` basamağına half_up
(tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır. Çıktı sütunları girdi sütunları,
sonra `adjusted_column`, sonra (varsa) `unit_value_column`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmedeki başarı satırı).
- Adı geçmeyen sütunlardaki hücreler (boş dizgi dahil) denetlenmez.
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2` olur
  ve girdi geçerli hâle gelir. `"2"` ve `true` şemada tam sayı olmadığından geçersizdir.
- `quantity_column` ya da `unit_value_column` için JSON `null` değerinin "verilmemiş" mi sayılacağı sözleşmede
  yazmaz; vektör yazılmadı (şemada ad dizgi olmalıdır).

## without-quantity
decimals 2; sütunlar emsal, fiyat, konum, yas, durum, not; düzeltme konum, yas, durum.
K1: T = 4 − 2.5 + 1.25 = 2.75; 850000 × 1.0275 = 873375 → 873375.00.
K2: T = −3 + 0 − 1.75 = −4.75; 920000 × 0.9525 = 876300 → 876300.00.
K3: T = 2.2 + 1.1 + 0 = 3.3; 799999.99 × 1.033 = 826400 − 0.01033 = 826399.98967 → 826399.99.
`not` sütunundaki boş hücre, `abc` ve `1e3` denetlenmez.

## with-quantity
decimals 2; fiyat, konum, yas, alan.
S1: T = 5 − 2 = 3; 3600000 × 1.03 = 3708000 → 3708000.00; 3708000 / 120 = 30900 → 30900.00.
S2: T = −1.5 + 4.25 = 2.75; 2475000 × 1.0275 = 2543062.5 → 2543062.50; 2543062.5 / 95.5 = 26628.9267… → 26628.93.
S3: T = 0; 1000000 → 1000000.00; 1000000 / 3 = 333333.333… → 333333.33.
S1 yinelenir (son satır): aynı 3708000.00 ve 30900.00.

## adjustment-range
decimals 2, tek kalem. 50000 × (1 + 100/100) = 100000 → 100000.00.
100000000 × (1 − 0.9999999999) = 100000000 × 0.0000000001 = 0.01 → 0.01.
3 × 0.0000000001 = 0.0000000003 → 0.00.
Kalem `-100` ve `100.00000001` → INVALID_INPUT.

## total-adjustment
decimals 2, iki kalem. 300000000, −60, −39.99999999: T = −99.99999999 → 300000000 × 0.0000000001 = 0.03 → 0.03.
80, −50, 50: T = 0 → 80.00. (−60, −40): T = −100 → INVALID_INPUT. (−70, −35): her kalem geçerli ama T = −105 →
INVALID_INPUT.

## adjustment-count
On kalem d1…d10, decimals 2. 12.34, hepsi 100: T = 1000 → 12.34 × 11 = 135.74.
200, 1…10: T = 55 → 200 × 1.55 = 310 → 310.00.
1000000, hepsi −9.99999999: T = −99.9999999 → 1000000 × 0.000000001 = 0.001 → 0.00.
Boş dizi, 11 öğe, aynı ad iki kez → INVALID_INPUT.

## positive-quantity
decimals 2. 1, kalem 0, Q 0.00000001: A = 1 → 1.00; U = 100000000 → 100000000.00.
0.5, kalem −0.5, Q 0.00000003: A = 0.5 × 0.995 = 0.4975 → 0.50; U = 0.4975 / 0.00000003 = 16583333.333… →
16583333.33 (yazılmış 0.50'den 16666666.67 olurdu). Q `0` → INVALID_INPUT.

## decimals-range
decimals 0, miktarlı: 1234.5, kalem 0, Q 2: A = 1234.5 → tam yarı → 1235; U = 617.25 → 617 (yazılmış 1235'ten
617.5 → 618 olurdu). 999.49, kalem 0.05, Q 7: A = 999.49 × 1.0005 = 999.989745 → 1000; U = 142.8556… → 143.
decimals 8, miktarlı: 10, kalem 3.33333333, Q 3: A = 10 × 1.0333333333 = 10.333333333 → 10.33333333;
U = 3.4444444443333… → 3.44444444.
0.12345678, kalem 12.34567891, Q 0.00000001 (üçü de 8 kesir basamağı): A = 0.12345678 × 1.1234567891 =
0.12345678 + 0.0152415776514… = 0.1386983576514… → 9. basamak 7 → 0.13869836;
U = A × 100000000 = 13869835.7651425098… → 9. kesir basamağı 9 → 13869835.76514251.
decimals 9 → INVALID_INPUT (şema).

## integer-digits-max
N = 32 dokuz. decimals 0, tek kalem. N, 0 → N. 5×10^31, 99: 5×10^31 × 1.99 = 9.95×10^31 = 995 ve 29 sıfır
(32 basamak). N.4, 0 → N (0.4 < 0.5).
N, kalem 1: N × 1.01 ≈ 1.01×10^32 (33 basamak) → INVALID_INPUT.
N.5, kalem 0: half_up → 10^32 (33 basamak) → INVALID_INPUT.
N, kalem 0, Q 0.5: A = N geçerli, U = 2N (33 basamak) → INVALID_INPUT (tek aşan sonuç yeter).

## no-rows
fiyat, d1; rows []. Miktarsız: columns + duzeltilmis. Miktarlı (m): columns + duzeltilmis, birim. Satırsız
tabloda `adjustment_columns` içinde `price_column` → INVALID_INPUT.

## half-up-tie
decimals 2, tek kalem. 2.125, 0 → 2.13. 200 × 1.000625 = 200.125 → 200.13. 1 × 0.995 = 0.995 → 1.00.
0.5 × 0.01 = 0.005 → 0.01. 2.12499999 → 2.12 (yarının altında).
decimals 0: 5 × 0.5 = 2.5 → 3; 3 × 0.5 = 1.5 → 2; 1 × 0.5 = 0.5 → 1; 1 × (1 − 0.5000000001) = 0.4999999999 → 0;
1 × 0.5000000001 → 1.

## unit-from-exact
decimals 2, miktarlı. 10, 0.06, Q 2: A = 10.006 → 10.01; U = 5.003 → 5.00 (yazılmış 10.01'den 5.005 → 5.01
olurdu). 100, 0.0045, Q 0.5: A = 100.0045 → 100.00; U = 200.009 → 200.01 (yazılmıştan 200.00 olurdu).
4.99, 0.1, Q 0.002: A = 4.99499 → 4.99; U = 2497.495 → tam yarı → 2497.50 (yazılmıştan 2495.00 olurdu).

## rounds-to-zero
decimals 2, miktarlı. 0.00000001, 0, Q 1: A = U = 0.00000001 → 0.00, 0.00.
0.004, 10, Q 0.001: A = 0.0044 → 0.00; U = 4.4 → 4.40.
0.01, −99.99999999, Q 3: A = 0.01 × 0.0000000001 = 10^−12 → 0.00; U → 0.00. Negatif sıfır yok.
Fiyat `0` → INVALID_INPUT.

## additive-not-compound
decimals 2, üç kalem. 100000; 10, 10, −10: T = 10 → 110000.00 (bileşik 1.1 × 1.1 × 0.9 = 1.089 → 108900 olurdu).
200000; 20, −20, 0: T = 0 → 200000.00 (bileşik 192000). 50; 50, 50, −50: T = 50 → 75.00 (bileşik 56.25).

## equal-decimal-forms
decimals 2, miktarlı, üç kalem. 0250000.00; −0, 05, −0.0; Q 002.50: T = 5 → 262500.00; U = 262500 / 2.5 =
105000.00. 1.10000000; 000, −00.5, 0.50; Q 1.0: T = 0 → 1.10; U = 1.10. Hücreler olduğu gibi kalır.

## name-matching
Sütunlar `fiyat`, `Fiyat`, `" "`, `oran`; price `Fiyat`, kalem `" "`, miktar `oran`, yeni adlar `fiyat ` ve
`"  "` (iki boşluk). decimals 2. 100, 5, Q 4: A = 105 → 105.00; U = 26.25. 80, −12.5, Q 0.5: A = 70 → 70.00;
U = 140 → 140.00. `fiyat` sütunundaki `abc` ve boş hücre denetlenmez.
Tablo `Fiyat`, d iken price `fiyat` → tabloda yok → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731


def SC(tablo, fiyat, kalemler, ondalik, yeni="duzeltilmis", miktar=None, birim=None):
    girdi = {"table": tablo, "price_column": fiyat, "adjustment_columns": kalemler, "adjusted_column": yeni,
             "decimals": ondalik}
    if miktar is not None:
        girdi["quantity_column"] = miktar
    if birim is not None:
        girdi["unit_value_column"] = birim
    return girdi


def TEK(satirlar, ondalik=2):
    """fiyat, d1 tablosu; miktarsız."""
    return SC(T(["fiyat", "d1"], satirlar), "fiyat", ["d1"], ondalik)


def MIK(satirlar, ondalik=2):
    """fiyat, d1, m tablosu; miktarlı."""
    return SC(T(["fiyat", "d1", "m"], satirlar), "fiyat", ["d1"], ondalik, miktar="m", birim="birim")


F1 = ["fiyat", "d1", "duzeltilmis"]
F2 = ["fiyat", "d1", "m", "duzeltilmis", "birim"]
D3 = ["fiyat", "d1", "d2", "d3"]
D10 = ["d%d" % i for i in range(1, 11)]
N = "9" * 32
GECERSIZ = T(["fiyat", "d1", "d2"], [["100", "5", "-3"]])
K = [["K1", "850000", "4", "-2.5", "1.25", ""], ["K2", "920000", "-3", "0", "-1.75", "abc"],
     ["K3", "799999.99", "2.2", "1.1", "0", "1e3"]]
S = [["S1", "3600000", "5", "-2", "120"], ["S2", "2475000", "-1.5", "4.25", "95.5"],
     ["S3", "1000000", "0", "0", "3"], ["S1", "3600000", "5", "-2", "120"]]
ARALIK = [["50000", "100"], ["100000000", "-99.99999999"], ["3", "-99.99999999"]]
TOPLAM = [["300000000", "-60", "-39.99999999"], ["80", "-50", "50"]]
ON = [["12.34"] + ["100"] * 10, ["200"] + [str(i) for i in range(1, 11)], ["1000000"] + ["-9.99999999"] * 10]
QK = [["1", "0", "0.00000001"], ["0.5", "-0.5", "0.00000003"]]
O0 = [["1234.5", "0", "2"], ["999.49", "0.05", "7"]]
O8 = [["10", "3.33333333", "3"], ["0.12345678", "12.34567891", "0.00000001"]]
TAM = [[N, "0"], ["5" + "0" * 31, "99"], [N + ".4", "0"]]
YARI2 = [["2.125", "0"], ["200", "0.0625"], ["1", "-0.5"], ["0.5", "-99"], ["2.12499999", "0"]]
YARI0 = [["5", "-50"], ["3", "-50"], ["1", "-50"], ["1", "-50.00000001"], ["1", "-49.99999999"]]
KESIN = [["10", "0.06", "2"], ["100", "0.0045", "0.5"], ["4.99", "0.1", "0.002"]]
SIFIR = [["0.00000001", "0", "1"], ["0.004", "10", "0.001"], ["0.01", "-99.99999999", "3"]]
BILESIK = [["100000", "10", "10", "-10"], ["200000", "20", "-20", "0"], ["50", "50", "50", "-50"]]
BICIM = [["0250000.00", "-0", "05", "-0.0", "002.50"], ["1.10000000", "000", "-00.5", "0.50", "1.0"]]
AD_T = ["fiyat", "Fiyat", " ", "oran"]
AD_S = [["abc", "100", "5", "4"], ["", "80", "-12.5", "0.5"]]
VEKTORLER = [
    {"id": "without-quantity", "case": "typical", "covers": ["unnamed-columns", "without-quantity"],
     "oracle": "without-quantity",
     "input": SC(T(["emsal", "fiyat", "konum", "yas", "durum", "not"], K), "fiyat", ["konum", "yas", "durum"], 2),
     "expected": SONUC(["emsal", "fiyat", "konum", "yas", "durum", "not", "duzeltilmis"],
                       EK(K, ["873375.00", "876300.00", "826399.99"]))},
    {"id": "with-quantity", "case": "typical", "covers": ["duplicate-rows", "with-quantity"],
     "oracle": "with-quantity",
     "input": SC(T(["emsal", "fiyat", "konum", "yas", "alan"], S), "fiyat", ["konum", "yas"], 2,
                 miktar="alan", birim="birim"),
     "expected": SONUC(["emsal", "fiyat", "konum", "yas", "alan", "duzeltilmis", "birim"],
                       EK(S, ["3708000.00", "2543062.50", "1000000.00", "3708000.00"],
                          ["30900.00", "26628.93", "333333.33", "30900.00"]))},
    # sınırlar
    {"id": "adjustment-range-edges", "case": "boundary", "covers": ["adjustment-range"], "oracle": "adjustment-range",
     "input": TEK(ARALIK), "expected": SONUC(F1, EK(ARALIK, ["100000.00", "0.01", "0.00"]))},
    {"id": "adjustment-minus-100", "case": "invalid", "covers": ["adjustment-range"], "oracle": "sozlesme",
     "input": TEK([["100", "5"], ["100", "-100"]])},
    {"id": "adjustment-over-100", "case": "invalid", "covers": ["adjustment-range"], "oracle": "sozlesme",
     "input": TEK([["100", "100.00000001"]])},
    {"id": "total-just-above-min", "case": "boundary", "covers": ["total-adjustment"], "oracle": "total-adjustment",
     "input": SC(T(["fiyat", "d1", "d2"], TOPLAM), "fiyat", ["d1", "d2"], 2),
     "expected": SONUC(["fiyat", "d1", "d2", "duzeltilmis"], EK(TOPLAM, ["0.03", "80.00"]))},
    {"id": "total-minus-100", "case": "invalid", "covers": ["total-adjustment"], "oracle": "sozlesme",
     "input": SC(T(["fiyat", "d1", "d2"], [["100", "5", "-3"], ["100000", "-60", "-40"]]), "fiyat", ["d1", "d2"], 2)},
    {"id": "total-below-min", "case": "invalid", "covers": ["total-adjustment"], "oracle": "sozlesme",
     "input": SC(T(["fiyat", "d1", "d2"], [["100", "-70", "-35"]]), "fiyat", ["d1", "d2"], 2)},
    {"id": "ten-adjustments", "case": "boundary", "covers": ["adjustment-count", "total-adjustment"],
     "oracle": "adjustment-count",
     "input": SC(T(["fiyat"] + D10, ON), "fiyat", D10, 2),
     "expected": SONUC(["fiyat"] + D10 + ["duzeltilmis"], EK(ON, ["135.74", "310.00", "0.00"]))},
    {"id": "adjustments-empty", "case": "invalid", "covers": ["adjustment-count"], "oracle": "sozlesme",
     "input": SC(GECERSIZ, "fiyat", [], 2)},
    {"id": "adjustments-eleven", "case": "invalid", "covers": ["adjustment-count"], "oracle": "sozlesme",
     "input": SC(T(["fiyat"] + D10 + ["d11"], [["100"] + ["1"] * 11]), "fiyat", D10 + ["d11"], 2)},
    {"id": "adjustments-duplicate", "case": "invalid", "covers": ["adjustment-count"], "oracle": "sozlesme",
     "input": SC(GECERSIZ, "fiyat", ["d1", "d1"], 2)},
    {"id": "price-zero", "case": "invalid", "covers": ["positive-price"], "oracle": "sozlesme",
     "input": SC(T(["fiyat", "d1", "d2"], [["100", "5", "-3"], ["0", "5", "-3"]]), "fiyat", ["d1", "d2"], 2)},
    {"id": "quantity-tiny", "case": "boundary", "covers": ["positive-quantity"], "oracle": "positive-quantity",
     "input": MIK(QK), "expected": SONUC(F2, EK(QK, ["1.00", "0.50"], ["100000000.00", "16583333.33"]))},
    {"id": "quantity-zero", "case": "invalid", "covers": ["positive-quantity"], "oracle": "sozlesme",
     "input": MIK([["100", "5", "2"], ["100", "5", "0"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "unit-from-exact"],
     "oracle": "decimals-range", "input": MIK(O0, 0), "expected": SONUC(F2, EK(O0, ["1235", "1000"], ["617", "143"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": MIK(O8, 8),
     "expected": SONUC(F2, EK(O8, ["10.33333333", "0.13869836"], ["3.44444444", "13869835.76514251"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEK([["100", "5"]], 9)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": TEK(TAM, 0), "expected": SONUC(F1, EK(TAM, [N, "995" + "0" * 29, N]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEK([["100", "5"], [N, "1"]], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": TEK([[N + ".5", "0"]], 0)},
    {"id": "unit-integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": MIK([[N, "0", "0.5"]], 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK([["100", "5.123456789"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": TEK([]), "expected": SONUC(F1, [])},
    {"id": "no-rows-with-quantity", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": MIK([]), "expected": SONUC(F2, [])},
    {"id": "no-rows-price-in-adjustments", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SC(T(["fiyat", "d1"], []), "fiyat", ["d1", "fiyat"], 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": TEK(YARI2), "expected": SONUC(F1, EK(YARI2, ["2.13", "200.13", "1.00", "0.01", "2.12"]))},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie", "input": TEK(YARI0, 0), "expected": SONUC(F1, EK(YARI0, ["3", "2", "1", "0", "1"]))},
    {"id": "unit-from-exact", "case": "edge", "covers": ["unit-from-exact"], "oracle": "unit-from-exact",
     "input": MIK(KESIN),
     "expected": SONUC(F2, EK(KESIN, ["10.01", "100.00", "4.99"], ["5.00", "200.01", "2497.50"]))},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["positive-price", "rounds-to-zero", "unit-from-exact"],
     "oracle": "rounds-to-zero", "input": MIK(SIFIR),
     "expected": SONUC(F2, EK(SIFIR, ["0.00", "0.00", "0.00"], ["0.00", "4.40", "0.00"]))},
    {"id": "additive-not-compound", "case": "edge", "covers": ["additive-not-compound"],
     "oracle": "additive-not-compound", "input": SC(T(D3, BILESIK), "fiyat", ["d1", "d2", "d3"], 2),
     "expected": SONUC(D3 + ["duzeltilmis"], EK(BILESIK, ["110000.00", "200000.00", "75.00"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": SC(T(D3 + ["m"], BICIM), "fiyat", ["d1", "d2", "d3"], 2, miktar="m", birim="birim"),
     "expected": SONUC(D3 + ["m", "duzeltilmis", "birim"], EK(BICIM, ["262500.00", "1.10"], ["105000.00", "1.10"]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unnamed-columns"], "oracle": "name-matching",
     "input": SC(T(AD_T, AD_S), "Fiyat", [" "], 2, yeni="fiyat ", miktar="oran", birim="  "),
     "expected": SONUC(AD_T + ["fiyat ", "  "], EK(AD_S, ["105.00", "70.00"], ["26.25", "140.00"]))},
    {"id": "price-case-mismatch", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": SC(T(["Fiyat", "d"], [["100", "5"]]), "fiyat", ["d"], 2)},
    # önkoşullar ve şema
    {"id": "empty-adjustment-cell", "case": "invalid", "oracle": "sozlesme",
     "input": SC(T(["fiyat", "d1", "d2"], [["100", "5", "-3"], ["100", "5", ""]]), "fiyat", ["d1", "d2"], 2)},
    {"id": "quantity-without-unit", "case": "invalid", "oracle": "sozlesme",
     "input": SC(T(["fiyat", "d1", "m"], [["100", "5", "2"]]), "fiyat", ["d1"], 2, miktar="m")},
    {"id": "quantity-in-adjustments", "case": "invalid", "oracle": "sozlesme",
     "input": SC(GECERSIZ, "fiyat", ["d1", "d2"], 2, miktar="d2", birim="birim")},
    {"id": "adjusted-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": SC(GECERSIZ, "fiyat", ["d1"], 2, yeni="d2")},
    {"id": "adjusted-equals-unit", "case": "invalid", "oracle": "sozlesme",
     "input": MIK([["100", "5", "2"]]) | {"unit_value_column": "duzeltilmis"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**SC(GECERSIZ, "fiyat", ["d1", "d2"], 2), "mode": "multiplicative"}},
]
