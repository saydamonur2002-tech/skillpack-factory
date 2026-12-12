from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "taylor-tool-life"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute tool life in minutes per row from cutting speed with the Taylor equation V*T^n = C, "
            "T = (C/V)^(1/n), on a fixed 50-digit decimal path, and append it rounded half-up as a new column.")
GOVDE = (
    "Her satırda kesme hızından Taylor takım ömrü denklemiyle (V·T^n = C) takım ömrünü dakika olarak hesaplar: "
    "T = (C / V)^(1/n), ve `output_column` adıyla tablonun sonuna ekler. Genişletilmiş Taylor denklemi kapsam "
    "dışıdır. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `speed_column`, `taylor_n` ve `taylor_c` (her biri tam olarak `{\"column\": ad}` ya da "
    "`{\"constant\": ondalık metin}`), `output_column`, `decimals` (0–8 JSON tam sayısı); hepsi zorunlu; başka "
    "alan yoktur.\n\n"
    "- Birimler: V ve C aynı hız biriminde; C 1 dakikalık ömrü veren hızdır; T dakikadır; birim dönüşümü yok.\n"
    "- Değerler: V > 0, C > 0, 0 < n ≤ 1; V > C serbesttir (T < 1). Sabitler satır olmasa da, sütun değerleri her "
    "satırda ayrı doğrulanır. Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; boş ya da boşluklu hücre "
    "geçersizdir.\n"
    "- Bağlayıcı hesap yolu: K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, "
    "traps=[InvalidOperation, DivisionByZero, Overflow])`; r = K.divide(C, V); l = K.ln(r); a = K.divide(l, n); "
    "T50 = K.exp(a); T = T50'nin `decimals` basamağına `half_up` yuvarlanmışı (kesin matematiksel değere değil "
    "T50'ye uygulanır).\n"
    "- Yuvarlanmış T ≥ 10^32 ya da adım 4'te `Overflow` → INVALID_INPUT. Alt taşma tuzak değildir: çok küçük T "
    "`0.00` gibi yazılır (`-0` yok). Her zaman tam `decimals` kesir basamağı; `decimals` satır olmasa da "
    "doğrulanır.\n\n"
    "Önkoşullar: adlar boş olmayan dizgiler, kırpma yok, harf duyarlı; `speed_column` ve `column` adları tabloda "
    "var ve birbirinden farklı; `output_column` tabloda yok; her satır başlık genişliğinde. Adı geçmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun "
    "adı eklenir.")
_PARAM = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "speed_column", "taylor_n", "taylor_c", "output_column", "decimals"],
    "description": "Tablo, hız sütunu, Taylor üssü n ve sabiti C (sütun ya da sabit), yeni sütun adı, kesir basamağı.",
    "properties": {
        "table": TABLO, "speed_column": SUTUN_ADI, "taylor_n": _PARAM, "taylor_c": _PARAM,
        "output_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-params", "constant-params", "mixed-sources"]
SINIRLAR = ["decimals-range", "exponent-range", "integer-digits-max", "no-rows", "positive-values"]
UCLAR = ["equal-decimal-forms", "half-up-tie", "irrational-exponent", "names-literal", "speed-above-c",
         "speed-equals-c", "t50-rounding", "underflow-to-zero"]
KAPSAM = {
    "constant-params": "n ve C sabit; V satırdan satıra değişir.",
    "column-params": "n ve C sütundan, satırdan satıra farklı; adı geçmeyen sütun denetlenmez.",
    "mixed-sources": "Biri sabit biri sütun: sabit n ile sütun C, sütun n ile sabit C.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT; satırsız tabloda 9 da "
                      "INVALID_INPUT.",
    "exponent-range": "n = 1 ve n = 0.00000001 geçerli; n = 1.00000001 ve n = 0 INVALID_INPUT.",
    "positive-values": "En küçük pozitif V `0.00000001` geçerli; V `0`, sabit C `-400`, sütunda C `0` "
                       "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı T geçerli; T = 10^32 ve `Overflow` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; sabitler, adlar ve `decimals` yine denetlenir.",
    "half-up-tie": "T50 tam yarıdaysa ya da yarının üstündeyse sıfırdan uzağa: 1.5625 → 1.563, 5.0625 → 5.063, "
                   "0.0625 → 0.063, 0.25 → 0.3, 2.5 → 3.",
    "t50-rounding": "Kesin değer 6.25 iken T50 = 6.2499…98 olduğundan `decimals` 1 ile `6.2` yazılır.",
    "speed-above-c": "V > C serbesttir; T < 1 dakika (0.0625, 0.25, 0.01).",
    "speed-equals-c": "V = C ise her n için T = 1.",
    "underflow-to-zero": "a çok negatifken exp alt taşar; T `0.00` yazılır, hata değildir.",
    "irrational-exponent": "1/n tam sayı değil: n = 0.3 ile 2^(10/3) = 10.0793683991… → 10.0794.",
    "equal-decimal-forms": "`0200`, `0.250`, `400.0`, `00.25`, `0400` gibi yazımlar sayısal değerle "
                           "hesaplanır; hücreler olduğu gibi kalır.",
    "names-literal": "Ad `\" \"` geçerli ve birebir aranır; `V` ile `v` farklı sütunlardır.",
}
ORNEK_GECERLI = "column-params"
ORNEK_GECERSIZ = "exponent-above-one"
OGRETI = ("Taylor denklemi V·T^n = C'den takım ömrü T = (C / V)^(1/n) bulunur: hız C'ye eşitse ömür 1 dakika, "
          "C'nin altındaysa daha uzun, üstündeyse daha kısadır. Hesap sözleşmedeki 50 basamaklı ondalık yoldan "
          "(bölme, ln, bölme, exp) gider ve `half_up` bu yolun sonucuna, T50'ye uygulanır; T50 kesin değerden son "
          "basamakta sapabildiği için tam yarı gibi görünen değer aşağı yuvarlanabilir.")
KAYNAK = ("Formül: F. W. Taylor, \"On the Art of Cutting Metals\", Transactions of the ASME, cilt 28, 1907 "
          "(kamu malı); T = (C / V)^(1/n). Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: 1/n tam sayı "
          "olan durumlarda (C / V)^k kesin kesir olarak, n = 0.3 durumunda bilinen ∛2 = 1.2599210498948731647… "
          "değerinden. Yuvarlamanın tam yarıda ya da sınırda olduğu satırlarda T50'nin hangi yanda kaldığı, yalnız "
          "aritmetik denetimi için Python `decimal` ile sözleşmedeki adımlar izlenerek denetlendi (beceri kodu "
          "değil); `t50-rounding` vektörünün beklentisi bu sözleşme yoluna dayanır ve `contract` kanıtı olarak "
          "işaretlidir. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. 1/n = k tam sayı olduğunda T = (C / V)^k kesin kesirdir; sonra `decimals` basamağından sonraki
kalan yarıyla karşılaştırılır, tam yarıda sıfırdan uzağa (`half_up`). Sözleşme `half_up`'ı T50'ye uyguladığı için
tam yarıya düşen ya da sınıra yakın satırlarda T50'nin yarının hangi yanında kaldığı ayrıca not edildi (T50 =
sözleşmedeki 50 anlamlı basamaklı değer).

Varsayımlar: yok; aşağıdaki her beklenti sözleşmenin açık bir maddesine dayanır. Sözleşmenin sessiz kaldığı
noktalar için vektör yazılmadı.

## constant-params
n 0.25 (k = 4), C 400, decimals 2. V 100: 4^4 = 256 → 256.00 (T50 255.99…99, 2. basamaktan sonra yukarı).
V 400: 1 → 1.00. V 800: 0.5^4 = 0.0625 → 3. basamak 2 → 0.06. V 250: 1.6^4 = 6.5536 → 6.55.
V 320: 1.25^4 = 2.44140625 → 2.44.

## column-params
decimals 3; tool sütunu denetlenmez. (V, n, C): (100, 0.5, 300): 3^2 = 9 → 9.000 (T50 8.99…991);
(150, 0.2, 300): 2^5 = 32 → 32.000; (90, 0.125, 180): 2^8 = 256 → 256.000; (200, 1, 350): 1.75 → 1.750.

## mixed-sources
Sabit n 0.5, sütun C, decimals 1: (120, 360): 3^2 = 9 → 9.0; (600, 300): 0.5^2 = 0.25 → tam yarı, T50
0.25000…0 → 0.3; (1000, 100): 0.1^2 = 0.01 → 0.0 (T50 0.0099…995, her iki yanda da 0.0).
Sütun n, sabit C 400, decimals 2: (200, 0.25): 2^4 = 16 → 16.00; (100, 0.5): 4^2 = 16 → 16.00;
(800, 1): 0.5 → 0.50.

## decimals-range
decimals 0: (200, 0.5, 300): 1.5^2 = 2.25 → 2; (100, 1, 250): 2.5 → tam yarı, T50 2.5000…0 → 3;
(300, 0.5, 100): (1/3)^2 = 0.111… → 0.
decimals 8: (300, 0.25, 400): (4/3)^4 = 256/81 = 3.16049382|716… → 3.16049383; (700, 1, 100): 1/7 =
0.14285714|2857… → 0.14285714.
decimals 9 ve -1 aralık dışı → INVALID_INPUT; satırsız tabloda decimals 9 → INVALID_INPUT.

## exponent-range
n = 1 sabit, C 350, decimals 2: V 200 → 1.75 → 1.75; V 700 → 0.5 → 0.50.
n = 0.00000001, V = C = 400: r = 1, ln 1 = 0, a = 0, T = 1 → 1.00.
n 1.00000001 (> 1) ve n 0 → INVALID_INPUT.

## positive-values
V 0.00000001, C 0.00000002, n 1: T = 2 → 2.00. V `0`, sabit C `-400`, ikinci satırda C `0` → INVALID_INPUT.

## integer-digits-max
n 0.5, V 1, C 9999999999999999 (10^16 − 1), decimals 0: T = (10^16 − 1)^2 = 10^32 − 2·10^16 + 1 =
99999999999999980000000000000001 (32 basamak; T50 …0000.999999999999999993 → yukarı aynı tam sayı).
C 10000000000000000 (10^16): T = 10^32 (33 basamak; T50 99…99.99…9926 de yuvarlamayla 10^32) → INVALID_INPUT.
n 0.00000001, V 1, C 10: a = ln 10 · 10^8 > 75 → Overflow → INVALID_INPUT.

## no-rows
columns [V], rows [], n 0.25, C 400 sabit → columns [V, T], rows []. Satırsızken sabit C `0`, bilinmeyen n
sütunu ve decimals 9 → INVALID_INPUT.

## half-up-tie
decimals 3, sütun n ve C: (80, 0.5, 100): 1.25^2 = 1.5625 → tam yarı, T50 1.5625000…0 → 1.563 (half_even
1.562 verirdi); (200, 0.25, 300): 1.5^4 = 5.0625 → T50 5.0625…01 → 5.063; (16, 1, 1): 1/16 = 0.0625 → T50
0.0625…01 → 0.063.

## t50-rounding
(100, 0.5, 250), decimals 1: kesin değer 2.5^2 = 6.25 tam yarıdır ve kesin değere `half_up` 6.3 verirdi; fakat
sözleşmenin bağlayıcı yolu T50 = 6.2499999999999999999999999999999999999999999999998 verir (ln 2.5 ve bölüm 50
basamağa yuvarlanmış) ve `half_up` T50'ye uygulanır → 6.2. Bu tek satırın beklentisi sözleşme yoluna dayanır
(Python `decimal` ile adımlar izlenerek denetlendi), bağımsız elle hesap değildir.

## speed-above-c
Bkz. constant-params (V 800 → 0.06) ve mixed-sources (V 600 → 0.3, V 1000 → 0.0).

## speed-equals-c
Bkz. constant-params (V 400 = C → 1.00) ve exponent-range (n 0.00000001, V = C → 1.00).

## underflow-to-zero
V 2, C 1, n 0.00000001, decimals 2: a = −ln 2 · 10^8 ≈ −69314718; e^a ≈ 10^-30102999, Emin = −999999'un çok
altında → alt taşma, T50 = 0 → 0.00.

## irrational-exponent
V 250, C 500, n 0.3, decimals 4: T = 2^(1/0.3) = 2^(10/3) = 8·∛2 = 8 × 1.2599210498948731647… =
10.0793683991589853… → 5. basamak 3 → 10.0794.

## equal-decimal-forms
decimals 2: (`0200`, `0.250`, `400.0`) ve (`200.00`, `00.25`, `0400`): 2^4 = 16 → 16.00. Hücreler olduğu gibi.

## names-literal
columns [V, v, " "]; speed_column `v`, taylor_c sütunu `" "`, sabit n 0.5. V sütunundaki `abc` denetlenmez.
(300 / 150)^2 = 4 → 4.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731


def TL(sutunlar, satirlar, n, c, ondalik, cikis="T", hiz="V"):
    return {"table": T(sutunlar, satirlar), "speed_column": hiz, "taylor_n": n, "taylor_c": c,
            "output_column": cikis, "decimals": ondalik}


VNC = ["V", "n", "C"]
VNC_T = VNC + ["T"]
KOL = lambda satirlar, ondalik: TL(VNC, satirlar, SUT("n"), SUT("C"), ondalik)  # noqa: E731
SABIT = [["100"], ["400"], ["800"], ["250"], ["320"]]
SUTUN = [["A", "100", "0.5", "300"], ["B", "150", "0.2", "300"], ["C", "90", "0.125", "180"],
         ["D", "200", "1", "350"]]
KARMA1 = [["120", "360"], ["600", "300"], ["1000", "100"]]
KARMA2 = [["200", "0.25"], ["100", "0.5"], ["800", "1"]]
D0 = [["200", "0.5", "300"], ["100", "1", "250"], ["300", "0.5", "100"]]
D8 = [["300", "0.25", "400"], ["700", "1", "100"]]
YARI = [["80", "0.5", "100"], ["200", "0.25", "300"], ["16", "1", "1"]]
BICIM = [["0200", "0.250", "400.0"], ["200.00", "00.25", "0400"]]
VEKTORLER = [
    {"id": "constant-params", "case": "typical", "covers": ["constant-params", "speed-above-c", "speed-equals-c"],
     "oracle": "constant-params", "input": TL(["V"], SABIT, SAB("0.25"), SAB("400"), 2),
     "expected": SONUC(["V", "T"], EK(SABIT, ["256.00", "1.00", "0.06", "6.55", "2.44"]))},
    {"id": "column-params", "case": "typical", "covers": ["column-params"], "oracle": "column-params",
     "input": TL(["tool"] + VNC, SUTUN, SUT("n"), SUT("C"), 3),
     "expected": SONUC(["tool"] + VNC_T, EK(SUTUN, ["9.000", "32.000", "256.000", "1.750"]))},
    {"id": "mixed-sources-constant-n", "case": "typical", "covers": ["half-up-tie", "mixed-sources", "speed-above-c"],
     "oracle": "mixed-sources", "input": TL(["V", "C"], KARMA1, SAB("0.5"), SUT("C"), 1),
     "expected": SONUC(["V", "C", "T"], EK(KARMA1, ["9.0", "0.3", "0.0"]))},
    {"id": "mixed-sources-constant-c", "case": "typical", "covers": ["mixed-sources"], "oracle": "mixed-sources",
     "input": TL(["V", "n"], KARMA2, SUT("n"), SAB("400"), 2),
     "expected": SONUC(["V", "n", "T"], EK(KARMA2, ["16.00", "16.00", "0.50"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": KOL(D0, 0), "expected": SONUC(VNC_T, EK(D0, ["2", "3", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": KOL(D8, 8), "expected": SONUC(VNC_T, EK(D8, ["3.16049383", "0.14285714"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": KOL([["200", "0.5", "300"]], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": KOL([["200", "0.5", "300"]], -1)},
    {"id": "exponent-one", "case": "boundary", "covers": ["exponent-range"], "oracle": "exponent-range",
     "input": TL(["V"], [["200"], ["700"]], SAB("1"), SAB("350"), 2),
     "expected": SONUC(["V", "T"], [["200", "1.75"], ["700", "0.50"]])},
    {"id": "exponent-tiny", "case": "boundary", "covers": ["exponent-range", "speed-equals-c"],
     "oracle": "exponent-range", "input": TL(["V"], [["400"]], SAB("0.00000001"), SAB("400"), 2),
     "expected": SONUC(["V", "T"], [["400", "1.00"]])},
    {"id": "exponent-above-one", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": TL(["V"], [["200"]], SAB("1.00000001"), SAB("400"), 2)},
    {"id": "exponent-zero-cell", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": KOL([["200", "0.5", "300"], ["200", "0", "300"]], 2)},
    {"id": "speed-min", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-values",
     "input": KOL([["0.00000001", "1", "0.00000002"]], 2),
     "expected": SONUC(VNC_T, [["0.00000001", "1", "0.00000002", "2.00"]])},
    {"id": "speed-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TL(["V"], [["200"], ["0"]], SAB("0.25"), SAB("400"), 2)},
    {"id": "c-constant-negative", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TL(["V"], [["200"]], SAB("0.25"), SAB("-400"), 2)},
    {"id": "c-cell-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": KOL([["200", "0.5", "300"], ["200", "0.5", "0"]], 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": TL(["V"], [["1"]], SAB("0.5"), SAB("9999999999999999"), 0),
     "expected": SONUC(["V", "T"], [["1", "99999999999999980000000000000001"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TL(["V"], [["1"]], SAB("0.5"), SAB("10000000000000000"), 0)},
    {"id": "exp-overflow", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TL(["V"], [["1"]], SAB("0.00000001"), SAB("10"), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": TL(["V"], [], SAB("0.25"), SAB("400"), 2), "expected": SONUC(["V", "T"], [])},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows", "positive-values"], "oracle": "sozlesme",
     "input": TL(["V"], [], SAB("0.25"), SAB("0"), 2)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": TL(["V", "C"], [], SUT("n"), SUT("C"), 2)},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": TL(["V"], [], SAB("0.25"), SAB("400"), 9)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": KOL(YARI, 3), "expected": SONUC(VNC_T, EK(YARI, ["1.563", "5.063", "0.063"]))},
    {"id": "t50-below-exact-tie", "case": "edge", "covers": ["t50-rounding"], "oracle": "sozlesme",
     "input": KOL([["100", "0.5", "250"]], 1), "expected": SONUC(VNC_T, [["100", "0.5", "250", "6.2"]])},
    {"id": "underflow-to-zero", "case": "edge", "covers": ["speed-above-c", "underflow-to-zero"],
     "oracle": "underflow-to-zero", "input": TL(["V"], [["2"]], SAB("0.00000001"), SAB("1"), 2),
     "expected": SONUC(["V", "T"], [["2", "0.00"]])},
    {"id": "irrational-exponent", "case": "edge", "covers": ["irrational-exponent"], "oracle": "irrational-exponent",
     "input": KOL([["250", "0.3", "500"]], 4), "expected": SONUC(VNC_T, [["250", "0.3", "500", "10.0794"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": KOL(BICIM, 2), "expected": SONUC(VNC_T, EK(BICIM, ["16.00", "16.00"]))},
    {"id": "names-literal", "case": "edge", "covers": ["names-literal"], "oracle": "names-literal",
     "input": TL(["V", "v", " "], [["abc", "150", "300"]], SAB("0.5"), SUT(" "), 2, hiz="v"),
     "expected": SONUC(["V", "v", " ", "T"], [["abc", "150", "300", "4.00"]])},
    # şema ve alanlar arası kurallar
    {"id": "param-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": TL(VNC, [["200", "0.25", "400"]], {"column": "n", "constant": "0.25"}, SUT("C"), 2)},
    {"id": "param-empty-object", "case": "invalid", "oracle": "sozlesme",
     "input": TL(VNC, [["200", "0.25", "400"]], SUT("n"), {}, 2)},
    {"id": "constant-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": TL(["V"], [["200"]], {"constant": 0.25}, SAB("400"), 2)},
    {"id": "constant-exponent-notation", "case": "invalid", "oracle": "sozlesme",
     "input": TL(["V"], [["200"]], SAB("0.25"), SAB("4e2"), 2)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": TL(["V", "n"], [["200", "0.5"]], SUT("n"), SUT("V"), 2)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": TL(VNC, [["200", "0.5", "300"]], SUT("n"), SUT("C"), 2, cikis="C")},
    {"id": "speed-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": TL(["V"], [["200"], [""]], SAB("0.25"), SAB("400"), 2)},
    {"id": "speed-cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": TL(["V"], [[" 200"]], SAB("0.25"), SAB("400"), 2)},
    {"id": "missing-taylor-c", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["V"], [["200"]]), "speed_column": "V", "taylor_n": SAB("0.25"), "output_column": "T",
               "decimals": 2}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**TL(["V"], [], SAB("0.25"), SAB("400"), 2), "feed": "0.2"}},
]
