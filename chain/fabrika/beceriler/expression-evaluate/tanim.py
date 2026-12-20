from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "expression-evaluate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Evaluate the arithmetic expression (+ - * / ^ and parentheses, school precedence) in a named column of "
            "the shared table with exact rational arithmetic, round it half-up or half-even, and append it as a new "
            "column.")
GOVDE = (
    "Her satırda `expression_column` hücresindeki aritmetik ifadeyi kesin rasyonel aritmetikle hesaplar, sonucu "
    "`decimals` basamağa yuvarlayıp `result_column` adıyla tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır "
    "sırası değişmez.\n\n"
    "Girdi: `table`, `expression_column`, `result_column`, `decimals` (JSON tam sayısı, 0–8), `rounding` "
    "(`half_up` ya da `half_even`); beşi de zorunlu, başka alan yok.\n\n"
    "Dilbilgisi (kapalı; başka karakter yok): sayı `[0-9]{1,32}(\\.[0-9]{1,8})?` (işaretsiz; `.5`, `1.`, `1e3`, "
    "`1,5` geçersiz); işleçler `+ - * / ^`, ayraçlar `( )`. Belirteçler arasında yalnız boşluk (U+0020) olabilir; "
    "sayının içinde boşluk olamaz (`1 2` geçersiz); sekme, satır sonu ve öteki boşluk türleri geçersiz.\n\n"
    "Öncelik, yüksekten düşüğe: ayraç; `^` sağdan birleşir (`2^3^2` = 512); tekli `-` ve `+` (`-2^2` = -4, "
    "`2^-1` = 0.5, `--3` = 3, `2*-3` = -6); `*` `/` soldan birleşir (`8/4/2` = 1); ikili `+` `-` soldan birleşir "
    "(`1-2-3` = -4).\n\n"
    "Üs: `^` işlecinin sağ işleneni hesaplandığında -64 ile 64 arasında (dahil) bir tam sayı olmalıdır (`2^0.5`, "
    "`2^65` geçersiz; `2^(4/2)` = 4). `0^0` = 1; `0` tabanı negatif üsle geçersizdir. Sıfıra bölme geçersizdir. "
    "Herhangi bir ara değerin sadeleşmiş kesrinin payı ya da paydası mutlak değerce 10^100'ü aşarsa girdi "
    "geçersizdir. İfade 1–256 karakterdir; ayraç iç içeliği en çok 32'dir. Boş ya da yalnız boşluktan oluşan "
    "ifade, eşleşmeyen ayraç, boş ayraç `()`, art arda ikili işleç (`1*/2`), sonda işleç geçersizdir.\n\n"
    "Yuvarlama: `half_up` tam yarıda sıfırdan uzağa, `half_even` tam yarıda son basamak çift. Sonuç tam `decimals` "
    "kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır. Yuvarlanmış "
    "sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.\n\n"
    "Satırsız tablo: parametreler ve adlar doğrulanır, yeni sütun adı eklenir. Sütun adları harf duyarlı, kırpmasız "
    "birebir karşılaştırılır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "expression_column", "result_column", "decimals", "rounding"],
    "description": "Tablo, ifade sütunu, yeni sütun adı, kesir basamağı (0–8) ve yuvarlama kuralı.",
    "properties": {
        "table": TABLO, "expression_column": SUTUN_ADI, "result_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "rounding": {"enum": ["half_up", "half_even"]},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["decimal-numbers", "division", "operator-precedence", "parentheses", "power"]
SINIRLAR = ["decimals-range", "division-by-zero", "exponent-range", "expression-length", "integer-digits-max",
            "magnitude-limit", "nesting-depth", "no-rows", "number-digits"]
UCLAR = ["exact-rational", "half-even-tie", "half-up-tie", "left-associative", "names-exact", "negative-zero",
         "power-right-associative", "unary-operators", "unused-columns-untouched", "whitespace", "zero-power"]
KAPSAM = {
    "decimal-numbers": "Ondalık sayılarla kesin hesap: `0.1+0.2` = 0.30, `007.50/2` = 3.75.",
    "division": "Bölme kesin kesirle yapılır, yalnız sonda yuvarlanır: `22/7` → 3.1429, `1/3` → 0.3333.",
    "operator-precedence": "Üs, tekli işaret, çarpma/bölme, toplama/çıkarma sırası (sözleşme örneği 1, "
                           "`-3^2*2` = -18, `3*-2^2` = -12).",
    "parentheses": "Ayraç önceliği değiştirir: `(2+3)*4` = 20, `(-2)^2` = 4, `-(3)` = -3.",
    "power": "Tam sayı üsler, negatif üs ve kesir taban: `(1/3)^-2` = 9, `(2/3)^3` → 0.30, `2^(4/2)` = 4.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"` INVALID_INPUT (satırsız tabloda da).",
    "division-by-zero": "Sıfıra bölme, doğrudan ya da hesaplanmış payda, bir çarpımın içinde de INVALID_INPUT; "
                        "hemen yanı 0.00000001 ile bölme geçerli.",
    "exponent-range": "Üs -64 ve 64 dahil geçerli, tam sayı değerli hesaplanmış üs (`2.0`, `130/2-1`) geçerli; "
                      "`2^65` ve tam sayı olmayan üs INVALID_INPUT.",
    "expression-length": "1 ve 256 karakterlik ifade geçerli; 257 karakter, boş ve yalnız boşluk INVALID_INPUT.",
    "integer-digits-max": "Tam kısmı 32 basamaklı sonuç geçerli; doğrudan ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "magnitude-limit": "Ara değerlerde 10^100 pay ya da payda geçerli; 10^101 pay ya da payda INVALID_INPUT.",
    "nesting-depth": "32 iç içe ayraç geçerli; 33 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; parametre ve ad kuralları yine denetlenir.",
    "number-digits": "32 tam ve 8 kesir basamaklı sayı geçerli; 33 tam basamak (öncü sıfırla da) ya da 9 kesir "
                     "basamağı INVALID_INPUT.",
    "exact-rational": "Kayan nokta hatası yok: `1/3*3` = 1.00, `0.1*3-0.3` = 0.00.",
    "half-up-tie": "`half_up` tam yarıda sıfırdan uzağa: `1/8` → 0.13, `-1/8` → -0.13, `-1/200` → -0.01.",
    "half-even-tie": "`half_even` tam yarıda çifte: sözleşme örneği 2 (`1/8` → 0.12, `3/8` → 0.38), `5/2` → 2, "
                     "`-1/2` → `0`.",
    "left-associative": "`*` `/` ve ikili `+` `-` soldan birleşir: `8/4/2` = 1, `100/10*10` = 100, `2-3+4` = 3.",
    "power-right-associative": "`^` sağdan birleşir: `2^2^3` = 256, `3^2^0` = 3, `(2^3)^2` = 64.",
    "unary-operators": "Tekli `-` ve `+` zincirleri ve ikili işleçten sonra tekli işaret: `--3`, `-+3`, `1--1`.",
    "negative-zero": "Sıfıra inen sonuç işaretsiz: `-0`, `0*-1`, `-1/1000` → `0.00`.",
    "whitespace": "Belirteçler arasındaki U+0020 boşluklar yok sayılır (`- 2 ^ 2` = -4); sekme ve sayı içi boşluk "
                  "INVALID_INPUT.",
    "zero-power": "`0^0` = 1, `0^64` = 0, `5^0` = 1; `0^-1` INVALID_INPUT.",
    "unused-columns-untouched": "Kullanılmayan sütunlardaki `1/0`, `abc`, boş hücreler denetlenmez, aynen kalır.",
    "names-exact": "Ad harf duyarlı ve kırpmasız: `X` ≠ `x`; tabloda olmayan `x ` yeni sütun adı olarak geçerli.",
}
ORNEK_GECERLI = "ornek-contract"
ORNEK_GECERSIZ = "division-by-zero"
OGRETI = ("İfade belirteçlere ayrılır ve öncelik sırasıyla değerlendirilir: ayraç, sağdan birleşen üs, tekli işaret, "
          "soldan birleşen çarpma/bölme, soldan birleşen toplama/çıkarma. Bütün ara değerler kesin kesirdir; sonuç "
          "yalnız sonda bir kez yuvarlanır. Sıfıra bölme, tam sayı olmayan ya da aralık dışı üs, 10^100'ü aşan ara "
          "değer ve dilbilgisi dışı tek bir karakter bütün girdiyi geçersiz kılar.")
KAYNAK = ("Okul aritmetiğinin işlem önceliği kuralları (üs, işaret, çarpma/bölme, toplama/çıkarma; üs sağdan "
          "birleşir). Yuvarlama: IEEE 754-2008 roundTiesToAway (`half_up`, sıfırdan uzağa) ve roundTiesToEven "
          "(`half_even`), ondalık basamağa uygulanmış. Beklenen değerler beceri koşusundan önce elle, ifadeler "
          "öncelik kurallarıyla adım adım kesir olarak çözülerek hesaplandı; yalnız aritmetik denetimi için ayrıca "
          "her ifade elle `fractions.Fraction` işlemlerine çevrilip `decimal` ile yuvarlandı (ayrıştırıcı ya da "
          "beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her ifade öncelik kurallarına göre adım adım kesin kesirle çözüldü (ayraç; `^` sağdan; tekli
işaret; `*` `/` soldan; `+` `-` soldan), sonra `decimals` basamağında atılan kısım yarıyla karşılaştırılarak
yuvarlandı (`half_up` tam yarıda sıfırdan uzağa, `half_even` son basamak çifte). Sıfıra inen sonuç işaretsiz.
N = 99999999999999999999999999999999 (32 dokuz).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- Üssün "hesaplandığında tam sayı" olması değere bakar: `2^2.0` = 4 ve `2^(130/2-1)` = 2^64 geçerli sayıldı.
- 10^100 sınırı "aşarsa" dendiği için 10^100'ün kendisi geçerli sayıldı (`10^50*10^50/(10^50*10^49)` = 10).
- Bitişik ayraç ya da sayı (`2(3)`) iki işlenen arasında işleç olmadığından geçersiz sayıldı (dilbilgisi
  kapalı; `1 2` örneğiyle aynı).
- Kullanılmayan sütunlar denetlenmez.
- Yazılmayan vektörler (sözleşme belirsiz): ifadenin başında ya da sonunda boşluk (`" 1+2 "`; "belirteçler
  arasında" yalnız iç boşluğu söylüyor), üste tekli işaretten sonra yeniden `^` (`2^-1^2`: 2^(-(1^2)) mi
  (2^-1)^2 mi). `decimals` için JSON `2.0` sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından
  `2.0`, `2` olur; vektörü yazılmadı.

## operator-precedence
Sözleşme örneği 1, `decimals` 2, `half_up`: `1 + 2*3` = 1 + 6 = 7 → 7.00; `(1+2)*3` = 9 → 9.00;
`2^3^2` = 2^9 = 512 → 512.00; `-2^2` = -(4) → -4.00; `7/3` = 2.333… → 2.33.
`decimals` 0: `2+3*4` = 14; `2*3+4` = 10; `10-4/2` = 10 − 2 = 8; `2*3^2` = 2·9 = 18; `1+2*3-4/2` = 1 + 6 − 2 = 5;
`-3^2*2` = (−9)·2 = -18; `3*-2^2` = 3·(−4) = -12.

## parentheses
`decimals` 0: `(2+3)*4` = 20; `2*(3+4)` = 14; `((1+2)*(3+4))` = 3·7 = 21; `(10-4)/2` = 3; `(-2)^2` = 4;
`-(3)` = -3; `2^(1+2)` = 8.

## decimal-numbers
`decimals` 2, `half_up`: `0.1+0.2` = 3/10 → 0.30; `1.5*4` = 6 → 6.00; `12.75-0.25` = 12.5 → 12.50;
`0.00000001*100000000` = 1 → 1.00; `007.50/2` = 3.75 → 3.75; `3.14159*2` = 6.28318 → 6.28.

## division
`decimals` 4, `half_up`: `22/7` = 3.142857… → 5. basamak 5 → 3.1429; `-7/2` = -3.5000; `1/3` = 0.3333;
`2/3` = 0.6666|6… → 0.6667; `100/8` = 12.5000; `1/7` = 0.1428|57… → 0.1429.

## power
`decimals` 2, `half_up`: `2^10` = 1024.00; `0.5^2` = 0.25; `(1/3)^-2` = 3² = 9.00; `(2/3)^3` = 8/27 = 0.2962… →
0.30; `10^-2` = 0.01; `2^(4/2)` = 2² = 4.00; `(-2)^3` = -8.00; `2^-1` = 0.50.

## decimals-range
`decimals` 8, `half_up`: `1/3` = 0.33333333|3… → 0.33333333; `2/3` = 0.66666666|6… → 0.66666667;
`1/7` = 0.14285714|28… → 0.14285714; `2^-10` = 1/1024 = 0.00097656|25 → 0.00097656.
`decimals` 0, `half_up`: `7/2` = 3.5 → 4; `-7/2` → -4; `10/3` = 3.33… → 3; `20/3` = 6.66… → 7.
`decimals` 9, -1, `"2"` → INVALID_INPUT.

## division-by-zero
`1/0`, `1/(2-2)`, `0*(1/0)` (ara değer sıfıra bölme) → INVALID_INPUT.
Hemen yanı, `decimals` 0: `1/0.00000001` = 100000000; `-0.5/0.00000001` = -50000000; `0/5` = 0.

## exponent-range
`decimals` 2, `half_up`: `2^64` = 18446744073709551616.00; `2^-64` = 1/2^64 ≈ 5.4·10^-20 → 0.00; `(-1)^64` = 1.00;
`1^-64` = 1.00; `0.5^-64` = 2^64 = 18446744073709551616.00; `(-1)^-63` = -1.00.
Tam sayı değerli üs: `2^2.0` = 4.00; `2^(130/2-1)` = 2^64 = 18446744073709551616.00; `4^(1/2*2)` = 4^1 = 4.00.
Hemen dışı: `2^65`, `2^0.5` (tam sayı değil) → INVALID_INPUT.

## expression-length
`decimals` 0: `1+` 127 kez ve `10` (256 karakter) = 127 + 10 = 137; `7` (1 karakter) = 7.
Hemen dışı: `1+` 128 kez ve `1` (257 karakter); boş ifade; yalnız boşluk `"   "` → INVALID_INPUT.

## nesting-depth
`decimals` 0: 32 `(`, `1`, 32 `)` (65 karakter) = 1; `((((2))))*3` = 6. 33 iç içe → INVALID_INPUT.

## number-digits
`decimals` 8, `half_up`: `0.12345678*1` (8 kesir basamaklı sayı) = 0.12345678;
`00000000000000000000000000000001.5` (32 tam basamak, öncü sıfırlı) = 1.50000000; N (32 basamaklı sayı) →
N.00000000.
Hemen dışı: 33 karakterlik `000000000000000000000000000000001` → INVALID_INPUT; `1.123456789` (9 kesir) →
INVALID_INPUT.

## integer-digits-max
`decimals` 0, `half_up`: `10^32-1` = N; `-(10^32-1)` = -N. `decimals` 1: `10^32-0.5` = N.5 → `N.5` (32 tam basamak).
Hemen dışı: `10^32`, `decimals` 0 → 33 basamak → INVALID_INPUT; `10^32-0.5`, `decimals` 0, `half_even` → N.5 tam
yarı, N tek → N + 1 = 10^32 → INVALID_INPUT.

## magnitude-limit
`decimals` 0: `10^50*10^50/(10^50*10^49)`: ara değer 10^100 (sınırda, aşmıyor), payda 10^99 → 10. (Düzeltme 1: ilk sürümde payda `10^99` yazılmıştı; üs 99, sözleşmenin -64..64 üs sınırını aştığı için vektör sözleşmeye aykırıydı.) `(10^50)^2/(10^50)^2` = 1.
`1/(10^50*10^50)*10^50*10^50`: ara değerler 10^100, 1/10^100 (payda sınırda), 1/10^50, 1 → 1.
Hemen dışı: `10^50*10^51/10^99` (ara pay 10^101, sonuç 100 olsa da) → INVALID_INPUT; `1/10^50/10^51` (ara payda
10^101) → INVALID_INPUT.

## no-rows
columns [x], rows [] → columns [x, r], rows []. Satırsızken `decimals` 9 ya da bilinmeyen `expression_column` →
INVALID_INPUT.

## exact-rational
`decimals` 2, `half_up`: `1/3*3` = 1 → 1.00; `1/3+1/3+1/3` = 1.00; `0.1*3-0.3` = 0 → 0.00; `2/3-1/3*2` = 0 → 0.00;
`1/7*7` = 1.00.

## half-up-tie
`decimals` 2, `half_up`: `1/8` = 0.125 → 0.13; `-1/8` → -0.13; `27/200` = 0.135 → 0.14; `-27/200` → -0.14;
`1/8+1` = 1.125 → 1.13; `-1/200` = -0.005 → -0.01.

## half-even-tie
Sözleşme örneği 2, `decimals` 2, `half_even`: `1/8` = 0.125 → 2 çift → 0.12; `3/8` = 0.375 → 8 çift → 0.38.
`decimals` 0, `half_even`: `5/2` = 2.5 → 2; `-5/2` → -2; `7/2` = 3.5 → 4; `1/2` → 0; `-1/2` → -0 → `0`;
`3/2` → 2.

## negative-zero
`decimals` 2, `half_up`: `-0` → 0.00; `0*-1` → 0.00; `-1/1000` = -0.001 → 0.00; `-0.005` → -0.01; `1-1` → 0.00;
`-(0)` → 0.00.

## left-associative
`decimals` 0: `8/4/2` = (8/4)/2 = 1; `1-2-3` = -4; `100/10*10` = 100; `2-3+4` = 3; `12/2/3` = 2.

## power-right-associative
`decimals` 0: `2^3^2` = 2^9 = 512; `(2^3)^2` = 64; `2^2^3` = 2^8 = 256; `3^2^0` = 3^(2^0) = 3^1 = 3
(soldan birleşseydi 1).

## unary-operators
`decimals` 1: `--3` = 3.0; `-+3` = -3.0; `+3` = 3.0; `2*-3` = -6.0; `1--1` = 1 − (−1) = 2.0; `2^-1` = 0.5;
`-2^2` = -4.0; `1-+1` = 0.0.

## whitespace
`decimals` 1: `1 + 2` = 3.0; `( 1 + 2 ) * 3` = 9.0; `- 2 ^ 2` = -4.0; `2 ^ - 1` = 0.5; `8 / 4 / 2` = 1.0.
`1 2`, sekmeli `1<TAB>+2` → INVALID_INPUT.

## zero-power
`decimals` 0: `0^0` = 1; `0^64` = 0; `0^(2-2)` = 0^0 = 1; `5^0` = 1; `0^1` = 0. `0^-1` → INVALID_INPUT.

## unused-columns-untouched
Tablo [ad, x, not]: ad (`abc`, boş), not (`1/0`, `2^0.5`) aynen. `decimals` 2: `2+3*4` = 14.00; `7/4` = 1.75.

## names-exact
Tablo [X, x]; `expression_column` `x`, `result_column` `x `. x = `1+1` → 2.00; X (`abc`) kullanılmadığı için
denetlenmez. `expression_column` `X` → hücre `abc` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
E = lambda tablo, ondalik=2, kural="half_up", ifade="x", sonuc="r": {  # noqa: E731
    "table": tablo, "expression_column": ifade, "result_column": sonuc, "decimals": ondalik, "rounding": kural}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
X = ["x"]
XR = ["x", "r"]
TEK = lambda degerler: [[d] for d in degerler]  # noqa: E731
EK = lambda degerler, sonuclar: [[d, s] for d, s in zip(degerler, sonuclar)]  # noqa: E731
TEKE = lambda degerler, ondalik=2, kural="half_up": E(T(X, TEK(degerler)), ondalik, kural)  # noqa: E731
BOZUK = lambda ifade: TEKE(["1+1", ifade])  # noqa: E731
N = "9" * 32
P64 = "18446744073709551616"
ORNEK = [["a", "1 + 2*3"], ["b", "(1+2)*3"], ["c", "2^3^2"], ["d", "-2^2"], ["e", "7/3"]]
ONCELIK = ["2+3*4", "2*3+4", "10-4/2", "2*3^2", "1+2*3-4/2", "-3^2*2", "3*-2^2"]
AYRAC = ["(2+3)*4", "2*(3+4)", "((1+2)*(3+4))", "(10-4)/2", "(-2)^2", "-(3)", "2^(1+2)"]
ONDALIKLI = ["0.1+0.2", "1.5*4", "12.75-0.25", "0.00000001*100000000", "007.50/2", "3.14159*2"]
BOLME = ["22/7", "-7/2", "1/3", "2/3", "100/8", "1/7"]
US = ["2^10", "0.5^2", "(1/3)^-2", "(2/3)^3", "10^-2", "2^(4/2)", "(-2)^3", "2^-1"]
SEKIZ = ["1/3", "2/3", "1/7", "2^-10"]
SIFIRD = ["7/2", "-7/2", "10/3", "20/3"]
US_SINIR = ["2^64", "2^-64", "(-1)^64", "1^-64", "0.5^-64", "(-1)^-63"]
US_TAM = ["2^2.0", "2^(130/2-1)", "4^(1/2*2)"]
UZUN = ["1+" * 127 + "10", "7"]
DERIN = ["(" * 32 + "1" + ")" * 32, "((((2))))*3"]
SAYI = ["0.12345678*1", "0" * 31 + "1.5", N]
TAM32 = ["10^32-1", "-(10^32-1)"]
BUYUK = ["10^50*10^50/(10^50*10^49)", "(10^50)^2/(10^50)^2", "1/(10^50*10^50)*10^50*10^50"]
YAN = ["1/0.00000001", "-0.5/0.00000001", "0/5"]
KESIN = ["1/3*3", "1/3+1/3+1/3", "0.1*3-0.3", "2/3-1/3*2", "1/7*7"]
YARIU = ["1/8", "-1/8", "27/200", "-27/200", "1/8+1", "-1/200"]
YARIE = ["5/2", "-5/2", "7/2", "1/2", "-1/2", "3/2"]
EKSISIFIR = ["-0", "0*-1", "-1/1000", "-0.005", "1-1", "-(0)"]
SOL = ["8/4/2", "1-2-3", "100/10*10", "2-3+4", "12/2/3"]
SAG = ["2^3^2", "(2^3)^2", "2^2^3", "3^2^0"]
TEKLI = ["--3", "-+3", "+3", "2*-3", "1--1", "2^-1", "-2^2", "1-+1"]
BOSLUK = ["1 + 2", "( 1 + 2 ) * 3", "- 2 ^ 2", "2 ^ - 1", "8 / 4 / 2"]
SIFIRUS = ["0^0", "0^64", "0^(2-2)", "5^0", "0^1"]
VEKTORLER = [
    {"id": "ornek-contract", "case": "typical",
     "covers": ["division", "operator-precedence", "parentheses", "power", "power-right-associative",
                "unary-operators"],
     "oracle": "operator-precedence", "input": E(T(["id", "ifade"], ORNEK), ifade="ifade", sonuc="sonuc"),
     "expected": SONUC(["id", "ifade", "sonuc"],
                       [s + [r] for s, r in zip(ORNEK, ["7.00", "9.00", "512.00", "-4.00", "2.33"])])},
    {"id": "operator-precedence", "case": "typical", "covers": ["operator-precedence", "unary-operators"],
     "oracle": "operator-precedence", "input": TEKE(ONCELIK, 0),
     "expected": SONUC(XR, EK(ONCELIK, ["14", "10", "8", "18", "5", "-18", "-12"]))},
    {"id": "parentheses", "case": "typical", "covers": ["parentheses"], "oracle": "parentheses",
     "input": TEKE(AYRAC, 0), "expected": SONUC(XR, EK(AYRAC, ["20", "14", "21", "3", "4", "-3", "8"]))},
    {"id": "decimal-numbers", "case": "typical", "covers": ["decimal-numbers", "exact-rational"],
     "oracle": "decimal-numbers", "input": TEKE(ONDALIKLI),
     "expected": SONUC(XR, EK(ONDALIKLI, ["0.30", "6.00", "12.50", "1.00", "3.75", "6.28"]))},
    {"id": "division", "case": "typical", "covers": ["division"], "oracle": "division", "input": TEKE(BOLME, 4),
     "expected": SONUC(XR, EK(BOLME, ["3.1429", "-3.5000", "0.3333", "0.6667", "12.5000", "0.1429"]))},
    {"id": "power", "case": "typical", "covers": ["power"], "oracle": "power", "input": TEKE(US),
     "expected": SONUC(XR, EK(US, ["1024.00", "0.25", "9.00", "0.30", "0.01", "4.00", "-8.00", "0.50"]))},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": TEKE(SEKIZ, 8), "expected": SONUC(XR, EK(SEKIZ, ["0.33333333", "0.66666667", "0.14285714",
                                                             "0.00097656"]))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": TEKE(SIFIRD, 0), "expected": SONUC(XR, EK(SIFIRD, ["4", "-4", "3", "7"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEKE(["1+1"], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEKE(["1+1"], -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEKE(["1+1"], "2")},
    {"id": "division-by-zero-neighbour", "case": "boundary", "covers": ["division-by-zero"],
     "oracle": "division-by-zero", "input": TEKE(YAN, 0),
     "expected": SONUC(XR, EK(YAN, ["100000000", "-50000000", "0"]))},
    {"id": "division-by-zero", "case": "invalid", "covers": ["division-by-zero"], "oracle": "sozlesme",
     "input": TEKE(["1/0"])},
    {"id": "division-by-computed-zero", "case": "invalid", "covers": ["division-by-zero"], "oracle": "sozlesme",
     "input": BOZUK("1/(2-2)")},
    {"id": "division-by-zero-inside-product", "case": "invalid", "covers": ["division-by-zero"],
     "oracle": "sozlesme", "input": BOZUK("0*(1/0)")},
    {"id": "exponent-range", "case": "boundary", "covers": ["exponent-range"], "oracle": "exponent-range",
     "input": TEKE(US_SINIR), "expected": SONUC(XR, EK(US_SINIR, [P64 + ".00", "0.00", "1.00", "1.00", P64 + ".00",
                                                                  "-1.00"]))},
    {"id": "exponent-integer-valued", "case": "boundary", "covers": ["exponent-range"], "oracle": "exponent-range",
     "input": TEKE(US_TAM), "expected": SONUC(XR, EK(US_TAM, ["4.00", P64 + ".00", "4.00"]))},
    {"id": "exponent-over", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": BOZUK("2^65")},
    {"id": "exponent-not-integer", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": BOZUK("2^0.5")},
    {"id": "expression-length", "case": "boundary", "covers": ["expression-length"], "oracle": "expression-length",
     "input": TEKE(UZUN, 0), "expected": SONUC(XR, EK(UZUN, ["137", "7"]))},
    {"id": "expression-too-long", "case": "invalid", "covers": ["expression-length"], "oracle": "sozlesme",
     "input": BOZUK("1+" * 128 + "1")},
    {"id": "expression-empty", "case": "invalid", "covers": ["expression-length"], "oracle": "sozlesme",
     "input": BOZUK("")},
    {"id": "expression-spaces-only", "case": "invalid", "covers": ["expression-length", "whitespace"],
     "oracle": "sozlesme", "input": BOZUK("   ")},
    {"id": "nesting-depth", "case": "boundary", "covers": ["nesting-depth"], "oracle": "nesting-depth",
     "input": TEKE(DERIN, 0), "expected": SONUC(XR, EK(DERIN, ["1", "6"]))},
    {"id": "nesting-too-deep", "case": "invalid", "covers": ["nesting-depth"], "oracle": "sozlesme",
     "input": BOZUK("(" * 33 + "1" + ")" * 33)},
    {"id": "number-digits", "case": "boundary", "covers": ["number-digits"], "oracle": "number-digits",
     "input": TEKE(SAYI, 8), "expected": SONUC(XR, EK(SAYI, ["0.12345678", "1.50000000", N + ".00000000"]))},
    {"id": "number-integer-digits-over", "case": "invalid", "covers": ["number-digits"], "oracle": "sozlesme",
     "input": BOZUK("0" * 32 + "1")},
    {"id": "number-fraction-digits-over", "case": "invalid", "covers": ["number-digits"], "oracle": "sozlesme",
     "input": BOZUK("1.123456789")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": TEKE(TAM32, 0), "expected": SONUC(XR, EK(TAM32, [N, "-" + N]))},
    {"id": "integer-digits-max-half", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": TEKE(["10^32-0.5"], 1),
     "expected": SONUC(XR, [["10^32-0.5", N + ".5"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEKE(["1+1", "10^32"], 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": TEKE(["10^32-0.5"], 0, "half_even")},
    {"id": "magnitude-limit", "case": "boundary", "covers": ["magnitude-limit"], "oracle": "magnitude-limit",
     "input": TEKE(BUYUK, 0), "expected": SONUC(XR, EK(BUYUK, ["10", "1", "1"]))},
    {"id": "magnitude-numerator-over", "case": "invalid", "covers": ["magnitude-limit"], "oracle": "sozlesme",
     "input": BOZUK("10^50*10^51/10^99")},
    {"id": "magnitude-denominator-over", "case": "invalid", "covers": ["magnitude-limit"], "oracle": "sozlesme",
     "input": BOZUK("1/10^50/10^51")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": E(T(X, [])),
     "expected": SONUC(XR, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": E(T(X, []), 9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": E(T(X, []), ifade="y")},
    # uçlar
    {"id": "exact-rational", "case": "edge", "covers": ["exact-rational"], "oracle": "exact-rational",
     "input": TEKE(KESIN), "expected": SONUC(XR, EK(KESIN, ["1.00", "1.00", "0.00", "0.00", "1.00"]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie", "input": TEKE(YARIU),
     "expected": SONUC(XR, EK(YARIU, ["0.13", "-0.13", "0.14", "-0.14", "1.13", "-0.01"]))},
    {"id": "ornek-half-even", "case": "edge", "covers": ["half-even-tie"], "oracle": "half-even-tie",
     "input": E(T(["ifade"], [["1/8"], ["3/8"]]), 2, "half_even", "ifade", "s"),
     "expected": SONUC(["ifade", "s"], [["1/8", "0.12"], ["3/8", "0.38"]])},
    {"id": "half-even-tie-integer", "case": "edge", "covers": ["half-even-tie", "negative-zero"],
     "oracle": "half-even-tie", "input": TEKE(YARIE, 0, "half_even"),
     "expected": SONUC(XR, EK(YARIE, ["2", "-2", "4", "0", "0", "2"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": TEKE(EKSISIFIR), "expected": SONUC(XR, EK(EKSISIFIR, ["0.00", "0.00", "0.00", "-0.01", "0.00", "0.00"]))},
    {"id": "left-associative", "case": "edge", "covers": ["left-associative"], "oracle": "left-associative",
     "input": TEKE(SOL, 0), "expected": SONUC(XR, EK(SOL, ["1", "-4", "100", "3", "2"]))},
    {"id": "power-right-associative", "case": "edge", "covers": ["power-right-associative"],
     "oracle": "power-right-associative", "input": TEKE(SAG, 0),
     "expected": SONUC(XR, EK(SAG, ["512", "64", "256", "3"]))},
    {"id": "unary-operators", "case": "edge", "covers": ["unary-operators"], "oracle": "unary-operators",
     "input": TEKE(TEKLI, 1),
     "expected": SONUC(XR, EK(TEKLI, ["3.0", "-3.0", "3.0", "-6.0", "2.0", "0.5", "-4.0", "0.0"]))},
    {"id": "whitespace", "case": "edge", "covers": ["whitespace"], "oracle": "whitespace", "input": TEKE(BOSLUK, 1),
     "expected": SONUC(XR, EK(BOSLUK, ["3.0", "9.0", "-4.0", "0.5", "1.0"]))},
    {"id": "juxtaposed-numbers", "case": "invalid", "covers": ["whitespace"], "oracle": "sozlesme",
     "input": BOZUK("1 2")},
    {"id": "tab-whitespace", "case": "invalid", "covers": ["whitespace"], "oracle": "sozlesme",
     "input": BOZUK("1\t+2")},
    {"id": "zero-power", "case": "edge", "covers": ["zero-power"], "oracle": "zero-power", "input": TEKE(SIFIRUS, 0),
     "expected": SONUC(XR, EK(SIFIRUS, ["1", "0", "1", "1", "0"]))},
    {"id": "zero-base-negative-exponent", "case": "invalid", "covers": ["zero-power"], "oracle": "sozlesme",
     "input": BOZUK("0^-1")},
    {"id": "unused-columns-untouched", "case": "edge", "covers": ["unused-columns-untouched"],
     "oracle": "unused-columns-untouched",
     "input": E(T(["ad", "x", "not"], [["abc", "2+3*4", "1/0"], ["", "7/4", "2^0.5"]])),
     "expected": SONUC(["ad", "x", "not", "r"], [["abc", "2+3*4", "1/0", "14.00"], ["", "7/4", "2^0.5", "1.75"]])},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": E(T(["X", "x"], [["abc", "1+1"]]), sonuc="x "),
     "expected": SONUC(["X", "x", "x "], [["abc", "1+1", "2.00"]])},
    {"id": "name-case-selects-other", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": E(T(["X", "x"], [["abc", "1+1"]]), ifade="X")},
    # dilbilgisi, önkoşullar ve şema
    {"id": "unmatched-open", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("(1+2")},
    {"id": "unmatched-close", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("1+2)")},
    {"id": "empty-parentheses", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("2*()")},
    {"id": "consecutive-binary", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("1*/2")},
    {"id": "trailing-operator", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("1+")},
    {"id": "implicit-multiplication", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("2(3)")},
    {"id": "exponent-notation", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("1e3")},
    {"id": "letters", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("abc")},
    {"id": "leading-dot", "case": "invalid", "oracle": "sozlesme", "input": BOZUK(".5+1")},
    {"id": "comma-decimal", "case": "invalid", "oracle": "sozlesme", "input": BOZUK("1,5")},
    {"id": "bad-rounding", "case": "invalid", "oracle": "sozlesme", "input": TEKE(["1+1"], 2, "half_down")},
    {"id": "result-exists", "case": "invalid", "oracle": "sozlesme", "input": E(T(X, [["1+1"]]), sonuc="x")},
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme", "input": E(T(X, [[5]]))},
    {"id": "missing-rounding", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(X, [["1+1"]]), "expression_column": "x", "result_column": "r", "decimals": 2}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**TEKE(["1+1"]), "variables": {}}},
]
