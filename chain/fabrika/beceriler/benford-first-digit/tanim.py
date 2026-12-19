from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "benford-first-digit"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Tabulate the first significant digit (1-9) of the nonzero values in an amount column against the "
            "logarithmic first-digit expectation log10(1 + 1/d), as a 9-row shared table. Use it for digit profiles.")
GOVDE = (
    "Bir tutar sütunundaki sıfır dışı değerlerin ilk anlamlı hanesinin (1–9) gözlenen dağılımını logaritmik ilk "
    "hane beklentisiyle yan yana 9 satırlık bir tabloda verir. Kaynak: ilk anlamlı hanenin d olma olasılığı "
    "log10(1 + 1/d); kamu malı ilk yayın Simon Newcomb, \"Note on the Frequency of Use of the Different Digits in "
    "Natural Numbers\", *American Journal of Mathematics* 4 (1881). Beklenen oranlar formülden hesaplanır; "
    "Benford'un, Nigrini'nin ya da başka bir yayının tablosu kopyalanmaz.\n\n"
    "Girdi: `table` (ortak tablo), `amount_column`, `digit_column`, `observed_count_column`, "
    "`observed_share_column`, `expected_share_column`, `difference_column`, `count_total_column`, "
    "`zero_count_column` ve `decimals` (0–8 tam sayı); başka alan yok, eksik alan yok.\n\n"
    "- `amount_column` tabloda vardır (birebir dizgi eşitliği, harf duyarlı, kırpma yok). Yedi çıktı sütunu adı "
    "boş değildir, yalnız boşluktan oluşmaz ve birbirinden farklıdır; çıkış yeni tablodur, girdi tablosundaki "
    "adlarla aynı olmaları sorun değildir. \"Yalnız boşluk\": boş olmayan ve Python `str.isspace()` sonucu doğru "
    "olan dizge.\n"
    "- Tutar hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, işaretli; boş hücre "
    "geçersiz; `-0` sıfırdır). Adı geçmeyen sütunlar denetlenmez (yalnız ortak tablo kuralı: her hücre JSON "
    "dizgisidir).\n"
    "- İlk anlamlı hane: mutlak değerin sıfır olmayan ilk rakamı; metinden işaret ve nokta atılınca soldan ilk `0` "
    "olmayan rakam (`123.45`→1, `-17.2`→1, `0.034`→3, `0007`→7). Sayısal değeri sıfır olan hücre (`0`, `-0`, "
    "`0.000`) sayılmaz; bunlar ayrıca sıfır sayısına eklenir.\n"
    "- N = sayılan (sıfır dışı) satır sayısı, Z = sıfır satır sayısı. N = 0 ise girdi geçersizdir; satırsız tablo "
    "ve yalnız sıfırlardan oluşan tablo bu yüzden INVALID_INPUT'tur.\n"
    "- `decimals` JSON tam sayısıdır (`2.0`, `\"2\"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8.\n"
    "- d = 1…9 için: adet c_d; gözlenen oran o_d = c_d / N kesin (Fraction); beklenen oran e_d = Python `decimal` "
    "bağlamında `Context(prec=50, rounding=ROUND_HALF_EVEN)` ile `ctx.log10(ctx.divide(Decimal(d + 1), "
    "Decimal(d)))` (50 anlamlı basamak); fark = o_d − e_d, kesin o_d ile 50 basamaklı e_d'nin kesin farkı.\n"
    "- Gözlenen oran, beklenen oran ve fark ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa: `0.125`→`0.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise "
    "nokta yazılmaz). Fark, yuvarlanmış iki oranın farkı değildir. Negatif sıfır yazılmaz (`-0.00` → `0.00`). Fark "
    "negatif olabilir.\n"
    "- Hane, adet, N ve Z ondalıksız tam sayı metnidir, başında sıfır yoktur (`0` sıfırdır).\n"
    "- Çıkış sütunları bu sırayla: `digit_column`, `observed_count_column`, `observed_share_column`, "
    "`expected_share_column`, `difference_column`, `count_total_column`, `zero_count_column`. N ve Z her satırda "
    "tekrarlanır. Çıkış satırları her zaman tam 9 tanedir, hane 1'den 9'a artan sırayla; adedi 0 olan hane de "
    "yazılır.\n"
    "- Kapsam dışı: ki-kare, MAD, Kolmogorov-Smirnov ya da başka uygunluk testi, eşik ve karar, ikinci hane ya da "
    "ilk iki hane analizi, alt kümeleme ve hile tespiti. Çıktı bir denetim görüşü değildir; beceri hile, vergi ya "
    "da hukuki görüş vermez.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "amount_column", "digit_column", "observed_count_column", "observed_share_column",
                 "expected_share_column", "difference_column", "count_total_column", "zero_count_column",
                 "decimals"],
    "description": "Tablo, tutar sütununun adı, yedi çıkış sütununun adı ve oranların kesir basamağı.",
    "properties": {
        "table": TABLO, "amount_column": SUTUN_ADI, "digit_column": SUTUN_ADI, "observed_count_column": SUTUN_ADI,
        "observed_share_column": SUTUN_ADI, "expected_share_column": SUTUN_ADI, "difference_column": SUTUN_ADI,
        "count_total_column": SUTUN_ADI, "zero_count_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["integer-amounts", "mixed-ledger", "sub-unit-amounts"]
SINIRLAR = ["count-nonzero-min", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "output-column-names"]
UCLAR = ["difference-not-from-rounded", "exact-column-match", "half-up-share", "leading-zeros", "names-reuse-input",
         "negative-amounts", "negative-zero-difference", "rounding-carry", "unchecked-columns", "zero-forms"]
KAPSAM = {
    "mixed-ledger": "Sözleşmenin Örnek 1 fiş tablosu: tam sayı, kesirli, eksi ve sıfır tutarlar karışık; N = 8, Z = 2.",
    "integer-amounts": "18 tam sayı tutar, ilk hane 1 on kez: adet `10` başında sıfırsız; Z = 0 `0` yazılır.",
    "sub-unit-amounts": "1'den küçük tutarlar (`0.034`, `0.0071`, `0.00000001`): ilk hane noktadan sonraki ilk "
                        "sıfır olmayan rakam; oranlar yedide birler.",
    "decimals-range": "`decimals` 0 (nokta yazılmaz) ve 8 geçerli; 9, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "count-nonzero-min": "Tek sıfır dışı satır (N = 1, Z = 3) geçerli; yalnız sıfırlar (N = 0) ve satırsız tablo "
                         "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı tutar ve 32 basamaklı sıfır geçerli; 33 tam basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı `0.00000001` hane 1 sayılır; 9 kesir basamağı INVALID_INPUT.",
    "output-column-names": "Baş ya da sonda boşluklu ad ve `\\u200b` (isspace yanlış) geçerli; boş ad, `\" \"`, "
                           "`\\u00a0` (isspace doğru) ve iki aynı ad INVALID_INPUT.",
    "difference-not-from-rounded": "Fark kesin o_d − e_d'den yuvarlanır: `0.38` − `0.30` görünse de fark `0.07`.",
    "half-up-share": "Tam yarı oranlar sıfırdan uzağa: 3/8 → `0.38`, 1/8 → `0.13`; `decimals` 0'da 1/2 → `1`.",
    "rounding-carry": "Yuvarlama taşıması: e_1 = 0.30102999|566… 8 basamakta `0.30103000`; 0.0970996… 6 basamakta "
                      "`0.097100`.",
    "negative-zero-difference": "Sıfıra yuvarlanan negatif fark `0` ya da `0.0` yazılır (`decimals` 0 ve 1).",
    "leading-zeros": "`0007`→7, `000.5`→5, `00012.5`→1, `0.0300`→3, `-0006`→6; `000` ve `-0.0` sıfırdır.",
    "zero-forms": "`0`, `-0`, `0.000`, `-0.00` ve 32 basamaklı sıfır sayılmaz, Z'ye eklenir.",
    "negative-amounts": "İşaret atılır: `-17.2`→1, `-0.25`→2, `-7`→7.",
    "names-reuse-input": "Çıkış adları girdi tablosundaki `hane` ve `tutar` adlarıyla aynı olabilir.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki `abc`, boş hücre ve `x` denetlenmez.",
    "exact-column-match": "`tutar` ve `Tutar` iki ayrı sütundur; `Tutar` seçilince yalnız o okunur. `TUTAR` ya da "
                          "`tutar ` ile bulunamayan sütun INVALID_INPUT.",
}
ORNEK_GECERLI = "mixed-ledger-decimals-5"
ORNEK_GECERSIZ = "all-zero-amounts"
OGRETI = ("İlk anlamlı hane, işaret ve nokta atıldıktan sonra soldan ilk sıfır olmayan rakamdır; sayısal değeri "
          "sıfır olan hücre sayılmaz, ayrıca sıfır sayısına eklenir. Beklenen oran log10(1 + 1/d) 50 anlamlı "
          "basamakla hesaplanır; gözlenen oran, beklenen oran ve fark kesin değerlerden ayrı ayrı bir kez "
          "`half_up` yuvarlanır. Çıkış her zaman 9 satırdır.")
KAYNAK = ("Beklenen oran formülü: Simon Newcomb, \"Note on the Frequency of Use of the Different Digits in Natural "
          "Numbers\", American Journal of Mathematics 4 (1881), kamu malı; başka bir yayının tablosu kopyalanmadı. "
          "Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: ilk haneler ve adetler satır satır sayıldı; "
          "e_d değerleri sözleşmedeki `decimal` bağlamıyla (prec=50) yalnız aritmetik denetimi için hesaplandı, "
          "oran ve fark yuvarlaması `fractions.Fraction` ile kesin olarak denetlendi (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her vektörde önce tutar hücreleri satır satır okunur: işaret ve nokta atılır, soldan ilk `0`
olmayan rakam ilk hanedir; sayısal değeri sıfır olan hücre Z'ye eklenir. Sonra o_d = c_d / N kesin kesir olarak,
fark = o_d − e_d kesin olarak alınır ve `decimals` basamağına `half_up` yuvarlanır (kesilen kısım yarıdan büyük ya
da yarıya eşitse sıfırdan uzağa). Negatif sıfır yazılmaz.

e_d (sözleşmedeki bağlam, prec=50; ilk 12 basamak):
e_1 = 0.301029995663…, e_2 = 0.176091259055…, e_3 = 0.124938736608…, e_4 = 0.096910013008…,
e_5 = 0.079181246047…, e_6 = 0.066946789630…, e_7 = 0.057991946977…, e_8 = 0.051152522447…,
e_9 = 0.045757490560….

Yuvarlanmış e_d: 0 basamak hepsi `0`; 1 basamak `0.3 0.2 0.1 0.1 0.1 0.1 0.1 0.1 0.0`; 2 basamak
`0.30 0.18 0.12 0.10 0.08 0.07 0.06 0.05 0.05`; 3 basamak `0.301 0.176 0.125 0.097 0.079 0.067 0.058 0.051 0.046`;
4 basamak `0.3010 0.1761 0.1249 0.0969 0.0792 0.0669 0.0580 0.0512 0.0458`; 6 basamak `0.301030 0.176091 0.124939
0.096910 0.079181 0.066947 0.057992 0.051153 0.045757`; 8 basamak `0.30103000 0.17609126 0.12493874 0.09691001
0.07918125 0.06694679 0.05799195 0.05115252 0.04575749`.

Notlar ve varsayımlar:
- `decimals` için `2.0` sözleşmeye göre geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve
  girdi geçerli hâle gelir; bu yüzden vektör yazılmadı. `"2"` ve `true` vektörle sınandı.
- Sözleşme çıkış adlarının "birbirinden farklı" olmasının harf duyarlı olup olmadığını söylemiyor (birebir eşitlik
  yalnız `amount_column` için yazılı); `Fark` ile `fark` gibi yalnız harf büyüklüğüyle ayrılan adlar sınanmadı.
- Desendeki `$` işaretinin sondaki satır sonunu (`"5\\n"`) kabul edip etmediği sözleşmede açık değil; sınanmadı.

## mixed-ledger
Sözleşme Örnek 1 (decimals 5) ve Örnek 2 (decimals 2), sözleşmedeki çıktılar aynen.
İlk haneler: 123.45→1, 1890→1, −17.2→1, 250→2, 2999.99→2, 0.034→3, 31→3, 905→9; `0`, `-0.00` sıfır.
N = 8, Z = 2; c_1 = 3, c_2 = 2, c_3 = 2, c_9 = 1.
decimals 5: o_1 = 0.375, fark 0.375 − 0.30102999566… = 0.07397000433… → `0.07397`; o_2 = 0.25, fark 0.07390874094…
→ `0.07391`; o_3 = 0.25, fark 0.12506126339… → `0.12506`; o_9 = 0.125, fark 0.07924250943… → `0.07924`; c = 0
olanlarda fark −e_d → `-0.09691`, `-0.07918`, `-0.06695`, `-0.05799`, `-0.05115`.
decimals 2: o_1 = 0.375 → `0.38`, o_9 = 0.125 → `0.13` (tam yarı); fark_1 0.07397… → `0.07` (0.38 − 0.30 = 0.08
değil); fark_2 0.0739… → `0.07`; fark_3 0.1250612… → `0.13`; fark_9 0.0792… → `0.08`; c = 0 olanlarda
`-0.10 -0.08 -0.07 -0.06 -0.05`.

## integer-amounts
Tutarlar 1, 12, 130, 1400, 15000, 160000, 17, 18, 19, 110 (ilk hane 1, on adet) ve 2, 3, 40, 500, 6000, 70000,
800000, 9. N = 18, Z = 0; c_1 = 10, diğerleri 1. `aciklama` sütunundaki `abc`, boş, `x` denetlenmez. decimals 4.
o_1 = 10/18 = 0.5555… → `0.5556`; fark 0.5555555… − 0.3010299… = 0.2545255… → `0.2545`.
o_d (d ≥ 2) = 1/18 = 0.0555555… → `0.0556`; farklar: d2 0.0555555 − 0.1760912 = −0.1205357 → `-0.1205`;
d3 −0.0693831 → `-0.0694`; d4 −0.0413544 → `-0.0414`; d5 −0.0236257 → `-0.0236`; d6 −0.0113912 → `-0.0114`;
d7 −0.0024364 → `-0.0024`; d8 0.0044030 → `0.0044`; d9 0.0097980 → `0.0098`.

## sub-unit-amounts
Tutarlar 0.5→5, 0.034→3, 0.0071→7, 0.00000001→1, −0.25→2, 0.9→9, 0.0002→2. N = 7, Z = 0; c_1 = 1, c_2 = 2,
c_3 = 1, c_5 = 1, c_7 = 1, c_9 = 1. decimals 6.
1/7 = 0.1428571428… → `0.142857`; 2/7 = 0.2857142857… → `0.285714`.
Farklar: d1 0.1428571 − 0.3010300 = −0.1581728… → `-0.158173`; d2 0.2857143 − 0.1760913 = 0.1096230… →
`0.109623`; d3 0.0179184… → `0.017918`; d4 `-0.096910`; d5 0.0636759… → `0.063676`; d6 `-0.066947`;
d7 0.0848652… → `0.084865`; d8 `-0.051153`; d9 0.1428571428 − 0.0457574905 = 0.0970996523 → 7. basamak 6 →
`0.097100` (taşıma).

## decimals-range
decimals 0, tutarlar 1, 10, −2, 25.5 (haneler 1, 1, 2, 2): N = 4, Z = 0. o_1 = o_2 = 1/2 tam yarı → `1`;
diğer oranlar `0`; bütün beklenenler `0` (en büyüğü 0.301). Farklar: 0.5 − 0.301 = 0.199 → `0`;
0.5 − 0.176 = 0.324 → `0`; d ≥ 3 için −e_d (−0.125 … −0.046) → `-0` → `0`.
decimals 8: tutarlar 1.5→1, 19→1, 4→4, 45000→4, 8.25→8, 600→6. N = 6, Z = 0; c_1 = 2, c_4 = 2, c_6 = 1, c_8 = 1.
1/3 → `0.33333333`; 1/6 = 0.1666666666… → `0.16666667`. e_1 = 0.30102999|566… → `0.30103000` (taşıma).
Farklar: d1 0.3333333333 − 0.3010299957 = 0.0323033377 → `0.03230334`; d4 0.3333333333 − 0.0969100130 =
0.2364233203 → `0.23642332`; d6 0.1666666667 − 0.0669467896 = 0.0997198770 → `0.09971988`; d8 0.1666666667 −
0.0511525224 = 0.1155141442 → `0.11551414`; c = 0 olanlarda −e_d (8 basamak).
decimals 9, −1, `"2"`, `true` → INVALID_INPUT.

## count-nonzero-min
decimals 0, tutarlar −7, 0, −0, 0.000: N = 1, Z = 3; c_7 = 1. o_7 = 1 → `1`; fark 1 − 0.05799 = 0.942 → `1`;
diğer farklar −e_d → `0`. Yalnız `0` ve `-0.0` (N = 0) ve satırsız tablo → INVALID_INPUT.

## integer-digits-max
A = 7 ve 31 sıfır (32 tam basamak) → 7; −(2 ve 31 sıfır) → 2; 32 sıfır → sıfır (Z); 9 ve 31 sıfır `.99999999` → 9.
N = 3, Z = 1; c_2 = c_7 = c_9 = 1. decimals 3: 1/3 → `0.333`. Farklar: d2 0.3333 − 0.1761 = 0.1572 → `0.157`;
d7 0.2753 → `0.275`; d9 0.2876 → `0.288`; d3 −0.12494 → `-0.125`; diğerleri −e_d.
7 ve 32 sıfır (33 tam basamak) → INVALID_INPUT.

## fraction-digits-max
`0.00000001` (8 kesir) hane 1 sayılır (sub-unit-amounts). `0.000000001` (9 kesir) → INVALID_INPUT.

## output-column-names
Adlar `" hane"`, `"adet"`, `"gozlenen"`, `"beklenen"`, `"fark "`, `"\\u200b"`, `"sifir"` geçerli (hiçbiri yalnız
boşluk değil; `\\u200b` için isspace yanlış). Tutarlar 9, 90, −0: N = 2, Z = 1, c_9 = 2. decimals 3: o_9 = 1 →
`1.000`; fark 1 − 0.04576 = 0.95424 → `0.954`; diğerleri `0.000` ve −e_d.
Geçersiz: `""` (şema), `" "`, `"\\u00a0"` (isspace doğru), `difference_column` = `digit_column` = `hane`.

## half-up-share, difference-not-from-rounded, rounding-carry, negative-zero-difference
Yukarıdaki hesaplarda: 3/8 → `0.38`, 1/8 → `0.13`, 1/2 → `1` (decimals 0); fark_1 `0.07` (Örnek 2);
e_1 `0.30103000`, fark_9 `0.097100`; decimals 0 ve 1'de `-0` yazılmaz.

## leading-zeros
decimals 1, tutarlar 0007→7, 000.5→5, 00012.5→1, 0.0300→3, −0006→6, 000→sıfır, −0.0→sıfır. N = 5, Z = 2;
c_1 = c_3 = c_5 = c_6 = c_7 = 1. o = 1/5 = 0.2 → `0.2`. Farklar: d1 0.2 − 0.30103 = −0.10103 → `-0.1`;
d2 −0.17609 → `-0.2`; d3 0.07506 → `0.1`; d4 −0.09691 → `-0.1`; d5 0.12082 → `0.1`; d6 0.13305 → `0.1`;
d7 0.14201 → `0.1`; d8 −0.05115 → `-0.1`; d9 −0.04576 → `-0.0` → `0.0`.

## names-reuse-input
Tablo sütunları `hane`, `tutar`; `digit_column` = `tutar`, `observed_count_column` = `hane`. Tutarlar 300→3,
−3.3→3, 0.03→3, 45→4. N = 4, Z = 0; c_3 = 3, c_4 = 1. decimals 2: o_3 = 0.75 → `0.75`, fark 0.62506… → `0.63`;
o_4 = 0.25, fark 0.15309 → `0.15`; diğerleri `0.00` ve −e_d.

## exact-column-match ve unchecked-columns
Sütunlar `tutar` (içerik `abc`, boş, `x`, denetlenmez) ve `Tutar` (5, 50, 0). `amount_column` = `Tutar`:
N = 2, Z = 1, c_5 = 2. decimals 2: o_5 = 1 → `1.00`; fark 1 − 0.07918 = 0.92082 → `0.92`.
`amount_column` = `TUTAR` ya da `tutar ` (sonda boşluk) → INVALID_INPUT.

## Geçersiz tutar hücreleri
`""`, `+5`, `.5`, `1,5`, `1e3`, `５` (tam genişlik rakam, desen `[0-9]` dışında) → INVALID_INPUT. Kısa satır →
INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CIKIS = ["hane", "adet", "gozlenen", "beklenen", "fark", "sayilan", "sifir"]


def B(tablo, tutar, ondalik, adlar=CIKIS):
    return {"table": tablo, "amount_column": tutar, "digit_column": adlar[0], "observed_count_column": adlar[1],
            "observed_share_column": adlar[2], "expected_share_column": adlar[3], "difference_column": adlar[4],
            "count_total_column": adlar[5], "zero_count_column": adlar[6], "decimals": ondalik}


SONUC = lambda satirlar, adlar=CIKIS: {"table": T(list(adlar), satirlar)}  # noqa: E731
FT = ["fis", "tutar"]
FIS = [["1", "123.45"], ["2", "1890"], ["3", "-17.2"], ["4", "250"], ["5", "2999.99"], ["6", "0.034"], ["7", "31"],
       ["8", "0"], ["9", "-0.00"], ["10", "905"]]
TEK = lambda deger: T(FT, [["1", "123"], ["2", deger]])  # noqa: E731
OTUZ_IKI = "7" + "0" * 31
TAM = [["a", "1"], ["b", "12"], ["c", "130"], ["d", "1400"], ["e", "15000"], ["f", "160000"], ["g", "17"],
       ["h", "18"], ["i", "19"], ["j", "110"], ["k", "2"], ["l", "3"], ["m", "40"], ["n", "500"], ["o", "6000"],
       ["p", "70000"], ["q", "800000"], ["r", "9"]]
TAM = [s + [n] for s, n in zip(TAM, ["abc", "", "x"] + [""] * 15)]
VEKTORLER = [
    {"id": "mixed-ledger-decimals-5", "case": "typical", "covers": ["mixed-ledger", "negative-amounts", "zero-forms"],
     "oracle": "mixed-ledger", "input": B(T(FT, FIS), "tutar", 5),
     "expected": SONUC([["1", "3", "0.37500", "0.30103", "0.07397", "8", "2"],
                        ["2", "2", "0.25000", "0.17609", "0.07391", "8", "2"],
                        ["3", "2", "0.25000", "0.12494", "0.12506", "8", "2"],
                        ["4", "0", "0.00000", "0.09691", "-0.09691", "8", "2"],
                        ["5", "0", "0.00000", "0.07918", "-0.07918", "8", "2"],
                        ["6", "0", "0.00000", "0.06695", "-0.06695", "8", "2"],
                        ["7", "0", "0.00000", "0.05799", "-0.05799", "8", "2"],
                        ["8", "0", "0.00000", "0.05115", "-0.05115", "8", "2"],
                        ["9", "1", "0.12500", "0.04576", "0.07924", "8", "2"]])},
    {"id": "mixed-ledger-decimals-2", "case": "edge",
     "covers": ["difference-not-from-rounded", "half-up-share", "mixed-ledger"],
     "oracle": "mixed-ledger", "input": B(T(FT, FIS), "tutar", 2),
     "expected": SONUC([["1", "3", "0.38", "0.30", "0.07", "8", "2"], ["2", "2", "0.25", "0.18", "0.07", "8", "2"],
                        ["3", "2", "0.25", "0.12", "0.13", "8", "2"], ["4", "0", "0.00", "0.10", "-0.10", "8", "2"],
                        ["5", "0", "0.00", "0.08", "-0.08", "8", "2"], ["6", "0", "0.00", "0.07", "-0.07", "8", "2"],
                        ["7", "0", "0.00", "0.06", "-0.06", "8", "2"], ["8", "0", "0.00", "0.05", "-0.05", "8", "2"],
                        ["9", "1", "0.13", "0.05", "0.08", "8", "2"]])},
    {"id": "integer-amounts", "case": "typical", "covers": ["integer-amounts", "unchecked-columns"],
     "oracle": "integer-amounts", "input": B(T(["kod", "tutar", "aciklama"], TAM), "tutar", 4),
     "expected": SONUC([["1", "10", "0.5556", "0.3010", "0.2545", "18", "0"],
                        ["2", "1", "0.0556", "0.1761", "-0.1205", "18", "0"],
                        ["3", "1", "0.0556", "0.1249", "-0.0694", "18", "0"],
                        ["4", "1", "0.0556", "0.0969", "-0.0414", "18", "0"],
                        ["5", "1", "0.0556", "0.0792", "-0.0236", "18", "0"],
                        ["6", "1", "0.0556", "0.0669", "-0.0114", "18", "0"],
                        ["7", "1", "0.0556", "0.0580", "-0.0024", "18", "0"],
                        ["8", "1", "0.0556", "0.0512", "0.0044", "18", "0"],
                        ["9", "1", "0.0556", "0.0458", "0.0098", "18", "0"]])},
    {"id": "sub-unit-amounts", "case": "typical",
     "covers": ["fraction-digits-max", "negative-amounts", "rounding-carry", "sub-unit-amounts"],
     "oracle": "sub-unit-amounts",
     "input": B(T(["tutar"], [["0.5"], ["0.034"], ["0.0071"], ["0.00000001"], ["-0.25"], ["0.9"], ["0.0002"]]),
                "tutar", 6),
     "expected": SONUC([["1", "1", "0.142857", "0.301030", "-0.158173", "7", "0"],
                        ["2", "2", "0.285714", "0.176091", "0.109623", "7", "0"],
                        ["3", "1", "0.142857", "0.124939", "0.017918", "7", "0"],
                        ["4", "0", "0.000000", "0.096910", "-0.096910", "7", "0"],
                        ["5", "1", "0.142857", "0.079181", "0.063676", "7", "0"],
                        ["6", "0", "0.000000", "0.066947", "-0.066947", "7", "0"],
                        ["7", "1", "0.142857", "0.057992", "0.084865", "7", "0"],
                        ["8", "0", "0.000000", "0.051153", "-0.051153", "7", "0"],
                        ["9", "1", "0.142857", "0.045757", "0.097100", "7", "0"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary",
     "covers": ["decimals-range", "half-up-share", "negative-zero-difference"], "oracle": "decimals-range",
     "input": B(T(["tutar"], [["1"], ["10"], ["-2"], ["25.5"]]), "tutar", 0),
     "expected": SONUC([["1", "2", "1", "0", "0", "4", "0"], ["2", "2", "1", "0", "0", "4", "0"]]
                       + [[str(d), "0", "0", "0", "0", "4", "0"] for d in range(3, 10)])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "rounding-carry"],
     "oracle": "decimals-range",
     "input": B(T(["tutar"], [["1.5"], ["19"], ["4"], ["45000"], ["8.25"], ["600"]]), "tutar", 8),
     "expected": SONUC([["1", "2", "0.33333333", "0.30103000", "0.03230334", "6", "0"],
                        ["2", "0", "0.00000000", "0.17609126", "-0.17609126", "6", "0"],
                        ["3", "0", "0.00000000", "0.12493874", "-0.12493874", "6", "0"],
                        ["4", "2", "0.33333333", "0.09691001", "0.23642332", "6", "0"],
                        ["5", "0", "0.00000000", "0.07918125", "-0.07918125", "6", "0"],
                        ["6", "1", "0.16666667", "0.06694679", "0.09971988", "6", "0"],
                        ["7", "0", "0.00000000", "0.05799195", "-0.05799195", "6", "0"],
                        ["8", "1", "0.16666667", "0.05115252", "0.11551414", "6", "0"],
                        ["9", "0", "0.00000000", "0.04575749", "-0.04575749", "6", "0"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", "2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", True)},
    {"id": "single-nonzero", "case": "boundary",
     "covers": ["count-nonzero-min", "decimals-range", "negative-amounts", "negative-zero-difference", "zero-forms"],
     "oracle": "count-nonzero-min",
     "input": B(T(["tutar"], [["-7"], ["0"], ["-0"], ["0.000"]]), "tutar", 0),
     "expected": SONUC([[str(d), "0", "0", "0", "0", "1", "3"] for d in range(1, 7)]
                       + [["7", "1", "1", "0", "1", "1", "3"], ["8", "0", "0", "0", "0", "1", "3"],
                          ["9", "0", "0", "0", "0", "1", "3"]])},
    {"id": "all-zero-amounts", "case": "invalid", "covers": ["count-nonzero-min", "zero-forms"], "oracle": "sozlesme",
     "input": B(T(FT, [["1", "0"], ["2", "-0.0"]]), "tutar", 5)},
    {"id": "no-rows", "case": "invalid", "covers": ["count-nonzero-min"], "oracle": "sozlesme",
     "input": B(T(FT, []), "tutar", 5)},
    {"id": "integer-digits-max", "case": "boundary",
     "covers": ["integer-digits-max", "negative-amounts", "zero-forms"], "oracle": "integer-digits-max",
     "input": B(T(["tutar"], [[OTUZ_IKI], ["-2" + "0" * 31], ["0" * 32], ["9" + "0" * 31 + ".99999999"]]),
                "tutar", 3),
     "expected": SONUC([["1", "0", "0.000", "0.301", "-0.301", "3", "1"],
                        ["2", "1", "0.333", "0.176", "0.157", "3", "1"],
                        ["3", "0", "0.000", "0.125", "-0.125", "3", "1"],
                        ["4", "0", "0.000", "0.097", "-0.097", "3", "1"],
                        ["5", "0", "0.000", "0.079", "-0.079", "3", "1"],
                        ["6", "0", "0.000", "0.067", "-0.067", "3", "1"],
                        ["7", "1", "0.333", "0.058", "0.275", "3", "1"],
                        ["8", "0", "0.000", "0.051", "-0.051", "3", "1"],
                        ["9", "1", "0.333", "0.046", "0.288", "3", "1"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(TEK(OTUZ_IKI + "0"), "tutar", 3)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(TEK("0.000000001"), "tutar", 3)},
    {"id": "output-names-spaces", "case": "boundary", "covers": ["output-column-names"],
     "oracle": "output-column-names",
     "input": B(T(["tutar"], [["9"], ["90"], ["-0"]]), "tutar", 3,
                [" hane", "adet", "gozlenen", "beklenen", "fark ", "\u200b", "sifir"]),
     "expected": SONUC([[str(d), "0", "0.000", e, "-" + e, "2", "1"]
                        for d, e in zip(range(1, 9), ["0.301", "0.176", "0.125", "0.097", "0.079", "0.067", "0.058",
                                                      "0.051"])]
                       + [["9", "2", "1.000", "0.046", "0.954", "2", "1"]],
                       [" hane", "adet", "gozlenen", "beklenen", "fark ", "\u200b", "sifir"])},
    {"id": "output-name-empty", "case": "invalid", "covers": ["output-column-names"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", 2, ["hane", "adet", "", "beklenen", "fark", "sayilan", "sifir"])},
    {"id": "output-name-space", "case": "invalid", "covers": ["output-column-names"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", 2, ["hane", "adet", "gozlenen", " ", "fark", "sayilan", "sifir"])},
    {"id": "output-name-nbsp", "case": "invalid", "covers": ["output-column-names"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", 2, ["hane", "adet", "gozlenen", "beklenen", "fark", "sayilan", "\u00a0"])},
    {"id": "output-names-duplicate", "case": "invalid", "covers": ["output-column-names"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar", 2, ["hane", "adet", "gozlenen", "beklenen", "hane", "sayilan", "sifir"])},
    # uçlar
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros", "negative-zero-difference", "zero-forms"],
     "oracle": "leading-zeros",
     "input": B(T(["tutar"], [["0007"], ["000.5"], ["00012.5"], ["0.0300"], ["-0006"], ["000"], ["-0.0"]]),
                "tutar", 1),
     "expected": SONUC([["1", "1", "0.2", "0.3", "-0.1", "5", "2"], ["2", "0", "0.0", "0.2", "-0.2", "5", "2"],
                        ["3", "1", "0.2", "0.1", "0.1", "5", "2"], ["4", "0", "0.0", "0.1", "-0.1", "5", "2"],
                        ["5", "1", "0.2", "0.1", "0.1", "5", "2"], ["6", "1", "0.2", "0.1", "0.1", "5", "2"],
                        ["7", "1", "0.2", "0.1", "0.1", "5", "2"], ["8", "0", "0.0", "0.1", "-0.1", "5", "2"],
                        ["9", "0", "0.0", "0.0", "0.0", "5", "2"]])},
    {"id": "names-reuse-input", "case": "edge", "covers": ["names-reuse-input", "negative-amounts"],
     "oracle": "names-reuse-input",
     "input": B(T(["hane", "tutar"], [["a", "300"], ["b", "-3.3"], ["c", "0.03"], ["d", "45"]]), "tutar", 2,
                ["tutar", "hane", "gozlenen", "beklenen", "fark", "sayilan", "sifir"]),
     "expected": SONUC([["1", "0", "0.00", "0.30", "-0.30", "4", "0"], ["2", "0", "0.00", "0.18", "-0.18", "4", "0"],
                        ["3", "3", "0.75", "0.12", "0.63", "4", "0"], ["4", "1", "0.25", "0.10", "0.15", "4", "0"],
                        ["5", "0", "0.00", "0.08", "-0.08", "4", "0"], ["6", "0", "0.00", "0.07", "-0.07", "4", "0"],
                        ["7", "0", "0.00", "0.06", "-0.06", "4", "0"], ["8", "0", "0.00", "0.05", "-0.05", "4", "0"],
                        ["9", "0", "0.00", "0.05", "-0.05", "4", "0"]],
                       ["tutar", "hane", "gozlenen", "beklenen", "fark", "sayilan", "sifir"])},
    {"id": "exact-column-match", "case": "edge", "covers": ["exact-column-match", "unchecked-columns"],
     "oracle": "exact-column-match",
     "input": B(T(["tutar", "Tutar"], [["abc", "5"], ["", "50"], ["x", "0"]]), "Tutar", 2),
     "expected": SONUC([["1", "0", "0.00", "0.30", "-0.30", "2", "1"], ["2", "0", "0.00", "0.18", "-0.18", "2", "1"],
                        ["3", "0", "0.00", "0.12", "-0.12", "2", "1"], ["4", "0", "0.00", "0.10", "-0.10", "2", "1"],
                        ["5", "2", "1.00", "0.08", "0.92", "2", "1"], ["6", "0", "0.00", "0.07", "-0.07", "2", "1"],
                        ["7", "0", "0.00", "0.06", "-0.06", "2", "1"], ["8", "0", "0.00", "0.05", "-0.05", "2", "1"],
                        ["9", "0", "0.00", "0.05", "-0.05", "2", "1"]])},
    {"id": "amount-column-case", "case": "invalid", "covers": ["exact-column-match"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "TUTAR", 2)},
    {"id": "amount-column-trailing-space", "case": "invalid", "covers": ["exact-column-match"], "oracle": "sozlesme",
     "input": B(T(FT, FIS), "tutar ", 2)},
    # önkoşullar ve şema
    {"id": "amount-column-unknown", "case": "invalid", "oracle": "sozlesme", "input": B(T(FT, FIS), "miktar", 2)},
    {"id": "amount-cell-empty", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(""), "tutar", 2)},
    {"id": "amount-cell-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": B(TEK("+5"), "tutar", 2)},
    {"id": "amount-cell-no-integer-part", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(".5"), "tutar", 2)},
    {"id": "amount-cell-comma", "case": "invalid", "oracle": "sozlesme", "input": B(TEK("1,5"), "tutar", 2)},
    {"id": "amount-cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": B(TEK("1e3"), "tutar", 2)},
    {"id": "amount-cell-fullwidth-digit", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK("\uff15"), "tutar", 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(FT, [["1", "123"], ["45"]]), "tutar", 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(FT, FIS), "tutar", 2).items() if k != "zero_count_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(FT, FIS), "tutar", 2), "second_digit": True}},
]
