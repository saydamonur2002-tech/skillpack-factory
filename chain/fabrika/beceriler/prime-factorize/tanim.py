from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "prime-factorize"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Factor an integer from 2 to 1000000000 in a column of the shared table into primes and append the "
            "factorization as text, such as 2^3*3^2*5, in a new column.")
GOVDE = (
    "Her satırda `number_column` hücresindeki 2 ile 1000000000 (10^9, dahil) arasındaki tam sayıyı asal "
    "çarpanlarına ayırır ve çarpanlamayı `result_column` adıyla tablonun sonuna metin olarak ekler. Diğer "
    "sütunlar, hücreler ve satır sırası değişmez. Kaynak: aritmetiğin temel teoremi; deneme bölmesi.\n\n"
    "Girdi: `table`, `number_column` ve `result_column`; üçü de zorunlu, başka alan yok.\n\n"
    "- Hücre deseni `^[0-9]{1,10}$` (yalnız ASCII rakam, 1–10 karakter); değer 2 ≤ n ≤ 1000000000 olmalıdır. "
    "0, 1 ve 10^9'dan büyük değer geçersizdir. Öncü sıfır geçerlidir (`012` = 12); hücre olduğu gibi kalır. "
    "İşaret, nokta, boşluk, üs ve boş hücre geçersizdir.\n"
    "- Yazım: asallar küçükten büyüğe, aralarında `*`, boşluk yok; üs 1'den büyükse `asal^üs`, 1 ise yalnız asal. "
    "Örnek: 360 → `2^3*3^2*5`; 97 → `97`; 1000000000 → `2^9*5^9`.\n\n"
    "Önkoşullar: `number_column` tabloda vardır; `result_column` tabloda yoktur. Sütun adları harf duyarlı, "
    "kırpmasız birebir karşılaştırılır. Satırsız tablo: yalnız adlar doğrulanır, yeni sütun adı eklenir. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "number_column", "result_column"],
    "description": "Tablo, çarpanlarına ayrılacak sayı sütununun adı ve eklenecek sonuç sütununun adı.",
    "properties": {"table": TABLO, "number_column": SUTUN_ADI, "result_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["composite-mixed", "prime", "prime-power"]
SINIRLAR = ["cell-length-max", "no-rows", "value-max", "value-min"]
UCLAR = ["exponent-format", "large-prime-factor", "leading-zeros", "names-exact", "unselected-untouched"]
KAPSAM = {
    "composite-mixed": "Birden çok farklı asal çarpanlı bileşik sayılar (sözleşme örneği; 12, 30, 9699690, "
                       "123456789, 987654321, 720720).",
    "prime": "Asal sayılar kendileri yazılır (3'ten 998244353'e).",
    "prime-power": "Tek asalın kuvvetleri `p^k` yazılır (2^29, 3^18, 5^12, 7^10, 7919^2).",
    "cell-length-max": "10 karakterlik hücre (`0000000002`, `0999999937`) geçerli; 11 karakter, değer aralıkta "
                       "olsa bile, INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; bilinmeyen sayı sütunu ya da var olan sonuç adı "
               "yine INVALID_INPUT.",
    "value-max": "1000000000 → `2^9*5^9`, 999999999 ve 999999000 geçerli; 1000000001 ve 9999999999 INVALID_INPUT.",
    "value-min": "2 ve 3 geçerli; 1 ve 0 INVALID_INPUT.",
    "exponent-format": "Üs 1 ise yazılmaz, birden büyükse `^` ile; çok basamaklı üs (`2^10`).",
    "large-prime-factor": "√n'ye yakın ya da ondan büyük asal çarpan (999983, 1000003, 65537, 131071).",
    "leading-zeros": "Öncü sıfırlı hücre sayısal değeriyle ayrılır (`012` → `2^2*3`), hücre aynen kalır.",
    "names-exact": "Ad harf duyarlı: tablo [N] iken sonuç adı `n` geçerli; sayı sütunu `n` INVALID_INPUT.",
    "unselected-untouched": "Seçilmeyen sütunlardaki `abc`, boş, `1e3` gibi hücreler denetlenmez, aynen kalır.",
}
ORNEK_GECERLI = "ornek-contract"
ORNEK_GECERSIZ = "value-one"
OGRETI = ("Sayı asal çarpanlarına bir kez ayrılır ve kanonik biçimde yazılır: asallar küçükten büyüğe, `*` ile "
          "birleşir, üs yalnız 1'den büyükse `^` ile yazılır. Hücre 1–10 ASCII rakamdır ve değeri 2 ile 10^9 "
          "arasındadır; tek bir bozuk hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Aritmetiğin temel teoremi (her n ≥ 2 asal çarpanlara tek biçimde ayrılır). Beklenen çarpanlamalar "
          "beceri koşusundan önce elle hesaplandı: küçük sayılar bölmeyle, kuvvetler üs çarpımıyla (5^6 = 15625, "
          "15625^2 = 244140625), büyük asallar bilinen asal listelerinden (999999937 10^9 altındaki en büyük "
          "asal, 999983 10^6 altındaki en büyük asal, 1000003, 998244353 = 119·2^23 + 1, Mersenne 131071 ve "
          "524287, Fermat 65537) ve çarpımın geri hesabıyla. Yalnız aritmetik denetimi için ayrı bir karalama "
          "betiğinde bağımsız deneme bölmesiyle çarpım ve asallık karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her sayı küçük asallardan başlayarak bölündü, kalan bölüm asal olunca durdu; her çarpanlama
geri çarpılarak denetlendi. Yazım: asallar küçükten büyüğe, `*` ile; üs 1 ise yazılmaz.

Varsayımlar (sözleşmenin harfiyen okunuşu):
- Hücre deseni `^[0-9]{1,10}$` değerden önce uygulanır: 11 karakterlik `00000000002` değer olarak 2 olsa da
  geçersizdir.
- Desen yalnız ASCII rakamdır: Arap-Hint rakamları (`١٢`) geçersizdir.
- `result_column` tablodaki herhangi bir sütuna (`number_column` dahil) eşitse geçersizdir; karşılaştırma harf
  duyarlıdır.
- JSON metni olmayan hücre (sayı `6`) ortak tablo kuralına göre geçersizdir.

## composite-mixed
Sözleşme örneği: 360 = 8·45 = 2^3*3^2*5; 97 asal; 2; 1024 = 2^10; 999999937 asal; 1001 = 7·143 = 7*11*13.
Ek: 12 = 2^2*3; 30 = 2*3*5; 9699690 = 2·3·5·7·11·13·17·19 (210·11 = 2310, ·13 = 30030, ·17 = 510510,
·19 = 9699690); 123456789 = 9·13717421, 13717421 = 3607·3803 → 3^2*3607*3803; 987654321 = 9·109739369,
109739369 = 289·379721 → 3^2*17^2*379721 (2601·379721 = 987654321); 720720 = 16·9·5·7·11·13 →
2^4*3^2*5*7*11*13. `id` ve `not` sütunları aynen kalır.

## prime
3, 5, 7, 11, 101, 7919 (1000. asal), 65537 (Fermat F4), 131071 (2^17 − 1), 524287 (2^19 − 1), 998244353
(119·2^23 + 1) asaldır; çıktı sayının kendisidir.

## prime-power
4 = 2^2; 8 = 2^3; 729 = 3^6; 961 = 31^2; 536870912 = 2^29 (2^30 = 1073741824 sınırı aşar);
387420489 = 3^18 (3^9 = 19683, 19683^2); 244140625 = 5^12; 282475249 = 7^10 (7^5 = 16807, 16807^2);
62710561 = 7919^2 ((8000 − 81)^2 = 64000000 − 1296000 + 6561).

## value-min
2 → `2`; 3 → `3`. 1 ve 0 aralık dışı → INVALID_INPUT.

## value-max
1000000000 = 10^9 = 2^9*5^9. 999999999 = 81·12345679 = 3^4·37·333667 (2997·333667 = 999999999) →
3^4*37*333667. 999999000 = 999999·1000 = (3^3·7·11·13·37)·(2^3·5^3) → 2^3*3^3*5^3*7*11*13*37.
1000000001 ve 9999999999 aralık dışı → INVALID_INPUT.

## cell-length-max
`0000000002` (10 karakter) → 2; `0999999937` → 999999937; `1000000000` → 2^9*5^9. `00000000002`
(11 karakter) → INVALID_INPUT.

## no-rows
columns [n], rows [] → columns [n, carpanlar], rows []. Satırsızken bilinmeyen `m` ya da var olan `carpanlar`
→ INVALID_INPUT.

## exponent-format
6 = 2*3 (üs yok); 50 = 2*5^2; 45 = 3^2*5; 600 = 2^3*3*5^2; 1024 = 2^10 (iki basamaklı üs).

## large-prime-factor
999983000 = 999983·1000 → 2^3*5^3*999983; 518987503 = 7919·65537 (65537·8000 − 65537·81 = 524296000 −
5308497) → 7919*65537; 917497 = 7·131071 → 7*131071; 999002997 = 999·1000003 = 27·37·1000003 →
3^3*37*1000003; 1999966 = 2·999983 → 2*999983.

## leading-zeros
`012` → 12 = 2^2*3; `02` → 2; `0000000097` → 97; `007` → 7. Hücreler öncü sıfırlarıyla aynen kalır.

## names-exact
Tablo [N], `number_column` N, `result_column` n: 6 → 2*3, 35 → 5*7; çıkış [N, n]. Tablo [N] iken
`number_column` n → INVALID_INPUT.

## unselected-untouched
Tablo [a, n, b]: 15 → 3*5, 77 → 7*11; `a` (boş, -1.5) ve `b` (abc, 1e3) denetlenmez, aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
PF = lambda tablo, sayi="n", sonuc="carpanlar": {  # noqa: E731
    "table": tablo, "number_column": sayi, "result_column": sonuc}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
N = ["n"]
NC = ["n", "carpanlar"]
TEK = lambda degerler: [[d] for d in degerler]  # noqa: E731
CIFT = lambda degerler, sonuclar: [[d, s] for d, s in zip(degerler, sonuclar)]  # noqa: E731
GECERLI_TEK = T(N, [["12"]])
ORNEK = ["360", "97", "2", "1024", "999999937", "1001"]
KARISIK = [["a", "12", "x"], ["b", "30", ""], ["c", "9699690", "abc"], ["d", "123456789", "1.5"],
           ["e", "987654321", "-"], ["f", "720720", " "]]
ASAL = ["3", "5", "7", "11", "101", "7919", "65537", "131071", "524287", "998244353"]
KUVVET = ["4", "8", "729", "961", "536870912", "387420489", "244140625", "282475249", "62710561"]
UST = ["6", "50", "45", "600", "1024"]
BUYUK = ["999983000", "518987503", "917497", "999002997", "1999966"]
SIFIRLI = ["012", "02", "0000000097", "007"]
UZUN = ["0000000002", "0999999937", "1000000000"]
TAVAN = ["1000000000", "999999999", "999999000"]
VEKTORLER = [
    {"id": "ornek-contract", "case": "typical",
     "covers": ["composite-mixed", "exponent-format", "prime", "prime-power", "value-min"],
     "oracle": "composite-mixed",
     "input": PF(T(N, TEK(ORNEK))),
     "expected": SONUC(NC, CIFT(ORNEK, ["2^3*3^2*5", "97", "2", "2^10", "999999937", "7*11*13"]))},
    {"id": "composite-mixed", "case": "typical", "covers": ["composite-mixed", "unselected-untouched"],
     "oracle": "composite-mixed",
     "input": PF(T(["id", "n", "not"], KARISIK)),
     "expected": SONUC(["id", "n", "not", "carpanlar"],
                       [r + [s] for r, s in zip(KARISIK, ["2^2*3", "2*3*5", "2*3*5*7*11*13*17*19",
                                                          "3^2*3607*3803", "3^2*17^2*379721",
                                                          "2^4*3^2*5*7*11*13"])])},
    {"id": "primes", "case": "typical", "covers": ["large-prime-factor", "prime"], "oracle": "prime",
     "input": PF(T(N, TEK(ASAL))), "expected": SONUC(NC, CIFT(ASAL, ASAL))},
    {"id": "prime-powers", "case": "typical", "covers": ["exponent-format", "prime-power"], "oracle": "prime-power",
     "input": PF(T(N, TEK(KUVVET))),
     "expected": SONUC(NC, CIFT(KUVVET, ["2^2", "2^3", "3^6", "31^2", "2^29", "3^18", "5^12", "7^10", "7919^2"]))},
    # sınırlar
    {"id": "value-min", "case": "boundary", "covers": ["value-min"], "oracle": "value-min",
     "input": PF(T(N, TEK(["2", "3"]))), "expected": SONUC(NC, CIFT(["2", "3"], ["2", "3"]))},
    {"id": "value-one", "case": "invalid", "covers": ["value-min"], "oracle": "sozlesme",
     "input": PF(T(N, TEK(["1"])))},
    {"id": "value-zero", "case": "invalid", "covers": ["value-min"], "oracle": "sozlesme",
     "input": PF(T(N, TEK(["2", "0"])))},
    {"id": "value-max", "case": "boundary", "covers": ["value-max"], "oracle": "value-max",
     "input": PF(T(N, TEK(TAVAN))),
     "expected": SONUC(NC, CIFT(TAVAN, ["2^9*5^9", "3^4*37*333667", "2^3*3^3*5^3*7*11*13*37"]))},
    {"id": "value-over-max", "case": "invalid", "covers": ["value-max"], "oracle": "sozlesme",
     "input": PF(T(N, TEK(["1000000001"])))},
    {"id": "value-ten-digits-over", "case": "invalid", "covers": ["cell-length-max", "value-max"],
     "oracle": "sozlesme", "input": PF(T(N, TEK(["9999999999"])))},
    {"id": "cell-length-max", "case": "boundary", "covers": ["cell-length-max", "leading-zeros"],
     "oracle": "cell-length-max",
     "input": PF(T(N, TEK(UZUN))), "expected": SONUC(NC, CIFT(UZUN, ["2", "999999937", "2^9*5^9"]))},
    {"id": "cell-length-over", "case": "invalid", "covers": ["cell-length-max"], "oracle": "sozlesme",
     "input": PF(T(N, TEK(["00000000002"])))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PF(T(N, [])), "expected": SONUC(NC, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": PF(T(N, []), "m")},
    {"id": "no-rows-result-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": PF(T(NC, []))},
    # uçlar
    {"id": "exponent-format", "case": "edge", "covers": ["exponent-format"], "oracle": "exponent-format",
     "input": PF(T(N, TEK(UST))), "expected": SONUC(NC, CIFT(UST, ["2*3", "2*5^2", "3^2*5", "2^3*3*5^2", "2^10"]))},
    {"id": "large-prime-factor", "case": "edge", "covers": ["large-prime-factor"], "oracle": "large-prime-factor",
     "input": PF(T(N, TEK(BUYUK))),
     "expected": SONUC(NC, CIFT(BUYUK, ["2^3*5^3*999983", "7919*65537", "7*131071", "3^3*37*1000003",
                                        "2*999983"]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": PF(T(N, TEK(SIFIRLI))), "expected": SONUC(NC, CIFT(SIFIRLI, ["2^2*3", "2", "97", "7"]))},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": PF(T(["N"], TEK(["6", "35"])), "N", "n"),
     "expected": SONUC(["N", "n"], CIFT(["6", "35"], ["2*3", "5*7"]))},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": PF(T(["N"], TEK(["6"])), "n", "r")},
    {"id": "unselected-untouched", "case": "edge", "covers": ["unselected-untouched"],
     "oracle": "unselected-untouched",
     "input": PF(T(["a", "n", "b"], [["", "15", "abc"], ["-1.5", "77", "1e3"]])),
     "expected": SONUC(["a", "n", "b", "carpanlar"], [["", "15", "abc", "3*5"], ["-1.5", "77", "1e3", "7*11"]])},
    # önkoşullar ve şema
    {"id": "cell-negative", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, TEK(["-6"])))},
    {"id": "cell-decimal-point", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, TEK(["6.0"])))},
    {"id": "cell-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, TEK(["+6"])))},
    {"id": "cell-space", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, TEK([" 6"])))},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, TEK([""])))},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, TEK(["1e3"])))},
    {"id": "cell-arabic-indic-digits", "case": "invalid", "oracle": "sozlesme",
     "input": PF(T(N, TEK(["\u0661\u0662"])))},
    {"id": "cell-json-number", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, [[6]]))},
    {"id": "one-bad-cell", "case": "invalid", "oracle": "sozlesme", "input": PF(T(N, TEK(["360", "97", "abc"])))},
    {"id": "result-exists", "case": "invalid", "oracle": "sozlesme",
     "input": PF(T(["n", "r"], [["6", "x"]]), "n", "r")},
    {"id": "result-equals-number-column", "case": "invalid", "oracle": "sozlesme",
     "input": PF(GECERLI_TEK, "n", "n")},
    {"id": "result-column-empty-name", "case": "invalid", "oracle": "sozlesme", "input": PF(GECERLI_TEK, "n", "")},
    {"id": "duplicate-header", "case": "invalid", "oracle": "sozlesme", "input": PF(T(["n", "n"], [["6", "7"]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": PF(T(["n", "b"], [["6", "x"], ["7"]]))},
    {"id": "missing-result-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GECERLI_TEK, "number_column": "n"}},
    {"id": "number-column-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": PF(GECERLI_TEK, 0)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**PF(GECERLI_TEK), "separator": "*"}},
]
