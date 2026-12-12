from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "takt-time-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute takt time per row as net available time divided by customer demand, exactly, rounded half-up "
            "to a fixed number of decimals and appended as a new column of the shared table.")
GOVDE = (
    "Her satırda net çalışma süresini (`available_time_column`) talebe (`demand_column`) bölerek takt süresini "
    "(adet başına süre) hesaplar ve `output_column` adıyla tek yeni sütun olarak tablonun en sonuna ekler. Diğer "
    "sütunlar ve satır sırası değişmez. Kaynak: yalın üretim takt tanımı, takt = net kullanılabilir süre / müşteri "
    "talebi.\n\n"
    "Girdi: `table`, `available_time_column`, `demand_column`, `output_column` ve `decimals` (0–8 tam sayı); başka "
    "alan yoktur; iki girdi sütunu farklıdır.\n\n"
    "- Net süre, molalar ve planlı duruşlar düşülmüş süredir; beceri düşme yapmaz. Birim girdideki birimdir "
    "(saniye verilirse sonuç saniye/adet); birim dönüşümü yoktur.\n"
    "- Net süre ondalık metin ve > 0. Talep ondalık metin, tam sayı değerli (`10.0` tam sayıdır ve 10 sayılır, "
    "`10.5` geçersiz) ve > 0.\n"
    "- takt = net süre / talep kesin hesaplanır, `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda "
    "sıfırdan uzağa: `2.125` → `2.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise "
    "nokta yazılmaz; `27000` / `450`, `decimals` 2 → `60.00`).\n"
    "- `decimals` JSON tam sayısıdır (`2.0`, `\"2\"`, `true` geçersiz) ve satır olmasa da doğrulanır.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` "
    "yazılmaz). Satırsız tablo: yalnız sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda "
    "yoktur. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "available_time_column", "demand_column", "output_column", "decimals"],
    "description": "Tablo, net süre ve talep sütunlarının adları, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "available_time_column": SUTUN_ADI, "demand_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["per-row-takt", "unit-passthrough"]
SINIRLAR = ["decimals-range", "demand-positive-integer", "fraction-digits-max", "integer-digits-max",
            "net-time-positive", "no-rows"]
UCLAR = ["decimal-forms", "half-up-tie", "integral-demand-forms", "not-a-tie", "rounds-to-zero"]
KAPSAM = {
    "per-row-takt": "Her hat kendi net süresi ve talebiyle; talep sütunu net süreden önce, sonuç en sonda.",
    "unit-passthrough": "Aynı vardiya dakika, saat ve saniyeyle verilir; birim dönüştürülmez, sonuç girdinin "
                        "birimindedir.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1, `\"2\"`, `true` ve satırsız tabloda 9 "
                      "INVALID_INPUT.",
    "net-time-positive": "En küçük pozitif net süre `0.00000001` geçerli; `0`, `-0` ve eksi net süre INVALID_INPUT.",
    "demand-positive-integer": "Talep `1` geçerli; `0`, `-0`, `10.5` ve `1.00000001` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı net süre geçerli; 9 kesir basamaklı net süre ya da talep "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı net süre ve talep geçerli; 33 tam basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; bilinmeyen sütun ve var olan sonuç adı yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: `2.125` → `2.13`, `2.675` → `2.68`, `2.5` → `3`, `1.5` → `2`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan bölümler (`2.12499999`, `2.12500001`, 1/3, 2/3) en yakına.",
    "rounds-to-zero": "Pozitif ama `decimals` basamağında sıfıra yuvarlanan takt `0.00` yazılır; `0.005` → `0.01`.",
    "integral-demand-forms": "Talep `10.0`, `010`, `10.00000000` 10 sayılır; hücreler olduğu gibi kalır.",
    "decimal-forms": "Net süre `027000.0`, `27000.00000000`, `0.50` ve talep `0450` sayısal değeriyle bölünür.",
}
ORNEK_GECERLI = "per-row-takt"
ORNEK_GECERSIZ = "demand-fractional"
OGRETI = ("Takt, müşterinin talep hızıdır: net kullanılabilir süre talebe bölünür. Bölüm kesin kesir olarak "
          "hesaplanır ve yalnız sonda bir kez, tam yarıda sıfırdan uzağa, istenen kesir basamağına yuvarlanır. "
          "Birim dönüştürülmez: dakika verilirse dakika/adet çıkar. Talep tam sayı değerli olmalıdır; sıfır ya da "
          "kesirli talep, tek bir satırda bile olsa, bütün girdiyi geçersiz kılar.")
KAYNAK = ("Takt tanımı: yalın üretimde takt süresi = net kullanılabilir çalışma süresi / müşteri talebi (ör. "
          "Rother ve Shook, Learning to See, 1999). Beklenen değerler beceri koşusundan önce elle uzun bölmeyle "
          "hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile kesin bölüm ve yarım farkı ayrıca "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin bölüm (kesir ya da uzun bölme), sonra `decimals` basamağından sonraki kalan yarıyla
karşılaştırılır; yarı ya da üstü sıfırdan uzağa (yukarı) yuvarlanır. Sonuç tam `decimals` kesir basamağıyla
yazılır; `decimals` 0 ise nokta yok. Sütunlar aksi yazılmadıkça net, talep; sonuç sütunu takt.

Biçim (fabrika ortak kuralı): sonuç `{"table": {...}}`; yeni sütun en sona eklenir, girdi hücreleri aynen kalır.

Sözleşmenin sessiz kaldığı noktalar (bu noktaları sınayan vektör yazılmadı):
- Sonucun tam basamak sınırı yok: `99999999999999999999999999999999.5` / 1, `decimals` 0 → 10^32 (33 basamak)
  geçerli mi geçersiz mi yazılmamış.
- Adı geçmeyen sütunlardaki hücreler için kural yok; vektörlerde bu sütunlar yalnız sıradan etiketlerdir.
- `decimals` `2.0` sözleşmede geçersiz; fakat JSON şemasının `integer` tipi `2.0`'ı kabul eder ve RFC 8785 (JCS)
  `2.0`'ı `2` diye yazar, bu yüzden vectors.json içinde ifade edilemez; vektör yazılmadı.

## per-row-takt
decimals 2. Sütunlar hat, talep, net (talep önce).
H1 27000 / 450 = 60 → 60.00 (sözleşme örneği).
H2 25200 / 380 = 66.3157894… → 3. basamak 5, ardından 789… > 0 → 66.32.
H3 28800 / 7 = 4114.285714… → 3. basamak 5, ardından 714… → 4114.29.
H4 14400 / 1000 = 14.4 → 14.40.

## unit-passthrough
decimals 3. Aynı 7.5 saatlik net süre üç birimde, talep 450.
dk: 450 / 450 = 1 → 1.000 (dakika/adet). sa: 7.5 / 450 = 0.0166666… → 4. basamak 6 → 0.017 (saat/adet).
sn: 27000 / 450 = 60 → 60.000 (saniye/adet). Birim dönüşümü yapılsaydı üçü aynı çıkardı; beklenen farklı.

## decimals-range
decimals 0: 27000/450 = 60 → `60`; 100/3 = 33.33… → `33`; 200/3 = 66.66… → `67`; 5/2 = 2.5 → `3`.
decimals 8: 1/3 = 0.33333333|33… → 0.33333333; 2/3 = 0.66666666|66… → 0.66666667; 1/7 = 0.14285714|28… →
0.14285714; 10/4 = 2.5 → 2.50000000.
decimals 9, -1 (aralık dışı), `"2"` (metin), `true` (mantıksal) → INVALID_INPUT. Satırsız tabloda decimals 9 →
INVALID_INPUT (satır olmasa da doğrulanır).

## net-time-positive
decimals 8: 0.00000001 / 1 = 0.00000001; 0.00000002 / 2 = 0.00000001; 0.00000001 / 2 = 0.000000005 → 8. basamaktan
sonra tam yarı → yukarı → 0.00000001.
Net süre `0`, `-0` (sıfır), `-27000` → INVALID_INPUT (> 0 değil).

## demand-positive-integer
decimals 2: 60 / 1 = 60 → 60.00; 60 / 60 = 1 → 1.00.
Talep `0`, `-0` (> 0 değil), `10.5`, `1.00000001` (tam sayı değil) → INVALID_INPUT.

## fraction-digits-max
decimals 8: 1.12345678 / 1 → 1.12345678; 0.12345678 / 2 = 0.06172839 (kesin) → 0.06172839.
Net süre `1.123456789`, talep `2.000000000` (9 kesir basamağı, desen dışı) → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). decimals 2: N / N = 1 → 1.00; N / 1 = N → N.00;
1 / N = 1.00000000000000000000000000000001 × 10^-32 → 0.00.
Net süre `1` + 32 sıfır (33 basamak) ve talep `1` + 32 sıfır → desen dışı → INVALID_INPUT.

## no-rows
columns [net, talep], rows [] → columns [net, talep, takt], rows [].
Satırsızken bilinmeyen talep sütunu `adet` → INVALID_INPUT; sonuç adı `net` (tabloda var) → INVALID_INPUT.

## half-up-tie
decimals 2: 17/8 = 2.125 → 2.13 (sözleşme örneği); 1/8 = 0.125 → 0.13; 27/200 = 0.135 → 0.14;
2.675 / 1 = 2.675 → 2.68 (ikilik kayan noktada 2.67 çıkardı).
decimals 0: 5/2 = 2.5 → 3; 7/2 = 3.5 → 4; 1/2 = 0.5 → 1; 3/2 = 1.5 → 2.

## not-a-tie
decimals 2: 2.12499999 → 2.12 (yarının altı); 2.12500001 → 2.13 (yarının üstü); 1/3 → 0.33; 2/3 → 0.67.

## rounds-to-zero
decimals 2: 1/1000 = 0.001 → 0.00; 0.004 / 1 → 0.00; 0.005 / 1 tam yarı → 0.01.

## integral-demand-forms
decimals 1: 25 / `10.0` = 2.5 → 2.5; 25 / `010` → 2.5; 25 / `10.00000000` → 2.5; 3 / `1.0` = 3 → 3.0.

## decimal-forms
decimals 2: `027000.0` / 450 = 60 → 60.00; `27000.00000000` / `0450` = 60 → 60.00; `0.50` / 1 → 0.50.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
NT = ["net", "talep"]
NTK = ["net", "talep", "takt"]
N = "9" * 32
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def TK(satirlar, ondalik, sutunlar=NT, net="net", talep="talep", sonuc="takt"):
    return {"table": T(sutunlar, satirlar), "available_time_column": net, "demand_column": talep,
            "output_column": sonuc, "decimals": ondalik}


def SONUC(satirlar, sutunlar=NTK):
    return {"table": T(sutunlar, satirlar)}


def GEC(vid, satirlar, ondalik, sonuclar, covers, case, oracle=None):
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle or covers[0],
            "input": TK(satirlar, ondalik), "expected": SONUC(EK(satirlar, sonuclar))}


def RED(vid, girdi, covers=()):
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


HATLAR = [["H1", "450", "27000"], ["H2", "380", "25200"], ["H3", "7", "28800"], ["H4", "1000", "14400"]]
BIRIM = [["dk", "450", "450"], ["sa", "7.5", "450"], ["sn", "27000", "450"]]
D0 = [["27000", "450"], ["100", "3"], ["200", "3"], ["5", "2"]]
D8 = [["1", "3"], ["2", "3"], ["1", "7"], ["10", "4"]]
VEKTORLER = [
    {"id": "per-row-takt", "case": "typical", "covers": ["per-row-takt"], "oracle": "per-row-takt",
     "input": TK(HATLAR, 2, ["hat", "talep", "net"]),
     "expected": SONUC(EK(HATLAR, ["60.00", "66.32", "4114.29", "14.40"]), ["hat", "talep", "net", "takt"])},
    {"id": "unit-passthrough", "case": "typical", "covers": ["unit-passthrough"], "oracle": "unit-passthrough",
     "input": TK(BIRIM, 3, ["birim", "net", "talep"]),
     "expected": SONUC(EK(BIRIM, ["1.000", "0.017", "60.000"]), ["birim", "net", "talep", "takt"])},
    # sınırlar
    GEC("decimals-zero", D0, 0, ["60", "33", "67", "3"], ["decimals-range"], "boundary"),
    GEC("decimals-eight", D8, 8, ["0.33333333", "0.66666667", "0.14285714", "2.50000000"], ["decimals-range"],
        "boundary"),
    RED("decimals-nine", TK([["60", "1"]], 9), ["decimals-range"]),
    RED("decimals-negative", TK([["60", "1"]], -1), ["decimals-range"]),
    RED("decimals-string", TK([["60", "1"]], "2"), ["decimals-range"]),
    RED("decimals-boolean", TK([["60", "1"]], True), ["decimals-range"]),
    RED("decimals-nine-no-rows", TK([], 9), ["decimals-range", "no-rows"]),
    GEC("net-time-smallest", [["0.00000001", "1"], ["0.00000002", "2"], ["0.00000001", "2"]], 8,
        ["0.00000001", "0.00000001", "0.00000001"], ["net-time-positive"], "boundary"),
    RED("net-time-zero", TK([["60", "1"], ["0", "1"]], 2), ["net-time-positive"]),
    RED("net-time-negative-zero", TK([["-0", "1"]], 2), ["net-time-positive"]),
    RED("net-time-negative", TK([["-27000", "450"]], 2), ["net-time-positive"]),
    GEC("demand-one", [["60", "1"], ["60", "60"]], 2, ["60.00", "1.00"], ["demand-positive-integer"], "boundary"),
    RED("demand-zero", TK([["60", "0"]], 2), ["demand-positive-integer"]),
    RED("demand-negative-zero", TK([["60", "-0"]], 2), ["demand-positive-integer"]),
    RED("demand-fractional", TK([["60", "10"], ["60", "10.5"]], 2), ["demand-positive-integer"]),
    RED("demand-just-above-integer", TK([["60", "1.00000001"]], 2), ["demand-positive-integer"]),
    GEC("fraction-digits-max", [["1.12345678", "1"], ["0.12345678", "2"]], 8, ["1.12345678", "0.06172839"],
        ["fraction-digits-max"], "boundary"),
    RED("net-nine-fraction-digits", TK([["1.123456789", "1"]], 8), ["fraction-digits-max"]),
    RED("demand-nine-fraction-digits", TK([["60", "2.000000000"]], 2), ["fraction-digits-max"]),
    GEC("integer-digits-max", [[N, N], [N, "1"], ["1", N]], 2, ["1.00", N + ".00", "0.00"],
        ["integer-digits-max"], "boundary"),
    RED("net-thirty-three-digits", TK([["1" + "0" * 32, "1"]], 2), ["integer-digits-max"]),
    RED("demand-thirty-three-digits", TK([["60", "1" + "0" * 32]], 2), ["integer-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": TK([], 2), "expected": SONUC([])},
    RED("no-rows-unknown-demand", TK([], 2, talep="adet"), ["no-rows"]),
    RED("no-rows-output-exists", TK([], 2, sonuc="net"), ["no-rows"]),
    # uçlar
    GEC("half-up-tie", [["17", "8"], ["1", "8"], ["27", "200"], ["2.675", "1"]], 2, ["2.13", "0.13", "0.14", "2.68"],
        ["half-up-tie"], "edge"),
    GEC("half-up-tie-integer", [["5", "2"], ["7", "2"], ["1", "2"], ["3", "2"]], 0, ["3", "4", "1", "2"],
        ["decimals-range", "half-up-tie"], "edge", "half-up-tie"),
    GEC("not-a-tie", [["2.12499999", "1"], ["2.12500001", "1"], ["1", "3"], ["2", "3"]], 2,
        ["2.12", "2.13", "0.33", "0.67"], ["not-a-tie"], "edge"),
    GEC("rounds-to-zero", [["1", "1000"], ["0.004", "1"], ["0.005", "1"]], 2, ["0.00", "0.00", "0.01"],
        ["rounds-to-zero"], "edge"),
    GEC("integral-demand-forms", [["25", "10.0"], ["25", "010"], ["25", "10.00000000"], ["3", "1.0"]], 1,
        ["2.5", "2.5", "2.5", "3.0"], ["integral-demand-forms"], "edge"),
    GEC("decimal-forms", [["027000.0", "450"], ["27000.00000000", "0450"], ["0.50", "1"]], 2,
        ["60.00", "60.00", "0.50"], ["decimal-forms"], "edge"),
    # önkoşullar ve şema
    RED("same-input-columns", TK([["60", "1"]], 2, talep="net")),
    RED("output-exists", TK([["60", "1"]], 2, sonuc="talep")),
    RED("row-width", TK([["60", "1"], ["60"]], 2)),
    RED("net-comma", TK([["27000,0", "450"]], 2)),
    RED("demand-text-second-row", TK([["60", "1"], ["60", "abc"]], 2)),
    RED("missing-output-column", {k: v for k, v in TK([["60", "1"]], 2).items() if k != "output_column"}),
    RED("extra-field", {**TK([["60", "1"]], 2), "rounding": "half_up"}),
]
