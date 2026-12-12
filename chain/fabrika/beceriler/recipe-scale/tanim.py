from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "recipe-scale"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Scale recipe component quantities by the target batch over base batch ratio, exactly, and append the "
            "scaled quantity rounded half-up to 8 decimals in shortest form as a new column of the shared table.")
GOVDE = (
    "Her satırda bir reçete bileşeninin miktarını hedef parti / taban parti oranıyla çarpar ve ölçeklenmiş miktarı "
    "`output_column` adıyla tablonun sonuna ekler: x = miktar × `target_batch` / `base_batch`. Yalnız bu çarpma "
    "adımıdır; gösterim yuvarlaması zincirde sonraki `table-column-round` adımının işidir.\n\n"
    "Girdi: `table`, `quantity_column`, `base_batch`, `target_batch`, `output_column`; beşi de zorunlu, başka alan "
    "yok. `base_batch` ve `target_batch` aynı birimde, > 0 ondalık metindir ve satır olmasa da doğrulanır (`0`, "
    "`-0`, `-5`, `\"\"`, JSON sayısı geçersiz). Birim dönüşümü yoktur; sonuç miktar sütununun birimindedir.\n\n"
    "Miktar hücreleri ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç) ve ≥ 0'dır; `-0` sıfırdır ve "
    "geçerlidir; boş hücre, `+1`, ` 5`, `1.`, `.5`, `1e3` geçersizdir. Hesap kesindir; x 8 kesir basamağına "
    "`half_up` ile yuvarlanır (`0.000000005` → `0.00000001`) ve en kısa biçimde yazılır: sondaki kesir sıfırları "
    "ve boş kalan nokta atılır, tam kısım en az bir basamaktır, sıfır `0` yazılır. Yuvarlamadan sonra tam kısım "
    "32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları aynı sırayla, sonuna `output_column`; satırlar girdi sırasıyla; diğer hücreler "
    "birebir korunur. Satırsız tablo: yalnız sütun adı eklenir. Sütun adları harf duyarlı, kırpmasız birebir "
    "karşılaştırılır; yalnız boşluktan oluşan ad geçerlidir. `quantity_column` tabloda vardır, `output_column` "
    "yoktur; adı geçmeyen sütunlar denetlenmez; yinelenen satırlar bağımsız ölçeklenir. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "quantity_column", "base_batch", "target_batch", "output_column"],
    "description": "Reçete tablosu, miktar sütunu, taban ve hedef parti büyüklüğü (aynı birim), yeni sütun adı.",
    "properties": {
        "table": TABLO, "quantity_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "base_batch": {"type": "string", "pattern": ONDALIK},
        "target_batch": {"type": "string", "pattern": ONDALIK},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["exact-ratio", "repeating-ratio", "scale-down"]
SINIRLAR = ["batch-positive", "fraction-digits-max", "half-up-8th", "integer-digits-max", "no-rows",
            "quantity-nonnegative"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "names-exact", "negative-zero", "shortest-form",
         "unchecked-columns"]
KAPSAM = {
    "exact-ratio": "k = 250 / 100 = 2.5: sonlu ondalık sonuçlar (sözleşme örneği 1).",
    "repeating-ratio": "k = 10 / 3: sonu gelmeyen kesir 8 basamakta `half_up` (sözleşme örneği 2).",
    "scale-down": "k = 100 / 250 = 0.4: küçültme; 9 basamaklı çarpım 8 basamağa yuvarlanır.",
    "batch-positive": "`base_batch` ya da `target_batch` 0.00000001 geçerli; `0`, `-0`, `-5`, boş metin ve JSON "
                      "sayısı INVALID_INPUT.",
    "quantity-nonnegative": "Miktar `0`, `-0`, `0.00000000`, `-0.0` geçerli (`0` yazılır); `-0.00000001` "
                            "INVALID_INPUT.",
    "half-up-8th": "8. basamakta tam yarı yukarı (`0.000000005` → `0.00000001`, `0.000000015` → `0.00000002`); "
                   "yarının altı sıfıra (`0.0000000025` → `0`).",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; 33 basamak ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve parti değeri geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; parti değerleri ve sütun adları yine doğrulanır.",
    "shortest-form": "Sondaki kesir sıfırları ve boş kalan nokta atılır (`100.00000000` → `100`, `12.50000000` → "
                     "`12.5`).",
    "negative-zero": "`-0` ve `-0.0` miktar `0` yazılır, `-0` değil.",
    "equal-decimal-forms": "Baştaki ve sondaki sıfırlı yazımlar (`0100`, `007.250`, `0100.0`) sayısal değeriyle "
                           "hesaplanır; miktar hücresi olduğu gibi kalır.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `abc`, `-5`, `1e3` denetlenmez ve aynen kalır.",
    "names-exact": "Sütun adı harf duyarlı ve kırpmasız: `Miktar` ≠ `miktar`, ` miktar` ≠ `miktar`; yalnız "
                   "boşluktan oluşan ` ` geçerli ad.",
    "duplicate-rows": "Aynı satırlar ve bileşen adı sütunu olmayan tablo: her satır bağımsız ölçeklenir.",
}
ORNEK_GECERLI = "ornek-exact"
ORNEK_GECERSIZ = "base-zero"
OGRETI = ("Ölçek katsayısı hedef parti bölü taban partidir; her miktar bu katsayıyla kesin çarpılır ve yalnız sonda "
          "bir kez 8 kesir basamağına yarımda yukarı yuvarlanır. Sonuç en kısa biçimde yazılır; daha az basamağa "
          "gösterim yuvarlaması sonraki adımın işidir. Sıfır ya da negatif parti, negatif miktar tek satırda bile "
          "olsa bütün girdiyi geçersiz kılar.")
KAYNAK = ("Doğru orantı (kamu malı aritmetik tanım): k = hedef parti / taban parti, ölçekli miktar = miktar × k; "
          "uygulama bağlamı ABD 21 CFR 211.186(a)–(b) (ana üretim kaydı, ABD hükümeti metni, kamu malı). Yuvarlama: "
          "8. kesir basamağında yarımda sıfırdan uzağa. Beklenen değerler beceri koşusundan önce elle (kesir ve "
          "uzun çarpma/bölme) hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile kesin değer "
          "ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce k = hedef / taban kesin kesir, sonra x = miktar × k; x'in 8. kesir basamağından sonrası
yarıyla karşılaştırılır (tam yarı ve üstü yukarı), sonra sondaki sıfırlar atılarak yazılır.
N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar (sözleşme açıkça söylemiyor):
- Desene uyan baştaki sıfırlı yazımlar (`0100`, `007.250`, `0100.0`) olağan ondalık değeriyle okunur.

## exact-ratio
k = 250 / 100 = 2.5. 40 → 100 (`100.00000000` → `100`); 12.5 → 31.25; 0.75 → 1.875; 0 → 0.

## repeating-ratio
k = 10 / 3. 1 → 3.33333333|33… → `3.33333333`; 2 → 6.66666666|66… → `6.66666667`; 0.5 → 1.66666666|66… →
`1.66666667`; 1.2 → 12 / 3 = 4 → `4`.

## scale-down
k = 100 / 250 = 0.4. 100 → 40; 12.5 → 5; 0.3 → 0.12; 7 → 2.8; 1.23456789 × 0.4 = 0.493827156 → 8. basamaktan
sonra 6 → `0.49382716`.

## batch-positive
Taban 0.00000001, hedef 1 → k = 100000000: 0.00000001 → 1; 1.5 → 150000000; 0 → 0.
Taban 1, hedef 0.00000001 → k = 0.00000001: 1 → 0.00000001; 0.5 → 0.000000005 tam yarı → `0.00000001`;
0.4 → 0.000000004 → `0`; 123 → 0.00000123.
Taban `0`, `-0`; hedef `0`, `-5`; taban `""` ya da JSON sayısı 100 → INVALID_INPUT.

## quantity-nonnegative
k = 2.5. `0`, `-0`, `0.00000000`, `-0.0` → 0 × 2.5 = 0 → hepsi `0`. Miktar `-0.00000001` (ikinci satır) →
INVALID_INPUT.

## half-up-8th
Taban 16, hedef 1 → k = 1/16 = 0.0625. 0.00000008 → 0.000000005 tam yarı → `0.00000001`;
0.00000004 → 0.0000000025 → `0`; 0.00000007 → 0.000000004375 → `0`; 0.00000009 → 0.000000005625 →
`0.00000001`; 0.00000024 → 0.000000015 tam yarı → `0.00000002`; 1 → `0.0625`.

## integer-digits-max
k = 1: N → N; N.99999999 → N.99999999 (32 tam basamak, geçerli).
k = 10: 9999999999999999999999999999999.99999999 (31 dokuz) → 99999999999999999999999999999999.9999999
(32 tam basamak; sondaki sıfır atılır, 7 kesir basamağı).
k = 10, N → 10N, 33 basamak → INVALID_INPUT.
Yuvarlamayla aşma: miktar N.99999998 = 10^32 − 2·10^-8, taban 6·10^31, hedef 6·10^31 + 10^-8 → k = 1 + 1/(6·10^39).
x = 10^32 − 2·10^-8 + (10^32 − 2·10^-8)/(6·10^39) = 10^32 − 0.333…·10^-8 − (çok küçük) < 10^32 ama 10^32 − 0.5·10^-8'den
büyük → 8 basamakta yukarı → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
Taban 0.00000003, hedef 0.00000001 → k = 1/3. 0.12345678 / 3 = 0.04115226 (kesin); 1 / 3 → `0.33333333`;
2 / 3 → `0.66666667`. Miktar `1.000000001` ya da taban `1.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
columns [bilesen, miktar], rows [] → columns [bilesen, miktar, olcekli], rows []. Satırsızken taban `0`, tabloda
olmayan `quantity_column`, tabloda olan `output_column` → INVALID_INPUT.

## equal-decimal-forms
Taban `0100.0` = 100, hedef 100 → k = 1. `12.50000000` → `12.5`; `0100` → `100`; `007.250` → `7.25`;
`0.10` → `0.1`; `3.0` → `3`. Miktar hücreleri olduğu gibi kalır.

## unchecked-columns
Taban 2, hedef 5 → k = 2.5. 4 → 10; 0.2 → 0.5; 1 → 2.5. `birim` ve `not` sütunlarındaki boş, `abc`, `-5`,
`1e3` denetlenmez.

## names-exact
Sütunlar [Miktar, ` `]; `quantity_column` ` ` (tek boşluk), `output_column` `miktar` (küçük harf, tabloda yok).
k = 3 / 1 = 3: 2 → 6; 0.5 → 1.5. `Miktar` sütunundaki `abc` denetlenmez.
Tablo [Miktar] iken `quantity_column` `miktar`; tablo [miktar] iken ` miktar` → INVALID_INPUT.

## duplicate-rows
Tek sütun [miktar]; taban 2, hedef 3 → k = 1.5. 2 → 3; 2 → 3; 0.1 → 0.15.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
R = lambda tablo, miktar, taban, hedef, cikis="olcekli": {  # noqa: E731
    "table": tablo, "quantity_column": miktar, "base_batch": taban, "target_batch": hedef, "output_column": cikis}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
BM = ["bilesen", "miktar"]
BMO = ["bilesen", "miktar", "olcekli"]
N = "9" * 32
ORNEK1 = [["su", "40"], ["tuz", "12.5"], ["katki", "0.75"], ["renk", "0"]]
ORNEK2 = [["A", "1"], ["B", "2"], ["C", "0.5"], ["D", "1.2"]]
KUCULT = [["un", "100"], ["seker", "12.5"], ["maya", "0.3"], ["tuz", "7"], ["aroma", "1.23456789"]]
KUCUK_TABAN = [["a", "0.00000001"], ["b", "1.5"], ["c", "0"]]
KUCUK_HEDEF = [["a", "1"], ["b", "0.5"], ["c", "0.4"], ["d", "123"]]
SIFIRLAR = [["a", "0"], ["b", "-0"], ["c", "0.00000000"], ["d", "-0.0"]]
YARI8 = [["a", "0.00000008"], ["b", "0.00000004"], ["c", "0.00000007"], ["d", "0.00000009"], ["e", "0.00000024"],
         ["f", "1"]]
KESIR8 = [["a", "0.12345678"], ["b", "1"], ["c", "2"]]
YAZIM = [["a", "12.50000000"], ["b", "0100"], ["c", "007.250"], ["d", "0.10"], ["e", "3.0"]]
DENETSIZ = [["su", "4", "kg", ""], ["tuz", "0.2", "", "abc"], ["x", "1", "-5", "1e3"]]
ADLAR = [["abc", "2"], ["x", "0.5"]]
TEK = [["2"], ["2"], ["0.1"]]
GECERLI_TEK = T(BM, [["a", "1"]])
VEKTORLER = [
    {"id": "ornek-exact", "case": "typical", "covers": ["exact-ratio", "shortest-form"], "oracle": "exact-ratio",
     "input": R(T(["bilesen", "miktar_kg"], ORNEK1), "miktar_kg", "100", "250", "olcekli_kg"),
     "expected": SONUC(["bilesen", "miktar_kg", "olcekli_kg"], EK(ORNEK1, ["100", "31.25", "1.875", "0"]))},
    {"id": "ornek-repeating", "case": "typical", "covers": ["repeating-ratio"], "oracle": "repeating-ratio",
     "input": R(T(BM, ORNEK2), "miktar", "3", "10", "yeni"),
     "expected": SONUC(["bilesen", "miktar", "yeni"],
                       EK(ORNEK2, ["3.33333333", "6.66666667", "1.66666667", "4"]))},
    {"id": "scale-down", "case": "typical", "covers": ["scale-down"], "oracle": "scale-down",
     "input": R(T(BM, KUCULT), "miktar", "250", "100"),
     "expected": SONUC(BMO, EK(KUCULT, ["40", "5", "0.12", "2.8", "0.49382716"]))},
    # sınırlar
    {"id": "batch-tiny-base", "case": "boundary", "covers": ["batch-positive"], "oracle": "batch-positive",
     "input": R(T(BM, KUCUK_TABAN), "miktar", "0.00000001", "1"),
     "expected": SONUC(BMO, EK(KUCUK_TABAN, ["1", "150000000", "0"]))},
    {"id": "batch-tiny-target", "case": "boundary", "covers": ["batch-positive", "half-up-8th"],
     "oracle": "batch-positive",
     "input": R(T(BM, KUCUK_HEDEF), "miktar", "1", "0.00000001"),
     "expected": SONUC(BMO, EK(KUCUK_HEDEF, ["0.00000001", "0.00000001", "0", "0.00000123"]))},
    {"id": "base-zero", "case": "invalid", "covers": ["batch-positive"], "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", "0", "250")},
    {"id": "base-negative-zero", "case": "invalid", "covers": ["batch-positive"], "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", "-0", "250")},
    {"id": "target-zero", "case": "invalid", "covers": ["batch-positive"], "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", "100", "0")},
    {"id": "target-negative", "case": "invalid", "covers": ["batch-positive"], "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", "100", "-5")},
    {"id": "base-empty", "case": "invalid", "covers": ["batch-positive"], "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", "", "250")},
    {"id": "base-json-number", "case": "invalid", "covers": ["batch-positive"], "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", 100, "250")},
    {"id": "quantity-zero-forms", "case": "boundary", "covers": ["negative-zero", "quantity-nonnegative"],
     "oracle": "quantity-nonnegative",
     "input": R(T(BM, SIFIRLAR), "miktar", "100", "250"),
     "expected": SONUC(BMO, EK(SIFIRLAR, ["0", "0", "0", "0"]))},
    {"id": "quantity-negative", "case": "invalid", "covers": ["quantity-nonnegative"], "oracle": "sozlesme",
     "input": R(T(BM, [["a", "1"], ["b", "-0.00000001"]]), "miktar", "100", "250")},
    {"id": "half-up-8th", "case": "boundary", "covers": ["half-up-8th"], "oracle": "half-up-8th",
     "input": R(T(BM, YARI8), "miktar", "16", "1"),
     "expected": SONUC(BMO, EK(YARI8, ["0.00000001", "0", "0", "0.00000001", "0.00000002", "0.0625"]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": R(T(BM, [["a", N], ["b", N + ".99999999"]]), "miktar", "1", "1"),
     "expected": SONUC(BMO, [["a", N, N], ["b", N + ".99999999", N + ".99999999"]])},
    {"id": "integer-digits-max-scaled", "case": "boundary", "covers": ["integer-digits-max", "shortest-form"],
     "oracle": "integer-digits-max",
     "input": R(T(BM, [["a", "9" * 31 + ".99999999"]]), "miktar", "1", "10"),
     "expected": SONUC(BMO, [["a", "9" * 31 + ".99999999", N + ".9999999"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": R(T(BM, [["a", N]]), "miktar", "1", "10")},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": R(T(BM, [["a", N + ".99999998"]]), "miktar", "6" + "0" * 31, "6" + "0" * 31 + ".00000001")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": R(T(BM, KESIR8), "miktar", "0.00000003", "0.00000001"),
     "expected": SONUC(BMO, EK(KESIR8, ["0.04115226", "0.33333333", "0.66666667"]))},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": R(T(BM, [["a", "1.000000001"]]), "miktar", "1", "2")},
    {"id": "fraction-digits-over-base", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", "1.000000001", "2")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": R(T(BM, []), "miktar", "100", "250"), "expected": SONUC(BMO, [])},
    {"id": "no-rows-zero-base", "case": "invalid", "covers": ["batch-positive", "no-rows"], "oracle": "sozlesme",
     "input": R(T(BM, []), "miktar", "0", "250")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": R(T(BM, []), "yok", "100", "250")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": R(T(BM, []), "miktar", "100", "250", "bilesen")},
    # uçlar
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "shortest-form"],
     "oracle": "equal-decimal-forms",
     "input": R(T(BM, YAZIM), "miktar", "0100.0", "100"),
     "expected": SONUC(BMO, EK(YAZIM, ["12.5", "100", "7.25", "0.1", "3"]))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": R(T(["bilesen", "miktar", "birim", "not"], DENETSIZ), "miktar", "2", "5"),
     "expected": SONUC(["bilesen", "miktar", "birim", "not", "olcekli"], EK(DENETSIZ, ["10", "0.5", "2.5"]))},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": R(T(["Miktar", " "], ADLAR), " ", "1", "3", "miktar"),
     "expected": SONUC(["Miktar", " ", "miktar"], EK(ADLAR, ["6", "1.5"]))},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": R(T(["Miktar"], [["1"]]), "miktar", "1", "2")},
    {"id": "name-not-trimmed", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": R(T(["miktar"], [["1"]]), " miktar", "1", "2")},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": R(T(["miktar"], TEK), "miktar", "2", "3", "yeni"),
     "expected": SONUC(["miktar", "yeni"], EK(TEK, ["3", "3", "0.15"]))},
    # önkoşullar ve şema
    {"id": "quantity-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BM, [["a", "1"], ["b", ""]]), "miktar", "100", "250")},
    {"id": "quantity-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BM, [["a", " 5"]]), "miktar", "100", "250")},
    {"id": "quantity-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BM, [["a", "+1"]]), "miktar", "100", "250")},
    {"id": "quantity-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BM, [["a", "1e3"]]), "miktar", "100", "250")},
    {"id": "quantity-trailing-dot", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BM, [["a", "1."]]), "miktar", "100", "250")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(BM, [["a", "1"], ["b"]]), "miktar", "100", "250")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GECERLI_TEK, "quantity_column": "miktar", "base_batch": "100", "target_batch": "250"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**R(GECERLI_TEK, "miktar", "100", "250"), "decimals": 2}},
    {"id": "output-empty-name", "case": "invalid", "oracle": "sozlesme",
     "input": R(GECERLI_TEK, "miktar", "100", "250", "")},
]
