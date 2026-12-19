from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tank-strapping-lookup"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert measured tank levels to volumes with a user-supplied strapping (calibration) table by exact "
            "piecewise linear interpolation, appending the volume as a new column of the shared table.")
GOVDE = (
    "Her satırda ölçülen seviyeyi, istekte verilen kalibrasyon cetvelinde (seviye → hacim) parçalı doğrusal "
    "aradeğerlemeyle hacme çevirir ve sonucu `output_column` adıyla tablonun sonuna ekler. Cetvel tanka özgüdür "
    "ve kullanıcı verir; beceri hiçbir gerçek tankın cetvelini taşımaz.\n\n"
    "Girdi: `table`, `level_column`, `calibration`, `output_column`, `decimals` (0–8 JSON tam sayısı); beş alan "
    "zorunlu, başka alan yok.\n\n"
    "- Ad eşleşmesi birebir dizgi eşitliğidir (harf duyarlı, kırpma ve Unicode normalleştirme yok); yalnız "
    "boşluktan oluşan ad geçerlidir, boş ad `\"\"` geçersizdir. `level_column` tabloda bulunur; `output_column` "
    "tabloda yoktur.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar kabul, `-0` sıfırdır).\n"
    "- Seviye hücresi ondalık metin ve ≥ 0; birim cetvelin seviye birimiyle aynı olmalıdır (beceri denetlemez). "
    "Diğer sütunlar denetlenmez, birebir kopyalanır.\n"
    "- `calibration`: 2–2000 öğe, her öğe tam iki ondalık metin `[seviye, hacim]`. Seviyeler ≥ 0 ve sayısal "
    "değerce kesin artan (`10` ile `10.0` birlikte geçersiz); hacimler ≥ 0 ve azalmayan (eşit ardışık hacim "
    "kabul). İlk seviye 0 olmak zorunda değildir. Cetvel ve `decimals` satır olmasa da doğrulanır.\n\n"
    "Hesap: seviye bir cetvel seviyesine sayısal değerce eşitse o noktanın hacmi; Li < L < Li+1 ise "
    "V = Vi + (L − Li) · (Vi+1 − Vi) / (Li+1 − Li), kesin kesirle, ara yuvarlama yok. L < L1 ya da L > Ln ise "
    "dışdeğerleme yapılmaz, girdi geçersizdir (L1 ve Ln dahil). Sonuç yalnız sonda `decimals` basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 "
    "ise nokta yok; `-0` yazılmaz). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları aynı sırayla, sonra `output_column`; satırlar girdi sırasıyla, hücreler değişmeden. "
    "Satırsız tablo: yalnız sütun adı eklenir. Kapsam dışı: sıcaklık, eğim (trim/list) ve serbest su "
    "düzeltmeleri, birim dönüşümü, cetvel üretimi, spline aradeğerleme, dışdeğerleme.\n\n"
    "Önkoşullar: her satır başlık genişliğinde, her hücre dizgi, sütun adları benzersiz. Kurala uymayan tek bir "
    "hücre, cetvel öğesi ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "level_column", "calibration", "output_column", "decimals"],
    "description": "Ölçüm tablosu, seviye sütununun adı, seviye→hacim kalibrasyon cetveli, yeni sütun adı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "level_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "calibration": {"type": "array", "minItems": 2, "maxItems": 2000,
                        "items": {"type": "array", "minItems": 2, "maxItems": 2,
                                  "items": {"type": "string", "pattern": ONDALIK}}},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["offset-start", "zero-start"]
SINIRLAR = ["calibration-size", "decimals-range", "fraction-digits-max", "integer-digits-max", "level-range",
            "no-rows", "non-negative"]
UCLAR = ["equal-decimal-forms", "exact-name-match", "exact-point", "flat-segment", "half-up-tie", "negative-zero",
         "not-a-tie", "unchecked-columns"]
KAPSAM = {
    "zero-start": "Uydurma dik silindir benzeri cetvel (0 mm'den başlar), `decimals` 1: aradeğer, nokta eşitliği, "
                  "ilk ve son nokta.",
    "offset-start": "Uydurma yatay silindir benzeri cetvel, ilk seviye 5 cm, `decimals` 0; diğer sütundaki boş ve "
                    "boşluklu hücreler aynen kalır.",
    "calibration-size": "2 ve 2000 noktalı cetvel geçerli; 1 ve 2001 noktalı cetvel INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı seviye ve hacim kesin işlenir; 9 kesir basamaklı seviye hücresi "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı hacim ve sonuç geçerli; yuvarlamayla 33 basamağa çıkan sonuç "
                          "INVALID_INPUT.",
    "level-range": "L1 ve Ln dahil, 0.00000001 içerisi geçerli; 0.00000001 dışarısı (dışdeğerleme) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sütun adı eklenir; cetvel satırsızken de doğrulanır.",
    "non-negative": "Seviye ve hacim `0` ve `-0` geçerli; `-0.00000001` INVALID_INPUT.",
    "exact-point": "Cetvel seviyesine sayısal değerce eşit seviye o noktanın hacmini alır; hacim yine `decimals` "
                   "basamağına `half_up` yuvarlanır.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: `0.125` → `0.13`, `2.5` → `3`, `1.005` → `1.01`, `2.675` → `2.68`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan sonuçlar ve devirli kesirler en yakına yuvarlanır.",
    "flat-segment": "Eşit ardışık hacimli bölümde hacim sabit kalır; ardından azalan hacim INVALID_INPUT.",
    "negative-zero": "`-0`, `-0.0` seviye ve `-0` cetvel değerleri sıfırdır; sonuç `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`0350`, `1000.000`, 32 karakterlik baştaki sıfırlı seviye sayısal değeriyle işlenir, "
                           "hücre olduğu gibi kalır; `10` ile `10.0` yinelenen seviyedir.",
    "exact-name-match": "Yalnız boşluktan oluşan sütun adı geçerli; `Seviye` ≠ `seviye`.",
    "unchecked-columns": "Seviye dışı sütunlardaki boş, boşluklu ve sayı dışı hücreler denetlenmez, aynen kalır.",
}
ORNEK_GECERLI = "zero-start"
ORNEK_GECERSIZ = "level-below-first"
OGRETI = ("Cetvel seviyeye göre sıralı noktalar dizisidir; ölçülen seviye ya bir noktaya eşittir ya da iki komşu "
          "nokta arasındadır ve hacim iki noktadan geçen doğrunun üzerinden kesin kesirle bulunur. Cetvel dışında "
          "kalan bir seviye dışdeğerlenmez, bütün girdiyi geçersiz kılar. Sonuç yalnız sonda bir kez, tam yarıda "
          "sıfırdan uzağa yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır.")
KAYNAK = ("Parçalı doğrusal aradeğerleme: iki noktadan geçen doğrunun denklemi (genel matematik tanımı, kamu malı "
          "bilgi). Tank kalibrasyon standartlarından (ör. API MPMS Bölüm 2) tablo, sabit ya da metin alınmadı; "
          "vektörlerdeki bütün cetveller uydurmadır. Beklenen hacimler beceri koşusundan önce elle hesaplandı; "
          "yalnız aritmetik denetimi için tek tek ifadeler `fractions.Fraction` ile karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satır için seviyenin cetvelde düştüğü bölüm (Li, Li+1) bulundu, V = Vi + (L − Li) ·
(Vi+1 − Vi) / (Li+1 − Li) kesin kesirle yazıldı, sonra yalnız sonda `decimals` basamağına `half_up` (tam yarıda
sıfırdan uzağa) yuvarlandı. Nokta eşitliğinde cetvel hacmi aynı biçimde yuvarlandı. Bütün cetveller uydurmadır.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle ifade edilemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Seviye ≥ 0 kuralı ile cetvel aralığı kuralı, cetvel seviyeleri de ≥ 0 olduğundan, `-0.00000001` seviyede
  birlikte işler; ikisi de INVALID_INPUT verdiği için hangisinin önce uygulandığı sonucu değiştirmez.
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2`
  olarak yazılır ve girdi geçerli hâle gelir. Bunun yerine `"2"` (metin) ve 9 sınandı.
- 65.536 baytı aşan istek standart §5.2 gereği `INPUT_TOO_LARGE`'dır; üretici geçersiz vektörlerin hepsini
  `INVALID_INPUT` beklediğinden bu durum vektörle sınanmadı. 2000 ve 2001 noktalı cetvelli vektörler bu sınırın
  altında kalacak kısa değerlerle yazıldı; 2001 noktalı vektör bu yüzden `INVALID_INPUT` bekler.
- 32 tam basamak sınırının, hiçbir satırın düşmediği cetvel hacimlerine (ya da satırsız tabloya) uygulanıp
  uygulanmadığını sözleşme söylemiyor; bu durum sınanmadı.

## zero-start
Cetvel A: (0, 0), (100, 150), (1000, 2400), (2000, 4900); `decimals` 1 (sözleşme Örnek 1).
`0` ilk nokta → 0.0. `50`: 0 + 50 · 150 / 100 = 75 → 75.0. `1000.0` = 1000 noktası → 2400.0.
`333`: 150 + 233 · 2250 / 900 = 150 + 582.5 = 732.5 → 732.5. `1234.5`: 2400 + 234.5 · 2500 / 1000 =
2400 + 586.25 = 2986.25 tam yarı → 2986.3. `2000` son nokta → 4900.0.

## offset-start
Cetvel B: (5, 40), (20, 310), (50, 1250), (100, 3140), (150, 5030), (180, 5970), (200, 6280); `decimals` 0
(sözleşme Örnek 2). `12.3`: 40 + 7.3 · 270 / 15 = 40 + 131.4 = 171.4 → 171. `35`: 310 + 15 · 940 / 30 = 780.
`100` nokta → 3140. `199`: 5970 + 19 · 310 / 20 = 5970 + 294.5 = 6264.5 tam yarı → 6265. `5` ilk nokta → 40.
`200` son nokta → 6280. `not` sütunundaki ``, ` `, `-`, `x` denetlenmez.

## level-range
Cetvel B, `decimals` 8. `5` → 40.00000000. `5.00000001`: 40 + 0.00000001 · 270 / 15 = 40 + 0.00000018 →
40.00000018. `199.99999999`: 5970 + 19.99999999 · 310 / 20 = 6280 − 0.00000001 · 15.5 = 6279.999999845; 8.
basamaktan sonrası tam 5 → yukarı → 6279.99999985. `200` → 6280.00000000.
Geçersiz: `4.99999999` (L1 = 5'in 0.00000001 altı; ilk satır `5` geçerli olsa da) ve `200.00000001` (Ln'nin
0.00000001 üstü) → INVALID_INPUT.

## calibration-size
İki nokta (0, 0), (10, 5), `decimals` 2: `0` → 0.00; `3` → 1.5 → 1.50; `7.77` → 7.77 · 5 / 10 = 3.885 tam
yarı → 3.89; `10` → 5.00.
2000 nokta: seviye k = 0…1999, hacim k² (en büyük 1999² = 3996001); `decimals` 1.
`0` → 0.0. `123.25`: 123² = 15129, 124² = 15376, fark 247; 15129 + 0.25 · 247 = 15190.75 tam yarı → 15190.8.
`1000.5`: 1000000 + 0.5 · (1002001 − 1000000) = 1000000 + 1000.5 = 1001000.5. `1998.9`: 1998² = 3992004,
fark 3997; 3992004 + 0.9 · 3997 = 3992004 + 3597.3 = 3995601.3. `1999` son nokta → 3996001.0.
Geçersiz: tek nokta (0, 0); 2001 nokta (k = 0…2000, hacim k) → INVALID_INPUT.

## decimals-range
Cetvel (0, 0), (3, 1), (4, 1.12345679); `decimals` 8.
`0.00000001`: 0.00000001 / 3 = 0.00000000333… → 0.00000000. `1`: 1/3 = 0.33333333|33… → 0.33333333.
`2`: 2/3 = 0.66666666|66… → 0.66666667. `2.99999999`: 2.99999999 / 3 = 0.99999999|666… → 1.00000000.
`3.5`: 1 + 0.5 · 0.12345679 = 1.061728395; 8. basamaktan sonrası tam 5 → yukarı → 1.06172840.
`4` son nokta → 1.12345679.
`decimals` 0 için offset-start vektörü (noktasız yazım). `decimals` 9 ve `"2"` → INVALID_INPUT.

## fraction-digits-max
decimals-range vektöründeki `0.00000001`, `2.99999999` seviyeleri ve 8 kesir basamaklı `1.12345679` hacmi;
`level-range` vektöründeki `5.00000001`, `199.99999999`. Seviye `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). Cetvel (0, N.00), (10, N.99); eğim 0.99 / 10 = 0.099.
`decimals` 2: `0` → N.00; `5`: N + 5 · 0.099 = N.495 tam yarı → N.50; `10` → N.99.
`decimals` 0: `0` → N; `5`: N.495 → N; `5.05`: N + 5.05 · 0.099 = N + 0.49995 → N (yarının altı).
Geçersiz: `5.06`: N + 0.50094 → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: columns [seviye], rows [] → columns [seviye, hacim], rows [].
Satırsız tabloda azalan hacimli cetvel (0, 10), (10, 5) → INVALID_INPUT (cetvel satırsızken de doğrulanır).

## negative-zero
Cetvel (-0, -0), (10, 5) geçerli (-0 = 0 ≥ 0); `decimals` 2. `-0`, `0`, `-0.0`, `0.00000000` → nokta 0 → 0.00
(`-0.00` değil). `4` → 4 · 5 / 10 = 2 → 2.00.
Geçersiz (non-negative): seviye `-0.00000001` ve cetvel hacmi `-0.00000001` → INVALID_INPUT.

## exact-point
Cetvel (0, 0), (10, 1234.567), (20, 2000); `decimals` 2. `10` ve `010.000` → 1234.567 → 1234.57. `0` → 0.00.
`20.0` → 2000.00. `15`: 1234.567 + 5 · 765.433 / 10 = 1234.567 + 382.7165 = 1617.2835 → 1617.28.

## half-up-tie
(0, 0), (8, 1), `decimals` 2: `1` → 0.125 → 0.13; `2` → 0.25; `3` → 0.375 → 0.38; `5` → 0.625 → 0.63;
`7` → 0.875 → 0.88 (yarıda çifte yuvarlama 0.12, 0.62 verirdi).
(0, 0), (10, 5), `decimals` 0: `0` → 0; `1` → 0.5 → 1; `3` → 1.5 → 2; `5` → 2.5 → 3; `9` → 4.5 → 5.
(0, 0), (1, 1.005), (2, 2.675), (10, 10.675), `decimals` 2: `1` → 1.005 → 1.01; `2` → 2.675 → 2.68;
`1.5`: 1.005 + 0.5 · 1.67 = 1.84 → 1.84; `6`: 2.675 + 4 · 8 / 8 = 6.675 → 6.68; `0.5` → 0.5025 → 0.50.
(Kayan noktada 1.005 ve 2.675 yarının altında temsil edilir; kesin hesap gerekir.)

## not-a-tie
Cetvel (0, 0), (3, 3), (6, 4); `decimals` 2. `0.12499999` → 0.12; `0.12500001` → 0.13; `3` → 3.00;
`4`: 3 + 1/3 = 3.3333… → 3.33; `5`: 3 + 2/3 = 3.6666… → 3.67; `5.98499999`: 3 + 2.98499999 / 3 =
3.994999996666… → 3.99 (yarının altı).

## flat-segment
Cetvel (0, 0), (10, 500), (20, 500), (30, 800); `decimals` 1. `5` → 250.0; `10` → 500.0; `12.345` →
500 + 2.345 · 0 / 10 = 500.0; `20` → 500.0; `25` → 500 + 5 · 300 / 10 = 650.0.
Geçersiz: (0, 0), (10, 5), (20, 5), (30, 4.99999999) — eşitten sonra azalan hacim → INVALID_INPUT.

## equal-decimal-forms
Cetvel (000, 0000.0), (0100, 0150.00), (1000.000, 2400), (2000, 4900) = Cetvel A; `decimals` 1.
`0350`: 150 + 250 · 2250 / 900 = 150 + 625 = 775 → 775.0. `00000000000000000000000000000050` (32 karakter,
değer 50) → 75.0. `1000.00000000` → 2400.0. `100.0` → 150.0. `0` → 0.0. `1500`: 2400 + 500 · 2.5 = 3650.0.
Hücreler olduğu gibi kalır. Geçersiz: (10, 5) ve (10.0, 6) yinelenen seviye.

## exact-name-match
Sütunlar ` ` (tek boşluk) ve `Seviye`; `level_column` ` `, `output_column` `seviye` (tabloda yok, `Seviye`'den
farklı). Cetvel (0, 0), (10, 5), `decimals` 1: `2` → 1.0; `10` → 5.0; `0` → 0.0; `7` → 3.5. `Seviye`
sütunundaki `abc`, ``, `1e3`, `+5` denetlenmez. Geçersiz: tabloda `Seviye` varken `level_column` `seviye`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def G(tablo, seviye, cetvel, cikis, ondalik):
    return {"table": tablo, "level_column": seviye, "calibration": cetvel, "output_column": cikis,
            "decimals": ondalik}


def TEK(degerler):
    return [[d] for d in degerler]


def L(seviyeler, cetvel, ondalik, cikis="v"):
    return G(T(["l"], TEK(seviyeler)), "l", cetvel, cikis, ondalik)


def LS(seviyeler, hacimler, cikis="v"):
    return SONUC(["l", cikis], EK(TEK(seviyeler), hacimler))


A = [["0", "0"], ["100", "150"], ["1000", "2400"], ["2000", "4900"]]
B = [["5", "40"], ["20", "310"], ["50", "1250"], ["100", "3140"], ["150", "5030"], ["180", "5970"],
     ["200", "6280"]]
IKI = [["0", "0"], ["10", "5"]]
N = "9" * 32
DEV = [["0", N + ".00"], ["10", N + ".99"]]
KARE = [[str(k), str(k * k)] for k in range(2000)]
FAZLA = [[str(k), str(k)] for k in range(2001)]
ORNEK1 = [["1", "0"], ["2", "50"], ["3", "1000.0"], ["4", "333"], ["5", "1234.5"], ["6", "2000"]]
ORNEK2 = [["B1", "12.3", ""], ["B1", "35", "x"], ["B2", "100", " "], ["B2", "199", "-"], ["B3", "5", "ilk"],
          ["B3", "200", "son"]]
AD_SATIR = [["2", "abc"], ["10", ""], ["0", "1e3"], ["7", "+5"]]

VEKTORLER = [
    {"id": "zero-start", "case": "typical", "covers": ["exact-point", "zero-start"], "oracle": "zero-start",
     "input": G(T(["olcum", "seviye_mm"], ORNEK1), "seviye_mm", A, "litre", 1),
     "expected": SONUC(["olcum", "seviye_mm", "litre"],
                       EK(ORNEK1, ["0.0", "75.0", "2400.0", "732.5", "2986.3", "4900.0"]))},
    {"id": "offset-start", "case": "typical",
     "covers": ["decimals-range", "half-up-tie", "offset-start", "unchecked-columns"], "oracle": "offset-start",
     "input": G(T(["tank", "seviye", "not"], ORNEK2), "seviye", B, "hacim_l", 0),
     "expected": SONUC(["tank", "seviye", "not", "hacim_l"],
                       EK(ORNEK2, ["171", "780", "3140", "6265", "40", "6280"]))},
    # sınırlar
    {"id": "level-range-ends", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie", "level-range"],
     "oracle": "level-range",
     "input": L(["5", "5.00000001", "199.99999999", "200"], B, 8),
     "expected": LS(["5", "5.00000001", "199.99999999", "200"],
                    ["40.00000000", "40.00000018", "6279.99999985", "6280.00000000"])},
    {"id": "level-below-first", "case": "invalid", "covers": ["level-range"], "oracle": "sozlesme",
     "input": L(["5", "4.99999999"], B, 0)},
    {"id": "level-above-last", "case": "invalid", "covers": ["level-range"], "oracle": "sozlesme",
     "input": L(["200", "200.00000001"], B, 0)},
    {"id": "calibration-two-points", "case": "boundary", "covers": ["calibration-size", "half-up-tie"],
     "oracle": "calibration-size",
     "input": L(["0", "3", "7.77", "10"], IKI, 2),
     "expected": LS(["0", "3", "7.77", "10"], ["0.00", "1.50", "3.89", "5.00"])},
    {"id": "calibration-2000-points", "case": "boundary", "covers": ["calibration-size"],
     "oracle": "calibration-size",
     "input": L(["0", "123.25", "1000.5", "1998.9", "1999"], KARE, 1),
     "expected": LS(["0", "123.25", "1000.5", "1998.9", "1999"],
                    ["0.0", "15190.8", "1001000.5", "3995601.3", "3996001.0"])},
    {"id": "calibration-one-point", "case": "invalid", "covers": ["calibration-size"], "oracle": "sozlesme",
     "input": L(["0"], [["0", "0"]], 2)},
    {"id": "calibration-2001-points", "case": "invalid", "covers": ["calibration-size"], "oracle": "sozlesme",
     "input": L(["5"], FAZLA, 2)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "half-up-tie"],
     "oracle": "decimals-range",
     "input": L(["0.00000001", "1", "2", "2.99999999", "3.5", "4"], [["0", "0"], ["3", "1"], ["4", "1.12345679"]], 8),
     "expected": LS(["0.00000001", "1", "2", "2.99999999", "3.5", "4"],
                    ["0.00000000", "0.33333333", "0.66666667", "1.00000000", "1.06172840", "1.12345679"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": L(["50"], A, 9)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": L(["50"], A, "2")},
    {"id": "level-fraction-nine", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": L(["0.000000001"], [["0", "0"], ["1", "1"]], 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": L(["0", "5", "10"], DEV, 2),
     "expected": LS(["0", "5", "10"], [N + ".00", N + ".50", N + ".99"])},
    {"id": "integer-digits-max-rounded", "case": "boundary", "covers": ["integer-digits-max", "not-a-tie"],
     "oracle": "integer-digits-max",
     "input": L(["0", "5", "5.05"], DEV, 0),
     "expected": LS(["0", "5", "5.05"], [N, N, N])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": L(["0", "5.06"], DEV, 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(["seviye"], []), "seviye", IKI, "hacim", 2),
     "expected": SONUC(["seviye", "hacim"], [])},
    {"id": "no-rows-bad-calibration", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(["seviye"], []), "seviye", [["0", "10"], ["10", "5"]], "hacim", 2)},
    {"id": "level-negative", "case": "invalid", "covers": ["non-negative"], "oracle": "sozlesme",
     "input": L(["0", "-0.00000001"], IKI, 2)},
    {"id": "volume-negative", "case": "invalid", "covers": ["non-negative"], "oracle": "sozlesme",
     "input": L(["5"], [["0", "-0.00000001"], ["10", "5"]], 2)},
    # uçlar
    {"id": "negative-zero", "case": "edge", "covers": ["exact-point", "negative-zero", "non-negative"],
     "oracle": "negative-zero",
     "input": L(["-0", "0", "-0.0", "0.00000000", "4"], [["-0", "-0"], ["10", "5"]], 2),
     "expected": LS(["-0", "0", "-0.0", "0.00000000", "4"], ["0.00", "0.00", "0.00", "0.00", "2.00"])},
    {"id": "exact-point", "case": "edge", "covers": ["equal-decimal-forms", "exact-point"], "oracle": "exact-point",
     "input": L(["10", "010.000", "0", "20.0", "15"], [["0", "0"], ["10", "1234.567"], ["20", "2000"]], 2),
     "expected": LS(["10", "010.000", "0", "20.0", "15"], ["1234.57", "1234.57", "0.00", "2000.00", "1617.28"])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": L(["1", "2", "3", "5", "7"], [["0", "0"], ["8", "1"]], 2),
     "expected": LS(["1", "2", "3", "5", "7"], ["0.13", "0.25", "0.38", "0.63", "0.88"])},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie",
     "input": L(["0", "1", "3", "5", "9"], IKI, 0),
     "expected": LS(["0", "1", "3", "5", "9"], ["0", "1", "2", "3", "5"])},
    {"id": "half-up-tie-exact", "case": "edge", "covers": ["exact-point", "half-up-tie"], "oracle": "half-up-tie",
     "input": L(["1", "2", "1.5", "6", "0.5"], [["0", "0"], ["1", "1.005"], ["2", "2.675"], ["10", "10.675"]], 2),
     "expected": LS(["1", "2", "1.5", "6", "0.5"], ["1.01", "2.68", "1.84", "6.68", "0.50"])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": L(["0.12499999", "0.12500001", "3", "4", "5", "5.98499999"], [["0", "0"], ["3", "3"], ["6", "4"]], 2),
     "expected": LS(["0.12499999", "0.12500001", "3", "4", "5", "5.98499999"],
                    ["0.12", "0.13", "3.00", "3.33", "3.67", "3.99"])},
    {"id": "flat-segment", "case": "edge", "covers": ["flat-segment"], "oracle": "flat-segment",
     "input": L(["5", "10", "12.345", "20", "25"], [["0", "0"], ["10", "500"], ["20", "500"], ["30", "800"]], 1),
     "expected": LS(["5", "10", "12.345", "20", "25"], ["250.0", "500.0", "500.0", "500.0", "650.0"])},
    {"id": "volume-decreasing-after-flat", "case": "invalid", "covers": ["flat-segment"], "oracle": "sozlesme",
     "input": L(["5"], [["0", "0"], ["10", "5"], ["20", "5"], ["30", "4.99999999"]], 2)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": G(T(["seviye"], TEK(["0350", "0" * 30 + "50", "1000.00000000", "100.0", "0", "1500"])), "seviye",
                [["000", "0000.0"], ["0100", "0150.00"], ["1000.000", "2400"], ["2000", "4900"]], "litre", 1),
     "expected": SONUC(["seviye", "litre"],
                       EK(TEK(["0350", "0" * 30 + "50", "1000.00000000", "100.0", "0", "1500"]),
                          ["775.0", "75.0", "2400.0", "150.0", "0.0", "3650.0"]))},
    {"id": "duplicate-level", "case": "invalid", "covers": ["equal-decimal-forms"], "oracle": "sozlesme",
     "input": L(["5"], [["0", "0"], ["10", "5"], ["10.0", "6"]], 2)},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match", "unchecked-columns"],
     "oracle": "exact-name-match",
     "input": G(T([" ", "Seviye"], AD_SATIR), " ", IKI, "seviye", 1),
     "expected": SONUC([" ", "Seviye", "seviye"], EK(AD_SATIR, ["1.0", "5.0", "0.0", "3.5"]))},
    {"id": "level-column-case", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": G(T(["Seviye"], [["5"]]), "seviye", IKI, "hacim", 2)},
    # önkoşullar ve şema
    {"id": "decreasing-level", "case": "invalid", "oracle": "sozlesme",
     "input": L(["5"], [["0", "0"], ["10", "5"], ["8", "6"]], 2)},
    {"id": "calibration-item-numbers", "case": "invalid", "oracle": "sozlesme",
     "input": L(["5"], [[0, 0], [10, 5]], 2)},
    {"id": "calibration-item-three", "case": "invalid", "oracle": "sozlesme",
     "input": L(["5"], [["0", "0", "0"], ["10", "5"]], 2)},
    {"id": "level-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": L(["5", ""], IKI, 2)},
    {"id": "level-cell-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": L(["1e3"], [["0", "0"], ["2000", "5"]], 2)},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["olcum", "seviye_mm"], ORNEK1), "seviye_mm", A, "olcum", 1)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**L(["5"], IKI, 2), "extrapolate": False}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in L(["5"], IKI, 2).items() if k != "decimals"}},
]
