from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "degree-days"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute heating degree-days and optional cooling degree-days per daily row from a mean temperature or "
            "the min/max midpoint against given base temperatures, exactly, appended as hdd and cdd columns.")
GOVDE = (
    "Her satırda (bir gün) günlük ortalama sıcaklıktan ya da en düşük ve en yüksek sıcaklığın ortalamasından, "
    "istekte verilen baza göre ısıtma derece-gün `hdd` ve `cooling_base` verilmişse soğutma derece-gün `cdd` "
    "hesaplar ve tablonun sonuna ekler. Diğer sütunlar, hücreleri ve satır sırası değişmez. Kaynak: NOAA NWS "
    "Climate Prediction Center derece-gün tanımı; sabit 65 °F bazı ve tam dereceye yuvarlama alınmaz.\n\n"
    "Girdi: `table`, `temperature` (`{\"mean_column\": ad}` ya da `{\"min_column\": ad, \"max_column\": ad}`), "
    "`heating_base` (ondalık metin), isteğe bağlı `cooling_base` (ondalık metin), `decimals` (0–8 tam sayı); başka "
    "alan yok. Birim °C beklenir; birim dönüşümü ve olasılık denetimi yok; varsayılan baz yok.\n\n"
    "Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır); eksi sıcaklık ve "
    "eksi ya da sıfır baz serbesttir. En düşük/en yüksek biçiminde her satırda t_min ≤ t_max.\n\n"
    "Hesap: t_ort = hücre ya da (t_min + t_max) / 2 (kesin, yuvarlanmaz); HDD = max(0, B_ısıtma − t_ort); "
    "CDD = max(0, t_ort − B_soğutma). Her sonuç bir kez, bağımsız olarak `decimals` basamağına `half_up` (tam "
    "yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır; `-0` yazılmaz. Yuvarlanmış "
    "bir sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: adı geçen sütunlar tabloda vardır, `min_column` ile `max_column` farklıdır; tabloda `hdd` (ve "
    "`cooling_base` verilmişse `cdd`) yoktur (harf duyarlı); her satır başlık genişliğindedir. Adı geçmeyen "
    "sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız "
    "yeni sütun adları eklenir; parametreler yine denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "temperature", "heating_base", "decimals"],
    "description": "Günlük tablo, sıcaklık sütunu (ortalama ya da en düşük/en yüksek), ısıtma bazı, isteğe bağlı "
                   "soğutma bazı ve kesir basamağı.",
    "properties": {
        "table": TABLO,
        "temperature": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["mean_column"],
             "properties": {"mean_column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["min_column", "max_column"],
             "properties": {"min_column": SUTUN_ADI, "max_column": SUTUN_ADI}}]},
        "heating_base": {"type": "string", "pattern": ONDALIK},
        "cooling_base": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["heating-and-cooling", "heating-only", "mean-column", "min-max-columns"]
SINIRLAR = ["base-equality", "decimals-range", "fraction-digits-max", "integer-digits-max", "min-max-order",
            "no-rows"]
UCLAR = ["cdd-column-without-cooling", "column-name-exact", "cooling-below-heating", "equal-decimal-forms",
         "half-up-tie", "independent-rounding", "negative-temperatures", "unrounded-mean"]
KAPSAM = {
    "heating-and-cooling": "`cooling_base` verilmiş: `hdd` ve `cdd` sütunları yazılır.",
    "heating-only": "`cooling_base` yok: yalnız `hdd` sütunu yazılır.",
    "mean-column": "Günlük ortalama doğrudan `mean_column` sütunundan.",
    "min-max-columns": "Günlük ortalama (t_min + t_max) / 2; ortalama sütun olarak yazılmaz.",
    "base-equality": "t_ort bazlara eşitse 0; 0.00000001 altı ve üstü yalnız ilgili tarafta 0.00000001 verir.",
    "decimals-range": "`decimals` 0 (nokta yazılmaz) ve 8 geçerli; -1 ve 9 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler; ortalama 9 kesir basamağına inebilir ve yuvarlanmaz; 9 kesir "
                           "basamağı hücrede ya da bazda INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı HDD geçerli; HDD ya da CDD hesapla veya yuvarlamayla 10^32 "
                          "INVALID_INPUT.",
    "min-max-order": "t_min = t_max (ve `0` ile `-0`) geçerli; t_min, t_max'tan 0.00000001 büyükse INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `hdd` (ve `cdd`) adı eklenir; bazlar, sütun adları ve `decimals` yine "
               "denetlenir.",
    "cdd-column-without-cooling": "`cooling_base` yokken tablodaki `cdd` sütunu serbesttir ve aynen taşınır; `HDD` "
                                  "de çakışma değildir.",
    "column-name-exact": "Ad eşleşmesi birebir: yalnız boşluk ad `\" \"` geçerli; `Tmin` ile `tmin` farklı.",
    "cooling-below-heating": "B_soğutma < B_ısıtma: aynı gün HDD ve CDD ikisi de pozitif olabilir.",
    "equal-decimal-forms": "`007`, `010.0`, `0009.5`, `-0.0` sayısal değeriyle kullanılır; hücreler aynen kalır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.05 → `0.1`, 2.25 → `2.3`, 21.25 → `21.3`, 0.45 → `0.5`.",
    "independent-rounding": "HDD ve CDD ayrı ayrı yuvarlanır: 1.75 → `1.8`, 1.25 → `1.3`.",
    "negative-temperatures": "Eksi sıcaklık ve eksi bazlar: işaret kuralıyla fark, sonra max(0, ·).",
    "unrounded-mean": "(t_min + t_max) / 2 yuvarlanmadan kullanılır: 0.000000015 ara yuvarlanırsa sonuç değişir.",
}
ORNEK_GECERLI = "minmax-both"
ORNEK_GECERSIZ = "min-greater-than-max"
OGRETI = ("Günün ortalaması ya doğrudan verilir ya da en düşük ve en yüksek sıcaklığın kesin ortalamasıdır; "
          "ortalama yuvarlanmaz. Isıtma derece-gün bazın ortalamayı aştığı kadar, soğutma derece-gün ortalamanın "
          "soğutma bazını aştığı kadardır; aşma yoksa 0. Her sonuç ayrı ayrı, yalnız sonda bir kez, tam yarıda "
          "sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Derece-gün tanımı: NOAA National Weather Service, Climate Prediction Center (günlük ortalama = (en "
          "yüksek + en düşük) / 2; HDD = baz − ortalama, CDD = ortalama − baz, pozitif değilse 0). Sabit 65 °F bazı ve "
          "tam dereceye yuvarlama alınmadı. Beklenen değerler beceri koşusundan önce elle hesaplandı; yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: t_ort kesin (en düşük/en yüksek biçiminde kesin yarı toplam, yuvarlanmaz); HDD = max(0, B_ısıtma −
t_ort), CDD = max(0, t_ort − B_soğutma); her biri ayrı ayrı `decimals` basamağından sonraki kısım yarıyla
karşılaştırılarak yuvarlanır, tam yarıda sıfırdan uzağa (`half_up`). Sonuç tam `decimals` kesir basamağıyla yazılır.

Notlar:
- `decimals` için `1.0` gibi tam değerli JSON sayısıyla geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından
  `1.0`, `1` olarak serileşir ve girdi geçerli hâle gelir. Sözleşme `1.0`'ı geçersiz sayar; bu kural vektörle
  sınanmadı.
- Sözleşmenin sessiz kaldığı nokta için vektör yazılmadı: `cooling_base` yokken `mean_column` (ya da
  `min_column`/`max_column`) olarak tablodaki `cdd` sütununun verilmesi (sütunun bulunması serbest, sıcaklık
  sütunu olarak kullanımı açıkça söylenmiyor).

## mean-heating-only
Sözleşme Örnek 1. B_ısıtma 18, decimals 1, CDD yok.
5.2 → 12.8; 18 → 0 (baza eşit) → 0.0; 20.5 → −2.5 → 0 → 0.0; −3.25 → 21.25 tam yarı → 21.3;
17.95 → 0.05 tam yarı → 0.1.

## minmax-both
Sözleşme Örnek 2. B_ısıtma 18, B_soğutma 22, decimals 2.
Gün 1: (10 + 15) / 2 = 12.5; HDD 5.5 → 5.50; CDD 0 → 0.00.
Gün 2: (18.3 + 30.4) / 2 = 24.35; HDD 0.00; CDD 2.35.
Gün 3: (14.75 + 15) / 2 = 14.875; HDD 3.125 tam yarı → 3.13; CDD 0.00.
Gün 4: t_min = t_max = −5; HDD 23 → 23.00; CDD 0.00.
Gün 5: (16 + 20) / 2 = 18; HDD 0.00; CDD 0.00.

## mean-both
B_ısıtma 15.5, B_soğutma 22, decimals 2.
10 → HDD 5.5 → 5.50, CDD 0.00; 25.125 → HDD 0.00, CDD 3.125 tam yarı → 3.13; 15.5 → 0.00, 0.00;
22.01 → HDD 0.00, CDD 0.01; −0.75 → HDD 16.25, CDD 0.00.

## minmax-heating-only
B_ısıtma 18, decimals 1, CDD yok.
(2 + 9) / 2 = 5.5 → HDD 12.5; (−3.5 + 1.2) / 2 = −1.15 → HDD 19.15 tam yarı → 19.2;
(17 + 19) / 2 = 18 → 0.0; (20 + 30) / 2 = 25 → 0.0.

## decimals-zero
Sözleşme Örnek 3. B_ısıtma 18, B_soğutma 15, decimals 0.
16.5: HDD 1.5 → 2; CDD 1.5 → 2. −0 = 0: HDD 18; CDD 0. `istasyon` sütunundaki boş hücre denetlenmez.

## decimals-eight
B_ısıtma 0, B_soğutma 0, decimals 8.
0.12345678 → HDD 0.00000000, CDD 0.12345678; −1.00000001 → HDD 1.00000001, CDD 0.00000000.

## base-equality
B_ısıtma 18, B_soğutma 24, decimals 8.
18 → 0.00000000 / 0.00000000; 018.0 = 18 → aynı; 17.99999999 → HDD 0.00000001, CDD 0;
18.00000001 → HDD 0, CDD 0 (24'ün altında); 24 → 0 / 0; 23.99999999 → 0 / 0; 24.00000001 → HDD 0, CDD 0.00000001.

## fraction-digits-max
En düşük/en yüksek, B_ısıtma 1, B_soğutma 0, decimals 8.
(0.00000001 + 0.00000002) / 2 = 0.000000015 (9 kesir basamağı, yuvarlanmaz).
HDD = 1 − 0.000000015 = 0.999999985 → 0.99999998|5 tam yarı → 0.99999999.
CDD = 0.000000015 → 0.00000001|5 tam yarı → 0.00000002.
(Ortalama önce 8 basamağa yuvarlansaydı 0.00000002 olur, HDD 0.99999998 çıkardı: yanlış.)
(−0.00000001 + 0) / 2 = −0.000000005; HDD = 1.000000005 → 1.00000001; CDD 0 → 0.00000000.
Hemen dışı: hücrede 0.123456789 ya da B_ısıtma 18.000000001 (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. B_ısıtma N, decimals 0, CDD yok.
0 → N; −0.4 → N.4 → N; 1 → N − 1 = 31 dokuz ve 8.
Hemen dışı: t_ort −1 → HDD N + 1 = 10^32 → INVALID_INPUT; t_ort −0.5, decimals 0 → N.5 → half_up 10^32 →
INVALID_INPUT; B_ısıtma 0, B_soğutma −N, t_ort 1 → CDD 10^32 → INVALID_INPUT (HDD 0 olsa da).

## integer-digits-half-kept
B_ısıtma N, t_ort −0.5, decimals 1 → HDD N.5 yazılır (tam kısım 32 basamak) → geçerli.

## min-max-order
En düşük/en yüksek, B_ısıtma 1, decimals 2, CDD yok.
(0, −0): eşit (−0 sıfırdır), t_ort 0 → HDD 1.00; (−2.5, −2.5) → HDD 3.50;
(0.99999999, 1) → t_ort 0.999999995 → HDD 0.000000005 → 0.00.
Hemen dışı: (5.00000001, 5) t_min > t_max → INVALID_INPUT.

## no-rows
Sözleşme Örnek 4: columns [gun, tmin, tmax], rows [], B_ısıtma 18, B_soğutma 22 → columns [gun, tmin, tmax, hdd,
cdd], rows []. Satırsızken B_ısıtma sayı tipi 18, B_soğutma "yirmi", tabloda olmayan min_column → INVALID_INPUT.

## half-up-tie
B_ısıtma 0, B_soğutma 0, decimals 1.
−0.05 → HDD 0.05 → 0.1 (half_even 0.0), CDD 0.0; 2.25 → HDD 0.0, CDD 2.3 (half_even 2.2);
−21.25 → HDD 21.3, CDD 0.0; 0.45 → HDD 0.0, CDD 0.5 (half_even 0.4).

## independent-rounding
B_ısıtma 18, B_soğutma 15, decimals 1.
16.25 → HDD 1.75 → 1.8, CDD 1.25 → 1.3; 16.5 → HDD 1.5, CDD 1.5; 14 → HDD 4.0, CDD 0.0; 19 → HDD 0.0, CDD 4.0.

## negative-temperatures
B_ısıtma −5, B_soğutma −10, decimals 1.
−12.5 → HDD −5 − (−12.5) = 7.5; CDD −12.5 − (−10) = −2.5 → 0.0.
−7.5 → HDD 2.5; CDD 2.5. 3 → HDD −8 → 0.0; CDD 13.0. −0 → HDD −5 → 0.0; CDD 10.0.

## cdd-column-without-cooling
Sütunlar [ort, cdd, HDD]; `cooling_base` yok, `cdd` ve `HDD` aynen taşınır; yalnız `hdd` eklenir.
B_ısıtma 18, decimals 0: 5 → 13; 20.5 → 0.

## equal-decimal-forms
B_ısıtma 010.0 (= 10), B_soğutma 0009.5 (= 9.5), decimals 2.
007 → HDD 3.00, CDD 0.00; −0.0 → HDD 10.00, CDD 0.00; 010.00 → HDD 0.00, CDD 0.50. Hücreler aynen kalır.

## column-name-exact
Sütunlar [Tmin, tmin, " ", ort]; min_column `tmin`, max_column `" "`; `Tmin` ve `ort` adı geçmez, denetlenmez.
B_ısıtma 10, decimals 0: (4 + 6) / 2 = 5 → 5; (−1 + 2) / 2 = 0.5 → 9.5 tam yarı → 10.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, sicaklik, isitma, ondalik, sogutma=None):
    girdi = {"table": tablo, "temperature": sicaklik, "heating_base": isitma, "decimals": ondalik}
    if sogutma is not None:
        girdi["cooling_base"] = sogutma
    return girdi


ORT = lambda ad="ort": {"mean_column": ad}  # noqa: E731
MM = lambda en_dusuk="tmin", en_yuksek="tmax": {"min_column": en_dusuk, "max_column": en_yuksek}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731
TEK = lambda degerler: [[d] for d in degerler]  # noqa: E731
O = ["ort"]
OH = ["ort", "hdd"]
OHC = ["ort", "hdd", "cdd"]
MMS = ["tmin", "tmax"]
N = "9" * 32
ORNEK1 = [["2026-01-01", "5.2"], ["2026-01-02", "18"], ["2026-01-03", "20.5"], ["2026-01-04", "-3.25"],
          ["2026-01-05", "17.95"]]
ORNEK2_SUT = ["gun", "tmin", "tmax"]
ORNEK2 = [["1", "10", "15"], ["2", "18.3", "30.4"], ["3", "14.75", "15"], ["4", "-5", "-5"], ["5", "16", "20"]]
ORNEK3 = [["16.5", ""], ["-0", "X"]]
ORT_IKI = ["10", "25.125", "15.5", "22.01", "-0.75"]
MM_ISITMA = [["2", "9"], ["-3.5", "1.2"], ["17", "19"], ["20", "30"]]
ESIT = ["18", "018.0", "17.99999999", "18.00000001", "24", "23.99999999", "24.00000001"]
S0, S8 = "0.00000000", "0.00000001"
VEKTORLER = [
    # bölümler
    {"id": "mean-heating-only", "case": "typical", "covers": ["half-up-tie", "heating-only", "mean-column"],
     "oracle": "mean-heating-only",
     "input": B(T(["tarih", "ort"], ORNEK1), ORT(), "18", 1),
     "expected": SONUC(["tarih", "ort", "hdd"], EK(ORNEK1, ["12.8", "0.0", "0.0", "21.3", "0.1"]))},
    {"id": "minmax-both", "case": "typical", "covers": ["heating-and-cooling", "min-max-columns"],
     "oracle": "minmax-both",
     "input": B(T(ORNEK2_SUT, ORNEK2), MM(), "18", 2, "22"),
     "expected": SONUC(ORNEK2_SUT + ["hdd", "cdd"],
                       EK(ORNEK2, ["5.50", "0.00", "3.13", "23.00", "0.00"],
                          ["0.00", "2.35", "0.00", "0.00", "0.00"]))},
    {"id": "mean-both", "case": "typical", "covers": ["heating-and-cooling", "mean-column"], "oracle": "mean-both",
     "input": B(T(O, TEK(ORT_IKI)), ORT(), "15.5", 2, "22"),
     "expected": SONUC(OHC, EK(TEK(ORT_IKI), ["5.50", "0.00", "0.00", "0.00", "16.25"],
                               ["0.00", "3.13", "0.00", "0.01", "0.00"]))},
    {"id": "minmax-heating-only", "case": "typical", "covers": ["heating-only", "min-max-columns"],
     "oracle": "minmax-heating-only",
     "input": B(T(MMS, MM_ISITMA), MM(), "18", 1),
     "expected": SONUC(MMS + ["hdd"], EK(MM_ISITMA, ["12.5", "19.2", "0.0", "0.0"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["cooling-below-heating", "decimals-range"],
     "oracle": "decimals-zero",
     "input": B(T(["ort", "istasyon"], ORNEK3), ORT(), "18", 0, "15"),
     "expected": SONUC(["ort", "istasyon", "hdd", "cdd"], EK(ORNEK3, ["2", "18"], ["2", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-eight",
     "input": B(T(O, TEK(["0.12345678", "-1.00000001"])), ORT(), "0", 8, "0"),
     "expected": SONUC(OHC, EK(TEK(["0.12345678", "-1.00000001"]), [S0, "1.00000001"], ["0.12345678", S0]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(O, TEK(["5"])), ORT(), "18", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(O, TEK(["5"])), ORT(), "18", -1)},
    {"id": "base-equality", "case": "boundary", "covers": ["base-equality", "equal-decimal-forms"],
     "oracle": "base-equality",
     "input": B(T(O, TEK(ESIT)), ORT(), "18", 8, "24"),
     "expected": SONUC(OHC, EK(TEK(ESIT), [S0, S0, S8, S0, S0, S0, S0], [S0, S0, S0, S0, S0, S0, S8]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "unrounded-mean"],
     "oracle": "fraction-digits-max",
     "input": B(T(MMS, [["0.00000001", "0.00000002"], ["-0.00000001", "0"]]), MM(), "1", 8, "0"),
     "expected": SONUC(MMS + ["hdd", "cdd"],
                       [["0.00000001", "0.00000002", "0.99999999", "0.00000002"],
                        ["-0.00000001", "0", "1.00000001", S0]])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(O, TEK(["0.123456789"])), ORT(), "18", 2)},
    {"id": "fraction-digits-over-base", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(O, TEK(["5"])), ORT(), "18.000000001", 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B(T(O, TEK(["0", "-0.4", "1"])), ORT(), N, 0),
     "expected": SONUC(OH, EK(TEK(["0", "-0.4", "1"]), [N, N, "9" * 31 + "8"]))},
    {"id": "integer-digits-half-kept", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-half-kept",
     "input": B(T(O, TEK(["-0.5"])), ORT(), N, 1),
     "expected": SONUC(OH, [["-0.5", N + ".5"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(O, TEK(["-1"])), ORT(), N, 2)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(O, TEK(["-0.5"])), ORT(), N, 0)},
    {"id": "integer-digits-over-cdd", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(O, TEK(["1"])), ORT(), "0", 0, "-" + N)},
    {"id": "min-max-order", "case": "boundary", "covers": ["min-max-order"], "oracle": "min-max-order",
     "input": B(T(MMS, [["0", "-0"], ["-2.5", "-2.5"], ["0.99999999", "1"]]), MM(), "1", 2),
     "expected": SONUC(MMS + ["hdd"], [["0", "-0", "1.00"], ["-2.5", "-2.5", "3.50"], ["0.99999999", "1", "0.00"]])},
    {"id": "min-greater-than-max", "case": "invalid", "covers": ["min-max-order"], "oracle": "sozlesme",
     "input": B(T(MMS, [["1", "2"], ["5.00000001", "5"]]), MM(), "18", 2)},
    {"id": "no-rows-both", "case": "boundary", "covers": ["heating-and-cooling", "no-rows"], "oracle": "no-rows",
     "input": B(T(ORNEK2_SUT, []), MM(), "18", 2, "22"),
     "expected": SONUC(ORNEK2_SUT + ["hdd", "cdd"], [])},
    {"id": "no-rows-number-base", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK2_SUT, []), MM(), 18, 2, "22")},
    {"id": "no-rows-bad-cooling", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK2_SUT, []), MM(), "18", 2, "yirmi")},
    {"id": "no-rows-unknown-min-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK2_SUT, []), MM("t_min"), "18", 2, "22")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(O, TEK(["-0.05", "2.25", "-21.25", "0.45"])), ORT(), "0", 1, "0"),
     "expected": SONUC(OHC, EK(TEK(["-0.05", "2.25", "-21.25", "0.45"]), ["0.1", "0.0", "21.3", "0.0"],
                               ["0.0", "2.3", "0.0", "0.5"]))},
    {"id": "independent-rounding", "case": "edge", "covers": ["cooling-below-heating", "independent-rounding"],
     "oracle": "independent-rounding",
     "input": B(T(O, TEK(["16.25", "16.5", "14", "19"])), ORT(), "18", 1, "15"),
     "expected": SONUC(OHC, EK(TEK(["16.25", "16.5", "14", "19"]), ["1.8", "1.5", "4.0", "0.0"],
                               ["1.3", "1.5", "0.0", "4.0"]))},
    {"id": "negative-temperatures", "case": "edge", "covers": ["negative-temperatures"],
     "oracle": "negative-temperatures",
     "input": B(T(O, TEK(["-12.5", "-7.5", "3", "-0"])), ORT(), "-5", 1, "-10"),
     "expected": SONUC(OHC, EK(TEK(["-12.5", "-7.5", "3", "-0"]), ["7.5", "2.5", "0.0", "0.0"],
                               ["0.0", "2.5", "13.0", "10.0"]))},
    {"id": "cdd-column-without-cooling", "case": "edge", "covers": ["cdd-column-without-cooling"],
     "oracle": "cdd-column-without-cooling",
     "input": B(T(["ort", "cdd", "HDD"], [["5", "eski", ""], ["20.5", "?", "x"]]), ORT(), "18", 0),
     "expected": SONUC(["ort", "cdd", "HDD", "hdd"], [["5", "eski", "", "13"], ["20.5", "?", "x", "0"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms",
     "input": B(T(O, TEK(["007", "-0.0", "010.00"])), ORT(), "010.0", 2, "0009.5"),
     "expected": SONUC(OHC, EK(TEK(["007", "-0.0", "010.00"]), ["3.00", "10.00", "0.00"],
                               ["0.00", "0.00", "0.50"]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact", "half-up-tie"],
     "oracle": "column-name-exact",
     "input": B(T(["Tmin", "tmin", " ", "ort"], [["x", "4", "6", "?"], ["", "-1", "2", ""]]), MM("tmin", " "),
                "10", 0),
     "expected": SONUC(["Tmin", "tmin", " ", "ort", "hdd"],
                       [["x", "4", "6", "?", "5"], ["", "-1", "2", "", "10"]])},
    # önkoşullar ve şema
    {"id": "mean-column-case", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(O, TEK(["5"])), ORT("Ort"), "18", 1)},
    {"id": "same-min-max", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["t"], TEK(["5"])), MM("t", "t"), "18", 1)},
    {"id": "temperature-mixed", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["ort", "tmin"], [["5", "4"]]), {"mean_column": "ort", "min_column": "tmin"}, "18", 1)},
    {"id": "temperature-min-only", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(MMS, [["4", "6"]]), {"min_column": "tmin"}, "18", 1)},
    {"id": "temperature-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(MMS, [["4", "6"], ["", "6"]]), MM(), "18", 1)},
    {"id": "heating-base-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(O, TEK(["5"])), "temperature": ORT(), "decimals": 1}},
    {"id": "cooling-base-null", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(O, TEK(["5"])), ORT(), "18", 1), "cooling_base": None}},
    {"id": "hdd-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["ort", "hdd"], [["5", ""]]), ORT(), "18", 1)},
    {"id": "cdd-column-exists-with-cooling", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["ort", "cdd"], [["5", ""]]), ORT(), "18", 1, "22")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(O, TEK(["5"])), ORT(), "18", 1), "cdd_only": True}},
]
