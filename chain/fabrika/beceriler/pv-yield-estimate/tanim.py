from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pv-yield-estimate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Estimate PV energy per row as E = kWp x H x PR (kWh) from installed power, period plane-of-array "
            "irradiation and performance ratio, appended as a new column of the shared table.")
GOVDE = (
    "Her satırda kurulu güç, dönem ışınım toplamı ve performans oranından dönem enerji üretimini "
    "E = kWp · H · PR (kWh) hesaplar ve `output_column` adıyla tek yeni sütun olarak en sona ekler. Kaynak: "
    "Yr = H / G_STC, Yf = E / P0, PR = Yf / Yr (G_STC = 1 kW/m²) tanımları; NREL/CP-520-37358, Marion ve diğ. "
    "(2005). Bu bir basitleştirmedir: sıcaklık, gölge, kirlenme, kablo ve inverter kayıpları ayrı modellenmez, "
    "hepsi kullanıcının verdiği PR içindedir. Beceri ışınım hesaplamaz; H kullanıcıdan gelir (eğik modül "
    "düzleminde dönem toplamı).\n\n"
    "Girdi: `table`, `power_column`, `irradiation_column`, `pr_column`, `output_column`, `decimals` (0–8 JSON tam "
    "sayısı); başka alan yok, beşi de zorunlu; üç girdi sütunu adı birbirinden farklı.\n\n"
    "- Birimler: kWp (STC'de DC kurulu güç), H kWh/m² (dönem toplamı), PR birimsiz oran (%80 için `0.8`). "
    "Sonuç kWh; birim dönüşümü yok.\n"
    "- Değer koşulları (her satırda; ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, `-0` sıfırdır): "
    "kWp > 0; H ≥ 0; 0 < PR ≤ 1.\n"
    "- E kesin hesaplanır (ara yuvarlama ve kayan nokta yok), sonra `decimals` kesir basamağına `half_up` (tam "
    "yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); "
    "`-0` yazılmaz. Yuvarlanmış sonuç 32 tam basamağı aşarsa (elde dahil) girdi geçersizdir.\n"
    "- `decimals` satır olmasa da doğrulanır. Satırlar bağımsızdır; toplama ve gruplama yoktur.\n"
    "- Çıktı: girdi sütunları aynı sırada ve içerikte, en sonda `output_column`; satır sırası değişmez. Satırsız "
    "tablo: yalnız sütun adı eklenir.\n"
    "- Sütun adları birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma yok; `\" \"` sıradan bir addır, `\"\"` "
    "geçersiz). `output_column` tabloda varsa girdi geçersizdir.\n"
    "- Ortak tablo: `columns` en az bir öğeli, boş olmayan, benzersiz dizgiler; her satır başlık genişliğinde; "
    "bütün hücreler dizgi. Yalnız adı geçen üç sütunun hücreleri denetlenir; diğerleri aynen kopyalanır.\n\n"
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "power_column", "irradiation_column", "pr_column", "output_column", "decimals"],
    "description": "Tablo, kWp, ışınım (kWh/m²) ve PR sütunlarının adları, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "power_column": SUTUN_ADI, "irradiation_column": SUTUN_ADI, "pr_column": SUTUN_ADI,
        "output_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["annual-sites", "monthly-series"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "irradiation-zero", "no-rows",
            "power-positive", "pr-range"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-column-names", "half-up-tie", "negative-zero", "not-a-tie",
         "unchecked-columns"]
KAPSAM = {
    "monthly-series": "İki saha, aylık H ve PR; ara çarpım kesin, sonuç 2 kesir basamağı.",
    "annual-sites": "Yıllık H ile üç saha, `decimals` 0 (nokta yazılmaz), biri tam yarı.",
    "decimals-range": "`decimals` 0 ve 8 geçerli; 9 ve -1 INVALID_INPUT, 9 satırsız tabloda da.",
    "power-positive": "kWp `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "irradiation-zero": "H `0`, `-0` ve `0.00000001` geçerli (0 üretim); `-0.00000001` INVALID_INPUT.",
    "pr-range": "PR `1`, `1.0`, `1.00000000` ve `0.00000001` geçerli; `1.00000001` ve `0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla ya da yuvarlama eldesiyle 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin çarpılır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` adı eklenir; tabloda var olan çıkış adı yine geçersiz.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 0.125 → 0.13, 1.125 → 1.13, 2.525 → 2.53, 0.005 → 0.01.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan çarpımlar en yakına: 0.12499999 → 0.12, 0.12500001 → 0.13.",
    "negative-zero": "H `-0` ya da `-0.00000000` ile sonuç `0` yazılır, `-0` değil.",
    "equal-decimal-forms": "`05.50`, `0100`, `002.50`, `1.00000000`, `-0.0` sayısal değeriyle çarpılır; hücreler "
                           "olduğu gibi kalır.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, boşluk, `abc`, `1e3`, `-5` hücreleri aynen kopyalanır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı hesaplanır; toplanmaz, birleştirilmez.",
    "exact-column-names": "`kWp` ile `kwp` farklı; `\" \"` sıradan bir ad; `KWP` çıkış adı tablodaki `kwp` ve "
                          "`kWp` ile çakışmaz.",
}
ORNEK_GECERLI = "monthly-series"
ORNEK_GECERSIZ = "pr-above-one"
OGRETI = ("Dönem enerjisi E = kWp · H · PR'dir: STC ışınımı 1 kW/m² olduğundan H (kWh/m²) referans verim saatine "
          "eşittir. Üç değer kesin çarpılır ve yalnız sonda bir kez `half_up` ile yuvarlanır. kWp sıfırdan büyük, H "
          "sıfır ya da büyük, PR 0'dan büyük ve en çok 1 olmalıdır; tek bir bozuk hücre bütün girdiyi reddeder.")
KAYNAK = ("Formül: Yr = H / G_STC, Yf = E / P0, PR = Yf / Yr (G_STC = 1 kW/m²) tanımlarından E = P0 · H · PR; "
          "NREL/CP-520-37358, B. Marion ve diğ., \"Performance Parameters for Grid-Connected PV Systems\" (2005). "
          "Beklenen sonuçlar beceri koşusundan önce elle çarpılarak hesaplandı; yalnız aritmetik denetimi için "
          "ayrıca `fractions.Fraction` ile kesin çarpım ve yarım karşılaştırması yapıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: E = kWp · H · PR kesin çarpıldı, sonra `decimals` basamağından sonraki kalan yarıyla
karşılaştırıldı; tam yarıda ve üstünde sıfırdan uzağa (`half_up`). Sonuç tam `decimals` kesir basamağıyla yazılır.

Varsayımlar ve notlar (sözleşmenin açık söylemediği ya da vektörle sınanmayan noktalar):
- Sözleşme `power_column`, `irradiation_column` ve `pr_column` adlarının tabloda bulunması gerektiğini açıkça
  yazmıyor (pv-string-sizing yazıyor). Bu yüzden tabloda olmayan girdi sütunu için vektör yazılmadı.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve
  girdi geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı. Metin `"2"` vektörü yazıldı.
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.

## monthly-series
decimals 2. Konya ocak: 10 · 85.4 = 854; 854 · 0.82 = 700.28 → 700.28.
Konya temmuz: 10 · 231.75 = 2317.5; 2317.5 · 0.78 = 1807.65 → 1807.65.
Izmir ocak: 7.2 · 72.3 = 520.56; 520.56 · 0.8 = 416.448 → 3. basamak 8 → 416.45.
Izmir temmuz: 7.2 · 225.6 = 1624.32; 1624.32 · 0.765 = 1242.6048 → 1242.60.
`not` sütunu (`x`, boş, `-`, `abc`) denetlenmez, aynen kopyalanır.

## annual-sites
decimals 0. A: 4.5 · 1650 = 7425; 7425 · 0.81 = 6014.25 → 6014.
B: 100 · 1820.5 = 182050; 182050 · 0.79 = 143819.5 → tam yarı → 143820.
C: 0.6 · 1700 = 1020; 1020 · 0.85 = 867 → 867.

## decimals-range
decimals 8: 1 · 1 · 0.33333333 = 0.33333333; 3 · 1 · 0.33333333 = 0.99999999; 1.5 · 0.1 · 0.7 = 0.105 →
0.10500000; 0.5 · 0.00000001 · 0.5 = 0.0000000025 → 9. basamak 2 < 5 → 0.00000000;
0.5 · 0.00000003 · 1 = 0.000000015 → tam yarı → 0.00000002.
decimals 0: annual-sites. decimals 9, -1 → INVALID_INPUT; satırsız tabloda decimals 9 → INVALID_INPUT.

## power-positive
kWp 0.00000001, H 1000, PR 1 → 0.00001 → decimals 8 → 0.00001000. kWp `0` ya da `-0` (= 0, > 0 değil) →
INVALID_INPUT.

## irradiation-zero
decimals 8. 3 · 0 · 0.8 = 0 → 0.00000000; 3 · (-0) · 0.8 = 0 → 0.00000000 (`-0` yazılmaz);
1 · 0.00000001 · 1 = 0.00000001. H `-0.00000001` (< 0) → INVALID_INPUT.

## pr-range
kWp 2, H 50, decimals 8: PR `1`, `1.0`, `1.00000000` → 100 → 100.00000000; PR 0.00000001 → 0.000001 →
0.00000100. PR `1.00000001` (> 1) ve `0` (0 < PR değil) → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz), decimals 0. N · 1 · 1 = N → N (32 basamak).
N.4 · 1 · 1 = N.4 → N. 1 · N · 0.5 = 49999999999999999999999999999999.5 → tam yarı → 5 ve 31 sıfır (32 basamak).
N · 10 · 1 = 10N (33 basamak) → INVALID_INPUT. N.5 · 1 · 1 → yuvarlama eldesiyle 10^32 (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
decimals 8. 1.12345678 · 1 · 1 → 1.12345678. 0.00000001 · 0.00000001 · 0.00000001 = 10^-24 → 0.00000000.
H `1.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [kwp, h, pr], rows [] → columns [kwp, h, pr, e], rows []. Satırsız tabloda `output_column` `pr`
(tabloda var) → INVALID_INPUT.

## half-up-tie
decimals 2. 1 · 0.5 · 0.25 = 0.125 → 0.13; 3 · 0.5 · 0.75 = 1.125 → 1.13; 5 · 1.01 · 0.5 = 2.525 → 2.53;
1 · 0.01 · 0.5 = 0.005 → 0.01. (half_even olsaydı 0.12, 1.12, 2.52, 0.00 olurdu.)

## not-a-tie
decimals 2. 1 · 0.12499999 · 1 → 0.12; 1 · 0.12500001 · 1 → 0.13; 1 · 1 · 0.33333333 → 0.33;
2 · 1 · 0.33333333 = 0.66666666 → 0.67; 3 · 1 · 0.66666667 = 2.00000001 → 2.00.

## negative-zero
decimals 0. 5 · (-0) · 0.8 = 0 → `0`; 5 · (-0.00000000) · 0.8 = 0 → `0`.

## equal-decimal-forms
decimals 1. `05.50` · `0100` · `0.80` = 5.5 · 100 · 0.8 = 440 → 440.0; `1.00000000` · `002.50` · `1.0` = 2.5 →
2.5; `0010` · `-0.0` · `0.5` = 0 → 0.0. Girdi hücreleri olduğu gibi kalır.

## unchecked-columns
decimals 2. 2 · 100 · 0.8 = 160 → 160.00 (iki satır). Diğer sütunlarda ``, ` `, `abc`, `1e3`, `-5` kopyalanır.

## duplicate-rows
decimals 2. A satırı iki kez: 2 · 100 · 0.8 = 160 → 160.00 ve 160.00 (toplanmaz). B: 3.75 · 120.4 = 451.5;
451.5 · 0.86 = 388.29 → 388.29.

## exact-column-names
columns [kWp, kwp, " ", PR]; power `kwp`, irradiation `" "`, pr `PR`, output `KWP`. `kWp` sütunundaki `abc`
denetlenmez. 4 · 250 · 0.8 = 800 → decimals 1 → 800.0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def Y(tablo, ondalik, guc="kwp", isinim="h", pr="pr", cikis="e"):
    return {"table": tablo, "power_column": guc, "irradiation_column": isinim, "pr_column": pr,
            "output_column": cikis, "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
K = ["kwp", "h", "pr"]
KE = ["kwp", "h", "pr", "e"]
N = "9" * 32


def TEK(id_, case, covers, oracle, satirlar, ondalik, sonuclar=None):
    v = {"id": id_, "case": case, "covers": covers, "oracle": oracle, "input": Y(T(K, satirlar), ondalik)}
    if sonuclar is not None:
        v["expected"] = SONUC(KE, EK(satirlar, sonuclar))
    return v


INV = "sozlesme"
AYLIK_S = ["site", "ay", "kwp", "h_kwhm2", "pr", "not"]
AYLIK = [["Konya", "ocak", "10", "85.4", "0.82", "x"], ["Konya", "temmuz", "10", "231.75", "0.78", ""],
         ["Izmir", "ocak", "7.2", "72.3", "0.8", "-"], ["Izmir", "temmuz", "7.2", "225.6", "0.765", "abc"]]
YILLIK = [["A", "4.5", "1650", "0.81"], ["B", "100", "1820.5", "0.79"], ["C", "0.6", "1700", "0.85"]]
SEKIZ = [["1", "1", "0.33333333"], ["3", "1", "0.33333333"], ["1.5", "0.1", "0.7"], ["0.5", "0.00000001", "0.5"],
         ["0.5", "0.00000003", "1"]]
YARI = [["1", "0.5", "0.25"], ["3", "0.5", "0.75"], ["5", "1.01", "0.5"], ["1", "0.01", "0.5"]]
YAKIN = [["1", "0.12499999", "1"], ["1", "0.12500001", "1"], ["1", "1", "0.33333333"], ["2", "1", "0.33333333"],
         ["3", "1", "0.66666667"]]
DIGER_S = ["a", "kwp", "b", "h", "pr", "c"]
DIGER = [["", "2", " ", "100", "0.8", "abc"], ["1e3", "2", "-5", "100", "0.8", "0,5"]]
CIFT_S = ["dizi", "kwp", "h", "pr"]
CIFT = [["A", "2", "100", "0.8"], ["A", "2", "100", "0.8"], ["B", "3.75", "120.4", "0.86"]]
AD_S = ["kWp", "kwp", " ", "PR"]
GECERLI1 = [["1", "1", "1"]]
VEKTORLER = [
    {"id": "monthly-series", "case": "typical", "covers": ["monthly-series", "unchecked-columns"],
     "oracle": "monthly-series",
     "input": Y(T(AYLIK_S, AYLIK), 2, isinim="h_kwhm2", cikis="e_kwh"),
     "expected": SONUC(AYLIK_S + ["e_kwh"], EK(AYLIK, ["700.28", "1807.65", "416.45", "1242.60"]))},
    {"id": "annual-sites", "case": "typical", "covers": ["annual-sites", "decimals-range", "half-up-tie"],
     "oracle": "annual-sites",
     "input": Y(T(["saha", "kwp", "h", "pr"], YILLIK), 0, cikis="yillik_kwh"),
     "expected": SONUC(["saha", "kwp", "h", "pr", "yillik_kwh"], EK(YILLIK, ["6014", "143820", "867"]))},
    # sınırlar
    TEK("decimals-eight", "boundary", ["decimals-range"], "decimals-range", SEKIZ, 8,
        ["0.33333333", "0.99999999", "0.10500000", "0.00000000", "0.00000002"]),
    TEK("decimals-nine", "invalid", ["decimals-range"], INV, GECERLI1, 9),
    TEK("decimals-negative", "invalid", ["decimals-range"], INV, GECERLI1, -1),
    TEK("decimals-nine-no-rows", "invalid", ["decimals-range", "no-rows"], INV, [], 9),
    TEK("power-min", "boundary", ["power-positive"], "power-positive", [["0.00000001", "1000", "1"]], 8,
        ["0.00001000"]),
    TEK("power-zero", "invalid", ["power-positive"], INV, [["1", "1", "1"], ["0", "1000", "0.8"]], 2),
    TEK("power-negative-zero", "invalid", ["power-positive"], INV, [["-0", "1000", "0.8"]], 2),
    TEK("irradiation-zero", "boundary", ["irradiation-zero", "negative-zero"], "irradiation-zero",
        [["3", "0", "0.8"], ["3", "-0", "0.8"], ["1", "0.00000001", "1"]], 8,
        ["0.00000000", "0.00000000", "0.00000001"]),
    TEK("irradiation-negative", "invalid", ["irradiation-zero"], INV, [["3", "-0.00000001", "0.8"]], 8),
    TEK("pr-range", "boundary", ["pr-range"], "pr-range",
        [["2", "50", "1"], ["2", "50", "1.0"], ["2", "50", "1.00000000"], ["2", "50", "0.00000001"]], 8,
        ["100.00000000", "100.00000000", "100.00000000", "0.00000100"]),
    TEK("pr-above-one", "invalid", ["pr-range"], INV, [["5", "1500", "0.8"], ["1", "0.5", "1.00000001"]], 2),
    TEK("pr-zero", "invalid", ["pr-range"], INV, [["5", "1500", "0"]], 2),
    TEK("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max",
        [[N, "1", "1"], [N + ".4", "1", "1"], ["1", N, "0.5"]], 0, [N, N, "5" + "0" * 31]),
    TEK("integer-digits-over", "invalid", ["integer-digits-max"], INV, [[N, "10", "1"]], 0),
    TEK("integer-digits-over-by-rounding", "invalid", ["integer-digits-max"], INV, [[N + ".5", "1", "1"]], 0),
    TEK("fraction-digits-max", "boundary", ["fraction-digits-max"], "fraction-digits-max",
        [["1.12345678", "1", "1"], ["0.00000001", "0.00000001", "0.00000001"]], 8, ["1.12345678", "0.00000000"]),
    TEK("fraction-digits-over", "invalid", ["fraction-digits-max"], INV, [["1", "1.123456789", "1"]], 8),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": Y(T(K, []), 2), "expected": SONUC(KE, [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": INV,
     "input": Y(T(K, []), 2, cikis="pr")},
    # uçlar
    TEK("half-up-tie", "edge", ["half-up-tie"], "half-up-tie", YARI, 2, ["0.13", "1.13", "2.53", "0.01"]),
    TEK("not-a-tie", "edge", ["not-a-tie"], "not-a-tie", YAKIN, 2, ["0.12", "0.13", "0.33", "0.67", "2.00"]),
    TEK("negative-zero", "edge", ["negative-zero"], "negative-zero",
        [["5", "-0", "0.8"], ["5", "-0.00000000", "0.8"]], 0, ["0", "0"]),
    TEK("equal-decimal-forms", "edge", ["equal-decimal-forms"], "equal-decimal-forms",
        [["05.50", "0100", "0.80"], ["1.00000000", "002.50", "1.0"], ["0010", "-0.0", "0.5"]], 1,
        ["440.0", "2.5", "0.0"]),
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": Y(T(DIGER_S, DIGER), 2), "expected": SONUC(DIGER_S + ["e"], EK(DIGER, ["160.00", "160.00"]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": Y(T(CIFT_S, CIFT), 2), "expected": SONUC(CIFT_S + ["e"], EK(CIFT, ["160.00", "160.00", "388.29"]))},
    {"id": "exact-column-names", "case": "edge", "covers": ["exact-column-names"], "oracle": "exact-column-names",
     "input": Y(T(AD_S, [["abc", "4", "250", "0.8"]]), 1, isinim=" ", pr="PR", cikis="KWP"),
     "expected": SONUC(AD_S + ["KWP"], [["abc", "4", "250", "0.8", "800.0"]])},
    # önkoşullar ve şema
    {"id": "same-input-columns", "case": "invalid", "oracle": INV,
     "input": Y(T(K, [["1", "1", "1"]]), 2, isinim="kwp")},
    {"id": "output-exists", "case": "invalid", "oracle": INV, "input": Y(T(K, [["1", "1", "1"]]), 2, cikis="h")},
    {"id": "empty-output-name", "case": "invalid", "oracle": INV, "input": Y(T(K, [["1", "1", "1"]]), 2, cikis="")},
    {"id": "duplicate-header", "case": "invalid", "oracle": INV,
     "input": Y(T(["kwp", "h", "pr", "h"], [["1", "1", "1", "1"]]), 2)},
    {"id": "row-width", "case": "invalid", "oracle": INV, "input": Y(T(K, [["1", "1", "1"], ["1", "1"]]), 2)},
    {"id": "number-cell", "case": "invalid", "oracle": INV,
     "input": Y(T(["kwp", "h", "pr", "not"], [["1", "1", "1", 5]]), 2)},
    TEK("empty-cell", "invalid", [], INV, [["5", "1500", "0.8"], ["1", "0.5", ""]], 2),
    TEK("plus-sign", "invalid", [], INV, [["+5", "1500", "0.8"]], 2),
    TEK("comma-decimal", "invalid", [], INV, [["5", "1500", "0,8"]], 2),
    {"id": "decimals-string", "case": "invalid", "oracle": INV, "input": Y(T(K, [["1", "1", "1"]]), "2")},
    {"id": "missing-field", "case": "invalid", "oracle": INV,
     "input": {k: v for k, v in Y(T(K, [["1", "1", "1"]]), 2).items() if k != "pr_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": INV, "input": {**Y(T(K, []), 2), "rounding": "half_up"}},
]
