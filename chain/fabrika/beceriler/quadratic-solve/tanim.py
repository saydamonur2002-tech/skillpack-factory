from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "quadratic-solve"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Solve ax^2 + bx + c = 0 for each row of the shared table and append the root kind and the rounded "
            "real and imaginary parts of both roots, real or complex, as five new columns.")
GOVDE = (
    "Her satırda ax² + bx + c = 0 denkleminin köklerini (gerçek ya da karmaşık) hesaplar ve kök türünü ile iki "
    "kökün gerçel ve sanal kısımlarını tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez. "
    "Kaynak: ikinci derece denklem formülü x = (−b ± √Δ) / 2a, Δ = b² − 4ac.\n\n"
    "Girdi: `table`, `a_column`, `b_column`, `c_column`, `decimals` (JSON tam sayısı, 0–8; `2.0`, `\"2\"`, `true` geçersiz) ve `rounding` "
    "(`half_up` ya da `half_even`); altısı da zorunlu, başka alan yok.\n\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır); a sıfırsa "
    "(`0`, `0.0`, `-0`) bütün girdi geçersizdir.\n"
    "- Eklenen sütunlar, bu sırayla: `kind`, `root1_re`, `root1_im`, `root2_re`, `root2_im`. Bu adlardan biri "
    "tabloda varsa girdi geçersizdir.\n"
    "- `kind`: Δ > 0 → `two_real` (`root1_re` < `root2_re`, kesin değerlerin sırası; sanal kısımlar yuvarlanmış "
    "sıfır); Δ = 0 → `double` (iki kök `-b/2a`); Δ < 0 → `complex` (gerçel kısımlar `-b/2a`, `root1_im` = "
    "−√(−Δ)/(2|a|), `root2_im` = +√(−Δ)/(2|a|)).\n"
    "- Hesap: Δ kesin hesaplanır. √|Δ| kesin bir ondalıksa kökler kesin hesaplanır; değilse √|Δ| 100 anlamlı "
    "basamakla (tam yarıda çift) hesaplanır ve kökler bu değerden 100 anlamlı basamakla bulunur; sonra her değer "
    "`decimals` basamağa `rounding` kuralıyla yuvarlanır.\n"
    "- Yuvarlama: `half_up` tam yarıda sıfırdan uzağa, `half_even` tam yarıda son basamak çift. Sonuç tam "
    "`decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır. "
    "Yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.\n\n"
    "Önkoşullar: adı geçen sütunlar tabloda vardır; sütun adları harf duyarlı, kırpmasız karşılaştırılır. "
    "Satırsız tablo: yalnız parametreler ve adlar doğrulanır, beş sütun adı eklenir. Kurala uymayan tek bir hücre "
    "ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "a_column", "b_column", "c_column", "decimals", "rounding"],
    "description": "Tablo, a, b ve c katsayı sütunlarının adları, kesir basamağı (0–8) ve yuvarlama kuralı.",
    "properties": {
        "table": TABLO, "a_column": SUTUN_ADI, "b_column": SUTUN_ADI, "c_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "rounding": {"enum": ["half_up", "half_even"]},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["complex-irrational", "complex-rational", "double", "two-real-irrational", "two-real-rational"]
SINIRLAR = ["a-nonzero", "decimals-range", "discriminant-zero", "integer-digits-max", "no-rows"]
UCLAR = ["column-names-taken", "decimal-forms", "half-even-tie", "half-up-tie", "irrational-not-a-tie",
         "negative-a-order", "negative-zero", "unselected-untouched"]
KAPSAM = {
    "complex-irrational": "Δ < 0 ve √(−Δ) irrasyonel: x² + x + 1, x² + 2, 2x² + x + 1.",
    "complex-rational": "Δ < 0 ve √(−Δ) kesin ondalık: x² + 4, x² + 2x + 5, 4x² + 4x + 5 (sözleşme örneği).",
    "double": "Δ = 0: (x + 1)², (2x − 1)², x², (3x + 1)², (x − 0.1)².",
    "two-real-irrational": "Δ > 0 ve √Δ irrasyonel: x² − 2 (sözleşme), x² − x − 1, x² − 2x − 1, 3x² + x − 1.",
    "two-real-rational": "Δ > 0 ve √Δ kesin ondalık: x² − 3x + 2 (sözleşme), x² − 5x + 6, 6x² − 5x + 1.",
    "a-nonzero": "a = 0.00000001 ve −0.00000001 geçerli; `0`, `0.0`, `-0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9 ve `\"2\"` INVALID_INPUT.",
    "discriminant-zero": "Δ = 0 `double`; hemen yanında Δ = +0.00000004 `two_real`, Δ = −0.00000004 `complex`.",
    "integer-digits-max": "32 tam basamaklı kök geçerli; bölmeyle ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız beş sütun adı eklenir; adı alınmış sütun yine INVALID_INPUT.",
    "column-names-taken": "`kind` ya da `root2_im` tabloda varsa INVALID_INPUT; `Kind`, `root1_RE` farklı addır.",
    "decimal-forms": "`01.0`, `-03`, `002`, `-0`, `-4.00`, `2.50` sayısal değerleriyle okunur.",
    "half-even-tie": "`half_even` tam yarıda çifte: 0.125 → `0.12`, 0.375 → `0.38`, 0.135 → `0.14`, 0.5 → `0`.",
    "half-up-tie": "`half_up` tam yarıda sıfırdan uzağa: 0.125 → `0.13`, −0.375 → `-0.38`, 0.135 → `0.14`.",
    "irrational-not-a-tie": "Tam yarıya 4·10⁻⁸ yakın irrasyonel kökler (√0.01562501, √0.01562499) en yakına.",
    "negative-a-order": "a < 0 iken `root1_re` < `root2_re` ve sanal kısım 2|a| ile: −x² + 4, −2x² + 2x + 4.",
    "negative-zero": "Sıfıra yuvarlanan negatif kök ve −0/(−2) gibi sıfır `0.000` yazılır, `-0.000` değil.",
    "unselected-untouched": "Seçilmeyen sütunlardaki `abc` ve boş hücreler denetlenmez; sütun sırası korunur.",
}
ORNEK_GECERLI = "ornek-contract"
ORNEK_GECERSIZ = "a-zero"
OGRETI = ("Önce Δ = b² − 4ac kesin hesaplanır ve işaretiyle kök türü belirlenir. Kökler kesin, karekök "
          "irrasyonelse 100 anlamlı basamakla hesaplanır ve yalnız sonda bir kez `decimals` basamağına "
          "yuvarlanır. Gerçek kökler kesin değere göre küçükten büyüğe, karmaşık kökler önce negatif sanal "
          "kısımla yazılır; a < 0 sıralamayı ve sanal kısmın işaretini değiştirmez.")
KAYNAK = ("İkinci derece denklem formülü x = (−b ± √Δ)/(2a). Beklenen değerler beceri koşusundan önce elle "
          "hesaplandı: rasyonel kökler çarpanlara ayırma ve formülle, irrasyonel kökler bilinen karekök "
          "açılımlarından (√2 = 1.41421356237309504880…, √3 = 1.73205080756887729352…, √5 = "
          "2.23606797749978969640…, √7 = 2.64575131106459059050…, √13 = 3.60555127546398929311…). Yalnız "
          "aritmetik denetimi için ayrı bir karalama betiğinde `fractions.Fraction` ile Δ ve rasyonel kökler, "
          "`decimal` ile 100 ve 300 anlamlı basamaklı karekök karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: Δ = b² − 4ac kesin kesirle; √|Δ| kesin ondalıksa kökler (−b ± √Δ)/2a kesin, değilse bilinen
karekök açılımından. Her değer kesilen kısmın yarıyla karşılaştırılarak yuvarlandı. İrrasyonel köklerde kesme
noktasından sonraki basamaklar yarıdan en az 10⁻⁸ uzaktadır (aşağıda gösterildi); 100 basamaklı ara hesap
sonucu değiştirmez.

Varsayımlar (sözleşme açıkça söylemiyor):
- `two_real` iki kökü yuvarlamadan sonra eşit görünse de (`0`, `0`) tür `two_real` kalır.
- `a_column`, `b_column`, `c_column` aynı sütunu gösterirse ne olacağı yazılı değil; bu durum sınanmadı.
- `2.0` gibi tam değerli kayan sayı `decimals` olarak JCS (RFC 8785) yazımında `2` olduğundan vektör olarak
  konmadı.

## two-real-rational
Sözleşme örneği (`decimals` 3, half_up): x² − 3x + 2 → (x − 1)(x − 2) → 1.000, 2.000.
`decimals` 4, half_up: x² − 5x + 6 = (x − 2)(x − 3) → 2.0000, 3.0000; 2x² − 3x + 1: Δ = 1, (3 ± 1)/4 → 0.5000,
1.0000; x² + x − 6: Δ = 25, (−1 ± 5)/2 → −3.0000, 2.0000; 6x² − 5x + 1: Δ = 1, (5 ± 1)/12 → 1/3 = 0.3333|33…
→ 0.3333, 1/2 → 0.5000. Sanal kısımlar 0.0000.

## two-real-irrational
Sözleşme: x² − 2 → ±√2 → `decimals` 3 → −1.414|21…, 1.414.
`decimals` 8, half_even:
- x² − x − 1: Δ = 5; (1 − √5)/2 = −0.61803398|874989… → −0.61803399; (1 + √5)/2 = 1.61803398|874989… →
  1.61803399.
- x² − 2: ±1.41421356|237309… → −1.41421356, 1.41421356.
- x² − 2x − 1: Δ = 8, 1 ± √2 → −0.41421356|237309… → −0.41421356; 2.41421356|237309… → 2.41421356.
- 3x² + x − 1: Δ = 13; (−1 − √13)/6 = −4.60555127546398929…/6 = −0.76759187|924399… → −0.76759188;
  (−1 + √13)/6 = 2.60555127546398929…/6 = 0.43425854|591066… → 0.43425855.

## complex-rational
Sözleşme: x² + 1 → 0 ∓ 1i; 2x² − 4x + 10: Δ = −64, gerçel 4/4 = 1, sanal 8/4 = 2.
`decimals` 2, half_up: x² + 4: Δ = −16 → 0.00, ∓2.00; x² + 2x + 5: Δ = −16 → −1.00, ∓2.00; 4x² + 4x + 5:
Δ = 16 − 80 = −64 → gerçel −4/8 = −0.50, sanal 8/8 = ∓1.00; x² − x + 0.5: Δ = −1 → 0.50, ∓0.50.

## complex-irrational
`decimals` 6, half_even:
- x² + x + 1: Δ = −3; gerçel −0.5 → −0.500000; sanal √3/2 = 0.866025|403784… → ∓0.866025.
- x² + 2: Δ = −8; gerçel 0 → 0.000000; sanal √8/2 = √2 = 1.414213|562373… → ∓1.414214.
- 2x² + x + 1: Δ = −7; gerçel −1/4 → −0.250000; sanal √7/4 = 0.661437|827766… → ∓0.661438.

## double
Sözleşme: x² + 2x + 1 → −1.000. `decimals` 2, half_up: (x + 1)² → −1.00; 4x² − 4x + 1 = (2x − 1)² → 0.50;
x² → −0/2 = 0 → 0.00; 9x² + 6x + 1 = (3x + 1)² → −6/18 = −1/3 → −0.33; x² − 0.2x + 0.01 = (x − 0.1)² →
0.10. Sanal kısımlar 0.00.

## a-nonzero
`decimals` 2, half_up: 0.00000001x² − 0.00000001 = 0: Δ = 4·10⁻¹⁶, √Δ = 2·10⁻⁸ → ±2·10⁻⁸ / 2·10⁻⁸ = ±1 →
−1.00, 1.00. −0.00000001x² + 0.00000001: aynı kökler −1.00, 1.00. 0.00000001x² + 0.00000001: Δ = −4·10⁻¹⁶ →
gerçel 0.00, sanal ∓1.00. a = `0`, `0.0`, `-0` → INVALID_INPUT (geçerli satırlardan sonra gelse de).

## discriminant-zero
`decimals` 4, half_up: x² + 2x + 1: Δ = 0 → `double` −1.0000. x² + 2x + 0.99999999: Δ = 4 − 3.99999996 =
0.00000004, √Δ = 0.0002 → (−2 ∓ 0.0002)/2 → −1.0001, −0.9999. x² + 2x + 1.00000001: Δ = −0.00000004 →
gerçel −1.0000, sanal ∓0.0002/2 = ∓0.0001.

## decimals-range
`decimals` 0, half_even: x² − 3x + 2 → 1, 2; 4x² − 4x + 1 → 0.5 → 0 (çift); x² − 0.25 → ±0.5 → −0 → `0`
ve 0 → `0`. `decimals` 8: two-real-irrational. `decimals` 9 ve `"2"` → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). `decimals` 0, half_up: x² − Nx: Δ = N², √Δ = N → (N ∓ N)/2 →
0, N. x² + Nx → −N, 0. 0.1x² − Nx → kök 10N (33 basamak) → INVALID_INPUT. x² − N.5x → kök N.5 → half_up →
10^32 (33 basamak) → INVALID_INPUT.

## no-rows
columns [a, b, c], rows [] → columns [a, b, c, kind, root1_re, root1_im, root2_re, root2_im], rows [].
Satırsızken `root1_re` adlı sütun → INVALID_INPUT.

## column-names-taken
Tablo [a, b, c, Kind, root1_RE]: adlar harf duyarlı, çakışma yok; x² − 3x + 2 → `decimals` 0 → 1, 2; Kind ve
root1_RE aynen. `kind` ya da `root2_im` tabloda → INVALID_INPUT.

## decimal-forms
`decimals` 1, half_up: `01.0`, `-03`, `002` → x² − 3x + 2 → 1.0, 2.0; `1`, `-0`, `-4.00` → x² − 4 → −2.0, 2.0;
`2.50`, `0`, `-10` → 2.5x² = 10 → x² = 4 → −2.0, 2.0.

## half-up-tie
`decimals` 2, half_up: x² − 0.5x + 0.046875: Δ = 0.25 − 0.1875 = 0.0625, √Δ = 0.25 → (0.5 ∓ 0.25)/2 = 0.125,
0.375 → 0.13, 0.38. x² − 0.25x + 0.15625: Δ = 0.0625 − 0.625 = −0.5625, √ = 0.75 → gerçel 0.125 → 0.13, sanal
∓0.375 → −0.38, 0.38. x² − 0.27x + 0.018225 = (x − 0.135)²: Δ = 0.0729 − 0.0729 = 0 → 0.135 → 0.14.

## half-even-tie
Aynı satırlar, half_even: 0.125 → 0.12; 0.375 → 0.38 (7 tek → 8); gerçel 0.125 → 0.12; sanal ∓0.375 → −0.38,
0.38; 0.135 → 0.14 (3 tek → 4). `decimals` 0: decimals-range satırları (0.5 → 0, −0.5 → 0).

## irrational-not-a-tie
`decimals` 2, half_even. 1562501 tam kare değil (1250² = 1562500, 1251² = 1565001), 1562499 de değil.
x² − 0.01562501: ±√0.01562501 = ±0.125·√1.00000064 = ±0.12500003|99999… → yarının üstünde → −0.13, 0.13
(tam yarı 0.125 olsaydı 0.12 olurdu). x² − 0.01562499: ±0.12499995|99999… → yarının altında → −0.12, 0.12.
x² + 0.01562501: gerçel 0.00, sanal ∓0.12500003|99999… → −0.13, 0.13.

## negative-a-order
`decimals` 3, half_up: −x² + 4: kökler ∓2 → root1_re −2.000, root2_re 2.000 (sözleşme notu). −2x² + 2x + 4:
Δ = 4 + 32 = 36 → (−2 ± 6)/(−4) → 2, −1 → sıralı −1.000, 2.000. −x² + 2x − 5: Δ = −16; gerçel −2/(−2) = 1.000,
sanal 4/(2·|−1|) = ∓2.000. −x² + 2: ±√2 → −1.414, 1.414.

## negative-zero
`decimals` 3, half_up: x² + 0.0002x + 1: Δ = 0.00000004 − 4 < 0; gerçel −0.0001 → `0.000`; sanal
√3.99999996/2 = 0.99999999|4999… → ∓1.000. x² − 0.9996x − 0.0004: Δ = 0.99920016 + 0.0016 = 1.00080016,
√ = 1.0004 → (0.9996 ∓ 1.0004)/2 → −0.0004 → `0.000`, 1.000. −x²: Δ = 0, −0/(−2) = 0 → `double` `0.000`.

## unselected-untouched
Tablo [id, c, x, a, b], `decimals` 0, half_up: a 1, b −3, c 2 → 1, 2; a 1, b 0, c 1 → `complex` 0, ∓1. `id`
(r1, boş) ve `x` (abc, boş) aynen; beş sütun en sona.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
Q = lambda tablo, ondalik, kural, a="a", b="b", c="c": {  # noqa: E731
    "table": tablo, "a_column": a, "b_column": b, "c_column": c, "decimals": ondalik, "rounding": kural}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
ABC = ["a", "b", "c"]
YENI = ["kind", "root1_re", "root1_im", "root2_re", "root2_im"]
ABCY = ABC + YENI
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
GERCEK = lambda k1, k2, sifir: ["two_real", k1, sifir, k2, sifir]  # noqa: E731
CIFT = lambda k, sifir: ["double", k, sifir, k, sifir]  # noqa: E731
KARMA = lambda re, im: ["complex", re, "-" + im, re, im]  # noqa: E731
N = "9" * 32
Z2, Z3, Z4, Z6, Z8 = "0.00", "0.000", "0.0000", "0.000000", "0.00000000"
GECERLI = T(ABC, [["1", "-3", "2"]])
ORNEK = [["1", "-3", "2"], ["1", "2", "1"], ["1", "0", "1"], ["1", "0", "-2"], ["2", "-4", "10"]]
RASYONEL = [["1", "-5", "6"], ["2", "-3", "1"], ["1", "1", "-6"], ["6", "-5", "1"]]
IRRASYONEL = [["1", "-1", "-1"], ["1", "0", "-2"], ["1", "-2", "-1"], ["3", "1", "-1"]]
KARMASIK = [["1", "0", "4"], ["1", "2", "5"], ["4", "4", "5"], ["1", "-1", "0.5"]]
KARMASIK_IRR = [["1", "1", "1"], ["1", "0", "2"], ["2", "1", "1"]]
CIFTKOK = [["1", "2", "1"], ["4", "-4", "1"], ["1", "0", "0"], ["9", "6", "1"], ["1", "-0.2", "0.01"]]
KUCUK_A = [["0.00000001", "0", "-0.00000001"], ["-0.00000001", "0", "0.00000001"], ["0.00000001", "0", "0.00000001"]]
DELTA = [["1", "2", "1"], ["1", "2", "0.99999999"], ["1", "2", "1.00000001"]]
SIFIR_ONDALIK = [["1", "-3", "2"], ["4", "-4", "1"], ["1", "0", "-0.25"]]
BUYUK = [["1", "-" + N, "0"], ["1", N, "0"]]
YARI = [["1", "-0.5", "0.046875"], ["1", "-0.25", "0.15625"], ["1", "-0.27", "0.018225"]]
YAKIN = [["1", "0", "-0.01562501"], ["1", "0", "-0.01562499"], ["1", "0", "0.01562501"]]
EKSI_A = [["-1", "0", "4"], ["-2", "2", "4"], ["-1", "2", "-5"], ["-1", "0", "2"]]
EKSI_SIFIR = [["1", "0.0002", "1"], ["1", "-0.9996", "-0.0004"], ["-1", "0", "0"]]
BICIM = [["01.0", "-03", "002"], ["1", "-0", "-4.00"], ["2.50", "0", "-10"]]
VEKTORLER = [
    {"id": "ornek-contract", "case": "typical",
     "covers": ["complex-rational", "double", "two-real-irrational", "two-real-rational"],
     "oracle": "two-real-rational",
     "input": Q(T(ABC, ORNEK), 3, "half_up"),
     "expected": SONUC(ABCY, EK(ORNEK, [GERCEK("1.000", "2.000", Z3), CIFT("-1.000", Z3), KARMA(Z3, "1.000"),
                                        GERCEK("-1.414", "1.414", Z3), KARMA("1.000", "2.000")]))},
    {"id": "two-real-rational", "case": "typical", "covers": ["two-real-rational"], "oracle": "two-real-rational",
     "input": Q(T(ABC, RASYONEL), 4, "half_up"),
     "expected": SONUC(ABCY, EK(RASYONEL, [GERCEK("2.0000", "3.0000", Z4), GERCEK("0.5000", "1.0000", Z4),
                                           GERCEK("-3.0000", "2.0000", Z4), GERCEK("0.3333", "0.5000", Z4)]))},
    {"id": "two-real-irrational", "case": "typical", "covers": ["decimals-range", "two-real-irrational"],
     "oracle": "two-real-irrational",
     "input": Q(T(ABC, IRRASYONEL), 8, "half_even"),
     "expected": SONUC(ABCY, EK(IRRASYONEL, [GERCEK("-0.61803399", "1.61803399", Z8),
                                             GERCEK("-1.41421356", "1.41421356", Z8),
                                             GERCEK("-0.41421356", "2.41421356", Z8),
                                             GERCEK("-0.76759188", "0.43425855", Z8)]))},
    {"id": "complex-rational", "case": "typical", "covers": ["complex-rational"], "oracle": "complex-rational",
     "input": Q(T(ABC, KARMASIK), 2, "half_up"),
     "expected": SONUC(ABCY, EK(KARMASIK, [KARMA(Z2, "2.00"), KARMA("-1.00", "2.00"), KARMA("-0.50", "1.00"),
                                           KARMA("0.50", "0.50")]))},
    {"id": "complex-irrational", "case": "typical", "covers": ["complex-irrational"], "oracle": "complex-irrational",
     "input": Q(T(ABC, KARMASIK_IRR), 6, "half_even"),
     "expected": SONUC(ABCY, EK(KARMASIK_IRR, [KARMA("-0.500000", "0.866025"), KARMA(Z6, "1.414214"),
                                               KARMA("-0.250000", "0.661438")]))},
    {"id": "double", "case": "typical", "covers": ["double", "negative-zero"], "oracle": "double",
     "input": Q(T(ABC, CIFTKOK), 2, "half_up"),
     "expected": SONUC(ABCY, EK(CIFTKOK, [CIFT("-1.00", Z2), CIFT("0.50", Z2), CIFT(Z2, Z2), CIFT("-0.33", Z2),
                                          CIFT("0.10", Z2)]))},
    # sınırlar
    {"id": "a-nonzero-min", "case": "boundary", "covers": ["a-nonzero"], "oracle": "a-nonzero",
     "input": Q(T(ABC, KUCUK_A), 2, "half_up"),
     "expected": SONUC(ABCY, EK(KUCUK_A, [GERCEK("-1.00", "1.00", Z2), GERCEK("-1.00", "1.00", Z2),
                                          KARMA(Z2, "1.00")]))},
    {"id": "a-zero", "case": "invalid", "covers": ["a-nonzero"], "oracle": "sozlesme",
     "input": Q(T(ABC, [["1", "-3", "2"], ["0", "1", "1"]]), 2, "half_up")},
    {"id": "a-zero-decimal", "case": "invalid", "covers": ["a-nonzero"], "oracle": "sozlesme",
     "input": Q(T(ABC, [["0.0", "1", "1"]]), 2, "half_up")},
    {"id": "a-negative-zero", "case": "invalid", "covers": ["a-nonzero"], "oracle": "sozlesme",
     "input": Q(T(ABC, [["-0", "2", "1"]]), 2, "half_up")},
    {"id": "discriminant-zero", "case": "boundary", "covers": ["discriminant-zero", "double"],
     "oracle": "discriminant-zero",
     "input": Q(T(ABC, DELTA), 4, "half_up"),
     "expected": SONUC(ABCY, EK(DELTA, [CIFT("-1.0000", Z4), GERCEK("-1.0001", "-0.9999", Z4),
                                        KARMA("-1.0000", "0.0001")]))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-even-tie", "negative-zero"],
     "oracle": "decimals-range",
     "input": Q(T(ABC, SIFIR_ONDALIK), 0, "half_even"),
     "expected": SONUC(ABCY, EK(SIFIR_ONDALIK, [GERCEK("1", "2", "0"), CIFT("0", "0"), GERCEK("0", "0", "0")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": Q(GECERLI, 9, "half_up")},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": Q(GECERLI, "2", "half_up")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": Q(T(ABC, BUYUK), 0, "half_up"),
     "expected": SONUC(ABCY, EK(BUYUK, [GERCEK("0", N, "0"), GERCEK("-" + N, "0", "0")]))},
    {"id": "integer-digits-over-division", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": Q(T(ABC, [["0.1", "-" + N, "0"]]), 0, "half_up")},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": Q(T(ABC, [["1", "-" + N + ".5", "0"]]), 0, "half_up")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": Q(T(ABC, []), 2, "half_up"), "expected": SONUC(ABCY, [])},
    {"id": "no-rows-name-taken", "case": "invalid", "covers": ["column-names-taken", "no-rows"],
     "oracle": "sozlesme", "input": Q(T(ABC + ["root1_re"], []), 2, "half_up")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": Q(T(ABC, YARI), 2, "half_up"),
     "expected": SONUC(ABCY, EK(YARI, [GERCEK("0.13", "0.38", Z2), KARMA("0.13", "0.38"), CIFT("0.14", Z2)]))},
    {"id": "half-even-tie", "case": "edge", "covers": ["half-even-tie"], "oracle": "half-even-tie",
     "input": Q(T(ABC, YARI), 2, "half_even"),
     "expected": SONUC(ABCY, EK(YARI, [GERCEK("0.12", "0.38", Z2), KARMA("0.12", "0.38"), CIFT("0.14", Z2)]))},
    {"id": "irrational-not-a-tie", "case": "edge", "covers": ["irrational-not-a-tie"],
     "oracle": "irrational-not-a-tie",
     "input": Q(T(ABC, YAKIN), 2, "half_even"),
     "expected": SONUC(ABCY, EK(YAKIN, [GERCEK("-0.13", "0.13", Z2), GERCEK("-0.12", "0.12", Z2),
                                        KARMA(Z2, "0.13")]))},
    {"id": "negative-a-order", "case": "edge", "covers": ["negative-a-order"], "oracle": "negative-a-order",
     "input": Q(T(ABC, EKSI_A), 3, "half_up"),
     "expected": SONUC(ABCY, EK(EKSI_A, [GERCEK("-2.000", "2.000", Z3), GERCEK("-1.000", "2.000", Z3),
                                         KARMA("1.000", "2.000"), GERCEK("-1.414", "1.414", Z3)]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": Q(T(ABC, EKSI_SIFIR), 3, "half_up"),
     "expected": SONUC(ABCY, EK(EKSI_SIFIR, [KARMA(Z3, "1.000"), GERCEK(Z3, "1.000", Z3), CIFT(Z3, Z3)]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": Q(T(ABC, BICIM), 1, "half_up"),
     "expected": SONUC(ABCY, EK(BICIM, [GERCEK("1.0", "2.0", "0.0"), GERCEK("-2.0", "2.0", "0.0"),
                                        GERCEK("-2.0", "2.0", "0.0")]))},
    {"id": "unselected-untouched", "case": "edge", "covers": ["unselected-untouched"],
     "oracle": "unselected-untouched",
     "input": Q(T(["id", "c", "x", "a", "b"], [["r1", "2", "abc", "1", "-3"], ["", "1", "", "1", "0"]]), 0, "half_up"),
     "expected": SONUC(["id", "c", "x", "a", "b"] + YENI,
                       [["r1", "2", "abc", "1", "-3", "two_real", "1", "0", "2", "0"],
                        ["", "1", "", "1", "0", "complex", "0", "-1", "0", "1"]])},
    {"id": "column-names-case", "case": "edge", "covers": ["column-names-taken"], "oracle": "column-names-taken",
     "input": Q(T(ABC + ["Kind", "root1_RE"], [["1", "-3", "2", "x", "y"]]), 0, "half_up"),
     "expected": SONUC(ABC + ["Kind", "root1_RE"] + YENI, [["1", "-3", "2", "x", "y", "two_real", "1", "0", "2", "0"]])},
    {"id": "kind-exists", "case": "invalid", "covers": ["column-names-taken"], "oracle": "sozlesme",
     "input": Q(T(ABC + ["kind"], [["1", "-3", "2", "x"]]), 2, "half_up")},
    {"id": "root2-im-exists", "case": "invalid", "covers": ["column-names-taken"], "oracle": "sozlesme",
     "input": Q(T(ABC + ["root2_im"], [["1", "-3", "2", ""]]), 2, "half_up")},
    # önkoşullar ve şema
    {"id": "cell-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": Q(T(ABC, [["1", "-3", "2"], ["1", "2", "x"]]), 2, "half_up")},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": Q(T(ABC, [["1", "", "2"]]), 2, "half_up")},
    {"id": "cell-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": Q(T(ABC, [["+1", "-3", "2"]]), 2, "half_up")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": Q(GECERLI, 2, "half_up", c="d")},
    {"id": "bad-rounding", "case": "invalid", "oracle": "sozlesme", "input": Q(GECERLI, 2, "half_down")},
    {"id": "missing-c-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GECERLI, "a_column": "a", "b_column": "b", "decimals": 2, "rounding": "half_up"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**Q(GECERLI, 2, "half_up"), "precision": 100}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": Q(T(ABC, [["1", "-3", "2"], ["1", "2"]]), 2, "half_up")},
]
