from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "effective-rainfall"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute monthly effective rainfall from monthly total rainfall in mm with the simplified USDA SCS formula, "
            "exactly, and append it as a new column of the shared table. Use it for irrigation planning.")
GOVDE = (
    "Her satırda aylık toplam yağış P'den (mm, `rainfall_column`) etkili yağışı Pe'yi USDA SCS yönteminin "
    "basitleştirilmiş aylık biçimiyle hesaplar ve `output_column` adıyla tablonun sonuna ekler. Diğer sütunlar, "
    "hücreleri ve satır sırası değişmez. Kaynak: USDA SCS TR-21 (1970) ve NRCS NEH Part 623, Chapter 2 (1993); "
    "iki dallı aylık biçim FAO CROPWAT belgelerindeki (FAO I&D Paper No. 46, 1992) \"USDA S.C. Method\".\n\n"
    "Girdi: `table`, `rainfall_column`, `output_column`, `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka alan "
    "yok.\n\n"
    "Birimler: P ve Pe ay toplamı milimetredir; 125, 250, 0.2 ve 0.1 katsayıları mm içindir. Başka birim "
    "dönüştürülmez ve denetlenemez. Günlük ya da on günlük yağış verilirse formül yine uygulanır.\n\n"
    "Değerler: P ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır), P ≥ 0, üst sınır yok; boş hücre geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez.\n\n"
    "Hesap: kesin kesir aritmetiği. P ≤ 250 ise Pe = P × (125 − 0.2 × P) / 125; P > 250 ise Pe = 125 + 0.1 × P. "
    "Sınır 250 birinci daldadır; iki dal orada 150 verir. Pe bir kez `decimals` basamağına `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` "
    "yazılmaz. Yuvarlanmış Pe 10^32'ye ulaşırsa girdi geçersizdir.\n\n"
    "Önkoşullar: `rainfall_column` tabloda vardır; `output_column` boş olamaz ve tabloda olamaz (harf duyarlı). Ad "
    "eşleşmesi birebir dizgi eşitliğidir. Satırsız tablo: yalnız `output_column` eklenir; adlar ve `decimals` yine "
    "denetlenir. Satırlar bağımsızdır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "rainfall_column", "output_column", "decimals"],
    "description": "Tablo, aylık yağış sütununun adı, yeni etkili yağış sütununun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "rainfall_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["lower-branch", "monthly-series", "upper-branch"]
SINIRLAR = ["branch-boundary", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "zero-rainfall"]
UCLAR = ["case-sensitive-names", "duplicate-rows", "half-up-tie", "leading-zeros", "negative-zero", "unnamed-cells",
         "whitespace-name"]
KAPSAM = {
    "monthly-series": "Sözleşme Örnek 1: iki dal ve 250 sınırı bir arada, decimals 2.",
    "lower-branch": "P ≤ 250: Pe = P × (125 − 0.2P) / 125 (10, 50, 75.5, 200, 1 mm).",
    "upper-branch": "P > 250: Pe = 125 + 0.1P (260, 400, 1000, 333.3, 287.64 mm).",
    "branch-boundary": "249.99, 249.99999999, 250, 250.00000001, 250.01, 251: 250 birinci dalda; hemen altı birinci, "
                       "hemen üstü ikinci dalla.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `\"2\"` ve `null` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı P kesin hesaplanır; 9 kesir basamaklı P INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı P geçerli (Pe ≤ P olduğundan Pe sınırı aşmaz); 33 tam basamaklı P "
                          "desene uymaz, INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; `decimals`, `rainfall_column` varlığı ve "
               "`output_column` çakışması yine denetlenir.",
    "zero-rainfall": "P `0`, `-0` geçerli (Pe 0); `0.00000001`, `0.005`, `0.006` sıfıra yakın; −0.00000001, −0.01 "
                     "ve −5 INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 35.25 → 35.3, 12.25 → 12.3, 156.25 → 156.3, 150.05 → 150.1, "
                   "150.5 → 151.",
    "negative-zero": "`-0`, `-0.0`, `-00.00000000` → `0.000`; `-0` yazılmaz.",
    "leading-zeros": "`0100`, `100.000`, `007`, `0300.0` sayısal değerleriyle; hücreler aynen kalır.",
    "case-sensitive-names": "`P` ile `p`, `pe` ile `Pe` farklı adlar; kullanılmayan `P` hücresi denetlenmez.",
    "whitespace-name": "Yalnız boşluktan oluşan `\" \"` sütun adı geçerlidir ve birebir eşlenir.",
    "duplicate-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; birleştirme yok.",
    "unnamed-cells": "Adı geçmeyen sütunlarda boş, `abc`, `-5`, `1e2`, boşluk hücreleri denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "monthly-series"
ORNEK_GECERSIZ = "negative-rainfall"
OGRETI = ("Aylık yağışın tamamı bitkiye yaramaz; basitleştirilmiş SCS formülü 250 mm'ye kadar P × (125 − 0.2P) / "
          "125, üstünde 125 + 0.1P verir. İki dal 250 mm'de 150 mm'de birleşir. Hesap kesin kesirle yapılır ve "
          "yalnız sonda bir kez yuvarlanır. Formül aylık toplam ve milimetre içindir.")
KAYNAK = ("Formül: USDA Soil Conservation Service, Technical Release No. 21 (1970) ve USDA NRCS National "
          "Engineering Handbook Part 623, Chapter 2 (1993); iki dallı aylık biçim Smith, FAO Irrigation and "
          "Drainage Paper No. 46 (1992), CROPWAT \"USDA S.C. Method\". Beklenen sonuçlar beceri koşusundan önce "
          "elle, P − P²/625 ve 125 + P/10 biçimleriyle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32
ON31_124_9 = "1" + "0" * 28 + "124"   # 10^31 + 124
ON31_125 = "1" + "0" * 28 + "125"     # 10^31 + 125

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Birinci dal sadeleştirilerek P × (125 − 0.2P) / 125 = P − P²/625 biçiminde; ikinci dal
125 + P/10. Kesin değer bir kez `decimals` basamağına half_up (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o
kadar kesir basamağıyla yazılır. Çıkış sütunları: girdi sütunları, sonra `output_column`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız örnekle gösteriyor):
- Yazılan sayının tam kısmı baştaki sıfırsızdır, 1'den küçük değerde `0` ile başlar (`0.00`, `0.12297579`);
  sözleşme örnekleri (`0.00`, `12.06`) böyle yazıyor.
- Ad kuralları (`" "` geçerli, harf duyarlı) `output_column` için de geçerli sayıldı; yalnız boşluklu `output_column`
  ayrıca vektörlenmedi.
- 32 tam basamaklı Pe sınırı, sözleşmenin dediği gibi, desen P'yi 10^32'nin altında tuttuğundan ve Pe ≤ P olduğundan
  hiçbir geçerli girdide aşılamaz; sınırın dışı yalnız 33 tam basamaklı P hücresiyle (desen) sınandı.
- `decimals` için JSON `2.0` geçersizdir (sözleşmede açık), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- Satır genişliği ve yinelenen sütun adı ortak tablo kuralıdır; burada ayrıca vektörlenmedi.

## monthly-series
Sözleşme Örnek 1, decimals 2. Oca 0 → 0.00. Sub: 12.3 − 151.29/625 = 12.3 − 0.242064 = 12.057936 → 12.06.
Mar: 100 − 16 = 84 → 84.00. Nis: 249.99 − 62495.0001/625 = 249.99 − 99.99200016 = 149.99799984 → 150.00.
May: 250 − 100 = 150 → 150.00 (birinci dal). Haz: 125 + 25.001 = 150.001 → 150.00. Tem: 125 + 30 = 155 → 155.00.

## lower-branch
decimals 2. 10: 10 − 100/625 = 10 − 0.16 = 9.84. 50: 50 − 4 = 46 → 46.00. 75.5: 75.5² = 5700.25; /625 = 9.1204;
75.5 − 9.1204 = 66.3796 → 66.38. 200: 200 − 64 = 136 → 136.00. 1: 1 − 0.0016 = 0.9984 → 1.00.

## upper-branch
decimals 1. 260 → 125 + 26 = 151 → 151.0. 400 → 165 → 165.0. 1000 → 225 → 225.0. 333.3 → 125 + 33.33 = 158.33 →
158.3. 287.64 → 125 + 28.764 = 153.764 → 153.8.

## branch-boundary
decimals 8. 249.99 → 149.99799984 (8 basamak, kesin; ikinci dal 149.999 verirdi).
249.99999999 = 250 − ε (ε = 10^-8): Pe = 150 − 0.2ε − ε²/625 = 149.99999999799999999984 → 9. basamak 7 → yukarı →
150.00000000.
250 → birinci dal 150 → 150.00000000. 250.00000001 → 125 + 25.000000001 = 150.000000001 → 150.00000000.
250.01 → 125 + 25.001 = 150.001 → 150.00100000 (birinci dal 150.0019984 verirdi). 251 → 150.1 → 150.10000000
(birinci dal 251 − 100.8016 = 150.1984 verirdi).

## decimals-range
decimals 0 (sözleşme Örnek 2, decimals 0): Agu 37.5 → 35.25 → 35; Eyl -0 → 0.
decimals 8: 12.3 → 12.057936 → 12.05793600. 0.00000001 → 10^-8 − 10^-16/625 = 0.0000000099999999999999999984 →
9. basamak 9 → 0.00000001. 0.123: 0.015129/625 = 0.0000242064; 0.123 − 0.0000242064 = 0.1229757936 → 0.12297579.
0.125: 0.015625/625 = 0.000025; 0.124975 → 0.12497500.
decimals 9, -1, `"2"`, `null` → INVALID_INPUT (şema); satırsızken decimals 9 → INVALID_INPUT.

## fraction-digits-max
decimals 8. 0.00000001 → 0.00000001 (yukarıdaki gibi). 99.99999999 = 100 − ε: Pe = 84 − 0.68ε − ε²/625 =
83.9999999932 − 1.6·10^-19 → 83.99999999. 300.12345678 → 125 + 30.012345678 = 155.012345678 → 9. basamak 8 →
155.01234568. P `12.123456789` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
decimals 8. P = N32 (32 dokuz) = 10^32 − 1 → Pe = 125 + 10^31 − 0.1 = 10^31 + 124.9 → 10000000000000000000000000000124.90000000
(32 tam basamak). P = N32.99999999 = 10^32 − 10^-8 → Pe = 10^31 + 124.999999999 → 9. basamak 9 → yukarı →
10000000000000000000000000000125.00000000. P = 10^32 (33 tam basamak) → desene uymaz → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: columns [ay, P], rows [] → columns [ay, P, Pe], rows []. Satırsızken output_column `P`,
decimals 9, rainfall_column `yok` → INVALID_INPUT.

## zero-rainfall
decimals 2. 0 → 0.00. -0 → 0.00. 0.00000001 → yaklaşık 10^-8 → 0.00. 0.005: 0.000025/625 = 0.00000004;
0.005 − 0.00000004 = 0.00499996 → 0.00 (tam yarı değil). 0.006: 0.000036/625 = 0.0000000576; 0.0059999424 → 0.01.
P -0.00000001, -0.01, -5 → INVALID_INPUT.

## half-up-tie
decimals 1 (sözleşme Örnek 2): Agu 37.5 → 37.5 × 117.5 / 125 = 35.25 → 35.3; Eyl -0 → 0.0; `not` boş ve `kurak`
aynen. Ayrı vektörde decimals 1: 37.5 → 35.3; 12.5: 12.5 − 156.25/625 = 12.25 → 12.3; 312.5 → 125 + 31.25 =
156.25 → 156.3; 250.5 → 150.05 → 150.1.
decimals 0: 255 → 150.5 → 151; 265 → 151.5 → 152; 2.5: 2.5 − 6.25/625 = 2.49 → 2; 37.5 → 35.25 → 35.

## negative-zero
decimals 3. `-0`, `-0.0`, `-00.00000000` → P = 0 → Pe 0 → 0.000.

## leading-zeros
decimals 2. `0100` → 84.00. `100.000` → 84.00. `007`: 7 − 49/625 = 7 − 0.0784 = 6.9216 → 6.92. `0300.0` → 155.00.

## case-sensitive-names
columns [ay, P, p, pe], rainfall_column `p`, output_column `Pe`, decimals 0. p = 100 → 84 → 84. `P` sütunundaki
`abc` denetlenmez; `pe` sütunu ile `Pe` çakışmaz.

## whitespace-name
rainfall_column `" "`, output_column `etkili`, decimals 0. 50 → 46 → 46.

## duplicate-rows
decimals 1. Mar 100 iki kez → 84.0 ve 84.0; Mar 300 → 155.0.

## unnamed-cells
decimals 0. Her satırda P 50 → 46. `not` sütunundaki boş, `abc`, `-5`, `1e2`, `" "` denetlenmez, aynen taşınır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731


def ER(satirlar, ondalik=2, sutunlar=None, yagis="P", cikti="Pe"):
    return {"table": T(sutunlar if sutunlar is not None else ["P"], satirlar), "rainfall_column": yagis,
            "output_column": cikti, "decimals": ondalik}


def VEK(kimlik, durum, covers, kehanet, satirlar, sonuclar, ondalik, **kw):
    girdi = ER(satirlar, ondalik, **kw)
    return {"id": kimlik, "case": durum, "covers": covers, "oracle": kehanet, "input": girdi,
            "expected": SONUC(girdi["table"]["columns"] + [girdi["output_column"]],
                              [s + [r] for s, r in zip(satirlar, sonuclar)])}


def TEK(kimlik, durum, covers, kehanet, degerler, sonuclar, ondalik):
    return VEK(kimlik, durum, covers, kehanet, [[d] for d in degerler], sonuclar, ondalik)


def GEC(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


AYLIK_S = ["ay", "P"]
AYLIK = [["Oca", "0"], ["Sub", "12.3"], ["Mar", "100"], ["Nis", "249.99"], ["May", "250"], ["Haz", "250.01"],
         ["Tem", "300"]]
ORNEK2 = [["Agu", "37.5", ""], ["Eyl", "-0", "kurak"]]
ORNEK2_AD = {"sutunlar": ["ay", "yagis", "not"], "yagis": "yagis", "cikti": "etkili"}
TEMEL = [["40"]]

VEKTORLER = [
    VEK("monthly-series", "typical", ["branch-boundary", "lower-branch", "monthly-series", "upper-branch"],
        "monthly-series", AYLIK, ["0.00", "12.06", "84.00", "150.00", "150.00", "150.00", "155.00"], 2,
        sutunlar=AYLIK_S),
    TEK("lower-branch", "typical", ["lower-branch"], "lower-branch", ["10", "50", "75.5", "200", "1"],
        ["9.84", "46.00", "66.38", "136.00", "1.00"], 2),
    TEK("upper-branch", "typical", ["upper-branch"], "upper-branch", ["260", "400", "1000", "333.3", "287.64"],
        ["151.0", "165.0", "225.0", "158.3", "153.8"], 1),
    # sınırlar
    TEK("branch-boundary", "boundary", ["branch-boundary"], "branch-boundary",
        ["249.99", "249.99999999", "250", "250.00000001", "250.01", "251"],
        ["149.99799984", "150.00000000", "150.00000000", "150.00000000", "150.00100000", "150.10000000"], 8),
    VEK("decimals-zero", "boundary", ["decimals-range", "negative-zero"], "decimals-range", ORNEK2, ["35", "0"], 0,
        **ORNEK2_AD),
    TEK("decimals-eight", "boundary", ["decimals-range"], "decimals-range",
        ["12.3", "0.00000001", "0.123", "0.125"], ["12.05793600", "0.00000001", "0.12297579", "0.12497500"], 8),
    GEC("decimals-nine", ER(TEMEL, 9), ["decimals-range"]),
    GEC("decimals-negative", ER(TEMEL, -1), ["decimals-range"]),
    GEC("decimals-string", ER(TEMEL, "2"), ["decimals-range"]),
    GEC("decimals-null", ER(TEMEL, None), ["decimals-range"]),
    TEK("fraction-digits-max", "boundary", ["fraction-digits-max"], "fraction-digits-max",
        ["0.00000001", "99.99999999", "300.12345678"], ["0.00000001", "83.99999999", "155.01234568"], 8),
    GEC("fraction-digits-over", ER([["50"], ["12.123456789"]], 8), ["fraction-digits-max"]),
    TEK("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max",
        [N32, N32 + ".99999999"], [ON31_124_9 + ".90000000", ON31_125 + ".00000000"], 8),
    GEC("rainfall-33-digits", ER([["1" + "0" * 32]], 0), ["integer-digits-max"]),
    VEK("no-rows", "boundary", ["no-rows"], "no-rows", [], [], 2, sutunlar=AYLIK_S),
    GEC("no-rows-output-exists", ER([], 2, sutunlar=AYLIK_S, cikti="P"), ["no-rows"]),
    GEC("no-rows-bad-decimals", ER([], 9, sutunlar=AYLIK_S), ["decimals-range", "no-rows"]),
    GEC("no-rows-unknown-column", ER([], 2, sutunlar=AYLIK_S, yagis="yok"), ["no-rows"]),
    TEK("zero-rainfall", "boundary", ["negative-zero", "zero-rainfall"], "zero-rainfall",
        ["0", "-0", "0.00000001", "0.005", "0.006"], ["0.00", "0.00", "0.00", "0.00", "0.01"], 2),
    GEC("negative-rainfall-tiny", ER([["0"], ["-0.00000001"]]), ["zero-rainfall"]),
    GEC("negative-rainfall-hundredth", ER([["-0.01"]]), ["zero-rainfall"]),
    GEC("negative-rainfall", ER([["-5"]]), ["zero-rainfall"]),
    # uçlar
    VEK("half-up-tie-contract", "edge", ["half-up-tie", "negative-zero", "unnamed-cells"], "half-up-tie", ORNEK2,
        ["35.3", "0.0"], 1, **ORNEK2_AD),
    TEK("half-up-tie", "edge", ["half-up-tie"], "half-up-tie", ["37.5", "12.5", "312.5", "250.5"],
        ["35.3", "12.3", "156.3", "150.1"], 1),
    TEK("half-up-tie-integer", "edge", ["decimals-range", "half-up-tie"], "half-up-tie", ["255", "265", "2.5", "37.5"],
        ["151", "152", "2", "35"], 0),
    TEK("negative-zero", "edge", ["negative-zero"], "negative-zero", ["-0", "-0.0", "-00.00000000"],
        ["0.000", "0.000", "0.000"], 3),
    TEK("leading-zeros", "edge", ["leading-zeros"], "leading-zeros", ["0100", "100.000", "007", "0300.0"],
        ["84.00", "84.00", "6.92", "155.00"], 2),
    VEK("case-sensitive-names", "edge", ["case-sensitive-names"], "case-sensitive-names",
        [["Oca", "abc", "100", "x"]], ["84"], 0, sutunlar=["ay", "P", "p", "pe"], yagis="p", cikti="Pe"),
    VEK("whitespace-name", "edge", ["whitespace-name"], "whitespace-name", [["50", "Oca"]], ["46"], 0,
        sutunlar=[" ", "ay"], yagis=" ", cikti="etkili"),
    VEK("duplicate-rows", "edge", ["duplicate-rows"], "duplicate-rows",
        [["Mar", "100"], ["Mar", "100"], ["Mar", "300"]], ["84.0", "84.0", "155.0"], 1, sutunlar=AYLIK_S),
    VEK("unnamed-cells", "edge", ["unnamed-cells"], "unnamed-cells",
        [["Oca", "50", ""], ["Sub", "50", "abc"], ["Mar", "50", "-5"], ["Nis", "50", "1e2"], ["May", "50", " "]],
        ["46", "46", "46", "46", "46"], 0, sutunlar=["ay", "P", "not"]),
    # önkoşullar ve şema
    GEC("rainfall-empty-cell", ER([["40"], [""]])),
    GEC("rainfall-leading-space", ER([[" 40"]])),
    GEC("rainfall-comma", ER([["40,5"]])),
    GEC("rainfall-exponent", ER([["1e2"]])),
    GEC("unknown-column", ER(TEMEL, yagis="p")),
    GEC("output-exists", ER([["40", "x"]], sutunlar=["P", "Pe"])),
    GEC("output-empty", ER(TEMEL, cikti="")),
    GEC("extra-field", {**ER(TEMEL), "method": "scs"}),
    GEC("missing-field", {k: v for k, v in ER(TEMEL).items() if k != "output_column"}),
]
