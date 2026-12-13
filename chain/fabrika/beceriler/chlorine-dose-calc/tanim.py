from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "chlorine-dose-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute pure chlorine demand in kg per day from flow and applied dose per row, and optionally the "
            "product feed rate in L per hour from active percent and density, exactly. Use it for dosing checks.")
GOVDE = (
    "Her satırda debi ve hedef dozdan saf klor ihtiyacını (kg/gün), istekte ürün etkin madde oranı ve yoğunluğu "
    "verilmişse ürün besleme debisini (L/saat) hesaplar ve yeni sütunlar olarak en sona ekler.\n\n"
    "Girdi: `table`, `flow_column`, `flow_unit` (`m3/h` ya da `m3/d`, birebir), `dose_column`, `decimals` (0–8 "
    "tam sayı) zorunlu; `product_percent` ve `product_density` isteğe bağlı ama ya ikisi birlikte ya hiçbiri; "
    "başka alan yok; `flow_column` ile `dose_column` farklıdır.\n\n"
    "Birimler ve aralıklar: debi m³/saat ya da m³/gün, Q ≥ 0; doz mg/L (= g/m³), doz ≥ 0; `product_percent` "
    "kütlece yüzde, 0 < p ≤ 100; `product_density` kg/L, > 0. Ürün alanları JSON metnidir (sayı ya da `null` "
    "geçersiz) ve satır olmasa da doğrulanır. `-0` sıfırdır.\n\n"
    "Hesap: Q_gün = Q × 24 (`m3/h`) ya da Q (`m3/d`); `chlorine_kg_per_day` = Q_gün × doz / 1000; "
    "`product_l_per_h` = kg/gün / (p / 100) / yoğunluk / 24. Ara adımlar kesin kesirdir; ürün debisi yuvarlanmamış "
    "kg/gün değerinden hesaplanır. Her sonuç bir kez `decimals` basamağına `half_up` yuvarlanır, tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz.\n\n"
    "Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `chlorine_kg_per_day` ve ürün alanları verilmişse "
    "`product_l_per_h`. Eklenecek adlar tabloda birebir varsa girdi geçersizdir; ürün alanları yokken "
    "`product_l_per_h` sütunu sorun değildir. Satırlar bağımsızdır. Satırsız tablo: yalnız yeni sütun adları "
    "eklenir, alanlar yine denetlenir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; sütun adları birebir, harf duyarlı "
    "eşlenir; adı geçen sütunlar tabloda var; her satır başlık genişliğinde; yalnız adı geçen sütunların hücreleri "
    "denetlenir. Yuvarlanmış bir sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "flow_column", "flow_unit", "dose_column", "decimals"],
    "description": "Tablo, debi ve doz sütunlarının adları, debi birimi, isteğe bağlı ürün etkin madde yüzdesi ve "
                   "yoğunluğu (ikisi birlikte) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "flow_column": SUTUN_ADI, "dose_column": SUTUN_ADI,
        "flow_unit": {"enum": ["m3/h", "m3/d"]},
        "product_percent": {"type": "string", "pattern": ONDALIK},
        "product_density": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
    "dependentRequired": {"product_percent": ["product_density"], "product_density": ["product_percent"]},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["daily-no-product", "daily-with-product", "hourly-no-product", "hourly-with-product"]
SINIRLAR = ["decimals-range", "flow-unit-values", "fraction-digits-max", "integer-digits-max", "no-rows",
            "product-density-positive", "product-fields-together", "product-percent-range", "zero-values"]
UCLAR = ["equal-decimal-forms", "exact-chain", "half-up-tie", "independent-rows", "name-matching", "negative-zero",
         "not-a-tie", "product-column-without-product"]
KAPSAM = {
    "hourly-with-product": "`m3/h`, ürün alanları var: iki yeni sütun (sözleşme örneği 1, %12.5, 1.2 kg/L).",
    "daily-no-product": "`m3/d`, ürün alanları yok: yalnız `chlorine_kg_per_day` (sözleşme örneği 2).",
    "hourly-no-product": "`m3/h`, ürün alanları yok: Q × 24 × doz / 1000.",
    "daily-with-product": "`m3/d`, ürün alanları var (%10, 1.15 kg/L): ürün debisi /24 ile L/saat.",
    "flow-unit-values": "Yalnız `m3/h` ve `m3/d` birebir; `m3/day`, `M3/h` ve satırsız tabloda `\" m3/h\"` "
                        "INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "product-percent-range": "p `100` ve `0.00000001` geçerli; `0` ve `100.00000001` INVALID_INPUT; JSON `null` "
                             "INVALID_INPUT.",
    "product-density-positive": "Yoğunluk `0.00000001` geçerli; `0` ve JSON sayısı `1.2` INVALID_INPUT.",
    "product-fields-together": "Yalnız yüzde ya da yalnız yoğunluk (satırsız tabloda da) INVALID_INPUT.",
    "zero-values": "Debi ve doz için `0`, `-0`, `-0.0` geçerli (sonuç sıfır); `-0.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı kg/gün ve ürün debisi geçerli; 33 basamak ya da yuvarlamayla 10^32 "
                          "INVALID_INPUT; yalnız ürün debisinin taşması da INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler ve ürün alanları geçerli; 9 kesir basamaklı doz "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: 1 ya da 2 yeni sütun adı, `rows` boş.",
    "half-up-tie": "Kesin değer tam yarıysa sıfırdan uzağa: 0.405 → `0.41`, 0.045 → `0.05`, 3.08625 → `3.0863`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan: 0.40499999… → `0.40`, 0.40500000… → `0.41`, 0.0125 → `0.01`.",
    "negative-zero": "`-0` ve `-0.0` hücreler sıfır sonuç verir; `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`0125.00`, `2.0`, `012.50`, `1.20` değerleriyle hesaplanır; hücreler değişmez.",
    "exact-chain": "Ürün debisi yuvarlanmamış kg/gün'den: kg/gün `0.00` yazılırken ürün `0.01` ve `0.02`.",
    "name-matching": "`Doz` ile `doz` ayrı; `\" \"` adlı sütun debi olarak kullanılır; `Chlorine_kg_per_day` sorun "
                     "değil; adı geçmeyen sütunlardaki boş ve harfli hücreler aynen kopyalanır.",
    "product-column-without-product": "Ürün alanları yokken tablodaki `product_l_per_h` girdi sütunu olarak kalır.",
    "independent-rows": "Birebir aynı iki satır ayrı ayrı hesaplanır, birleştirilmez.",
}
ORNEK_GECERLI = "hourly-with-product"
ORNEK_GECERSIZ = "percent-only"
OGRETI = ("Saf klor kütlesi debi çarpı dozdur: 1 mg/L = 1 g/m³ olduğundan m³/gün × mg/L / 1000 = kg/gün. Saatlik "
          "debi önce 24 ile günlüğe çevrilir. Ürün debisi saf kütlenin etkin madde oranına ve yoğunluğa bölümüdür, "
          "24'e bölünerek L/saat olur ve yuvarlanmamış kg/gün değerinden hesaplanır. Yüzde ve yoğunluk ya birlikte "
          "verilir ya hiç verilmez.")
KAYNAK = ("Kütle dengesi: kütle debisi = hacim debisi × derişim; 1 mg/L = 1 g/m³ (SI birim tanımları, NIST SP 811, "
          "kamu malı); ürün kütlesi = saf kütle / (p/100), ürün hacmi = ürün kütlesi / yoğunluk. Ürün değerleri "
          "örneklerde uydurmadır. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve yalnız aritmetik "
          "denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Q_gün = Q × 24 (`m3/h`) ya da Q (`m3/d`); kg/gün = Q_gün × doz / 1000;
L/saat = kg/gün / (p/100) / yoğunluk / 24. Her değer kesin kesirden bir kez `decimals` basamağına yarımda
sıfırdan uzağa yuvarlandı. Kısa yol: p 12.5, yoğunluk 1.2 için L/saat = kg/gün · 8 / 1.2 / 24 = kg/gün / 3.6.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütunlar en sona sözleşmedeki sırayla eklenir.
- `decimals` için `2.0` geçersiz sayılır (sözleşme), ama vektör yazılmadı: vectors.json JCS ile yazıldığından
  `2.0` tam sayı `2` olur ve girdi geçerli hâle gelir.
- Yinelenen JSON anahtarı INVALID_JSON'dur; nesne olarak yazılamadığı için vektör yok.
- Doz ve ürün yoğunluğu için üst sınır yoktur; yalnız desen (32 tam, 8 kesir basamağı) sınırlar.

## hourly-with-product
Sözleşme örneği 1, decimals 2. Giriş: 125 × 24 = 3000; 3000 × 2 / 1000 = 6 → 6.00; 6 / 3.6 = 1.6666… → 1.67.
Depo: 40.5 × 24 = 972; 972 × 1.5 / 1000 = 1.458 → 1.46; 1.458 / 3.6 = 0.405 tam yarı → 0.41.

## daily-no-product
Sözleşme örneği 2, decimals 4. A 5000 × 0.8 / 1000 = 4 → 4.0000; B 1234.5 × 2.5 / 1000 = 3.08625 tam yarı →
3.0863; C 0 → 0.0000.

## hourly-no-product
decimals 3. H1: 10 × 24 = 240; × 0.5 / 1000 = 0.12 → 0.120. H2: 2.75 × 24 = 66; × 4 / 1000 = 0.264 → 0.264.
H3: 0.4 × 24 = 9.6; × 1.25 / 1000 = 0.012 → 0.012.

## daily-with-product
p 10, yoğunluk 1.15, decimals 2. L/saat = kg / 0.1 / 1.15 / 24 = kg · 10 / 27.6.
A: 2400 × 1.2 / 1000 = 2.88 → 2.88; 28.8 / 27.6 = 1.0434782… → 1.04.
B: 860 × 3 / 1000 = 2.58 → 2.58; 25.8 / 27.6 = 0.9347826… → 0.93.

## flow-unit-values
Geçerli değerler yukarıdaki dört bölüm vektöründe (`m3/h` ve `m3/d`). `m3/day`, `M3/h`, satırsızken `" m3/h"`
→ INVALID_INPUT.

## decimals-range
Örnek 1 verisi. decimals 0: Giriş 6 → 6, 1.666… → 2; Depo 1.458 → 1, 0.405 → 0 (kesilen 0.405 < yarı).
decimals 8: Giriş 6.00000000, 1.66666666|66… → 1.66666667; Depo 1.45800000, 0.40500000. decimals 9 →
INVALID_INPUT.

## product-percent-range
p 100, yoğunluk 1, `m3/d`, decimals 4. L/saat = kg / 24.
X: 1000 × 1 / 1000 = 1 → 1.0000; 1 / 24 = 0.041666… → 0.0417. Y: 24 × 1000 / 1000 = 24 → 24.0000; 1 → 1.0000.
Küçük uç (p 0.00000001) integer-digits-max vektöründe. Geçersiz: p `0`, `100.00000001`, `null`.

## product-density-positive
Yoğunluk 0.00000001 integer-digits-max vektöründe. Geçersiz: `0`, JSON sayısı 1.2.

## product-fields-together
Geçerli ikililer bölüm vektörlerinde. Yalnız `product_percent` (satırlı) ve yalnız `product_density` (satırsız)
→ INVALID_INPUT.

## zero-values
`m3/h`, p 12.5, yoğunluk 1.2, decimals 2. Satırlar (q, doz): (0, 2), (-0, 2), (10, 0), (10, -0), (-0.0, -0) →
kg/gün 0 ve L/saat 0, hepsi 0.00. Geçersiz: debi `-0.00000001`, doz `-0.00000001`.

## integer-digits-max
Vektör A (`m3/d`, ürün yok, decimals 0). N = 32 dokuz. N × 1000 / 1000 = N → N; N.4 → N.4 → N.
Vektör B (`m3/h`, p 0.00000001, yoğunluk 0.00000001, decimals 2): T: Q 1, doz D = 17 dokuz.
kg/gün = 24 · D / 1000 = 2399999999999999.976 → 2399999999999999.98.
L/saat = kg / 10^-10 / 10^-8 / 24 = 24 · D · 10^15 / 24 = D · 10^15 = 99999999999999999000000000000000 (32
basamak) → 99999999999999999000000000000000.00. U: Q 0, doz 5 → 0.00, 0.00.
Geçersiz: A'da doz 10000 → 10N (33 basamak); Q = N.5 → N.5 tam yarı → 10^32 (33 basamak); B'de doz 10^17 →
kg/gün 2400000000000000.00 sığar ama L/saat 10^32 (33 basamak).

## fraction-digits-max
`m3/d`, p 12.50000000, yoğunluk 1.20000000, decimals 8. F1: Q 0.00000001, doz 0.00000001 → 10^-16 / 1000 =
10^-19 → 0.00000000; L/saat 0.00000000. F2: Q 1000.00000000, doz 2.50000000 → 2.5 → 2.50000000;
2.5 / 3.6 = 0.69444444|44… → 0.69444444. Geçersiz: doz `2.500000001`.

## no-rows
Örnek 3: nokta, q, doz + chlorine_kg_per_day, product_l_per_h; rows []. Ürün alanları yokken: tesis, gunluk, mgL +
chlorine_kg_per_day; rows [].

## half-up-tie
`m3/h`, p 12.5, yoğunluk 1.2, decimals 2.
Depo (40.5, 1.5): 1.458 → 1.46; 0.405 tam yarı → 0.41 (`half_even` 0.40).
D4 (1.875, 1): 1.875 × 24 = 45; 45 × 1 / 1000 = 0.045 tam yarı → 0.05 (`half_even` 0.04); L/saat 0.045 / 3.6 =
0.0125 → kesilen 0.25 < yarı → 0.01.

## not-a-tie
Aynı vektör. D2 (40.5, 1.49999999): kg = 972 × 1.49999999 / 1000 = 1.45799999028 → 1.46; L/saat =
1.45799999028 / 3.6 = 0.40499999730 → 0.40. D3 (40.5, 1.50000001): kg 1.45800000972 → 1.46; L/saat 0.40500000270
→ 0.41.

## negative-zero
zero-values vektöründeki `-0` ve `-0.0` hücreler: 0.00.

## equal-decimal-forms
Örnek 1 Giriş'in eşit yazımları: q `0125.00`, doz `2.0`, p `012.50`, yoğunluk `1.20`, `m3/h`, decimals 2 → 6.00,
1.67. Hücreler olduğu gibi kalır.

## exact-chain
`m3/h`, p 1, yoğunluk 1, decimals 2. L/saat = kg / 0.01 / 1 / 24 = kg · 100 / 24.
(1, 0.1): kg = 24 × 0.1 / 1000 = 0.0024 → 0.00; L/saat = 0.24 / 24 = 0.01 → 0.01.
(1, 0.2): kg 0.0048 → 0.00; L/saat 0.02 → 0.02. Yazılan 0.00'dan hesaplansaydı 0.00 olurdu.

## name-matching
Sütunlar Doz, " ", doz, Q, Chlorine_kg_per_day; flow " ", dose doz, `m3/d`, decimals 1.
r1: 200 × 3 / 1000 = 0.6 → 0.6. r2: 50.5 × 0.2 / 1000 = 0.0101 → 0.0. Doz, Q, Chlorine_kg_per_day hücreleri
(`x`, boş, `1e2`, `abc`) denetlenmez, kopyalanır.

## product-column-without-product
Sütunlar nokta, q, doz, product_l_per_h (`eski`); ürün alanı yok; `m3/h`, decimals 3. İki aynı satır N, 5, 2:
5 × 24 = 120; 120 × 2 / 1000 = 0.24 → 0.240, iki satıra ayrı ayrı. product_l_per_h girdi sütunu yerinde kalır.

## independent-rows
product-column-without-product vektöründeki iki aynı satır; birleştirme ya da toplama yok.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
KG = ["chlorine_kg_per_day"]
KGL = KG + ["product_l_per_h"]


def CL(tablo, birim, ondalik, yuzde=None, yogunluk=None, debi="q", doz="doz"):
    girdi = {"table": tablo, "flow_column": debi, "flow_unit": birim, "dose_column": doz, "decimals": ondalik}
    if yuzde is not None:
        girdi["product_percent"] = yuzde
    if yogunluk is not None:
        girdi["product_density"] = yogunluk
    return girdi


N = "9" * 32
D17 = "9" * 17
O1C = ["nokta", "q", "doz"]
O1R = [["Giriş", "125", "2"], ["Depo", "40.5", "1.5"]]
O1 = lambda ondalik=2, satirlar=O1R, **k: CL(T(O1C, satirlar), "m3/h", ondalik, "12.5", "1.2", **k)  # noqa: E731
O2C = ["tesis", "gunluk", "mgL"]
O2R = [["A", "5000", "0.8"], ["B", "1234.5", "2.5"], ["C", "0", "3"]]
O2 = lambda satirlar=O2R: CL(T(O2C, satirlar), "m3/d", 4, debi="gunluk", doz="mgL")  # noqa: E731
SAATLIK = [["H1", "10", "0.5"], ["H2", "2.75", "4"], ["H3", "0.4", "1.25"]]
GUNLUK = [["A", "2400", "1.2"], ["B", "860", "3"]]
YUZ = [["X", "1000", "1"], ["Y", "24", "1000"]]
SIFIR = [["a", "0", "2"], ["b", "-0", "2"], ["c", "10", "0"], ["d", "10", "-0"], ["e", "-0.0", "-0"]]
TAMA = [["A1", N, "1000"], ["A2", N + ".4", "1000"]]
TAMB = [["T", "1", D17], ["U", "0", "5"]]
KESIR = [["F1", "0.00000001", "0.00000001"], ["F2", "1000.00000000", "2.50000000"]]
YARI = [["Depo", "40.5", "1.5"], ["D2", "40.5", "1.49999999"], ["D3", "40.5", "1.50000001"], ["D4", "1.875", "1"]]
BICIM = [["Giriş", "0125.00", "2.0"]]
ZINCIR = [["Z1", "1", "0.1"], ["Z2", "1", "0.2"]]
ADC = ["Doz", " ", "doz", "Q", "Chlorine_kg_per_day"]
ADR = [["x", "200", "3", "", "abc"], ["", "50.5", "0.2", "1e2", " "]]
URC = ["nokta", "q", "doz", "product_l_per_h"]
URR = [["N", "5", "2", "eski"], ["N", "5", "2", "eski"]]
VEKTORLER = [
    {"id": "hourly-with-product", "case": "typical", "covers": ["flow-unit-values", "half-up-tie",
                                                                "hourly-with-product"],
     "oracle": "hourly-with-product", "input": O1(),
     "expected": SONUC(O1C + KGL, EK(O1R, [["6.00", "1.67"], ["1.46", "0.41"]]))},
    {"id": "daily-no-product", "case": "typical", "covers": ["daily-no-product", "flow-unit-values", "half-up-tie"],
     "oracle": "daily-no-product", "input": O2(),
     "expected": SONUC(O2C + KG, EK(O2R, [["4.0000"], ["3.0863"], ["0.0000"]]))},
    {"id": "hourly-no-product", "case": "typical", "covers": ["hourly-no-product"], "oracle": "hourly-no-product",
     "input": CL(T(O1C, SAATLIK), "m3/h", 3),
     "expected": SONUC(O1C + KG, EK(SAATLIK, [["0.120"], ["0.264"], ["0.012"]]))},
    {"id": "daily-with-product", "case": "typical", "covers": ["daily-with-product"], "oracle": "daily-with-product",
     "input": CL(T(O1C, GUNLUK), "m3/d", 2, "10", "1.15"),
     "expected": SONUC(O1C + KGL, EK(GUNLUK, [["2.88", "1.04"], ["2.58", "0.93"]]))},
    # sınırlar
    {"id": "flow-unit-day-word", "case": "invalid", "covers": ["flow-unit-values"], "oracle": "sozlesme",
     "input": {**O1(), "flow_unit": "m3/day"}},
    {"id": "flow-unit-case", "case": "invalid", "covers": ["flow-unit-values"], "oracle": "sozlesme",
     "input": {**O1(), "flow_unit": "M3/h"}},
    {"id": "flow-unit-space-no-rows", "case": "invalid", "covers": ["flow-unit-values", "no-rows"],
     "oracle": "sozlesme", "input": {**O1(satirlar=[]), "flow_unit": " m3/h"}},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(0), "expected": SONUC(O1C + KGL, EK(O1R, [["6", "2"], ["1", "0"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(8),
     "expected": SONUC(O1C + KGL, EK(O1R, [["6.00000000", "1.66666667"], ["1.45800000", "0.40500000"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme", "input": O1(9)},
    {"id": "percent-hundred", "case": "boundary", "covers": ["product-percent-range"],
     "oracle": "product-percent-range", "input": CL(T(O1C, YUZ), "m3/d", 4, "100", "1"),
     "expected": SONUC(O1C + KGL, EK(YUZ, [["1.0000", "0.0417"], ["24.0000", "1.0000"]]))},
    {"id": "percent-zero", "case": "invalid", "covers": ["product-percent-range"], "oracle": "sozlesme",
     "input": {**O1(), "product_percent": "0"}},
    {"id": "percent-above-hundred", "case": "invalid", "covers": ["product-percent-range"], "oracle": "sozlesme",
     "input": {**O1(), "product_percent": "100.00000001"}},
    {"id": "percent-null", "case": "invalid", "covers": ["product-percent-range"], "oracle": "sozlesme",
     "input": {**O1(), "product_percent": None}},
    {"id": "product-density-zero", "case": "invalid", "covers": ["product-density-positive"], "oracle": "sozlesme",
     "input": {**O1(), "product_density": "0"}},
    {"id": "product-density-number", "case": "invalid", "covers": ["product-density-positive"],
     "oracle": "sozlesme", "input": {**O1(), "product_density": 1.2}},
    {"id": "percent-only", "case": "invalid", "covers": ["product-fields-together"], "oracle": "sozlesme",
     "input": {k: v for k, v in O1().items() if k != "product_density"}},
    {"id": "density-only-no-rows", "case": "invalid", "covers": ["no-rows", "product-fields-together"],
     "oracle": "sozlesme", "input": {k: v for k, v in O1(satirlar=[]).items() if k != "product_percent"}},
    {"id": "zero-values", "case": "boundary", "covers": ["negative-zero", "zero-values"], "oracle": "zero-values",
     "input": O1(satirlar=SIFIR), "expected": SONUC(O1C + KGL, EK(SIFIR, [["0.00", "0.00"]] * 5))},
    {"id": "flow-negative", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": O1(satirlar=[O1R[0], ["Depo", "-0.00000001", "1.5"]])},
    {"id": "dose-negative", "case": "invalid", "covers": ["zero-values"], "oracle": "sozlesme",
     "input": O1(satirlar=[["Giriş", "125", "-0.00000001"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": CL(T(O1C, TAMA), "m3/d", 0),
     "expected": SONUC(O1C + KG, EK(TAMA, [[N], [N]]))},
    {"id": "integer-digits-max-product", "case": "boundary",
     "covers": ["integer-digits-max", "product-density-positive", "product-percent-range"],
     "oracle": "integer-digits-max", "input": CL(T(O1C, TAMB), "m3/h", 2, "0.00000001", "0.00000001"),
     "expected": SONUC(O1C + KGL, EK(TAMB, [["2399999999999999.98", D17 + "000000000000000.00"],
                                            ["0.00", "0.00"]]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CL(T(O1C, [["A1", N, "10000"]]), "m3/d", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": CL(T(O1C, [["A1", N + ".5", "1000"]]), "m3/d", 0)},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CL(T(O1C, [["T", "1", "1" + "0" * 17]]), "m3/h", 2, "0.00000001", "0.00000001")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": CL(T(O1C, KESIR), "m3/d", 8, "12.50000000", "1.20000000"),
     "expected": SONUC(O1C + KGL, EK(KESIR, [["0.00000000", "0.00000000"], ["2.50000000", "0.69444444"]]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": O1(satirlar=[["Depo", "40.5", "2.500000001"]])},
    {"id": "no-rows-with-product", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1(satirlar=[]), "expected": SONUC(O1C + KGL, [])},
    {"id": "no-rows-no-product", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O2(satirlar=[]), "expected": SONUC(O2C + KG, [])},
    # uçlar
    {"id": "ties-and-near-ties", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "half-up-tie",
     "input": O1(satirlar=YARI),
     "expected": SONUC(O1C + KGL, EK(YARI, [["1.46", "0.41"], ["1.46", "0.40"], ["1.46", "0.41"], ["0.05", "0.01"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": CL(T(O1C, BICIM), "m3/h", 2, "012.50", "1.20"),
     "expected": SONUC(O1C + KGL, EK(BICIM, [["6.00", "1.67"]]))},
    {"id": "exact-chain", "case": "edge", "covers": ["exact-chain"], "oracle": "exact-chain",
     "input": CL(T(O1C, ZINCIR), "m3/h", 2, "1", "1"),
     "expected": SONUC(O1C + KGL, EK(ZINCIR, [["0.00", "0.01"], ["0.00", "0.02"]]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": CL(T(ADC, ADR), "m3/d", 1, debi=" "),
     "expected": SONUC(ADC + KG, EK(ADR, [["0.6"], ["0.0"]]))},
    {"id": "product-column-without-product", "case": "edge",
     "covers": ["independent-rows", "product-column-without-product"], "oracle": "product-column-without-product",
     "input": CL(T(URC, URR), "m3/h", 3), "expected": SONUC(URC + KG, EK(URR, [["0.240"], ["0.240"]]))},
    # alanlar ve önkoşullar
    {"id": "dose-empty", "case": "invalid", "oracle": "sozlesme",
     "input": O1(satirlar=[O1R[0], ["Depo", "40.5", ""]])},
    {"id": "dose-same-as-flow", "case": "invalid", "oracle": "sozlesme", "input": O1(doz="q")},
    {"id": "new-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": CL(T(O1C + KG, [["Giriş", "125", "2", "x"]]), "m3/d", 2)},
    {"id": "product-name-in-table-with-product", "case": "invalid", "oracle": "sozlesme",
     "input": CL(T(URC, URR), "m3/h", 3, "12.5", "1.2")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1(), "demand": "0.5"}},
]
