from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "half-life"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the remaining amount N = N0 * (1/2)^(t/T_half) per row, and optionally the remaining percent, "
            "and append them as new columns of the shared table. Use it for radioactive decay and drug elimination.")
GOVDE = (
    "Her satırda başlangıç miktarı N0, yarı ömür T½ ve geçen süre t'den kalan miktarı N = N0·(1/2)^(t/T½) ile "
    "hesaplar ve sonucu (isteğe bağlı olarak kalan yüzdeyi de) yeni sütun olarak en sona ekler. Kaynak: U.S. NRC "
    "sözlüğündeki \"half-life (radiological)\" tanımı (üstel bozunma yasası); aynı tanım ilaç eliminasyonu için de "
    "kullanılır (birinci derece kinetik).\n\n"
    "Girdi: `table`, `initial_column`, `half_life_column`, `time_column`, `output_column`, `percent_column` "
    "(isteğe bağlı; yoksa yüzde sütunu yazılmaz) ve `decimals` (0–8 JSON tam sayısı; `\"2\"`, `true`, `null` "
    "geçersiz; satır olmasa da doğrulanır); başka alan yoktur.\n\n"
    "- Bir satır = bir hesap; satırlar bağımsızdır, yinelenen satırlar olduğu gibi işlenir.\n"
    "- T½ ile t aynı birimde verilir; beceri birim dönüşümü yapmaz. N, N0'ın birimindedir.\n"
    "- N0 > 0, T½ > 0, t ≥ 0 (t = 0 → N = N0); üçü de ondalık metindir.\n"
    "- Üç girdi sütun adı birbirinden farklıdır ve tabloda vardır; `output_column` ve (verilmişse) "
    "`percent_column` tabloda yoktur ve birbirinden farklıdır.\n"
    "- r = t/T½ kesin kesirdir. r ≥ 200: N = 0 ve yüzde = 0. r tam sayı (k < 200): N = N0 / 2^k ve yüzde = "
    "100 / 2^k kesin. r tam sayı değil: Decimal bağlamı C = Context(prec=50, ROUND_HALF_EVEN, Emin=-999999, "
    "Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow]) ile sırasıyla rd = C.divide(t, T½), "
    "ln2 = C.ln(2), x = C.multiply(rd, ln2), f = C.exp(C.minus(x)), N = C.multiply(N0, f), yüzde = "
    "C.multiply(100, f). `power`/`**`, `math` ve kayan nokta kullanılmaz.\n"
    "- Yüzde her zaman 100·N/N0'dır; yuvarlanmış N'den değil, kesin ya da 50 basamaklı değerden türetilir.\n"
    "- N ve yüzde ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) tek adımda "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır "
    "yazılmaz.\n"
    "- Sütun sırası: girdi sütunları, sonra `output_column`, sonra (verilmişse) `percent_column`; satır sırası "
    "değişmez. Adı geçmeyen sütunların hücreleri denetlenmez ve değişmeden kopyalanır. Satırsız tablo: yalnız "
    "yeni sütun adları eklenir.\n"
    "- Sütun adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpmasız); boş ad geçersiz, `\" \"` "
    "geçerli bir addır.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır). Boş, boşluklu, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "initial_column", "half_life_column", "time_column", "output_column", "decimals"],
    "description": "Tablo, N0, yarı ömür ve süre sütunlarının adları, yeni N sütunu, isteğe bağlı yüzde sütunu ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "initial_column": SUTUN_ADI, "half_life_column": SUTUN_ADI, "time_column": SUTUN_ADI,
        "output_column": SUTUN_ADI, "percent_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["integer-ratio", "non-integer-ratio", "percent-omitted"]
SINIRLAR = ["column-names", "decimals-range", "fraction-digits-max", "half-life-positive", "initial-positive",
            "integer-digits-max", "no-rows", "ratio-cap", "time-zero"]
UCLAR = ["decimal-forms", "exact-ratio", "half-up-tie", "percent-from-unrounded", "untouched-columns",
         "whitespace-names"]
KAPSAM = {
    "integer-ratio": "r = t/T½ tam sayı: N = N0/2^k kesin (100/4, 1/8, 500/16).",
    "non-integer-ratio": "r tam sayı değil: 50 basamaklı Decimal bağlam yolu (3/8.02, 3/2, 4/3, 1/2).",
    "percent-omitted": "`percent_column` verilmez: yalnız N sütunu eklenir.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"` ve satırsız tabloda 9 "
                      "INVALID_INPUT.",
    "ratio-cap": "r = 200 ve üstü (200, 233.33…, 10^40) hesapsız 0; hemen altı 199 (kesin yol) ve 199.5 (bağlam "
                 "yolu) da 8 basamakta 0.",
    "time-zero": "t = 0 ve t = -0 → N = N0, yüzde 100; t = 0.00000001 geçerli; t = -0.00000001 INVALID_INPUT.",
    "initial-positive": "N0 = 0.00000001 geçerli; N0 `0`, `-0` ve boş INVALID_INPUT.",
    "half-life-positive": "T½ = 0.00000001 geçerli; T½ `0` ve `-1` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı N0 (8 kesir basamağıyla da) geçerli; 33 tam basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli; t'de 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yüzde sütunu olsa da olmasa da yalnız yeni sütun adları eklenir.",
    "column-names": "Var olan `output_column` ya da `percent_column`, aynı iki yeni ad, aynı iki girdi adı, "
                    "tabloda olmayan ad INVALID_INPUT.",
    "half-up-tie": "Kesin yolda tam yarı sıfırdan uzağa: 0.125 → 0.13, 0.5 → 1, 12.5 → 13, 0.000000005 → "
                   "0.00000001.",
    "exact-ratio": "r kesin kesirle bulunur: 0.3/0.1 = 3 tam sayı (kesin yol, N = 1.00); 0.1/0.3 = 1/3 bağlam yolu.",
    "percent-from-unrounded": "Yüzde yuvarlanmış N'den değil: N0 3, N 0.375 → `0` ama yüzde `13`; N 0.75 → `1`, "
                              "yüzde `25`.",
    "decimal-forms": "`007`, `05.0`, `010.00`, `0100`, `002`, `-0.0` sayısal değerleriyle; hücreler olduğu gibi kalır.",
    "untouched-columns": "Adı geçmeyen sütunda `1e3`, boş, ` x` denetlenmez, kopyalanır; yinelenen satırlar ayrı "
                         "işlenir.",
    "whitespace-names": "`\" \"` girdi sütunu ve `\"  \"` çıkış sütunu geçerli ve ayrı adlardır; `\"N0 \"` "
                        "tablodaki `N0` ile eşleşmez.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "initial-zero"
OGRETI = ("Kalan oran (1/2)^(t/T½)'dir. Oran r = t/T½ önce kesin kesir olarak bulunur: r tam sayıysa sonuç "
          "N0/2^r kesin kesirdir, r ≥ 200 ise sonuç sıfır kabul edilir, aksi halde sözleşmedeki 50 basamaklı "
          "Decimal adımları sırasıyla uygulanır. Yüzde, yuvarlanmış N'den değil, aynı kesin ya da 50 basamaklı "
          "orandan türetilir. Her iki değer yalnız sonda bir kez `half_up` ile yuvarlanır.")
KAYNAK = ("Tanım: U.S. NRC sözlüğü, \"half-life (radiological)\" (ABD hükümeti metni, kamu malı); üstel bozunma "
          "yasası N = N0·(1/2)^(t/T½). Kesin yol beklenenleri elle (2'nin kuvvetine bölme) hesaplandı. Bağlam yolu "
          "değerleri sözleşmedeki Decimal adımlarının (prec 50) ayrı küçük bir aritmetik hesabıyla bulundu ve "
          "sözleşmedeki elle hesaplanmış örneklerle (I-131 ve 2^−1.5) karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Beceri koşusundan önce hesaplandı. Önce r = t/T½ kesin kesir olarak bulunur. r tam sayıysa N = N0/2^r ve
yüzde = 100/2^r elle (yarıya bölmeyle) kesin hesaplanır; r ≥ 200 ise ikisi de 0'dır; r tam sayı değilse
sözleşmedeki 50 basamaklı Decimal adımları (rd, ln2, x, f, N, yüzde) ayrı bir küçük aritmetik hesapla izlendi ve
50 basamaklı değerler aşağıya yazıldı. Yuvarlama: `decimals` basamağında half_up (tam yarıda sıfırdan uzağa).

Varsayımlar (sözleşme açıkça söylemiyor): yok; sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı.

## contract-example-1
Sözleşme örnek 1. A: r = 10/5 = 2 → 100/4 = 25 → `25.00`, yüzde `25.00`. B: r = 3 → 1/8 = 0.125 → `0.13`,
yüzde 12.5 → `12.50`.

## contract-example-2
Sözleşme örnek 2 (yüzde sütunu yok). I-131: f = 0.77160540909694536696830580052797928378333973224515,
N = 61.728432727755629357464464042238342702667178579612 → `61.7284`. X: r = 3/2,
f = 0.35355339059327376220042218105242451964241796884423, N = 88.388347648318440550105545263106129910604492211058
→ `88.3883`.

## drug-elimination
T½ 6 saat, N0 500 mg, decimals 3.
- t 24: r = 4 → 500/16 = 31.25 → `31.250`; 100/16 = 6.25 → `6.250`.
- t 8: r = 4/3 (bağlam): rd = 1.3333333333333333333333333333333333333333333333333,
  x = 0.92419624074659374588964282861090209076733351248032, f = 0.39685026299204986868792640981807706509787333197497,
  N = 198.42513149602493434396320490903853254893666598748 → `198.425`; yüzde 39.685026… → `39.685`.
- t 3: r = 1/2: f = 0.70710678118654752440084436210484903928483593768847,
  N = 353.55339059327376220042218105242451964241796884424 → `353.553`; yüzde 70.710678… → `70.711`.
- t 0: r = 0 → `500.000`, `100.000`.

## decimals-range
decimals 0: 100, T 1, t 1 → 50 → `50`, yüzde `50`; 1, 1, 1 → 0.5 → half_up → `1`, yüzde `50`. Nokta yazılmaz.
decimals 8: 1, 1, 27 → 1/2^27 = 0.000000007450580596923828125 → `0.00000001`; yüzde 0.0000007450580596923828125
→ `0.00000075`. 1, T 3, t 1 → r = 1/3: f = 0.79370052598409973737585281963615413019574666394993 → N `0.79370053`,
yüzde 79.370052598… → `79.37005260`.
decimals 9, -1, `"2"` ve satırsız tabloda 9 → INVALID_INPUT.

## ratio-cap
decimals 8. 5, 0.5, 100 → r = 200 → `0.00000000` ×2. 5, 0.5, 99.5 → r = 199 → 5/2^199 ≈ 6.2·10^−60 → `0.00000000`,
yüzde ≈ 1.2·10^−58 → `0.00000000`. 5, 0.5, 99.75 → r = 199.5 (bağlam): f = 8.80…·10^−61 → ikisi de
`0.00000000`. N0 = T = t sınırı: 32 dokuz / 0.00000001 → r ≈ 10^40 ≥ 200 → `0.00000000` (2^r hesaplanmaz).
7, 3, 700.00000001 → r = 233.33… (tam değil, ≥ 200) → `0.00000000`.

## time-zero
decimals 8. 12.5, 3, 0 → `12.50000000`, `100.00000000`. t = -0 sıfırdır → aynı. 100, 1, 0.00000001 → r = 10^−8
(bağlam): x = 6.9314718055994530941723212145817656807550013436026·10^−9,
f = 0.99999999306852821842319754623364145013307162538517, N = 99.999999306852821842319754623364145013307162538517
→ `99.99999931`; yüzde aynı → `99.99999931`. t = -0.00000001 → INVALID_INPUT.

## initial-positive
decimals 8. N0 0.00000001, t 0 → `0.00000001`, `100.00000000`. N0 0.00000001, T 1, t 1 → 0.000000005 → tam yarı →
`0.00000001`; yüzde `50.00000000`. N0 `0`, `-0`, boş → INVALID_INPUT.

## half-life-positive
decimals 2. T½ 0.00000001: t 0.00000001 → r = 1 → 1/2 → `0.50`, `50.00`; t 0.00000002 → r = 2 → `0.25`, `25.00`.
T½ `0`, `-1` → INVALID_INPUT.

## integer-digits-max
N0 = 99999999999999999999999999999999 (32 dokuz), T 1, t 0, decimals 0 → N aynı, yüzde `100`.
N0 = 99999999999999999999999999999999.99999999, T 2, t 1, decimals 8 → r = 1/2:
N = C.multiply(N0, f) = 70710678118654752440084436210484.903928476522701035 (50 anlamlı basamak) →
`70710678118654752440084436210484.90392848`; yüzde 70.710678118… → `70.71067812`.
33 basamaklı N0 → INVALID_INPUT.

## no-rows
Satırsız tablo [madde, N0, T, t]: yüzde sütunuyla → [madde, N0, T, t, N, yuzde], rows []; yüzde sütunu olmadan →
[madde, N0, T, t, N], rows [].

## exact-ratio
decimals 2. N0 8, T 0.1, t 0.3 → r = 3 kesin (kayan noktada 2.9999… olurdu) → 8/8 = 1 → `1.00`, yüzde 12.5 →
`12.50`. N0 8, T 0.3, t 0.1 → r = 1/3 (bağlam): N = 6.3496042078727978990068225570892330415659733115994 →
`6.35`, yüzde `79.37`.

## percent-from-unrounded
decimals 0. N0 3, T 1, t 3 → 0.375 → `0`; yüzde 12.5 → `13` (yuvarlanmış N'den 0 olurdu). N0 3, t 2 → 0.75 → `1`;
yüzde 25 → `25` (yuvarlanmış N'den 33 olurdu).

## decimal-forms
decimals 2. `007` / `05.0` / `010.00` → r = 2 → 7/4 = 1.75 → `1.75`, `25.00`. `0100` / `002` / `-0.0` → r = 0 →
`100.00`, `100.00`.

## untouched-columns
decimals 2. 64, 1.5, 3 → r = 2 → `16.00`, `25.00` (iki aynı satır, ikisi de). 10, 4, 1 → r = 1/4 (bağlam):
f = 0.84089641525371454303112547623321489504003426235679 → N `8.41`, yüzde `84.09`. `not` sütunu (`1e3`, boş,
` x`) aynen kalır.

## whitespace-names
decimals 1. Girdi sütunu `" "` (N0), çıkış `"  "`, yüzde `N`. 40, 2, 1 → r = 1/2:
N = 28.284271247461900976033774484193961571393437507539 → `28.3`, yüzde 70.71… → `70.7`. 40, 2, 4 → r = 2 → `10.0`,
`25.0`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def HL(satirlar, ondalik, yuzde="yuzde", sutunlar=None, n0="N0", yo="T", sure="t", cikti="N"):
    girdi = {"table": T(sutunlar or ["madde", "N0", "T", "t"], satirlar), "initial_column": n0,
             "half_life_column": yo, "time_column": sure, "output_column": cikti, "decimals": ondalik}
    if yuzde is not None:
        girdi["percent_column"] = yuzde
    return girdi


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


C4 = ["madde", "N0", "T", "t"]
CY = C4 + ["N", "yuzde"]
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N32 = "9" * 32
ILAC = [["a", "500", "6", "24"], ["b", "500", "6", "8"], ["c", "500", "6", "3"], ["d", "500", "6", "0"]]
D0 = [["a", "100", "1", "1"], ["b", "1", "1", "1"]]
D8 = [["a", "1", "1", "27"], ["b", "1", "3", "1"]]
CAP = [["a", "5", "0.5", "100"], ["b", "5", "0.5", "99.5"], ["c", "5", "0.5", "99.75"],
       ["d", N32, "0.00000001", N32], ["e", "7", "3", "700.00000001"]]
T0 = [["a", "12.5", "3", "0"], ["b", "12.5", "3", "-0"], ["c", "100", "1", "0.00000001"]]
N0MIN = [["a", "0.00000001", "1", "0"], ["b", "0.00000001", "1", "1"]]
TMIN = [["a", "1", "0.00000001", "0.00000001"], ["b", "1", "0.00000001", "0.00000002"]]
SIFIR8 = ["0.00000000", "0.00000000"]
TEK = lambda n0, yo, sure: [["a", n0, yo, sure]]  # noqa: E731
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["half-up-tie", "integer-ratio"],
     "oracle": "contract-example-1",
     "input": HL([["A", "100", "5", "10"], ["B", "1", "1", "3"]], 2, "kalan_yuzde", C4),
     "expected": SONUC(C4 + ["N", "kalan_yuzde"], [["A", "100", "5", "10", "25.00", "25.00"],
                                                    ["B", "1", "1", "3", "0.13", "12.50"]])},
    {"id": "contract-example-2", "case": "typical", "covers": ["non-integer-ratio", "percent-omitted"],
     "oracle": "contract-example-2",
     "input": HL([["I-131", "80", "8.02", "3"], ["X", "250", "6", "9"]], 4, None, ["izotop", "N0", "T", "t"]),
     "expected": SONUC(["izotop", "N0", "T", "t", "N"], [["I-131", "80", "8.02", "3", "61.7284"],
                                                         ["X", "250", "6", "9", "88.3883"]])},
    {"id": "drug-elimination", "case": "typical", "covers": ["integer-ratio", "non-integer-ratio", "time-zero"],
     "oracle": "drug-elimination", "input": HL(ILAC, 3),
     "expected": SONUC(CY, EK(ILAC, [("31.250", "6.250"), ("198.425", "39.685"), ("353.553", "70.711"),
                                     ("500.000", "100.000")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": HL(D0, 0),
     "expected": SONUC(CY, EK(D0, [("50", "50"), ("1", "50")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": HL(D8, 8),
     "expected": SONUC(CY, EK(D8, [("0.00000001", "0.00000075"), ("0.79370053", "79.37005260")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "1"), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "1"), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "1"), "2")},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": HL([], 9)},
    {"id": "ratio-cap", "case": "boundary", "covers": ["integer-digits-max", "ratio-cap"], "oracle": "ratio-cap",
     "input": HL(CAP, 8), "expected": SONUC(CY, EK(CAP, [SIFIR8] * 5))},
    {"id": "time-zero", "case": "boundary", "covers": ["non-integer-ratio", "time-zero"], "oracle": "time-zero",
     "input": HL(T0, 8),
     "expected": SONUC(CY, EK(T0, [("12.50000000", "100.00000000"), ("12.50000000", "100.00000000"),
                                   ("99.99999931", "99.99999931")]))},
    {"id": "time-negative-min", "case": "invalid", "covers": ["time-zero"], "oracle": "sozlesme",
     "input": HL([["a", "1", "1", "1"], ["b", "1", "1", "-0.00000001"]], 2)},
    {"id": "initial-min", "case": "boundary", "covers": ["half-up-tie", "initial-positive"],
     "oracle": "initial-positive", "input": HL(N0MIN, 8),
     "expected": SONUC(CY, EK(N0MIN, [("0.00000001", "100.00000000"), ("0.00000001", "50.00000000")]))},
    {"id": "initial-zero", "case": "invalid", "covers": ["initial-positive"], "oracle": "sozlesme",
     "input": HL([["a", "10", "1", "1"], ["b", "0", "1", "1"]], 2)},
    {"id": "initial-negative-zero", "case": "invalid", "covers": ["initial-positive"], "oracle": "sozlesme",
     "input": HL(TEK("-0", "1", "1"), 2)},
    {"id": "initial-empty", "case": "invalid", "covers": ["initial-positive"], "oracle": "sozlesme",
     "input": HL(TEK("", "1", "1"), 2)},
    {"id": "half-life-min", "case": "boundary", "covers": ["half-life-positive"], "oracle": "half-life-positive",
     "input": HL(TMIN, 2), "expected": SONUC(CY, EK(TMIN, [("0.50", "50.00"), ("0.25", "25.00")]))},
    {"id": "half-life-zero", "case": "invalid", "covers": ["half-life-positive"], "oracle": "sozlesme",
     "input": HL(TEK("1", "0", "1"), 2)},
    {"id": "half-life-negative", "case": "invalid", "covers": ["half-life-positive"], "oracle": "sozlesme",
     "input": HL(TEK("1", "-1", "1"), 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "percent-omitted"],
     "oracle": "integer-digits-max", "input": HL(TEK(N32, "1", "0"), 0, None),
     "expected": SONUC(C4 + ["N"], [["a", N32, "1", "0", N32]])},
    {"id": "integer-digits-max-context", "case": "boundary",
     "covers": ["fraction-digits-max", "integer-digits-max", "non-integer-ratio"], "oracle": "integer-digits-max",
     "input": HL(TEK(N32 + ".99999999", "2", "1"), 8),
     "expected": SONUC(CY, [["a", N32 + ".99999999", "2", "1", "70710678118654752440084436210484.90392848",
                             "70.71067812"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": HL(TEK("1" + "0" * 32, "1", "0"), 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "0.000000001"), 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": HL([], 2), "expected": SONUC(CY, [])},
    {"id": "no-rows-without-percent", "case": "boundary", "covers": ["no-rows", "percent-omitted"],
     "oracle": "no-rows", "input": HL([], 2, None), "expected": SONUC(C4 + ["N"], [])},
    {"id": "output-exists", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "1"), 2, "yuzde", cikti="madde")},
    {"id": "percent-exists", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "1"), 2, "t")},
    {"id": "output-equals-percent", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "1"), 2, "N")},
    {"id": "initial-equals-time", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": HL(TEK("1", "1", "1"), 2, sure="N0")},
    # uçlar
    {"id": "exact-ratio", "case": "edge", "covers": ["exact-ratio"], "oracle": "exact-ratio",
     "input": HL([["a", "8", "0.1", "0.3"], ["b", "8", "0.3", "0.1"]], 2),
     "expected": SONUC(CY, [["a", "8", "0.1", "0.3", "1.00", "12.50"], ["b", "8", "0.3", "0.1", "6.35", "79.37"]])},
    {"id": "percent-from-unrounded", "case": "edge", "covers": ["percent-from-unrounded"],
     "oracle": "percent-from-unrounded", "input": HL([["a", "3", "1", "3"], ["b", "3", "1", "2"]], 0),
     "expected": SONUC(CY, [["a", "3", "1", "3", "0", "13"], ["b", "3", "1", "2", "1", "25"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": HL([["a", "007", "05.0", "010.00"], ["b", "0100", "002", "-0.0"]], 2),
     "expected": SONUC(CY, [["a", "007", "05.0", "010.00", "1.75", "25.00"],
                            ["b", "0100", "002", "-0.0", "100.00", "100.00"]])},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": HL([["A", "64", "1.5", "3", "1e3"], ["A", "64", "1.5", "3", "1e3"], ["B", "10", "4", "1", ""],
                  ["C", "64", "1.5", "3", " x"]], 2, "yuzde", ["kod", "N0", "T", "t", "not"]),
     "expected": SONUC(["kod", "N0", "T", "t", "not", "N", "yuzde"],
                       [["A", "64", "1.5", "3", "1e3", "16.00", "25.00"], ["A", "64", "1.5", "3", "1e3", "16.00",
                                                                           "25.00"],
                        ["B", "10", "4", "1", "", "8.41", "84.09"], ["C", "64", "1.5", "3", " x", "16.00", "25.00"]])},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": HL([["40", "2", "1"], ["40", "2", "4"]], 1, "N", [" ", "T", "t"], n0=" ", cikti="  "),
     "expected": SONUC([" ", "T", "t", "  ", "N"], [["40", "2", "1", "28.3", "70.7"], ["40", "2", "4", "10.0",
                                                                                         "25.0"]])},
    {"id": "unknown-column-trailing-space", "case": "invalid", "covers": ["column-names", "whitespace-names"],
     "oracle": "sozlesme", "input": HL(TEK("1", "1", "1"), 2, n0="N0 ")},
    # biçim ve şema
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme", "input": HL(TEK(" 5", "1", "1"), 2)},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": HL(TEK("5", "1e3", "1"), 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": HL([["a", "1", "1", "1"], ["b", "1", "1"]], 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**HL(TEK("1", "1", "1"), 2), "unit": "h"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in HL(TEK("1", "1", "1"), 2).items() if k != "time_column"}},
]
