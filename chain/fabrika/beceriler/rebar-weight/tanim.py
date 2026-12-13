from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "rebar-weight"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute reinforcing bar weight in kg per row from diameter (mm), bar length (m), bar count and a "
            "given steel density (kg/m3), exactly with a fixed pi, and append it as a new column of the shared table.")
GOVDE = (
    "Her satırda (bir donatı pozu) çubuk çapı, tek çubuk boyu, adet ve çelik yoğunluğundan donatı ağırlığını "
    "hesaplar ve `weight_kg` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: "
    "dairesel kesitli çubuğun kütlesi = π·d²/4 × boy × adet × yoğunluk (silindir hacmi × yoğunluk).\n\n"
    "Girdi: `table`, `diameter`, `length`, `count`, `density` ve `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, "
    "başka alan yok. Her kaynak `{\"column\": ad}` (satırın o sütunundaki hücre) ya da `{\"constant\": ondalık "
    "metin}` (her satırda aynı değer) nesnesidir; tam olarak bu iki anahtardan biri bulunur. Aynı sütun birden çok "
    "alana verilebilir. Sütun adları birebir eşleşir (harf duyarlı, kırpma yok).\n\n"
    "- Birimler: d mm, L m (tek çubuk açınım boyu), n adet, ρ kg/m³; çıktı kg. Yoğunluk gömülü değildir, "
    "varsayılan yoktur.\n"
    "- Aralıklar: d > 0, L > 0, ρ > 0; n tam sayı değerli ve ≥ 1 (`10.0` = 10). Sabitler satır olmasa da "
    "denetlenir.\n"
    "- Hesap kesin kesirle: `weight_kg` = π × d² × L × n × ρ / 4000000, π = "
    "`3.14159265358979323846264338327950288419716939937510` (50 kesir basamağı); ara değer yuvarlanmaz. Sonuç "
    "`decimals` basamağa `half_up` (tam yarıda sıfırdan uzağa) ile bir kez yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok). Çok küçük sonuç `0.000` biçiminde yazılır.\n"
    "- Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir. `weight_kg` tabloda zaten varsa "
    "girdi geçersizdir. Satırlar bağımsızdır; yinelenen satır ayrı hesaplanır.\n"
    "- Kaynak sütunlarının hücreleri ve sabitler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta "
    "ayraç; `-0` sıfırdır); boş, boşluklu, virgüllü, `+` işaretli, `Ø12`, JSON sayısı geçersizdir. Diğer sütunlar "
    "denetlenmez, olduğu gibi kopyalanır.\n"
    "- Kapsam dışı: bindirme, kanca, büküm payı, fire, nominal çap listesi, kesim planı.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; başlıklar boş olmayan, benzersiz metinlerdir; `column` kaynak "
    "sütunları tabloda bulunur. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız `weight_kg` adı eklenir; sütunlar, sabitler ve `decimals` yine denetlenir.")
KAYNAK_SEMASI = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "diameter", "length", "count", "density", "decimals"],
    "description": "Donatı tablosu; çap (mm), boy (m), adet ve yoğunluk (kg/m3) için sütun ya da sabit kaynak; "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "diameter": KAYNAK_SEMASI, "length": KAYNAK_SEMASI, "count": KAYNAK_SEMASI,
        "density": KAYNAK_SEMASI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-constants", "column-density", "constant-density"]
SINIRLAR = ["count-integer", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "positive-dimensions", "tiny-result"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-name-match", "no-intermediate-rounding", "shared-column",
         "unchecked-columns"]
KAPSAM = {
    "constant-density": "Çap, boy, adet sütundan; yoğunluk sabit `7850` (sözleşme Örnek 1).",
    "column-density": "Yoğunluk da sütundan (`7850`, `7800`), adet `3.0` (sözleşme Örnek 2).",
    "all-constants": "Dört kaynak da sabit: her satır aynı ağırlığı alır; tablodaki `d` ve `rho` sütunları kaynak "
                     "olmadığından denetlenmez.",
    "count-integer": "Adet `1`, `10.0`, `1.00000000`, `007` geçerli; `0`, `2.5`, `1.00000001` (satırsız tabloda "
                     "sabit `2.5` dahil) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve `true` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve sabit kesin hesaplanır; 9 kesir basamaklı sabit "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli (10^32'nin 0.54 altı dahil); 10^32'nin 0.46 altı "
                          "yuvarlamayla 33 basamak ve 1.02·10^32 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `weight_kg` eklenir; bilinmeyen kaynak sütunu ve aralık dışı sabit "
               "INVALID_INPUT.",
    "positive-dimensions": "d, L, ρ için en küçük `0.00000001` geçerli; çap `0`, boy `-0`, yoğunluk sabiti `0` "
                           "INVALID_INPUT.",
    "tiny-result": "Sıfıra yuvarlanan pozitif sonuç hata değildir: `0.000`, `0.00000000`.",
    "no-intermediate-rounding": "Birim ağırlık (kg/m) yuvarlanmaz: Ø12 için 0.2826π = 0.88781… kg/m, 1000 m → "
                                "887.814 (0.888 × 1000 = 888.000 değil).",
    "equal-decimal-forms": "`012`, `6.50`, `10.00000000`, sabit `07850.0` sayısal değeriyle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "shared-column": "Aynı sütun hem çap hem boy kaynağı olabilir.",
    "duplicate-rows": "Özdeş satırlar ayrı ayrı hesaplanır; tekilleştirme ya da toplama yok.",
    "exact-name-match": "`D` ile `d` farklı sütun; `\" L\"` kırpılmaz; kaynak `D` ve `\" L\"` sütunlarıdır.",
    "unchecked-columns": "Kaynak olarak verilmeyen sütunlardaki `abc`, boş ya da metin hücreler denetlenmez, "
                         "kopyalanır.",
}
ORNEK_GECERLI = "example-constant-density"
ORNEK_GECERSIZ = "count-fraction"
OGRETI = ("Donatı ağırlığı silindir hacmi × yoğunluktur: π·d²/4 (mm²) × 10⁻⁶ (m²) × boy × adet × ρ. Hesap sabit "
          "50 basamaklı π ile kesin kesir olarak yapılır ve yalnız sonda bir kez yuvarlanır; birim ağırlık gibi "
          "ara değerler yuvarlanmaz. Yoğunluk her zaman girdiyle verilir; adet tam sayı değerli olmalıdır.")
KAYNAK = ("Formül tanım düzeyinde: dairesel kesit alanı π·d²/4, kütle = alan × boy × adet × yoğunluk; nominal çap "
          "ve yoğunluk hiçbir standarttan alınmadı. π sabiti sözleşmedeki 50 kesir basamaklı değerdir. Beklenen "
          "sonuçlar beceri koşusundan önce elle hesaplandı: önce d²·L·n·ρ/4000000 kesin ondalık (K), sonra K·π; "
          "K·π çarpımı ve yuvarlama yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce K = d² × L × n × ρ / 4000000 kesin ondalık olarak, sonra ağırlık = K × π (π =
3.14159265358979323846264338327950288419716939937510), `decimals` basamağına `half_up` ile bir kez yuvarlanır.
K × π yalnız aritmetik denetimi için ayrı bir kesin kesir hesabıyla karşılaştırıldı.

Notlar ve varsayımlar:
- Sonuç `{"table": {...}}` biçimindedir; `weight_kg` en sona eklenir.
- Tam yarı (`half_up` bağı) sınanmadı: π'nin 50 basamaklı sabiti ...751 ile biten tek bir tamsayıya karşılık
  geldiğinden K × π, 32 tam basamak sınırı içinde hiçbir girdi için 0–8 kesir basamağında tam yarı veremez;
  sözleşmedeki tam yarı kuralı bu beceride erişilemez.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`
  `2` olur ve girdi geçerli hâle gelir. `true` şemaya uymaz.
- Yuvarlanmış değer ile K × π arasındaki fark, π sabitinin kesilmesinden gelen hatadan (≤ 10^-18 mertebesi)
  çok büyük seçildi; sonuçlar gerçek π ile de aynıdır.

## example-constant-density
Sözleşme Örnek 1, ρ sabit 7850, decimals 3.
R1: 144 × 6.5 × 10 × 7850 / 4000000 = 18.369; × π = 57.70791545… → 57.708.
R2: 64 × 1.2 × 25 × 7850 / 4000000 = 3.768; × π = 11.83752111… → 11.838.
R3: 400 × 12 × 4 × 7850 / 4000000 = 37.68; × π = 118.37521118… → 118.375.

## example-column-density
Sözleşme Örnek 2, decimals 2. K101: 256 × 3.25 × 3 = 2496; × 7850 / 4000000 = 4.8984; × π = 15.38877745… →
15.39. S12: 100 × 0.8 × 7 = 560; × 7800 / 4000000 = 1.092; × π = 3.43061917… → 3.43. `not` sütunu denetlenmez.

## all-constants
d 10, L 12, n 5, ρ 7850 sabit, decimals 2: 100 × 12 × 5 × 7850 / 4000000 = 47100000 / 4000000 = 11.775;
× π = 36.99225349… → 36.99, iki satırda da. Tablodaki `d` (boş) ve `rho` (`x`) kaynak değil, denetlenmez.

## decimals-range
Örnek 1 satırları. decimals 0: 57.70… → 58; 11.83… → 12; 118.37… → 118.
decimals 8: 57.70791545|379… → 57.70791545; 11.83752111|87… → 11.83752112; 118.37521118|726… → 118.37521119.
decimals 9, -1 ve `true` → INVALID_INPUT.

## count-integer
d 10, L 1, ρ 7850 sabit, decimals 3: K/n = 100 × 7850 / 4000000 = 0.19625; × π = 0.61653755… kg/çubuk.
n 1 → 0.617; n 10.0 → 6.16537558… → 6.165; n 1.00000000 → 0.617; n 007 → 4.31576290… → 4.316.
n 2.5, 0, 1.00000001 → INVALID_INPUT; satırsız tabloda sabit n 2.5 → INVALID_INPUT.

## positive-dimensions
decimals 8, ρ sütundan. M1 d 0.00000001, L 1, n 1, ρ 7850: K = 10^-16 × 7850 / 4000000 = 1.9625 × 10^-19;
× π ≈ 6.17 × 10^-19 → 0.00000000. M2 d 1000, L 0.00000001, n 1, ρ 7850: K = 10^6 × 10^-8 × 7850 / 4000000 =
0.000019625; × π = 0.0000616537… → 0.00006165. M3 d 12, L 6.5, n 10, ρ 0.00000001: K = 18.369 / 7850 × 10^-8 =
2.34 × 10^-11; × π ≈ 7.35 × 10^-11 → 0.00000000.
Çap 0, boy -0, yoğunluk sabiti 0 → INVALID_INPUT.

## tiny-result
d 1, L 0.01, n 1, ρ 7850, decimals 3: K = 0.01 × 7850 / 4000000 = 0.000019625; × π = 0.0000616… → 0.000.

## integer-digits-max
decimals 0, d 1000 (d² = 10^6), n 1, sabit ρ.
B1: L 10^15, ρ 1.2·10^17: K = 10^6 × 10^15 × 1.2·10^17 / 4·10^6 = 3·10^31; 3π = 9.4247779607693797153879301498385
0865… → × 10^31 = 94247779607693797153879301498385.0865… → 94247779607693797153879301498385 (32 basamak).
B2: L 10^7, ρ 12732395447351626861510701.06980108 (≈ 4·10^25/π): K = 2.5·10^6 × ρ; K × π =
99999999999999999999999999999999.4583… → 0.4583 < 0.5 → 32 dokuz (32 basamak).
Aynı girdi ρ son basamağı 1 fazla (…06980109): K × π = 99999999999999999999999999999999.5369… → yukarı →
10^32 (33 basamak) → INVALID_INPUT. (ρ'nin 10^-8 adımı sonucu π × 2.5·10^6 × 10^-8 = 0.0785 kadar değiştirir.)
L 10^15, ρ 1.3·10^17: K = 3.25·10^31; × π = 1.0210…·10^32 → 33 basamak → INVALID_INPUT.

## fraction-digits-max
d 12.00000001, L 6.12345678, n 3, ρ sabit 7850.12345678, decimals 4: K × π = 16.30973004… → 16.3097.
Sabit ρ 7850.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: columns [poz, d, L, n] + weight_kg, rows []. Satırsız tabloda bilinmeyen `cap` sütunu ya da
sabit adet 2.5 → INVALID_INPUT.

## no-intermediate-rounding
d 12, ρ 7850, decimals 3: birim ağırlık 144 × 7850 / 4000000 = 0.2826; × π = 0.88781408… kg/m (yuvarlanmaz).
L 1000, n 1: 0.2826 × 1000 × π = 887.81408390… → 887.814 (0.888 × 1000 = 888.000 olmazdı).
L 0.5, n 3: 0.2826 × 1.5 × π = 1.33172112… → 1.332.

## equal-decimal-forms
`012`, `6.50`, `10.00000000`, sabit ρ `07850.0` → Örnek 1 R1 ile aynı: 57.708. `08.0`, `1.20`, `25` → R2: 11.838.
Hücreler değişmez.

## shared-column
Sütun x hem çap hem boy, n sütundan, ρ 7850, decimals 3. x 10, n 2: 100 × 10 × 2 × 7850 / 4000000 = 3.925;
× π = 12.33075116… → 12.331. x 2, n 5: 4 × 2 × 5 × 7850 / 4000000 = 0.0785; × π = 0.24661502… → 0.247.

## duplicate-rows
Örnek 1 R1, R1, R2 (decimals 3): 57.708, 57.708, 11.838.

## exact-name-match
Sütunlar d, D, " L", n, not; çap `D`, boy `" L"`, adet `n`, ρ sabit 7850, decimals 3. `d` sütunu (abc, boş)
kaynak değil. [abc, 12, 6.5, 10, ""] → Örnek 1 R1: 57.708. ["", 8, 1.2, 25, x] → R2: 11.838.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
C = ["poz", "d", "L", "n"]


def RW(satirlar, ondalik=3, sutunlar=None, d=None, L=None, n=None, rho=None):
    def kaynak(deger, varsayilan):
        return varsayilan if deger is None else deger
    return {"table": T(sutunlar or C, satirlar), "diameter": kaynak(d, SUT("d")), "length": kaynak(L, SUT("L")),
            "count": kaynak(n, SUT("n")), "density": kaynak(rho, SAB("7850")), "decimals": ondalik}


def SONUC(satirlar, sonuclar, sutunlar=None):
    return {"table": T((sutunlar or C) + ["weight_kg"], [s + [r] for s, r in zip(satirlar, sonuclar)])}


ORNEK1 = [["R1", "12", "6.5", "10"], ["R2", "8", "1.2", "25"], ["R3", "20", "12", "4"]]
ORNEK2_S = ["eleman", "cap", "boy", "adet", "rho", "not"]
ORNEK2 = [["K101", "16", "3.25", "3.0", "7850", ""], ["S12", "10", "0.8", "7", "7800", "etriye"]]
SABIT_S = ["eleman", "d", "rho"]
SABIT = [["E1", "", "x"], ["E2", "12", ""]]
ADET = [["A1", "10", "1", "1"], ["A2", "10", "1", "10.0"], ["A3", "10", "1", "1.00000000"], ["A4", "10", "1", "007"]]
RHO_S = ["poz", "d", "L", "n", "rho"]
EN_KUCUK = [["M1", "0.00000001", "1", "1", "7850"], ["M2", "1000", "0.00000001", "1", "7850"],
            ["M3", "12", "6.5", "10", "0.00000001"]]
RHO_YAKIN = "12732395447351626861510701.06980108"
RHO_ASAN = "12732395447351626861510701.06980109"
BUYUK = [["B1", "1000", "1000000000000000", "1", "120000000000000000"],
         ["B2", "1000", "10000000", "1", RHO_YAKIN]]
ARA = [["U1", "12", "1000", "1"], ["U2", "12", "0.5", "3"]]
YAZIM = [["F1", "012", "6.50", "10.00000000"], ["F2", "08.0", "1.20", "25"]]
ORTAK = [["10", "2"], ["2", "5"]]
AD_S = ["d", "D", " L", "n", "not"]
AD_SATIR = [["abc", "12", "6.5", "10", ""], ["", "8", "1.2", "25", "x"]]


def R1_ILE(satir, **k):
    return RW([satir] + ORNEK1[1:], **k)


VEKTORLER = [
    {"id": "example-constant-density", "case": "typical", "covers": ["constant-density"],
     "oracle": "example-constant-density", "input": RW(ORNEK1),
     "expected": SONUC(ORNEK1, ["57.708", "11.838", "118.375"])},
    {"id": "example-column-density", "case": "typical", "covers": ["column-density", "count-integer",
                                                                  "unchecked-columns"],
     "oracle": "example-column-density",
     "input": RW(ORNEK2, 2, ORNEK2_S, SUT("cap"), SUT("boy"), SUT("adet"), SUT("rho")),
     "expected": SONUC(ORNEK2, ["15.39", "3.43"], ORNEK2_S)},
    {"id": "all-constants", "case": "typical", "covers": ["all-constants", "unchecked-columns"],
     "oracle": "all-constants",
     "input": RW(SABIT, 2, SABIT_S, SAB("10"), SAB("12"), SAB("5"), SAB("7850")),
     "expected": SONUC(SABIT, ["36.99", "36.99"], SABIT_S)},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": RW(ORNEK1, 0), "expected": SONUC(ORNEK1, ["58", "12", "118"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": RW(ORNEK1, 8), "expected": SONUC(ORNEK1, ["57.70791545", "11.83752112", "118.37521119"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RW(ORNEK1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RW(ORNEK1, -1)},
    {"id": "decimals-bool", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": RW(ORNEK1, True)},
    {"id": "count-integer", "case": "boundary", "covers": ["count-integer", "equal-decimal-forms"],
     "oracle": "count-integer", "input": RW(ADET),
     "expected": SONUC(ADET, ["0.617", "6.165", "0.617", "4.316"])},
    {"id": "count-fraction", "case": "invalid", "covers": ["count-integer"], "oracle": "sozlesme",
     "input": R1_ILE(["R1", "12", "6.5", "2.5"])},
    {"id": "count-zero", "case": "invalid", "covers": ["count-integer"], "oracle": "sozlesme",
     "input": R1_ILE(["R1", "12", "6.5", "0"])},
    {"id": "count-near-integer", "case": "invalid", "covers": ["count-integer"], "oracle": "sozlesme",
     "input": R1_ILE(["R1", "12", "6.5", "1.00000001"])},
    {"id": "positive-dimensions-min", "case": "boundary",
     "covers": ["fraction-digits-max", "positive-dimensions", "tiny-result"], "oracle": "positive-dimensions",
     "input": RW(EN_KUCUK, 8, RHO_S, rho=SUT("rho")),
     "expected": SONUC(EN_KUCUK, ["0.00000000", "0.00006165", "0.00000000"], RHO_S)},
    {"id": "diameter-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": R1_ILE(["R1", "0", "6.5", "10"])},
    {"id": "length-negative-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": R1_ILE(["R1", "12", "-0", "10"])},
    {"id": "density-constant-zero", "case": "invalid", "covers": ["positive-dimensions"], "oracle": "sozlesme",
     "input": RW(ORNEK1, rho=SAB("0"))},
    {"id": "tiny-result", "case": "boundary", "covers": ["tiny-result"], "oracle": "tiny-result",
     "input": RW([["T1", "1", "0.01", "1"]]), "expected": SONUC([["T1", "1", "0.01", "1"]], ["0.000"])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": RW(BUYUK, 0, RHO_S, rho=SUT("rho")),
     "expected": SONUC(BUYUK, ["94247779607693797153879301498385", "9" * 32], RHO_S)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": RW([["B3", "1000", "10000000", "1"]], 0, rho=SAB(RHO_ASAN))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": RW([["B4", "1000", "1000000000000000", "1"]], 0, rho=SAB("130000000000000000"))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": RW([["X1", "12.00000001", "6.12345678", "3"]], 4,
                                                  rho=SAB("7850.12345678")),
     "expected": SONUC([["X1", "12.00000001", "6.12345678", "3"]], ["16.3097"])},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": RW(ORNEK1, rho=SAB("7850.000000001"))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": RW([]),
     "expected": SONUC([], [])},
    {"id": "no-rows-count-fraction-constant", "case": "invalid", "covers": ["count-integer", "no-rows"],
     "oracle": "sozlesme", "input": RW([], n=SAB("2.5"))},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": RW([], d=SUT("cap"))},
    # uçlar
    {"id": "no-intermediate-rounding", "case": "edge", "covers": ["no-intermediate-rounding"],
     "oracle": "no-intermediate-rounding", "input": RW(ARA), "expected": SONUC(ARA, ["887.814", "1.332"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": RW(YAZIM, rho=SAB("07850.0")), "expected": SONUC(YAZIM, ["57.708", "11.838"])},
    {"id": "shared-column", "case": "edge", "covers": ["shared-column"], "oracle": "shared-column",
     "input": RW(ORTAK, 3, ["x", "n"], SUT("x"), SUT("x")), "expected": SONUC(ORTAK, ["12.331", "0.247"], ["x", "n"])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": RW([ORNEK1[0], ORNEK1[0], ORNEK1[1]]),
     "expected": SONUC([ORNEK1[0], ORNEK1[0], ORNEK1[1]], ["57.708", "57.708", "11.838"])},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match", "unchecked-columns"],
     "oracle": "exact-name-match", "input": RW(AD_SATIR, 3, AD_S, SUT("D"), SUT(" L")),
     "expected": SONUC(AD_SATIR, ["57.708", "11.838"], AD_S)},
    # önkoşullar ve şema
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": R1_ILE(["R1", "12", "", "10"])},
    {"id": "comma-cell", "case": "invalid", "oracle": "sozlesme", "input": R1_ILE(["R1", "12", "6,5", "10"])},
    {"id": "diameter-symbol", "case": "invalid", "oracle": "sozlesme", "input": R1_ILE(["R1", "Ø12", "6.5", "10"])},
    {"id": "density-number", "case": "invalid", "oracle": "sozlesme", "input": RW(ORNEK1, rho={"constant": 7850})},
    {"id": "source-empty", "case": "invalid", "oracle": "sozlesme", "input": RW(ORNEK1, rho={})},
    {"id": "source-both", "case": "invalid", "oracle": "sozlesme",
     "input": RW(ORNEK1, d={"column": "d", "constant": "12"})},
    {"id": "source-unknown-column", "case": "invalid", "oracle": "sozlesme", "input": RW(ORNEK1, d=SUT("D"))},
    {"id": "weight-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": RW([r + [""] for r in ORNEK1], 3, C + ["weight_kg"])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in RW(ORNEK1).items() if k != "density"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**RW(ORNEK1), "unit": "kg"}},
]
