from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "smd-code"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Decode SMD resistor markings (3 digit, 4 digit, R notation and EIA-96) into exact ohms and append the "
            "value as a new column of the shared table. Use it for reading chip resistor labels.")
GOVDE = (
    "Her satırda `code_column` hücresindeki SMD direnç işaret kodunu ohm değerine çevirir ve değeri "
    "`output_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kod türü parametreyle "
    "seçilmez; biçimden, sırayla ilk eşleşen kuralla belirlenir.\n\n"
    "Girdi: `table`, `code_column`, `output_column`; üçü de zorunlu, başka alan yok. `code_column` tabloda vardır; "
    "`output_column` tabloda yoktur.\n\n"
    "1. EIA-96: tam 3 karakter, iki ASCII rakam + `Z Y R X S A B H C D E F` harflerinden biri; k = 01–96 olmalı, "
    "değilse geçersiz (başka biçime düşülmez). ohm = E96 tablo değeri(k) × harf çarpanı (Z 0.001; Y, R 0.01; X, S "
    "0.1; A 1; B, H 10; C 100; D 1000; E 10000; F 100000).\n"
    "2. R gösterimi: 3 ya da 4 karakter, tam bir `R`, geri kalanı rakam; `R` ondalık noktadır (`4R7` = 4.7, `R47` = "
    "0.47). 3 karakterli ve `R` ile biten kod kural 1'e gider (`47R` = 3.01).\n"
    "3. 3 haneli `abc`: (10a + b) × 10^c. 4. 4 haneli `abcd`: (100a + 10b + c) × 10^d. c ve d 0–9 düz on üssüdür; "
    "öndeki sıfır geçerlidir.\n"
    "5. Başka her şey geçersizdir: boş, boşluklu, küçük harf, tabloda olmayan harf, iki `R`, 1, 2 ya da 5+ karakter, "
    "işaretler.\n\n"
    "Hesap kesin ondalıktır, yuvarlama yoktur (0 – 999000000000, en çok 3 kesir basamağı). Yazım en kısa ondalık "
    "biçimdir: sondaki kesir sıfırları ve boş nokta atılır, sıfır `0` yazılır; birim, önek, üs yok.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; ad eşleşmesi birebirdir (yalnız boşluklu ad geçerlidir). Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "code_column", "output_column"],
    "description": "Tablo, SMD kod sütununun adı ve ohm değeri için yeni sütun adı.",
    "properties": {"table": TABLO, "code_column": SUTUN_ADI, "output_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["eia96", "four-digit", "r-notation", "three-digit"]
SINIRLAR = ["code-length", "eia96-index-range", "no-rows", "value-range"]
UCLAR = ["eia96-table", "exact-names", "exact-spelling", "high-exponents", "leading-zeros", "letter-multipliers",
         "r-ending-three-is-eia96", "r-positions"]
KAPSAM = {
    "eia96": "EIA-96: iki rakamlı k + çarpan harfi, ohm = E96(k) × çarpan.",
    "r-notation": "R gösterimi: `R` ondalık nokta yerinde, 3 ya da 4 karakter.",
    "three-digit": "3 haneli: iki anlamlı rakam × 10^üçüncü rakam.",
    "four-digit": "4 haneli: üç anlamlı rakam × 10^dördüncü rakam.",
    "eia96-index-range": "k = 01 ve 96 geçerli; `00A`, `00R` ve `97A` INVALID_INPUT (R gösterimine düşülmez).",
    "code-length": "3 ve 4 karakter geçerli; 1 (`R`), 2 (`47`) ve 5 (`47000`) karakter INVALID_INPUT.",
    "value-range": "En büyük `999000000000` (`9999`), en küçük sıfır olmayan `0.001` (`R001`); sıfır değerli "
                   "kodlar (`000`, `0000`, `0R0`, `R00`, `009`) `0` yazılır.",
    "no-rows": "Satırsız tablo: yalnız çıkış sütun adı eklenir; sütun koşulları yine denetlenir.",
    "r-ending-three-is-eia96": "3 karakterli ve `R` ile biten kod EIA-96'dır (`47R` = 3.01, `10R` = 1.24); "
                               "`99R` R gösterimine düşmez, INVALID_INPUT.",
    "r-positions": "`R` başta, ortada ya da 4 karakterli kodun sonunda; sondaki kesir sıfırları atılır.",
    "leading-zeros": "Öndeki sıfırlar değeri değiştirmez (`010` = 1, `0100` = 10); `047` = 4 × 10^7.",
    "high-exponents": "Üs 8 ve 9 düz on üssüdür (`478` = 4700000000), özel anlam verilmez.",
    "letter-multipliers": "On iki çarpan harfinin hepsi aynı k ile (68 → 499).",
    "eia96-table": "E96 tablosunun 96 değeri `01A`–`96A` ile (çarpan 1).",
    "exact-names": "Çıkış adı yalnız harf büyüklüğüyle ayrı (`Kod`); adı geçmeyen sütunda boş hücre; yinelenen kod.",
    "exact-spelling": "Küçük harf, tabloda olmayan harf, iki `R`, baştaki/sondaki boşluk, nokta, boş hücre ve ASCII "
                      "olmayan rakam INVALID_INPUT.",
}
ORNEK_GECERLI = "three-digit"
ORNEK_GECERSIZ = "lowercase-r"
OGRETI = ("Kod türü biçimden okunur ve sıra önemlidir: önce EIA-96 (iki rakam + harf), sonra R gösterimi, sonra 3 "
          "ve 4 haneli kod. Bu yüzden `47R` 47 ohm değil, EIA-96 olarak 3.01 ohm'dur. Değer kesin hesaplanır, "
          "yuvarlanmaz ve sondaki kesir sıfırları atılarak yazılır. Tek bir okunamayan kod bütün girdiyi reddeder.")
KAYNAK = ("3 ve 4 haneli kod ile R gösterimi: anlamlı rakamlar + on üssü tanımı (MIL-PRF-55342 direnç gösterimi, "
          "ABD hükümeti belgesi, kamu malı). EIA-96 değerleri E96 serisidir: 100 × 10^((k − 1)/96), tam sayıya "
          "half_up; sözleşmedeki 96 değer bu formülle ayrı bir yüksek duyarlıklı ondalık hesapla karşılaştırıldı "
          "(beceri kodu değil). Harf çarpanları sözleşmenin normatif tablosundan. Beklenen değerler beceri "
          "koşusundan önce elle hesaplandı. Ortak `fabrika/tablo.py` gömülü.")

E96 = [100, 102, 105, 107, 110, 113, 115, 118, 121, 124, 127, 130, 133, 137, 140, 143, 147, 150, 154, 158, 162, 165,
       169, 174, 178, 182, 187, 191, 196, 200, 205, 210, 215, 221, 226, 232, 237, 243, 249, 255, 261, 267, 274, 280,
       287, 294, 301, 309, 316, 324, 332, 340, 348, 357, 365, 374, 383, 392, 402, 412, 422, 432, 442, 453, 464, 475,
       487, 499, 511, 523, 536, 549, 562, 576, 590, 604, 619, 634, 649, 665, 681, 698, 715, 732, 750, 768, 787, 806,
       825, 845, 866, 887, 909, 931, 953, 976]

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Biçim, sözleşmedeki sırayla ilk eşleşen kuraldan okunur; değer kesin ondalıktır ve en kısa
biçimde yazılır. Sütunlar aksi yazılmadıkça ref, kod; çıkış adı ohm.

Varsayımlar: yok; her beklenti sözleşmenin açık bir maddesine dayanır. E96 tablosu (96 değer) ayrıca
100 × 10^((k − 1)/96) half_up formülüyle 80 basamaklı ondalık hesapla denetlendi; fark yok.

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.
- Sözleşme ASCII olmayan rakamları açıkça dışarıda bırakıyor (`0`–`9` ASCII); tam genişlikli rakam bu maddeye
  dayanılarak sınandı, başka Unicode rakam türleri ayrıca sınanmadı.

## three-digit
472: 47 × 10^2 = 4700. 100: 10 × 1 = 10. 101: 10 × 10 = 100. 220: 22. 333: 33 × 1000 = 33000. 564: 56 × 10^4 = 560000.
105: 10 × 10^5 = 1000000. 222: 2200.

## four-digit
4702: 470 × 100 = 47000. 1000: 100. 1001: 1000. 4990: 499. 1002: 10000. 2203: 220 × 1000 = 220000.
1004: 100 × 10^4 = 1000000. 3320: 332.

## r-notation
4R7 = 4.7. R47 = 0.47. 1R0 = 1.0 → 1. 10R0 = 10.0 → 10. 470R = 470. 2R20 = 2.20 → 2.2. R220 = 0.220 → 0.22.
33R3 = 33.3.

## eia96
01C: 100 × 100 = 10000. 68X: 499 × 0.1 = 49.9. 30A: 200. 44B: 280 × 10 = 2800. 12H: 130 × 10 = 1300.
85D: 750 × 1000 = 750000. 23E: 169 × 10000 = 1690000. 50S: 324 × 0.1 = 32.4. 75Y: 590 × 0.01 = 5.90 → 5.9.

## eia96-index-range
01A: 100. 02A: 102. 95A: 953. 96A: 976. 01F: 100 × 100000 = 10000000. 96Z: 976 × 0.001 = 0.976.
`00A`, `00R` (k = 00; `R` ile bittiği için R gösterimine düşülmez), `97A` → INVALID_INPUT.

## code-length
`R` (1 karakter), `47` (2 karakter), `47000` (5 karakter), ikinci satırda → INVALID_INPUT.

## value-range
En büyük: 9999: 999 × 10^9 = 999000000000. 96F: 976 × 100000 = 97600000. 999: 99 × 10^9 = 99000000000.
999R: 999.
En küçük: R001 = 0.001. R010 = 0.010 → 0.01. 0R01 = 0.01. 01Z: 100 × 0.001 = 0.100 → 0.1.
Sıfır: 000 = 0 × 1 = 0. 0000 = 0. 0R0 = 0.0 → 0. R00 = 0.00 → 0. 009 = 0 × 10^9 = 0. 00R0 = 0.

## no-rows
columns [kod], rows [] → columns [kod, ohm], rows []. Satırsızken `code_column` tabloda yoksa INVALID_INPUT.

## r-ending-three-is-eia96
47R: k 47 → 301 × 0.01 = 3.01. 10R: 124 × 0.01 = 1.24. 01R: 100 × 0.01 = 1.00 → 1. 96R: 976 × 0.01 = 9.76.
47R0 (4 karakter, R gösterimi) = 47. 10R0 = 10. `99R` → INVALID_INPUT.

## r-positions
R47 = 0.47. 4R7 = 4.7. R005 = 0.005. 47R0 = 47. 470R = 470. 04R7 = 4.7. 4R70 = 4.70 → 4.7. 47R5 = 47.5. 1R5 = 1.5.

## leading-zeros
010: (0 + 1) × 10^0 = 1. 001: 0 × 10 = 0. 047: 4 × 10^7 = 40000000. 0100: 10 × 1 = 10. 0010: 1 × 1 = 1.
0471: 47 × 10 = 470. 0R47 = 0.47.

## high-exponents
478: 47 × 10^8 = 4700000000. 479: 47 × 10^9 = 47000000000. 108: 10 × 10^8 = 1000000000. 109: 10 × 10^9 =
10000000000. 4708: 470 × 10^8 = 47000000000. 4709: 470 × 10^9 = 470000000000. 1009: 100 × 10^9 = 100000000000.

## letter-multipliers
k 68 → 499: Z 0.499, Y 4.99, R 4.99, X 49.9, S 49.9, A 499, B 4990, H 4990, C 49900, D 499000, E 4990000,
F 49900000.

## eia96-table
01A … 96A → sözleşmenin E96 tablosundaki değerler (çarpan A = 1): 100, 102, 105, …, 953, 976.

## exact-names
Sütunlar kod, not; çıkış adı `Kod` (tablodaki `kod` değil). 472 iki satırda → 4700 ve 4700; 01C → 10000.
`not` hücreleri (boş dahil) aynen taşınır.

## exact-spelling
İkinci satır (ilk satır 472 geçerli): `4r7`, `01c`, `47G`, `4RR`, `R4R7`, ` 472`, `472 `, `4.7`, `""`,
`４７２` (tam genişlikli rakamlar) → hepsi INVALID_INPUT.

## Ad ve şema koşulları
`output_column` = `kod` (tabloda var), `code_column` tabloda yok, fazladan alan, eksik `output_column`, kısa satır →
INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def SM(tablo, kod="kod", cikis="ohm"):
    return {"table": tablo, "code_column": kod, "output_column": cikis}


def GECERLI(vid, case, covers, ciftler, oracle=None):
    girdi = [[f"R{i}", k] for i, (k, _) in enumerate(ciftler, 1)]
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle or covers[0],
            "input": SM(T(["ref", "kod"], girdi)),
            "expected": {"table": T(["ref", "kod", "ohm"], [g + [o] for g, (_, o) in zip(girdi, ciftler)])}}


def KOTU(vid, kod, covers):
    return {"id": vid, "case": "invalid", "covers": covers, "oracle": "sozlesme",
            "input": SM(T(["ref", "kod"], [["R1", "472"], ["R2", kod]]))}


HARF = [("Z", "0.499"), ("Y", "4.99"), ("R", "4.99"), ("X", "49.9"), ("S", "49.9"), ("A", "499"), ("B", "4990"),
        ("H", "4990"), ("C", "49900"), ("D", "499000"), ("E", "4990000"), ("F", "49900000")]
ADLAR = [["472", ""], ["472", "x"], ["01C", ""]]
TEK = T(["ref", "kod"], [["R1", "472"]])
VEKTORLER = [
    GECERLI("three-digit", "typical", ["three-digit"], [
        ("472", "4700"), ("100", "10"), ("101", "100"), ("220", "22"), ("333", "33000"), ("564", "560000"),
        ("105", "1000000"), ("222", "2200")]),
    GECERLI("four-digit", "typical", ["four-digit"], [
        ("4702", "47000"), ("1000", "100"), ("1001", "1000"), ("4990", "499"), ("1002", "10000"), ("2203", "220000"),
        ("1004", "1000000"), ("3320", "332")]),
    GECERLI("r-notation", "typical", ["r-notation"], [
        ("4R7", "4.7"), ("R47", "0.47"), ("1R0", "1"), ("10R0", "10"), ("470R", "470"), ("2R20", "2.2"),
        ("R220", "0.22"), ("33R3", "33.3")]),
    GECERLI("eia96", "typical", ["eia96"], [
        ("01C", "10000"), ("68X", "49.9"), ("30A", "200"), ("44B", "2800"), ("12H", "1300"), ("85D", "750000"),
        ("23E", "1690000"), ("50S", "32.4"), ("75Y", "5.9")]),
    # sınırlar
    GECERLI("eia96-index-ends", "boundary", ["eia96-index-range"], [
        ("01A", "100"), ("02A", "102"), ("95A", "953"), ("96A", "976"), ("01F", "10000000"), ("96Z", "0.976")]),
    KOTU("eia96-index-zero", "00A", ["eia96-index-range"]),
    KOTU("eia96-index-zero-r", "00R", ["eia96-index-range", "r-ending-three-is-eia96"]),
    KOTU("eia96-index-over", "97A", ["eia96-index-range"]),
    KOTU("length-one", "R", ["code-length"]),
    KOTU("length-two", "47", ["code-length"]),
    KOTU("length-five", "47000", ["code-length"]),
    GECERLI("value-max", "boundary", ["value-range"], [
        ("9999", "999000000000"), ("96F", "97600000"), ("999", "99000000000"), ("999R", "999")]),
    GECERLI("value-min", "boundary", ["value-range"], [
        ("R001", "0.001"), ("R010", "0.01"), ("0R01", "0.01"), ("01Z", "0.1")]),
    GECERLI("value-zero", "boundary", ["value-range"], [
        ("000", "0"), ("0000", "0"), ("0R0", "0"), ("R00", "0"), ("009", "0"), ("00R0", "0")]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SM(T(["kod"], [])), "expected": {"table": T(["kod", "ohm"], [])}},
    {"id": "no-rows-code-missing", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SM(T(["kod"], []), kod="code")},
    # uçlar
    GECERLI("r-ending-three", "edge", ["r-ending-three-is-eia96"], [
        ("47R", "3.01"), ("10R", "1.24"), ("01R", "1"), ("96R", "9.76"), ("47R0", "47"), ("10R0", "10")]),
    KOTU("r-ending-three-no-fallback", "99R", ["r-ending-three-is-eia96"]),
    GECERLI("r-positions", "edge", ["r-positions"], [
        ("R47", "0.47"), ("4R7", "4.7"), ("R005", "0.005"), ("47R0", "47"), ("470R", "470"), ("04R7", "4.7"),
        ("4R70", "4.7"), ("47R5", "47.5"), ("1R5", "1.5")]),
    GECERLI("leading-zeros", "edge", ["leading-zeros"], [
        ("010", "1"), ("001", "0"), ("047", "40000000"), ("0100", "10"), ("0010", "1"), ("0471", "470"),
        ("0R47", "0.47")]),
    GECERLI("high-exponents", "edge", ["high-exponents"], [
        ("478", "4700000000"), ("479", "47000000000"), ("108", "1000000000"), ("109", "10000000000"),
        ("4708", "47000000000"), ("4709", "470000000000"), ("1009", "100000000000")]),
    GECERLI("letter-multipliers", "edge", ["letter-multipliers"], [(f"68{h}", v) for h, v in HARF]),
    GECERLI("eia96-table", "edge", ["eia96-table"], [(f"{k:02d}A", str(d)) for k, d in enumerate(E96, 1)]),
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": SM(T(["kod", "not"], ADLAR), cikis="Kod"),
     "expected": {"table": T(["kod", "not", "Kod"],
                             [s + [o] for s, o in zip(ADLAR, ["4700", "4700", "10000"])])}},
    # yazım
    KOTU("lowercase-r", "4r7", ["exact-spelling"]),
    KOTU("lowercase-letter", "01c", ["exact-spelling"]),
    KOTU("unknown-letter", "47G", ["exact-spelling"]),
    KOTU("double-r", "4RR", ["exact-spelling"]),
    KOTU("double-r-four", "R4R7", ["exact-spelling"]),
    KOTU("leading-space", " 472", ["exact-spelling"]),
    KOTU("trailing-space", "472 ", ["exact-spelling"]),
    KOTU("decimal-point", "4.7", ["exact-spelling"]),
    KOTU("empty-cell", "", ["exact-spelling"]),
    KOTU("fullwidth-digits", "４７２", ["exact-spelling"]),
    # ad ve şema koşulları
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme", "input": SM(TEK, cikis="kod")},
    {"id": "code-column-missing", "case": "invalid", "oracle": "sozlesme", "input": SM(TEK, kod="code")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**SM(TEK), "code_type": "eia96"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": TEK, "code_column": "kod"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": SM(T(["ref", "kod"], [["R1", "472"], ["R2"]]))},
]
