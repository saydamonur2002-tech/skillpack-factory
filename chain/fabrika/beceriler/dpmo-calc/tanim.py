from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "dpmo-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute defects per unit (DPU), defects per opportunity (DPO) and defects per million opportunities "
            "(DPMO) exactly for each row and append them as three fixed columns of the shared table.")
GOVDE = (
    "Her satırda hata sayısı (D, `defects_column`), birim sayısı (U, `units_column`) ve birim başına hata fırsatından "
    "(O, `opportunities_column`) DPU = D / U, DPO = D / (U·O) ve DPMO = D·1000000 / (U·O) hesaplar ve sırasıyla "
    "`dpu`, `dpo`, `dpmo` adlı üç sütun olarak tablonun sonuna ekler. Girdi sütunları, sırası ve satır sırası "
    "değişmez. Kaynak: Altı Sigma terminolojisindeki genel tanımlar.\n\n"
    "Girdi: `table`, `defects_column`, `units_column`, `opportunities_column`; dördü zorunludur, başka alan yoktur "
    "(`decimals` da fazla alandır); üç sütun adı birbirinden farklıdır.\n\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır) ve tam sayı değerlidir (`12.0` = 12, `12.5` geçersiz).\n"
    "- D ≥ 0, U ≥ 1, O ≥ 1 ve D ≤ U·O (DPO ≤ 1). D > U geçerlidir (DPU 1'i aşabilir).\n"
    "- Kesin kesir; kayan nokta yok. Her değer kendi kesin kesrinden tek adımda `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve her zaman sabit basamakla yazılır: `dpu` 4, `dpo` 8, `dpmo` 2 kesir basamağı. DPMO "
    "yuvarlanmış DPO'dan, DPO yuvarlanmış DPU'dan hesaplanmaz. Negatif sıfır yazılmaz.\n"
    "- Satırlar bağımsızdır; aynı değerli satırlar ayrı ayrı hesaplanır. Adı geçmeyen sütunlar denetlenmez ve "
    "aynen taşınır. Satırsız tablo: yalnız üç sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır; `dpu`, `dpo`, `dpmo` adlarından "
    "biri tabloda varsa girdi geçersizdir (birebir dizgi eşitliği; `DPMO` farklı bir addır). Sigma düzeyi, verim ve "
    "satırların toplanması kapsam dışıdır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "defects_column", "units_column", "opportunities_column"],
    "description": "Tablo ile hata, birim ve birim başına fırsat sütunlarının adları.",
    "properties": {"table": TABLO, "defects_column": SUTUN_ADI, "units_column": SUTUN_ADI,
                   "opportunities_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-line"]
SINIRLAR = ["defects-max", "defects-min", "fraction-digits-max", "integer-digits-max", "integer-valued", "no-rows",
            "opportunities-min", "units-min"]
UCLAR = ["blank-name", "direct-rounding", "dpu-above-one", "duplicate-rows", "equal-decimal-forms", "exact-large",
         "half-up-tie", "negative-zero", "output-name-case", "unchecked-columns"]
KAPSAM = {
    "multi-line": "Üç hat: sonlu ondalık, sonsuz ondalıklı kesir (7/300, 7/900) ve sıfır hata.",
    "defects-min": "Hata `0` ve `-0` geçerli, sonuçlar sıfır; hemen dışı `-1` INVALID_INPUT.",
    "units-min": "Birim `1` geçerli; `0` ve `-0` INVALID_INPUT.",
    "opportunities-min": "Fırsat `1` geçerli (DPU = DPO); `0` INVALID_INPUT.",
    "defects-max": "D = U·O geçerli (DPO `1.00000000`, DPMO `1000000.00`); D = U·O + 1 INVALID_INPUT.",
    "integer-valued": "`6.0` ve `12.00000000` tam sayı sayılır; hata `12.00000001`, fırsat `2.5`, birim `400.5` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı `12.00000000` geçerli; 9 kesir basamaklı `12.000000000` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı hücreler geçerli ve DPU 32 tam basamakla yazılır; 33 basamaklı hücre "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç sütun adı eklenir; adı geçen sütun eksikse ya da çıkış adı tabloda varsa yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: 0.03125 → 0.0313, 0.001953125 → 0.00195313, 1953.125 → 1953.13.",
    "direct-rounding": "Her değer kendi kesrinden tek adımda yuvarlanır: 1/20000 üç değerde de tam yarı (yukarı); "
                       "1/20001 yarının hemen altı, 8 basamağa ara yuvarlama yapılsaydı DPU yanlışlıkla 0.0001 olurdu.",
    "dpu-above-one": "D > U geçerli: 29/3 → DPU 9.6667, DPO 29/51.",
    "exact-large": "16 basamaklı değerlerle kesin kesir: 8·10^15/3 → 2666666666666666.6667 (kayan nokta .5000 verir).",
    "equal-decimal-forms": "`007`, `0400`, `000`, `6.0` sayısal değerleriyle hesaplanır; hücreler olduğu gibi kalır.",
    "negative-zero": "`-0` hata `0.0000`, `0.00000000`, `0.00` yazılır, eksi işaretsiz.",
    "output-name-case": "Tabloda `DPU`, `Dpo`, `DPMO` sütunları varken geçerli; küçük harfli üç sütun eklenir.",
    "blank-name": "Yalnız boşluktan oluşan ad (`\" \"`) geçerli bir sütun adıdır ve birebir eşlenir.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı, aynı sonuçla hesaplanır; teklik denetimi yok.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `1e3`, `-` hücreleri denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "three-lines"
ORNEK_GECERSIZ = "units-zero"
OGRETI = ("DPU = D / U, DPO = D / (U·O), DPMO = D·10^6 / (U·O). Üç değer de kesin kesir olarak hesaplanır ve her biri "
          "kendi kesrinden bir kez, tam yarıda sıfırdan uzağa 4, 8 ve 2 kesir basamağına yuvarlanır; birinin yuvarlanmış "
          "değeri ötekinin girdisi olmaz. Bir fırsat en çok bir hata verdiğinden D ≤ U·O olmalıdır; birim ve fırsat en "
          "az 1, hata en az 0 olan tam sayılardır.")
KAYNAK = ("Tanımlar: Altı Sigma terminolojisindeki DPU = D / U, DPO = D / (U·O), DPMO = DPO·10^6 (sözleşmedeki "
          "bağlayıcı tanım). Beklenen değerler beceri koşusundan önce elle uzun bölmeyle hesaplandı; yalnız aritmetik "
          "denetimi için ayrı küçük bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda DPU = D / U, DPO = D / (U·O), DPMO = D·1000000 / (U·O) kesin kesir olarak bulundu,
sonra her biri kendi kesrinden 4, 8 ve 2 kesir basamağına yuvarlandı: kesilen kısım yarıdan küçükse aşağı, yarı ya
da büyükse yukarı (değerler ≥ 0 olduğundan `half_up` = yukarı). Sütun düzeni: girdi sütunları, sonra `dpu`, `dpo`,
`dpmo`.

Varsayımlar (sözleşme açıkça söylemiyor; bunları sınayan vektör yazılmadı, yalnız aşağıdaki biçim kabulü
kullanıldı):
- Sonuç `{"table": {...}}` biçimindedir.
- Hücreler tam sayı değerli olmasa da önce desene bakılır; desene uymayan ya da tam sayı olmayan hücre aynı
  INVALID_INPUT'u verir, hangi kuralın önce uygulandığı sonucu değiştirmez.

## three-lines
Sözleşme Örnek 1. H1: 12/400 = 0.03 → 0.0300; 12/2000 = 0.006 → 0.00600000; 6000 → 6000.00.
H2: 7/300 = 0.02333… → 5. basamak 3 → 0.0233; 7/900 = 0.00777777|77… → 0.00777778; 7000000/900 = 7777.77|7… →
7777.78. H3: D = 0 → 0.0000, 0.00000000, 0.00.

## half-up-tie
Sözleşme Örnek 2. 1/32 = 0.03125 → tam yarı → 0.0313; 1/160 = 0.00625 → 0.00625000; 6250.00.
1/512 = 0.001953125 → 4 basamak: kalan 0.000053125 > yarı (0.00005) → 0.0020; 8 basamak: 0.00195312|5 tam yarı →
0.00195313; DPMO 1953.12|5 → 1953.13. 9/4 = 2.25 → 2.2500; 9/24 = 0.375 → 0.37500000; 375000.00.
6.0/10/1 = 0.6 → 0.6000, 0.60000000, 600000.00.

## direct-rounding
D = 1, O = 10000. U = 20000: U·O = 2·10^8. DPU 1/20000 = 0.00005 → 4 basamakta tam yarı → 0.0001;
DPO 1/(2·10^8) = 0.000000005 → 8 basamakta tam yarı → 0.00000001; DPMO 10^6/(2·10^8) = 0.005 → 0.01.
U = 20001: DPU 1/20001 = 0.0000499975… < 0.00005 → 0.0000 (önce 8 basamağa yuvarlanıp 0.00005000 olsaydı yanlışlıkla
0.0001 çıkardı); DPO 1/200010000 = 0.00000000499975… → 0.00000000; DPMO 0.00499975… → 0.00.
U = 19999: DPU 0.0000500025… → 0.0001; DPO 0.00000000500025… → 0.00000001; DPMO 0.00500025… → 0.01.

## dpu-above-one
29 / 3 / 17: U·O = 51, 29 ≤ 51. DPU 29/3 = 9.66666… → 9.6667; DPO 29/51 = 0.56862745|09… → 0.56862745;
DPMO 29000000/51 = 568627.45|09… → 568627.45.
5 / 1 / 5: DPU 5 → 5.0000; DPO 5/5 = 1 → 1.00000000; DPMO 1000000.00.

## exact-large
3000000000000000 / 1 / 8000000000000000 (3·10^15, 8·10^15): DPU 3·10^15 → 3000000000000000.0000;
DPO 3/8 = 0.375 → 0.37500000; DPMO 375000.00.
8000000000000000 / 3 / 3000000000000000: U·O = 9·10^15 ≥ 8·10^15. DPU 8·10^15/3 = 2666666666666666.666… →
2666666666666666.6667; DPO 8/9 = 0.88888888|8… → 0.88888889; DPMO 888888.88|8… → 888888.89.

## integer-digits-max
N9 = 32 dokuz (10^32 − 1), P = 10^31 (1 ve 31 sıfır; 32 basamak).
N9 / 1 / N9: D = U·O; DPU = N9 → N9.0000 (32 tam basamak); DPO 1 → 1.00000000; DPMO 1000000.00.
P / 1 / P: DPU P → P.0000; DPO 1; DPMO 1000000.00.
1 / P / P: DPU 10^-31 → 0.0000; DPO 10^-62 → 0.00000000; DPMO 10^-56 → 0.00.
33 basamaklı birim (10^32) desen dışı → INVALID_INPUT.

## defects-min
0 / 50 / 10 ve -0 / 7 / 3 → üçü de sıfır: 0.0000, 0.00000000, 0.00 (eksi işaretsiz). D = -1 → INVALID_INPUT.

## units-min
1 / 1 / 1: 1.0000, 1.00000000, 1000000.00. 0 / 1 / 3: sıfırlar. 2 / 1 / 3: DPU 2 → 2.0000; DPO 2/3 → 0.66666667;
DPMO 666666.66|6… → 666666.67. U = 0 ve U = -0 → INVALID_INPUT.

## opportunities-min
O = 1 iken DPU = DPO: 1/3 → 0.3333 ve 0.33333333, DPMO 333333.33; 2/9 → 0.2222, 0.22222222, 222222.22;
1/8 → 0.1250, 0.12500000, 125000.00. O = 0 → INVALID_INPUT.

## defects-max
5/1/5 ve 12/3/4 (D = U·O): DPO 1.00000000, DPMO 1000000.00; DPU 5.0000 ve 4.0000. 7/2/3 (7 > 6) → INVALID_INPUT.

## integer-valued
`6.0` / 10 / 1 → 0.6000, 0.60000000, 600000.00. `12.00000000` / 400 / 5 → H1 ile aynı: 0.0300, 0.00600000,
6000.00. D `12.00000001`, O `2.5`, U `400.5` → INVALID_INPUT.

## fraction-digits-max
`12.00000000` (8 kesir basamağı) geçerli (yukarıda); `12.000000000` (9 kesir basamağı) desen dışı → INVALID_INPUT.

## no-rows
columns [hat, hata, birim, firsat], rows [] → columns + dpu, dpo, dpmo; rows []. Satırsızken `firsat` sütunu yoksa
ya da tabloda `dpo` varsa → INVALID_INPUT.

## equal-decimal-forms
`12` / `007` / `0400`: U·O = 2800. DPU 12/7 = 1.71428|5… → 1.7143; DPO 12/2800 = 0.00428571|42… → 0.00428571;
DPMO 12000000/2800 = 4285.71|42… → 4285.71. `000` / `05` / `1` → sıfırlar. `6.0` / `10` / `01` → 0.6000,
0.60000000, 600000.00.

## negative-zero
`-0` / 4 / 2 → 0.0000, 0.00000000, 0.00.

## output-name-case
Tablo [DPU, Dpo, DPMO, d, u, o]; satır x, y, z, 1, 7, 3: DPU 1/7 = 0.14285… → 0.1429; DPO 1/21 = 0.04761904|76… →
0.04761905; DPMO 47619.04|7… → 47619.05. Sonuç sütunları [DPU, Dpo, DPMO, d, u, o, dpu, dpo, dpmo].

## blank-name
Sütun `" "` hata sütunu: 2 / 3 / 7 → DPU 2/3 → 0.6667; DPO 2/21 = 0.09523809|5… → 0.09523810; DPMO 95238.09|5… →
95238.10.

## duplicate-rows
İki kez 1 / 6 / 1: her biri DPU 0.1666… → 0.1667, DPO 0.16666666|6… → 0.16666667, DPMO 166666.66|6… → 166666.67.
Arada 1 / 2 / 3: DPU 0.5000; DPO 1/6 → 0.16666667; DPMO 166666.67.

## unchecked-columns
`not` sütunu `abc`, boş, `1e3`, `-`: denetlenmez, aynen taşınır. Satırlar 3/8/1 → 0.3750, 0.37500000, 375000.00;
5/16/1 → 0.3125, 0.31250000, 312500.00; 11/16/1 → 0.6875, 0.68750000, 687500.00; 0/1/1 → sıfırlar.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
CIK = ["dpu", "dpo", "dpmo"]
DUO = ["D", "U", "O"]
SIFIR = ["0.0000", "0.00000000", "0.00"]
TAM = ["1.00000000", "1000000.00"]


def DP(satirlar, sutunlar=DUO, d="D", u="U", o="O"):
    return {"table": T(sutunlar, satirlar), "defects_column": d, "units_column": u, "opportunities_column": o}


def GEC(vid, covers, oracle, satirlar, ekler, case="boundary"):
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle, "input": DP(satirlar),
            "expected": SONUC(DUO + CIK, EK(satirlar, ekler))}


def RED(vid, satirlar, covers=(), **kw):
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": DP(satirlar, **kw)}


N9 = "9" * 32
P = "1" + "0" * 31
HAT = ["hat", "hata", "birim", "firsat"]
HATLAR = [["H1", "12", "400", "5"], ["H2", "7", "300", "3"], ["H3", "0", "50", "10"]]
YARI = [["1", "32", "5"], ["1", "512", "1"], ["9", "4", "6"], ["6.0", "10", "1"]]
DOGRUDAN = [["1", "20000", "10000"], ["1", "20001", "10000"], ["1", "19999", "10000"]]
NOT = [["a", "3", "8", "1", "abc"], ["b", "5", "16", "1", ""], ["c", "11", "16", "1", "1e3"], ["d", "0", "1", "1", "-"]]
VEKTORLER = [
    {"id": "three-lines", "case": "typical", "covers": ["defects-min", "multi-line"], "oracle": "three-lines",
     "input": DP(HATLAR, HAT, "hata", "birim", "firsat"),
     "expected": SONUC(HAT + CIK, EK(HATLAR, [["0.0300", "0.00600000", "6000.00"],
                                             ["0.0233", "0.00777778", "7777.78"], SIFIR]))},
    # sınırlar
    GEC("defects-zero", ["defects-min", "negative-zero"], "defects-min", [["0", "50", "10"], ["-0", "7", "3"]],
        [SIFIR, SIFIR]),
    RED("defects-negative", [["1", "5", "2"], ["-1", "5", "2"]], ["defects-min"]),
    GEC("units-min", ["units-min"], "units-min", [["1", "1", "1"], ["0", "1", "3"], ["2", "1", "3"]],
        [["1.0000"] + TAM, SIFIR, ["2.0000", "0.66666667", "666666.67"]]),
    RED("units-zero", [["0", "0", "5"]], ["units-min"]),
    RED("units-negative-zero", [["0", "-0", "5"]], ["units-min"]),
    GEC("opportunities-min", ["opportunities-min"], "opportunities-min", [["1", "3", "1"], ["2", "9", "1"],
                                                                         ["1", "8", "1"]],
        [["0.3333", "0.33333333", "333333.33"], ["0.2222", "0.22222222", "222222.22"],
         ["0.1250", "0.12500000", "125000.00"]]),
    RED("opportunities-zero", [["0", "5", "0"]], ["opportunities-min"]),
    GEC("defects-max", ["defects-max", "dpu-above-one"], "defects-max", [["5", "1", "5"], ["12", "3", "4"]],
        [["5.0000"] + TAM, ["4.0000"] + TAM]),
    RED("defects-over-max", [["7", "2", "3"]], ["defects-max"]),
    GEC("integer-valued", ["equal-decimal-forms", "fraction-digits-max", "integer-valued"], "integer-valued",
        [["6.0", "10", "1"], ["12.00000000", "400", "5"]],
        [["0.6000", "0.60000000", "600000.00"], ["0.0300", "0.00600000", "6000.00"]]),
    RED("defects-not-integer-tiny", [["12.00000001", "400", "5"]], ["integer-valued"]),
    RED("opportunities-not-integer", [["1", "4", "2.5"]], ["integer-valued"]),
    RED("units-not-integer", [["1", "400.5", "5"]], ["integer-valued"]),
    RED("fraction-digits-over", [["12.000000000", "400", "5"]], ["fraction-digits-max"]),
    GEC("integer-digits-max", ["integer-digits-max"], "integer-digits-max",
        [[N9, "1", N9], [P, "1", P], ["1", P, P]],
        [[N9 + ".0000"] + TAM, [P + ".0000"] + TAM, SIFIR]),
    RED("integer-digits-over", [["1", "1" + "0" * 32, "1"]], ["integer-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": DP([], HAT, "hata", "birim", "firsat"), "expected": SONUC(HAT + CIK, [])},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DP([], ["hat", "hata", "birim"], "hata", "birim", "firsat")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DP([], HAT + ["dpo"], "hata", "birim", "firsat")},
    # uçlar
    GEC("half-up-tie", ["half-up-tie", "dpu-above-one"], "half-up-tie", YARI,
        [["0.0313", "0.00625000", "6250.00"], ["0.0020", "0.00195313", "1953.13"],
         ["2.2500", "0.37500000", "375000.00"], ["0.6000", "0.60000000", "600000.00"]], "edge"),
    GEC("direct-rounding", ["direct-rounding", "half-up-tie"], "direct-rounding", DOGRUDAN,
        [["0.0001", "0.00000001", "0.01"], SIFIR, ["0.0001", "0.00000001", "0.01"]], "edge"),
    GEC("dpu-above-one", ["dpu-above-one"], "dpu-above-one", [["29", "3", "17"], ["5", "1", "5"]],
        [["9.6667", "0.56862745", "568627.45"], ["5.0000"] + TAM], "edge"),
    GEC("exact-large", ["exact-large"], "exact-large",
        [["3000000000000000", "1", "8000000000000000"], ["8000000000000000", "3", "3000000000000000"]],
        [["3000000000000000.0000", "0.37500000", "375000.00"], ["2666666666666666.6667", "0.88888889", "888888.89"]],
        "edge"),
    GEC("equal-decimal-forms", ["equal-decimal-forms"], "equal-decimal-forms",
        [["12", "007", "0400"], ["000", "05", "1"], ["6.0", "10", "01"]],
        [["1.7143", "0.00428571", "4285.71"], SIFIR, ["0.6000", "0.60000000", "600000.00"]], "edge"),
    GEC("negative-zero", ["negative-zero"], "negative-zero", [["-0", "4", "2"]], [SIFIR], "edge"),
    {"id": "output-name-case", "case": "edge", "covers": ["output-name-case"], "oracle": "output-name-case",
     "input": DP([["x", "y", "z", "1", "7", "3"]], ["DPU", "Dpo", "DPMO", "d", "u", "o"], "d", "u", "o"),
     "expected": SONUC(["DPU", "Dpo", "DPMO", "d", "u", "o"] + CIK,
                       [["x", "y", "z", "1", "7", "3", "0.1429", "0.04761905", "47619.05"]])},
    {"id": "blank-name", "case": "edge", "covers": ["blank-name"], "oracle": "blank-name",
     "input": DP([["2", "3", "7"]], [" ", "U", "O"], " "),
     "expected": SONUC([" ", "U", "O"] + CIK, [["2", "3", "7", "0.6667", "0.09523810", "95238.10"]])},
    GEC("duplicate-rows", ["duplicate-rows"], "duplicate-rows", [["1", "6", "1"], ["1", "2", "3"], ["1", "6", "1"]],
        [["0.1667", "0.16666667", "166666.67"], ["0.5000", "0.16666667", "166666.67"],
         ["0.1667", "0.16666667", "166666.67"]], "edge"),
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": DP(NOT, ["k", "D", "U", "O", "not"]),
     "expected": SONUC(["k", "D", "U", "O", "not"] + CIK,
                       EK(NOT, [["0.3750", "0.37500000", "375000.00"], ["0.3125", "0.31250000", "312500.00"],
                                ["0.6875", "0.68750000", "687500.00"], SIFIR]))},
    # önkoşullar ve şema
    RED("output-name-exists", [["1", "2", "3", "x"]], sutunlar=DUO + ["dpmo"]),
    RED("input-column-named-dpu", [["1", "2", "3"]], sutunlar=["dpu", "U", "O"], d="dpu"),
    RED("same-column-names", [["1", "2", "3"]], u="O"),
    RED("cell-empty", [["", "2", "3"]]),
    RED("cell-plus-sign-later-row", [["1", "2", "3"], ["1", "+5", "3"]]),
    RED("cell-exponent", [["1", "2", "1e3"]]),
    RED("unknown-column", [["1", "2", "3"]], o="F"),
    RED("row-width", [["1", "2", "3"], ["1", "2"]]),
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(DUO, [["1", "2", "3"]]), "defects_column": "D", "units_column": "U"}},
    {"id": "extra-decimals", "case": "invalid", "oracle": "sozlesme", "input": {**DP([["1", "2", "3"]]), "decimals": 2}},
]
