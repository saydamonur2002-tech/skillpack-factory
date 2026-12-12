from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cnc-cutting-time"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the machining time in minutes per operation row from tool path length and feed (t = L / (f*n) "
            "or t = L / vf), exactly, and append it rounded half-up as a new column of the shared table.")
GOVDE = (
    "Her işlem satırında kesme yolu boyunu ilerleme hızına bölerek kesme süresini (dakika) hesaplar ve "
    "`output_column` adıyla tablonun sonuna ekler. Tornalama/delme: t = L / (f·n) (devir başına ilerleme f, devir "
    "n); frezeleme: t = L / vf (dakikadaki ilerleme). Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `length_column`, `output_column`, `decimals` (0–8 JSON tam sayısı) zorunlu; "
    "`feed_per_rev_column` ile `spindle_speed_column` ya ikisi birlikte verilir ya hiçbiri; `feed_rate_column` "
    "isteğe bağlı; iki yoldan en az biri verilir; başka alan yoktur.\n\n"
    "- Birimler: L ve f aynı uzunluk biriminde, n dev/dak, vf uzunluk/dak; sonuç dakikadır; birim dönüşümü yok. "
    "L yaklaşma ve taşma dahil toplam yoldur; paso sayısı ve yan süreler modellenmez.\n"
    "- Yalnız f ve n verilmişse her satırda ikisi dolu ondalık metindir; yalnız vf verilmişse vf dolu ondalık "
    "metindir. Üçü birlikte verilmişse her satır tam olarak ya (f, n dolu, vf `\"\"`) ya da (f, n `\"\"`, vf "
    "dolu) olmalıdır; başka her bileşim geçersizdir. Boş yalnız `\"\"` dizgisidir; `\" \"` boş sayılmaz ve "
    "geçersizdir. L hücresi hiçbir zaman boş olamaz.\n"
    "- L, f, n, vf > 0 (sıfır, `-0` ve negatif geçersiz). Ondalık metin deseni "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`.\n"
    "- Hesap kesin kesirdir; bölüm `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır "
    "ve tam o kadar basamakla yazılır (`decimals` 0 ise nokta yok). Sıfıra yuvarlanan sonuç `0`, `0.00` gibi "
    "yazılır. Yuvarlanmış sonuç ≥ 10^32 ise girdi geçersizdir. `decimals` satır olmasa da doğrulanır.\n\n"
    "Önkoşullar: adlar boş olmayan dizgilerdir, kırpma yok, harf duyarlı; verilen girdi sütunları tabloda var ve "
    "birbirinden farklı; `output_column` tabloda yok; her satır başlık genişliğinde. Adı geçmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun "
    "adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "length_column", "output_column", "decimals"],
    "description": "Tablo, yol boyu sütunu, ilerleme sütunları (f ve n çifti ve/veya vf), yeni sütun adı, kesir basamağı.",
    "properties": {
        "table": TABLO, "length_column": SUTUN_ADI, "feed_per_rev_column": SUTUN_ADI,
        "spindle_speed_column": SUTUN_ADI, "feed_rate_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
    "dependentRequired": {"feed_per_rev_column": ["spindle_speed_column"],
                          "spindle_speed_column": ["feed_per_rev_column"]},
    "anyOf": [{"required": ["feed_per_rev_column"]}, {"required": ["feed_rate_column"]}],
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["feed-per-rev", "feed-rate", "mixed-operations"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-values"]
UCLAR = ["blank-is-not-empty", "equal-decimal-forms", "half-up-tie", "mixed-row-shape", "names-literal",
         "rounds-to-zero"]
KAPSAM = {
    "feed-per-rev": "Yalnız f ve n: t = L / (f·n), mm ve inç değerleri aynı formülle; adı geçmeyen sütun "
                    "denetlenmez.",
    "feed-rate": "Yalnız vf: t = L / vf.",
    "mixed-operations": "Üç sütun birlikte: satır başına tornalama (f, n dolu, vf boş) ya da frezeleme (f, n boş, "
                        "vf dolu); aynı parça adı birden çok satırda.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT; satırsız tabloda 9 da "
                      "INVALID_INPUT.",
    "positive-values": "En küçük pozitif `0.00000001` L ve vf geçerli; L `0`, L `-0`, n `-1200`, vf `-0.0` "
                       "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli (`decimals` 0 ve 8); bölmeyle ya da yuvarlamayla "
                          "10^32'ye ulaşan sonuç INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; adlar ve `decimals` yine denetlenir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.625 → 0.63, 0.125 → 0.13, 0.005 → 0.01; yarıya yakın ama yarı "
                   "olmayan bölümler en yakına.",
    "rounds-to-zero": "Sıfıra yuvarlanan pozitif süre `0` / `0.00` yazılır.",
    "mixed-row-shape": "Karışık listede üçü dolu, üçü boş, f ve vf dolu, yalnız f dolu satır INVALID_INPUT; "
                       "yalnız f-n yolunda boş n hücresi INVALID_INPUT; L boş INVALID_INPUT.",
    "blank-is-not-empty": "Yalnız boşluk içeren hücre (`\" \"`) boş sayılmaz; karışık listede INVALID_INPUT.",
    "equal-decimal-forms": "`0120`, `0.20`, `01000`, `120.000`, `1000.0`, `0400.0` gibi yazımlar sayısal "
                           "değerle hesaplanır; hücreler olduğu gibi kalır.",
    "names-literal": "Ad `\" \"` geçerli ve birebir aranır; `L` ile `l` farklı sütunlardır.",
}
ORNEK_GECERLI = "mixed-operations"
ORNEK_GECERSIZ = "mixed-feed-and-rate"
OGRETI = ("Kesme süresi yol boyunun ilerleme hızına bölümüdür: tornalama ve delmede ilerleme hızı devir başına "
          "ilerleme ile devrin çarpımıdır (f·n), frezelemede doğrudan dakikadaki ilerlemedir (vf). Bölüm kesin "
          "kesir olarak hesaplanır ve yalnız sonda bir kez `half_up` ile yuvarlanır. Karışık işlem listesinde her "
          "satır iki yoldan tam olarak birini doldurur.")
KAYNAK = ("Formül: ABD Ordusu TC 9-524 \"Fundamentals of Machine Tools\" (ABD hükümeti belgesi, kamu malı) "
          "ilerleme ve devir tanımlarından t = L / (f·n) ve t = L / vf. Yuvarlama: ondalık basamağa uygulanmış "
          "roundTiesToAway (IEEE 754-2008). Beklenen sonuçlar beceri koşusundan önce elle (kesir sadeleştirme ve "
          "uzun bölme) hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile kesin bölüm ve yarım "
          "farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin bölüm (L / (f·n) ya da L / vf, kesir sadeleştirme ve uzun bölme), sonra `decimals`
basamağından sonraki kalanın yarıyla karşılaştırılması; tam yarıda sıfırdan uzağa (`half_up`). N = 32 tane 9.

Varsayımlar: yok; aşağıdaki her beklenti sözleşmenin açık bir maddesine dayanır. Sözleşmenin sessiz kaldığı
noktalar için vektör yazılmadı.

## mixed-operations
Sütunlar part, op, L, f, n, vf; decimals 3.
A1 turn: 60 / (0.12·500) = 60 / 60 = 1 → 1.000. A1 mill: 180 / 240 = 0.75 → 0.750.
A2 drill (vf yolu): 45.5 / 91 = 0.5 → 0.500. A2 turn: 3 / (0.05·2400) = 3 / 120 = 0.025 → 0.025.

## feed-per-rev
Yalnız f ve n, decimals 3; op sütunundaki `""` ve `x` denetlenmez.
50 / (0.1·500) = 50 / 50 = 1 → 1.000. 85.5 / (0.25·1200) = 85.5 / 300 = 0.285 → 0.285.
200 / (0.3·700) = 200 / 210 = 0.952380… → 4. basamak 3 → 0.952. İnç: 12.7 / (0.004·1500) = 12.7 / 6 =
2.11666… → 4. basamak 6 → 2.117.

## feed-rate
Yalnız vf, decimals 2. 300 / 1200 = 0.25 → 0.25. 1000 / 350 = 2.857142… → 2.86. 75 / 40 = 1.875 → 1.88.
2400 / 2400 = 1 → 1.00.

## decimals-range
decimals 0, vf yolu: 7/2 = 3.5 → 4; 5/2 = 2.5 → 3 (half_up; half_even 2 verirdi); 1/3 = 0.333… → 0;
2/3 = 0.666… → 1. Nokta yazılmaz.
decimals 8, f-n yolu: 1/(1·7) = 0.14285714|2857… → 0.14285714; 2/(1·7) = 0.28571428|5714… → 0.28571429;
1/(0.00000001·100000000) = 1/1 → 1.00000000; 1/(3·1) = 0.33333333|33… → 0.33333333.
decimals 9 ve -1 aralık dışı → INVALID_INPUT; satırsız tabloda decimals 9 → INVALID_INPUT.

## positive-values
Karışık liste, decimals 8: 0.00000001 / (1·1) = 0.00000001 → 0.00000001; 1 / 0.00000001 = 100000000 →
100000000.00000000. L `0`, L `-0`, n `-1200`, vf `-0.0` (sıfır) → INVALID_INPUT.

## integer-digits-max
vf yolu, decimals 0: N / 1 = N → N; N.4 / 1 = N.4 → N (0.4 < 0.5).
decimals 8: N.99999999 / 1 = N.99999999 (< 10^32) → N.99999999.
N / 0.1 = 10N (33 basamak) → INVALID_INPUT. N.5 / 1, decimals 0 → N + 1 = 10^32 → INVALID_INPUT.
N.99999999 / 1, decimals 7 → 7. basamaktan sonra 9 → yukarı → 10^32 → INVALID_INPUT.

## fraction-digits-max
vf yolu, decimals 0: 0.00000003 / 0.00000001 = 3 → 3. Hücre `0.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [L, f, n], rows [] → columns [L, f, n, t], rows []. Satırsızken bilinmeyen vf sütunu ve decimals 9 →
INVALID_INPUT.

## half-up-tie
vf yolu, decimals 2: 250/400 = 0.625 → 0.63; 1/8 = 0.125 → 0.13; 27/200 = 0.135 → 0.14; 1/200 = 0.005 → 0.01;
0.12499999/1 → 0.12 (yarının altı); 0.12500001/1 → 0.13 (yarının üstü).

## rounds-to-zero
vf yolu, decimals 2: 0.00000001 / N ≈ 10^-40 → 0.00; 0.004 / 1 → 0.00; 0.005 / 1 tam yarı → 0.01.

## mixed-row-shape
Karışık listede (part, op, L, f, n, vf) ikinci satır sırasıyla [üçü dolu], [üçü boş], [f ve vf dolu, n boş],
[yalnız f dolu] → INVALID_INPUT. Yalnız f-n yolunda n hücresi `""` → INVALID_INPUT. L hücresi `""` →
INVALID_INPUT.

## blank-is-not-empty
Karışık listede f, n dolu ve vf `" "` → `" "` boş değil ve desene uymaz → INVALID_INPUT.

## equal-decimal-forms
f-n yolu, decimals 2: `0120` / (`0.20`·`01000`) = 120 / 200 = 0.6 → 0.60; `120.000` / (`0.2`·`1000.0`) =
0.6 → 0.60. Hücreler olduğu gibi kalır.

## names-literal
columns [L, l, " "]; length_column `l`, feed_rate_column `" "`. L sütunundaki `abc` adı geçmediği için
denetlenmez. 10 / 4 = 2.5, decimals 1 → 2.5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def FN(satirlar, ondalik, sutunlar=("L", "f", "n"), cikis="t", **ek):
    return {"table": T(list(sutunlar), satirlar), "length_column": "L", "feed_per_rev_column": "f",
            "spindle_speed_column": "n", "output_column": cikis, "decimals": ondalik, **ek}


def VF(satirlar, ondalik, sutunlar=("L", "vf"), cikis="t", **ek):
    return {"table": T(list(sutunlar), satirlar), "length_column": "L", "feed_rate_column": "vf",
            "output_column": cikis, "decimals": ondalik, **ek}


KARISIK_S = ["part", "op", "L", "f", "n", "vf"]


def KR(satirlar, ondalik=3, **ek):
    return {"table": T(KARISIK_S, satirlar), "length_column": "L", "feed_per_rev_column": "f",
            "spindle_speed_column": "n", "feed_rate_column": "vf", "output_column": "t_min", "decimals": ondalik,
            **ek}


N = "9" * 32
KARISIK = [["A1", "turn", "60", "0.12", "500", ""], ["A1", "mill", "180", "", "", "240"],
           ["A2", "drill", "45.5", "", "", "91"], ["A2", "turn", "3", "0.05", "2400", ""]]
DEVIR = [["50", "0.1", "500", "D1", ""], ["85.5", "0.25", "1200", "D2", "x"], ["200", "0.3", "700", "D3", ""],
         ["12.7", "0.004", "1500", "inch", ""]]
FREZE = [["300", "1200"], ["1000", "350"], ["75", "40"], ["2400", "2400"]]
SIFIR = [["7", "2"], ["5", "2"], ["1", "3"], ["2", "3"]]
SEKIZ = [["1", "1", "7"], ["2", "1", "7"], ["1", "0.00000001", "100000000"], ["1", "3", "1"]]
YARI = [["250", "400"], ["1", "8"], ["27", "200"], ["1", "200"], ["0.12499999", "1"], ["0.12500001", "1"]]
KISA = [["P1", "turn", "120", "0.2", "1000", ""]]
VEKTORLER = [
    {"id": "mixed-operations", "case": "typical", "covers": ["mixed-operations"], "oracle": "mixed-operations",
     "input": KR(KARISIK),
     "expected": SONUC(KARISIK_S + ["t_min"], EK(KARISIK, ["1.000", "0.750", "0.500", "0.025"]))},
    {"id": "feed-per-rev", "case": "typical", "covers": ["feed-per-rev"], "oracle": "feed-per-rev",
     "input": FN(DEVIR, 3, ("L", "f", "n", "op", "note")),
     "expected": SONUC(["L", "f", "n", "op", "note", "t"], EK(DEVIR, ["1.000", "0.285", "0.952", "2.117"]))},
    {"id": "feed-rate", "case": "typical", "covers": ["feed-rate"], "oracle": "feed-rate",
     "input": VF(FREZE, 2), "expected": SONUC(["L", "vf", "t"], EK(FREZE, ["0.25", "2.86", "1.88", "1.00"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "rounds-to-zero"],
     "oracle": "decimals-range", "input": VF(SIFIR, 0),
     "expected": SONUC(["L", "vf", "t"], EK(SIFIR, ["4", "3", "0", "1"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": FN(SEKIZ, 8),
     "expected": SONUC(["L", "f", "n", "t"], EK(SEKIZ, ["0.14285714", "0.28571429", "1.00000000", "0.33333333"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": VF([["1", "3"]], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": VF([["1", "3"]], -1)},
    {"id": "positive-min", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-values",
     "input": KR([["P", "a", "0.00000001", "1", "1", ""], ["P", "b", "1", "", "", "0.00000001"]], 8),
     "expected": SONUC(KARISIK_S + ["t_min"], [["P", "a", "0.00000001", "1", "1", "", "0.00000001"],
                                              ["P", "b", "1", "", "", "0.00000001", "100000000.00000000"]])},
    {"id": "length-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": VF([["10", "4"], ["0", "4"]], 2)},
    {"id": "length-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": VF([["-0", "4"]], 2)},
    {"id": "speed-negative", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": FN([["120", "0.2", "-1200"]], 2)},
    {"id": "feed-rate-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": KR(KISA + [["P1", "mill", "250", "", "", "-0.0"]], 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": VF([[N, "1"], [N + ".4", "1"]], 0),
     "expected": SONUC(["L", "vf", "t"], [[N, "1", N], [N + ".4", "1", N]])},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": VF([[N + ".99999999", "1"]], 8),
     "expected": SONUC(["L", "vf", "t"], [[N + ".99999999", "1", N + ".99999999"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": VF([[N, "0.1"]], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": VF([[N + ".5", "1"]], 0)},
    {"id": "integer-digits-over-by-rounding-fraction", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": VF([[N + ".99999999", "1"]], 7)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": VF([["0.00000003", "0.00000001"]], 0),
     "expected": SONUC(["L", "vf", "t"], [["0.00000003", "0.00000001", "3"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": VF([["0.123456789", "1"]], 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": FN([], 2), "expected": SONUC(["L", "f", "n", "t"], [])},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": FN([], 9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": VF([], 2, ("L", "f"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": VF(YARI, 2), "expected": SONUC(["L", "vf", "t"], EK(YARI, ["0.63", "0.13", "0.14", "0.01", "0.12",
                                                                       "0.13"]))},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["half-up-tie", "rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": VF([["0.00000001", N], ["0.004", "1"], ["0.005", "1"]], 2),
     "expected": SONUC(["L", "vf", "t"], [["0.00000001", N, "0.00"], ["0.004", "1", "0.00"],
                                         ["0.005", "1", "0.01"]])},
    {"id": "mixed-all-filled", "case": "invalid", "covers": ["mixed-row-shape"], "oracle": "sozlesme",
     "input": KR(KISA + [["P1", "mill", "250", "0.1", "1000", "400"]])},
    {"id": "mixed-all-empty", "case": "invalid", "covers": ["mixed-row-shape"], "oracle": "sozlesme",
     "input": KR(KISA + [["P1", "mill", "250", "", "", ""]])},
    {"id": "mixed-feed-and-rate", "case": "invalid", "covers": ["mixed-row-shape"], "oracle": "sozlesme",
     "input": KR(KISA + [["P1", "mill", "250", "0.1", "", "400"]])},
    {"id": "mixed-feed-only", "case": "invalid", "covers": ["mixed-row-shape"], "oracle": "sozlesme",
     "input": KR(KISA + [["P1", "turn", "250", "0.1", "", ""]])},
    {"id": "pair-mode-empty-cell", "case": "invalid", "covers": ["mixed-row-shape"], "oracle": "sozlesme",
     "input": FN([["120", "0.2", "1000"], ["100", "0.15", ""]], 2)},
    {"id": "length-empty", "case": "invalid", "covers": ["mixed-row-shape"], "oracle": "sozlesme",
     "input": KR(KISA + [["P1", "mill", "", "", "", "400"]])},
    {"id": "blank-cell", "case": "invalid", "covers": ["blank-is-not-empty"], "oracle": "sozlesme",
     "input": KR([["P1", "turn", "120", "0.2", "1000", " "]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": FN([["0120", "0.20", "01000"], ["120.000", "0.2", "1000.0"]], 2),
     "expected": SONUC(["L", "f", "n", "t"], [["0120", "0.20", "01000", "0.60"], ["120.000", "0.2", "1000.0", "0.60"]])},
    {"id": "names-literal", "case": "edge", "covers": ["names-literal"], "oracle": "names-literal",
     "input": {"table": T(["L", "l", " "], [["abc", "10", "4"]]), "length_column": "l", "feed_rate_column": " ",
               "output_column": "t", "decimals": 1},
     "expected": SONUC(["L", "l", " ", "t"], [["abc", "10", "4", "2.5"]])},
    # şema ve alanlar arası kurallar
    {"id": "pair-half-given", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["L", "f"], [["120", "0.2"]]), "length_column": "L", "feed_per_rev_column": "f",
               "output_column": "t", "decimals": 2}},
    {"id": "no-path", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["L"], [["120"]]), "length_column": "L", "output_column": "t", "decimals": 2}},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["L", "vf"], [["120", "400"]]), "length_column": "L", "feed_rate_column": "L",
               "output_column": "t", "decimals": 2}},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": VF([["120", "400"]], 2, cikis="vf")},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": VF([["1e3", "400"]], 2)},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["L", "vf"], [["120", "400"]]), "length_column": "L", "feed_rate_column": "vf",
               "output_column": "t"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": VF([], 2, passes="1")},
]
