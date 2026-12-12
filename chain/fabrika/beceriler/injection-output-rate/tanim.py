from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "injection-output-rate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Sum injection molding phase times into the cycle time and compute hourly output from cycle time and "
            "cavity count, exactly, appending both as new columns of the shared table. Use it for press capacity.")
GOVDE = (
    "Her satırda enjeksiyon kalıplama çevrim süresini (faz sürelerinin toplamı, saniye) ve bu çevrim süresi ile göz "
    "sayısından saatlik çıktıyı (adet/saat) hesaplar; iki yeni sütunu `cycle_column`, sonra `rate_column` adıyla "
    "tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `time_columns` (faz sütunlarının listesi; çevrim doğrudan verilmişse tek öğe), `cavities` "
    "(`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir alan), `cycle_column`, "
    "`rate_column`, `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka alan yok.\n\n"
    "- Faz süreleri saniyedir; ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır), "
    "her biri ≥ 0. Satırın faz toplamı > 0 olmalıdır.\n"
    "- Göz sayısı tam sayı değerli (`4.0` = 4, `4.5` geçersiz) ve > 0; sabit satır olmasa da doğrulanır.\n"
    "- Çevrim süresi C = fazların kesin toplamı; yuvarlanmaz, en kısa biçimde yazılır (`32.00` → `32`, "
    "`18.250` → `18.25`).\n"
    "- Saatlik çıktı R = 3600 × göz / C, kesin hesaplanır ve bir kez `decimals` kesir basamağına `half_up` (tam "
    "yarıda sıfırdan uzağa) yuvarlanır; her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta "
    "yok). Tam parça sayısına aşağı yuvarlama yapılmaz; sıfıra yuvarlanan R geçerlidir.\n"
    "- C ya da yuvarlanmış R ≥ 10^32 ise girdi geçersizdir.\n\n"
    "Önkoşullar: `time_columns` en az bir öğe, öğeler farklı; faz sütunları ve göz sütunu tabloda var ve birbirinden "
    "farklı; `cycle_column` ile `rate_column` tabloda yok ve birbirinden farklı. Adlar kırpılmaz, harf duyarlıdır. "
    "Adı geçmeyen sütunlar denetlenmez. Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir. Verim, fire, duruş, birim dönüşümü ve faz "
    "örtüşmesi kapsam dışıdır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "time_columns", "cavities", "cycle_column", "rate_column", "decimals"],
    "description": "Tablo, faz süresi sütunları, göz sayısı (sütun ya da sabit), iki yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO,
        "time_columns": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
        "cavities": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "cycle_column": SUTUN_ADI, "rate_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["direct-cycle", "per-cavity-rate", "phased-cycle"]
SINIRLAR = ["cavities-integer", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "zero-phase-total"]
UCLAR = ["exact-names", "half-up-tie", "not-a-tie", "repeated-rows", "rounds-to-zero", "shortest-cycle-form"]
KAPSAM = {
    "phased-cycle": "007-02: dört faz sütunu (doldurma, ütüleme, soğuma, açma) toplanır, sabit göz 4, `decimals` 1; "
                    "adı geçmeyen `note` sütunundaki `abc` ve boş hücre denetlenmez.",
    "direct-cycle": "007-01: çevrim süresi tek sütunda (`time_columns` tek öğe), göz sayısı satırdan satıra değişen "
                    "sütundan, `decimals` 0.",
    "per-cavity-rate": "Göz başına saatlik çıktı: `{\"constant\":\"1\"}`, tek çevrim sütunu, `decimals` 2.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1 ve `\"1\"` metni INVALID_INPUT.",
    "zero-phase-total": "`0` ve `-0` faz serbest; en küçük pozitif toplam `0.00000001` geçerli; bütün fazları sıfır "
                        "(`0`, `0.000`, `-0`) satır ve `-0.00000001` faz INVALID_INPUT.",
    "cavities-integer": "Göz `1`, `4.0`, `4.00000000`, `08` geçerli; `0`, `4.00000001` (sütunda) INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı C ve R geçerli; C = 10^32 ve yuvarlamayla 10^32'ye çıkan R "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı faz kesin toplanır; 9 kesir basamaklı faz INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; sabit göz `0`, `decimals` 9 ve tabloda var olan "
               "`cycle_column` satır olmasa da INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 112.5 → 113, 2.5 → 3, 0.5 → 1, 12.5 → 13, 5.625 → 5.63, 3.125 → 3.13.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan R en yakına: 112.4999999648… → 112, 112.5000000351… → 113.",
    "rounds-to-zero": "Çok uzun çevrimde R sıfıra yuvarlanır ve `0` yazılır (0.036, 0.4999…); 0.5 tam yarı `1`.",
    "shortest-cycle-form": "C en kısa biçimde: `007.50`+`2.50` → `10`, `18.250` → `18.25`, `0.10`+`0.20` → `0.3`; "
                           "faz hücreleri olduğu gibi kalır.",
    "exact-names": "`Fill` ile `fill` farklı; yalnız boşluk adı `\" \"` birebir aranır; adı geçmeyen `fill` "
                   "sütunundaki `abc` denetlenmez.",
    "repeated-rows": "Aynı kalıp adı birden çok satırda; satırlar bağımsız hesaplanır.",
}
ORNEK_GECERLI = "phased-cycle"
ORNEK_GECERSIZ = "zero-phase-total"
OGRETI = ("Çevrim süresi bir kalıp açma-kapama döngüsündeki faz sürelerinin kesin toplamıdır ve yuvarlanmaz. Her "
          "çevrimde göz sayısı kadar parça çıktığından saatlik çıktı 3600 × göz / çevrim süresidir; kesin kesir olarak "
          "hesaplanır ve yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Toplamı sıfır olan çevrim ya da tam "
          "sayı olmayan göz sayısı, tek bir satırda bile olsa, bütün girdiyi geçersiz kılar.")
KAYNAK = ("Çevrim tanımı: enjeksiyon kalıplamanın kamuya açık çevrim tanımı (çevrim süresi faz sürelerinin "
          "toplamıdır, her çevrimde göz sayısı kadar parça çıkar); saat = 3600 s (SI, NIST SP 811, kamu malı). "
          "Beklenen sonuçlar beceri koşusundan önce, beceri kodu görülmeden elle hesaplandı (toplama, uzun bölme, "
          "yarım karşılaştırması); yalnız aritmetik denetimi için `fractions.Fraction` ile kesin toplam ve kesin "
          "bölüm ayrıca hesaplandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: C = faz değerlerinin kesin toplamı (en kısa biçimde yazılır), R = 3600 × göz / C kesin kesir;
`decimals` basamağından sonra kalan kısım yarıyla karşılaştırılır, yarı ya da üstüyse yukarı (half_up, R > 0).
Beceri kodu görülmedi ve çalıştırılmadı; aritmetik ayrıca `fractions.Fraction` ile denetlendi.

Varsayımlar (sözleşmenin açık maddelerinden okunan):
- "En kısa biçim" konumlu ondalık yazımdır: baştaki sıfırlar (`007.50` → toplam 10) ve sondaki kesir sıfırları
  yazılmaz; tam kısımdaki sondaki sıfırlar korunur (10^31 → `10000000000000000000000000000000`), üs gösterimi
  yoktur (`0.00000001`).
- 32 tam basamak sınırı C için kesin toplama, R için yuvarlanmış değere uygulanır (sözleşmede açık).

## phased-cycle
time_columns [fill, pack, cool, open], göz sabit 4, decimals 1.
P1: 1.2 + 3.5 + 12.8 + 4.5 = 22 → `22`; R = 14400 / 22 = 654.5454… → `654.5`.
P2: 0.85 + 2 + 9.4 + 3.75 = 16 → `16`; R = 14400 / 16 = 900 → `900.0`.
P3: 1.05 + 4.25 + 18 + 5.2 = 28.5 → `28.5`; R = 14400 / 28.5 = 505.2631… → `505.3`.
`note` hücreleri (``, `abc`, `x y`) denetlenmez ve aynen kalır.

## direct-cycle
time_columns [cycle], göz sütunu cav, decimals 0.
K1: C `32.00` → `32`; R = 3600 / 32 = 112.5 → tam yarı → `113`.
K2: göz `8.0` = 8; C `24.5`; R = 28800 / 24.5 = 1175.5102… → `1176`.
K3: C `45`, göz 16; R = 57600 / 45 = 1280 → `1280`.
K4: C `12`, göz 2; R = 7200 / 12 = 600 → `600`.

## per-cavity-rate
göz sabit 1, decimals 2. 30 → 3600/30 = 120 → `120.00`; 7 → 514.2857… → `514.29`; 0.9 → 4000 → `4000.00`.

## decimals-range
decimals 8, göz 1: C 7 → 3600/7 = 514.28571428|57… → `514.28571429`; C 3 → 1200 → `1200.00000000`.
decimals 0 için direct-cycle ve half-up-tie (nokta yazılmaz). decimals 9, -1, `"1"` → INVALID_INPUT.

## zero-phase-total
Fazlar [a, b, c], göz 1, decimals 0.
Z1: 0 + 0 + 0.00000001 = 0.00000001 → `0.00000001`; R = 3600 / 10^-8 = 360000000000 → `360000000000`.
Z2: -0 + 5 + 0 = 5 → `5`; R = 720 → `720`.
Bütün fazları `0`, `0.000`, `-0` olan satır (C = 0) → INVALID_INPUT. Faz `-0.00000001` (< 0) → INVALID_INPUT.

## cavities-integer
C 20 (tek sütun), göz sütunu, decimals 0: göz `1` → 180; `4.0` → 720; `4.00000000` → 720; `08` = 8 → 1440.
Göz `0` (> 0 değil) ve `4.00000001` (tam sayı değil) → INVALID_INPUT.

## integer-digits-max
Fazlar [a, b], göz 1, decimals 8.
I1: 99999999999999999999999999999999.99999999 + 0 → C aynen (32 tam basamak); R = 3600 / C ≈ 3.6·10^-29 →
`0.00000000`.
I2: 5·10^30 + 5·10^30 (`5000000000000000000000000000000.000`) = 10^31 → `10000000000000000000000000000000`
(tam kısımdaki sıfırlar kalır); R = 3.6·10^-28 → `0.00000000`.
99999999999999999999999999999999.99999999 + 0.00000001 = 10^32 → 33 tam basamak → INVALID_INPUT.
R tarafı, tek faz, göz sütunu, decimals 0:
R1: C 3600, göz 10^32 − 1 → R = 10^32 − 1 → `99999999999999999999999999999999`.
R2: C 805, göz 22361111111111111111111111111110 → göz × 720 / 161; 22361111111111111111111111111111 × 720 =
16099999999999999999999999999999920 = 161·10^32 − 80, bir eksik göz için 720 daha az: R = 10^32 − 800/161 =
10^32 − 4.9689… → `99999999999999999999999999999995`.
Göz 22361111111111111111111111111111 → R = 10^32 − 80/161 = 10^32 − 0.4968… (kesin < 10^32) → half_up →
10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
8 kesir basamağı zero-phase-total ve not-a-tie vektörlerinde kesin toplanır. Faz `0.123456789` → INVALID_INPUT.

## no-rows
Satırsız, sabit göz 4 ya da göz sütunu → iki sütun adı eklenir, rows []. Satırsızken sabit `0`, decimals 9,
tabloda var olan cycle_column → INVALID_INPUT.

## half-up-tie
Göz 1, decimals 0: 3600/32 = 112.5 → `113`; 3600/1440 = 2.5 → `3`; 3600/7200 = 0.5 → `1`; 3600/288 = 12.5 → `13`
(half_even 112, 2, 0, 12 verirdi).
decimals 2: 3600/640 = 5.625 → `5.63`; 3600/1152 = 3.125 → `3.13`.

## not-a-tie
Göz 1, decimals 0: 3600/32.00000001 = 112.49999996484… → `112`; 3600/31.99999999 = 112.50000003515… → `113`.

## rounds-to-zero
Göz 1, decimals 0: 3600/100000 = 0.036 → `0`; 3600/7201 = 0.49993… → `0`; 3600/7200 = 0.5 → `1`.

## shortest-cycle-form
Fazlar [a, b], göz 1, decimals 0: `007.50` + `2.50` = 10 → C `10`, R 360; `18.250` + `0` = 18.25 → `18.25`,
R = 197.26… → `197`; `0.10` + `0.20` = 0.3 → `0.3`, R 12000; `-0` + `000.5` = 0.5 → `0.5`, R 7200.

## exact-names
Sütunlar [fill, Fill, " ", cav]; time_columns [Fill, " "], göz sütunu cav; cycle_column `FILL`, rate_column
`fill ` (sonda boşluk; tabloda yok). fill hücresi `abc` denetlenmez. C = 10 + 2 = 12, R = 2 × 3600 / 12 = 600.

## repeated-rows
M1 üç kez: C 20 göz 1 → 180; C 20 göz 2 → 360; C 30 göz 2 → 240. decimals 0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad="cav": {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def B(tablo, fazlar, goz, ondalik, cevrim="C", hiz="R"):
    return {"table": tablo, "time_columns": fazlar, "cavities": goz, "cycle_column": cevrim, "rate_column": hiz,
            "decimals": ondalik}


N = "9" * 32
FAZ4 = ["part", "fill", "pack", "cool", "open", "note"]
FAZLI = [["P1", "1.2", "3.5", "12.8", "4.5", ""], ["P2", "0.85", "2", "9.4", "3.75", "abc"],
         ["P3", "1.05", "4.25", "18", "5.2", "x y"]]
DOGRUDAN = [["K1", "32.00", "1"], ["K2", "24.5", "8.0"], ["K3", "45", "16"], ["K4", "12", "2"]]
TEK = ["mold", "cycle"]
TEKG = ["mold", "cycle", "cav"]
ABC = ["a", "b", "c"]
AB = ["a", "b"]
SIFIR = [["0", "0", "0.00000001"], ["-0", "5", "0"]]
GOZLER = [["G1", "20", "1"], ["G2", "20", "4.0"], ["G3", "20", "4.00000000"], ["G4", "20", "08"]]
BUYUK_C = [[N + ".99999999", "0"], ["5" + "0" * 30, "5" + "0" * 30 + ".000"]]
BUYUK_R = [["R1", "3600", N], ["R2", "805", "22361111111111111111111111111110"]]
YARI0 = [["Y1", "32"], ["Y2", "1440"], ["Y3", "7200"], ["Y4", "288"]]
YARI2 = [["Y5", "640"], ["Y6", "1152"]]
KISA = [["007.50", "2.50"], ["18.250", "0"], ["0.10", "0.20"], ["-0", "000.5"]]
TEKRAR = [["M1", "20", "1"], ["M1", "20", "2"], ["M1", "30", "2"]]
VEKTORLER = [
    {"id": "phased-cycle", "case": "typical", "covers": ["phased-cycle"], "oracle": "phased-cycle",
     "input": B(T(FAZ4, FAZLI), ["fill", "pack", "cool", "open"], SAB("4"), 1, "cycle_s", "pcs_h"),
     "expected": SONUC(FAZ4 + ["cycle_s", "pcs_h"],
                       EK(FAZLI, [("22", "654.5"), ("16", "900.0"), ("28.5", "505.3")]))},
    {"id": "direct-cycle", "case": "typical", "covers": ["direct-cycle"], "oracle": "direct-cycle",
     "input": B(T(["mold", "cycle", "cav"], DOGRUDAN), ["cycle"], SUT(), 0),
     "expected": SONUC(["mold", "cycle", "cav", "C", "R"],
                       EK(DOGRUDAN, [("32", "113"), ("24.5", "1176"), ("45", "1280"), ("12", "600")]))},
    {"id": "per-cavity-rate", "case": "typical", "covers": ["per-cavity-rate"], "oracle": "per-cavity-rate",
     "input": B(T(["cycle_s"], [["30"], ["7"], ["0.9"]]), ["cycle_s"], SAB("1"), 2, "C", "pcs_h_cavity"),
     "expected": SONUC(["cycle_s", "C", "pcs_h_cavity"],
                       [["30", "30", "120.00"], ["7", "7", "514.29"], ["0.9", "0.9", "4000.00"]])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(TEK, [["D1", "7"], ["D2", "3"]]), ["cycle"], SAB("1"), 8),
     "expected": SONUC(TEK + ["C", "R"], [["D1", "7", "7", "514.28571429"], ["D2", "3", "3", "1200.00000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(TEK, [["D1", "7"]]), ["cycle"], SAB("1"), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(TEK, [["D1", "7"]]), ["cycle"], SAB("1"), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(TEK, [["D1", "7"]]), ["cycle"], SAB("1"), "1")},
    {"id": "zero-phase-minimum", "case": "boundary", "covers": ["fraction-digits-max", "zero-phase-total"],
     "oracle": "zero-phase-total",
     "input": B(T(ABC, SIFIR), ABC, SAB("1"), 0),
     "expected": SONUC(ABC + ["C", "R"], EK(SIFIR, [("0.00000001", "360000000000"), ("5", "720")]))},
    {"id": "zero-phase-total", "case": "invalid", "covers": ["zero-phase-total"], "oracle": "sozlesme",
     "input": B(T(ABC, [["1", "2", "3"], ["0", "0.000", "-0"]]), ABC, SAB("1"), 0)},
    {"id": "negative-phase", "case": "invalid", "covers": ["zero-phase-total"], "oracle": "sozlesme",
     "input": B(T(ABC, [["1", "-0.00000001", "3"]]), ABC, SAB("1"), 0)},
    {"id": "cavities-integer-forms", "case": "boundary", "covers": ["cavities-integer"], "oracle": "cavities-integer",
     "input": B(T(TEKG, GOZLER), ["cycle"], SUT(), 0),
     "expected": SONUC(TEKG + ["C", "R"], EK(GOZLER, [("20", "180"), ("20", "720"), ("20", "720"), ("20", "1440")]))},
    {"id": "cavities-zero-cell", "case": "invalid", "covers": ["cavities-integer"], "oracle": "sozlesme",
     "input": B(T(TEKG, [["G1", "20", "2"], ["G2", "20", "0"]]), ["cycle"], SUT(), 0)},
    {"id": "cavities-fraction-cell", "case": "invalid", "covers": ["cavities-integer"], "oracle": "sozlesme",
     "input": B(T(TEKG, [["G1", "20", "4.00000001"]]), ["cycle"], SUT(), 0)},
    {"id": "integer-digits-cycle", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B(T(AB, BUYUK_C), AB, SAB("1"), 8),
     "expected": SONUC(AB + ["C", "R"], EK(BUYUK_C, [(N + ".99999999", "0.00000000"),
                                                    ("1" + "0" * 31, "0.00000000")]))},
    {"id": "cycle-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(AB, [[N + ".99999999", "0.00000001"]]), AB, SAB("1"), 8)},
    {"id": "integer-digits-rate", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B(T(TEKG, BUYUK_R), ["cycle"], SUT(), 0),
     "expected": SONUC(TEKG + ["C", "R"], EK(BUYUK_R, [("3600", N), ("805", "9" * 31 + "5")]))},
    {"id": "rate-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(TEKG, [["R3", "805", "22361111111111111111111111111111"]]), ["cycle"], SUT(), 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(AB, [["1", "0.123456789"]]), AB, SAB("1"), 2)},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(FAZ4, []), ["fill", "pack", "cool", "open"], SAB("4"), 1, "cycle_s", "pcs_h"),
     "expected": SONUC(FAZ4 + ["cycle_s", "pcs_h"], [])},
    {"id": "no-rows-column", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(TEKG, []), ["cycle"], SUT(), 0), "expected": SONUC(TEKG + ["C", "R"], [])},
    {"id": "no-rows-zero-constant", "case": "invalid", "covers": ["cavities-integer", "no-rows"],
     "oracle": "sozlesme", "input": B(T(TEK, []), ["cycle"], SAB("0"), 0)},
    {"id": "no-rows-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(TEK, []), ["cycle"], SAB("1"), 9)},
    {"id": "no-rows-cycle-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(TEK, []), ["cycle"], SAB("1"), 0, "mold")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(TEK, YARI0), ["cycle"], SAB("1"), 0),
     "expected": SONUC(TEK + ["C", "R"], EK(YARI0, [("32", "113"), ("1440", "3"), ("7200", "1"), ("288", "13")]))},
    {"id": "half-up-tie-two-decimals", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(TEK, YARI2), ["cycle"], SAB("1"), 2),
     "expected": SONUC(TEK + ["C", "R"], EK(YARI2, [("640", "5.63"), ("1152", "3.13")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["fraction-digits-max", "not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(TEK, [["N1", "32.00000001"], ["N2", "31.99999999"]]), ["cycle"], SAB("1"), 0),
     "expected": SONUC(TEK + ["C", "R"], [["N1", "32.00000001", "32.00000001", "112"],
                                         ["N2", "31.99999999", "31.99999999", "113"]])},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": B(T(TEK, [["L1", "100000"], ["L2", "7201"], ["L3", "7200"]]), ["cycle"], SAB("1"), 0),
     "expected": SONUC(TEK + ["C", "R"], [["L1", "100000", "100000", "0"], ["L2", "7201", "7201", "0"],
                                         ["L3", "7200", "7200", "1"]])},
    {"id": "shortest-cycle-form", "case": "edge", "covers": ["shortest-cycle-form"], "oracle": "shortest-cycle-form",
     "input": B(T(AB, KISA), AB, SAB("1"), 0),
     "expected": SONUC(AB + ["C", "R"], EK(KISA, [("10", "360"), ("18.25", "197"), ("0.3", "12000"),
                                                 ("0.5", "7200")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(["fill", "Fill", " ", "cav"], [["abc", "10", "2", "2"]]), ["Fill", " "], SUT(), 0, "FILL", "fill "),
     "expected": SONUC(["fill", "Fill", " ", "cav", "FILL", "fill "], [["abc", "10", "2", "2", "12", "600"]])},
    {"id": "repeated-rows", "case": "edge", "covers": ["repeated-rows"], "oracle": "repeated-rows",
     "input": B(T(TEKG, TEKRAR), ["cycle"], SUT(), 0),
     "expected": SONUC(TEKG + ["C", "R"], EK(TEKRAR, [("20", "180"), ("20", "360"), ("30", "240")]))},
    # önkoşullar ve şema
    {"id": "phase-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"], ["", "3"]]), AB, SAB("1"), 0)},
    {"id": "phase-comma", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["3,5", "2"]]), AB, SAB("1"), 0)},
    {"id": "time-columns-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), [], SAB("1"), 0)},
    {"id": "time-columns-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), ["a", "a"], SAB("1"), 0)},
    {"id": "unknown-time-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), ["a", "x"], SAB("1"), 0)},
    {"id": "cavity-column-in-time-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["a", "cav"], [["10", "2"]]), ["a", "cav"], SUT(), 0)},
    {"id": "cavities-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["a", "cav"], [["10", "2"]]), ["a"], {"column": "cav", "constant": "4"}, 0)},
    {"id": "cycle-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), ["a"], SAB("1"), 0, "b")},
    {"id": "cycle-equals-rate", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AB, [["1", "2"]]), AB, SAB("1"), 0, "C", "C")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(AB, [["1", "2"]]), AB, SAB("1"), 0), "mode": "rate"}},
]
