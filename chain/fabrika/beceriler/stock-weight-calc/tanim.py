from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "stock-weight-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the weight in kg of one raw stock piece per row (round bar, square bar, flat bar, round tube, "
            "plate) from dimensions in mm, length and density, exactly, and append it as a new column of the shared "
            "table. Use it for raw material weight lists.")
GOVDE = (
    "Her satırda profil tipi, ölçüler (mm), boy (mm) ve yoğunluktan (g/cm³ = kg/dm³) bir ham parçanın ağırlığını "
    "kg olarak hesaplar ve `output_column` adıyla tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası "
    "değişmez; satırlar bağımsızdır.\n\n"
    "Girdi: `table`, `shape_column`, `dim_a_column`, isteğe bağlı `dim_b_column`, `length_column`, `density` "
    "(`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir alan), `output_column` ve `decimals` "
    "(JSON tam sayısı 0–8); başka alan yoktur. Sütun olarak verilen bütün adlar birbirinden farklıdır.\n\n"
    "- Profiller (birebir dizgi): `round_bar` S = π·a²/4; `square_bar` S = a²; `rect_bar` ve `plate` S = a·b; "
    "`round_tube` (a dış çap, b et kalınlığı) S = π·b·(a − b), koşul 2·b < a.\n"
    "- `round_bar` ve `square_bar` b kullanmaz: `dim_b_column` verilmişse bu satırların b hücresi tam olarak `\"\"` "
    "olmalıdır. b gereken profiller için `dim_b_column` verilmemişse girdi geçersizdir; verilmişse b > 0.\n"
    "- a, b, boy ve yoğunluk ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır) ve "
    "> 0. Sabit yoğunluk JSON metnidir ve satır olmasa da denetlenir.\n"
    "- π = 3.14159265358979323846 (sabit ondalık, kesin kesir). Ağırlık = S × boy × yoğunluk / 1 000 000; ara "
    "adımlar kesin, sonuç bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "`decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz).\n"
    "- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda "
    "yoktur. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız sütun adı eklenir. Adet, fire ve talaş payı kapsam dışıdır.")
SUTUN_YA_DA_SABIT = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "shape_column", "dim_a_column", "length_column", "density", "output_column", "decimals"],
    "description": "Parça tablosu, profil/ölçü/boy sütun adları, yoğunluk (sütun ya da sabit, g/cm³), yeni sütun "
                   "adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "shape_column": SUTUN_ADI, "dim_a_column": SUTUN_ADI, "dim_b_column": SUTUN_ADI,
        "length_column": SUTUN_ADI, "density": SUTUN_YA_DA_SABIT, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-shapes", "density-column", "density-constant"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-values", "tube-wall",
            "unused-b"]
UCLAR = ["decimal-forms", "exact-names", "fixed-pi", "half-up-tie", "independent-rows", "zero-after-rounding"]
KAPSAM = {
    "density-column": "Sözleşme Örnek 1: yuvarlak çubuk, boru ve levha; yoğunluk sütundan; `round_bar` b hücresi boş.",
    "density-constant": "Sözleşme Örnek 2: `dim_b_column` yok, yoğunluk sabit; kare ve yuvarlak çubuk.",
    "all-shapes": "Beş profil aynı tabloda; `rect_bar` ile `plate` aynı ölçülerde aynı sonucu verir.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "positive-values": "a, b, boy ve yoğunlukta en küçük pozitif `0.00000001` geçerli; `0`, `-0`, eksi değer "
                       "INVALID_INPUT.",
    "tube-wall": "`round_tube` 2·b < a: a 10, b 4.99999999 geçerli; b 5 (iç çap sıfır) ve b 6 INVALID_INPUT.",
    "unused-b": "`dim_b_column` verilmişken `round_bar`/`square_bar` b hücresi `\"\"` olmalı (`\"0\"` "
                "INVALID_INPUT); b gereken profilde b sütunu yok ya da hücre boş INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; yuvarlamayla 10^32'ye ulaşan sonuç INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre geçerli; 9 kesir basamağı hücrede ya da sabitte INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; sabit yoğunluk ve `dim_b_column` varlığı yine "
               "denetlenir.",
    "half-up-tie": "Tam yarı sıfırdan uzağa (`0.0025` → `0.003`, `78.5` → `79`); yarının hemen altı aşağı.",
    "fixed-pi": "π sabit 20 basamaklı ondalıktır: 10^13·π, 8 basamakta `31415926535897.93238460` (gerçek π "
                "`…463` verirdi).",
    "zero-after-rounding": "Sıfıra yuvarlanan pozitif ağırlık `0`, `0.00000000` yazılır.",
    "decimal-forms": "`040`, `40.000`, `0500`, `7.850` gibi yazımlar sayısal değeriyle hesaplanır; hücreler olduğu "
                     "gibi kalır.",
    "independent-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; adı geçmeyen sütunlardaki boş ve sayı olmayan "
                        "hücreler aynen taşınır.",
    "exact-names": "Ad eşleşmesi birebir: `Boy` ile `boy` ayrı sütunlar; yalnız boşluktan oluşan `\" \"` adı "
                   "geçerli ve olduğu gibi eşlenir.",
}
ORNEK_GECERLI = "density-column"
ORNEK_GECERSIZ = "shape-wrong-case"
OGRETI = ("Ağırlık, kesit alanı × boy × yoğunluktur; mm³ × g/cm³ çarpımı 1 000 000'a bölünerek kg olur. Kesit "
          "alanı profile göre seçilir; daire içeren profillerde π sabit 20 basamaklı ondalıktır. Bütün hesap kesin "
          "kesirle yapılır ve yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Kullanılmayan b hücresi boş "
          "kalmalıdır; boruda et kalınlığının iki katı dış çaptan küçük olmalıdır.")
KAYNAK = ("Formüller: kütle = hacim × yoğunluk, hacim = kesit alanı × boy (tanım); daire alanı π·D²/4 ve boru "
          "kesiti π·b·(a − b) (geometri); 1 g/cm³ = 1 kg/dm³ (NIST SP 811). π sözleşmedeki 20 kesir basamaklı sabit. "
          "Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: S (mm²) profilden; ağırlık = S × boy × yoğunluk / 10^6 kesin kesir olarak; π =
3.14159265358979323846. Sonuç `decimals` basamağına yarımda sıfırdan uzağa bir kez yuvarlanır.
Sonuç biçimi `{"table": {...}}`: girdi sütunları aynen, sonda `output_column`.

Sözleşmenin sessiz kaldığı noktalar (bunlar için vektör yazılmadı):
- Ara değerlerin (S, S × boy) büyüklüğü için sınır yok; yalnız yuvarlanmış sonucun 32 tam basamağı tanımlı.
- `-0.0` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor.
- `decimals` `2.0`: sözleşmede geçersiz, ama RFC 8785 gösteriminde `2` olarak yazıldığından vektörde ifade
  edilemiyor. Yinelenen JSON anahtarı (`INVALID_JSON`) da sözlük vektörle ifade edilemiyor.

## density-column
Sözleşme Örnek 1. P1: 625π × 200 × 7.85 / 10^6 = 0.98125π = 3.0826877913349846152388750 → 3.083.
P2: S = π·5·55 = 275π; 2.15875π = 6.781913140936966153525525 → 6.782.
P3: 3750 × 2500 × 2.70 / 10^6 = 25.3125 → 25.313 (tam yarı).

## density-constant
Sözleşme Örnek 2. S1: 1600 × 500 × 7.85 / 10^6 = 6.28 → 6.28. S2: 100π × 1000 × 7.85 / 10^6 = 0.785π =
2.4661502330679876921911 → 2.47.

## all-shapes
Yoğunluk sabit 8, boy 1000, `decimals` 4. Ortak çarpan 1000 × 8 / 10^6 = 0.008.
R round_bar a 10: S = 25π → 0.2π = 0.628318530717958647692 → 0.6283.
Q square_bar a 10: S = 100 → 0.8 → 0.8000.
D rect_bar 20 × 10: S = 200 → 1.6 → 1.6000. P plate 20 × 10: aynı formül → 1.6000.
T round_tube a 20, b 2: S = π·2·18 = 36π → 0.288π = 0.90477868423386045267648 → 0.9048.

## decimals-range
`decimals` 0, yoğunluk sabit 7.85, b sütunu yok. Q square_bar a 100, boy 1000: 10000 × 1000 × 7.85 / 10^6 =
78.5 → tam yarı → 79. R round_bar a 100, boy 1000: 2500π × 0.00785 = 19.625π = 61.65375582669969… → 62.
K square_bar a 1, boy 1: 1 × 1 × 7.85 / 10^6 = 0.00000785 → 0.
`decimals` 8, yoğunluk sütundan: R round_bar a 1, boy 1, yoğunluk 1: π/4 / 10^6 = 0.000000785398163397… →
8. basamaktan sonra 5398… → 0.00000079. Q square_bar a 3, boy 7, yoğunluk 1.11: 9 × 7 × 1.11 / 10^6 =
0.00006993 → 0.00006993.
`decimals` 9, -1 ve `"2"` → INVALID_INPUT; satırsız tabloda `decimals` 9 da INVALID_INPUT.

## positive-values
`decimals` 8, yoğunluk sütundan. L1 plate a 0.00000001, b 1000, boy 1000000, yoğunluk 1: 10^-8 × 1000 × 10^6 /
10^6 = 0.00001 → 0.00001000. L2 plate 1000 × 1000, boy 1000, yoğunluk 0.00000001: 10^9 × 10^-8 / 10^6 =
0.00001 → 0.00001000. L3 round_tube a 0.00000003, b 0.00000001 (2b = 0.00000002 < a), boy 1, yoğunluk 1:
S = π·10^-8·2·10^-8 = 2·10^-16 π; ağırlık 6.28…·10^-22 → 0.00000000.
Geçersiz: a `0`; boy `-0`; sabit yoğunluk `0`; plate b `-1`.

## tube-wall
round_tube a 10, b 4.99999999, boy 1000, yoğunluk 1, `decimals` 8: S = π·4.99999999·5.00000001 =
π·(25 − 10^-16) = 78.539816339744830…; ağırlık = S / 1000 = 0.07853981633974483064734… → 8. basamaktan sonra
63… → 0.07853982. b 5 (2b = a) ve b 6 (2b > a) → INVALID_INPUT.

## unused-b
Örnek 1'de P1 round_bar b hücresi `""` geçerli (density-column). Geçersiz: round_bar b `"0"`; plate satırı ama
`dim_b_column` yok (Örnek 2 + S3); rect_bar b hücresi `""`.

## integer-digits-max
N = 32 dokuz. plate a N, b 1, boy 1000000, yoğunluk 1, `decimals` 0: N × 10^6 / 10^6 = N → N.
a N.4 → N.4 → N (0.4 < 0.5). a N.5 → N.5 → tam yarı → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
plate a 0.12345678, b 1, boy 1000000, yoğunluk 1, `decimals` 8 → 0.12345678. square_bar a 0.0001 (b `""`),
boy 1000000, yoğunluk 0.12345678: 10^-8 × 10^6 × 0.12345678 / 10^6 = 0.0000000012345678 → 0.00000000.
a `0.123456789` (9 kesir) → INVALID_INPUT; sabit yoğunluk `7.850000001` → INVALID_INPUT.

## no-rows
columns [kod, tip, a, b, boy], rows [], `dim_b_column` b, sabit 7.85 → columns + kg, rows [].
Satırsızken sabit `abc` ve tabloda olmayan `dim_b_column` → INVALID_INPUT.

## half-up-tie
rect_bar 5 × 5, boy 100, yoğunluk 1, `decimals` 3: 25 × 100 / 10^6 = 0.0025 → tam yarı → 0.003.
rect_bar 5 × 5, boy 99.99999999: 0.0024999999997… → 0.002 (yarı değil).

## fixed-pi
round_bar a 2 (S = π), boy 10000000000000000000 (10^19), yoğunluk 1, `decimals` 8: π × 10^19 / 10^6 = 10^13 π =
31415926535897.9323846 (sabit π ile kesin) → 31415926535897.93238460. Gerçek π (…3846264…) ile 8. basamak 3
olurdu (…93238463); kayan nokta da bu basamakları taşımaz.

## zero-after-rounding
decimals-range içindeki K satırı (0.00000785 → `0`) ve positive-values L3 satırı (`0.00000000`). Sıfır pozitif
değerden yuvarlandığı için işaret sorunu yok; `-0` yazılmaz.

## decimal-forms
square_bar, `decimals` 2: a `040`, boy `0500`, yoğunluk `7.850` → 1600 × 500 × 7.85 / 10^6 = 6.28; a `40.000`,
boy `500.0`, yoğunluk `07.85` → 6.28. Hücreler olduğu gibi kalır.

## independent-rows
Sabit 7.85, `decimals` 3. İki birebir aynı P2 satırı (round_tube 60/5/1000) → her biri 6.782; P1 round_bar 50,
boy 200 → 3.083. `not` sütunundaki `""`, `abc`, `-` denetlenmez, aynen taşınır.

## exact-names
columns [tip, Boy, boy, " "]; dim_a `boy`, boy sütunu `" "`. square_bar, Boy 999 (kullanılmaz), boy 10,
" " 1000, sabit 1, `decimals` 3: 100 × 1000 / 10^6 = 0.1 → 0.100.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32


def W(tablo, sekil, a, boy, yog, cikis, ondalik, b=None):
    girdi = {"table": tablo, "shape_column": sekil, "dim_a_column": a}
    if b is not None:
        girdi["dim_b_column"] = b
    girdi.update({"length_column": boy, "density": yog, "output_column": cikis, "decimals": ondalik})
    return girdi


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


# Örnek 1 düzeni: parca, profil, a, b, boy, yog
S6 = ["parca", "profil", "a", "b", "boy", "yog"]
ORNEK1 = [["P1", "round_bar", "50", "", "200", "7.85"], ["P2", "round_tube", "60", "5", "1000", "7.85"],
          ["P3", "plate", "1250", "3", "2500", "2.70"]]


def O1(satirlar, ondalik=3):
    return W(T(S6, satirlar), "profil", "a", "boy", SUT("yog"), "kg", ondalik, "b")


# Örnek 2 düzeni: kod, tip, olcu, L (b sütunu yok)
S4 = ["kod", "tip", "olcu", "L"]
ORNEK2 = [["S1", "square_bar", "40", "500"], ["S2", "round_bar", "20", "1000"]]


def O2(satirlar, ondalik=2, yog="7.85"):
    return W(T(S4, satirlar), "tip", "olcu", "L", SAB(yog), "agirlik_kg", ondalik)


# Sabit yoğunluklu, b sütunlu düzen: kod, tip, a, b, L
S5 = ["kod", "tip", "a", "b", "L"]


def B5(satirlar, yog, ondalik):
    return W(T(S5, satirlar), "tip", "a", "L", SAB(yog), "kg", ondalik, "b")


TUM = [["R", "round_bar", "10", "", "1000"], ["Q", "square_bar", "10", "", "1000"],
       ["D", "rect_bar", "20", "10", "1000"], ["P", "plate", "20", "10", "1000"],
       ["T", "round_tube", "20", "2", "1000"]]
SIFIR = [["Q", "square_bar", "100", "1000"], ["R", "round_bar", "100", "1000"], ["K", "square_bar", "1", "1"]]
SEKIZ = [["R", "round_bar", "1", "", "1", "1"], ["Q", "square_bar", "3", "", "7", "1.11"]]
POZ = [["L1", "plate", "0.00000001", "1000", "1000000", "1"], ["L2", "plate", "1000", "1000", "1000", "0.00000001"],
       ["L3", "round_tube", "0.00000003", "0.00000001", "1", "1"]]
KESIR = [["F1", "plate", "0.12345678", "1", "1000000", "1"], ["F2", "square_bar", "0.0001", "", "1000000",
                                                                "0.12345678"]]
YARI = [["Y1", "rect_bar", "5", "5", "100"], ["Y2", "rect_bar", "5", "5", "99.99999999"]]
BICIM = [["F1", "square_bar", "040", "0500", "7.850"], ["F2", "square_bar", "40.000", "500.0", "07.85"]]
BAGIMSIZ = [["P2", "", "round_tube", "60", "5", "1000"], ["P2", "abc", "round_tube", "60", "5", "1000"],
            ["P1", "-", "round_bar", "50", "", "200"]]
S6_YOG = ["kod", "tip", "a", "b", "L", "yog"]


def Y6(satirlar, ondalik):
    return W(T(S6_YOG, satirlar), "tip", "a", "L", SUT("yog"), "kg", ondalik, "b")


VEKTORLER = [
    {"id": "density-column", "case": "typical", "covers": ["density-column", "half-up-tie", "unused-b"],
     "oracle": "density-column", "input": O1(ORNEK1),
     "expected": SONUC(S6 + ["kg"], EK(ORNEK1, ["3.083", "6.782", "25.313"]))},
    {"id": "density-constant", "case": "typical", "covers": ["density-constant"], "oracle": "density-constant",
     "input": O2(ORNEK2), "expected": SONUC(S4 + ["agirlik_kg"], EK(ORNEK2, ["6.28", "2.47"]))},
    {"id": "all-shapes", "case": "typical", "covers": ["all-shapes"], "oracle": "all-shapes",
     "input": B5(TUM, "8", 4),
     "expected": SONUC(S5 + ["kg"], EK(TUM, ["0.6283", "0.8000", "1.6000", "1.6000", "0.9048"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "zero-after-rounding"],
     "oracle": "decimals-range", "input": O2(SIFIR, 0),
     "expected": SONUC(S4 + ["agirlik_kg"], EK(SIFIR, ["79", "62", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": Y6(SEKIZ, 8), "expected": SONUC(S6_YOG + ["kg"], EK(SEKIZ, ["0.00000079", "0.00006993"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2(ORNEK2, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2(ORNEK2, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2(ORNEK2, "2")},
    {"id": "positive-min", "case": "boundary", "covers": ["positive-values", "zero-after-rounding"],
     "oracle": "positive-values", "input": Y6(POZ, 8),
     "expected": SONUC(S6_YOG + ["kg"], EK(POZ, ["0.00001000", "0.00001000", "0.00000000"]))},
    {"id": "dim-a-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": O2([["S1", "square_bar", "40", "500"], ["S2", "round_bar", "0", "1000"]])},
    {"id": "length-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": O2([["S1", "square_bar", "40", "-0"]])},
    {"id": "density-constant-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": O2(ORNEK2, 2, "0")},
    {"id": "dim-b-negative", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": O1([["P1", "round_bar", "50", "", "200", "7.85"], ["P3", "plate", "1250", "-1", "2500", "2.70"]])},
    {"id": "tube-wall-near", "case": "boundary", "covers": ["tube-wall"], "oracle": "tube-wall",
     "input": B5([["T", "round_tube", "10", "4.99999999", "1000"]], "1", 8),
     "expected": SONUC(S5 + ["kg"], [["T", "round_tube", "10", "4.99999999", "1000", "0.07853982"]])},
    {"id": "tube-wall-equal", "case": "invalid", "covers": ["tube-wall"], "oracle": "sozlesme",
     "input": O1([ORNEK1[0], ["P2", "round_tube", "60", "30", "1000", "7.85"], ORNEK1[2]])},
    {"id": "tube-wall-over", "case": "invalid", "covers": ["tube-wall"], "oracle": "sozlesme",
     "input": B5([["T", "round_tube", "10", "6", "1000"]], "1", 8)},
    {"id": "unused-b-zero", "case": "invalid", "covers": ["unused-b"], "oracle": "sozlesme",
     "input": O1([["P1", "round_bar", "50", "0", "200", "7.85"]] + ORNEK1[1:])},
    {"id": "b-needed-no-column", "case": "invalid", "covers": ["unused-b"], "oracle": "sozlesme",
     "input": O2(ORNEK2 + [["S3", "plate", "100", "500"]])},
    {"id": "b-needed-empty", "case": "invalid", "covers": ["unused-b"], "oracle": "sozlesme",
     "input": B5([["D", "rect_bar", "20", "", "1000"]], "8", 4)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B5([["N1", "plate", N, "1", "1000000"], ["N2", "plate", N + ".4", "1", "1000000"]], "1", 0),
     "expected": SONUC(S5 + ["kg"], [["N1", "plate", N, "1", "1000000", N],
                                     ["N2", "plate", N + ".4", "1", "1000000", N]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B5([["N3", "plate", N + ".5", "1", "1000000"]], "1", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "zero-after-rounding"],
     "oracle": "fraction-digits-max", "input": Y6(KESIR, 8),
     "expected": SONUC(S6_YOG + ["kg"], EK(KESIR, ["0.12345678", "0.00000000"]))},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": Y6([["F1", "plate", "0.123456789", "1", "1000000", "1"]], 8)},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": O2(ORNEK2, 2, "7.850000001")},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B5([], "7.85", 2), "expected": SONUC(S5 + ["kg"], [])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B5([], "abc", 2)},
    {"id": "no-rows-unknown-b-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": W(T(S4, []), "tip", "olcu", "L", SAB("7.85"), "kg", 2, "b")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B5(YARI, "1", 3), "expected": SONUC(S5 + ["kg"], EK(YARI, ["0.003", "0.002"]))},
    {"id": "fixed-pi", "case": "edge", "covers": ["fixed-pi"], "oracle": "fixed-pi",
     "input": O2([["PI", "round_bar", "2", "10000000000000000000"]], 8, "1"),
     "expected": SONUC(S4 + ["agirlik_kg"],
                       [["PI", "round_bar", "2", "10000000000000000000", "31415926535897.93238460"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": W(T(["kod", "tip", "a", "L", "yog"], BICIM), "tip", "a", "L", SUT("yog"), "kg", 2),
     "expected": SONUC(["kod", "tip", "a", "L", "yog", "kg"], EK(BICIM, ["6.28", "6.28"]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": W(T(["parca", "not", "profil", "a", "b", "boy"], BAGIMSIZ), "profil", "a", "boy", SAB("7.85"), "kg",
                3, "b"),
     "expected": SONUC(["parca", "not", "profil", "a", "b", "boy", "kg"],
                       EK(BAGIMSIZ, ["6.782", "6.782", "3.083"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": W(T(["tip", "Boy", "boy", " "], [["square_bar", "999", "10", "1000"]]), "tip", "boy", " ", SAB("1"),
                "kg", 3),
     "expected": SONUC(["tip", "Boy", "boy", " ", "kg"], [["square_bar", "999", "10", "1000", "0.100"]])},
    # önkoşullar ve şema
    {"id": "shape-wrong-case", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["P1", "Round_bar", "50", "", "200", "7.85"]] + ORNEK1[1:])},
    {"id": "shape-not-listed", "case": "invalid", "oracle": "sozlesme",
     "input": B5([["K", "square_tube", "40", "3", "1000"]], "7.85", 2)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": W(T(S4, ORNEK2), "tip", "olcu", "L", SAB("7.85"), "kod", 2)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": W(T(S4, ORNEK2), "tip", "olcu", "olcu", SAB("7.85"), "kg", 2)},
    {"id": "density-constant-number", "case": "invalid", "oracle": "sozlesme",
     "input": W(T(S4, ORNEK2), "tip", "olcu", "L", {"constant": 7.85}, "kg", 2)},
    {"id": "density-both", "case": "invalid", "oracle": "sozlesme",
     "input": O1(ORNEK1) | {"density": {"column": "yog", "constant": "7.85"}}},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": O2([["S1", "square_bar", "40", "5e2"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O2(ORNEK2), "quantity_column": "adet"}},
]
