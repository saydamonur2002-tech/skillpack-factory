from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "emission-factor-apply"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Multiply each row's activity amount by the per-gas emission factors of its key, exactly, and append one "
            "kg column per gas plus an optional CO2e column from given GWP values. Use it for GHG inventory tables.")
GOVDE = (
    "Her satırda faaliyet miktarını, satırın faktör anahtarına ait gaz başına emisyon faktörleriyle çarpar ve gaz "
    "başına emisyonu (GWP tablosu verilmişse CO2e'yi de) yeni sütunlar olarak tablonun sonuna ekler. Hiçbir faktör "
    "ya da GWP değeri beceriye gömülü değildir; hepsi istekten gelir. Kaynak: GHG Protocol genel bağıntısı "
    "emisyon = faaliyet verisi × emisyon faktörü, CO2e = Σ (gaz emisyonu × GWP); kamu malı eşdeğeri 40 CFR Part 98 "
    "Subpart A, Denklem A-1.\n\n"
    "Girdi: `table`, `activity_column`, `key_column` (iki ad farklı), `gases`, `factors`, isteğe bağlı `gwp` ve "
    "`decimals` (0–8 JSON tam sayısı); başka alan yoktur.\n\n"
    "- `activity_column` hücresi ondalık metin ve ≥ 0; `key_column` hücresi `factors` anahtarlarından biriyle "
    "birebir eşleşir (harf duyarlı, kırpma ve Unicode normalleştirme yok). Eşleşmeyen, boş ya da yalnız boşluklu "
    "anahtar hücresi geçersizdir; hiçbir durumda 0 yazılmaz.\n"
    "- `gases`: en az 1 öğe, her biri `^[A-Za-z0-9][A-Za-z0-9._-]{0,31}$` desenine uyar, öğeler birebir farklı "
    "(`CO2` ile `co2` ayrı gazdır).\n"
    "- `factors`: en az 1 anahtar; anahtar boş değil ve yalnız boşluktan oluşmaz (baştaki/sondaki boşluk anahtarın "
    "parçasıdır). Her değer, anahtar kümesi `gases` kümesine tam eşit nesnedir; faktörler ondalık metin ve ≥ 0. "
    "Kullanılmayan anahtarlar da tam doğrulanır.\n"
    "- `gwp` (verilmişse): anahtar kümesi `gases` kümesine tam eşit; değerler ondalık metin ve > 0 (`-0` sıfırdır).\n"
    "- Birim: faktör kg gaz / faaliyet birimi, sonuç kg gaz; GWP birimsiz, CO2e kg CO2e. Birim denetlenmez.\n"
    "- Hesap kesindir: gaz emisyonu = faaliyet × faktör; CO2e = Σ faaliyet × faktör × GWP, yuvarlanmamış gaz "
    "emisyonlarından. Her sonuç `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "`decimals` basamakla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. Yuvarlanmış sonucun tam kısmı 32 "
    "basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları aynı sırada ve değişmeden, sonra `gases` sırasıyla `<gaz>_kg`, `gwp` verilmişse en "
    "sona `co2e_kg`. Yeni sütun adları tabloda bulunmaz ve birbirinden farklıdır. Satırsız tablo: yalnız sütun "
    "adları eklenir; `gases`, `factors`, `gwp`, `decimals` yine doğrulanır.\n\n"
    "Önkoşullar: ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; her satır başlık genişliğinde; adı geçen iki sütun "
    "tabloda var; adı geçmeyen sütunlar denetlenmeden kopyalanır. JSON nesnesinde yinelenen anahtar `INVALID_JSON`. "
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GAZ = "^[A-Za-z0-9][A-Za-z0-9._-]{0,31}$"
DEGER = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "activity_column", "key_column", "gases", "factors", "decimals"],
    "description": "Faaliyet tablosu, faaliyet ve anahtar sütunları, gaz listesi, anahtar başına gaz faktörleri, "
                   "isteğe bağlı GWP tablosu ve kesir basamağı.",
    "properties": {
        "table": TABLO, "activity_column": SUTUN_ADI, "key_column": SUTUN_ADI,
        "gases": {"type": "array", "minItems": 1, "uniqueItems": True,
                  "items": {"type": "string", "pattern": GAZ}},
        "factors": {"type": "object", "minProperties": 1, "propertyNames": {"minLength": 1},
                    "additionalProperties": {"type": "object", "additionalProperties": DEGER}},
        "gwp": {"type": "object", "additionalProperties": DEGER},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-gwp", "without-gwp"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "gas-name-pattern", "gwp-positive", "integer-digits-max",
            "list-minimums", "no-rows", "non-negative"]
UCLAR = ["co2e-from-unrounded", "co2e-name", "equal-decimal-forms", "exact-key-match", "gas-case-sensitive",
         "gas-set-equality", "half-up-tie", "negative-zero", "unchecked-columns", "unused-key-validated"]
KAPSAM = {
    "with-gwp": "GWP verilmiş: gaz sütunları ve en sonda `co2e_kg`; aynı anahtar birçok satırda.",
    "without-gwp": "GWP yok: üç gaz, iki anahtar, yalnız `<gaz>_kg` sütunları.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve faktör geçerli; 9 kesir basamaklı faaliyet INVALID_INPUT.",
    "gas-name-pattern": "1 ve 32 karakterlik gaz adı, `.`, `_`, `-` içeren ad geçerli; 33 karakter ve `.` ile "
                        "başlayan ad INVALID_INPUT.",
    "gwp-positive": "GWP `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla, yuvarlamayla ya da yalnız CO2e'de 33 basamak "
                          "INVALID_INPUT.",
    "list-minimums": "Tek gaz ve tek anahtar geçerli; boş `gases` ve boş `factors` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları; satırsızken eksik faktör yine INVALID_INPUT.",
    "non-negative": "Faaliyet ve faktör `0`, `-0`, `0.00` geçerli; `-0.00000001` faaliyet ve kullanılmayan "
                    "anahtarda negatif faktör INVALID_INPUT.",
    "co2e-from-unrounded": "CO2e yuvarlanmamış gaz emisyonlarından: yuvarlanmış sütunlardan hesap farklı sonuç "
                           "verirdi.",
    "co2e-name": "`gwp` yokken `co2e` adlı gaz ve tablodaki `co2e_kg` sütunu geçerli; `gwp` verilmişken çakışma "
                 "ve tablodaki `<gaz>_kg` sütunu INVALID_INPUT.",
    "equal-decimal-forms": "`0100.50`, `002.0`, `1.00000000`, `-0.0` sayısal değeriyle çarpılır; hücreler aynen "
                           "kalır.",
    "exact-key-match": "` diesel`, `diesel`, `Diesel` üç ayrı anahtar; `diesel` satırı yalnız `Diesel` anahtarı "
                       "varken INVALID_INPUT.",
    "gas-case-sensitive": "`CO2` ve `co2` iki ayrı gaz, iki ayrı sütun.",
    "gas-set-equality": "Faktör nesnesinde eksik ya da fazla gaz, GWP'de eksik gaz INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa (`1.25` → `1.3`, `0.55` → `0.6`); yarıya çok yakın değerler en yakına.",
    "negative-zero": "`-0` faaliyet ya da `-0` faktörle sıfır sonuç `0.00` yazılır, `-0.00` değil.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş ve sayısal olmayan hücreler denetlenmeden kopyalanır.",
    "unused-key-validated": "Hiçbir satırın kullanmadığı anahtarın faktörleri de doğrulanır.",
}
ORNEK_GECERLI = "with-gwp"
ORNEK_GECERSIZ = "key-case-mismatch"
OGRETI = ("Gaz emisyonu faaliyet ile faktörün kesin çarpımıdır; CO2e bu yuvarlanmamış çarpımların GWP ağırlıklı "
          "toplamıdır ve yalnız sonda bir kez yuvarlanır. Anahtar eşlemesi birebir dizgi eşitliğidir; eşleşmeyen "
          "anahtar ya da eksik faktör sessizce 0 sayılmaz, bütün girdiyi reddeder. Faktör ve GWP değerleri "
          "kullanıcının verdiği değerlerdir.")
KAYNAK = ("Bağıntı: GHG Protocol hesap yönteminin genel tanımı (emisyon = faaliyet verisi × emisyon faktörü, "
          "CO2e = Σ gaz × GWP) ve 40 CFR Part 98 Subpart A Denklem A-1 (CO2e = Σ GHGi × GWPi). Vektörlerdeki faktör "
          "ve GWP değerleri uydurmadır, yalnız hesap gösterimi içindir. Beklenen sonuçlar beceri koşusundan önce elle "
          "çarpılıp toplandı ve yuvarlandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her gaz için faaliyet × faktör kesin çarpılır; CO2e = Σ (faaliyet × faktör × GWP) yuvarlanmamış
çarpımlardan toplanır; her sonuç en sonda `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır.
Faktör ve GWP değerleri uydurmadır; IPCC/DEFRA/EPA değeri değildir.

Varsayımlar ve notlar (sözleşmenin açık söylemediği ya da vektörle sınanamayan noktalar):
- Sonuç sözleşmedeki gibi `{"table": {"columns": [...], "rows": [...]}}` biçimindedir (`table` sarmalı).
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle ifade edilemez (JCS yinelenen anahtarı tutamaz);
  vektör yok.
- `decimals` için `2.0` geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` değeri `2` olur ve girdi geçerli
  hâle gelir; bu yüzden `2.0` vektörü yazılmadı. Metin `"2"` ve `true` ile sınandı.
- Sözleşme `activity_column`, `key_column` adlarının boş olup olamayacağını ayrıca söylemez (ortak tablo başlıkları
  boş olamaz); bu nokta sınanmadı.

## with-gwp
Sözleşme Örnek 1. gases [CO2, CH4], GWP CO2 1, CH4 28, decimals 3.
A diesel 100: CO2 100 × 2.68 = 268 → 268.000; CH4 100 × 0.0001 = 0.01 → 0.010; CO2e 268 + 0.01 × 28 = 268.28 →
268.280.
B natural_gas 250.5: CO2 250.5 × 2.02 = 506.01 → 506.010; CH4 250.5 × 0.00004 = 0.01002 → 0.010;
CO2e 506.01 + 0.28056 = 506.29056 → 506.291 (yuvarlanmış sütunlardan 506.290 çıkardı; yanlış).
A diesel 0: hepsi 0.000.

## without-gwp
gases [CO2, CH4, N2O], decimals 4. petrol: 2.31 / 0.0003 / 0.00007; lpg: 1.56 / 0 / 0.00001.
V1 petrol 40: 92.4 → 92.4000; 0.012 → 0.0120; 0.0028 → 0.0028.
V2 lpg 12.5: 19.5 → 19.5000; 0 → 0.0000; 0.000125 → 0.0001|25 → 0.0001.
V3 petrol 0.75: 1.7325 → 1.7325; 0.000225 → 0.0002|25 → 0.0002; 0.0000525 → 0.0000|525 → 0.0001.
`note` sütunundaki `x`, boş, `abc` denetlenmez, aynen kopyalanır.

## half-up-tie
gases [CO2, N2O], GWP CO2 1, N2O 300, decimals 1. Diesel: CO2 2.5, N2O 0; k: CO2 0.25, N2O 0.001.
Diesel 0.5: 1.25 → 1.3; N2O 0 → 0.0; CO2e 1.25 → 1.3. Diesel 0.1: 0.25 → 0.3 (CO2e aynı).
Diesel 0.3: 0.75 → 0.8. Diesel 0.02: 0.05 → 0.1. Diesel 0.49999999: 1.249999975 → 1.2 (yarının altı).
Diesel 0.50000001: 1.250000025 → 1.3.
k 1: CO2 0.25 → 0.3; N2O 0.001 → 0.0; CO2e 0.25 + 0.001 × 300 = 0.55 tam yarı → 0.6 (yuvarlanmış sütunlardan
0.3 çıkardı). k 2: CO2 0.5 → 0.5; N2O 0.002 → 0.0; CO2e 0.5 + 0.6 = 1.1 → 1.1.

## co2e-from-unrounded
gases [CO2, CH4], GWP CO2 1, CH4 25, decimals 0, k: CO2 0.4, CH4 0.4.
k 1: CO2 0.4 → 0; CH4 0.4 → 0; CO2e 0.4 + 10 = 10.4 → 10 (yuvarlanmış sütunlardan 0).
k 3: CO2 1.2 → 1; CH4 1.2 → 1; CO2e 1.2 + 30 = 31.2 → 31 (yuvarlanmış sütunlardan 26).

## decimals-zero
gases [CO2], decimals 0; a: 1, b: 0.1. a 2.5 → 2.5 → 3; b 7 → 0.7 → 1; a 0 → 0; b 4 → 0.4 → 0;
a 1.49999999 → 1. Nokta yazılmaz.

## decimals-eight
gases [CO2], decimals 8, k: 0.00000001. 1 → 0.00000001; 0.00000001 → 0.0000000000000001 → 0.00000000;
0.5 → 0.000000005 tam yarı → 0.00000001; 0.49999999 → 0.0000000049999999 → 0.00000000.

## non-negative
gases [CO2, CH4], GWP CO2 1, CH4 28, decimals 2. f: CO2 -0, CH4 0; g: CO2 1.5, CH4 0.00.
f 10: 0, 0, 0 → 0.00 (-0 × 10 = -0 → `0.00`). g -0: hepsi 0.00. g 0: hepsi 0.00. g 2: CO2 3 → 3.00; CH4 0.00;
CO2e 3 → 3.00.

## gwp-positive
gases [CO2], GWP CO2 0.00000001, k: 1, decimals 2. k 100000000: CO2 100000000.00; CO2e 1 → 1.00.
k 1: CO2 1.00; CO2e 0.00000001 → 0.00.

## gas-name-pattern
gases [X, R-134a, c.f_4, G + 31 × a (32 karakter)], faktörler 1, 2, 3, 4, decimals 0. k 2 → 2, 4, 6, 8.
Sütunlar `X_kg`, `R-134a_kg`, `c.f_4_kg`, `<32 karakter>_kg`.

## gas-case-sensitive
gases [CO2, co2], k: CO2 1, co2 2; GWP CO2 1, co2 10; decimals 0. k 3: CO2 3; co2 6; CO2e 3 + 60 = 63.

## exact-key-match
gases [CO2], decimals 0; anahtarlar ` diesel` 2, `diesel` 3, `Diesel` 5. Her satır faaliyet 1 → 2, 3, 5.

## integer-digits-max
N = 32 dokuz. gases [CO2], k: 1, GWP CO2 1, decimals 0. N → N, CO2e N. N.4 → N (0.4 < 0.5), CO2e N.
Dışı: N × 1.1 = 109999999999999999999999999999998.9 (33 tam basamak) → INVALID_INPUT; N.5 → half_up → 10^32
(33 basamak) → INVALID_INPUT; 5 × 10^31 × 1 = gaz 32 basamak geçerli ama CO2e × 2 = 10^32 → INVALID_INPUT.

## no-rows
columns [fuel, qty], rows [], gases [CO2, CH4], GWP verilmiş → columns [fuel, qty, CO2_kg, CH4_kg, co2e_kg],
rows []. Satırsızken eksik faktör → INVALID_INPUT.

## co2e-name
GWP yok, gases [co2e], k: 2, decimals 1: k 1.5 → 3.0, sütun `co2e_kg`.
GWP yok, tabloda `co2e_kg` sütunu var, gases [CO2], k: 1, decimals 0: k 2 → 2; `co2e_kg` hücresi `x` aynen kalır,
`CO2_kg` en sona.
GWP verilmişken gases [co2e] → `co2e_kg` iki kez → INVALID_INPUT. Tabloda `CO2_kg` varken gases [CO2] →
INVALID_INPUT.

## equal-decimal-forms
gases [CO2], k: 002.0, decimals 2. 0100.50 × 2 = 201 → 201.00; 1.00000000 × 2 → 2.00; -0.0 × 2 → 0.00.
Hücreler aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731


def E(sutunlar, satirlar, gazlar, faktorler, ondalik, gwp=None, faaliyet="qty", anahtar="fuel"):
    girdi = {"table": T(sutunlar, satirlar), "activity_column": faaliyet, "key_column": anahtar, "gases": gazlar,
             "factors": faktorler, "decimals": ondalik}
    if gwp is not None:
        girdi["gwp"] = gwp
    return girdi


EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
FQ = ["fuel", "qty"]
C1 = ["CO2"]
K1 = {"k": {"CO2": "1"}}
N = "9" * 32
G32 = "G" + "a" * 31

ORNEK1 = [["A", "diesel", "100"], ["B", "natural_gas", "250.5"], ["A", "diesel", "0"]]
ORNEK1_F = {"diesel": {"CO2": "2.68", "CH4": "0.0001"}, "natural_gas": {"CO2": "2.02", "CH4": "0.00004"}}
GWP_28 = {"CO2": "1", "CH4": "28"}
ARAC = [["V1", "petrol", "40", "x"], ["V2", "lpg", "12.5", ""], ["V3", "petrol", "0.75", "abc"]]
ARAC_F = {"petrol": {"CO2": "2.31", "CH4": "0.0003", "N2O": "0.00007"},
          "lpg": {"CO2": "1.56", "CH4": "0", "N2O": "0.00001"}}
YARI = [["Diesel", "0.5"], ["Diesel", "0.1"], ["Diesel", "0.3"], ["Diesel", "0.02"], ["Diesel", "0.49999999"],
        ["Diesel", "0.50000001"], ["k", "1"], ["k", "2"]]
YARI_F = {"Diesel": {"CO2": "2.5", "N2O": "0"}, "k": {"CO2": "0.25", "N2O": "0.001"}}
SIFIR = [["f", "10"], ["g", "-0"], ["g", "0"], ["g", "2"]]
SIFIR_F = {"f": {"CO2": "-0", "CH4": "0"}, "g": {"CO2": "1.5", "CH4": "0.00"}}
ANAHTAR = [[" diesel", "1"], ["diesel", "1"], ["Diesel", "1"]]
ORNEK2_F = {"Diesel": {"CO2": "2.5"}}

VEKTORLER = [
    {"id": "with-gwp", "case": "typical", "covers": ["co2e-from-unrounded", "with-gwp"], "oracle": "with-gwp",
     "input": E(["site", "fuel", "qty"], ORNEK1, ["CO2", "CH4"], ORNEK1_F, 3, GWP_28),
     "expected": S(["site", "fuel", "qty", "CO2_kg", "CH4_kg", "co2e_kg"],
                   EK(ORNEK1, [["268.000", "0.010", "268.280"], ["506.010", "0.010", "506.291"],
                               ["0.000", "0.000", "0.000"]]))},
    {"id": "without-gwp", "case": "typical", "covers": ["unchecked-columns", "without-gwp"], "oracle": "without-gwp",
     "input": E(["vehicle", "fuel", "qty", "note"], ARAC, ["CO2", "CH4", "N2O"], ARAC_F, 4),
     "expected": S(["vehicle", "fuel", "qty", "note", "CO2_kg", "CH4_kg", "N2O_kg"],
                   EK(ARAC, [["92.4000", "0.0120", "0.0028"], ["19.5000", "0.0000", "0.0001"],
                             ["1.7325", "0.0002", "0.0001"]]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-zero",
     "input": E(FQ, [["a", "2.5"], ["b", "7"], ["a", "0"], ["b", "4"], ["a", "1.49999999"]], C1,
                {"a": {"CO2": "1"}, "b": {"CO2": "0.1"}}, 0),
     "expected": S(FQ + ["CO2_kg"], [["a", "2.5", "3"], ["b", "7", "1"], ["a", "0", "0"], ["b", "4", "0"],
                                     ["a", "1.49999999", "1"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-eight",
     "input": E(FQ, [["k", "1"], ["k", "0.00000001"], ["k", "0.5"], ["k", "0.49999999"]], C1,
                {"k": {"CO2": "0.00000001"}}, 8),
     "expected": S(FQ + ["CO2_kg"], [["k", "1", "0.00000001"], ["k", "0.00000001", "0.00000000"],
                                     ["k", "0.5", "0.00000001"], ["k", "0.49999999", "0.00000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], C1, K1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], C1, K1, -1)},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], C1, K1, True)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1.000000001"]], C1, K1, 2)},
    {"id": "non-negative", "case": "boundary", "covers": ["negative-zero", "non-negative"], "oracle": "non-negative",
     "input": E(FQ, SIFIR, ["CO2", "CH4"], SIFIR_F, 2, GWP_28),
     "expected": S(FQ + ["CO2_kg", "CH4_kg", "co2e_kg"],
                   EK(SIFIR, [["0.00", "0.00", "0.00"], ["0.00", "0.00", "0.00"], ["0.00", "0.00", "0.00"],
                              ["3.00", "0.00", "3.00"]]))},
    {"id": "activity-negative", "case": "invalid", "covers": ["non-negative"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"], ["k", "-0.00000001"]], C1, K1, 2)},
    {"id": "factor-negative-unused", "case": "invalid", "covers": ["non-negative", "unused-key-validated"],
     "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], C1, {"k": {"CO2": "1"}, "unused": {"CO2": "-0.00000001"}}, 2)},
    {"id": "gwp-positive", "case": "boundary", "covers": ["gwp-positive", "list-minimums"], "oracle": "gwp-positive",
     "input": E(FQ, [["k", "100000000"], ["k", "1"]], C1, K1, 2, {"CO2": "0.00000001"}),
     "expected": S(FQ + ["CO2_kg", "co2e_kg"], [["k", "100000000", "100000000.00", "1.00"],
                                               ["k", "1", "1.00", "0.00"]])},
    {"id": "gwp-zero", "case": "invalid", "covers": ["gwp-positive"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], C1, K1, 2, {"CO2": "0"})},
    {"id": "gwp-negative-zero", "case": "invalid", "covers": ["gwp-positive"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], C1, K1, 2, {"CO2": "-0"})},
    {"id": "gas-name-pattern", "case": "boundary", "covers": ["gas-name-pattern"], "oracle": "gas-name-pattern",
     "input": E(["key", "q"], [["k", "2"]], ["X", "R-134a", "c.f_4", G32],
                {"k": {"X": "1", "R-134a": "2", "c.f_4": "3", G32: "4"}}, 0, faaliyet="q", anahtar="key"),
     "expected": S(["key", "q", "X_kg", "R-134a_kg", "c.f_4_kg", G32 + "_kg"], [["k", "2", "2", "4", "6", "8"]])},
    {"id": "gas-name-too-long", "case": "invalid", "covers": ["gas-name-pattern"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], [G32 + "a"], {"k": {G32 + "a": "1"}}, 0)},
    {"id": "gas-name-leading-dot", "case": "invalid", "covers": ["gas-name-pattern"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], [".CO2"], {"k": {".CO2": "1"}}, 0)},
    {"id": "gases-empty", "case": "invalid", "covers": ["list-minimums"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], [], {"k": {}}, 0)},
    {"id": "factors-empty", "case": "invalid", "covers": ["list-minimums"], "oracle": "sozlesme",
     "input": E(FQ, [], C1, {}, 0)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": E(FQ, [["k", N], ["k", N + ".4"]], C1, K1, 0, {"CO2": "1"}),
     "expected": S(FQ + ["CO2_kg", "co2e_kg"], [["k", N, N, N], ["k", N + ".4", N, N]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": E(FQ, [["k", N]], C1, {"k": {"CO2": "1.1"}}, 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": E(FQ, [["k", N + ".5"]], C1, K1, 0)},
    {"id": "integer-digits-over-co2e", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "5" + "0" * 31]], C1, K1, 0, {"CO2": "2"})},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": E(FQ, [], ["CO2", "CH4"], ORNEK1_F, 3, GWP_28),
     "expected": S(FQ + ["CO2_kg", "CH4_kg", "co2e_kg"], [])},
    {"id": "no-rows-missing-factor", "case": "invalid", "covers": ["gas-set-equality", "no-rows"],
     "oracle": "sozlesme", "input": E(FQ, [], ["CO2", "CH4"], {"diesel": {"CO2": "2.68"}}, 3)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["co2e-from-unrounded", "half-up-tie"], "oracle": "half-up-tie",
     "input": E(["fuel", "litre"], YARI, ["CO2", "N2O"], YARI_F, 1, {"CO2": "1", "N2O": "300"}, faaliyet="litre"),
     "expected": S(["fuel", "litre", "CO2_kg", "N2O_kg", "co2e_kg"],
                   EK(YARI, [["1.3", "0.0", "1.3"], ["0.3", "0.0", "0.3"], ["0.8", "0.0", "0.8"],
                             ["0.1", "0.0", "0.1"], ["1.2", "0.0", "1.2"], ["1.3", "0.0", "1.3"],
                             ["0.3", "0.0", "0.6"], ["0.5", "0.0", "1.1"]]))},
    {"id": "co2e-from-unrounded", "case": "edge", "covers": ["co2e-from-unrounded"], "oracle": "co2e-from-unrounded",
     "input": E(FQ, [["k", "1"], ["k", "3"]], ["CO2", "CH4"], {"k": {"CO2": "0.4", "CH4": "0.4"}}, 0,
                {"CO2": "1", "CH4": "25"}),
     "expected": S(FQ + ["CO2_kg", "CH4_kg", "co2e_kg"], [["k", "1", "0", "0", "10"], ["k", "3", "1", "1", "31"]])},
    {"id": "gas-case-sensitive", "case": "edge", "covers": ["gas-case-sensitive"], "oracle": "gas-case-sensitive",
     "input": E(FQ, [["k", "3"]], ["CO2", "co2"], {"k": {"CO2": "1", "co2": "2"}}, 0, {"CO2": "1", "co2": "10"}),
     "expected": S(FQ + ["CO2_kg", "co2_kg", "co2e_kg"], [["k", "3", "3", "6", "63"]])},
    {"id": "exact-key-match", "case": "edge", "covers": ["exact-key-match"], "oracle": "exact-key-match",
     "input": E(FQ, ANAHTAR, C1, {" diesel": {"CO2": "2"}, "diesel": {"CO2": "3"}, "Diesel": {"CO2": "5"}}, 0),
     "expected": S(FQ + ["CO2_kg"], EK(ANAHTAR, [["2"], ["3"], ["5"]]))},
    {"id": "key-case-mismatch", "case": "invalid", "covers": ["exact-key-match"], "oracle": "sozlesme",
     "input": E(["fuel", "litre"], [["diesel", "0.5"]], C1, ORNEK2_F, 1, faaliyet="litre")},
    {"id": "key-cell-empty", "case": "invalid", "covers": ["exact-key-match"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"], ["", "1"]], C1, K1, 0)},
    {"id": "co2e-gas-without-gwp", "case": "edge", "covers": ["co2e-name"], "oracle": "co2e-name",
     "input": E(FQ, [["k", "1.5"]], ["co2e"], {"k": {"co2e": "2"}}, 1),
     "expected": S(FQ + ["co2e_kg"], [["k", "1.5", "3.0"]])},
    {"id": "co2e-column-without-gwp", "case": "edge", "covers": ["co2e-name"], "oracle": "co2e-name",
     "input": E(["fuel", "qty", "co2e_kg"], [["k", "2", "x"]], C1, K1, 0),
     "expected": S(["fuel", "qty", "co2e_kg", "CO2_kg"], [["k", "2", "x", "2"]])},
    {"id": "co2e-gas-with-gwp", "case": "invalid", "covers": ["co2e-name"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], ["co2e"], {"k": {"co2e": "1"}}, 0, {"co2e": "1"})},
    {"id": "gas-column-exists", "case": "invalid", "covers": ["co2e-name"], "oracle": "sozlesme",
     "input": E(["fuel", "qty", "CO2_kg"], [["k", "1", "5"]], C1, K1, 0)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": E(FQ, [["k", "0100.50"], ["k", "1.00000000"], ["k", "-0.0"]], C1, {"k": {"CO2": "002.0"}}, 2),
     "expected": S(FQ + ["CO2_kg"], [["k", "0100.50", "201.00"], ["k", "1.00000000", "2.00"],
                                     ["k", "-0.0", "0.00"]])},
    {"id": "factor-missing-gas", "case": "invalid", "covers": ["gas-set-equality"], "oracle": "sozlesme",
     "input": E(["fuel", "litre"], [["Diesel", "0.5"]], C1, {"Diesel": {}}, 1, faaliyet="litre")},
    {"id": "factor-extra-gas", "case": "invalid", "covers": ["gas-set-equality"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], C1, {"k": {"CO2": "1", "CH4": "0"}}, 0)},
    {"id": "gwp-missing-gas", "case": "invalid", "covers": ["gas-set-equality"], "oracle": "sozlesme",
     "input": E(FQ, [["k", "1"]], ["CO2", "CH4"], {"k": {"CO2": "1", "CH4": "0"}}, 0, {"CO2": "1"})},
    # önkoşullar
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": E(FQ, [["1", "x"]], C1, {"1": {"CO2": "1"}}, 0, faaliyet="fuel")},
]
