from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "number-base-convert"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert a non-negative integer in a column of the shared table from one base between 2 and 36 to "
            "another and append it, lowercase and without leading zeros, as a new column.")
GOVDE = (
    "Her satırda `value_column` hücresindeki negatif olmayan tam sayıyı `from_base` tabanından `to_base` "
    "tabanına çevirir ve `result_column` adıyla tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası "
    "değişmez. Kaynak: konumsal sayı sistemi.\n\n"
    "Girdi: `table`, `value_column`, `from_base` (2–36), `to_base` (2–36) ve `result_column`; beşi de zorunlu, "
    "başka alan yok. Tabanlar JSON tam sayısıdır (`\"16\"`, `16.0`, `true` geçersiz); iki taban eşit olabilir.\n\n"
    "- Rakam alfabesi `0123456789abcdefghijklmnopqrstuvwxyz`; girdi büyük ya da küçük harf olabilir (`FF` = "
    "`ff`), her rakam `from_base`'den küçük olmalıdır. Hücre 1–128 karakterdir; işaret, önek (`0x`, `0b`), "
    "boşluk, nokta, alt çizgi yok.\n"
    "- Çıktı küçük harfle, öncü sıfırsız yazılır; sıfır `0` yazılır (`000` → `0`). Eşit tabanda da çıktı "
    "normalleştirilir (`00FF`, 16 → 16 → `ff`).\n\n"
    "Önkoşullar: `value_column` tabloda vardır; `result_column` tabloda yoktur. Sütun adları harf duyarlı, "
    "kırpmasız birebir karşılaştırılır. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adı "
    "eklenir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
TABAN = {"type": "integer", "minimum": 2, "maximum": 36}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "value_column", "from_base", "to_base", "result_column"],
    "description": "Tablo, çevrilecek değer sütunu, kaynak ve hedef taban (2–36) ve eklenecek sonuç sütunu.",
    "properties": {"table": TABLO, "value_column": SUTUN_ADI, "from_base": TABAN, "to_base": TABAN,
                   "result_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["decimal-to-other", "equal-bases", "other-to-decimal", "other-to-other"]
SINIRLAR = ["base-range", "cell-length", "digit-range", "no-rows"]
UCLAR = ["large-value", "leading-zeros", "mixed-case", "names-exact", "unselected-untouched", "zero"]
KAPSAM = {
    "decimal-to-other": "10 tabanından 16, 2 ve 36 tabanına (sözleşme örneği).",
    "equal-bases": "Eşit tabanda yalnız normalleştirme: öncü sıfır atılır, harf küçülür.",
    "other-to-decimal": "2 ve 36 tabanından 10 tabanına (sözleşme örnekleri `1011`, `11111111`, `zz`).",
    "other-to-other": "10 dışı iki taban arasında: 16 → 2, 8 → 16, 3 → 7.",
    "base-range": "Taban 2 ve 36 geçerli; 1 ve 37, `\"16\"`, `true` INVALID_INPUT.",
    "cell-length": "1 ve 128 karakterlik hücre geçerli; 129 karakter ve boş hücre INVALID_INPUT.",
    "digit-range": "Tabandan bir küçük rakam (`f` 16'da, `1` 2'de) geçerli; `2` 2'de, `g` 16'da INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; aralık dışı taban yine INVALID_INPUT.",
    "large-value": "2^64 − 1, 2^64, 2^127 ve 128 haneli değerler kesin çevrilir.",
    "leading-zeros": "Öncü sıfırlar çıktıda yazılmaz (`0010` → `2`, `00FF` → `ff`).",
    "mixed-case": "Büyük ve karışık harf (`FF`, `Ff`, `ZZZ`) küçük harfle aynı değerdir.",
    "names-exact": "Ad harf duyarlı: tablo [V, v] iken `v` seçilir; tablo [V] iken `v` INVALID_INPUT.",
    "unselected-untouched": "Seçilmeyen sütunlardaki `-5`, `0x1f`, boş hücreler denetlenmez, aynen kalır.",
    "zero": "Sıfır ve yalnız sıfırlardan oluşan hücre `0` yazılır.",
}
ORNEK_GECERLI = "ornek-decimal-to-hex"
ORNEK_GECERSIZ = "digit-over-base-two"
OGRETI = ("Hücre kaynak tabanda bir doğal sayı olarak okunur, değeri hedef tabanda yeniden yazılır. Çıktı her "
          "zaman kanoniktir: küçük harf, öncü sıfırsız, sıfır için `0`. Rakam alfabesi yalnız ASCII `0-9a-z`'dir; "
          "tabandan büyük ya da alfabe dışı tek bir karakter bütün girdiyi geçersiz kılar.")
KAYNAK = ("Konumsal gösterim: n = Σ d_i · b^i. Beklenen değerler beceri koşusundan önce elle hesaplandı: kaynak "
          "tabandan basamak açılımıyla onluğa, onluktan hedef tabana ardışık bölmeyle ya da 2'nin kuvveti olan "
          "tabanlarda 4'lü / 3'lü bit gruplarıyla. 2^64 = 18446744073709551616 ve 2^127 = "
          "170141183460469231731687303715884105728 bilinen değerlerdir. Yalnız aritmetik denetimi için ayrı bir "
          "karalama betiğinde bağımsız hesap yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: kaynak tabandaki her rakam değeriyle (a = 10, …, z = 35) taban kuvvetiyle çarpılıp toplandı;
hedef tabana ardışık bölmeyle, 2 / 8 / 16 arasında bit gruplarıyla geçildi. Çıktı küçük harf, öncü sıfırsız.

Varsayımlar (sözleşme açıkça söylemiyor):
- Ortak tablo metnindeki ondalık metin deseni bu becerinin değer hücresine uygulanmaz; değer hücresi yalnız
  rakam alfabesi ve `from_base` kuralıyla denetlenir (`ff` geçerli).
- "Büyük harf" yalnız ASCII `A-Z`'dir: Kelvin işareti `K` (U+212A) küçük harfe çevrilince `k` olsa da alfabe
  dışıdır, geçersizdir. Arap-Hint rakamları da alfabe dışıdır.
- `0x1f` yalnız `from_base` < 34 iken (x = 33) geçersiz olarak sınandı; 34–36 tabanında `x` geçerli bir rakam
  olduğundan önek kuralı orada sınanmadı.
- `16.0` taban değeri JCS (RFC 8785) yazımında `16` olduğundan vektör olarak konmadı.

## decimal-to-other
Sözleşme örneği, 10 → 16: 255 = 15·16 + 15 → ff; 0 → 0; 10 → a; 4095 = 16^3 − 1 → fff.
10 → 2: 5 → 101; 255 → 11111111; 1024 = 2^10 → 10000000000; 1 → 1.
10 → 36: 1295 = 35·36 + 35 → zz; 36 → 10; 46655 = 36^3 − 1 → zzz; 35 → z.

## equal-bases
16 → 16: 00FF → ff; Ab → ab; 0 → 0; 10 → 10. 2 → 2: 0101 → 101; 1 → 1.

## other-to-decimal
2 → 10 (sözleşme): 1011 = 8 + 2 + 1 → 11; 11111111 = 2^8 − 1 → 255; 1 → 1; 10000000000 = 2^10 → 1024.
36 → 10: zz = 35·36 + 35 → 1295 (sözleşme); 10 → 36; z → 35; 100 = 36^2 → 1296; ZZZ = 36^3 − 1 → 46655.

## other-to-other
16 → 2: ff → 1111 1111 → 11111111; a5 → 1010 0101 → 10100101; 1 → 1; 10 = 16 → 10000.
8 → 16: 777 = 511 = 1 1111 1111 → 1ff; 10 = 8 → 8; 17 = 15 → f; 100 = 64 → 40.
3 → 7: 210 = 2·9 + 1·3 = 21 = 3·7 → 30; 2 → 2; 10 = 3 → 3; 1000 = 27 = 3·7 + 6 → 36; 22 = 8 = 7 + 1 → 11.

## base-range
2 → 2 (en küçük taban): 0101 → 101; 1 → 1. 36 → 10 ve 10 → 36 (en büyük taban): other-to-decimal ve
decimal-to-other. Taban 1 ve 37, `"16"`, `true` → INVALID_INPUT.

## cell-length
2 → 16: `1` ve 127 sıfır (128 karakter) = 2^127 = 2^(4·31 + 3) → `8` ve 31 sıfır; 128 sıfır → 0; 128 bir =
2^128 − 1 → 32 tane `f`. 10 → 2: 127 sıfır ve `1` → 1; `1` → 1. 129 karakter ve boş hücre → INVALID_INPUT.

## digit-range
16 → 10: f → 15; F → 15; 9 → 9; 10 → 16. 2'de `102`, 16'da `g` → INVALID_INPUT.

## no-rows
columns [v], rows [], 2 → 36 → columns [v, r], rows []. Satırsızken `from_base` 37 → INVALID_INPUT.

## large-value
10 → 16: 18446744073709551615 = 2^64 − 1 → 16 tane `f`; 18446744073709551616 = 2^64 → `1` ve 16 sıfır;
170141183460469231731687303715884105728 = 2^127 → `8` ve 31 sıfır.
16 → 2: 128 tane `f` = 2^512 − 1 → 512 tane `1`.

## leading-zeros
16 → 16: 00FF → ff. 2 → 2: 0101 → 101. 10 → 2: 127 sıfır ve `1` → 1. 16 → 2: 000 → 0.

## mixed-case
16 → 10: F → 15. 36 → 10: ZZZ → 46655. 36 → 10: z ve Z → 35. 16 → 16: Ab → ab.

## names-exact
Tablo [V, v], `value_column` v, 16 → 10, `result_column` R: v = 10 → 16; V (ff) dokunulmaz.
Tablo [V] iken `value_column` v → INVALID_INPUT.

## unselected-untouched
Tablo [id, v, not], 36 → 10: z → 35, Z → 35; `id` (boş, `x y`) ve `not` (`-5`, `0x1f`) aynen.

## zero
16 → 2: 0 → 0; 000 → 0; 00000 → 0. 10 → 16: 0 → 0 (sözleşme örneği).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
NB = lambda tablo, kaynak, hedef, deger="v", sonuc="r": {  # noqa: E731
    "table": tablo, "value_column": deger, "from_base": kaynak, "to_base": hedef, "result_column": sonuc}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
V = ["v"]
VR = ["v", "r"]
TEK = lambda degerler: [[d] for d in degerler]  # noqa: E731
CIFT = lambda degerler, sonuclar: [[d, s] for d, s in zip(degerler, sonuclar)]  # noqa: E731
GECERLI_TEK = T(V, [["ff"]])
UZUN_IKI = ["1" + "0" * 127, "0" * 128, "1" * 128]
UZUN_ON = ["0" * 127 + "1", "1"]
BUYUK_ON = ["18446744073709551615", "18446744073709551616", "170141183460469231731687303715884105728"]
VEKTORLER = [
    {"id": "ornek-decimal-to-hex", "case": "typical", "covers": ["decimal-to-other", "zero"],
     "oracle": "decimal-to-other",
     "input": NB(T(V, TEK(["255", "0", "10", "4095"])), 10, 16, "v", "hex"),
     "expected": SONUC(["v", "hex"], CIFT(["255", "0", "10", "4095"], ["ff", "0", "a", "fff"]))},
    {"id": "decimal-to-binary", "case": "typical", "covers": ["base-range", "decimal-to-other"],
     "oracle": "decimal-to-other",
     "input": NB(T(V, TEK(["5", "255", "1024", "1"])), 10, 2),
     "expected": SONUC(VR, CIFT(["5", "255", "1024", "1"], ["101", "11111111", "10000000000", "1"]))},
    {"id": "decimal-to-base36", "case": "typical", "covers": ["base-range", "decimal-to-other"],
     "oracle": "decimal-to-other",
     "input": NB(T(V, TEK(["1295", "36", "46655", "35"])), 10, 36),
     "expected": SONUC(VR, CIFT(["1295", "36", "46655", "35"], ["zz", "10", "zzz", "z"]))},
    {"id": "binary-to-decimal", "case": "typical", "covers": ["base-range", "other-to-decimal"],
     "oracle": "other-to-decimal",
     "input": NB(T(V, TEK(["1011", "11111111", "1", "10000000000"])), 2, 10),
     "expected": SONUC(VR, CIFT(["1011", "11111111", "1", "10000000000"], ["11", "255", "1", "1024"]))},
    {"id": "base36-to-decimal", "case": "typical", "covers": ["base-range", "mixed-case", "other-to-decimal"],
     "oracle": "other-to-decimal",
     "input": NB(T(V, TEK(["zz", "10", "z", "100", "ZZZ"])), 36, 10),
     "expected": SONUC(VR, CIFT(["zz", "10", "z", "100", "ZZZ"], ["1295", "36", "35", "1296", "46655"]))},
    {"id": "hex-to-binary", "case": "typical", "covers": ["other-to-other"], "oracle": "other-to-other",
     "input": NB(T(V, TEK(["ff", "a5", "1", "10"])), 16, 2),
     "expected": SONUC(VR, CIFT(["ff", "a5", "1", "10"], ["11111111", "10100101", "1", "10000"]))},
    {"id": "octal-to-hex", "case": "typical", "covers": ["other-to-other"], "oracle": "other-to-other",
     "input": NB(T(V, TEK(["777", "10", "17", "100"])), 8, 16),
     "expected": SONUC(VR, CIFT(["777", "10", "17", "100"], ["1ff", "8", "f", "40"]))},
    {"id": "base3-to-base7", "case": "typical", "covers": ["other-to-other"], "oracle": "other-to-other",
     "input": NB(T(V, TEK(["210", "2", "10", "1000", "22"])), 3, 7),
     "expected": SONUC(VR, CIFT(["210", "2", "10", "1000", "22"], ["30", "2", "3", "36", "11"]))},
    {"id": "equal-bases-hex", "case": "typical", "covers": ["equal-bases", "leading-zeros", "mixed-case"],
     "oracle": "equal-bases",
     "input": NB(T(V, TEK(["00FF", "Ab", "0", "10"])), 16, 16),
     "expected": SONUC(VR, CIFT(["00FF", "Ab", "0", "10"], ["ff", "ab", "0", "10"]))},
    # sınırlar
    {"id": "base-two-equal", "case": "boundary", "covers": ["base-range", "equal-bases", "leading-zeros"],
     "oracle": "base-range",
     "input": NB(T(V, TEK(["0101", "1"])), 2, 2), "expected": SONUC(VR, CIFT(["0101", "1"], ["101", "1"]))},
    {"id": "from-base-one", "case": "invalid", "covers": ["base-range"], "oracle": "sozlesme",
     "input": NB(T(V, TEK(["0"])), 1, 10)},
    {"id": "from-base-37", "case": "invalid", "covers": ["base-range"], "oracle": "sozlesme",
     "input": NB(GECERLI_TEK, 37, 10)},
    {"id": "to-base-37", "case": "invalid", "covers": ["base-range"], "oracle": "sozlesme",
     "input": NB(GECERLI_TEK, 16, 37)},
    {"id": "from-base-string", "case": "invalid", "covers": ["base-range"], "oracle": "sozlesme",
     "input": NB(GECERLI_TEK, "16", 10)},
    {"id": "to-base-boolean", "case": "invalid", "covers": ["base-range"], "oracle": "sozlesme",
     "input": NB(GECERLI_TEK, 16, True)},
    {"id": "digit-range", "case": "boundary", "covers": ["digit-range", "mixed-case"], "oracle": "digit-range",
     "input": NB(T(V, TEK(["f", "F", "9", "10"])), 16, 10),
     "expected": SONUC(VR, CIFT(["f", "F", "9", "10"], ["15", "15", "9", "16"]))},
    {"id": "digit-over-base-two", "case": "invalid", "covers": ["digit-range"], "oracle": "sozlesme",
     "input": NB(T(V, TEK(["101", "102"])), 2, 10)},
    {"id": "digit-over-base-sixteen", "case": "invalid", "covers": ["digit-range"], "oracle": "sozlesme",
     "input": NB(T(V, TEK(["g"])), 16, 10)},
    {"id": "cell-length-max", "case": "boundary", "covers": ["cell-length", "large-value", "zero"],
     "oracle": "cell-length",
     "input": NB(T(V, TEK(UZUN_IKI)), 2, 16),
     "expected": SONUC(VR, CIFT(UZUN_IKI, ["8" + "0" * 31, "0", "f" * 32]))},
    {"id": "cell-length-max-decimal", "case": "boundary", "covers": ["cell-length", "leading-zeros"],
     "oracle": "cell-length",
     "input": NB(T(V, TEK(UZUN_ON)), 10, 2), "expected": SONUC(VR, CIFT(UZUN_ON, ["1", "1"]))},
    {"id": "cell-length-over", "case": "invalid", "covers": ["cell-length"], "oracle": "sozlesme",
     "input": NB(T(V, TEK(["1" * 129])), 2, 16)},
    {"id": "cell-empty", "case": "invalid", "covers": ["cell-length"], "oracle": "sozlesme",
     "input": NB(T(V, TEK(["1", ""])), 10, 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": NB(T(V, []), 2, 36), "expected": SONUC(VR, [])},
    {"id": "no-rows-bad-base", "case": "invalid", "covers": ["base-range", "no-rows"], "oracle": "sozlesme",
     "input": NB(T(V, []), 37, 10)},
    # uçlar
    {"id": "large-value", "case": "edge", "covers": ["large-value"], "oracle": "large-value",
     "input": NB(T(V, TEK(BUYUK_ON)), 10, 16),
     "expected": SONUC(VR, CIFT(BUYUK_ON, ["f" * 16, "1" + "0" * 16, "8" + "0" * 31]))},
    {"id": "large-value-hex-to-binary", "case": "edge", "covers": ["cell-length", "large-value"],
     "oracle": "large-value",
     "input": NB(T(V, TEK(["f" * 128])), 16, 2), "expected": SONUC(VR, CIFT(["f" * 128], ["1" * 512]))},
    {"id": "zero", "case": "edge", "covers": ["leading-zeros", "zero"], "oracle": "zero",
     "input": NB(T(V, TEK(["0", "000", "00000"])), 16, 2),
     "expected": SONUC(VR, CIFT(["0", "000", "00000"], ["0", "0", "0"]))},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": NB(T(["V", "v"], [["ff", "10"]]), 16, 10, "v", "R"),
     "expected": SONUC(["V", "v", "R"], [["ff", "10", "16"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["names-exact"], "oracle": "sozlesme",
     "input": NB(T(["V"], [["ff"]]), 16, 10, "v")},
    {"id": "unselected-untouched", "case": "edge", "covers": ["mixed-case", "unselected-untouched"],
     "oracle": "unselected-untouched",
     "input": NB(T(["id", "v", "not"], [["", "z", "-5"], ["x y", "Z", "0x1f"]]), 36, 10),
     "expected": SONUC(["id", "v", "not", "r"], [["", "z", "-5", "35"], ["x y", "Z", "0x1f", "35"]])},
    # önkoşullar ve şema
    {"id": "cell-negative", "case": "invalid", "oracle": "sozlesme", "input": NB(T(V, TEK(["-5"])), 10, 2)},
    {"id": "cell-prefix-0x", "case": "invalid", "oracle": "sozlesme", "input": NB(T(V, TEK(["0x1f"])), 16, 10)},
    {"id": "cell-space", "case": "invalid", "oracle": "sozlesme", "input": NB(T(V, TEK([" ff"])), 16, 10)},
    {"id": "cell-dot", "case": "invalid", "oracle": "sozlesme", "input": NB(T(V, TEK(["1.5"])), 10, 2)},
    {"id": "cell-underscore", "case": "invalid", "oracle": "sozlesme", "input": NB(T(V, TEK(["1_000"])), 10, 2)},
    {"id": "cell-kelvin-sign", "case": "invalid", "oracle": "sozlesme",
     "input": NB(T(V, TEK(["\u212a"])), 36, 10)},
    {"id": "one-bad-cell", "case": "invalid", "oracle": "sozlesme",
     "input": NB(T(V, TEK(["ff", "fg"])), 16, 10)},
    {"id": "result-exists", "case": "invalid", "oracle": "sozlesme",
     "input": NB(T(["v", "r"], [["ff", "x"]]), 16, 10)},
    {"id": "missing-to-base", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GECERLI_TEK, "value_column": "v", "from_base": 16, "result_column": "r"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**NB(GECERLI_TEK, 16, 10), "uppercase": True}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": NB(T(["v", "b"], [["ff", "x"], ["1"]]), 16, 10)},
]
