from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cmyk-convert"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert an RGB, CMYK or HEX color per row to another of these notations with the simple device-independent "
            "formula, exactly, and append the result as new columns of the shared table. No ICC color management.")
GOVDE = (
    "Her satırda bir renk gösterimini (RGB, CMYK ya da HEX) renk yönetimsiz basit formülle başka bir gösterime "
    "çevirir ve sonucu `output_columns` adlı yeni sütunlar olarak tablonun sonuna ekler. Diğer sütunlar ve satır "
    "sırası değişmez. Kaynak: yaygın yayımlanmış aygıttan bağımsız RGB↔CMYK formülü (K = 1 − max(R′, G′, B′)) ve "
    "onaltılık #RRGGBB yazımı. ICC profili ve telifli baskı standartlarının tabloları kullanılmaz.\n\n"
    "Girdi: `table`, `source` ve `target` (`rgb`, `cmyk`, `hex`; yalnız küçük harf, ikisi farklı), "
    "`source_columns`, `output_columns` ve yalnız `target` `cmyk` iken zorunlu olan `decimals` (0–8 JSON tam "
    "sayısı; diğer hedeflerde bulunursa girdi geçersizdir); başka alan yoktur.\n\n"
    "- `rgb`: 3 sütun (R, G, B), tam sayı değerli ondalık metin (`128.0` = 128, `-0` sıfır), 0–255; çıkışta "
    "noktasız, baştaki sıfırı olmayan tam sayı.\n"
    "- `cmyk`: 4 sütun (C, M, Y, K), yüzde, 0–100, kesirli olabilir; çıkışta `decimals` kesir basamağına "
    "`half_up` yuvarlanır ve tam o kadar basamakla yazılır (`decimals` 0 ise nokta yok).\n"
    "- `hex`: 1 sütun, tam olarak `^#[0-9A-Fa-f]{6}$`; girdide harf büyüklüğü eşdeğer, çıkışta `#` ve büyük harf.\n"
    "- `source_columns` uzunluğu kaynak, `output_columns` uzunluğu hedef biçimin sütun sayısına eşittir.\n\n"
    "Hesap kesin kesirle yapılır. RGB→CMYK: R′ = R/255 vb.; K = 1 − max; K = 1 ise C = M = Y = 0, değilse "
    "C = (1 − R′ − K)/(1 − K) vb.; ×100 yüzde, yalnız yazımda bir kez yuvarlanır. CMYK→RGB: R = 255 × (1 − C) × "
    "(1 − K) vb., tam sayıya `half_up`. HEX→CMYK önce kesin RGB'ye, CMYK→HEX önce yuvarlanmış RGB'ye gider. "
    "`half_up` tam yarıda yukarıdır; `-0` yazılmaz. Gidiş-dönüş aynı değeri vermeyebilir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; kaynak hücrede boş dizgi geçersiz; "
    "adı geçmeyen sütunlar denetlenmez. `source_columns` adları farklı ve tabloda var; `output_columns` adları "
    "farklı ve tabloda yok. Adlar birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma yok); istekteki ad "
    "yalnız boşluktan oluşamaz. Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun adları eklenir; istek alanları yine doğrulanır.\n\n"
    "Sektör notu: çıktı renk yönetimi (ICC) sonucu, prova onayı ya da tedarikçi belgesi değildir; basılı renk "
    "bu değerlerden farklı olabilir.")
_BICIM = {"enum": ["rgb", "cmyk", "hex"]}
_ADLAR = {"type": "array", "minItems": 1, "maxItems": 4, "uniqueItems": True, "items": SUTUN_ADI}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "source", "target", "source_columns", "output_columns"],
    "description": "Tablo, kaynak ve hedef renk gösterimi, kaynak sütun adları, yeni sütun adları; hedef cmyk "
                   "iken kesir basamağı.",
    "properties": {
        "table": TABLO, "source": _BICIM, "target": _BICIM,
        "source_columns": _ADLAR, "output_columns": _ADLAR,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["cmyk-to-hex", "cmyk-to-rgb", "hex-to-cmyk", "hex-to-rgb", "rgb-to-cmyk", "rgb-to-hex"]
SINIRLAR = ["cmyk-range", "column-counts", "decimal-digits", "decimals-range", "hex-format", "no-rows", "rgb-range"]
UCLAR = ["black", "column-order", "duplicate-rows", "equal-decimal-forms", "exact-names", "half-up-tie", "hex-case",
         "not-a-tie", "round-trip-loss"]
KAPSAM = {
    "rgb-to-cmyk": "Sözleşme Örnek 1: siyah, beyaz, saf kırmızı ve ara renk, `decimals` 0.",
    "cmyk-to-rgb": "Sözleşme Örnek 2: gidiş-dönüşte değişen renk, ara renk, 229.5 tam yarı, siyah.",
    "hex-to-cmyk": "Sözleşme Örnek 3: küçük ve karışık harfli HEX, `decimals` 1.",
    "rgb-to-hex": "RGB tam sayıları iki haneli büyük harfli onaltılık: 15 → `0F`, 16 → `10`, 171 → `AB`.",
    "cmyk-to-hex": "CMYK önce yuvarlanmış RGB'ye (127.5 → 128 dahil), sonra büyük harfli HEX'e.",
    "hex-to-rgb": "HEX grupları kesin tam sayılar; noktasız tam sayı yazımı.",
    "rgb-range": "RGB 0, `-0` ve 255 geçerli; 256, -1 ve tam sayı olmayan 12.5 INVALID_INPUT.",
    "cmyk-range": "CMYK 0, `-0`, 0.00000001, 99.99999999 ve 100 geçerli; 100.00000001 ve -0.00000001 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "hex-format": "`#` ve tam 6 onaltılık rakam geçerli; `#` yok, 3 haneli kısa yazım ve 7 rakam INVALID_INPUT.",
    "column-counts": "rgb 3, cmyk 4, hex 1 sütun; rgb için 4 kaynak adı ya da cmyk için 3 çıkış adı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları; hedef cmyk iken `decimals` yoksa satırsız da "
               "INVALID_INPUT.",
    "decimal-digits": "32 tam basamaklı (baştaki sıfırlı) ve 8 kesir basamaklı hücre geçerli; 33 tam basamak ya da "
                      "9 kesir basamağı INVALID_INPUT.",
    "black": "K = 1 (RGB 0, 0, 0 ya da K yüzde 100) için C = M = Y = 0 ve RGB 0, 0, 0.",
    "half-up-tie": "Tam yarıda yukarı: CMYK yüzdesi 0.5 → 1, 2.5 → 3; RGB 76.5 → 77, 229.5 → 230.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan RGB değerleri (76.4999999745 → 76, 76.5000000255 → 77).",
    "round-trip-loss": "RGB 100, 150, 200 → CMYK `decimals` 0 → RGB 99, 149, 199; beceri farkı düzeltmez.",
    "equal-decimal-forms": "`0100`, `150.0`, `200.00000000`, `-0.0`, `00` ve baştaki sıfırlı CMYK sayısal değeriyle "
                           "kullanılır; hücreler aynen kalır.",
    "duplicate-rows": "Yinelenen satırlar ayrı ayrı çevrilir; adı geçmeyen sütundaki boş dizgi denetlenmez.",
    "hex-case": "Girdide `#abcdef`, `#ABCDEF`, `#aBcDeF` eşdeğer; çıkış her zaman büyük harf; kaynak hücre aynen.",
    "exact-names": "Adlar harf duyarlı: tabloda `C` varken çıkış adı `c` geçerli; adı geçmeyen yalnız boşluktan "
                   "oluşan tablo sütunu aynen taşınır; `R` adı `r` sütununu bulmaz.",
    "column-order": "`source_columns` sırası bileşen sırasıdır: `[\"b\",\"g\",\"r\"]` ile `b` sütunu R olur.",
}
ORNEK_GECERLI = "rgb-to-cmyk"
ORNEK_GECERSIZ = "same-format"
OGRETI = ("Renk gösterimi çevirisi kesin kesirle yapılır ve yalnız yazımda bir kez yuvarlanır: CMYK yüzdeleri "
          "`decimals` basamağına, RGB tam sayıya `half_up`. HEX'ten CMYK'ya kesin RGB üzerinden, CMYK'dan HEX'e "
          "yuvarlanmış RGB üzerinden gidilir; bu yüzden gidiş-dönüş aynı rengi vermeyebilir. Formül renk "
          "yönetimsizdir; ICC profili, kâğıt ve mürekkep etkisi yoktur.")
KAYNAK = ("Formül: yaygın yayımlanmış aygıttan bağımsız RGB↔CMYK dönüşümü (K = 1 − max(R′, G′, B′)) ve onaltılık "
          "#RRGGBB yazımı; kamuya açık genel tanım. Beklenen değerler beceri koşusundan önce elle hesaplandı; "
          "ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin değer ve yarım farkı "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı, kesin kesirle. RGB→CMYK: R′ = R/255, G′ = G/255, B′ = B/255; K = 1 − max; K = 1 ise
C = M = Y = 0, değilse C = (1 − R′ − K)/(1 − K) (M, Y aynı). Bu, max = m (0..255 tam sayı) için
C = (m − R)/m, K = (255 − m)/255 demektir. Yüzde ×100, `decimals` basamağına `half_up`.
CMYK→RGB: R = 255 × (1 − C/100) × (1 − K/100) (G, B aynı), tam sayıya `half_up`.
HEX: iki haneli onaltılık gruplar; çıkış büyük harf.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da şemaya yazılamıyor):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütunlar `output_columns` sırasıyla en sona eklenir; i'nci çıkış adı
  hedef biçimin i'nci bileşenidir (C, M, Y, K ya da R, G, B).
- `decimals`'ın yalnız `target` `cmyk` iken bulunması şemada `oneOf` dallarıyla (yalnız `required`) ifade
  edilemez; şemada isteğe bağlıdır, kuralı beceri uygular.
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı.
- RGB `-0.0` tam sayı değerli sıfırdır (sözleşme: `-0` sıfır, `128.0` tam sayı).
- RGB→CMYK'da K yüzdesi (255 − m) × 20/51 olduğundan hiçbir zaman tam yarı değildir; tam yarı yalnız C, M, Y'de
  çıkar.

## rgb-to-cmyk
Sözleşme Örnek 1 aynen, `decimals` 0. R-1 (0,0,0): K = 1 → 0, 0, 0, 100. R-2 beyaz: 0, 0, 0, 0.
R-3 (255,0,0): m = 255, K = 0, C = 0, M = Y = 1 → 0, 100, 100, 0.
R-4 (100,150,200): m = 200, K = 55/255 = 21.5686…% → 22; C = 100/200 = 50; M = 50/200 = 25; Y = 0.

## cmyk-to-rgb
Sözleşme Örnek 2 aynen. P-1 (50,25,0,22): 255 × 0.5 × 0.78 = 99.45 → 99; 255 × 0.75 × 0.78 = 149.175 → 149;
255 × 0.78 = 198.9 → 199. P-2 (20,40,60,10): 183.6 → 184, 137.7 → 138, 91.8 → 92.
P-3 (0,0,0,10): 255 × 0.9 = 229.5 → 230 (tam yarı). P-4 K 100 → 0, 0, 0.

## hex-to-cmyk
Sözleşme Örnek 3 aynen, `decimals` 1. `#ff8000` → 255, 128, 0: K = 0, C = 0, M = 127/255 = 49.8039…% → 49.8,
Y = 100.0. `#FfFfFf` → beyaz: 0.0, 0.0, 0.0, 0.0. Kaynak hücreler olduğu gibi kalır.

## rgb-to-hex
100, 150, 200 → 64 96 C8 → `#6496C8`. 0, 0, 0 → `#000000`. 255, 255, 255 → `#FFFFFF`.
15, 16, 171 → 0F 10 AB → `#0F10AB` (baştaki sıfır korunur, harfler büyük).

## cmyk-to-hex
A (20,40,60,10) → 184, 138, 92 → `#B88A5C`. B (0,0,0,0) → 255 × 3 → `#FFFFFF`. C (0,100,100,0) → 255, 0, 0 →
`#FF0000`. D (12.5,0,50,0) → 255 × 0.875 = 223.125 → 223 = DF; 255 = FF; 255 × 0.5 = 127.5 → 128 = 80 →
`#DFFF80`. E (50,25,0,22) → 99, 149, 199 (cmyk-to-rgb P-1) → 63 95 C7 → `#6395C7`.

## hex-to-rgb
`#6496C8` → 100, 150, 200. `#0f10ab` → 15, 16, 171. `#000000` → 0, 0, 0. `#FFFFFF` → 255, 255, 255.

## rgb-range
RGB→HEX. (255, 0, -0) → `#FF0000`; (0, 255, 255) → `#00FFFF`; (-0, -0, 0) → `#000000`.
`256` (255'in hemen üstü), `-1` (0'ın hemen altı) ve `12.5` (tam sayı değil) → INVALID_INPUT.

## cmyk-range
CMYK→RGB. (100,100,100,100) → 0, 0, 0. (-0,0,0,0) → 255, 255, 255.
(0.00000001,0,0,0): R = 255 × 0.9999999999 = 254.9999999745 → 255 → 255, 255, 255.
(99.99999999,0,0,0): R = 255 × 0.0000000001 = 0.0000000255 → 0 → 0, 255, 255.
`100.00000001` (C) ve `-0.00000001` (K) → INVALID_INPUT.

## decimals-range
`decimals` 0: rgb-to-cmyk. `decimals` 8, RGB→CMYK:
(100,150,200): C 50.00000000, M 25.00000000, Y 0.00000000; K = 1100/51 = 21.56862745|098… → 21.56862745.
(1,2,3): m = 3, K = 252/255 = 98.82352941|176… → 98.82352941; C = 2/3 = 66.66666666|66… → 66.66666667;
M = 1/3 = 33.33333333|33… → 33.33333333; Y = 0 → 0.00000000.
`decimals` 9 ve -1 → INVALID_INPUT.

## hex-format
HEX→RGB. `#000000` → 0, 0, 0; `#FFFFFF` ve `#ffffff` → 255, 255, 255; `#09afAF` → 9, 175, 175.
`FF8000` (`#` yok), `#F80` (kısa yazım) ve `#FF80000` (7 rakam) → INVALID_INPUT.

## column-counts
Geçerli sayılar tipik vektörlerde (rgb 3, cmyk 4, hex 1). RGB→HEX için 4 kaynak adı (`r`, `g`, `b`, `a`; dördü
de tabloda) ve RGB→CMYK için 3 çıkış adı → INVALID_INPUT.

## no-rows
columns [kod, r, g, b], rows [], RGB→CMYK `decimals` 2 → columns [kod, r, g, b, c, m, y, k], rows [].
Satırsız ve hedef cmyk iken `decimals` yok → INVALID_INPUT.

## decimal-digits
CMYK→RGB: C = 30 sıfır + `50` (32 tam basamak, değer 50), M = `25.00000000` (8 kesir basamağı), Y 0, K 22 →
cmyk-to-rgb P-1 ile aynı: 99, 149, 199. C = 31 sıfır + `50` (33 tam basamak) ya da M = `25.000000000`
(9 kesir basamağı) → INVALID_INPUT.

## half-up-tie
RGB→CMYK `decimals` 0. (199,200,0): m = 200, C = 1/200 = 0.5% → 1 (`half_even` 0 verirdi); M = 0; Y = 200/200 →
100; K = 55/255 = 21.568…% → 22. (39,40,40): m = 40, C = 1/40 = 2.5% → 3 (`half_even` 2); M = Y = 0;
K = 215/255 = 84.3137…% → 84.

## not-a-tie
CMYK→RGB. (0,0,0,70): 255 × 0.3 = 76.5 → 77 (`half_even` 76 verirdi). (70,0,0,0): R 76.5 → 77, G = B = 255.
(0,0,0,70.00000001): 255 × 0.2999999999 = 76.4999999745 → 76. (0,0,0,69.99999999): 255 × 0.3000000001 =
76.5000000255 → 77.

## round-trip-loss
cmyk-to-rgb P-1: rgb-to-cmyk R-4'ün CMYK'sı (50, 25, 0, 22) 100, 150, 200 değil 99, 149, 199 verir; cmyk-to-hex E
aynı yoldan `#6395C7` (100, 150, 200 = `#6496C8` değil).

## black
rgb-to-cmyk R-1 (0,0,0) → 0, 0, 0, 100; cmyk-to-rgb P-4 (K 100) → 0, 0, 0.

## equal-decimal-forms
RGB→HEX. A (`0100`, `150.0`, `200.00000000`) → 100, 150, 200 → `#6496C8`, iki kez (yinelenen satır).
B (`-0.0`, `00`, `255.0`) → 0, 0, 255 → `#0000FF`. `not` sütunundaki `abc`, `` ve `x` denetlenmez.
Baştaki sıfırlı ve sondaki sıfırlı CMYK: decimal-digits.

## hex-case
HEX→RGB. `#abcdef`, `#ABCDEF`, `#aBcDeF` → ab = 171, cd = 205, ef = 239. Kaynak hücreler aynen kalır.

## exact-names
RGB→CMYK `decimals` 1. Tablo sütunları `R`, `r`, `g`, `b`, ` ` (tek boşluk), `C`; kaynak `r`, `g`, `b`; çıkış
`c`, `m`, `y`, `k` (tabloda `C` var, `c` yok: geçerli). Satır (x, 255, 128, 0, boş, y): K = 0, C = 0,
M = 127/255 = 49.8039…% → 49.8, Y = 100.0, K = 0.0. Adı geçmeyen `R`, ` `, `C` sütunları aynen taşınır.
Kaynak adı `R`, `G`, `B` (tabloda `r`, `g`, `b`) → INVALID_INPUT. Çıkış adı ` ` → INVALID_INPUT.

## column-order
RGB→HEX, tablo r = 100, g = 150, b = 200, `source_columns` [b, g, r] → R = 200, G = 150, B = 100 → `#C89664`.

## Geçersiz (sözleşme)
`source` = `target` = `rgb`; `target` `hex` iken `decimals` 0 var; kaynak hücre `""`; çıkış adı tabloda var
(`kod`); fazla alan `rounding`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def C(tablo, kaynak, hedef, ks, cs, ondalik=None):
    istek = {"table": tablo, "source": kaynak, "target": hedef, "source_columns": ks, "output_columns": cs}
    if ondalik is not None:
        istek["decimals"] = ondalik
    return istek


RGB = ["r", "g", "b"]
CMYK = ["c", "m", "y", "k"]
HEX = ["hex"]
KRGB = ["kod"] + RGB
KCMYK = ["kod"] + CMYK
KRENK = ["kod", "renk"]
ORNEK1 = [["R-1", "0", "0", "0"], ["R-2", "255", "255", "255"], ["R-3", "255", "0", "0"], ["R-4", "100", "150", "200"]]
ORNEK2 = [["P-1", "50", "25", "0", "22"], ["P-2", "20", "40", "60", "10"], ["P-3", "0", "0", "0", "10"],
          ["P-4", "0", "0", "0", "100"]]
ORNEK3 = [["H-1", "#ff8000"], ["H-2", "#FfFfFf"]]
RGBHEX = [["A", "100", "150", "200"], ["B", "0", "0", "0"], ["C", "255", "255", "255"], ["D", "15", "16", "171"]]
CMYKHEX = [["A", "20", "40", "60", "10"], ["B", "0", "0", "0", "0"], ["C", "0", "100", "100", "0"],
           ["D", "12.5", "0", "50", "0"], ["E", "50", "25", "0", "22"]]
HEXRGB = [["A", "#6496C8"], ["B", "#0f10ab"], ["C", "#000000"], ["D", "#FFFFFF"]]
RGBSINIR = [["255", "0", "-0"], ["0", "255", "255"], ["-0", "-0", "0"]]
CMYKSINIR = [["100", "100", "100", "100"], ["-0", "0", "0", "0"], ["0.00000001", "0", "0", "0"],
             ["99.99999999", "0", "0", "0"]]
HEXSINIR = [["#000000"], ["#FFFFFF"], ["#ffffff"], ["#09afAF"]]
UZUN = "0" * 30 + "50"
ESIT = [["A", "0100", "150.0", "200.00000000", "abc"], ["A", "0100", "150.0", "200.00000000", ""],
        ["B", "-0.0", "00", "255.0", "x"]]
YARI = [["0", "0", "0", "70"], ["70", "0", "0", "0"], ["0", "0", "0", "70.00000001"], ["0", "0", "0", "69.99999999"]]
HARF = [["#abcdef"], ["#ABCDEF"], ["#aBcDeF"]]
ADLAR = ["R", "r", "g", "b", " ", "C"]
TEK_RGB = T(RGB, [["100", "150", "200"]])
VEKTORLER = [
    # bölümler
    {"id": "rgb-to-cmyk", "case": "typical", "covers": ["black", "decimals-range", "rgb-to-cmyk"],
     "oracle": "rgb-to-cmyk", "input": C(T(KRGB, ORNEK1), "rgb", "cmyk", RGB, CMYK, 0),
     "expected": SONUC(KRGB + CMYK, EK(ORNEK1, [("0", "0", "0", "100"), ("0", "0", "0", "0"),
                                                ("0", "100", "100", "0"), ("50", "25", "0", "22")]))},
    {"id": "cmyk-to-rgb", "case": "typical", "covers": ["black", "cmyk-to-rgb", "half-up-tie", "round-trip-loss"],
     "oracle": "cmyk-to-rgb", "input": C(T(KCMYK, ORNEK2), "cmyk", "rgb", CMYK, RGB),
     "expected": SONUC(KCMYK + RGB, EK(ORNEK2, [("99", "149", "199"), ("184", "138", "92"), ("230", "230", "230"),
                                                ("0", "0", "0")]))},
    {"id": "hex-to-cmyk", "case": "typical", "covers": ["column-counts", "hex-case", "hex-to-cmyk"],
     "oracle": "hex-to-cmyk", "input": C(T(KRENK, ORNEK3), "hex", "cmyk", ["renk"], CMYK, 1),
     "expected": SONUC(KRENK + CMYK, EK(ORNEK3, [("0.0", "49.8", "100.0", "0.0"), ("0.0", "0.0", "0.0", "0.0")]))},
    {"id": "rgb-to-hex", "case": "typical", "covers": ["hex-case", "rgb-to-hex"], "oracle": "rgb-to-hex",
     "input": C(T(KRGB, RGBHEX), "rgb", "hex", RGB, HEX),
     "expected": SONUC(KRGB + HEX, EK(RGBHEX, [("#6496C8",), ("#000000",), ("#FFFFFF",), ("#0F10AB",)]))},
    {"id": "cmyk-to-hex", "case": "typical", "covers": ["cmyk-to-hex", "column-counts", "round-trip-loss"],
     "oracle": "cmyk-to-hex", "input": C(T(KCMYK, CMYKHEX), "cmyk", "hex", CMYK, HEX),
     "expected": SONUC(KCMYK + HEX, EK(CMYKHEX, [("#B88A5C",), ("#FFFFFF",), ("#FF0000",), ("#DFFF80",),
                                                 ("#6395C7",)]))},
    {"id": "hex-to-rgb", "case": "typical", "covers": ["hex-to-rgb"], "oracle": "hex-to-rgb",
     "input": C(T(KRENK, HEXRGB), "hex", "rgb", ["renk"], RGB),
     "expected": SONUC(KRENK + RGB, EK(HEXRGB, [("100", "150", "200"), ("15", "16", "171"), ("0", "0", "0"),
                                                ("255", "255", "255")]))},
    # sınırlar
    {"id": "rgb-range", "case": "boundary", "covers": ["rgb-range"], "oracle": "rgb-range",
     "input": C(T(RGB, RGBSINIR), "rgb", "hex", RGB, HEX),
     "expected": SONUC(RGB + HEX, EK(RGBSINIR, [("#FF0000",), ("#00FFFF",), ("#000000",)]))},
    {"id": "rgb-over-255", "case": "invalid", "covers": ["rgb-range"], "oracle": "sozlesme",
     "input": C(T(RGB, [["255", "0", "0"], ["256", "0", "0"]]), "rgb", "hex", RGB, HEX)},
    {"id": "rgb-negative", "case": "invalid", "covers": ["rgb-range"], "oracle": "sozlesme",
     "input": C(T(RGB, [["0", "-1", "0"]]), "rgb", "hex", RGB, HEX)},
    {"id": "rgb-not-integer", "case": "invalid", "covers": ["rgb-range"], "oracle": "sozlesme",
     "input": C(T(RGB, [["12.5", "0", "0"]]), "rgb", "cmyk", RGB, CMYK, 0)},
    {"id": "cmyk-range", "case": "boundary", "covers": ["cmyk-range"], "oracle": "cmyk-range",
     "input": C(T(CMYK, CMYKSINIR), "cmyk", "rgb", CMYK, RGB),
     "expected": SONUC(CMYK + RGB, EK(CMYKSINIR, [("0", "0", "0"), ("255", "255", "255"), ("255", "255", "255"),
                                                  ("0", "255", "255")]))},
    {"id": "cmyk-over-100", "case": "invalid", "covers": ["cmyk-range"], "oracle": "sozlesme",
     "input": C(T(CMYK, [["100.00000001", "0", "0", "0"]]), "cmyk", "rgb", CMYK, RGB)},
    {"id": "cmyk-negative", "case": "invalid", "covers": ["cmyk-range"], "oracle": "sozlesme",
     "input": C(T(CMYK, [["0", "0", "0", "-0.00000001"]]), "cmyk", "hex", CMYK, HEX)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": C(T(RGB, [["100", "150", "200"], ["1", "2", "3"]]), "rgb", "cmyk", RGB, CMYK, 8),
     "expected": SONUC(RGB + CMYK, [["100", "150", "200", "50.00000000", "25.00000000", "0.00000000", "21.56862745"],
                                    ["1", "2", "3", "66.66666667", "33.33333333", "0.00000000", "98.82352941"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": C(TEK_RGB, "rgb", "cmyk", RGB, CMYK, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": C(TEK_RGB, "rgb", "cmyk", RGB, CMYK, -1)},
    {"id": "hex-format", "case": "boundary", "covers": ["hex-format"], "oracle": "hex-format",
     "input": C(T(["renk"], HEXSINIR), "hex", "rgb", ["renk"], RGB),
     "expected": SONUC(["renk"] + RGB, EK(HEXSINIR, [("0", "0", "0"), ("255", "255", "255"), ("255", "255", "255"),
                                                     ("9", "175", "175")]))},
    {"id": "hex-no-hash", "case": "invalid", "covers": ["hex-format"], "oracle": "sozlesme",
     "input": C(T(["renk"], [["FF8000"]]), "hex", "rgb", ["renk"], RGB)},
    {"id": "hex-short", "case": "invalid", "covers": ["hex-format"], "oracle": "sozlesme",
     "input": C(T(["renk"], [["#F80"]]), "hex", "cmyk", ["renk"], CMYK, 0)},
    {"id": "hex-seven-digits", "case": "invalid", "covers": ["hex-format"], "oracle": "sozlesme",
     "input": C(T(["renk"], [["#FF8000"], ["#FF80000"]]), "hex", "rgb", ["renk"], RGB)},
    {"id": "column-counts-source", "case": "invalid", "covers": ["column-counts"], "oracle": "sozlesme",
     "input": C(T(RGB + ["a"], [["100", "150", "200", "0"]]), "rgb", "hex", RGB + ["a"], HEX)},
    {"id": "column-counts-output", "case": "invalid", "covers": ["column-counts"], "oracle": "sozlesme",
     "input": C(TEK_RGB, "rgb", "cmyk", RGB, ["c", "m", "y"], 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": C(T(KRGB, []), "rgb", "cmyk", RGB, CMYK, 2), "expected": SONUC(KRGB + CMYK, [])},
    {"id": "no-rows-missing-decimals", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": C(T(KRGB, []), "rgb", "cmyk", RGB, CMYK)},
    {"id": "decimal-digits", "case": "boundary", "covers": ["decimal-digits", "equal-decimal-forms"],
     "oracle": "decimal-digits", "input": C(T(CMYK, [[UZUN, "25.00000000", "0", "22"]]), "cmyk", "rgb", CMYK, RGB),
     "expected": SONUC(CMYK + RGB, [[UZUN, "25.00000000", "0", "22", "99", "149", "199"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["decimal-digits"], "oracle": "sozlesme",
     "input": C(T(CMYK, [["0" + UZUN, "25", "0", "22"]]), "cmyk", "rgb", CMYK, RGB)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["decimal-digits"], "oracle": "sozlesme",
     "input": C(T(CMYK, [["50", "25.000000000", "0", "22"]]), "cmyk", "rgb", CMYK, RGB)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": C(T(RGB, [["199", "200", "0"], ["39", "40", "40"]]), "rgb", "cmyk", RGB, CMYK, 0),
     "expected": SONUC(RGB + CMYK, [["199", "200", "0", "1", "0", "100", "22"], ["39", "40", "40", "3", "0", "0", "84"]])},
    {"id": "not-a-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "not-a-tie",
     "input": C(T(CMYK, YARI), "cmyk", "rgb", CMYK, RGB),
     "expected": SONUC(CMYK + RGB, EK(YARI, [("77", "77", "77"), ("77", "255", "255"), ("76", "76", "76"),
                                             ("77", "77", "77")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["duplicate-rows", "equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": C(T(KRGB + ["not"], ESIT), "rgb", "hex", RGB, HEX),
     "expected": SONUC(KRGB + ["not"] + HEX, EK(ESIT, [("#6496C8",), ("#6496C8",), ("#0000FF",)]))},
    {"id": "hex-case", "case": "edge", "covers": ["hex-case"], "oracle": "hex-case",
     "input": C(T(["renk"], HARF), "hex", "rgb", ["renk"], RGB),
     "expected": SONUC(["renk"] + RGB, EK(HARF, [("171", "205", "239")] * 3))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": C(T(ADLAR, [["x", "255", "128", "0", "", "y"]]), "rgb", "cmyk", RGB, CMYK, 1),
     "expected": SONUC(ADLAR + CMYK, [["x", "255", "128", "0", "", "y", "0.0", "49.8", "100.0", "0.0"]])},
    {"id": "column-order", "case": "edge", "covers": ["column-order"], "oracle": "column-order",
     "input": C(TEK_RGB, "rgb", "hex", ["b", "g", "r"], HEX),
     "expected": SONUC(RGB + HEX, [["100", "150", "200", "#C89664"]])},
    # önkoşullar ve şema
    {"id": "same-format", "case": "invalid", "oracle": "sozlesme", "input": C(TEK_RGB, "rgb", "rgb", RGB, ["x", "y", "z"])},
    {"id": "decimals-with-hex-target", "case": "invalid", "oracle": "sozlesme",
     "input": C(TEK_RGB, "rgb", "hex", RGB, HEX, 0)},
    {"id": "empty-source-cell", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(RGB, [["100", "150", "200"], ["", "0", "0"]]), "rgb", "cmyk", RGB, CMYK, 0)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(KRGB, [["A", "100", "150", "200"]]), "rgb", "hex", RGB, ["kod"])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": C(TEK_RGB, "rgb", "hex", ["R", "G", "B"], HEX)},
    {"id": "whitespace-output-name", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": C(TEK_RGB, "rgb", "hex", RGB, [" "])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**C(TEK_RGB, "rgb", "cmyk", RGB, CMYK, 0), "rounding": "half_up"}},
]
