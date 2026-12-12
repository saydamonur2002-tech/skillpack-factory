from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "coating-consumption"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute theoretical spreading rate (m2/L) and paint or varnish quantity in litres per surface row from "
            "area, coats, dry or wet film thickness, volume solids and transfer efficiency, exactly, as two new "
            "columns. Use it for coating material estimates.")
GOVDE = (
    "Her satırda yüzey alanı, kat sayısı, film kalınlığı (kuru ya da yaş), hacimce katı madde oranı ve uygulama "
    "veriminden teorik yayılımı (m²/L) ve boya/vernik miktarını litre olarak hesaplar; `spread_rate_m2_per_l` ve "
    "`coating_l` sütunlarını bu sırayla tablonun sonuna ekler. Girdi sütunları, hücreleri ve satır sırası "
    "değişmez; satırlar bağımsızdır (birleştirme ya da toplama yok).\n\n"
    "Girdi: `table`, `area_column`, `coats`, `film_thickness`, `film_basis` (`\"dry\"` ya da `\"wet\"`, birebir), "
    "`solids_percent`, isteğe bağlı `efficiency` (yoksa `100`) ve `decimals` (JSON tam sayısı 0–8); `coats`, "
    "`film_thickness`, `solids_percent`, `efficiency` her biri `{\"column\": ad}` ya da `{\"constant\": ondalık "
    "metin}` (tam olarak bir alan); başka alan yoktur. Sütun olarak verilen bütün adlar birbirinden farklıdır.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). Alan (m²) > 0; "
    "kat sayısı tam sayı değerli ve ≥ 1 (`2.0` = 2); film kalınlığı (µm, her kat) > 0; katı % ve verim % için "
    "0 < değer ≤ 100. Sabitler JSON metnidir ve satır olmasa da denetlenir; `film_basis` ve `decimals` da.\n"
    "- DFT = kalınlık (`dry`) ya da kalınlık × katı / 100 (`wet`). R = 10 × katı / DFT (m²/L). V = alan × kat × "
    "DFT / (10 × katı) × 100 / verim (L), yuvarlanmamış kesin R'den.\n"
    "- Ara adımlar kesin kesirdir; iki sonuç bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz). "
    "Yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `spread_rate_m2_per_l` ve "
    "`coating_l` tabloda yoktur. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar; adı geçmeyen sütunlar denetlenmez. Satırsız tablo: yalnız iki sütun adı eklenir. Yüzey alanı hesabı, "
    "pürüzlülük, inceltici, ambalaj yuvarlaması, birim dönüşümü ve toplamlar kapsam dışıdır.")
D = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "area_column", "coats", "film_thickness", "film_basis", "solids_percent", "decimals"],
    "description": "Yüzey tablosu; alan sütunu; kat, film kalınlığı (µm), hacimce katı % ve isteğe bağlı verim % "
                   "(sütun ya da sabit); film kalınlığı tabanı; kesir basamağı.",
    "properties": {
        "table": TABLO, "area_column": SUTUN_ADI, "coats": D, "film_thickness": D,
        "film_basis": {"enum": ["dry", "wet"]}, "solids_percent": D, "efficiency": D,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-constants", "dry-film", "wet-film"]
SINIRLAR = ["coats-integer", "decimals-range", "efficiency-range", "fraction-digits-max", "integer-digits-max",
            "no-rows", "positive-values", "solids-range"]
UCLAR = ["decimal-forms", "exact-names", "film-basis-exact", "half-up-tie", "independent-rows", "spread-from-exact",
         "wet-spread", "zero-after-rounding"]
KAPSAM = {
    "dry-film": "Sözleşme Örnek 1: kuru film, kalınlık ve katı sabit, kat sütundan, `efficiency` yok (100).",
    "wet-film": "Sözleşme Örnek 2: yaş film, bütün değerler ve verim sütundan, `decimals` 3.",
    "all-constants": "Kat, kalınlık, katı ve verim sabit; yalnız alan sütundan.",
    "coats-integer": "Kat `1`, `2.0`, `02` geçerli; `0` ve `1.5` INVALID_INPUT.",
    "solids-range": "Katı `100.00000000` ve `0.00000001` geçerli; `100.00000001` ve yaş filmde `0` INVALID_INPUT.",
    "efficiency-range": "Verim `100` ve `0.00000001` geçerli; sabit `0` ve hücrede `100.00000001` INVALID_INPUT.",
    "positive-values": "Alan ve kalınlıkta `0.00000001` geçerli; alan `-0` ve kalınlık sabiti `0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı litre geçerli; verimle ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değerler kesin hesaplanır; 9 kesir basamaklı alan INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; sabitler, `film_basis` ve sütunların varlığı yine "
               "denetlenir.",
    "film-basis-exact": "`film_basis` birebir `dry` ya da `wet`; `Dry` ve ` dry` INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: `1.2375` → `1.238`, `1.125` → `1.13`.",
    "wet-spread": "Yaş filmde R = 1000 / yaş film, katı oranından bağımsız (30, 55.5, 100 hepsi `8.00`).",
    "spread-from-exact": "Litre kesin R'den: R 16.666… `16.7` yazılır, litre `60.0` (yazılan R'den `59.9` çıkardı).",
    "zero-after-rounding": "Sıfıra yuvarlanan pozitif R ve litre `0.00` yazılır; litrede taşmalı yuvarlama yok.",
    "decimal-forms": "`02.50`, `2.0`, `040.0`, `050.00`, `100.0` yazımları sayısal değeriyle; hücreler aynen kalır.",
    "independent-rows": "Birebir aynı satırlar ayrı hesaplanır; adı geçmeyen sütunda boş ve metin hücre taşınır.",
    "exact-names": "Ad eşleşmesi birebir: `Alan` ile `alan` ayrı; `\" \"` adlı sütun geçerli.",
}
ORNEK_GECERLI = "dry-film"
ORNEK_GECERSIZ = "basis-wrong-case"
OGRETI = ("Teorik yayılım, birim hacim kaplamanın verilen kuru film kalınlığında kaplayabildiği alandır: 1 m²'de 1 µm "
          "kuru film 1 cm³ katı madde hacmidir, bu yüzden R = 10 × katı% / DFT (m²/L). Yaş film verildiğinde kuru "
          "film yaş film × katı% / 100'dür ve R 1000 / yaş film olur. Litre ihtiyacı alan × kat / R'dir ve uygulama "
          "verimine bölünür. Hesap kesin kesirle yapılır, litre yuvarlanmamış R'den bulunur; iki sonuç sonda bir kez "
          "yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Teorik kaplama tanımı: US Army Corps of Engineers EM 1110-2-3400, Painting: New Construction and "
          "Maintenance (kamu malı), 1604 × katı% / kuru film (mil) ft²/gal; metrik eşdeğer birim tanımından "
          "(1 m² × 1 µm = 1 cm³). Uygulama verimi tanımı 40 CFR 60.391 (kamu malı). Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: DFT = kalınlık (`dry`) ya da kalınlık × katı / 100 (`wet`); R = 10 × katı / DFT;
V = alan × kat × DFT / (10 × katı) × 100 / verim (kesin; yazılan R kullanılmaz). İki sonuç `decimals` basamağına
yarımda sıfırdan uzağa bir kez yuvarlanır. Sonuç `{"table": {...}}`: girdi sütunları aynen, sonda
`spread_rate_m2_per_l`, `coating_l`. Aritmetik ayrıca bağımsız bir `fractions.Fraction` hesabıyla denetlendi.

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- `decimals` `2.0`: sözleşmede geçersiz, ama RFC 8785 gösteriminde `2` olarak yazıldığından vektörde ifade
  edilemiyor. Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.
- Kat, alan, kalınlık için üst sınır yok; ara değerlerin büyüklüğü için sınır yok (yalnız yuvarlanmış sonucun
  32 tam basamağı tanımlı).
- `-0.0`, `-00` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor (genel "`-0` sıfırdır" kuralı dışında).
- Kat sütununda `-1` gibi eksi tam sayılar yalnız "≥ 1" ile dışlanıyor; ayrıca sınanmadı.

## dry-film
Sözleşme Örnek 1. DFT 40, R = 500 / 40 = 12.5 → 12.50. Kapak: 2.5 × 2 × 40 / 500 = 0.4 → 0.40.
Yan: 1.2 × 1 × 40 / 500 = 0.096 → 0.10.

## wet-film
Sözleşme Örnek 2. R1: DFT 48, R 8.333… → 8.333, V 2.4 × 100 / 65 = 3.6923… → 3.692.
R2: DFT 35, R 10 → 10.000, V 0.99 × 100 / 80 = 1.2375 → tam yarı → 1.238.

## all-constants
Kat 2, kuru 75, katı 60, verim 80, `decimals` 3. R = 600 / 75 = 8 → 8.000. V = alan × 2 × 75 / 600 × 100 / 80 =
alan × 0.3125. Kiriş 12.5 → 3.90625 → 3.906 (kalan 0.25 basamak < yarı). Kolon 8 → 2.5 → 2.500.

## wet-spread
Yaş 125, katı sütundan, verim yok, `decimals` 2. R = 10 × s / (125 × s / 100) = 1000 / 125 = 8 → 8.00 her satır
(s 30, 55.5, 100; 55.5'te DFT 69.375, 555 / 69.375 = 8). V = alan × kat × 0.125: Y1 4 × 1 → 0.50;
Y2 10 × 2 → 2.50; Y3 3 × 3 = 1.125 → tam yarı → 1.13.

## spread-from-exact
Alan 1000, kat 1, kuru 30, katı 50, `decimals` 1. R = 500 / 30 = 16.666… → 16.7. V = 1000 × 30 / 500 = 60 → 60.0.
Yazılan R'den hesaplansaydı 1000 / 16.7 = 59.88… → 59.9 olurdu; beklenen 60.0.

## zero-after-rounding
Kuru, hepsi sütundan, `decimals` 2. Z1: alan 0.00000001, kat 1, DFT 1, katı 100 → R 1000 → 1000.00;
V = 10^-8 / 1000 = 10^-11 → 0.00. Z2: alan 0.00000001, kat 1, DFT 99999999, katı 0.00000001 →
R = 10^-7 / 99999999 ≈ 10^-15 → 0.00; V = 10^-8 × 99999999 / 10^-7 = 9999999.9 → 9999999.90.

## decimal-forms
`02.50`, `2.0`, `040.0`, `050.00`, verim `100.0` → 2.5, 2, 40, 50, 100: Örnek 1 Kapak gibi R 12.50, V 0.40.
Hücreler yazıldığı gibi kalır.

## independent-rows
Kat 1, kuru 100, katı 40, `decimals` 2: R = 400 / 100 = 4 → 4.00. V = alan / 4: P 4 → 1.00, aynı satır tekrar
1.00, Q 1 → 0.25. `not` sütunundaki `""` ve `abc` denetlenmez, aynen taşınır.

## exact-names
Sütunlar `Alan`, `alan`, `" "`; alan `alan`, kat `" "`; `Alan` sütunundaki `x` denetlenmez. Kuru 50, katı 50:
R = 500 / 50 = 10 → 10.00; V = 3 × 2 × 50 / 500 = 0.6 → 0.60.

## coats-integer
Kuru 25, katı 50, alan 10: R = 500 / 25 = 20 → 20.00. Kat 1 → 0.50; `2.0` → 1.00; `02` → 1.00.
Kat hücresi `0` ve sabit `1.5` → INVALID_INPUT.

## solids-range
Yaş 20, katı `100.00000000` (= 100, dahil): DFT 20, R 50 → 50.00; V = 5 × 3 × 20 / 1000 = 0.3 → 0.30.
Katı 0.00000001 zero-after-rounding Z2'de geçerli. `100.00000001` → INVALID_INPUT; yaş filmde katı `0` →
INVALID_INPUT (yaş filmde de doğrulanır).

## efficiency-range
Kat 1, kuru 10, katı 100, alan 1: R = 1000 / 10 = 100 → 100.00; kayıpsız V = 0.01. Verim 100 → 0.01;
verim 0.00000001 → 0.01 × 100 / 10^-8 = 10^8 → 100000000.00. Sabit `0` ve hücrede `100.00000001` →
INVALID_INPUT.

## positive-values
Yaş 0.00000001 sabit, `decimals` 8. T1 alan 1, katı 50: DFT 5 × 10^-9, R = 500 / (5 × 10^-9) = 10^11 →
100000000000.00000000; V = 5 × 10^-9 / 500 = 10^-11 → 0.00000000. T2 alan 99999999, katı 100: R 10^11;
V = 99999999 × 10^-8 / 1000 = 0.00099999999 → 0.00100000. Alan 0.00000001 zero-after-rounding'de geçerli.
Alan `-0` ve sabit kalınlık `0` → INVALID_INPUT.

## decimals-range
`decimals` 0, Örnek 1: R 12.5 → tam yarı → 13; V 0.4 → 0, 0.096 → 0.
`decimals` 8: kuru 30, katı 70: R = 70 / 3 = 23.333… → 23.33333333; alan 1: V = 3 / 70 = 0.04285714|28… →
0.04285714; alan 7: V = 0.3 → 0.30000000. 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. Kat 1, kuru 10, katı 1, `decimals` 0: R = 10 / 10 = 1 → 1; V = alan. N → N; N.4 → N.
Geçersiz: alan N, verim 99 → V = N × 100 / 99 = 101010101010101010101010101010100 (33 basamak).
Alan N.5 → V N.5 → tam yarı → 10^32 (33 basamak).

## fraction-digits-max
8 kesir basamaklı değerler (0.00000001, 99999999 vb.) yukarıdaki vektörlerde kesin. Alan `2.500000001`
(9 kesir) → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: columns [yuzey, alan, kat] + iki sütun, rows []. Satırsızken katı sabiti `0`, tabloda olmayan
kat sütunu ve `film_basis` ` dry` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = ["spread_rate_m2_per_l", "coating_l"]


def CC(tablo, alan, kat, kalinlik, taban, kati, ondalik, verim=None):
    g = {"table": tablo, "area_column": alan, "coats": kat, "film_thickness": kalinlik, "film_basis": taban,
         "solids_percent": kati, "decimals": ondalik}
    if verim is not None:
        g["efficiency"] = verim
    return g


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": T(sutunlar + YENI, EK(satirlar, sonuclar))}


S1 = ["yuzey", "alan", "kat"]
R1 = [["Kapak", "2.5", "2"], ["Yan", "1.2", "1"]]


def ORN1(satirlar=R1, sutunlar=S1, **degis):
    g = CC(T(sutunlar, satirlar), "alan", SUT("kat"), SAB("40"), "dry", SAB("50"), 2)
    g.update(degis)
    return g


S2 = ["no", "A", "n", "wft", "vs", "eta"]
R2 = [["R1", "10", "2", "120", "40", "65"], ["R2", "3.3", "3", "100", "35", "80"]]
N = "9" * 32
VEKTORLER = [
    {"id": "dry-film", "case": "typical", "covers": ["dry-film", "film-basis-exact"], "oracle": "dry-film",
     "input": ORN1(), "expected": SONUC(S1, R1, [("12.50", "0.40"), ("12.50", "0.10")])},
    {"id": "wet-film", "case": "typical", "covers": ["film-basis-exact", "half-up-tie", "wet-film"],
     "oracle": "wet-film",
     "input": CC(T(S2, R2), "A", SUT("n"), SUT("wft"), "wet", SUT("vs"), 3, SUT("eta")),
     "expected": SONUC(S2, R2, [("8.333", "3.692"), ("10.000", "1.238")])},
    {"id": "all-constants", "case": "typical", "covers": ["all-constants"], "oracle": "all-constants",
     "input": CC(T(["kalem", "m2"], [["Kiriş", "12.5"], ["Kolon", "8"]]), "m2", SAB("2"), SAB("75"), "dry",
                 SAB("60"), 3, SAB("80")),
     "expected": SONUC(["kalem", "m2"], [["Kiriş", "12.5"], ["Kolon", "8"]], [("8.000", "3.906"), ("8.000", "2.500")])},
    # sınırlar
    {"id": "coats-integer", "case": "boundary", "covers": ["coats-integer", "decimal-forms"],
     "oracle": "coats-integer",
     "input": CC(T(["alan", "kat"], [["10", "1"], ["10", "2.0"], ["10", "02"]]), "alan", SUT("kat"), SAB("25"), "dry",
                 SAB("50"), 2),
     "expected": SONUC(["alan", "kat"], [["10", "1"], ["10", "2.0"], ["10", "02"]],
                       [("20.00", "0.50"), ("20.00", "1.00"), ("20.00", "1.00")])},
    {"id": "coats-zero", "case": "invalid", "covers": ["coats-integer"], "oracle": "sozlesme",
     "input": ORN1([["Kapak", "2.5", "2"], ["Yan", "1.2", "0"]])},
    {"id": "coats-fraction", "case": "invalid", "covers": ["coats-integer"], "oracle": "sozlesme",
     "input": ORN1(coats=SAB("1.5"))},
    {"id": "solids-max", "case": "boundary", "covers": ["solids-range"], "oracle": "solids-range",
     "input": CC(T(["alan"], [["5"]]), "alan", SAB("3"), SAB("20"), "wet", SAB("100.00000000"), 2),
     "expected": SONUC(["alan"], [["5"]], [("50.00", "0.30")])},
    {"id": "solids-over", "case": "invalid", "covers": ["solids-range"], "oracle": "sozlesme",
     "input": ORN1(solids_percent=SAB("100.00000001"))},
    {"id": "solids-zero-wet", "case": "invalid", "covers": ["solids-range"], "oracle": "sozlesme",
     "input": ORN1(film_basis="wet", solids_percent=SAB("0"))},
    {"id": "efficiency-range", "case": "boundary", "covers": ["efficiency-range"], "oracle": "efficiency-range",
     "input": CC(T(["alan", "eta"], [["1", "100"], ["1", "0.00000001"]]), "alan", SAB("1"), SAB("10"), "dry",
                 SAB("100"), 2, SUT("eta")),
     "expected": SONUC(["alan", "eta"], [["1", "100"], ["1", "0.00000001"]],
                       [("100.00", "0.01"), ("100.00", "100000000.00")])},
    {"id": "efficiency-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": ORN1(efficiency=SAB("0"))},
    {"id": "efficiency-over", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": ORN1([["Kapak", "2.5", "2", "100"], ["Yan", "1.2", "1", "100.00000001"]], S1 + ["eta"],
                   efficiency=SUT("eta"))},
    {"id": "thin-film", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-values",
     "input": CC(T(["alan", "vs"], [["1", "50"], ["99999999", "100"]]), "alan", SAB("1"), SAB("0.00000001"), "wet",
                 SUT("vs"), 8),
     "expected": SONUC(["alan", "vs"], [["1", "50"], ["99999999", "100"]],
                       [("100000000000.00000000", "0.00000000"), ("100000000000.00000000", "0.00100000")])},
    {"id": "area-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": ORN1([["Kapak", "-0", "2"], ["Yan", "1.2", "1"]])},
    {"id": "thickness-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": ORN1(film_thickness=SAB("0"))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": ORN1(decimals=0), "expected": SONUC(S1, R1, [("13", "0"), ("13", "0")])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": CC(T(["alan"], [["1"], ["7"]]), "alan", SAB("1"), SAB("30"), "dry", SAB("70"), 8),
     "expected": SONUC(["alan"], [["1"], ["7"]], [("23.33333333", "0.04285714"), ("23.33333333", "0.30000000")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(decimals=-1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": CC(T(["alan"], [[N], [N + ".4"]]), "alan", SAB("1"), SAB("10"), "dry", SAB("1"), 0),
     "expected": SONUC(["alan"], [[N], [N + ".4"]], [("1", N), ("1", N)])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CC(T(["alan"], [[N]]), "alan", SAB("1"), SAB("10"), "dry", SAB("1"), 0, SAB("99"))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": CC(T(["alan"], [[N + ".5"]]), "alan", SAB("1"), SAB("10"), "dry", SAB("1"), 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": ORN1([["Kapak", "2.500000001", "2"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": ORN1([], decimals=0), "expected": SONUC(S1, [], [])},
    {"id": "no-rows-zero-solids", "case": "invalid", "covers": ["no-rows", "solids-range"], "oracle": "sozlesme",
     "input": ORN1([], solids_percent=SAB("0"))},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": ORN1([], coats=SUT("kat2"))},
    {"id": "no-rows-basis-space", "case": "invalid", "covers": ["film-basis-exact", "no-rows"], "oracle": "sozlesme",
     "input": ORN1([], film_basis=" dry")},
    # uçlar
    {"id": "wet-spread", "case": "edge", "covers": ["half-up-tie", "wet-spread"], "oracle": "wet-spread",
     "input": CC(T(["yuzey", "alan", "kat", "vs"], [["Y1", "4", "1", "30"], ["Y2", "10", "2", "55.5"],
                                                     ["Y3", "3", "3", "100"]]),
                 "alan", SUT("kat"), SAB("125"), "wet", SUT("vs"), 2),
     "expected": SONUC(["yuzey", "alan", "kat", "vs"],
                       [["Y1", "4", "1", "30"], ["Y2", "10", "2", "55.5"], ["Y3", "3", "3", "100"]],
                       [("8.00", "0.50"), ("8.00", "2.50"), ("8.00", "1.13")])},
    {"id": "spread-from-exact", "case": "edge", "covers": ["spread-from-exact"], "oracle": "spread-from-exact",
     "input": CC(T(["alan"], [["1000"]]), "alan", SAB("1"), SAB("30"), "dry", SAB("50"), 1),
     "expected": SONUC(["alan"], [["1000"]], [("16.7", "60.0")])},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["positive-values", "solids-range", "zero-after-rounding"],
     "oracle": "zero-after-rounding",
     "input": CC(T(["alan", "kat", "dft", "vs"], [["0.00000001", "1", "1", "100"],
                                                  ["0.00000001", "1", "99999999", "0.00000001"]]),
                 "alan", SUT("kat"), SUT("dft"), "dry", SUT("vs"), 2),
     "expected": SONUC(["alan", "kat", "dft", "vs"], [["0.00000001", "1", "1", "100"],
                                                      ["0.00000001", "1", "99999999", "0.00000001"]],
                       [("1000.00", "0.00"), ("0.00", "9999999.90")])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": CC(T(["alan", "kat", "dft", "vs", "eta"], [["02.50", "2.0", "040.0", "050.00", "100.0"]]),
                 "alan", SUT("kat"), SUT("dft"), "dry", SUT("vs"), 2, SUT("eta")),
     "expected": SONUC(["alan", "kat", "dft", "vs", "eta"], [["02.50", "2.0", "040.0", "050.00", "100.0"]],
                       [("12.50", "0.40")])},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": CC(T(["ad", "alan", "not"], [["P", "4", ""], ["P", "4", ""], ["Q", "1", "abc"]]), "alan", SAB("1"),
                 SAB("100"), "dry", SAB("40"), 2),
     "expected": SONUC(["ad", "alan", "not"], [["P", "4", ""], ["P", "4", ""], ["Q", "1", "abc"]],
                       [("4.00", "1.00"), ("4.00", "1.00"), ("4.00", "0.25")])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": CC(T(["Alan", "alan", " "], [["x", "3", "2"]]), "alan", SUT(" "), SAB("50"), "dry", SAB("50"), 2),
     "expected": SONUC(["Alan", "alan", " "], [["x", "3", "2"]], [("10.00", "0.60")])},
    # önkoşullar ve şema
    {"id": "basis-wrong-case", "case": "invalid", "covers": ["film-basis-exact"], "oracle": "sozlesme",
     "input": ORN1(film_basis="Dry")},
    {"id": "constant-number", "case": "invalid", "oracle": "sozlesme", "input": ORN1(solids_percent={"constant": 50})},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme", "input": ORN1(coats=SUT("alan"))},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1([["Kapak", "2.5", "2", "x"]], S1 + ["coating_l"])},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1([["Kapak", "2.5", " 2"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in ORN1().items() if k != "film_basis"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**ORN1(), "loss_percent": "5"}},
]
