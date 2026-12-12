from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "thread-dimensions"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute ISO metric basic thread profile dimensions (H, pitch diameter d2, minor diameter d1, tap "
            "drill d - P) per row from nominal diameter and pitch, exactly, and append them as four new columns.")
GOVDE = (
    "Her satırda metrik ISO diş anma çapı d ve hatvesi P'den temel profil ölçülerini hesaplar ve dört yeni sütun "
    "olarak tablonun sonuna ekler: `H`, `d2`, `d1`, `tap_drill` (bu sırada). Kaynak: ISO 68-1 temel profil "
    "formülleri; kamu malı eşdeğeri FED-STD-H28/21. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `diameter_column`, `pitch_column` (iki ad farklı), `decimals` (0–8 JSON tam sayısı); hepsi "
    "zorunlu; başka alan yoktur. Birim milimetredir; birim dönüşümü yoktur.\n\n"
    "- Sabit katsayılar (30 kesir basamağı): kH = `0.866025403784438646763723170753`, k2 = "
    "`0.649519052838328985072792378065`, k1 = `1.082531754730548308454653963441`.\n"
    "- Kesin Decimal hesap, her ölçü doğrudan girdiden: H = kH·P; d2 = d − k2·P; d1 = d − k1·P; tap_drill = "
    "d − P. Her değer `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır, tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok; sıfır `0`, `0.00`; `-0` yok).\n"
    "- d > 0, P > 0 ve yuvarlamadan önce d − k1·P > 0 olmalıdır; ISO 261 serisi denetlenmez. Yuvarlanmış bir "
    "sonuç ondalık desene (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) uymazsa girdi geçersizdir. `decimals` satır olmasa "
    "da doğrulanır.\n\n"
    "Önkoşullar: adlar boş olmayan dizgiler, kırpma yok, harf duyarlı; verilen sütunlar tabloda var; dört çıkış "
    "adından biri tabloda varsa (satırsız olsa da) girdi geçersizdir; her satır başlık genişliğinde. `M10x1.5` "
    "gibi gösterim ayrıştırılmaz. Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız dört sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "diameter_column", "pitch_column", "decimals"],
    "description": "Tablo, anma çapı ve hatve sütunlarının adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "diameter_column": SUTUN_ADI, "pitch_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["coarse-pitch", "fine-pitch", "non-standard-pair"]
SINIRLAR = ["decimals-range", "integer-digits-max", "minor-diameter-positive", "no-rows", "positive-values"]
UCLAR = ["equal-decimal-forms", "half-up-tie", "names-literal", "no-intermediate-rounding",
         "output-name-collision", "rounds-to-zero"]
KAPSAM = {
    "coarse-pitch": "Kaba diş M8×1.25, M12×1.75, M16×2, M20×2.5; tanım sütunu denetlenmez.",
    "fine-pitch": "İnce diş M10×1, M12×1.25, M16×1.5, M8×0.75.",
    "non-standard-pair": "ISO 261 serisinde olmayan çiftler (7.3×0.6, 50×3.5) aynı formülle.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT; satırsız tabloda 9 da "
                      "INVALID_INPUT.",
    "positive-values": "En küçük pozitif P `0.00000001` geçerli; P `0`, P `-1`, d `-0` INVALID_INPUT.",
    "minor-diameter-positive": "Yuvarlamadan önce d − k1·P > 0: d 1 ile P 0.92 ve 0.92376043 geçerli, 0.93 ve "
                               "0.92376044 geçersiz; d − k1·P tam sıfır INVALID_INPUT, 0.00000001 fazlası geçerli.",
    "integer-digits-max": "32 tam basamaklı d geçerli; yuvarlanınca 10^32'ye ulaşan sonuç desene uymaz → "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir; çıkış adı çakışması ve `decimals` yine denetlenir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: tap_drill 5.125 → 5.13, 9.125 → 9.13, decimals 0 ile 2.5 → 3.",
    "rounds-to-zero": "Sıfıra yuvarlanan ölçü `0`, `0.00`, `0.00000000` yazılır.",
    "no-intermediate-rounding": "d2 ve d1 yuvarlanmış H'den türetilmez: M10×1.5, decimals 0 → H 1, d2 9, d1 8 "
                                "(yuvarlanmış H'den 9 çıkardı).",
    "output-name-collision": "Tabloda `H` ya da `tap_drill` varsa INVALID_INPUT; `h`, `D2`, `D1`, `Tap_drill` "
                             "çakışma değildir.",
    "equal-decimal-forms": "`010`, `1.50`, `6.000`, `01` gibi yazımlar sayısal değerle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "names-literal": "Ad `\" \"` geçerli ve birebir aranır; adı geçmeyen `d` sütunundaki `abc` denetlenmez.",
}
ORNEK_GECERLI = "coarse-pitch"
ORNEK_GECERSIZ = "minor-diameter-negative"
OGRETI = ("Metrik ISO temel profilde temel üçgen yüksekliği H = (√3/2)·P'dir; böğür çapı d2 = d − (3/4)·H ve diş "
          "dibi çapı d1 = d − (5/4)·H olur. Katsayılar 30 basamaklı sabit ondalıklardır ve her ölçü doğrudan d ile "
          "P'den, kesin çarpma ve çıkarmayla, yalnız sonda bir kez yuvarlanarak hesaplanır. Kılavuz matkap çapı "
          "yaklaşık olarak d − P'dir.")
KAYNAK = ("Formüller: ISO 68-1 temel profil; kamu malı eşdeğeri FED-STD-H28/21 (metrik M profili). Katsayılar "
          "sözleşmedeki sabit ondalıklardır. Beklenen sonuçlar beceri koşusundan önce elle (kesin ondalık çarpma "
          "ve çıkarma, sonra yarım karşılaştırması) hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` "
          "ile aynı çarpımlar karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: kH = 0.866025403784438646763723170753, k2 = 0.649519052838328985072792378065,
k1 = 1.082531754730548308454653963441; H = kH·P, d2 = d − k2·P, d1 = d − k1·P, tap = d − P kesin; sonra
`decimals` basamağından sonraki kalan yarıyla karşılaştırılır, tam yarıda sıfırdan uzağa. Sıra: H, d2, d1, tap.
N = 32 tane 9. Z = 10825317547305483084546.53963441 = k1·10^22.

Varsayımlar: yok; aşağıdaki her beklenti sözleşmenin açık bir maddesine dayanır. Sözleşmenin sessiz kaldığı
noktalar için vektör yazılmadı.

## coarse-pitch
decimals 3.
M8×1.25: H 1.08253175473054830845… → 1.083; d2 8 − 0.81189881604791123134… = 7.18810118395208876865… →
7.188; d1 8 − 1.35316469341318538556… = 6.64683530658681461443… → 6.647; tap 6.75 → 6.750.
M12×1.75: H 1.51554445662276763183… → 1.516; d2 12 − 1.13665834246707572387… = 10.86334165753292427612… →
10.863; d1 12 − 1.89443057077845953979… = 10.10556942922154046020… → 10.106; tap 10.25 → 10.250.
M16×2: H 1.73205080756887729352… → 1.732; d2 16 − 1.29903810567665797014… = 14.70096189432334202985… →
14.701; d1 16 − 2.16506350946109661690… = 13.83493649053890338309… → 13.835; tap 14 → 14.000.
M20×2.5: H 2.16506350946109661690… → 2.165; d2 20 − 1.62379763209582246268… = 18.37620236790417753731… →
18.376; d1 20 − 2.70632938682637077113… = 17.29367061317362922886… → 17.294; tap 17.5 → 17.500.

## fine-pitch
decimals 3.
M10×1: H 0.86602540378… → 0.866; d2 9.35048094716… → 9.350; d1 8.91746824526… → 8.917; tap 9.000.
M12×1.25: H 1.08253175473… → 1.083; d2 11.18810118395… → 11.188; d1 10.64683530658… → 10.647; tap 10.750.
M16×1.5: H 1.29903810567… → 1.299; d2 15.02572142074… → 15.026; d1 14.37620236790… → 14.376; tap 14.500.
M8×0.75: H 0.64951905283… → 0.650; d2 7.51286071037… → 7.513; d1 7.18810118395… → 7.188; tap 7.250.

## non-standard-pair
decimals 4.
7.3×0.6: H 0.51961524227066… → 0.5196; d2 7.3 − 0.38971143170299… = 6.91028856829700… → 6.9103;
d1 7.3 − 0.64951905283832… = 6.65048094716167… → 6.6505; tap 6.7 → 6.7000.
50×3.5: H 3.03108891324553… → 3.0311; d2 50 − 2.27331668493415… = 47.72668331506584… → 47.7267;
d1 50 − 3.78886114155691… = 46.21113885844308… → 46.2111; tap 46.5 → 46.5000.

## decimals-range
decimals 0, 3×0.5: H 0.4330… → 0; d2 2.6752… → 3; d1 2.4587… → 2; tap 2.5 → tam yarı → 3. Nokta yazılmaz.
decimals 8: 24×3: H 2.598076211|35… → 2.59807621; d2 24 − 1.948557158514… = 22.051442841|48… →
22.05144284; d1 24 − 3.247595264191… = 20.752404735|80… → 20.75240474; tap 21 → 21.00000000.
0.3×0.00000001: H 0.00000000866… → 0.00000001; d2 0.29999999350… → 0.29999999; d1 0.29999998917… →
0.29999999; tap 0.29999999 → 0.29999999.
decimals 9 ve -1 aralık dışı → INVALID_INPUT; satırsız tabloda decimals 9 → INVALID_INPUT.

## positive-values
Bkz. decimals-range (P 0.00000001 geçerli). P `0`, P `-1`, d `-0` → INVALID_INPUT.

## minor-diameter-positive
d 1, P 0.92, decimals 4: k1·0.92 = 0.99592921435210444377… → d1 = 0.00407078564789555622… > 0 → geçerli;
H 0.79674337148… → 0.7967; d2 1 − 0.59755752861126… = 0.40244247138873… → 0.4024; d1 → 0.0041; tap 0.08 →
0.0800.
d 1, P 0.93: k1·0.93 = 1.00675453189940992686… > 1 → d1 < 0 → INVALID_INPUT.
d 1, P 0.92376043, decimals 8: k1·P = 0.99999999923854583955… → d1 = 0.00000000076145416044… > 0 → geçerli,
yuvarlanınca 0.00000000; H 0.79999999939… → 0.80000000; d2 1 − 0.59999999954312750373… =
0.40000000045687249626… → 0.40000000; tap 0.07623957.
d 1, P 0.92376044: k1·P = 1.00000001006386338685… → d1 < 0 → INVALID_INPUT.
d = Z, P = 10^22: k1·10^22 = Z → d1 tam 0 → INVALID_INPUT (koşul d1 > 0).
d = Z + 0.00000001 = 10825317547305483084546.53963442, P = 10^22, decimals 8 (bütün çarpımlar tam 8 kesir
basamaklı, yuvarlama yok): H = 8660254037844386467637.23170753; d2 = d − 6495190528383289850727.92378065 =
4330127018922193233818.61585377; d1 = 0.00000001; tap = d − 10^22 = 825317547305483084546.53963442.

## integer-digits-max
d N, P 1, decimals 2: H 0.866… → 0.87; d2 N − 0.649519… = 99999999999999999999999999999998.35048… → …98.35;
d1 N − 1.082531… = 99999999999999999999999999999997.91746… → …97.92; tap N − 1 → …98.00.
d N.99999999, P 0.00000001, decimals 8: H 0.0000000086602… → 0.00000001; d2 N.99999999 − 0.0000000064951… =
N.9999999835048… → N.99999998; d1 N.99999999 − 0.0000000108253… = N.9999999791746… → N.99999998;
tap N.99999998.
Aynı girdi decimals 0: d2 = N.99999998… → yukarı → 10^32 (33 tam basamak) → desene uymaz → INVALID_INPUT.

## no-rows
columns [d, P], rows [] → columns [d, P, H, d2, d1, tap_drill], rows []. Satırsızken tabloda `H` sütunu →
INVALID_INPUT.

## half-up-tie
decimals 2. 6.125×1: H 0.866… → 0.87; d2 5.47548… → 5.48; d1 5.04246… → 5.04; tap 5.125 → tam yarı → 5.13.
10.125×1: H 0.87; d2 9.47548… → 9.48; d1 9.04246… → 9.04; tap 9.125 → 9.13.

## rounds-to-zero
decimals 2. 4.5×0.0000001: H 0.0000000866… → 0.00; d2 4.49999993… → 4.50; d1 4.49999989… → 4.50;
tap 4.4999999 → 4.50. 1×0.92: H 0.7967… → 0.80; d2 0.4024… → 0.40; d1 0.00407… → 0.00; tap 0.08 → 0.08.

## no-intermediate-rounding
M10×1.5, decimals 0: H 1.29903… → 1; d2 9.02572… → 9; d1 8.37620… → 8; tap 8.5 → tam yarı → 9.
(Yuvarlanmış H = 1'den türetilseydi d1 = 10 − 1.25 = 8.75 → 9 olurdu; sözleşme bunu yasaklar.)

## output-name-collision
columns [h, D2, D1, Tap_drill, d, P]; ilk dört sütun adı geçmediği için denetlenmez ve çakışma değildir.
16×2, decimals 1: H 1.732… → 1.7; d2 14.70096… → 14.7; d1 13.83493… → 13.8; tap 14 → 14.0.
Tabloda `H` ya da `tap_drill` → INVALID_INPUT.

## equal-decimal-forms
decimals 3. `010`×`1.50` = 10×1.5: H 1.299; d2 9.02572… → 9.026; d1 8.37620… → 8.376; tap 8.500.
`6.000`×`01` = 6×1: H 0.866; d2 5.35048… → 5.350; d1 4.91746… → 4.917; tap 5.000. Hücreler olduğu gibi.

## names-literal
columns [" ", d, x]; diameter_column `" "`, pitch_column `x`; `d` sütunundaki `abc` denetlenmez.
6×1, decimals 3: 0.866, 5.350, 4.917, 5.000.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIKIS = ["H", "d2", "d1", "tap_drill"]


def TD(satirlar, ondalik, sutunlar=("d", "P"), cap="d", hatve="P"):
    return {"table": T(list(sutunlar), satirlar), "diameter_column": cap, "pitch_column": hatve,
            "decimals": ondalik}


DP = ["d", "P"]
DPC = DP + CIKIS
N = "9" * 32
Z = "10825317547305483084546.53963441"
Z1 = "10825317547305483084546.53963442"
P22 = "1" + "0" * 22
KABA = [["M8", "8", "1.25"], ["M12", "12", "1.75"], ["M16", "16", "2"], ["M20", "20", "2.5"]]
INCE = [["M10x1", "10", "1"], ["M12x1.25", "12", "1.25"], ["M16x1.5", "16", "1.5"], ["M8x0.75", "8", "0.75"]]
VEKTORLER = [
    {"id": "coarse-pitch", "case": "typical", "covers": ["coarse-pitch"], "oracle": "coarse-pitch",
     "input": TD(KABA, 3, ("designation", "d", "P")),
     "expected": SONUC(["designation"] + DPC, EK(KABA, [["1.083", "7.188", "6.647", "6.750"],
                                                       ["1.516", "10.863", "10.106", "10.250"],
                                                       ["1.732", "14.701", "13.835", "14.000"],
                                                       ["2.165", "18.376", "17.294", "17.500"]]))},
    {"id": "fine-pitch", "case": "typical", "covers": ["fine-pitch"], "oracle": "fine-pitch",
     "input": TD(INCE, 3, ("designation", "d", "P")),
     "expected": SONUC(["designation"] + DPC, EK(INCE, [["0.866", "9.350", "8.917", "9.000"],
                                                       ["1.083", "11.188", "10.647", "10.750"],
                                                       ["1.299", "15.026", "14.376", "14.500"],
                                                       ["0.650", "7.513", "7.188", "7.250"]]))},
    {"id": "non-standard-pair", "case": "typical", "covers": ["non-standard-pair"], "oracle": "non-standard-pair",
     "input": TD([["7.3", "0.6"], ["50", "3.5"]], 4),
     "expected": SONUC(DPC, [["7.3", "0.6", "0.5196", "6.9103", "6.6505", "6.7000"],
                             ["50", "3.5", "3.0311", "47.7267", "46.2111", "46.5000"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "rounds-to-zero"],
     "oracle": "decimals-range", "input": TD([["3", "0.5"]], 0),
     "expected": SONUC(DPC, [["3", "0.5", "0", "3", "2", "3"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "positive-values"],
     "oracle": "decimals-range", "input": TD([["24", "3"], ["0.3", "0.00000001"]], 8),
     "expected": SONUC(DPC, [["24", "3", "2.59807621", "22.05144284", "20.75240474", "21.00000000"],
                             ["0.3", "0.00000001", "0.00000001", "0.29999999", "0.29999999", "0.29999999"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TD([["10", "1.5"]], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TD([["10", "1.5"]], -1)},
    {"id": "pitch-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TD([["10", "1.5"], ["10", "0"]], 3)},
    {"id": "pitch-negative", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TD([["10", "-1"]], 3)},
    {"id": "diameter-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TD([["-0", "1"]], 3)},
    {"id": "minor-diameter-small", "case": "boundary", "covers": ["minor-diameter-positive"],
     "oracle": "minor-diameter-positive", "input": TD([["1", "0.92"]], 4),
     "expected": SONUC(DPC, [["1", "0.92", "0.7967", "0.4024", "0.0041", "0.0800"]])},
    {"id": "minor-diameter-negative", "case": "invalid", "covers": ["minor-diameter-positive"], "oracle": "sozlesme",
     "input": TD([["1", "0.93"]], 4)},
    {"id": "minor-diameter-tight", "case": "boundary", "covers": ["minor-diameter-positive", "rounds-to-zero"],
     "oracle": "minor-diameter-positive", "input": TD([["1", "0.92376043"]], 8),
     "expected": SONUC(DPC, [["1", "0.92376043", "0.80000000", "0.40000000", "0.00000000", "0.07623957"]])},
    {"id": "minor-diameter-tight-out", "case": "invalid", "covers": ["minor-diameter-positive"], "oracle": "sozlesme",
     "input": TD([["1", "0.92376044"]], 8)},
    {"id": "minor-diameter-exact-zero", "case": "invalid", "covers": ["minor-diameter-positive"],
     "oracle": "sozlesme", "input": TD([[Z, P22]], 8)},
    {"id": "minor-diameter-just-positive", "case": "boundary", "covers": ["minor-diameter-positive"],
     "oracle": "minor-diameter-positive", "input": TD([[Z1, P22]], 8),
     "expected": SONUC(DPC, [[Z1, P22, "8660254037844386467637.23170753", "4330127018922193233818.61585377",
                              "0.00000001", "825317547305483084546.53963442"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": TD([[N, "1"]], 2),
     "expected": SONUC(DPC, [[N, "1", "0.87", "9" * 31 + "8.35", "9" * 31 + "7.92", "9" * 31 + "8.00"]])},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": TD([[N + ".99999999", "0.00000001"]], 8),
     "expected": SONUC(DPC, [[N + ".99999999", "0.00000001", "0.00000001", N + ".99999998", N + ".99999998",
                              N + ".99999998"]])},
    {"id": "rounded-result-over-pattern", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TD([[N + ".99999999", "0.00000001"]], 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": TD([], 2), "expected": SONUC(DPC, [])},
    {"id": "no-rows-collision", "case": "invalid", "covers": ["no-rows", "output-name-collision"],
     "oracle": "sozlesme", "input": TD([], 2, ("d", "P", "H"))},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": TD([], 9)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": TD([["6.125", "1"], ["10.125", "1"]], 2),
     "expected": SONUC(DPC, [["6.125", "1", "0.87", "5.48", "5.04", "5.13"],
                             ["10.125", "1", "0.87", "9.48", "9.04", "9.13"]])},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": TD([["4.5", "0.0000001"], ["1", "0.92"]], 2),
     "expected": SONUC(DPC, [["4.5", "0.0000001", "0.00", "4.50", "4.50", "4.50"],
                             ["1", "0.92", "0.80", "0.40", "0.00", "0.08"]])},
    {"id": "no-intermediate-rounding", "case": "edge", "covers": ["half-up-tie", "no-intermediate-rounding"],
     "oracle": "no-intermediate-rounding", "input": TD([["10", "1.5"]], 0),
     "expected": SONUC(DPC, [["10", "1.5", "1", "9", "8", "9"]])},
    {"id": "case-different-names", "case": "edge", "covers": ["output-name-collision"],
     "oracle": "output-name-collision",
     "input": TD([["x", "", "y", "", "16", "2"]], 1, ("h", "D2", "D1", "Tap_drill", "d", "P")),
     "expected": SONUC(["h", "D2", "D1", "Tap_drill"] + DPC, [["x", "", "y", "", "16", "2", "1.7", "14.7", "13.8",
                                                              "14.0"]])},
    {"id": "collision-h", "case": "invalid", "covers": ["output-name-collision"], "oracle": "sozlesme",
     "input": TD([["10", "1.5", "x"]], 3, ("d", "P", "H"))},
    {"id": "collision-tap-drill", "case": "invalid", "covers": ["output-name-collision"], "oracle": "sozlesme",
     "input": TD([["10", "1.5", "8.5"]], 3, ("d", "P", "tap_drill"))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": TD([["010", "1.50"], ["6.000", "01"]], 3),
     "expected": SONUC(DPC, [["010", "1.50", "1.299", "9.026", "8.376", "8.500"],
                             ["6.000", "01", "0.866", "5.350", "4.917", "5.000"]])},
    {"id": "names-literal", "case": "edge", "covers": ["names-literal"], "oracle": "names-literal",
     "input": TD([["6", "abc", "1"]], 3, (" ", "d", "x"), " ", "x"),
     "expected": SONUC([" ", "d", "x"] + CIKIS, [["6", "abc", "1", "0.866", "5.350", "4.917", "5.000"]])},
    # şema ve alanlar arası kurallar
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": TD([["10", "1.5"]], 3, hatve="d")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": TD([["10", "1.5"]], 3, hatve="pitch")},
    {"id": "pitch-cell-empty", "case": "invalid", "oracle": "sozlesme", "input": TD([["10", "1.5"], ["6", ""]], 3)},
    {"id": "designation-in-cell", "case": "invalid", "oracle": "sozlesme", "input": TD([["M10x1.5", "1.5"]], 3)},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": TD([["10", "1,5"]], 3)},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(DP, [["10", "1.5"]]), "diameter_column": "d", "pitch_column": "P"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**TD([], 3), "unit": "mm"}},
]
