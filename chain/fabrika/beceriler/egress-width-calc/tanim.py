from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "egress-width-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the required egress width of each component exactly as occupant load times width per person, "
            "take the larger of it and the minimum width, and append both as new columns of the shared table.")
GOVDE = (
    "Her satırda kullanıcı yükünü kişi başı genişlik katsayısıyla çarparak gerekli kaçış genişliğini hesaplar, en "
    "küçük genişlikle büyüğünü alır ve `computed_width_mm`, `egress_width_mm` sütunlarını bu sırayla tablonun "
    "sonuna ekler. Kaynak: kaçış kapasitesi yönteminin genel tanımı; kamu malı dayanak 29 CFR 1910.36(g) (çıkış yolu "
    "kullanıcı yükünü karşılayacak genişlikte olmalı ve en küçük genişliğin altına inmemelidir). Katsayı ve en küçük "
    "genişlik girdidir; hiçbir yönetmelik tablosu gömülmez.\n\n"
    "Girdi: `table`, `occupant_load_column`, `width_per_person_mm` (ondalık metin), `min_width_mm` (ondalık metin); "
    "dördü zorunlu, başka alan yok.\n\n"
    "- Bir satır = bir kaçış bileşeni. Katsayı ve en küçük genişlik çağrı başına tek sabittir. Kullanıcı yükü "
    "doğrudan sütundan okunur; alandan yük hesabı bu becerinin işi değildir. Birimler: kişi, mm/kişi, mm; dönüşüm "
    "yok.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerli); hücreler ve iki parametre buna uyar. Kullanıcı yükü tam sayı değerli (`120.0` = 120) ve ≥ 0. "
    "`width_per_person_mm` > 0, `min_width_mm` ≥ 0; ikisi de JSON metnidir ve satır olmasa da doğrulanır.\n"
    "- `computed_width_mm` = yük × katsayı; `egress_width_mm` = max(`computed_width_mm`, `min_width_mm`). Hesap "
    "kesindir; yuvarlama yapılmaz.\n"
    "- İki değer en kısa ondalık biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır, tam kısımda "
    "baştaki sıfır yazılmaz (`0` dışında), negatif sıfır yazılmaz; seçilen `min_width_mm` de bu biçimle yazılır.\n"
    "- `computed_width_mm` 32'den fazla tam basamak taşırsa girdi geçersizdir.\n"
    "- Girdi sütunları ve satırları aynen kalır. İki çıkış adından biri tabloda varsa girdi geçersizdir. Satırsız "
    "tablo: parametreler doğrulanır, yalnız iki sütun adı eklenir.\n"
    "- Sütun adı birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma yok; `\" \"` tabloda varsa geçerli). Adı "
    "geçmeyen sütunlar denetlenmez; yinelenen satırlar ayrı ayrı işlenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; `occupant_load_column` tabloda vardır. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "occupant_load_column", "width_per_person_mm", "min_width_mm"],
    "description": "Bileşen tablosu, kullanıcı yükü sütununun adı, mm/kişi katsayı ve mm en küçük genişlik.",
    "properties": {
        "table": TABLO, "occupant_load_column": SUTUN_ADI,
        "width_per_person_mm": {"type": "string", "pattern": ONDALIK},
        "min_width_mm": {"type": "string", "pattern": ONDALIK},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fractional-factor", "mixed-components", "zero-min-width"]
SINIRLAR = ["factor-positive", "fraction-digits-max", "integer-digits-max", "min-width-equality",
            "min-width-nonnegative", "no-rows", "occupant-load-integer", "occupant-load-zero"]
UCLAR = ["column-name-matching", "equal-decimal-forms", "negative-zero", "shortest-form", "unchecked-columns"]
KAPSAM = {
    "mixed-components": "Katsayı 7.5, en küçük 900: en küçüğün seçildiği, hesabın seçildiği ve eşit satırlar.",
    "zero-min-width": "En küçük genişlik 0: her satırda hesaplanan genişlik; diğer sütunlar denetlenmez.",
    "fractional-factor": "Katsayı 6.35, en küçük 1100: 1098.55 en küçüğün hemen altında, 1104.9 hemen üstünde.",
    "min-width-equality": "Hesap en küçüğe eşit (1125), 7.5 altı ve 7.5 üstü.",
    "occupant-load-integer": "`120.0`, `7.00000000`, `0010` tam sayı değerli; `12.5` ve `120.00000001` INVALID_INPUT.",
    "occupant-load-zero": "Yük `0` geçerli; `-1` INVALID_INPUT.",
    "factor-positive": "Katsayı `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT; satırsız tabloda `-7.5` de.",
    "min-width-nonnegative": "En küçük `0` ve `-0` geçerli; `-0.00000001` ve satırsız tabloda `-1` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı hesap ve en küçük genişlik geçerli; 33 basamaklı hesap ve 33 basamaklı "
                          "yük hücresi INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı katsayı kesin çarpılır; katsayıda, en küçükte ve yük hücresinde 9 "
                           "kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki çıkış adı eklenir; geçersiz katsayı ya da en küçük yine INVALID_INPUT.",
    "shortest-form": "`7.50` × 122 = `915`, `0900.00` → `900`, `0.50` → `0.5`, `0.25`; nokta ve sondaki sıfırlar "
                     "atılır.",
    "negative-zero": "`-0` ve `-0.0` yük, `-0.0` en küçük: `0` yazılır, `-0` değil.",
    "equal-decimal-forms": "`07.500`, `0900`, `0100`, `100.000`, `000` sayısal değeriyle; hücreler aynen kalır.",
    "column-name-matching": "`Yuk`, `yuk `, `\" \"`, `yuk` ayrı sütunlar; `\" \"` adı geçerli; tabloda olmayan "
                            "`yuk ` INVALID_INPUT.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `abc`, `1,5` taşınır; yinelenen bileşen kimliği ayrı işlenir.",
}
ORNEK_GECERLI = "mixed-components"
ORNEK_GECERSIZ = "load-fractional"
OGRETI = ("Gerekli kaçış genişliği kullanıcı yükü çarpı kişi başı genişliktir; tam sayı ile en çok 8 kesir "
          "basamaklı ondalığın çarpımı kesin olduğundan yuvarlama yoktur. Sonuç en küçük genişlikten dar olamaz: "
          "ikisinin büyüğü alınır. Değerler en kısa ondalık biçimde yazılır. Tek bir kuralsız hücre ya da parametre "
          "bütün girdiyi geçersiz kılar.")
KAYNAK = ("Yöntem: kaçış kapasitesi tanımı (gerekli genişlik = kullanıcı yükü × kişi başı genişlik, en küçük "
          "genişliğin altına inmez); kamu malı dayanak ABD 29 CFR 1910.36(g). Katsayı ve en küçük genişlik "
          "değerleri yalnız örnektir, yönetmelik değeri değildir. Beklenen değerler beceri koşusundan önce elle "
          "çarpılarak bulundu; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile çarpım ve karşılaştırma "
          "yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: computed = yük × katsayı (tam sayı × ondalık, elle çarpım), egress = max(computed, en küçük).
Yazım en kısa ondalık: sondaki kesir sıfırları ve boş nokta atılır, baştaki sıfır yazılmaz, `-0` yazılmaz.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da çıkarım):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `-0.0` yük tam sayı değerli sıfırdır (geçerli); `-0` ve `-0.0` en küçük genişlik ≥ 0 sayılır (sıfır).
- Desen önce gelir: `100.000000000` (9 kesir basamağı) tam sayı değerli olsa da desene uymaz → INVALID_INPUT.
- "Sondaki boşluk geçersizdir" satır sonu karakterini de kapsar: `"100\\n"` desene ECMA-262 anlamında uymaz.
- Girdide tam sayı alanı yoktur; bu yüzden `2.0` gibi JSON sayısıyla tam sayı alanı sınayan geçersiz vektör
  yazılmadı (vectors.json JCS ile yazılır, `2.0` → `2` olurdu). Katsayının JSON sayısı (`7.5`) olması ise
  JCS'de de sayı kalır ve şemaya uymaz.

## mixed-components
Sözleşme örneği 1, katsayı 7.5, en küçük 900.
K1 100 × 7.5 = 750 → 900. K2 250 × 7.5 = 1875 → 1875. K3 0 → 0 → 900. K4 `120.0` = 120 → 900 → 900 (eşit).
K5 101 × 7.5 = 757.5 → 900.

## zero-min-width
Sözleşme örneği 2, katsayı 5.08, en küçük 0. M 333 × 5.08 = 1691.64 → 1691.64. D 3 × 5.08 = 15.24 → 15.24.

## fractional-factor
Katsayı 6.35, en küçük 1100. 50 × 6.35 = 317.5 → 1100. 200 × 6.35 = 1270 → 1270.
173 × 6.35 = 1038 + 60.55 = 1098.55 → 1100. 174 × 6.35 = 1044 + 60.9 = 1104.9 → 1104.9.

## min-width-equality
Katsayı 7.5, en küçük 1125. 150 × 7.5 = 1125 → 1125 (eşit). 149 × 7.5 = 1117.5 → 1125. 151 × 7.5 = 1132.5 →
1132.5.

## occupant-load-integer
Katsayı 7.5, en küçük 0. `120.0` → 900, 900. `7.00000000` → 52.5, 52.5. `0010` → 75, 75.
`12.5` ve `120.00000001` tam sayı değil → INVALID_INPUT.

## occupant-load-zero
Katsayı 7.5, en küçük 0. `0` → 0, 0. `1` → 7.5, 7.5. `-1` → INVALID_INPUT.

## factor-positive
Katsayı 0.00000001, en küçük 0. 1 → 0.00000001. 100000000 → 1. 0 → 0. 123456789 → 1.23456789.
Katsayı `0`, `-0` → INVALID_INPUT; satırsız tabloda `-7.5` → INVALID_INPUT.

## min-width-nonnegative
En küçük `0` (zero-min-width) ve `-0.0` (negative-zero) geçerli. `-0.00000001` ve satırsız tabloda `-1` →
INVALID_INPUT.

## integer-digits-max
Katsayı 3·10^11 (`300000000000`), en küçük 900: yük 3·10^20 → 9·10^31 = `9` + 31 sıfır (32 basamak) → egress aynı.
Yük 0 → 0 → 900.
Katsayı 1, en küçük 8·10^31 (`8` + 31 sıfır, 32 basamak): yük 1 → 1 → 8·10^31. Yük N (32 dokuz) → N → N
(N > 8·10^31).
Yük 3·10^20 × katsayı 4·10^11 = 1.2·10^32 (33 basamak) → INVALID_INPUT. Yük hücresi 10^32 (33 basamak) → desen dışı.

## fraction-digits-max
Katsayı 2.54000001, en küçük 0. 3 → 7.62000003. 100 → 254.000001 (sondaki iki sıfır atılır). 0 → 0.
Katsayı `7.500000001`, en küçük `900.000000001`, yük `100.000000000` → INVALID_INPUT.

## no-rows
Sözleşme örneği 3: columns yuk, rows [] (7.5, 900) → yuk, computed_width_mm, egress_width_mm; rows [].
Satırsız tabloda katsayı `-7.5` ya da en küçük `-1` → INVALID_INPUT.

## shortest-form
Katsayı `7.50`, en küçük `0900.00` (= 900). 100 → 750 → `900`. 101 → 757.5 → `900`. 122 → 915.00 → `915` → `915`.
2 → 15.00 → `15` → `900`.
small-widths: katsayı `0.25`, en küçük `0.50`. 1 → 0.25 → `0.5`. 2 → 0.5 → `0.5` (eşit). 3 → 0.75 → 0.75.
0 → 0 → `0.5`.

## negative-zero
Katsayı 7.5, en küçük `-0.0`. `-0` → 0 → max(0, 0) = `0`. `-0.0` → `0`, `0`. 4 → 30 → 30.

## equal-decimal-forms
Katsayı `07.500` = 7.5, en küçük `0900` = 900. `0100` → 750 → 900. `100.000` → 750 → 900. `000` → 0 → 900.
`0130` → 975 → 975.

## column-name-matching
Sütunlar Yuk, `yuk `, `" "`, yuk; `occupant_load_column` `" "`; katsayı 7.5, en küçük 0. Satır 1, 2, 40, 3 →
40 × 7.5 = 300 → 300. Tablo yalnız `yuk` iken `yuk ` → INVALID_INPUT.

## unchecked-columns
Sütunlar id, not, yuk; katsayı 7.5, en küçük 900. K1 (boş not) 100 → 750 → 900; K1 (abc) 100 → 750 → 900;
boş id (`1,5` not) 3 → 22.5 → 900.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CK = ["computed_width_mm", "egress_width_mm"]
N = "9" * 32


def EG(satirlar, katsayi="7.5", en_kucuk="900", sutunlar=("cikis", "yuk"), yuk="yuk"):
    return {"table": T(list(sutunlar), satirlar), "occupant_load_column": yuk, "width_per_person_mm": katsayi,
            "min_width_mm": en_kucuk}


def YUKLER(*yukler):
    return [[f"C{i}", y] for i, y in enumerate(yukler, 1)]


def GECERLI(id_, case, covers, oracle, yukler, sonuclar, katsayi, en_kucuk):
    satirlar = YUKLER(*yukler)
    return {"id": id_, "case": case, "covers": covers, "oracle": oracle, "input": EG(satirlar, katsayi, en_kucuk),
            "expected": SONUC(["cikis", "yuk"] + CK, EK(satirlar, sonuclar))}


def GECERSIZ(id_, girdi, covers=()):
    return {"id": id_, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


ORNEK1 = [["K1", "100"], ["K2", "250"], ["K3", "0"], ["K4", "120.0"], ["K5", "101"]]
ORNEK2 = [["M", "333", ""], ["D", "3", "x"]]
AD_SUTUN = ["Yuk", "yuk ", " ", "yuk"]
AD_SATIR = [["1", "2", "40", "3"]]
SERBEST = ["id", "not", "yuk"]
SERBEST_SATIR = [["K1", "", "100"], ["K1", "abc", "100"], ["", "1,5", "3"]]
UC_YUZ = "3" + "0" * 20

VEKTORLER = [
    {"id": "mixed-components", "case": "typical", "covers": ["min-width-equality", "mixed-components"],
     "oracle": "mixed-components", "input": EG(ORNEK1),
     "expected": SONUC(["cikis", "yuk"] + CK, EK(ORNEK1, [["750", "900"], ["1875", "1875"], ["0", "900"],
                                                         ["900", "900"], ["757.5", "900"]]))},
    {"id": "zero-min-width", "case": "typical", "covers": ["unchecked-columns", "zero-min-width"],
     "oracle": "zero-min-width", "input": EG(ORNEK2, "5.08", "0", ["id", "n", "not"], "n"),
     "expected": SONUC(["id", "n", "not"] + CK, EK(ORNEK2, [["1691.64", "1691.64"], ["15.24", "15.24"]]))},
    GECERLI("fractional-factor", "typical", ["fractional-factor"], "fractional-factor", ["50", "200", "173", "174"],
            [["317.5", "1100"], ["1270", "1270"], ["1098.55", "1100"], ["1104.9", "1104.9"]], "6.35", "1100"),
    # sınırlar
    GECERLI("min-width-equality", "boundary", ["min-width-equality"], "min-width-equality", ["150", "149", "151"],
            [["1125", "1125"], ["1117.5", "1125"], ["1132.5", "1132.5"]], "7.5", "1125"),
    GECERLI("load-integer-forms", "boundary", ["equal-decimal-forms", "occupant-load-integer"],
            "occupant-load-integer", ["120.0", "7.00000000", "0010"],
            [["900", "900"], ["52.5", "52.5"], ["75", "75"]], "7.5", "0"),
    GECERSIZ("load-fractional", EG(YUKLER("100", "12.5")), ["occupant-load-integer"]),
    GECERSIZ("load-almost-integer", EG(YUKLER("120.00000001")), ["occupant-load-integer"]),
    GECERLI("load-zero", "boundary", ["min-width-nonnegative", "occupant-load-zero"], "occupant-load-zero",
            ["0", "1"], [["0", "0"], ["7.5", "7.5"]], "7.5", "0"),
    GECERSIZ("load-negative", EG(YUKLER("-1")), ["occupant-load-zero"]),
    GECERLI("factor-tiny", "boundary", ["factor-positive"], "factor-positive", ["1", "100000000", "0", "123456789"],
            [["0.00000001", "0.00000001"], ["1", "1"], ["0", "0"], ["1.23456789", "1.23456789"]], "0.00000001", "0"),
    GECERSIZ("factor-zero", EG(YUKLER("100"), "0"), ["factor-positive"]),
    GECERSIZ("factor-negative-zero", EG(YUKLER("100"), "-0"), ["factor-positive"]),
    GECERSIZ("min-width-negative", EG(YUKLER("100"), "7.5", "-0.00000001"), ["min-width-nonnegative"]),
    GECERLI("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max", [UC_YUZ, "0"],
            [["9" + "0" * 31, "9" + "0" * 31], ["0", "900"]], "300000000000", "900"),
    GECERLI("integer-digits-max-min-width", "boundary", ["integer-digits-max"], "integer-digits-max", ["1", N],
            [["1", "8" + "0" * 31], [N, N]], "1", "8" + "0" * 31),
    GECERSIZ("integer-digits-over-product", EG(YUKLER(UC_YUZ), "400000000000"), ["integer-digits-max"]),
    GECERSIZ("integer-digits-over-cell", EG(YUKLER("1" + "0" * 32), "1", "0"), ["integer-digits-max"]),
    GECERLI("fraction-digits-max", "boundary", ["fraction-digits-max"], "fraction-digits-max", ["3", "100", "0"],
            [["7.62000003", "7.62000003"], ["254.000001", "254.000001"], ["0", "0"]], "2.54000001", "0"),
    GECERSIZ("fraction-digits-over-factor", EG(YUKLER("100"), "7.500000001"), ["fraction-digits-max"]),
    GECERSIZ("fraction-digits-over-min-width", EG(YUKLER("100"), "7.5", "900.000000001"), ["fraction-digits-max"]),
    GECERSIZ("fraction-digits-over-load", EG(YUKLER("100.000000000")), ["fraction-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": EG([], "7.5", "900", ["yuk"]), "expected": SONUC(["yuk"] + CK, [])},
    GECERSIZ("no-rows-factor-negative", EG([], "-7.5", "900", ["yuk"]), ["factor-positive", "no-rows"]),
    GECERSIZ("no-rows-min-width-negative", EG([], "7.5", "-1", ["yuk"]), ["min-width-nonnegative", "no-rows"]),
    # uçlar
    GECERLI("shortest-form", "edge", ["shortest-form"], "shortest-form", ["100", "101", "122", "2"],
            [["750", "900"], ["757.5", "900"], ["915", "915"], ["15", "900"]], "7.50", "0900.00"),
    GECERLI("small-widths", "edge", ["min-width-equality", "shortest-form"], "shortest-form", ["1", "2", "3", "0"],
            [["0.25", "0.5"], ["0.5", "0.5"], ["0.75", "0.75"], ["0", "0.5"]], "0.25", "0.50"),
    GECERLI("negative-zero", "edge", ["min-width-nonnegative", "negative-zero", "occupant-load-zero"],
            "negative-zero", ["-0", "-0.0", "4"], [["0", "0"], ["0", "0"], ["30", "30"]], "7.5", "-0.0"),
    GECERLI("equal-decimal-forms", "edge", ["equal-decimal-forms"], "equal-decimal-forms",
            ["0100", "100.000", "000", "0130"], [["750", "900"], ["750", "900"], ["0", "900"], ["975", "975"]],
            "07.500", "0900"),
    {"id": "column-name-matching", "case": "edge", "covers": ["column-name-matching"],
     "oracle": "column-name-matching", "input": EG(AD_SATIR, "7.5", "0", AD_SUTUN, " "),
     "expected": SONUC(AD_SUTUN + CK, EK(AD_SATIR, [["300", "300"]]))},
    GECERSIZ("column-name-trailing-space", EG([["100"]], "7.5", "900", ["yuk"], "yuk "), ["column-name-matching"]),
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": EG(SERBEST_SATIR, "7.5", "900", SERBEST),
     "expected": SONUC(SERBEST + CK, EK(SERBEST_SATIR, [["750", "900"], ["750", "900"], ["22.5", "900"]]))},
    # biçim, önkoşullar ve şema
    GECERSIZ("load-empty", EG(YUKLER("100", ""))),
    GECERSIZ("load-leading-space", EG(YUKLER(" 100"))),
    GECERSIZ("load-trailing-newline", EG(YUKLER("100\n"))),
    GECERSIZ("bad-cell-after-valid-rows", EG(YUKLER("100", "250", "1,5"))),
    GECERSIZ("factor-json-number", {**EG(YUKLER("100")), "width_per_person_mm": 7.5}),
    GECERSIZ("output-name-exists", EG([["K1", "100", "1"]], sutunlar=["cikis", "yuk", "egress_width_mm"])),
    GECERSIZ("row-width", EG([["K1", "100"], ["K2", "100", "x"]])),
    GECERSIZ("extra-field", {**EG(YUKLER("100")), "area_per_person": "1"}),
    GECERSIZ("missing-min-width", {k: v for k, v in EG(YUKLER("100")).items() if k != "min_width_mm"}),
]
