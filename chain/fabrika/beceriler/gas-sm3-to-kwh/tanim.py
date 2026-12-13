from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gas-sm3-to-kwh"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert standard-condition gas volume (Sm3) to energy in kWh per row with a gross calorific value "
            "given as kWh/Sm3 or kcal/Sm3, exactly, and append it as the energy_kwh column of the shared table.")
GOVDE = (
    "Her satırda standart koşuldaki gaz hacmini (Sm³) üst ısıl değerle çarparak enerjiyi kWh olarak hesaplar ve "
    "tek yeni sütun `energy_kwh` olarak tablonun sonuna ekler. Diğer sütunlar, hücreleri ve satır sırası "
    "değişmez. Kaynak: E = V × H; birim bağıntıları NIST SP 811 Ek B (1 kcal = 4.1868 kJ, 1 kWh = 3600 kJ).\n\n"
    "Girdi: `table`, `volume_column`, `calorific_value` (`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, "
    "tam olarak bir alan), `calorific_unit` (`\"kWh/Sm3\"` ya da `\"kcal/Sm3\"`, birebir), `decimals` (0–8 tam "
    "sayı); hepsi zorunlu, başka alan yok.\n\n"
    "Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). Hacim V ≥ 0; ısıl "
    "değer H > 0 (sabit satır olmasa da, sütun her satırda doğrulanır).\n\n"
    "Hesap: `kWh/Sm3` için E = V × H; `kcal/Sm3` için E = V × H × 0.001163 (4.1868 / 3600, kesin). Kesin çarpım "
    "bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır; `decimals` 0 ise nokta yok; `-0` yazılmaz. Yuvarlanmış sonucun tam kısmı 32 basamağı "
    "aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: adı geçen sütunlar tabloda vardır ve birbirinden farklıdır; tabloda `energy_kwh` sütunu yoktur "
    "(harf duyarlı); her satır başlık genişliğindedir. Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız `energy_kwh` adı eklenir; parametreler yine "
    "denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "volume_column", "calorific_value", "calorific_unit", "decimals"],
    "description": "Tablo, Sm³ hacim sütunu, ısıl değer (sütun ya da sabit), ısıl değer birimi ve kesir basamağı.",
    "properties": {
        "table": TABLO, "volume_column": SUTUN_ADI,
        "calorific_value": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "calorific_unit": {"enum": ["kWh/Sm3", "kcal/Sm3"]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-calorific", "constant-calorific", "kcal-unit", "kwh-unit"]
SINIRLAR = ["calorific-positive", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "volume-nonnegative"]
UCLAR = ["column-name-exact", "duplicate-rows", "equal-decimal-forms", "half-up-tie", "kcal-exact-factor",
         "not-a-tie", "result-column-case"]
KAPSAM = {
    "column-calorific": "Isıl değer aynı satırdaki sütundan; satırdan satıra farklı olabilir.",
    "constant-calorific": "Isıl değer bütün satırlar için aynı sabit ondalık metin.",
    "kcal-unit": "`kcal/Sm3`: E = V × H × 0.001163.",
    "kwh-unit": "`kWh/Sm3`: E = V × H.",
    "calorific-positive": "H > 0: `0.00000001` geçerli; sabit `0`, `0.00000000`, sütunda `-0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yazılmaz) ve 8 geçerli; -1 ve 9 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hacim ve ısıl değer kesin çarpılır; 9 kesir basamağı hücrede ya da "
                           "sabitte INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `energy_kwh` adı eklenir; birim, sabit ve sütun adları yine denetlenir.",
    "volume-nonnegative": "V ≥ 0: `0`, `-0`, `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "column-name-exact": "Ad eşleşmesi birebir: yalnız boşluk ad `\" \"` geçerli; `Isil` ile `isil` farklı.",
    "duplicate-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; birleştirme yok.",
    "equal-decimal-forms": "`007`, `10.50`, `02`, `100.0` sayısal değeriyle çarpılır; girdi hücreleri aynen kalır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.25 → `1.3`, 0.05 → `0.1`, 2.45 → `2.5`.",
    "kcal-exact-factor": "kcal çarpanı kesin 0.001163: 0.5815 → `0.582`, 1.7445 → `1.745` (kayan noktayla kayabilir).",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler en yakına: 1.12499999 → `1.12`, 1.12500001 → `1.13`.",
    "result-column-case": "`Energy_kWh` ve `ENERGY_KWH` sütunları çakışma sayılmaz ve aynen taşınır.",
}
ORNEK_GECERLI = "kwh-constant"
ORNEK_GECERSIZ = "volume-negative"
OGRETI = ("Enerji, hacim ile ısıl değerin kesin çarpımıdır; ısıl değer kcal/Sm³ ise ayrıca kesin 0.001163 ile "
          "çarpılır. Sonuç yalnız sonda bir kez, tam yarıda sıfırdan uzağa yuvarlanır ve tam `decimals` kesir "
          "basamağıyla yazılır. Eksi hacim ya da sıfır/eksi ısıl değer, tek bir satırda bile olsa, bütün girdiyi "
          "geçersiz kılar.")
KAYNAK = ("Tanım E = V × H; birim bağıntıları NIST Special Publication 811 (2008) Ek B: 1 cal_IT = 4.1868 J, "
          "1 kWh = 3.6 MJ; dolayısıyla 1 kcal/Sm³ = 4.1868 / 3600 = 0.001163 kWh/Sm³ (kesin). Beklenen değerler "
          "beceri koşusundan önce elle çarpılıp yuvarlandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin çarpım (kcal için ayrıca × 0.001163 = 1163/1000000), sonra `decimals` basamağından
sonraki kısım yarıyla karşılaştırılır; tam yarıda sıfırdan uzağa (`half_up`). Sonuç her zaman tam `decimals` kesir
basamağıyla yazılır, `decimals` 0 ise nokta yok.

Notlar:
- `decimals` için `2.0` gibi tam değerli JSON sayısıyla geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından
  `2.0`, `2` olarak serileşir ve girdi geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu kural vektörle
  sınanmadı.
- Sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı: hacim hücresinde `-0.0` / `-0.00000000` gibi kesirli
  eksi sıfır yazımları (sözleşme yalnız `-0` için "sıfırdır, geçerli" der); `volume_column` ya da
  `calorific_value.column` olarak verilen ad `energy_kwh` iken başka hata olmaması durumu (zaten tablo çakışmasıyla
  geçersiz).

## kwh-constant
Sözleşme Örnek 1. H = 10.5 kWh/Sm³, decimals 2.
100 × 10.5 = 1050 → 1050.00; 12.345 × 10.5 = 129.6225 → 129.62 (3. basamak 2); 0 → 0.00;
0.13 × 10.5 = 1.365 tam yarı → 1.37; -0 sıfırdır → 0.00 (girdi hücresi `-0` aynen kalır).

## kcal-column
Sözleşme Örnek 2. Isıl değer sütundan, kcal/Sm³, decimals 2.
S1: 1000 × 9155 = 9155000; × 0.001163 = 10647.265 tam yarı → 10647.27.
S2: 250.5 × 8250 = 2066625; × 0.001163 = 2403.484875 → 2403.48.
S3: 1 × 9000.5 × 0.001163 = 10.4675815 → 10.47. `not` sütunu (boş hücre) denetlenmez.

## kwh-column
Isıl değer sütundan, kWh/Sm³, decimals 3.
120 × 10.64 = 1276.8 → 1276.800; 75.5 × 11.2 = 845.6 → 845.600; 0.001 × 9.87 = 0.00987 → 4. basamak 7 → 0.010.

## kcal-constant
Sabit H = 9155 kcal/Sm³, decimals 3. 9155 × 0.001163 = 10.647265 kWh/Sm³.
V 1 → 10.647265 → 10.647; V 250 → 2661.81625 → 2661.816; V 0.5 → 5.3236325 → 5.324; V 0 → 0.000.

## decimals-zero
Sözleşme Örnek 3. H 0.5 kWh/Sm³, decimals 0: 3 × 0.5 = 1.5 → 2; 1 × 0.5 = 0.5 → 1; 0.4 × 0.5 = 0.2 → 0.
Nokta yazılmaz.

## decimals-eight
Sabit H = 0.12345678 kcal/Sm³, decimals 8. 0.12345678 × 0.001163 = 0.12345678 × (0.001 + 0.000163)
= 0.00012345678 + 0.00002012345514 = 0.00014358023514.
V 1 → 0.00014358|023514 → 9. basamak 0 → 0.00014358.
V 100000000 → 14358.023514 → 14358.02351400. V 0 → 0.00000000.

## volume-smallest
Sabit H 1 kWh/Sm³, decimals 8: V 0.00000001 → 0.00000001; V 0.00000002 → 0.00000002; V -0 → 0.00000000.
Hemen dışı: V -0.00000001 eksi hacim → INVALID_INPUT (volume-negative).

## calorific-smallest
Sabit H 0.00000001 kWh/Sm³ (sıfırdan büyük en küçük değer), decimals 8:
V 100000000 → 1 → 1.00000000; V 1 → 0.00000001; V 0.5 → 0.000000005 tam yarı → 0.00000001.
Hemen dışı: sabit 0, sabit 0.00000000, sütunda -0 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. Sabit H 1 kWh/Sm³, decimals 0: V N → N (32 tam basamak, sınırda geçerli); V N.4 → N (0.4 < 0.5);
V 0.00000001 → 0.
Hemen dışı: V N × H 10 ≈ 10^33 → INVALID_INPUT; V N.5 × 1 = N.5, decimals 0 → half_up → 10^32 (33 basamak) →
INVALID_INPUT.

## integer-digits-half-kept
V N.5, H 1 kWh/Sm³, decimals 1 → N.5 yazılır (tam kısım 32 basamak; yuvarlama yok) → geçerli.

## no-rows
Sözleşme Örnek 4: columns [sayac, hacim, ust_isil_kcal, not], rows [] → aynı sütunlar + energy_kwh, rows [].
Sabit ısıl değerle: columns [v], sabit 10.5 → columns [v, energy_kwh], rows [].
Satırsızken birim `MJ/Sm3`, sabit `0`, tabloda olmayan ısıl değer sütunu → INVALID_INPUT.

## half-up-tie
Sabit H 0.5 kWh/Sm³, decimals 1:
2.5 × 0.5 = 1.25 → 1.3 (half_even 1.2 olurdu); 0.1 × 0.5 = 0.05 → 0.1 (half_even 0.0);
4.9 × 0.5 = 2.45 → 2.5 (half_even 2.4); 0.7 × 0.5 = 0.35 → 0.4.

## kcal-exact-factor
Sabit H 1000 kcal/Sm³ → 1.163 kWh/Sm³, decimals 3:
V 0.5 → 0.5815 tam yarı → 0.582; V 1.5 → 1.7445 tam yarı → 1.745 (half_even 1.744); V 1 → 1.163;
V 2.5 → 2.9075 tam yarı → 2.908. Çarpan kayan noktayla (4.1868/3600) hesaplanırsa tam yarılar kayabilir.

## not-a-tie
Sabit H 1 kWh/Sm³, decimals 2: 1.12499999 → 1.12; 1.12500001 → 1.13; 0.00499999 → 0.00; 0.005 tam yarı → 0.01.

## equal-decimal-forms
Isıl değer sütundan (isil), kWh/Sm³, decimals 2:
007 × 10.50 = 7 × 10.5 = 73.5 → 73.50; 100.0 × 1.000 = 100 → 100.00; 0.50 × 02 = 1 → 1.00.
Girdi hücreleri (`007`, `10.50`, `100.0`, `02`, `not` sütunundaki `-0`) aynen kalır.

## column-name-exact
Sütunlar [" ", Isil, isil]; volume_column " " (yalnız boşluk), ısıl değer sütunu `isil`; `Isil` adı geçmez ve
denetlenmez (`x`, boş). kWh/Sm³, decimals 1: 2 × 3 = 6 → 6.0; 1.5 × 2 = 3 → 3.0.

## result-column-case
Sütunlar [hacim, Energy_kWh, ENERGY_KWH] çakışma değildir, aynen taşınır. Sabit H 10 kWh/Sm³, decimals 0:
5 × 10 = 50 → 50; 0.04 × 10 = 0.4 → 0.

## duplicate-rows
Sabit H 11 kWh/Sm³, decimals 1. Aynı satır iki kez: 3.15 × 11 = 34.65 → 34.7 (iki satırda da);
aynı abone/dönem, hacim 0 → 0.0. Satırlar birleştirilmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, hacim, isil, birim, ondalik: {  # noqa: E731
    "table": tablo, "volume_column": hacim, "calorific_value": isil, "calorific_unit": birim, "decimals": ondalik}
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
KWH, KCAL = "kWh/Sm3", "kcal/Sm3"
V = ["v"]
VE = ["v", "energy_kwh"]
TEK = lambda degerler: [[d] for d in degerler]  # noqa: E731
N = "9" * 32
ORNEK1 = [["A1", "2026-01", "100"], ["A1", "2026-02", "12.345"], ["B7", "2026-01", "0"], ["B7", "2026-02", "0.13"],
          ["C3", "2026-01", "-0"]]
ORNEK2_SUT = ["sayac", "hacim", "ust_isil_kcal", "not"]
ORNEK2 = [["S1", "1000", "9155", ""], ["S2", "250.5", "8250", "tahmini"], ["S3", "1", "9000.5", "x"]]
HV = ["hacim", "isil"]
HVE = ["hacim", "isil", "energy_kwh"]
VEKTORLER = [
    # bölümler
    {"id": "kwh-constant", "case": "typical", "covers": ["constant-calorific", "half-up-tie", "kwh-unit",
                                                          "volume-nonnegative"],
     "oracle": "kwh-constant",
     "input": B(T(["abone", "donem", "hacim_sm3"], ORNEK1), "hacim_sm3", SAB("10.5"), KWH, 2),
     "expected": SONUC(["abone", "donem", "hacim_sm3", "energy_kwh"],
                       EK(ORNEK1, ["1050.00", "129.62", "0.00", "1.37", "0.00"]))},
    {"id": "kcal-column", "case": "typical", "covers": ["column-calorific", "kcal-unit"], "oracle": "kcal-column",
     "input": B(T(ORNEK2_SUT, ORNEK2), "hacim", SUT("ust_isil_kcal"), KCAL, 2),
     "expected": SONUC(ORNEK2_SUT + ["energy_kwh"], EK(ORNEK2, ["10647.27", "2403.48", "10.47"]))},
    {"id": "kwh-column", "case": "typical", "covers": ["column-calorific", "kwh-unit"], "oracle": "kwh-column",
     "input": B(T(HV, [["120", "10.64"], ["75.5", "11.2"], ["0.001", "9.87"]]), "hacim", SUT("isil"), KWH, 3),
     "expected": SONUC(HVE, [["120", "10.64", "1276.800"], ["75.5", "11.2", "845.600"],
                             ["0.001", "9.87", "0.010"]])},
    {"id": "kcal-constant", "case": "typical", "covers": ["constant-calorific", "kcal-unit"],
     "oracle": "kcal-constant",
     "input": B(T(V, TEK(["1", "250", "0.5", "0"])), "v", SAB("9155"), KCAL, 3),
     "expected": SONUC(VE, EK(TEK(["1", "250", "0.5", "0"]), ["10.647", "2661.816", "5.324", "0.000"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-zero",
     "input": B(T(V, TEK(["3", "1", "0.4"])), "v", SAB("0.5"), KWH, 0),
     "expected": SONUC(VE, EK(TEK(["3", "1", "0.4"]), ["2", "1", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "kcal-unit"],
     "oracle": "decimals-eight",
     "input": B(T(V, TEK(["1", "100000000", "0"])), "v", SAB("0.12345678"), KCAL, 8),
     "expected": SONUC(VE, EK(TEK(["1", "100000000", "0"]), ["0.00014358", "14358.02351400", "0.00000000"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(V, TEK(["1"])), "v", SAB("10.5"), KWH, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(V, TEK(["1"])), "v", SAB("10.5"), KWH, -1)},
    {"id": "volume-smallest", "case": "boundary", "covers": ["fraction-digits-max", "volume-nonnegative"],
     "oracle": "volume-smallest",
     "input": B(T(V, TEK(["0.00000001", "0.00000002", "-0"])), "v", SAB("1"), KWH, 8),
     "expected": SONUC(VE, EK(TEK(["0.00000001", "0.00000002", "-0"]),
                              ["0.00000001", "0.00000002", "0.00000000"]))},
    {"id": "volume-negative", "case": "invalid", "covers": ["volume-nonnegative"], "oracle": "sozlesme",
     "input": B(T(V, TEK(["1", "-0.00000001"])), "v", SAB("10.5"), KWH, 2)},
    {"id": "calorific-smallest", "case": "boundary", "covers": ["calorific-positive"],
     "oracle": "calorific-smallest",
     "input": B(T(V, TEK(["100000000", "1", "0.5"])), "v", SAB("0.00000001"), KWH, 8),
     "expected": SONUC(VE, EK(TEK(["100000000", "1", "0.5"]), ["1.00000000", "0.00000001", "0.00000001"]))},
    {"id": "calorific-zero-constant", "case": "invalid", "covers": ["calorific-positive"], "oracle": "sozlesme",
     "input": B(T(V, TEK(["1"])), "v", SAB("0.00000000"), KWH, 2)},
    {"id": "calorific-negative-zero-cell", "case": "invalid", "covers": ["calorific-positive"],
     "oracle": "sozlesme",
     "input": B(T(HV, [["1", "10.5"], ["2", "-0"]]), "hacim", SUT("isil"), KCAL, 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B(T(V, TEK([N, N + ".4", "0.00000001"])), "v", SAB("1"), KWH, 0),
     "expected": SONUC(VE, EK(TEK([N, N + ".4", "0.00000001"]), [N, N, "0"]))},
    {"id": "integer-digits-half-kept", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-half-kept",
     "input": B(T(V, TEK([N + ".5"])), "v", SAB("1"), KWH, 1),
     "expected": SONUC(VE, [[N + ".5", N + ".5"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(V, TEK([N])), "v", SAB("10"), KWH, 2)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(V, TEK([N + ".5"])), "v", SAB("1"), KWH, 0)},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": B(T(V, TEK(["1.000000001"])), "v", SAB("1"), KWH, 8)},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": B(T(V, TEK(["1"])), "v", SAB("10.000000001"), KWH, 8)},
    {"id": "no-rows-column", "case": "boundary", "covers": ["column-calorific", "no-rows"], "oracle": "no-rows",
     "input": B(T(ORNEK2_SUT, []), "hacim", SUT("ust_isil_kcal"), KCAL, 2),
     "expected": SONUC(ORNEK2_SUT + ["energy_kwh"], [])},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["constant-calorific", "no-rows"], "oracle": "no-rows",
     "input": B(T(V, []), "v", SAB("10.5"), KWH, 2), "expected": SONUC(VE, [])},
    {"id": "no-rows-zero-constant", "case": "invalid", "covers": ["calorific-positive", "no-rows"],
     "oracle": "sozlesme", "input": B(T(V, []), "v", SAB("0"), KWH, 2)},
    {"id": "no-rows-bad-unit", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(V, []), "v", SAB("10.5"), "MJ/Sm3", 2)},
    {"id": "no-rows-unknown-calorific-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK2_SUT, []), "hacim", SUT("ust_isil"), KCAL, 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(V, TEK(["2.5", "0.1", "4.9", "0.7"])), "v", SAB("0.5"), KWH, 1),
     "expected": SONUC(VE, EK(TEK(["2.5", "0.1", "4.9", "0.7"]), ["1.3", "0.1", "2.5", "0.4"]))},
    {"id": "kcal-exact-factor", "case": "edge", "covers": ["half-up-tie", "kcal-exact-factor"],
     "oracle": "kcal-exact-factor",
     "input": B(T(V, TEK(["0.5", "1.5", "1", "2.5"])), "v", SAB("1000"), KCAL, 3),
     "expected": SONUC(VE, EK(TEK(["0.5", "1.5", "1", "2.5"]), ["0.582", "1.745", "1.163", "2.908"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(V, TEK(["1.12499999", "1.12500001", "0.00499999", "0.005"])), "v", SAB("1"), KWH, 2),
     "expected": SONUC(VE, EK(TEK(["1.12499999", "1.12500001", "0.00499999", "0.005"]),
                              ["1.12", "1.13", "0.00", "0.01"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms",
     "input": B(T(["hacim", "isil", "not"], [["007", "10.50", "100.0"], ["100.0", "1.000", "-0"],
                                             ["0.50", "02", ""]]), "hacim", SUT("isil"), KWH, 2),
     "expected": SONUC(["hacim", "isil", "not", "energy_kwh"],
                       [["007", "10.50", "100.0", "73.50"], ["100.0", "1.000", "-0", "100.00"],
                        ["0.50", "02", "", "1.00"]])},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": B(T([" ", "Isil", "isil"], [["2", "x", "3"], ["1.5", "", "2"]]), " ", SUT("isil"), KWH, 1),
     "expected": SONUC([" ", "Isil", "isil", "energy_kwh"], [["2", "x", "3", "6.0"], ["1.5", "", "2", "3.0"]])},
    {"id": "result-column-case", "case": "edge", "covers": ["result-column-case"], "oracle": "result-column-case",
     "input": B(T(["hacim", "Energy_kWh", "ENERGY_KWH"], [["5", "eski", "?"], ["0.04", "", ""]]), "hacim",
                SAB("10"), KWH, 0),
     "expected": SONUC(["hacim", "Energy_kWh", "ENERGY_KWH", "energy_kwh"],
                       [["5", "eski", "?", "50"], ["0.04", "", "", "0"]])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": B(T(["abone", "donem", "hacim"], [["A", "2026-01", "3.15"], ["A", "2026-01", "3.15"],
                                               ["A", "2026-01", "0"]]), "hacim", SAB("11"), KWH, 1),
     "expected": SONUC(["abone", "donem", "hacim", "energy_kwh"],
                       [["A", "2026-01", "3.15", "34.7"], ["A", "2026-01", "3.15", "34.7"],
                        ["A", "2026-01", "0", "0.0"]])},
    # önkoşullar ve şema
    {"id": "volume-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(V, TEK(["1", ""])), "v", SAB("10.5"), KWH, 2)},
    {"id": "volume-cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(V, TEK(["100,5"])), "v", SAB("10.5"), KWH, 2)},
    {"id": "constant-number-type", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(V, TEK(["1"])), "v", {"constant": 10.5}, KWH, 2)},
    {"id": "calorific-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(HV, [["1", "10"]]), "hacim", {"column": "isil", "constant": "10"}, KWH, 2)},
    {"id": "unit-superscript", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(V, TEK(["1"])), "v", SAB("10.5"), "kWh/Sm³", 2)},
    {"id": "volume-column-case", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["hacim"], TEK(["1"])), "Hacim", SAB("10.5"), KWH, 2)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(HV, [["10", "10"]]), "hacim", SUT("hacim"), KWH, 2)},
    {"id": "result-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["hacim", "energy_kwh"], [["1", ""]]), "hacim", SAB("10.5"), KWH, 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(V, TEK(["1"])), "v", SAB("10.5"), KWH, 2), "standard_temperature": "15"}},
]
