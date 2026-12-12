from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "hardness-convert"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert a hardness column between HB, HRC and HV by exact linear interpolation on a conversion table "
            "supplied in the request, appending one new column per target scale. Use it for hardness reports.")
GOVDE = (
    "Her satırda `value_column` sütunundaki sertlik değerini `from_scale` ölçeğinden (`HB`, `HRC`, `HV`) "
    "`targets` içindeki hedef ölçeklere, istekte verilen `conversion_table` üzerinde doğrusal aradeğerlemeyle "
    "çevirir; her hedef, `column` adıyla `targets` sırasıyla tablonun sonuna eklenir. Diğer sütunlar ve satır "
    "sırası değişmez. Dönüşüm verisi beceride yoktur; sonuç yalnız verilen tablo kadar doğrudur ve bir ölçüm "
    "değil, tablodan okunmuş bir tahmindir.\n\n"
    "Girdi: `table`, `value_column`, `from_scale`, `targets` (1 ya da 2 öğe, her biri tam olarak `scale` ve "
    "`column`), `conversion_table`, `decimals` (0–8 tam sayı); başka alan yoktur. Hedef ölçekler birbirinden ve "
    "`from_scale`'den farklı; hedef sütun adları boş değil, birbirinden farklı ve girdi tablosunda yok.\n\n"
    "Dönüşüm tablosu: en az 2 satır; `from_scale` ve her hedef ölçek adlı sütun birebir adla bulunur. Kaynak "
    "sütunu boşsuz ondalık metin ve satır sırasıyla kesin artan ya da kesin azalan (sayısal eşit iki değer "
    "yinelenen anahtardır). Hedef sütun hücreleri boş metin ya da ondalık metin; boş olmayanlar kaynakla aynı "
    "yönde tekdüze (eşitlik serbest, boşlar atlanır). Diğer sütunlar denetlenmez.\n\n"
    "Hesap: x tablo aralığı dışındaysa hedef `\"\"`; x bir kaynak değerine eşitse o satırın hedef değeri (boşsa "
    "`\"\"`); değilse çevreleyen iki satır arasında y = y₀ + (x − x₀)·(y₁ − y₀)/(x₁ − x₀), iki hedef hücreden "
    "biri boşsa `\"\"`. Kesin hesap, tek yuvarlama `half_up` (tam yarıda sıfırdan uzağa), her zaman tam `decimals` "
    "kesir basamağı; `-0` yazılmaz. Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). `value_column` "
    "hücreleri ondalık metin, boş olamaz. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. "
    "Satırsız tablo: yalnız hedef sütun adları eklenir; diğer alanlar yine doğrulanır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "value_column", "from_scale", "targets", "conversion_table", "decimals"],
    "description": "Tablo, değer sütunu, kaynak ölçek, hedef ölçekler ve sütun adları, dönüşüm tablosu, kesir basamağı.",
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI,
        "from_scale": {"enum": ["HB", "HRC", "HV"]},
        "targets": {"type": "array", "minItems": 1, "maxItems": 2, "items": {
            "type": "object", "additionalProperties": False, "required": ["scale", "column"],
            "properties": {"scale": {"enum": ["HB", "HRC", "HV"]}, "column": SUTUN_ADI}}},
        "conversion_table": TABLO,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["ascending-table", "descending-table"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "table-min-rows",
            "table-range-ends", "targets-count"]
UCLAR = ["empty-table-cell", "equal-decimal-forms", "flat-target-segment", "half-up-tie", "negative-values",
         "negative-zero", "repeated-values", "unused-columns", "whitespace-names"]
KAPSAM = {
    "ascending-table": "Kesin artan HB tablosundan HV ve HRC'ye iki hedef; tam eşleşme, aradeğerleme, boş hücre, "
                       "tablo dışı.",
    "descending-table": "Kesin azalan HRC tablosundan HB'ye tek hedef; aynı formül, tablo dışı alt uç.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin aradeğerlenir; 9 kesir basamağı değer ya da dönüşüm "
                           "hücresinde INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; yuvarlamayla 33 basamak ya da 33 basamaklı hücre "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız girdi tablosu: yalnız hedef sütun adları eklenir; bozuk dönüşüm tablosu yine "
               "INVALID_INPUT.",
    "table-min-rows": "Tam 2 satırlı dönüşüm tablosu geçerli; 1 satırlı ve satırsız dönüşüm tablosu INVALID_INPUT.",
    "table-range-ends": "Tablonun en küçük ve en büyük kaynak değeri tam eşleşir; 0.00000001 dışarıdaki değer `\"\"`.",
    "targets-count": "1 ve 2 hedef geçerli; 0 ve 3 hedef INVALID_INPUT.",
    "empty-table-cell": "Boş hedef hücresinde tam eşleşme ve boşluğa komşu aralık `\"\"`; bütünüyle boş hedef "
                        "sütunu geçerli, her satırda `\"\"`.",
    "equal-decimal-forms": "`0200.0`, `0262`, `0250.00` gibi yazımlar sayısal değeriyle eşleşir; sonuç yeniden "
                           "biçimlenir, girdi hücresi aynen kalır.",
    "flat-target-segment": "Eşit komşu hedef değerleri ve boş hücre atlanarak tekdüzelik; atlanan boşluğun "
                           "ötesinde azalma INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: `-18.75` → `-18.8`, `-1.25` → `-1.3`, `0.000000035` → `0.00000004`.",
    "negative-values": "Eksi değerli kaynak ve hedef sütunları; işaret sınırı yok.",
    "negative-zero": "Sıfıra yuvarlanan eksi sonuç ve `-0` değer `0.0` yazılır.",
    "repeated-values": "Aynı değer birden çok satırda: her satır ayrı ve aynı çevrilir.",
    "unused-columns": "Dönüşüm tablosundaki kullanılmayan sütunlar (boş, metin) ve girdi tablosundaki diğer "
                      "sütunlar denetlenmez.",
    "whitespace-names": "Yalnız boşluklu `value_column` ve hedef `column` adları; dönüşüm tablosunda bulunan bir "
                        "ölçek adı (`HRC`) girdi tablosunda yoksa hedef sütun adı olabilir.",
}
ORNEK_GECERLI = "ascending-table"
ORNEK_GECERSIZ = "source-duplicate-key"
OGRETI = ("Dönüşüm tablosunun kaynak sütunu kesin tekdüze bir anahtardır; değer ya bir anahtara tam eşleşir ya "
          "da iki ardışık anahtarın kesin arasındadır ve o iki satırın hedef değerleri arasında doğrusal "
          "aradeğerlenir. Tablo dışına çıkılmaz ve boş hücrenin üzerinden atlanmaz: bu durumlarda hedef boş "
          "kalır. Sonuç kesin hesaplanır ve yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Doğrusal aradeğerleme: iki nokta arasında y = y₀ + (x − x₀)·(y₁ − y₀)/(x₁ − x₀), genel matematik "
          "tanımı. Bütün dönüşüm tabloları uydurma sayılardır, gerçek malzeme değeri değildir; ASTM E140 ya da "
          "ISO 18265'ten değer alınmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız "
          "aritmetik denetimi için `fractions.Fraction` ile kesin değer ve yarım farkı karşılaştırıldı (beceri "
          "kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: kaynak sütunda x'i çevreleyen ardışık iki satır bulundu, y = y₀ + (x − x₀)·(y₁ − y₀)/(x₁ − x₀)
kesir olarak hesaplandı, sonra `decimals` basamağında kalan kısım yarımla karşılaştırılarak yuvarlandı (tam
yarıda sıfırdan uzağa). Bütün dönüşüm tabloları uydurmadır.

Varsayımlar (sözleşme açıkça söylemiyor ya da örtük):
- Sonuç `{"table": {...}}` biçimindedir; hedef sütunlar `targets` sırasıyla en sona eklenir.
- 32 tam basamak sınırı, bir satırın gerçekten hesaplanan (yuvarlanmış) sonucuna uygulanır.
- Hedef sütun adı dönüşüm tablosundaki bir sütun adıyla (ör. `HRC`) aynı olabilir; sözleşme yalnız girdi
  tablosunda bulunmamasını ister.
- Hedef sütunda tekdüzelik, boşlar atlandıktan sonra kalan dolu hücrelerin ardışık çiftlerine uygulanır.

## ascending-table
Sözleşme Örnek 1 girdisi; tablo HB 200, 250, 300; HRC "", 24, 32; HV 210, 262, 316; decimals 1.
P1 250 tam eşleşme → HV 262.0, HRC 24.0. P2 275: HV 262 + 25·54/50 = 289 → 289.0; HRC 24 + 25·8/50 = 28 → 28.0.
P3 220: HV 210 + 20·52/50 = 230.8; HRC satır 1 boş → "". P4 310 > 300 → "", "". P5 200 tam eşleşme → HV 210.0,
HRC boş → "". P6 251.5625: HV 262 + 1.5625·1.08 = 263.6875 → 263.7; HRC 24 + 1.5625·0.16 = 24.25 → 24.3.

## descending-table
Sözleşme Örnek 2 girdisi; HRC 40, 30, 20 → HB 370, 285, 225; decimals 0. A 35: 370 − 5·8.5 = 327.5 → 328.
B 20 → 225. C 40.0 → 370. D 19.9 < 20 → "". E 25: 285 − 5·6 = 255. F 32.5: 370 − 7.5·8.5 = 306.25 → 306.

## no-rows
Örnek 2 ile rows [] → columns id, hrc, hb_tahmin; rows []. Satırsız tabloda dönüşüm tablosunun kaynak sütunu
200, 250, 250.0 (yinelenen anahtar) → INVALID_INPUT.

## decimals-range
decimals 0. Tablo HV 100, 200, 400 → HB 95, 190, 380. 150: 95 + 50·95/100 = 142.5 → 143 (tam yarı). 300:
190 + 100·190/200 = 285 → 285. 125: 95 + 25·0.95 = 118.75 → 119. 100 tam eşleşme → 95. Nokta yazılmaz.
decimals 8: tablo HRC 20, 23 → HV 240, 250. 21: 240 + 10/3 = 243.333333333… → 243.33333333. 22: 240 + 20/3 =
246.666666666… → 246.66666667. 20 → 240.00000000. 23 → 250.00000000. 23.5 > 23 → "".
decimals 9 ve -1 → INVALID_INPUT.

## table-min-rows
Yukarıdaki decimals 8 vektörü tam 2 satırlı tabloyla geçerlidir. Örnek 1 tablosunun yalnız 250 satırı (1 satır) ya
da satırsız dönüşüm tablosu → INVALID_INPUT.

## table-range-ends
Tablo HV 100, 200, 400 → HB 95, 190, 380; decimals 2. 100 → 95.00. 400 → 380.00. 99.99999999 → "".
400.00000001 → "". 100.00000001: 95 + 0.00000001·0.95 = 95.0000000095 → 95.00. 399.99999999: 190 +
199.99999999·0.95 = 379.9999999905 → 380.00.

## targets-count
Örnek 1 (2 hedef) ve Örnek 2 (1 hedef) geçerli. targets [] ve 3 öğeli targets → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. Tablo HB 0, 1 → HV 0, N; decimals 0. 1 → N. 0.5 → N/2 = 4999…9.5 (31 dokuz) → tam yarı →
5 ve 31 sıfır (32 basamak). 0 → 0.
Tablo HB 0, 1 → HV 0, N.5; değer 1 → N.5 → yuvarlanınca 10^32 (33 basamak) → INVALID_INPUT. Değer hücresi 1 ve
32 sıfır (33 tam basamak) → desen dışı → INVALID_INPUT.

## fraction-digits-max
Tablo HB 0.00000001, 0.00000003 → HRC 0.00000002, 0.00000005; decimals 8. 0.00000002: 0.00000002 +
0.00000001·(0.00000003/0.00000002) = 0.000000035 → tam yarı → 0.00000004. 0.00000001 → 0.00000002.
Değer 0.000000015 ya da tablo hücresi 0.000000025 (9 kesir basamağı) → INVALID_INPUT.

## empty-table-cell
Tablo HB 200, 220, 240, 260; HRC "", 20, "", 30; HV dört boş; decimals 1. 230: 220 (20) ile 240 ("") arası → "".
220 → 20.0. 250: 240 ("") ile 260 arası → "". 260 → 30.0. 210 → "". 200 tam eşleşme boş → "". HV her satırda "".

## flat-target-segment
Tablo HV 300, 320, 340, 360, 380; HRC 30, 30, "", 30, 35 (boşlar atlanınca 30, 30, 30, 35 azalmayan); decimals 2.
310: 30 + 10·0/20 = 30 → 30.00. 370: 30 + 10·5/20 = 32.5 → 32.50. 350 → "" (340 boş). 330 → "" (340 boş).
HRC 30, 30, "", 29, 35 (boş atlanınca 30 → 29 azalma) → INVALID_INPUT.

## negative-values
Tablo HRC -10, -5, 0 → HB -20, -10, 0 (kesin artan, aynı yön); decimals 1. -9.375: -20 + 0.625·10/5 = -18.75 →
-18.8 (sıfırdan uzağa). -0.625: -10 + 4.375·2 = -1.25 → -1.3. -0.02: -10 + 4.98·2 = -0.04 → -0.0 → 0.0.
-0 = 0 tam eşleşme → 0.0. -5 → -10.0. -10.5 < -10 → "".

## equal-decimal-forms
Tablo HB 0200.0, 250, 300.00 → HV 210, 0262, 316.000; decimals 1. 0250.00 = 250 → 262.0. 275.0: 262 + 25·54/50
= 289 → 289.0. 200 → 210.0. 300 → 316.0. Girdi hücreleri aynen kalır.

## unused-columns
Dönüşüm tablosu sütunları not, HB, HRB, HV, cekme_MPa; HB 100, 150, 200 → HV 105, 160, 210; not, HRB ve
cekme_MPa hücreleri boş, metin, boşluklu (denetlenmez). decimals 0. 125: 105 + 25·55/50 = 132.5 → 133.
150 → 160. 175: 160 + 25·50/50 = 185. Girdi tablosundaki yorum sütunu ("", "x y") aynen taşınır.

## whitespace-names
value_column " " (tek boşluk), girdi tablosunda ayrıca denetlenmeyen `HV` adlı sütun; from HV; hedef HB → sütun
"  " (iki boşluk), hedef HRC → sütun `HRC`. Tablo HV 200, 300 → HB 190, 285; HRC 10, 30; decimals 0.
250: HB 190 + 50·95/100 = 237.5 → 238; HRC 10 + 50·20/100 = 20. 200 → 190, 10.

## repeated-values
Tablo HV 100, 200, 400 → HB 95, 190, 380; decimals 1. 150, 150, 150.0 → her biri 142.5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
H = lambda olcek, sutun: {"scale": olcek, "column": sutun}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731
N = "9" * 32


def HC(tablo, deger, kaynak, hedefler, donusum, ondalik):
    return {"table": tablo, "value_column": deger, "from_scale": kaynak, "targets": hedefler,
            "conversion_table": donusum, "decimals": ondalik}


# Sözleşme Örnek 1 ve 2
P1 = [["P1", "250"], ["P2", "275"], ["P3", "220"], ["P4", "310"], ["P5", "200"], ["P6", "251.5625"]]
D1 = T(["HB", "HRC", "HV"], [["200", "", "210"], ["250", "24", "262"], ["300", "32", "316"]])
H1 = [H("HV", "hv"), H("HRC", "hrc")]


def E1(tablo=None, deger="hb", kaynak="HB", hedefler=None, donusum=None, ondalik=1):
    return HC(tablo or T(["parca", "hb"], P1), deger, kaynak, H1 if hedefler is None else hedefler,
              donusum or D1, ondalik)


P2 = [["A", "35"], ["B", "20"], ["C", "40.0"], ["D", "19.9"], ["E", "25"], ["F", "32.5"]]
D2 = T(["HRC", "HB", "HV", "not"], [["40", "370", "390", "x"], ["30", "285", "300", ""], ["20", "225", "235", "?"]])


def E2(satirlar=P2, donusum=D2):
    return HC(T(["id", "hrc"], satirlar), "hrc", "HRC", [H("HB", "hb_tahmin")], donusum, 0)


DA = T(["HV", "HB"], [["100", "95"], ["200", "190"], ["400", "380"]])
TEK = lambda satirlar: T(["k", "v"], satirlar)  # noqa: E731
TEKS = lambda satirlar, *s: SONUC(["k", "v", "r"], EK(satirlar, *s))  # noqa: E731
HB_HV = [H("HB", "r")]
HV_HB = [H("HB", "r")]

R0 = [["1", "150"], ["2", "300"], ["3", "125"], ["4", "100"]]
R8 = [["a", "21"], ["b", "22"], ["c", "20"], ["d", "23"], ["e", "23.5"]]
RE = [["a", "100"], ["b", "400"], ["c", "99.99999999"], ["d", "400.00000001"], ["e", "100.00000001"],
      ["f", "399.99999999"]]
RI = [["a", "1"], ["b", "0.5"], ["c", "0"]]
RF = [["a", "0.00000002"], ["b", "0.00000001"]]
RB = [["a", "230"], ["b", "220"], ["c", "250"], ["d", "260"], ["e", "210"], ["f", "200"]]
DB = T(["HB", "HRC", "HV"], [["200", "", ""], ["220", "20", ""], ["240", "", ""], ["260", "30", ""]])
RD = [["a", "310"], ["b", "370"], ["c", "350"], ["d", "330"]]
DD = T(["HV", "HRC"], [["300", "30"], ["320", "30"], ["340", ""], ["360", "30"], ["380", "35"]])
RN = [["a", "-9.375"], ["b", "-0.625"], ["c", "-0.02"], ["d", "-0"], ["e", "-5"], ["f", "-10.5"]]
DN = T(["HRC", "HB"], [["-10", "-20"], ["-5", "-10"], ["0", "0"]])
RQ = [["a", "0250.00"], ["b", "275.0"], ["c", "200"], ["d", "300"]]
DQ = T(["HB", "HV"], [["0200.0", "210"], ["250", "0262"], ["300.00", "316.000"]])
RU = [["a", "125", ""], ["b", "150", "x y"], ["c", "175", ""]]
DU = T(["not", "HB", "HRB", "HV", "cekme_MPa"],
       [["", "100", "", "105", "abc"], ["x", "150", "B 90", "160", ""], [" ", "200", "-", "210", " 1"]])
RW = [["250", "x"], ["200", ""]]
DW = T(["HV", "HB", "HRC"], [["200", "190", "10"], ["300", "285", "30"]])
RR = [["a", "150"], ["a", "150"], ["b", "150.0"]]

VEKTORLER = [
    {"id": "ascending-table", "case": "typical", "covers": ["ascending-table", "empty-table-cell", "half-up-tie",
                                                             "targets-count"],
     "oracle": "ascending-table", "input": E1(),
     "expected": SONUC(["parca", "hb", "hv", "hrc"],
                       EK(P1, ["262.0", "289.0", "230.8", "", "210.0", "263.7"],
                          ["24.0", "28.0", "", "", "", "24.3"]))},
    {"id": "descending-table", "case": "typical", "covers": ["descending-table", "targets-count", "unused-columns"],
     "oracle": "descending-table", "input": E2(),
     "expected": SONUC(["id", "hrc", "hb_tahmin"], EK(P2, ["328", "225", "370", "", "255", "306"]))},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": E2([]),
     "expected": SONUC(["id", "hrc", "hb_tahmin"], [])},
    {"id": "no-rows-bad-conversion", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": E1(tablo=T(["parca", "hb"], []), donusum=T(["HB", "HRC", "HV"], [
         ["200", "", "210"], ["250", "24", "262"], ["250.0", "32", "316"]]))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": HC(TEK(R0), "v", "HV", HV_HB, DA, 0),
     "expected": TEKS(R0, ["143", "285", "119", "95"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "table-min-rows", "table-range-ends"],
     "oracle": "decimals-range",
     "input": HC(TEK(R8), "v", "HRC", [H("HV", "r")], T(["HRC", "HV"], [["20", "240"], ["23", "250"]]), 8),
     "expected": TEKS(R8, ["243.33333333", "246.66666667", "240.00000000", "250.00000000", ""])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E1(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E1(ondalik=-1)},
    {"id": "conversion-one-row", "case": "invalid", "covers": ["table-min-rows"], "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "HRC", "HV"], [["250", "24", "262"]]))},
    {"id": "conversion-no-rows", "case": "invalid", "covers": ["table-min-rows"], "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "HRC", "HV"], []))},
    {"id": "table-range-ends", "case": "boundary", "covers": ["table-range-ends"], "oracle": "table-range-ends",
     "input": HC(TEK(RE), "v", "HV", HV_HB, DA, 2),
     "expected": TEKS(RE, ["95.00", "380.00", "", "", "95.00", "380.00"])},
    {"id": "targets-empty", "case": "invalid", "covers": ["targets-count"], "oracle": "sozlesme",
     "input": E1(hedefler=[])},
    {"id": "targets-three", "case": "invalid", "covers": ["targets-count"], "oracle": "sozlesme",
     "input": E1(hedefler=[H("HV", "hv"), H("HRC", "hrc"), H("HV", "hv2")])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": HC(TEK(RI), "v", "HB", [H("HV", "r")], T(["HB", "HV"], [["0", "0"], ["1", N]]), 0),
     "expected": TEKS(RI, [N, "5" + "0" * 31, "0"])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": HC(TEK([["a", "1"]]), "v", "HB", [H("HV", "r")], T(["HB", "HV"], [["0", "0"], ["1", N + ".5"]]), 0)},
    {"id": "integer-digits-over-cell", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": E1(tablo=T(["parca", "hb"], [["P1", "250"], ["P2", "1" + "0" * 32]]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max",
     "input": HC(TEK(RF), "v", "HB", [H("HRC", "r")],
                 T(["HB", "HRC"], [["0.00000001", "0.00000002"], ["0.00000003", "0.00000005"]]), 8),
     "expected": TEKS(RF, ["0.00000004", "0.00000002"])},
    {"id": "fraction-digits-over-value", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": E1(tablo=T(["parca", "hb"], [["P1", "250"], ["P2", "250.000000015"]]))},
    {"id": "fraction-digits-over-table", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "HRC", "HV"], [["200", "", "210"], ["250", "24", "262.000000025"],
                                                  ["300", "32", "316"]]))},
    # uçlar
    {"id": "empty-table-cell", "case": "edge", "covers": ["empty-table-cell"], "oracle": "empty-table-cell",
     "input": HC(TEK(RB), "v", "HB", [H("HRC", "hrc"), H("HV", "hv")], DB, 1),
     "expected": SONUC(["k", "v", "hrc", "hv"], EK(RB, ["", "20.0", "", "30.0", "", ""], [""] * 6))},
    {"id": "flat-target-segment", "case": "edge", "covers": ["flat-target-segment"], "oracle": "flat-target-segment",
     "input": HC(TEK(RD), "v", "HV", [H("HRC", "r")], DD, 2),
     "expected": TEKS(RD, ["30.00", "32.50", "", ""])},
    {"id": "target-monotone-across-empty", "case": "invalid", "covers": ["flat-target-segment"],
     "oracle": "sozlesme",
     "input": HC(TEK(RD), "v", "HV", [H("HRC", "r")],
                 T(["HV", "HRC"], [["300", "30"], ["320", "30"], ["340", ""], ["360", "29"], ["380", "35"]]), 2)},
    {"id": "negative-values", "case": "edge", "covers": ["half-up-tie", "negative-values", "negative-zero"],
     "oracle": "negative-values", "input": HC(TEK(RN), "v", "HRC", [H("HB", "r")], DN, 1),
     "expected": TEKS(RN, ["-18.8", "-1.3", "0.0", "0.0", "-10.0", ""])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": HC(TEK(RQ), "v", "HB", [H("HV", "r")], DQ, 1),
     "expected": TEKS(RQ, ["262.0", "289.0", "210.0", "316.0"])},
    {"id": "unused-columns", "case": "edge", "covers": ["unused-columns"], "oracle": "unused-columns",
     "input": HC(T(["k", "v", "yorum"], RU), "v", "HB", [H("HV", "r")], DU, 0),
     "expected": SONUC(["k", "v", "yorum", "r"], EK(RU, ["133", "160", "185"]))},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": HC(T([" ", "HV"], RW), " ", "HV", [H("HB", "  "), H("HRC", "HRC")], DW, 0),
     "expected": SONUC([" ", "HV", "  ", "HRC"], EK(RW, ["238", "190"], ["20", "10"]))},
    {"id": "repeated-values", "case": "edge", "covers": ["repeated-values"], "oracle": "repeated-values",
     "input": HC(TEK(RR), "v", "HV", HV_HB, DA, 1),
     "expected": TEKS(RR, ["142.5", "142.5", "142.5"])},
    # önkoşullar ve şema (sözleşme Örnek 4 ve ortak kurallar)
    {"id": "source-duplicate-key", "case": "invalid", "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "HRC", "HV"], [["200", "", "210"], ["250", "24", "262"], ["250.0", "32", "316"]]))},
    {"id": "source-not-monotone", "case": "invalid", "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "HRC", "HV"], [["200", "", "210"], ["300", "32", "316"], ["250", "24", "262"]]))},
    {"id": "target-wrong-direction", "case": "invalid", "oracle": "sozlesme",
     "input": E2(donusum=T(["HRC", "HB"], [["40", "225"], ["30", "285"], ["20", "370"]]))},
    {"id": "source-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "HRC", "HV"], [["200", "", "210"], ["", "24", "262"], ["300", "32", "316"]]))},
    {"id": "target-cell-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "HRC", "HV"], [["200", " ", "210"], ["250", "24", "262"], ["300", "32", "316"]]))},
    {"id": "target-scale-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": E1(donusum=T(["HB", "hrc", "HV"], [["200", "", "210"], ["250", "24", "262"], ["300", "32", "316"]]))},
    {"id": "from-scale-lowercase", "case": "invalid", "oracle": "sozlesme", "input": E1(kaynak="hb")},
    {"id": "target-same-as-from", "case": "invalid", "oracle": "sozlesme",
     "input": E1(hedefler=[H("HV", "hv"), H("HB", "x")])},
    {"id": "target-columns-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": E1(hedefler=[H("HV", "y"), H("HRC", "y")])},
    {"id": "target-column-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": E1(hedefler=[H("HV", "parca")])},
    {"id": "value-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": E1(tablo=T(["parca", "hb"], [["P1", "250"], ["P2", ""]]))},
    {"id": "value-cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": E1(tablo=T(["parca", "hb"], [["P1", "250,0"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E1(), "extrapolate": False}},
]
