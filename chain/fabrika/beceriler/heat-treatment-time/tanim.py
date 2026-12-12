from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "heat-treatment-time"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute heat treatment soak time per row from section thickness as max(minimum, base + rate x "
            "thickness) in minutes, optionally also in hours, with user-given parameters. Use it for furnace plans.")
GOVDE = (
    "Her satırda `thickness_column` kesit kalınlığından (mm) fırında tutma süresini hesaplar: süre_dk = "
    "max(`minimum`, `base` + `rate` × t); `hours` verilmişse süre_saat = süre_dk / 60. Sonuçlar "
    "`minutes_column` ve (varsa) `hours.column` adlarıyla tablonun sonuna eklenir; diğer sütunlar ve satır sırası "
    "değişmez. Kural yalnız biçimiyle uygulanır; oran, taban ve en kısa süre istekte verilir, gömülü varsayılan "
    "yoktur. Malzeme, işlem türü ve fırın bilinmez; sonuç yalnız verilen parametreler kadar doğrudur.\n\n"
    "Girdi: `table`, `thickness_column`, `rate` (> 0, dakika/mm), `base` (≥ 0, dakika), `minimum` (≥ 0, dakika), "
    "`minutes_column`, `decimals` (0–8 tam sayı) zorunlu; `hours` isteğe bağlı ve tam olarak `column` ile "
    "`decimals` (0–8) taşır (`null` geçersiz). Başka alan yoktur. Üç parametre ondalık metindir (JSON sayısı "
    "geçersiz). Yeni sütun adları boş değil, birbirinden farklı ve tabloda yok. Parametreler satır olmasa da "
    "doğrulanır.\n\n"
    "Hesap kesindir. Dakika ve saat yuvarlanmamış kesin süre_dk'dan hesaplanır ve her biri tek bir kez kendi "
    "basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanıp tam o sayıda kesir basamağıyla yazılır; sıfıra "
    "yuvarlanan süre işaretsiz yazılır. Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Kalınlık hücreleri bu "
    "desene uyar ve > 0'dır (`0`, `-0` geçersiz). Diğer sütunlar denetlenmez ve aynen taşınır. Kurala uymayan tek "
    "bir kalınlık hücresi bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun adları eklenir.")
TAM = {"type": "integer", "minimum": 0, "maximum": 8}
METIN_SAYI = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "thickness_column", "rate", "base", "minimum", "minutes_column", "decimals"],
    "description": "Tablo, kalınlık sütunu, oran, taban, en kısa süre, dakika sütunu ve basamağı, isteğe bağlı saat.",
    "properties": {
        "table": TABLO, "thickness_column": SUTUN_ADI, "rate": METIN_SAYI, "base": METIN_SAYI,
        "minimum": METIN_SAYI, "minutes_column": SUTUN_ADI, "decimals": TAM,
        "hours": {"type": "object", "additionalProperties": False, "required": ["column", "decimals"],
                  "properties": {"column": SUTUN_ADI, "decimals": TAM}},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["minutes-only", "with-hours"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "minimum-boundary", "no-rows",
            "parameter-ranges", "thickness-positive"]
UCLAR = ["equal-decimal-forms", "exact-hours", "half-up-tie", "repeated-rows", "rounds-to-zero",
         "unchecked-columns", "whitespace-names"]
KAPSAM = {
    "with-hours": "\"25 mm başına 1 saat\" biçimi (`rate` 2.4), en kısa süre 30 dk, dakika ve saat sütunu.",
    "minutes-only": "Taban süreli kural (30 + 1.5·t, en kısa 60 dk), saat sütunu yok.",
    "decimals-range": "Dakika ve saat basamağı 0 (noktasız) ve 8; `decimals` ya da `hours.decimals` 9 ve -1 "
                      "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı kalınlık kesin hesaplanır; 9 kesir basamağı kalınlıkta ya da "
                           "`rate`'te INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı dakika geçerli; yuvarlamayla ya da çarpımla 33 basamak INVALID_INPUT.",
    "minimum-boundary": "`base` + `rate`·t en kısa süreye eşit, 0.00000002 altında ve üstünde.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları; `rate` `0` satırsızken de INVALID_INPUT.",
    "parameter-ranges": "En küçük pozitif `rate` 0.00000001, `base` ve `minimum` 0 geçerli; `rate` `0` ve `-0`, "
                        "`base` ve `minimum` -0.00000001 INVALID_INPUT.",
    "thickness-positive": "En küçük kalınlık 0.00000001 geçerli; `0`, `-0`, `0.00000000`, `-5` INVALID_INPUT.",
    "exact-hours": "Saat yuvarlanmamış dakikadan: 32.9 dk → `33` ve `0.5` (yuvarlanmış 33'ten `0.6` olurdu).",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.5 → `1`, 2.5 → `3`, 31.5 → `32`, saat 0.005 → `0.01`.",
    "rounds-to-zero": "Sıfıra yuvarlanan pozitif süre işaretsiz `0` ya da `0.00000000` yazılır.",
    "equal-decimal-forms": "`02.40`, `025.000` gibi yazımlar sayısal değeriyle; `base` `-0` ve `minimum` `-0.0` "
                           "sıfırdır (≥ 0, geçerli).",
    "repeated-rows": "Aynı parça ve kalınlık birden çok satırda: her biri ayrı ve aynı hesaplanır.",
    "unchecked-columns": "Kalınlık dışındaki sütunlarda boş, boşluklu ve sayı olmayan hücreler aynen taşınır.",
    "whitespace-names": "Yalnız boşluktan oluşan kalınlık, dakika ve saat sütun adları birebir eşlenir.",
}
ORNEK_GECERLI = "with-hours"
ORNEK_GECERSIZ = "thickness-zero"
OGRETI = ("Tutma süresi taban artı kalınlıkla orantılı terimdir, en kısa süreyle alttan sınırlanır: "
          "max(minimum, base + rate·t). Saat, yuvarlanmamış kesin dakikanın 60'a bölümüdür; yuvarlanmış dakikadan "
          "türetilmez. Her değer yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır ve tam istenen kesir "
          "basamağıyla yazılır.")
KAYNAK = ("Kural biçimi: ısıl işlemde tutma süresini kesit kalınlığıyla orantılı alan genel pratik kural "
          "(ör. \"25 mm kesit başına 1 saat\"); belirli bir standarda dayanmaz, parametreler istekte verilir. "
          "Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile kesin süre ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: süre_dk = max(minimum, base + rate·t) kesin; saat = süre_dk / 60 kesin; her biri kendi
basamağında kalan kısım yarımla karşılaştırılarak yuvarlandı (tam yarıda sıfırdan uzağa).

Varsayımlar (sözleşme açıkça söylemiyor ya da örtük):
- Sonuç `{"table": {...}}` biçimindedir; dakika sütunu, ardından saat sütunu en sona eklenir.
- `base` ya da `minimum` `-0` (ve `-0.0`) sıfırdır, dolayısıyla ≥ 0 koşulunu sağlar ve geçerlidir.
- 32 tam basamak sınırı satırın gerçekten hesaplanan yuvarlanmış sonucuna uygulanır.

## with-hours
Sözleşme Örnek 1: rate 2.4, base 0, minimum 30; decimals 0, saat 2 basamak.
A 25: 60 → 60; 1 → 1.00. B 10: 24 < 30 → 30; 0.5 → 0.50. C 37.5: 90 → 90; 1.5 → 1.50. D 12.7: 30.48 → 30;
30.48/60 = 0.508 → 0.51 (yuvarlanmış 30'dan 0.50 olurdu). E 100.2: 240.48 → 240; 4.008 → 4.01. F 13.125: 31.5 →
32 (tam yarı); 0.525 → 0.53 (tam yarı).

## minutes-only
Sözleşme Örnek 2: rate 1.5, base 30, minimum 60, decimals 1, saat yok. K1 8: 42 < 60 → 60.0. K2 40: 90 → 90.0.
K3 20: 60 = en kısa süre → 60.0. K4 33.37: 30 + 50.055 = 80.055 → 80.1. `not` sütunu ("", "x") aynen.

## no-rows
Örnek 1 ile rows [] → columns parca, kalinlik, sure_dk, sure_saat; rows []. Satırsız ve rate "0" → INVALID_INPUT.

## decimals-range
rate 1, base 0, minimum 0; dakika decimals 0, saat 8: 100 → 100; 100/60 = 1.666666666… → 1.66666667. 7 → 7;
0.116666666… → 0.11666667. 45 → 45; 0.75 → 0.75000000.
rate 1.5, base 0, minimum 0; dakika decimals 8, saat 0: 33.33333333 → 49.999999995 → tam yarı → 50.00000000;
saat 49.999999995/60 = 0.8333… (yarıdan büyük) → 1. 20 → 30.00000000; saat 0.5 → tam yarı → 1. 10 → 15.00000000; saat 0.25 → 0.
`decimals` 9, `decimals` -1, `hours.decimals` 9 → INVALID_INPUT.

## parameter-ranges
rate 0.00000001 (en küçük pozitif), base 0, minimum 0; dakika ve saat 8 basamak. t 1 → 0.00000001 → 0.00000001;
saat 1/6·10⁻⁹ → 0.00000000. t 50000000 → 0.5 → 0.50000000; saat 0.008333333… → 0.00833333.
rate "0", rate "-0", base "-0.00000001", minimum "-0.00000001", rate JSON sayısı 2.4, minimum alanı yok →
INVALID_INPUT.

## thickness-positive
rate 2.4, base 0, minimum 0; 8 basamak. t 0.00000001 → 0.000000024 → 0.00000002; saat 0.0000000004 → 0.00000000.
t 0.00000003 → 0.000000072 → 0.00000007; saat 0.0000000012 → 0.00000000. t 0.00000021 → 0.000000504 →
0.00000050; saat 0.0000000084 → 0.00000001. Kalınlık 0, -0, 0.00000000, -5 → INVALID_INPUT.

## minimum-boundary
rate 2, base 0, minimum 60, decimals 8. 30 → 60 = en kısa → 60.00000000. 29.99999999 → 59.99999998 < 60 → 60 →
60.00000000. 30.00000001 → 60.00000002 → 60.00000002.

## integer-digits-max
N = 32 dokuz. rate N, base 0, minimum 0, dakika ve saat decimals 0. t 1 → N (32 basamak); saat N/60 =
1666666666666666666666666666666.65 → 1666666666666666666666666666667. t 0.5 → N/2 = 4999…9.5 → 5 ve 31 sıfır;
saat N/120 = 833333333333333333333333333333.325 → 833333333333333333333333333333.
rate N, base 0.5, t 1 → N.5 → 10^32 (33 basamak) → INVALID_INPUT. rate N, t 10 → 10N (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
rate 1, base 0, minimum 0; 8 basamak. 12.34567891 → 12.34567891; saat 0.2057613151666… → 0.20576132.
0.00000006 → 0.00000006; saat 0.000000001 → 0.00000000. Kalınlık 12.345678912 ve rate 2.400000001 (9 kesir
basamağı) → INVALID_INPUT.

## exact-hours
rate 1, base 0, minimum 0; dakika decimals 0, saat 1. 32.9 → 33; 32.9/60 = 0.548333… → 0.5 (33/60 = 0.55 →
0.6 olurdu). 2.9 → 3; 0.048333… → 0.0 (3/60 = 0.05 → 0.1 olurdu). 86.9 → 87; 1.448333… → 1.4 (87/60 = 1.45 → 1.5
olurdu).

## half-up-tie
rate 0.5, base 0, minimum 0; dakika decimals 0, saat 2. 1 → 0.5 → 1; 0.008333… → 0.01. 5 → 2.5 → 3; 0.041666… →
0.04. 0.6 → 0.3 → 0; saat 0.005 → tam yarı → 0.01. 63 → 31.5 → 32; 0.525 → 0.53.

## rounds-to-zero
half-up-tie vektöründe 0.3 dk → `0`; parameter-ranges ve thickness-positive vektörlerinde saat `0.00000000`;
decimals-range vektöründe saat 0.25 → `0`. Hiçbiri `-0` değildir.

## equal-decimal-forms
rate 02.40 = 2.4, base -0 = 0, minimum -0.0 = 0; dakika 0, saat 2. 025.000 → 60 → 60; 1.00. 10 → 24 → 24; 0.40.
Kalınlık hücreleri aynen kalır.

## repeated-rows
rate 2.4, base 0, minimum 30; dakika 0, saat 2. A 25, A 25, B 25.0 → her biri 60 ve 1.00.

## unchecked-columns
rate 1.5, base 30, minimum 60, decimals 1. 10 → 45 → 60.0. 20 → 60 → 60.0. 30 → 75 → 75.0. `kod` ("", "x", " ")
ve `not` ("abc", "", "-5") aynen.

## whitespace-names
Kalınlık sütunu " " (tek boşluk), dakika "  ", saat "   "; diğer sütun `t` ("x"). rate 1.2, base 10, minimum 0,
dakika 1, saat 3 basamak. 50 → 10 + 60 = 70 → 70.0; 70/60 = 1.1666… → 1.167.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731
N = "9" * 32
YOK = object()


def HT(tablo, kalinlik, rate, base, minimum, dakika, ondalik, saat=YOK):
    girdi = {"table": tablo, "thickness_column": kalinlik, "rate": rate, "base": base, "minimum": minimum,
             "minutes_column": dakika, "decimals": ondalik}
    if saat is not YOK:
        girdi["hours"] = saat
    return girdi


S1 = [["A", "25"], ["B", "10"], ["C", "37.5"], ["D", "12.7"], ["E", "100.2"], ["F", "13.125"]]
C1 = ["parca", "kalinlik"]
SAAT1 = {"column": "sure_saat", "decimals": 2}


def E1(satirlar=S1, rate="2.4", base="0", minimum="30", dakika="sure_dk", ondalik=0, saat=SAAT1):
    return HT(T(C1, satirlar), "kalinlik", rate, base, minimum, dakika, ondalik, saat)


S2 = [["K1", "8", ""], ["K2", "40", "x"], ["K3", "20", ""], ["K4", "33.37", ""]]

# tek parametre seti üzerinde kısa yardımcılar: sütunlar p, t → p, t, dk[, sa]
PT = lambda satirlar: T(["p", "t"], satirlar)  # noqa: E731
SA = lambda d: {"column": "sa", "decimals": d}  # noqa: E731
OUT2 = lambda satirlar, dk: SONUC(["p", "t", "dk"], EK(satirlar, dk))  # noqa: E731
OUT3 = lambda satirlar, dk, sa: SONUC(["p", "t", "dk", "sa"], EK(satirlar, dk, sa))  # noqa: E731
R = lambda *ts: [[chr(65 + i), t] for i, t in enumerate(ts)]  # noqa: E731

R08 = R("100", "7", "45")
R80 = R("33.33333333", "20", "10")
RPR = R("1", "50000000")
RTP = R("0.00000001", "0.00000003", "0.00000021")
RMB = R("30", "29.99999999", "30.00000001")
RIM = R("1", "0.5")
RFD = R("12.34567891", "0.00000006")
REH = R("32.9", "2.9", "86.9")
RHT = R("1", "5", "0.6", "63")
REQ = R("025.000", "10")
RRP = [["A", "25"], ["A", "25"], ["B", "25.0"]]
RUC = [["", "10", "abc"], ["x", "20", ""], [" ", "30", "-5"]]

VEKTORLER = [
    {"id": "with-hours", "case": "typical", "covers": ["exact-hours", "half-up-tie", "minimum-boundary", "with-hours"],
     "oracle": "with-hours", "input": E1(),
     "expected": SONUC(C1 + ["sure_dk", "sure_saat"],
                       EK(S1, ["60", "30", "90", "30", "240", "32"], ["1.00", "0.50", "1.50", "0.51", "4.01", "0.53"]))},
    {"id": "minutes-only", "case": "typical", "covers": ["minimum-boundary", "minutes-only", "unchecked-columns"],
     "oracle": "minutes-only",
     "input": HT(T(["kod", "t_mm", "not"], S2), "t_mm", "1.5", "30", "60", "tutma_dk", 1),
     "expected": SONUC(["kod", "t_mm", "not", "tutma_dk"], EK(S2, ["60.0", "90.0", "60.0", "80.1"]))},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": E1([]),
     "expected": SONUC(C1 + ["sure_dk", "sure_saat"], [])},
    {"id": "no-rows-rate-zero", "case": "invalid", "covers": ["no-rows", "parameter-ranges"], "oracle": "sozlesme",
     "input": E1([], rate="0")},
    {"id": "decimals-zero-hours-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": HT(PT(R08), "t", "1", "0", "0", "dk", 0, SA(8)),
     "expected": OUT3(R08, ["100", "7", "45"], ["1.66666667", "0.11666667", "0.75000000"])},
    {"id": "decimals-eight-hours-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie",
                                                                        "rounds-to-zero"],
     "oracle": "decimals-range", "input": HT(PT(R80), "t", "1.5", "0", "0", "dk", 8, SA(0)),
     "expected": OUT3(R80, ["50.00000000", "30.00000000", "15.00000000"], ["1", "1", "0"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E1(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E1(ondalik=-1)},
    {"id": "hours-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E1(saat={"column": "sure_saat", "decimals": 9})},
    {"id": "parameter-ranges", "case": "boundary", "covers": ["parameter-ranges", "rounds-to-zero"],
     "oracle": "parameter-ranges", "input": HT(PT(RPR), "t", "0.00000001", "0", "0", "dk", 8, SA(8)),
     "expected": OUT3(RPR, ["0.00000001", "0.50000000"], ["0.00000000", "0.00833333"])},
    {"id": "rate-zero", "case": "invalid", "covers": ["parameter-ranges"], "oracle": "sozlesme", "input": E1(rate="0")},
    {"id": "rate-negative-zero", "case": "invalid", "covers": ["parameter-ranges"], "oracle": "sozlesme",
     "input": E1(rate="-0")},
    {"id": "base-negative", "case": "invalid", "covers": ["parameter-ranges"], "oracle": "sozlesme",
     "input": E1(base="-0.00000001")},
    {"id": "minimum-negative", "case": "invalid", "covers": ["parameter-ranges"], "oracle": "sozlesme",
     "input": E1(minimum="-0.00000001")},
    {"id": "thickness-positive", "case": "boundary", "covers": ["rounds-to-zero", "thickness-positive"],
     "oracle": "thickness-positive", "input": HT(PT(RTP), "t", "2.4", "0", "0", "dk", 8, SA(8)),
     "expected": OUT3(RTP, ["0.00000002", "0.00000007", "0.00000050"], ["0.00000000", "0.00000000", "0.00000001"])},
    {"id": "thickness-zero", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": E1([["A", "25"], ["B", "0"]])},
    {"id": "thickness-negative-zero", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": E1([["A", "-0"]])},
    {"id": "thickness-zero-fraction", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": E1([["A", "0.00000000"]])},
    {"id": "thickness-negative", "case": "invalid", "covers": ["thickness-positive"], "oracle": "sozlesme",
     "input": E1([["A", "25"], ["B", "-5"]])},
    {"id": "minimum-boundary", "case": "boundary", "covers": ["minimum-boundary"], "oracle": "minimum-boundary",
     "input": HT(PT(RMB), "t", "2", "0", "60", "dk", 8),
     "expected": OUT2(RMB, ["60.00000000", "60.00000000", "60.00000002"])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": HT(PT(RIM), "t", N, "0", "0", "dk", 0, SA(0)),
     "expected": OUT3(RIM, [N, "5" + "0" * 31], ["1666666666666666666666666666667", "833333333333333333333333333333"])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": HT(PT(R("1")), "t", N, "0.5", "0", "dk", 0, SA(0))},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": HT(PT(R("10")), "t", N, "0", "0", "dk", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": HT(PT(RFD), "t", "1", "0", "0", "dk", 8, SA(8)),
     "expected": OUT3(RFD, ["12.34567891", "0.00000006"], ["0.20576132", "0.00000000"])},
    {"id": "fraction-digits-over-thickness", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": E1([["A", "12.345678912"]])},
    {"id": "fraction-digits-over-rate", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": E1(rate="2.400000001")},
    # uçlar
    {"id": "exact-hours", "case": "edge", "covers": ["exact-hours"], "oracle": "exact-hours",
     "input": HT(PT(REH), "t", "1", "0", "0", "dk", 0, SA(1)),
     "expected": OUT3(REH, ["33", "3", "87"], ["0.5", "0.0", "1.4"])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "rounds-to-zero"], "oracle": "half-up-tie",
     "input": HT(PT(RHT), "t", "0.5", "0", "0", "dk", 0, SA(2)),
     "expected": OUT3(RHT, ["1", "3", "0", "32"], ["0.01", "0.04", "0.01", "0.53"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": HT(PT(REQ), "t", "02.40", "-0", "-0.0", "dk", 0, SA(2)),
     "expected": OUT3(REQ, ["60", "24"], ["1.00", "0.40"])},
    {"id": "repeated-rows", "case": "edge", "covers": ["repeated-rows"], "oracle": "repeated-rows",
     "input": E1(RRP), "expected": SONUC(C1 + ["sure_dk", "sure_saat"], EK(RRP, ["60"] * 3, ["1.00"] * 3))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": HT(T(["kod", "t", "not"], RUC), "t", "1.5", "30", "60", "dk", 1),
     "expected": SONUC(["kod", "t", "not", "dk"], EK(RUC, ["60.0", "60.0", "75.0"]))},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": HT(T([" ", "t"], [["50", "x"]]), " ", "1.2", "10", "0", "  ", 1, {"column": "   ", "decimals": 3}),
     "expected": SONUC([" ", "t", "  ", "   "], [["50", "x", "70.0", "1.167"]])},
    # önkoşullar ve şema (sözleşme Örnek 4 ve ortak kurallar)
    {"id": "rate-json-number", "case": "invalid", "oracle": "sozlesme", "input": E1(rate=2.4)},
    {"id": "minimum-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in E1().items() if k != "minimum"}},
    {"id": "thickness-empty", "case": "invalid", "oracle": "sozlesme", "input": E1([["A", "25"], ["B", ""]])},
    {"id": "thickness-comma", "case": "invalid", "oracle": "sozlesme", "input": E1([["A", "25,4"]])},
    {"id": "hours-null", "case": "invalid", "oracle": "sozlesme", "input": E1(saat=None)},
    {"id": "hours-same-as-minutes", "case": "invalid", "oracle": "sozlesme",
     "input": E1(saat={"column": "sure_dk", "decimals": 2})},
    {"id": "minutes-column-in-table", "case": "invalid", "oracle": "sozlesme", "input": E1(dakika="parca")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E1(), "material": "C45"}},
]
