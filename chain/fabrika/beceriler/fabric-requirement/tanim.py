from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "fabric-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute fabric requirement per marker row in metres and kilograms from marker length, plies, width, "
            "GSM and waste percent, exactly, and append fabric_m and fabric_kg as new columns of the shared table.")
GOVDE = (
    "Her pastal satırında pastal boyu, kat sayısı, kumaş eni, gramaj ve fire oranından fireli kumaş ihtiyacını metre "
    "ve kilogram olarak hesaplar ve `fabric_m`, `fabric_kg` adlı iki yeni sütun olarak en sona ekler. Kaynak: serim "
    "uzunluğu = pastal boyu × kat sayısı; kumaş kütlesi = uzunluk × en × birim alan kütlesi (gramaj, g/m²; "
    "FED-STD-191A Yöntem 5041).\n\n"
    "Girdi: `table`, `marker_length_column`, `plies_column`, `width_cm`, `gsm`, `waste_percent`; hepsi zorunlu, başka "
    "alan yok. `width_cm`, `gsm`, `waste_percent` ya `{\"column\": ad}` ya `{\"constant\": ondalık metin}` (tam olarak "
    "bir alan). Sütun olarak verilen bütün adlar birbirinden farklıdır.\n\n"
    "- Birimler sabittir, dönüşüm yoktur: pastal boyu m (bir katın boyu), kat sayısı adet, en cm, gramaj g/m², fire "
    "yüzde (`3` = %3).\n"
    "- Değer kuralları: pastal boyu > 0; kat sayısı tam sayı değerli (`50.0` = 50, `50.5` geçersiz) ve ≥ 1; en > 0; "
    "gramaj > 0; 0 ≤ fire ≤ 100. `-0` sıfırdır: fire için geçerli, diğerleri için geçersiz.\n"
    "- Hesap (kesin kesir, ara yuvarlama yok): m = boy × kat × (1 + fire / 100); kg = m × (en / 100) × gramaj / "
    "1000, kesin m'den.\n"
    "- Yazım: `fabric_m` 2, `fabric_kg` 3 kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `1.005` → `1.01`, "
    "`0.1005` → `0.101`) yuvarlanır ve tam o kadar basamakla yazılır (`320` → `320.00`); sıfır `0.00` / `0.000`, "
    "`-0` yazılmaz.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `fabric_m`, `fabric_kg`. Satır sayısı ve sırası "
    "değişmez; satırlar bağımsızdır, birleştirme yapılmaz. `fabric_m` ya da `fabric_kg` girdi tablosunda varsa "
    "girdi geçersizdir.\n"
    "- Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32 dahil) girdi geçersizdir.\n"
    "- Sabit değerler satır olmasa da desene ve değer kurallarına uyar; satırsız tablo: yalnız iki sütun adı "
    "eklenir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; boş, boşluklu, `+6`, `.5`, `6.`, `6,4`, `1e2` "
    "geçersiz. Sabit değer JSON metnidir.\n\n"
    "Önkoşullar: ortak tablo (en az bir sütun, boş olmayan benzersiz adlar, her satır başlık genişliğinde); ad "
    "eşleşmesi birebir ve harf duyarlı; adı geçen sütunlar tabloda vardır; adı geçmeyen sütunlar denetlenmez ve "
    "aynen taşınır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
PARAM = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "marker_length_column", "plies_column", "width_cm", "gsm", "waste_percent"],
    "description": ("Pastal tablosu, pastal boyu (m) ve kat sayısı sütunları; en (cm), gramaj (g/m²) ve fire (%) "
                    "sütundan ya da sabitten. Sonuç m 2, kg 3 kesir basamağı, half_up."),
    "properties": {
        "table": TABLO, "marker_length_column": SUTUN_ADI, "plies_column": SUTUN_ADI,
        "width_cm": PARAM, "gsm": PARAM, "waste_percent": PARAM,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-params", "constant-params", "mixed-params"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "no-rows", "plies-integer", "positive-values",
            "waste-range"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-names", "half-up-tie", "kg-from-exact-m", "unchecked-columns",
         "zero-result"]
KAPSAM = {
    "constant-params": "En, gramaj ve fire sabit (180 cm, 160 g/m², %3); pastal boyu ve kat sütundan.",
    "column-params": "Beş değerin hepsi sütundan; satır başına farklı en, gramaj ve fire.",
    "mixed-params": "En ve fire sütundan, gramaj sabit.",
    "waste-range": "Fire `0`, `-0`, `-0.0`, `99.99999999` ve `100` geçerli; `100.00000001`, `100.01` ve "
                   "`-0.00000001` INVALID_INPUT.",
    "plies-integer": "Kat `1`, `50.0`, `1.00000000` geçerli; `50.5`, `0`, `0.99999999` ve boş hücre INVALID_INPUT.",
    "positive-values": "Pastal boyu, en ve gramaj `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı m ve kg geçerli; çarpımla ya da yuvarlamayla 33 basamağa çıkan m, ya da "
                          "m sınırdayken 33 basamaklı kg INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre kesin hesaplanır; 9 kesir basamağı hücrede ya da sabitte "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `fabric_m`, `fabric_kg` adları eklenir; sabitler yine doğrulanır, adı geçen "
               "sütun tabloda olmalı, çıkış adı tabloda olmamalı.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: m `1.005` → `1.01`, `0.125` → `0.13`, `29.355` → `29.36`; kg `0.1005` → "
                   "`0.101`, `0.0125` → `0.013`; yarıya yakın `0.12499999` aşağı.",
    "kg-from-exact-m": "kg yuvarlanmamış m'den: m `2.004` (`2.00` yazılır) ile kg `2.004`.",
    "zero-result": "Sıfıra yuvarlanan sonuç `0.00` / `0.000` yazılır.",
    "duplicate-rows": "Birebir aynı iki satır ayrı ayrı hesaplanır, birleştirilmez.",
    "unchecked-columns": "Adı geçmeyen sütundaki boş, metin ve boşluklu hücreler denetlenmez, aynen taşınır.",
    "decimal-forms": "`06.40`, `050`, `180.00`, `0160`, `3.0` sayısal değeriyle hesaplanır; hücreler olduğu gibi "
                     "kalır.",
    "exact-names": "`Kat` ile `kat` ayrı adlar; yalnız boşluk adı `\" \"` eşlenir; `FABRIC_M` çıkış adıyla çakışmaz.",
}
ORNEK_GECERLI = "constant-params"
ORNEK_GECERSIZ = "plies-fractional"
OGRETI = ("Serim uzunluğu pastal boyu ile kat sayısının çarpımıdır; fire bu uzunluğa yüzde olarak eklenir. Kütle, "
          "fireli uzunluk × en (m) × gramaj (g/m²) ile gram, 1000'e bölünerek kilogram olur. Hesap kesin kesirle "
          "yapılır; kg yuvarlanmamış m'den hesaplanır, m 2 ve kg 3 kesir basamağına yalnız sonda bir kez yarımda "
          "sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Tanımlar: serim uzunluğu = pastal boyu × kat sayısı; kumaş kütlesi = uzunluk × en × birim alan kütlesi "
          "(FED-STD-191A Yöntem 5041, ABD federal standardı, kamu malı). Beklenen değerler beceri koşusundan önce "
          "elle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile ayrı bir kesin çarpım ve yarım "
          "karşılaştırması yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: m = boy × kat × (1 + fire/100) kesin; kg = m × en/100 × gramaj/1000 kesin m'den; sonra m 2, kg 3
kesir basamağına, atılan kısım yarıyla karşılaştırılarak `half_up` (tam yarıda sıfırdan uzağa) yuvarlandı.
N = 99999999999999999999999999999999 (32 dokuz).

Sözleşmenin sessiz kaldığı noktalar (bunlar için vektör yazılmadı):
- Yinelenen JSON anahtarı `INVALID_JSON`'dur; vektör dosyası JCS nesnesi olduğundan bu vektörlerle ifade edilemez.

## constant-params
En 180, gramaj 160, fire 3 (sözleşme Örnek 1). P1: 6.40 × 50 = 320; × 1.03 = 329.6 → 329.60;
kg = 329.6 × 1.8 × 0.16 = 94.9248 → 94.925 (atılan 8 > 5).
P2: 5.125 × 40 = 205; × 1.03 = 211.15 → 211.15; kg = 211.15 × 0.288 = 60.8112 → 60.811.

## column-params
Sözleşme Örnek 2. P2: 2.375 × 12 = 28.5; × 1.025 = 29.2125 → 29.21; kg = 29.2125 × 1.5 × 0.2 = 8.76375 → 8.764.
P3: 1.005 × 1 × 1 = 1.005 → 1.01 (tam yarı); kg = 1.005 × 1 × 0.1 = 0.1005 → 0.101 (tam yarı).

## mixed-params
Gramaj sabit 220. P4: 3.20 × 80 = 256; × 1.05 = 268.8 → 268.80; kg = 268.8 × 1.65 × 0.22 = 268.8 × 0.363 =
97.5744 → 97.574. P5: 1.85 × 24 = 44.4; × 1 = 44.4 → 44.40; kg = 44.4 × 1.525 × 0.22 = 44.4 × 0.3355 = 14.8962 →
14.896.

## waste-range
Boy 2, kat 10 (serim 20), en 100, gramaj 100 → kg = m × 1 × 0.1 = m / 10.
Fire 0, -0, -0.0 → m 20 → 20.00, kg 2.000. Fire 100 → m 40 → 40.00, kg 4.000.
Fire 99.99999999 → m = 20 × 1.9999999999 = 39.999999998 → 40.00; kg 3.9999999998 → 4.000.
Fire 100.00000001 (hücre), 100.01 (sabit), -0.00000001 (hücre) → aralık dışı → INVALID_INPUT.

## plies-integer
Boy 2, en 100, gramaj 100, fire 0. Kat 1 → m 2.00, kg 0.200. Kat 50.0 = 50 → m 100.00, kg 10.000.
Kat 1.00000000 = 1 → 2.00, 0.200. Kat 50.5, 0.99999999 (tam sayı değil), 0 (< 1), boş → INVALID_INPUT.

## positive-values
Fire sabit 0. Boy 0.00000001, kat 1, en 0.00000001, gramaj 0.00000001 → m 0.00000001 → 0.00;
kg = 1e-8 × 1e-10 × 1e-11 → 0.000. İkinci satır boy 1, kat 1, en 100, gramaj 100 → 1.00, 0.100.
Boy 0, boy -0, en sabit 0 → INVALID_INPUT.

## integer-digits-max
Kat 1, en 100, gramaj 1000, fire 0 → kg = m × 1 × 1 = m. Boy N.994 → m N.99 (atılan 4), kg N.994 (32 tam
basamak) → geçerli.
Boy N, kat 2 → m 2N = 199…98 (33 basamak) → INVALID_INPUT. Boy N.995 → m yuvarlamayla 10^32 (33 basamak) →
INVALID_INPUT. Boy N, kat 1, en 100, gramaj 10000 → m N.00 geçerli ama kg = 10N (33 basamak) → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı değerler positive-values bölümünde. Boy hücresi 6.400000001 ve gramaj sabiti 160.000000001
(9 kesir basamağı) → desen dışı → INVALID_INPUT.

## no-rows
Satırsız tablo: columns + [fabric_m, fabric_kg], rows []. Satırsızken fire sabiti 100.01, tabloda olmayan en
sütunu `en`, tabloda zaten olan `fabric_kg` → INVALID_INPUT.

## half-up-tie
En 100, gramaj 100, fire 0, kat 1 → kg = m / 10. Boy 0.125 → m 0.13 (tam yarı), kg 0.0125 → 0.013 (tam yarı).
Boy 0.12499999 → m 0.12 (yarının altı), kg 0.012499999 → 0.012. Boy 1.005 → 1.01, kg 0.1005 → 0.101.

## kg-from-exact-m
Kat 1, en 100, gramaj 1000, fire 0 → kg = kesin m. Boy 2.004 → m 2.00, kg 2.004 (yazılan m'den 2.000 olurdu).
Boy 1.005 → m 1.01, kg 1.005 (yazılan m'den 1.010 olurdu).

## duplicate-rows
Örnek 1 satırı P1 iki kez → iki satır da 329.60, 94.925.

## unchecked-columns
En 180, gramaj 160, fire 3. Satır 1: boy 6.40, kat 50 → 329.60, 94.925. Satır 2: 2.375 × 12 = 28.5; × 1.03 =
29.355 → 29.36 (tam yarı); kg = 29.355 × 0.288 = 8.45424 → 8.454. `pastal` ve `not` hücreleri (``, `abc`,
`x y`, ` 1e2 `) denetlenmez.

## decimal-forms
Boy 06.40 = 6.4, kat 050 = 50, en 180.00, gramaj 0160, fire 3.0 → Örnek 1 ile aynı: 329.60, 94.925.

## exact-names
Kat sütunu `kat` (10), boy sütunu `" "` (2), en 100, gramaj 100, fire 0 → m 20.00, kg 2.000. `Kat` hücresi
`x` denetlenmez; `FABRIC_M` sütunu `fabric_m` ile çakışmaz. Yalnız `Kat` varken `kat` istenirse → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, en, gr, fire, boy="boy_m", kat="kat": {  # noqa: E731
    "table": tablo, "marker_length_column": boy, "plies_column": kat, "width_cm": en, "gsm": gr,
    "waste_percent": fire}
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
PBK = ["pastal", "boy_m", "kat"]
PBK_C = PBK + ["fabric_m", "fabric_kg"]
TUM = ["pastal", "boy_m", "kat", "en", "gr", "fire"]
N = "9" * 32
ORN1 = lambda satirlar: B(T(PBK, satirlar), SAB("180"), SAB("160"), SAB("3"))  # noqa: E731
YUZ = lambda satirlar, fire="0": B(T(PBK, satirlar), SAB("100"), SAB("100"), SAB(fire))  # noqa: E731
BIN = lambda satirlar: B(T(PBK, satirlar), SAB("100"), SAB("1000"), SAB("0"))  # noqa: E731
FIRE_C = ["pastal", "boy_m", "kat", "fire"]
FIRE = [["W1", "2", "10", "0"], ["W2", "2", "10", "100"], ["W3", "2", "10", "-0"], ["W4", "2", "10", "-0.0"],
        ["W5", "2", "10", "99.99999999"]]
FIREB = lambda satirlar: B(T(FIRE_C, satirlar), SAB("100"), SAB("100"), SUT("fire"))  # noqa: E731
KAT = [["K1", "2", "1"], ["K2", "2", "50.0"], ["K3", "2", "1.00000000"]]
EN_GR = ["pastal", "boy_m", "kat", "en", "gr"]
POZ = [["Z1", "0.00000001", "1", "0.00000001", "0.00000001"], ["Z2", "1", "1", "100", "100"]]
POZB = lambda satirlar: B(T(EN_GR, satirlar), SUT("en"), SUT("gr"), SAB("0"))  # noqa: E731
YARI = [["Y1", "0.125", "1"], ["Y2", "0.12499999", "1"], ["Y3", "1.005", "1"]]
KESIN = [["E1", "2.004", "1"], ["E2", "1.005", "1"]]
DENETSIZ_C = ["pastal", "boy_m", "kat", "not"]
DENETSIZ = [["", "6.40", "50", "abc"], ["x y", "2.375", "12", " 1e2 "]]
ADLAR_C = ["Kat", "kat", " ", "FABRIC_M"]
ADLAR = [["x", "10", "2", ""]]
VEKTORLER = [
    {"id": "constant-params", "case": "typical", "covers": ["constant-params"], "oracle": "constant-params",
     "input": ORN1([["P1", "6.40", "50"], ["P2", "5.125", "40"]]),
     "expected": SONUC(PBK_C, [["P1", "6.40", "50", "329.60", "94.925"], ["P2", "5.125", "40", "211.15", "60.811"]])},
    {"id": "column-params", "case": "typical", "covers": ["column-params", "half-up-tie"], "oracle": "column-params",
     "input": B(T(TUM, [["P2", "2.375", "12", "150", "200", "2.5"], ["P3", "1.005", "1", "100", "100", "0"]]),
                SUT("en"), SUT("gr"), SUT("fire")),
     "expected": SONUC(TUM + ["fabric_m", "fabric_kg"],
                       [["P2", "2.375", "12", "150", "200", "2.5", "29.21", "8.764"],
                        ["P3", "1.005", "1", "100", "100", "0", "1.01", "0.101"]])},
    {"id": "mixed-params", "case": "typical", "covers": ["mixed-params"], "oracle": "mixed-params",
     "input": B(T(["pastal", "boy_m", "kat", "en", "fire"],
                  [["P4", "3.20", "80", "165", "5"], ["P5", "1.85", "24", "152.5", "0"]]),
                SUT("en"), SAB("220"), SUT("fire")),
     "expected": SONUC(["pastal", "boy_m", "kat", "en", "fire", "fabric_m", "fabric_kg"],
                       [["P4", "3.20", "80", "165", "5", "268.80", "97.574"],
                        ["P5", "1.85", "24", "152.5", "0", "44.40", "14.896"]])},
    # sınırlar
    {"id": "waste-range-edges", "case": "boundary", "covers": ["waste-range"], "oracle": "waste-range",
     "input": FIREB(FIRE),
     "expected": SONUC(FIRE_C + ["fabric_m", "fabric_kg"],
                       EK(FIRE, [("20.00", "2.000"), ("40.00", "4.000"), ("20.00", "2.000"), ("20.00", "2.000"),
                                 ("40.00", "4.000")]))},
    {"id": "waste-over-constant", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": B(T(PBK, [["P1", "6.40", "50"]]), SAB("180"), SAB("160"), SAB("100.01"))},
    {"id": "waste-over-cell", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": FIREB([["W1", "2", "10", "0"], ["W2", "2", "10", "100.00000001"]])},
    {"id": "waste-negative-cell", "case": "invalid", "covers": ["waste-range"], "oracle": "sozlesme",
     "input": FIREB([["W1", "2", "10", "-0.00000001"]])},
    {"id": "plies-integer-forms", "case": "boundary", "covers": ["plies-integer"], "oracle": "plies-integer",
     "input": YUZ(KAT),
     "expected": SONUC(PBK_C, EK(KAT, [("2.00", "0.200"), ("100.00", "10.000"), ("2.00", "0.200")]))},
    {"id": "plies-fractional", "case": "invalid", "covers": ["plies-integer"], "oracle": "sozlesme",
     "input": ORN1([["P1", "6.40", "50.5"]])},
    {"id": "plies-empty", "case": "invalid", "covers": ["plies-integer"], "oracle": "sozlesme",
     "input": ORN1([["P1", "6.40", ""]])},
    {"id": "plies-zero", "case": "invalid", "covers": ["plies-integer"], "oracle": "sozlesme",
     "input": YUZ([["K1", "2", "1"], ["K2", "2", "0"]])},
    {"id": "plies-below-one", "case": "invalid", "covers": ["plies-integer"], "oracle": "sozlesme",
     "input": YUZ([["K1", "2", "0.99999999"]])},
    {"id": "positive-minimum", "case": "boundary", "covers": ["fraction-digits-max", "positive-values", "zero-result"],
     "oracle": "positive-values", "input": POZB(POZ),
     "expected": SONUC(EN_GR + ["fabric_m", "fabric_kg"], EK(POZ, [("0.00", "0.000"), ("1.00", "0.100")]))},
    {"id": "marker-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": YUZ([["P1", "0", "10"]])},
    {"id": "width-constant-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": B(T(PBK, [["P1", "6.40", "50"]]), SAB("0"), SAB("160"), SAB("3"))},
    {"id": "gsm-constant-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": B(T(PBK, [["P1", "6.40", "50"]]), SAB("180"), SAB("-0"), SAB("3"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BIN([["X", N + ".994", "1"]]),
     "expected": SONUC(PBK_C, [["X", N + ".994", "1", N + ".99", N + ".994"]])},
    {"id": "integer-digits-over-m", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": YUZ([["X", N, "2"]])},
    {"id": "integer-digits-over-m-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": BIN([["X", N + ".995", "1"]])},
    {"id": "integer-digits-over-kg", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(PBK, [["X", N, "1"]]), SAB("100"), SAB("10000"), SAB("0"))},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": ORN1([["P1", "6.400000001", "50"]])},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme",
     "input": B(T(PBK, [["P1", "6.40", "50"]]), SAB("180"), SAB("160.000000001"), SAB("3"))},
    {"id": "no-rows-constants", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": ORN1([]), "expected": SONUC(PBK_C, [])},
    {"id": "no-rows-columns", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(TUM, []), SUT("en"), SUT("gr"), SUT("fire")),
     "expected": SONUC(TUM + ["fabric_m", "fabric_kg"], [])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows", "waste-range"], "oracle": "sozlesme",
     "input": B(T(PBK, []), SAB("180"), SAB("160"), SAB("100.01"))},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(PBK, []), SUT("en"), SAB("160"), SAB("3"))},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(PBK + ["fabric_kg"], []), SAB("180"), SAB("160"), SAB("3"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": YUZ(YARI),
     "expected": SONUC(PBK_C, EK(YARI, [("0.13", "0.013"), ("0.12", "0.012"), ("1.01", "0.101")]))},
    {"id": "kg-from-exact-m", "case": "edge", "covers": ["half-up-tie", "kg-from-exact-m"],
     "oracle": "kg-from-exact-m", "input": BIN(KESIN),
     "expected": SONUC(PBK_C, EK(KESIN, [("2.00", "2.004"), ("1.01", "1.005")]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": ORN1([["P1", "6.40", "50"], ["P1", "6.40", "50"]]),
     "expected": SONUC(PBK_C, [["P1", "6.40", "50", "329.60", "94.925"], ["P1", "6.40", "50", "329.60", "94.925"]])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["half-up-tie", "unchecked-columns"],
     "oracle": "unchecked-columns",
     "input": B(T(DENETSIZ_C, DENETSIZ), SAB("180"), SAB("160"), SAB("3")),
     "expected": SONUC(DENETSIZ_C + ["fabric_m", "fabric_kg"],
                       EK(DENETSIZ, [("329.60", "94.925"), ("29.36", "8.454")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(TUM, [["P1", "06.40", "050", "180.00", "0160", "3.0"]]), SUT("en"), SUT("gr"), SUT("fire")),
     "expected": SONUC(TUM + ["fabric_m", "fabric_kg"],
                       [["P1", "06.40", "050", "180.00", "0160", "3.0", "329.60", "94.925"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(ADLAR_C, ADLAR), SAB("100"), SAB("100"), SAB("0"), boy=" ", kat="kat"),
     "expected": SONUC(ADLAR_C + ["fabric_m", "fabric_kg"], EK(ADLAR, [("20.00", "2.000")]))},
    # önkoşullar ve şema
    {"id": "named-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["pastal", "boy_m", "Kat"], [["P1", "6.40", "50"]]), SAB("180"), SAB("160"), SAB("3"))},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(PBK + ["fabric_m"], [["P1", "6.40", "50", ""]]), SAB("180"), SAB("160"), SAB("3"))},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(PBK + ["x"], [["P1", "6.40", "50", "180"]]), SUT("x"), SUT("x"), SAB("3"))},
    {"id": "constant-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(PBK, [["P1", "6.40", "50"]]), {"constant": 180}, SAB("160"), SAB("3"))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1([["P1", "6.40", "50"], ["P2", "6.40"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in ORN1([["P1", "6.40", "50"]]).items() if k != "gsm"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**ORN1([["P1", "6.40", "50"]]), "unit": "m"}},
]
