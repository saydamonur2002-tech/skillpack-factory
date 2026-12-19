from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "percent-change"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the exact percent change (new - old) / |old| x 100 between two decimal columns of the shared "
            "table, round it half-up or half-even, and append it as a new column; a zero old value gives an empty cell.")
GOVDE = (
    "Her satırda `old_column` ve `new_column` değerlerinden yüzde değişimi `(yeni − eski) / |eski| × 100` olarak "
    "kesin hesaplar, `decimals` basamağa yuvarlayıp `result_column` adıyla tablonun sonuna ekler. Diğer sütunlar, "
    "hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `old_column`, `new_column`, `result_column`, `decimals` (JSON tam sayısı, 0–8), `rounding` "
    "(`half_up` ya da `half_even`); altısı da zorunlu, başka alan yok. `old_column` ile `new_column` aynı ad olabilir "
    "(sonuç her satırda 0; eski sıfır olan satırda boş).\n\n"
    "İki sütunun her hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; "
    "`+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz). Paydada eski değerin mutlak değeri kullanılır "
    "(eski -50, yeni -25 → 50). Eski değer sıfırsa (`0`, `0.00`, `-0`) o satırın sonucu boş metin `\"\"` olur; bu "
    "geçerlidir.\n\n"
    "Yuvarlama: `half_up` tam yarıda sıfırdan uzağa (`0.125` → `0.13`, `-0.125` → `-0.13`), `half_even` tam yarıda "
    "son basamak çift (`0.125` → `0.12`, `0.135` → `0.14`). Sonuç tam `decimals` kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır. Yuvarlanmış sonucun tam kısmı 32 basamağı "
    "aşarsa bütün girdi geçersizdir.\n\n"
    "Satırsız tablo: parametreler ve adlar doğrulanır, yeni sütun adı eklenir. Sütun adları harf duyarlı, kırpmasız "
    "birebir karşılaştırılır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "old_column", "new_column", "result_column", "decimals", "rounding"],
    "description": "Tablo, eski ve yeni değer sütunları, yeni sütun adı, kesir basamağı (0–8) ve yuvarlama kuralı.",
    "properties": {
        "table": TABLO, "old_column": SUTUN_ADI, "new_column": SUTUN_ADI, "result_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "rounding": {"enum": ["half_up", "half_even"]},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["decrease", "increase", "negative-old", "same-column"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "zero-old"]
UCLAR = ["equal-decimal-forms", "half-even-tie", "half-up-tie", "names-exact", "negative-zero", "not-a-tie",
         "sign-crossing", "unused-columns-untouched"]
KAPSAM = {
    "increase": "Yeni değer eskiden büyük: pozitif yüzde (200 → 250 = 25).",
    "decrease": "Yeni değer eskiden küçük: negatif yüzde (80 → 60 = -25, 100 → 0 = -100).",
    "negative-old": "Eski değer negatif: payda |eski| (-50 → -25 = 50, -50 → -75 = -50).",
    "same-column": "`old_column` = `new_column`: her satırda 0, eski sıfırsa boş.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"`, `true` INVALID_INPUT (satırsız "
                      "tabloda da).",
    "fraction-digits-max": "8 kesir basamaklı hücre kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "Tam kısmı 32 basamaklı sonuç geçerli; doğrudan ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; parametre ve ad kuralları yine denetlenir.",
    "zero-old": "Eski `0`, `0.00`, `-0` → boş sonuç; yeni hücre yine ondalık olmalı. Hemen yanı ±0.00000001 eski "
                "değer sayısal sonuç verir.",
    "half-up-tie": "`half_up` tam yarıda sıfırdan uzağa: 0.125 → 0.13, -0.125 → -0.13, 12.5 → 13.",
    "half-even-tie": "`half_even` tam yarıda çifte: 0.125 → 0.12, 0.135 → 0.14, 12.5 → 12, -0.5 → `0`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan sonuçlar (0.125000125, 0.124999875, 2/3·100) en yakına.",
    "negative-zero": "Sıfıra yuvarlanan negatif sonuç ve değişmeyen değer `0.00` yazılır, `-0.00` değil.",
    "sign-crossing": "Eski ile yeni farklı işaretli (10 → -5 = -150, -10 → 5 = 150, -3 → 3 = 200).",
    "equal-decimal-forms": "`0100`, `125.0`, `00.50`, `-0002.50` gibi yazımlar sayısal değeriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
    "unused-columns-untouched": "Kullanılmayan sütunlardaki `abc`, boş hücreler denetlenmez, aynen kalır.",
    "names-exact": "Ad harf duyarlı ve kırpmasız: `E` ≠ `e`; tabloda olmayan `e ` yeni sütun adı olarak geçerli.",
}
ORNEK_GECERLI = "ornek-contract"
ORNEK_GECERSIZ = "cell-not-decimal"
OGRETI = ("Yüzde değişim kesin kesir olarak hesaplanır: fark eski değerin mutlak değerine bölünür, 100 ile çarpılır "
          "ve yalnız sonda bir kez yuvarlanır. Eski değer sıfırsa oran tanımsızdır ve hücre boş kalır; bu bir hata "
          "değildir. Negatif eski değerde payda mutlak değer olduğundan artış her zaman pozitif yüzde verir.")
KAYNAK = ("Yüzde değişim tanımı: (yeni − eski) / |eski| × 100 (negatif tabanlı karşılaştırmada mutlak değerli payda). "
          "Yuvarlama kuralları: IEEE 754-2008 roundTiesToAway (`half_up`, sıfırdan uzağa) ve roundTiesToEven "
          "(`half_even`), ondalık basamağa uygulanmış. Beklenen değerler beceri koşusundan önce elle kesir ve uzun "
          "bölmeyle hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ve `decimal` ile "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: x = (yeni − eski) / |eski| × 100 kesin kesir; sonra `decimals` basamağında kalan, atılan kısmın
yarıyla karşılaştırılmasıyla yuvarlanır (`half_up` tam yarıda sıfırdan uzağa, `half_even` son basamak çifte).
Sıfıra inen sonuç işaretsiz. Eski sıfırsa sonuç `""`. N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- Eski değer sıfır olan satırda da yeni hücre ondalık desene uymalıdır ("İki sütunun her hücresi ondalık metin
  olmalıdır"); eski `0`, yeni `abc` → INVALID_INPUT.
- Desen yalnız `old_column` ve `new_column` hücrelerine uygulanır; kullanılmayan sütunlar denetlenmez.
- `decimals` için JSON `2.0` sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `2.0`, `2` olur; bu
  yüzden vektörü yazılmadı.

## increase
Sözleşme örneği, `decimals` 2, `half_up`: 200 → 250: 50/200·100 = 25 → 25.00. 80 → 60: -20/80·100 = -25 → -25.00.
0 → 10: eski sıfır → "". -50 → -25: 25/50·100 = 50 → 50.00. 3 → 4: 100/3 = 33.333… → 33.33.
Ek, `decimals` 2: 50 → 65 = 30.00; 0.5 → 0.6: 0.1/0.5·100 = 20.00; 1000 → 1234.5: 234.5/1000·100 = 23.45.

## decrease
`decimals` 2, `half_up`: 250 → 200 = -20.00; 1.5 → 0.3: -1.2/1.5·100 = -80.00; 100 → 0 = -100.00.
`decimals` 1: 60 → 45 = -25.0.

## negative-old
`decimals` 2, `half_up`: -50 → -25 = 50.00; -50 → -75: -25/50·100 = -50.00; -4 → 2: 6/4·100 = 150.00;
-200 → 0: 200/200·100 = 100.00; -10 → -10 = 0.00; -0.5 → -0.25: 0.25/0.5·100 = 50.00.

## same-column
`old_column` = `new_column` = `v`, `decimals` 2: 5 → 0.00; -3 → 0.00; 1.5 → 0.00; 0 → ""; -0 → "".

## decimals-range
Sözleşme örneği 2, `decimals` 1, `half_even`: 40 → 40.1: 0.1/40·100 = 0.25 tam yarı → 1. basamak 2 çift → 0.2;
8 → 8.028: 0.028/8·100 = 0.35 → 3 tek → 0.4. Aynısı `half_up`: 0.3, 0.4.
`decimals` 8, `half_even`: 3 → 4 = 33.33333333|33… → 33.33333333; 7 → 8 = 100/7 = 14.28571428|5714… → 14.28571429;
3 → 2 = -33.33333333; 6 → 7 = 16.66666666|66… → 16.66666667; 1 → 2 = 100.00000000.
`decimals` 0, `half_up`: 3 → 4 = 33.33… → 33; 3 → 5 = 66.66… → 67; 8 → 9 = 12.5 → 13.
`decimals` 9, -1, `"2"`, `true` → INVALID_INPUT.

## fraction-digits-max
0.00000001 → 0.00000002, `decimals` 2: 0.00000001/0.00000001·100 = 100.00.
0.12345678 → 0.12345679, `decimals` 8, `half_up`: 10^-8/0.12345678·100 = 10^-6/0.12345678 = 0.0000081000007…
→ 0.00000810. 9 kesir basamaklı hücre (`1.123456789`) → INVALID_INPUT.

## integer-digits-max
`decimals` 0, `half_up`: eski 1, yeni 1000000000000000000000000000000.99 (1 ve 30 sıfır, .99): fark
999999999999999999999999999999.99, ·100 = N → N (32 basamak, geçerli). Eski 1, yeni
-999999999999999999999999999998.99: fark -999999999999999999999999999999.99, ·100 = -N → -N.
`decimals` 1: eski 1, yeni 1000000000000000000000000000000.995 → N.5 → `N.5` (tam kısım 32 basamak, geçerli).
Hemen dışı: aynı girdi `decimals` 0, `half_up` → N.5 → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.
Eski 0.00000001, yeni N → (N − 10^-8)·10^10 ≈ 10^42 → INVALID_INPUT.

## no-rows
columns [e, y], rows [] → columns [e, y, r], rows []. Satırsızken `decimals` 9, tabloda olan `result_column`,
bilinmeyen `old_column` → INVALID_INPUT.

## zero-old
`decimals` 2, `half_up`: eski 0 → yeni 10: ""; 0.00 → -5: ""; -0 → 0: ""; 0 → 0: "". Aynı tabloda 4 → 5 = 25.00.
Hemen yanı: 0.00000001 → 0.00000002 = 100.00; -0.00000001 → 0: 10^-8/10^-8·100 = 100.00; 0.00000001 → 0 = -100.00.
Eski 0, yeni `abc` → INVALID_INPUT.

## half-up-tie
`decimals` 2, `half_up`: 8 → 8.01: 0.01/8·100 = 0.125 → 0.13; 8 → 7.99 = -0.125 → -0.13; 200 → 200.27: 0.27/200·100
= 0.135 → 0.14; -8 → -7.99: 0.01/8·100 = 0.125 → 0.13; -8 → -8.01 = -0.125 → -0.13.
`decimals` 0, `half_up`: 8 → 9 = 12.5 → 13; 8 → 7 = -12.5 → -13; 4 → 4.1 = 2.5 → 3; 2 → 2.01 = 0.5 → 1.

## half-even-tie
`decimals` 2, `half_even`: 0.125 → 0.12; -0.125 → -0.12; 0.135 → 0.14; -8 → -8.01 = -0.125 → -0.12.
`decimals` 0, `half_even`: 12.5 → 12; -12.5 → -12; 2.5 → 2; 0.5 → 0; 2 → 2.03 = 1.5 → 2; 2 → 1.99 = -0.5 → -0 → `0`.

## not-a-tie
`decimals` 2, `half_even`: 3 → 5 = 66.666… → 66.67; 8 → 8.01000001: 0.01000001/8·100 = 0.125000125 → 0.13 (yarının
üstü); 8 → 8.00999999 = 0.124999875 → 0.12 (yarının altı); 3 → 2 = -33.333… → -33.33.

## negative-zero
`decimals` 2, `half_up`: 300 → 299.99 = -0.00333… → `0.00`; 5 → 5 = 0 → `0.00`; -5 → -5 → `0.00`;
1000 → 999.99995: -0.00005/1000·100 = -0.000005 → `0.00`; 200 → 199.99 = -0.005 tam yarı → `-0.01`.
`decimals` 2, `half_even`: 200 → 199.99 = -0.005 tam yarı → çift 0 → `0.00`.

## sign-crossing
`decimals` 2, `half_up`: 10 → -5 = -15/10·100 = -150.00; -10 → 5 = 15/10·100 = 150.00; 4 → 0 = -100.00;
-3 → 3 = 6/3·100 = 200.00.

## equal-decimal-forms
`decimals` 2, `half_up`: 0100 → 125.0 = 25.00; 00.50 → 0.75 = 50.00; 2.000 → 2 = 0.00; -0002.50 → -1.25:
1.25/2.5·100 = 50.00. Hücreler olduğu gibi kalır.

## unused-columns-untouched
Tablo [ad, e, y, not]: ad (`abc`, boş), not (`x`, `1e3`) aynen. `decimals` 3, `half_up`: 10 → 12.5 = 25.000;
1 → 2 = 100.000.

## names-exact
Tablo [E, e, y]; `old_column` `e`, `new_column` `y`, `result_column` `e `. e = 50, y = 65 → 30.00; E (`abc`)
kullanılmadığı için denetlenmez. `old_column` `E` (tabloda var) iken hücre `abc` → INVALID_INPUT; `new_column`
`y ` → tabloda yok → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
P = lambda tablo, ondalik=2, kural="half_up", eski="e", yeni="y", sonuc="r": {  # noqa: E731
    "table": tablo, "old_column": eski, "new_column": yeni, "result_column": sonuc,
    "decimals": ondalik, "rounding": kural}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EY = ["e", "y"]
EYR = ["e", "y", "r"]
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
UST = "1" + "0" * 30
GECERLI = T(EY, [["4", "5"]])
ORNEK = [["a", "200", "250"], ["b", "80", "60"], ["c", "0", "10"], ["d", "-50", "-25"], ["e", "3", "4"]]
ARTIS2 = [["50", "65"], ["0.5", "0.6"], ["1000", "1234.5"]]
AZALIS = [["250", "200"], ["1.5", "0.3"], ["100", "0"]]
EKSI_ESKI = [["-50", "-25"], ["-50", "-75"], ["-4", "2"], ["-200", "0"], ["-10", "-10"], ["-0.5", "-0.25"]]
ORNEK2 = [["40", "40.1"], ["8", "8.028"]]
SEKIZ = [["3", "4"], ["7", "8"], ["3", "2"], ["6", "7"], ["1", "2"]]
SIFIR_D = [["3", "4"], ["3", "5"], ["8", "9"]]
KESIR8 = [["0.00000001", "0.00000002"], ["0.12345678", "0.12345679"]]
TAM32 = [["1", UST + ".99"], ["1", "-" + "9" * 29 + "8.99"]]
SIFIR_ESKI = [["0", "10"], ["0.00", "-5"], ["-0", "0"], ["0", "0"], ["4", "5"]]
YAN = [["0.00000001", "0.00000002"], ["-0.00000001", "0"], ["0.00000001", "0"]]
YARI2 = [["8", "8.01"], ["8", "7.99"], ["200", "200.27"], ["-8", "-7.99"], ["-8", "-8.01"]]
YARI0U = [["8", "9"], ["8", "7"], ["4", "4.1"], ["2", "2.01"]]
YARI0E = [["8", "9"], ["8", "7"], ["4", "4.1"], ["2", "2.01"], ["2", "2.03"], ["2", "1.99"]]
YAKIN = [["3", "5"], ["8", "8.01000001"], ["8", "8.00999999"], ["3", "2"]]
EKSISIFIR = [["300", "299.99"], ["5", "5"], ["-5", "-5"], ["1000", "999.99995"], ["200", "199.99"]]
ISARET = [["10", "-5"], ["-10", "5"], ["4", "0"], ["-3", "3"]]
BICIM = [["0100", "125.0"], ["00.50", "0.75"], ["2.000", "2"], ["-0002.50", "-1.25"]]
VEKTORLER = [
    {"id": "ornek-contract", "case": "typical", "covers": ["decrease", "increase", "negative-old", "zero-old"],
     "oracle": "increase",
     "input": P(T(["urun", "eski", "yeni"], ORNEK), eski="eski", yeni="yeni", sonuc="degisim"),
     "expected": SONUC(["urun", "eski", "yeni", "degisim"], EK(ORNEK, ["25.00", "-25.00", "", "50.00", "33.33"]))},
    {"id": "increase", "case": "typical", "covers": ["increase"], "oracle": "increase", "input": P(T(EY, ARTIS2)),
     "expected": SONUC(EYR, EK(ARTIS2, ["30.00", "20.00", "23.45"]))},
    {"id": "decrease", "case": "typical", "covers": ["decrease"], "oracle": "decrease", "input": P(T(EY, AZALIS)),
     "expected": SONUC(EYR, EK(AZALIS, ["-20.00", "-80.00", "-100.00"]))},
    {"id": "negative-old", "case": "typical", "covers": ["negative-old", "negative-zero"], "oracle": "negative-old",
     "input": P(T(EY, EKSI_ESKI)),
     "expected": SONUC(EYR, EK(EKSI_ESKI, ["50.00", "-50.00", "150.00", "100.00", "0.00", "50.00"]))},
    {"id": "same-column", "case": "typical", "covers": ["same-column", "zero-old"], "oracle": "same-column",
     "input": P(T(["v"], [["5"], ["-3"], ["1.5"], ["0"], ["-0"]]), eski="v", yeni="v"),
     "expected": SONUC(["v", "r"], [["5", "0.00"], ["-3", "0.00"], ["1.5", "0.00"], ["0", ""], ["-0", ""]])},
    # sınırlar
    {"id": "ornek-half-even", "case": "boundary", "covers": ["decimals-range", "half-even-tie"],
     "oracle": "decimals-range", "input": P(T(EY, ORNEK2), 1, "half_even"),
     "expected": SONUC(EYR, EK(ORNEK2, ["0.2", "0.4"]))},
    {"id": "ornek-half-up", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": P(T(EY, ORNEK2), 1, "half_up"),
     "expected": SONUC(EYR, EK(ORNEK2, ["0.3", "0.4"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": P(T(EY, SEKIZ), 8, "half_even"),
     "expected": SONUC(EYR, EK(SEKIZ, ["33.33333333", "14.28571429", "-33.33333333", "16.66666667",
                                       "100.00000000"]))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": P(T(EY, SIFIR_D), 0), "expected": SONUC(EYR, EK(SIFIR_D, ["33", "67", "13"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(GECERLI, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(GECERLI, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(GECERLI, "2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(GECERLI, True)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "zero-old"],
     "oracle": "fraction-digits-max", "input": P(T(EY, KESIR8), 8),
     "expected": SONUC(EYR, EK(KESIR8, ["100.00000000", "0.00000810"]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": P(T(EY, [["4", "5"], ["1", "1.123456789"]]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": P(T(EY, TAM32), 0), "expected": SONUC(EYR, EK(TAM32, [N, "-" + N]))},
    {"id": "integer-digits-max-half", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": P(T(EY, [["1", UST + ".995"]]), 1),
     "expected": SONUC(EYR, [["1", UST + ".995", N + ".5"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": P(T(EY, [["1", UST + ".995"]]), 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": P(T(EY, [["4", "5"], ["0.00000001", N]]), 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": P(T(EY, [])),
     "expected": SONUC(EYR, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": P(T(EY, []), 9)},
    {"id": "no-rows-result-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": P(T(EY, []), sonuc="y")},
    {"id": "no-rows-unknown-old", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": P(T(EY, []), eski="x")},
    {"id": "zero-old", "case": "boundary", "covers": ["zero-old"], "oracle": "zero-old", "input": P(T(EY, SIFIR_ESKI)),
     "expected": SONUC(EYR, EK(SIFIR_ESKI, ["", "", "", "", "25.00"]))},
    {"id": "zero-old-neighbours", "case": "boundary", "covers": ["zero-old"], "oracle": "zero-old",
     "input": P(T(EY, YAN)), "expected": SONUC(EYR, EK(YAN, ["100.00", "100.00", "-100.00"]))},
    {"id": "zero-old-new-not-decimal", "case": "invalid", "covers": ["zero-old"], "oracle": "sozlesme",
     "input": P(T(EY, [["4", "5"], ["0", "abc"]]))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie", "input": P(T(EY, YARI2)),
     "expected": SONUC(EYR, EK(YARI2, ["0.13", "-0.13", "0.14", "0.13", "-0.13"]))},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": P(T(EY, YARI0U), 0), "expected": SONUC(EYR, EK(YARI0U, ["13", "-13", "3", "1"]))},
    {"id": "half-even-tie", "case": "edge", "covers": ["half-even-tie"], "oracle": "half-even-tie",
     "input": P(T(EY, YARI2), 2, "half_even"),
     "expected": SONUC(EYR, EK(YARI2, ["0.12", "-0.12", "0.14", "0.12", "-0.12"]))},
    {"id": "half-even-tie-integer", "case": "edge", "covers": ["half-even-tie", "negative-zero"],
     "oracle": "half-even-tie", "input": P(T(EY, YARI0E), 0, "half_even"),
     "expected": SONUC(EYR, EK(YARI0E, ["12", "-12", "2", "0", "2", "0"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": P(T(EY, YAKIN), 2, "half_even"), "expected": SONUC(EYR, EK(YAKIN, ["66.67", "0.13", "0.12", "-33.33"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": P(T(EY, EKSISIFIR)), "expected": SONUC(EYR, EK(EKSISIFIR, ["0.00", "0.00", "0.00", "0.00", "-0.01"]))},
    {"id": "negative-zero-half-even", "case": "edge", "covers": ["half-even-tie", "negative-zero"],
     "oracle": "negative-zero", "input": P(T(EY, [["200", "199.99"]]), 2, "half_even"),
     "expected": SONUC(EYR, [["200", "199.99", "0.00"]])},
    {"id": "sign-crossing", "case": "edge", "covers": ["decrease", "sign-crossing"], "oracle": "sign-crossing",
     "input": P(T(EY, ISARET)), "expected": SONUC(EYR, EK(ISARET, ["-150.00", "150.00", "-100.00", "200.00"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": P(T(EY, BICIM)), "expected": SONUC(EYR, EK(BICIM, ["25.00", "50.00", "0.00", "50.00"]))},
    {"id": "unused-columns-untouched", "case": "edge", "covers": ["unused-columns-untouched"],
     "oracle": "unused-columns-untouched", "input": P(T(["ad", "e", "y", "not"], [["abc", "10", "12.5", "x"],
                                                                                 ["", "1", "2", "1e3"]]), 3),
     "expected": SONUC(["ad", "e", "y", "not", "r"], [["abc", "10", "12.5", "x", "25.000"],
                                                      ["", "1", "2", "1e3", "100.000"]])},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": P(T(["E", "e", "y"], [["abc", "50", "65"]]), sonuc="e "),
     "expected": SONUC(["E", "e", "y", "e "], [["abc", "50", "65", "30.00"]])},
    {"id": "name-case-selects-other", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": P(T(["E", "e", "y"], [["abc", "50", "65"]]), eski="E")},
    {"id": "name-not-trimmed", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": P(T(EY, [["50", "65"]]), yeni="y ")},
    # önkoşullar ve şema
    {"id": "cell-not-decimal", "case": "invalid", "oracle": "sozlesme", "input": P(T(EY, [["4", "5"], ["abc", "1"]]))},
    {"id": "cell-empty-new", "case": "invalid", "oracle": "sozlesme", "input": P(T(EY, [["4", ""]]))},
    {"id": "cell-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": P(T(EY, [["+1", "2"]]))},
    {"id": "cell-trailing-dot", "case": "invalid", "oracle": "sozlesme", "input": P(T(EY, [["1.", "2"]]))},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": P(T(EY, [["1e3", "2"]]))},
    {"id": "cell-space", "case": "invalid", "oracle": "sozlesme", "input": P(T(EY, [["1", " 2"]]))},
    {"id": "result-exists", "case": "invalid", "oracle": "sozlesme", "input": P(GECERLI, sonuc="e")},
    {"id": "unknown-new", "case": "invalid", "oracle": "sozlesme", "input": P(GECERLI, yeni="z")},
    {"id": "bad-rounding", "case": "invalid", "oracle": "sozlesme", "input": P(GECERLI, 2, "half_down")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": P(T(EY, [["4", "5"], ["3"]]))},
    {"id": "missing-rounding", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in P(GECERLI).items() if k != "rounding"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**P(GECERLI), "on_zero": "skip"}},
]
