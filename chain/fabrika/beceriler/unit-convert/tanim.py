from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "unit-convert"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert a decimal column between units proportionally with a unit table given in the request, exactly, "
            "and append the half-up rounded result as a new column of the shared table. Use it before calculations.")
GOVDE = (
    "Her satırda `value_column` değerini, istekte verilen birim tablosunun çarpanlarıyla kaynak birimden "
    "`target_unit` birimine orantılı olarak çevirir ve sonucu `output_column` adıyla tablonun sonuna ekler. Hiçbir "
    "birim çarpanı beceriye gömülü değildir; hepsi istekten gelir. Kaynak: SI Broşürü (BIPM, 9. baskı) ve NIST SP "
    "811 birim tanım ilişkileri.\n\n"
    "Girdi: `table`, `value_column`, `source_unit` (`{\"column\": ad}` ya da `{\"constant\": birim adı}`, tam "
    "olarak bir alan), `target_unit`, `units`, `output_column`, `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, "
    "başka alan yoktur.\n\n"
    "- `units`: birim adı → ortak taban birime çarpan (1 birim = çarpan × taban); en az 1 birim; çarpan ondalık "
    "metin ve > 0 (`-0` sıfırdır). Bütün birimlerin aynı büyüklüğü ve tabanı paylaşması kullanıcının "
    "sorumluluğundadır.\n"
    "- Birim adı boş değildir ve yalnız boşluktan oluşmaz; adlar birebir, harf duyarlı karşılaştırılır, kırpma ve "
    "Unicode normalleştirme yoktur (`kWh` ≠ `KWH` ≠ `kWh `).\n"
    "- `target_unit` ve `source_unit.constant` `units` anahtarlarından biridir (satır olmasa da). "
    "`source_unit.column` hücreleri `units` anahtarlarından biridir; boş, yalnız boşluklu ya da tabloda olmayan "
    "birim geçersizdir.\n"
    "- `value_column` hücresi ondalık metindir (negatif olabilir, boş olamaz).\n"
    "- Hesap kesin kesirdir: sonuç = değer × çarpan(kaynak) / çarpan(hedef); kaynak ve hedef aynıysa değerin "
    "kendisi. Sonuç `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır, tam `decimals` "
    "basamakla yazılır (`decimals` 0 ise nokta yok); sıfıra yuvarlanan negatif sonuç `0.000` yazılır. Yuvarlanmış "
    "sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Yalnız orantılı dönüşüm; ötelemeli dönüşümler (°C↔°F, gösterge↔mutlak basınç) kapsam dışıdır.\n"
    "- Çıkış: girdi sütunları aynı sırada ve değişmeden, en sonda `output_column`. `output_column` tabloda yoktur; "
    "`value_column` ile `source_unit.column` farklıdır. Satırsız tablo: yalnız sütun adı eklenir.\n\n"
    "Önkoşullar: ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (hücreler ve çarpanlar); her satır başlık "
    "genişliğinde; adı geçen sütunlar tabloda var; adı geçmeyen sütunlar denetlenmeden kopyalanır. JSON nesnesinde "
    "yinelenen anahtar `INVALID_JSON`. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "value_column", "source_unit", "target_unit", "units", "output_column", "decimals"],
    "description": "Tablo, değer sütunu, kaynak birim (sütun ya da sabit), hedef birim, birim çarpan tablosu, yeni "
                   "sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "source_unit": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "minLength": 1}}}]},
        "target_unit": {"type": "string", "minLength": 1},
        "units": {"type": "object", "minProperties": 1, "propertyNames": {"minLength": 1},
                  "additionalProperties": {"type": "string", "pattern": ONDALIK}},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-source", "constant-source"]
SINIRLAR = ["decimals-range", "factor-positive", "fraction-digits-max", "integer-digits-max", "no-rows"]
UCLAR = ["equal-decimal-forms", "exact-unit-names", "half-up-tie", "negative-values", "negative-zero",
         "non-terminating", "same-unit"]
KAPSAM = {
    "column-source": "Birim her satırda bir sütundan (kWh, GJ, MJ → GJ); diğer sütunlar denetlenmez.",
    "constant-source": "Bütün satırlar için sabit kaynak birim (lb → kg).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "factor-positive": "Çarpan `0.00000001` geçerli (ona bölüm 10^8 kat); `0` ve kullanılmayan birimde `-0` "
                       "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer geçerli; 9 kesir basamaklı değer ve çarpan INVALID_INPUT.",
    "integer-digits-max": "±32 tam basamaklı sonuç geçerli; çarpımla ya da yuvarlamayla (eksi yönde de) 33 basamak "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sütun adı; satırsızken tabloda olmayan hedef, sabit kaynak ya da kaynak "
               "sütunu INVALID_INPUT.",
    "equal-decimal-forms": "`007.50`, `03.60`, `1.0`, `-0.0` sayısal değeriyle hesaplanır; hücreler aynen kalır.",
    "exact-unit-names": "`Mm` ile `mm`, mikro işareti `µm` (U+00B5) ile Yunan mü `μm` (U+03BC) ayrı adlardır; "
                        "`kwh`, `KWH`, `kWh `, boş ve yalnız boşluklu ad INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: `0.0005` → `0.001`, `-0.0005` → `-0.001`, `1.5` → `2`.",
    "negative-values": "Eksi değerler: `-1500` m → `-2` km, `-2` ft → `-0.6667` yd.",
    "negative-zero": "Sıfıra yuvarlanan eksi sonuç ve `-0.0` değer `-` işaretsiz yazılır.",
    "non-terminating": "Sonlu olmayan kesirler (1/3.6, 1/3, 1/36) kesin hesaplanıp yalnız sonda yuvarlanır.",
    "same-unit": "Kaynak ve hedef aynı birim: değer kendisi, yine yuvarlanır (`1.005` → `1.01`).",
}
ORNEK_GECERLI = "column-source"
ORNEK_GECERSIZ = "unit-cell-case"
OGRETI = ("Dönüşüm, değerin kaynak çarpanıyla çarpılıp hedef çarpanına bölünmesidir; bölüm kesin kesir olarak "
          "tutulur ve yalnız sonda bir kez yuvarlanır. Birim adları birebir karşılaştırılır; tabloda olmayan birim, "
          "sıfır ya da eksi çarpan tek bir yerde olsa da bütün girdiyi reddeder. Çarpanlar kullanıcının verdiği "
          "değerlerdir.")
KAYNAK = ("Birim ilişkileri: SI Broşürü (BIPM, 9. baskı) ve NIST SP 811; vektörlerde yalnız tanım gereği kesin "
          "çarpanlar kullanıldı (1 kWh = 3.6 MJ, 1 lb = 0.45359237 kg, 1 ft = 0.3048 m, 1 yd = 0.9144 m, 1 in = "
          "0.0254 m). Beklenen sonuçlar beceri koşusundan önce elle kesir olarak hesaplanıp yuvarlandı; yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: sonuç = değer × çarpan(kaynak) / çarpan(hedef), kesin kesir; en sonda `decimals` basamağına
`half_up` (tam yarıda sıfırdan uzağa) yuvarlandı. Sıfıra yuvarlanan eksi sonuç işaretsiz yazılır.

Varsayımlar ve notlar (sözleşmenin açık söylemediği ya da vektörle sınanamayan noktalar):
- Sonuç sözleşmedeki gibi `{"table": {"columns": [...], "rows": [...]}}` biçimindedir (`table` sarmalı).
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle ifade edilemez; vektör yok.
- `decimals` için `2.0` geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` değeri `2` olur ve girdi geçerli
  hâle gelir; bu yüzden `2.0` vektörü yazılmadı. Metin `"2"` ile sınandı.
- Sözleşme `output_column` adının boş olup olamayacağını ve birim adı uzunluğunu ayrıca söylemez; sınanmadı.

## column-source
Sözleşme Örnek 1. Taban MJ: MJ 1, kWh 3.6, GJ 1000; hedef GJ, decimals 4.
M1 1500 kWh: 1500 × 3.6 / 1000 = 5.4 → 5.4000. M2 2.5 GJ: 2.5 → 2.5000. M3 100 MJ: 0.1 → 0.1000.

## constant-source
kg 1, g 0.001, lb 0.45359237, t 1000; kaynak lb, hedef kg, decimals 3.
1 → 0.45359237 → 0.454. 10 → 4.5359237 → 4.536. 2.2 → 0.997903214 → 0.998. 0 → 0.000.

## half-up-tie
Sözleşme Örnek 2. MJ 1, kWh 3.6; kaynak MJ, hedef kWh, decimals 3.
10 / 3.6 = 2.777… → 2.778. -1 / 3.6 = -0.2777… → -0.278. 0.0018 / 3.6 = 0.0005 tam yarı → 0.001.
-0.0018 / 3.6 = -0.0005 → -0.001. -0.0017 / 3.6 = -0.000472… → 0.000 (`-0.000` değil).

## decimals-zero
m 1, km 1000, cm 0.01; hedef km, decimals 0. 1500 m → 1.5 → 2. 499 m → 0.499 → 0. -1500 m → -1.5 → -2.
-499 m → -0.499 → 0 (`-0` değil). 250000 cm → 2500 m → 2.5 km → 3. 3 km → 3.

## decimals-eight
m 1, km 1000; kaynak m, hedef km, decimals 8. 1 → 0.001 → 0.00100000. 0.00001 → 0.00000001.
0.000005 → 0.000000005 tam yarı → 0.00000001. 0.00000499 → 0.00000000499 → 0.00000000.
-0.000005 → -0.00000001. -0.00000499 → 0.00000000.

## factor-positive
base 1, u 0.00000001; hedef u, decimals 0. 1 base → 1 / 0.00000001 = 100000000. 0.00000001 base → 1. 3 u → 3.
-2.5 base → -250000000.

## integer-digits-max
N = 32 dokuz. a 1, b 1; kaynak a, hedef b, decimals 0. N → N; -N → -N; N.4 → N; -N.4 → -N.
Dışı: a 10 iken N → 10N (33 basamak) INVALID_INPUT; N.5 → 10^32 INVALID_INPUT; -N.5 → -10^32 INVALID_INPUT.

## no-rows
Satırsız tablo: columns [v] + v_kWh (sabit kaynak) ya da [v, u] + out (kaynak sütunu), rows [].

## same-unit
kWh 3.6, MJ 1; kaynak ve hedef kWh, decimals 2. 1.005 → 1.01 (tam yarı); -1.005 → -1.01; 7 → 7.00;
-0.001 → 0.00; 2.344 → 2.34. Kesin hesapta 1.005 × 3.6 / 3.6 = 1.005.

## exact-unit-names
m 1, mm 0.001, Mm 1000000; hedef m, decimals 3. 1 Mm → 1000000.000; 1 mm → 0.001; 2500 mm → 2.500.
m 1, µm (U+00B5) 0.000001; hedef m, decimals 6. 5 µm → 0.000005; 1 m → 1.000000.
Yunan mü ile yazılmış `μm` (U+03BC) hücresi tabloda yok → INVALID_INPUT.

## non-terminating
ft 0.3048, yd 0.9144, in 0.0254; hedef yd, decimals 4. ft/yd = 3048/9144 = 1/3; in/yd = 254/9144 = 1/36.
1 ft → 0.3333. 2 ft → 0.6667. 1 in → 0.02777… → 0.0278. -2 ft → -0.6667. -1 in → -0.0278. 3 ft → 1.0000.

## equal-decimal-forms
kWh 03.60, MJ 1.0; kaynak kWh, hedef MJ, decimals 2. 007.50 → 7.5 × 3.6 = 27 → 27.00; -0.0 → 0.00;
1.00000000 → 3.60.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731


def U(sutunlar, satirlar, kaynak, hedef, birimler, ondalik, deger="v", cikis="out"):
    return {"table": T(sutunlar, satirlar), "value_column": deger, "source_unit": kaynak, "target_unit": hedef,
            "units": birimler, "output_column": cikis, "decimals": ondalik}


SUT = lambda ad="u": {"column": ad}  # noqa: E731
SAB = lambda ad: {"constant": ad}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
MIKRO = "µm"
MU = "μm"
ENERJI = {"MJ": "1", "kWh": "3.6", "GJ": "1000"}
ORNEK1 = [["M1", "1500", "kWh"], ["M2", "2.5", "GJ"], ["M3", "100", "MJ"]]
ORNEK1_S = ["meter", "energy", "unit"]
ORNEK2 = [["10"], ["-1"], ["0.0018"], ["-0.0018"], ["-0.0017"]]
MJ_KWH = {"MJ": "1", "kWh": "3.6"}
KUTLE = [["A", "1"], ["B", "10"], ["C", "2.2"], ["D", "0"]]
UZUNLUK = {"m": "1", "km": "1000", "cm": "0.01"}
UZ_SATIR = [["1500", "m"], ["499", "m"], ["-1500", "m"], ["-499", "m"], ["250000", "cm"], ["3", "km"]]
SEKIZ = [["1"], ["0.00001"], ["0.000005"], ["0.00000499"], ["-0.000005"], ["-0.00000499"]]
KUCUK = [["1", "base"], ["0.00000001", "base"], ["3", "u"], ["-2.5", "base"]]
AYNI = [["1.005"], ["-1.005"], ["7"], ["-0.001"], ["2.344"]]
METRE = [["1", "Mm"], ["1", "mm"], ["2500", "mm"]]
AYAK = [["1", "ft"], ["2", "ft"], ["1", "in"], ["-2", "ft"], ["-1", "in"], ["3", "ft"]]
VU = ["v", "u"]

VEKTORLER = [
    {"id": "column-source", "case": "typical", "covers": ["column-source"], "oracle": "column-source",
     "input": U(ORNEK1_S, ORNEK1, SUT("unit"), "GJ", ENERJI, 4, "energy", "energy_GJ"),
     "expected": S(ORNEK1_S + ["energy_GJ"], EK(ORNEK1, ["5.4000", "2.5000", "0.1000"]))},
    {"id": "constant-source", "case": "typical", "covers": ["constant-source"], "oracle": "constant-source",
     "input": U(["item", "mass"], KUTLE, SAB("lb"), "kg", {"kg": "1", "g": "0.001", "lb": "0.45359237", "t": "1000"},
                3, "mass", "mass_kg"),
     "expected": S(["item", "mass", "mass_kg"], EK(KUTLE, ["0.454", "4.536", "0.998", "0.000"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "negative-values", "negative-zero"],
     "oracle": "decimals-zero", "input": U(VU, UZ_SATIR, SUT(), "km", UZUNLUK, 0),
     "expected": S(VU + ["out"], EK(UZ_SATIR, ["2", "0", "-2", "0", "3", "3"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "half-up-tie"],
     "oracle": "decimals-eight", "input": U(["v"], SEKIZ, SAB("m"), "km", {"m": "1", "km": "1000"}, 8),
     "expected": S(["v", "out"], EK(SEKIZ, ["0.00100000", "0.00000001", "0.00000001", "0.00000000",
                                            "-0.00000001", "0.00000000"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("MJ"), "kWh", MJ_KWH, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("MJ"), "kWh", MJ_KWH, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("MJ"), "kWh", MJ_KWH, "2")},
    {"id": "factor-positive", "case": "boundary", "covers": ["factor-positive", "negative-values"],
     "oracle": "factor-positive", "input": U(VU, KUCUK, SUT(), "u", {"base": "1", "u": "0.00000001"}, 0),
     "expected": S(VU + ["out"], EK(KUCUK, ["100000000", "1", "3", "-250000000"]))},
    {"id": "factor-zero", "case": "invalid", "covers": ["factor-positive"], "oracle": "sozlesme",
     "input": U(ORNEK1_S, ORNEK1, SUT("unit"), "GJ", {"MJ": "0", "kWh": "3.6", "GJ": "1000"}, 4, "energy",
                "energy_GJ")},
    {"id": "factor-negative-zero-unused", "case": "invalid", "covers": ["factor-positive"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("MJ"), "kWh", {"MJ": "1", "kWh": "3.6", "Wh": "-0"}, 3)},
    {"id": "factor-fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("MJ"), "kWh", {"MJ": "1", "kWh": "3.6", "x": "0.000000001"}, 3)},
    {"id": "value-fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": U(["v"], [["1"], ["1.000000001"]], SAB("MJ"), "kWh", MJ_KWH, 3)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": U(["v"], [[N], ["-" + N], [N + ".4"], ["-" + N + ".4"]], SAB("a"), "b", {"a": "1", "b": "1"}, 0),
     "expected": S(["v", "out"], [[N, N], ["-" + N, "-" + N], [N + ".4", N], ["-" + N + ".4", "-" + N]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": U(["v"], [[N]], SAB("a"), "b", {"a": "10", "b": "1"}, 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": U(["v"], [[N + ".5"]], SAB("a"), "b", {"a": "1", "b": "1"}, 0)},
    {"id": "integer-digits-over-negative", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": U(["v"], [["-" + N + ".5"]], SAB("a"), "b", {"a": "1", "b": "1"}, 0)},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": U(["v"], [], SAB("MJ"), "kWh", MJ_KWH, 3, cikis="v_kWh"), "expected": S(["v", "v_kWh"], [])},
    {"id": "no-rows-column", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": U(VU, [], SUT(), "kWh", MJ_KWH, 3), "expected": S(VU + ["out"], [])},
    {"id": "no-rows-unknown-target", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": U(["v"], [], SAB("MJ"), "GJ", MJ_KWH, 3)},
    {"id": "no-rows-unknown-constant", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": U(["v"], [], SAB("GJ"), "kWh", MJ_KWH, 3)},
    {"id": "no-rows-unknown-source-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": U(["v"], [], SUT(), "kWh", MJ_KWH, 3)},
    # uçlar
    {"id": "contract-example-2", "case": "edge",
     "covers": ["half-up-tie", "negative-values", "negative-zero", "non-terminating"], "oracle": "half-up-tie",
     "input": U(["v"], ORNEK2, SAB("MJ"), "kWh", MJ_KWH, 3, cikis="v_kWh"),
     "expected": S(["v", "v_kWh"], EK(ORNEK2, ["2.778", "-0.278", "0.001", "-0.001", "0.000"]))},
    {"id": "same-unit", "case": "edge", "covers": ["half-up-tie", "negative-zero", "same-unit"], "oracle": "same-unit",
     "input": U(["v"], AYNI, SAB("kWh"), "kWh", MJ_KWH, 2),
     "expected": S(["v", "out"], EK(AYNI, ["1.01", "-1.01", "7.00", "0.00", "2.34"]))},
    {"id": "exact-unit-names", "case": "edge", "covers": ["exact-unit-names"], "oracle": "exact-unit-names",
     "input": U(VU, METRE, SUT(), "m", {"m": "1", "mm": "0.001", "Mm": "1000000"}, 3),
     "expected": S(VU + ["out"], EK(METRE, ["1000000.000", "0.001", "2.500"]))},
    {"id": "micro-sign-unit", "case": "edge", "covers": ["exact-unit-names"], "oracle": "exact-unit-names",
     "input": U(VU, [["5", MIKRO], ["1", "m"]], SUT(), "m", {"m": "1", MIKRO: "0.000001"}, 6),
     "expected": S(VU + ["out"], [["5", MIKRO, "0.000005"], ["1", "m", "1.000000"]])},
    {"id": "greek-mu-unit", "case": "invalid", "covers": ["exact-unit-names"], "oracle": "sozlesme",
     "input": U(VU, [["5", MU]], SUT(), "m", {"m": "1", MIKRO: "0.000001"}, 6)},
    {"id": "unit-cell-case", "case": "invalid", "covers": ["exact-unit-names"], "oracle": "sozlesme",
     "input": U(ORNEK1_S, [["M1", "1500", "kwh"], ["M2", "2.5", "GJ"], ["M3", "100", "MJ"]], SUT("unit"), "GJ",
                ENERJI, 4, "energy", "energy_GJ")},
    {"id": "target-case", "case": "invalid", "covers": ["exact-unit-names"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("MJ"), "KWH", MJ_KWH, 3)},
    {"id": "constant-trailing-space", "case": "invalid", "covers": ["exact-unit-names"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("kWh "), "MJ", MJ_KWH, 3)},
    {"id": "unit-cell-empty", "case": "invalid", "covers": ["exact-unit-names"], "oracle": "sozlesme",
     "input": U(VU, [["1", "MJ"], ["2", ""]], SUT(), "kWh", MJ_KWH, 3)},
    {"id": "unit-cell-whitespace", "case": "invalid", "covers": ["exact-unit-names"], "oracle": "sozlesme",
     "input": U(VU, [["1", "  "]], SUT(), "kWh", MJ_KWH, 3)},
    {"id": "units-key-whitespace", "case": "invalid", "covers": ["exact-unit-names"], "oracle": "sozlesme",
     "input": U(["v"], [["1"]], SAB("MJ"), "kWh", {"MJ": "1", "kWh": "3.6", " ": "2"}, 3)},
    {"id": "non-terminating", "case": "edge", "covers": ["negative-values", "non-terminating"],
     "oracle": "non-terminating",
     "input": U(VU, AYAK, SUT(), "yd", {"ft": "0.3048", "yd": "0.9144", "in": "0.0254"}, 4),
     "expected": S(VU + ["out"], EK(AYAK, ["0.3333", "0.6667", "0.0278", "-0.6667", "-0.0278", "1.0000"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "negative-zero"],
     "oracle": "equal-decimal-forms",
     "input": U(["v"], [["007.50"], ["-0.0"], ["1.00000000"]], SAB("kWh"), "MJ", {"kWh": "03.60", "MJ": "1.0"}, 2),
     "expected": S(["v", "out"], [["007.50", "27.00"], ["-0.0", "0.00"], ["1.00000000", "3.60"]])},
    # önkoşullar ve şema
    {"id": "units-empty", "case": "invalid", "oracle": "sozlesme",
     "input": U(["v"], [], SAB("MJ"), "MJ", {}, 3)},
    {"id": "value-empty", "case": "invalid", "oracle": "sozlesme",
     "input": U(["v"], [["1"], [""]], SAB("MJ"), "kWh", MJ_KWH, 3)},
    {"id": "value-equals-source-column", "case": "invalid", "oracle": "sozlesme",
     "input": U(VU, [["1", "x"]], SUT("v"), "kWh", {"1": "1", "kWh": "3.6"}, 3)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": U(VU, [["1", "MJ"]], SUT(), "kWh", MJ_KWH, 3, cikis="u")},
    {"id": "source-unit-both", "case": "invalid", "oracle": "sozlesme",
     "input": U(VU, [["1", "MJ"]], {"column": "u", "constant": "MJ"}, "kWh", MJ_KWH, 3)},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
]
