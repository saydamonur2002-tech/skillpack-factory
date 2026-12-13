from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "stair-dimension-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute riser height H/n and the Blondel stride value 2r + g for each stair flight, exactly, check "
            "it against an inclusive range given as parameters, and append three columns to the shared table.")
GOVDE = (
    "Her satırda (bir merdiven kolu) kat yüksekliğini rıht sayısına bölerek rıht yüksekliğini (r = H / n), basamak "
    "genişliğiyle Blondel değerini (b = 2r + g) hesaplar, b'nin verilen aralıkta olup olmadığını denetler ve "
    "`riser_height`, `blondel_value`, `blondel_ok` sütunlarını bu sırayla tablonun sonuna ekler. Kaynak: Blondel "
    "adım bağıntısı 2r + g (François Blondel, *Cours d'architecture*, Paris 1675–1683; kamu malı). Aralık "
    "sınırları beceriye gömülmez, parametredir.\n\n"
    "Girdi: `table`, `height_column` (H), `riser_count_column` (n), `tread_column` (g), `blondel_min`, "
    "`blondel_max`; altısı zorunlu, başka alan yok; üç sütun adı birbirinden farklı. H, g ve aralık sınırları aynı "
    "uzunluk birimindedir; birim dönüşümü ve denetimi yoktur. Basamak sayısı (n − 1) hesaplanmaz.\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerlidir). Boş hücre, boşluk, `+`, virgül, binlik ayraç ve üslü gösterim geçersizdir.\n"
    "- H > 0; g > 0; n tam sayı değerli (`18.0` = 18, `17.5` geçersiz) ve ≥ 1.\n"
    "- `blondel_min` ve `blondel_max` JSON metni, ikisi de > 0, `blondel_min` ≤ `blondel_max` (eşitlik geçerli); "
    "satır olmasa da doğrulanır.\n"
    "- r ve b kesin hesaplanır (kayan nokta yok); b kesin r'den hesaplanır. `blondel_min` ≤ b ≤ `blondel_max` "
    "(iki uç dahil) kesin b ile denetlenir: `true` ya da `false`.\n"
    "- `riser_height` ve `blondel_value` 2 kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve "
    "her zaman 2 kesir basamağıyla yazılır (`17` → `17.00`). Yuvarlanmış r ya da b 32'den fazla tam basamak "
    "taşırsa girdi geçersizdir.\n"
    "- Girdi sütunları ve satırları aynen ve aynı sırayla kalır. Üç çıkış adından biri tabloda varsa girdi "
    "geçersizdir. Satırsız tablo: yalnız üç sütun adı eklenir.\n"
    "- Sütun adları birebir eşlenir (harf duyarlı, kırpma yok; `\" \"` geçerli ad, `\"\"` geçersiz). Adı geçmeyen "
    "sütunlar denetlenmez, olduğu gibi taşınır; aynı değerli satırlar ayrı ayrı işlenir.\n\n"
    "Önkoşullar: her satır başlık genişliğinde; adı geçen üç sütun tabloda var. Kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz. Yalnız Blondel aralığı denetlenir; başka merdiven "
    "denetimi yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "height_column", "riser_count_column", "tread_column", "blondel_min", "blondel_max"],
    "description": "Merdiven kolları tablosu, kat yüksekliği, rıht sayısı ve basamak genişliği sütunlarının adları, "
                   "Blondel aralığının alt ve üst ucu (ondalık metin, H ve g ile aynı birim).",
    "properties": {
        "table": TABLO, "height_column": SUTUN_ADI, "riser_count_column": SUTUN_ADI, "tread_column": SUTUN_ADI,
        "blondel_min": {"type": "string", "pattern": ONDALIK},
        "blondel_max": {"type": "string", "pattern": ONDALIK},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["mixed-results", "unit-agnostic"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "no-rows", "param-validity", "positive-height-tread",
            "range-edges", "riser-count-min"]
UCLAR = ["column-name-matching", "decimal-forms", "exact-b-from-exact-r", "exact-comparison", "fixed-two-decimals",
         "half-up-tie", "integer-valued-n", "untouched-columns"]
KAPSAM = {
    "mixed-results": "Sözleşme örneği 1 (cm, 60–64): aralık içi, üstü, üst uçta ve yuvarlanınca 64.00 görünen "
                     "ama aralık dışı kol.",
    "unit-agnostic": "Aynı kural mm ile (600–650): birim dönüşümü yok; aralık içi, altı ve üstü.",
    "range-edges": "b tam `blondel_min` ve tam `blondel_max` `true` (iki uç dahil); 0.01 dışı `false`.",
    "param-validity": "`blondel_min` = `blondel_max` tek noktalı aralık geçerli; `blondel_min` > `blondel_max` "
                      "(0.00000001 farkla da) ve `blondel_min` `0` INVALID_INPUT; `0.00000001` geçerli.",
    "positive-height-tread": "H ve g `0.00000001` geçerli; H `0` ve g `-0.0` INVALID_INPUT.",
    "riser-count-min": "n `1` ve `1.0` geçerli; n `0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yuvarlanmış r ve b geçerli; b'nin 33 basamağa çıkması, toplamayla ya "
                          "da `half_up` yuvarlamasıyla, INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı H, n, g kesin hesaplanır; 9 kesir basamaklı hücre ya da parametre "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; parametreler yine doğrulanır (ters aralık, JSON "
               "sayısı) ve çıkış adı çakışması yine geçersizdir.",
    "half-up-tie": "r ya da b tam yarıda sıfırdan uzağa (50.005 → 50.01, 17.505 → 17.51, 62.005 → 62.01); "
                   "yarıya yakın 17.50495 → 17.50.",
    "exact-comparison": "Karar yuvarlanmamış b ile: 64.00333…, 59.99944…, 59.99875, 59.99999999 `60.00`/`64.00` "
                        "görünür ama `false`; 63.99999999 ve 60.00044… `true`.",
    "exact-b-from-exact-r": "b kesin r'den: 100/3 ile 67.67 (yuvarlanmış r'den 67.66 olurdu); 50.9853/3 ve g "
                            "30.005 ile kesin b 63.9952 `true` (yuvarlanmış r'den 64.005 `false` olurdu).",
    "fixed-two-decimals": "Tam sayı r ve b her zaman 2 kesir basamağıyla: `17.00`, `62.00`, `640.00`; çok küçük "
                          "değer `0.00`.",
    "integer-valued-n": "n `18.0`, `018`, `18.00000000`, `0018.0` hepsi 18; `17.5` ve `18.00000001` "
                        "INVALID_INPUT.",
    "decimal-forms": "`0300`, `300.000`, `028.0`, `016`, parametre `060` ve `64.00` sayısal değeriyle; hücreler "
                     "olduğu gibi kalır.",
    "untouched-columns": "Adı geçmeyen sütunlarda boş, `abc`, ` -x `, `1e3` denetlenmez; yinelenen merdiven kimliği "
                         "ayrı ayrı işlenir.",
    "column-name-matching": "Yalnız boşluktan oluşan `\" \"` adı geçerli sütundur; `h` ile `H`, `g` ile `G` ayrı "
                            "sütunlardır; tabloda yalnız `h` varken `H` INVALID_INPUT.",
}
ORNEK_GECERLI = "mixed-results"
ORNEK_GECERSIZ = "riser-count-zero"
OGRETI = ("Rıht yüksekliği r = H / n ve Blondel değeri b = 2r + g kesin kesirle hesaplanır; b yuvarlanmış r'den "
          "değil kesin r'den bulunur. Aralık denetimi iki uç dahil ve yuvarlanmamış b ile yapılır; bu yüzden "
          "`64.00` yazılan bir b aralık dışı olabilir. Yazılan r ve b 2 kesir basamağına yarımda sıfırdan uzağa "
          "yuvarlanır. Aralık sınırları parametredir, yönetmelik değeri gömülü değildir.")
KAYNAK = ("Blondel adım bağıntısı 2r + g: François Blondel, *Cours d'architecture*, Paris 1675–1683 (kamu malı); "
          "r = H / n genel geometri. Yuvarlama: IEEE 754-2008 roundTiesToAway tanımının 2 ondalık basamağa "
          "uygulanışı. Beklenen sonuçlar beceri koşusundan önce elle (uzun bölme, toplama) hesaplandı; yalnız "
          "aritmetik denetimi için ayrı küçük bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32
BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: r = H / n uzun bölmeyle, b = 2r + g kesin (r'nin yuvarlanmamış hâliyle). Yazımda 3. kesir
basamağından sonrası yarıyla karşılaştırılır; tam yarıda sıfırdan uzağa (`half_up`). Karar yuvarlanmamış b ile:
`blondel_min` ≤ b ≤ `blondel_max`, iki uç dahil. Çıkışta girdi sütunları aynen, sonra `riser_height`,
`blondel_value`, `blondel_ok`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız biçim notu):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Girdide JSON tam sayı alanı yoktur (n de metindir); JCS yazımında `2.0` → `2` dönüşümü bu becerinin
  vektörlerini etkilemez. `"2.0"` metni ise ondalık metindir ve tam sayı değerli n olarak geçerlidir.
- r ve b'nin büyüklüğü için 32 tam basamak dışında üst sınır yoktur; fiziksel olarak anlamsız büyük değerler
  (ör. 3·10^31) yalnız basamak sınırını sınamak için kullanıldı.
- Yalnız kalıp olarak `"0.00"` yazılan r ve b (çok küçük H ve g) sözleşmedeki "her zaman 2 kesir basamağı"
  kuralından çıkar; ayrıca bir alt sınır yoktur.

## mixed-results
Sözleşme örneği 1, cm, aralık 60–64.
M1: 300/18 = 16.6666… → 16.67; b = 33.3333… + 28 = 61.3333… → 61.33; içinde → true.
M2: 280/14 = 20 → 20.00; b = 40 + 30 = 70 → 70.00; 70 > 64 → false.
M3: 272/16 = 17 → 17.00; b = 34 + 30 = 64 → 64.00; üst uç dahil → true.
M4: 51.005/3 = 17.0016666… → 17.00; b = 34.0033333… + 30 = 64.0033333… → 64.00; kesin b > 64 → false.

## unit-agnostic
mm, aralık 600–650.
K1: 2800/16 = 175 → 175.00; b = 350 + 290 = 640 → 640.00 → true.
K2: 3000/17 = 176.470588… → 176.47; b = 352.941176… + 260 = 612.941176… → 612.94 → true.
K3: 3150/18 = 175 → 175.00; b = 350 + 330 = 680 → 680.00 → false (üstü).
K4: 2700/14 = 192.857142… → 192.86; b = 385.714285… + 250 = 635.714285… → 635.71 → true.
K5: 2400/16 = 150 → 150.00; b = 300 + 250 = 550 → 550.00 → false (altı).

## range-edges
H 272, n 16 → r = 17 → 17.00, 2r = 34; aralık 60–64.
g 26 → b 60 → 60.00 true (alt uç). g 30 → 64 → 64.00 true (üst uç). g 25.99 → 59.99 false. g 30.01 → 64.01 false.

## param-validity
Tek noktalı aralık 62–62: H 272, n 16 → 2r = 34. g 28 → b 62 → 62.00 true. g 28.00000001 → 62.00000001 →
62.00, false. g 27.99999999 → 61.99999999 → 62.00, false.
`blondel_min` 64.00000001 > `blondel_max` 64 → INVALID_INPUT. `blondel_min` `0` → INVALID_INPUT.
`blondel_min` 0.00000001 geçerli (bkz. positive-height-tread).

## positive-height-tread
Aralık 0.00000001–0.00000003. H 0.00000001, n 1 → r = 0.00000001 → 0.00.
g 0.00000001 → b = 0.00000003 → 0.00; b = üst uç → true. g 0.00000002 → b = 0.00000004 → 0.00; > üst uç → false.
H `0` (2. satır) → INVALID_INPUT. g `-0.0` (3. satır; `-0` sıfırdır) → INVALID_INPUT.

## riser-count-min
Aralık 60–64. n 1: H 17, g 28 → r 17.00, b = 34 + 28 = 62.00 true. n 1.0: H 16.5, g 29 → r 16.50, b = 33 + 29 =
62.00 true. n 1: H 18.5, g 28 → r 18.50, b = 37 + 28 = 65.00 false. n `0` (2. satır) → INVALID_INPUT.

## integer-digits-max
Aralık 1 – N.99999999 (N = 32 dokuz).
A: H = 3·10^31 (32 basamak), n 1, g 1 → r = 3·10^31 → `30000000000000000000000000000000.00`;
b = 6·10^31 + 1 → `60000000000000000000000000000001.00` (32 basamak) → true.
B: H = N.99, n 2 → r = 49999999999999999999999999999999.995 → tam yarı → 5·10^31 →
`50000000000000000000000000000000.00` (32 basamak); b = N.99 + 0.00499999 = N.99499999 → 3. basamak 4 → `N.99`
(32 basamak); ≤ N.99999999 → true.
Aşım: H = 5·10^31, n 1, g 1 → b = 10^32 + 1 (33 basamak) → INVALID_INPUT.
Yuvarlamayla aşım: H = N.99, n 2, g 0.005 → b = N.995 → tam yarı → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
Aralık 60–64.
F1: H 272.00000001, n 16 → r = 17.000000000625 → 17.00; b = 34.00000000125 + 30 = 64.00000000125 → 64.00;
> 64 → false.
F2: H 272, n 16, g 29.99999999 → b = 63.99999999 → 64.00; ≤ 64 → true.
F3: H 300, n 18.00000000 (= 18), g 28.00000001 → r 16.67; b = 61.3333… + 0.00000001 = 61.33333334… → 61.33 true.
9 kesir basamaklı g `30.000000001` → INVALID_INPUT. `blondel_max` `64.000000001` → INVALID_INPUT.

## no-rows
Sözleşme örneği 3: columns H, n, g; 60–64 → columns H, n, g, riser_height, blondel_value, blondel_ok; rows [].
Satırsızken `blondel_min` 65 > `blondel_max` 64 → INVALID_INPUT; `blondel_min` JSON sayısı 60 → INVALID_INPUT;
tabloda `blondel_ok` sütunu → INVALID_INPUT.

## half-up-tie
Aralık 60–64.
a: 100.01/2 = 50.005 → 50.01; b = 100.01 + 10 = 110.01 → 110.01 (yuvarlanmış r'den 110.02 olurdu); false.
b: 35.01/2 = 17.505 → 17.51; b = 35.01 + 28 = 63.01 → true.
c: 34/2 = 17 → 17.00; b = 34 + 28.005 = 62.005 → tam yarı → 62.01; true.
d: 35.01/2 = 17.505 → 17.51; b = 35.01 + 28.005 = 63.015 → 63.02; true.
e: 35.0099/2 = 17.50495 → 3. basamak 4 → 17.50; b = 35.0099 + 28 = 63.0099 → 63.01; true.
f: 52.515/3 = 17.505 → 17.51; b = 35.01 + 28 = 63.01; true.

## exact-comparison
Aralık 60–64.
E1: 51.005/3 → 17.00; b = 64.00333… → 64.00, false.
E2: 283/18 = 15.72222… → 15.72; b = 31.44444… + 28.556 = 60.000444… → 60.00, true.
E3: 283/18 → 15.72; b = 31.44444… + 28.555 = 59.999444… → 60.00, false.
E4: 269.99/16 = 16.874375 → 16.87; b = 33.74875 + 26.25 = 59.99875 → 60.00, false.
E5: 272/16 = 17 → 17.00; b = 34 + 25.99999999 = 59.99999999 → 60.00, false.

## exact-b-from-exact-r
Aralık 60–64.
X1: 100/3 = 33.333… → 33.33; b = 66.666… + 1 = 67.666… → 67.67 (2 × 33.33 + 1 = 67.66 değil); false.
X2: 290/3 = 96.666… → 96.67; b = 193.333… + 28 = 221.333… → 221.33 (2 × 96.67 + 28 = 221.34 değil); false.
X3: 50.9853/3 = 16.9951 → 17.00; b = 33.9902 + 30.005 = 63.9952 → 64.00; ≤ 64 → true
(2 × 17.00 + 30.005 = 64.005 olsaydı false olurdu).

## integer-valued-n
Aralık 60–64; H 300, g 28; n `18.0`, `018`, `18.00000000`, `0018.0` hepsi 18 → 16.67, 61.33, true.
n `17.5` (2. satır) → INVALID_INPUT. n `18.00000001` → INVALID_INPUT.

## decimal-forms
`blondel_min` `060` = 60, `blondel_max` `64.00` = 64.
D1: 0300 / 18, g 028.0 → 16.67, 61.33, true. D2: 300.000 / 018, g 28 → 16.67, 61.33, true.
D3: 0272.0 / 16.0, g 030 → 17.00, 64.00, true (üst uç). D4: 0272 / 016, g 026.00 → 17.00, 60.00, true (alt uç).
Hücreler yazıldığı gibi kalır.

## untouched-columns
Aralık 60–64. Sütunlar merdiven, not, H, n, g, kat. `not` ve `kat` sütunlarındaki boş, `abc`, ` -x `, `1e3`
denetlenmez. İki `M1` satırı (300/18, g 28) ayrı ayrı 16.67, 61.33, true; M2 (280/14, g 30) 20.00, 70.00, false.

## column-name-matching
Aralık 60–64. Sütunlar `h`, `H`, `" "`, `G`, `g`; H = `H`, n = `" "`, g = `g`. `h` ve `G` adı geçmediği için
denetlenmez (`x`, boş, `abc`).
1. satır: 272 / 16, g 30 → 17.00, 64.00, true. 2. satır: 51 / 3, g 28 → 17.00, 62.00, true.
Tabloda yalnız `h` varken `height_column` `H` → INVALID_INPUT.

## fixed-two-decimals
Tam sayı r ve b: 17 → `17.00`, 62 → `62.00`, 640 → `640.00`, 175 → `175.00` (column-name-matching,
unit-agnostic, riser-count-min). 0.00000003 → `0.00` (positive-height-tread).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C = ["kol", "H", "n", "g"]
CO = C + ["riser_height", "blondel_value", "blondel_ok"]


def S(satirlar, mn="60", mx="64", sutunlar=C, h="H", n="n", g="g"):
    return {"table": T(sutunlar, satirlar), "height_column": h, "riser_count_column": n, "tread_column": g,
            "blondel_min": mn, "blondel_max": mx}


def SONUC(satirlar, sonuclar, sutunlar=C):
    return {"table": T(sutunlar + ["riser_height", "blondel_value", "blondel_ok"],
                       [s + list(r) for s, r in zip(satirlar, sonuclar)])}


ORNEK1 = [["M1", "300", "18", "28"], ["M2", "280", "14", "30"], ["M3", "272", "16", "30"],
          ["M4", "51.005", "3", "30"]]
MM_C = ["kol", "kat_mm", "riht", "basis_mm"]
MM = [["K1", "2800", "16", "290"], ["K2", "3000", "17", "260"], ["K3", "3150", "18", "330"],
      ["K4", "2700", "14", "250"], ["K5", "2400", "16", "250"]]
UC = [["R1", "272", "16", "26"], ["R2", "272", "16", "30"], ["R3", "272", "16", "25.99"],
      ["R4", "272", "16", "30.01"]]
NOKTA = [["P1", "272", "16", "28"], ["P2", "272", "16", "28.00000001"], ["P3", "272", "16", "27.99999999"]]
MINIK = [["T1", "0.00000001", "1", "0.00000001"], ["T2", "0.00000001", "1", "0.00000002"]]
BIR = [["B1", "17", "1", "28"], ["B2", "16.5", "1.0", "29"], ["B3", "18.5", "1", "28"]]
BUYUK = [["A", "3" + "0" * 31, "1", "1"], ["B", N32 + ".99", "2", "0.00499999"]]
KESIR = [["F1", "272.00000001", "16", "30"], ["F2", "272", "16", "29.99999999"],
         ["F3", "300", "18.00000000", "28.00000001"]]
YARI = [["a", "100.01", "2", "10"], ["b", "35.01", "2", "28"], ["c", "34", "2", "28.005"],
        ["d", "35.01", "2", "28.005"], ["e", "35.0099", "2", "28"], ["f", "52.515", "3", "28"]]
KESIN = [["E1", "51.005", "3", "30"], ["E2", "283", "18", "28.556"], ["E3", "283", "18", "28.555"],
         ["E4", "269.99", "16", "26.25"], ["E5", "272", "16", "25.99999999"]]
KR = [["X1", "100", "3", "1"], ["X2", "290", "3", "28"], ["X3", "50.9853", "3", "30.005"]]
TAMN = [["N1", "300", "18.0", "28"], ["N2", "300", "018", "28"], ["N3", "300", "18.00000000", "28"],
        ["N4", "300", "0018.0", "28"]]
BICIM = [["D1", "0300", "18", "028.0"], ["D2", "300.000", "018", "28"], ["D3", "0272.0", "16.0", "030"],
         ["D4", "0272", "016", "026.00"]]
DOKUN_C = ["merdiven", "not", "H", "n", "g", "kat"]
DOKUN = [["M1", "", "300", "18", "28", "1"], ["M1", "abc", "300", "18", "28", ""],
         ["M2", " -x ", "280", "14", "30", "1e3"]]
AD_C = ["h", "H", " ", "G", "g"]
ADLAR = [["x", "272", "16", "", "30"], ["", "51", "3", "abc", "28"]]
GECERLI_SATIR = ["M1", "300", "18", "28"]
VEKTORLER = [
    {"id": "mixed-results", "case": "typical", "covers": ["exact-comparison", "mixed-results", "range-edges"],
     "oracle": "mixed-results", "input": S(ORNEK1),
     "expected": SONUC(ORNEK1, [("16.67", "61.33", "true"), ("20.00", "70.00", "false"),
                                ("17.00", "64.00", "true"), ("17.00", "64.00", "false")])},
    {"id": "unit-agnostic", "case": "typical", "covers": ["fixed-two-decimals", "unit-agnostic"],
     "oracle": "unit-agnostic",
     "input": S(MM, "600", "650", MM_C, "kat_mm", "riht", "basis_mm"),
     "expected": SONUC(MM, [("175.00", "640.00", "true"), ("176.47", "612.94", "true"),
                            ("175.00", "680.00", "false"), ("192.86", "635.71", "true"),
                            ("150.00", "550.00", "false")], MM_C)},
    # sınırlar
    {"id": "range-edges", "case": "boundary", "covers": ["range-edges"], "oracle": "range-edges",
     "input": S(UC),
     "expected": SONUC(UC, [("17.00", "60.00", "true"), ("17.00", "64.00", "true"), ("17.00", "59.99", "false"),
                            ("17.00", "64.01", "false")])},
    {"id": "single-point-range", "case": "boundary", "covers": ["exact-comparison", "param-validity", "range-edges"],
     "oracle": "param-validity", "input": S(NOKTA, "62", "62"),
     "expected": SONUC(NOKTA, [("17.00", "62.00", "true"), ("17.00", "62.00", "false"),
                               ("17.00", "62.00", "false")])},
    {"id": "param-min-above-max", "case": "invalid", "covers": ["param-validity"], "oracle": "sozlesme",
     "input": S([GECERLI_SATIR], "64.00000001", "64")},
    {"id": "param-min-zero", "case": "invalid", "covers": ["param-validity"], "oracle": "sozlesme",
     "input": S([GECERLI_SATIR], "0", "64")},
    {"id": "tiny-positive", "case": "boundary",
     "covers": ["fixed-two-decimals", "param-validity", "positive-height-tread", "range-edges"],
     "oracle": "positive-height-tread", "input": S(MINIK, "0.00000001", "0.00000003"),
     "expected": SONUC(MINIK, [("0.00", "0.00", "true"), ("0.00", "0.00", "false")])},
    {"id": "height-zero", "case": "invalid", "covers": ["positive-height-tread"], "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "0", "18", "28"]])},
    {"id": "tread-negative-zero", "case": "invalid", "covers": ["positive-height-tread"], "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "280", "14", "30"], ["M3", "272", "16", "-0.0"]])},
    {"id": "riser-count-one", "case": "boundary", "covers": ["fixed-two-decimals", "riser-count-min"],
     "oracle": "riser-count-min", "input": S(BIR),
     "expected": SONUC(BIR, [("17.00", "62.00", "true"), ("16.50", "62.00", "true"),
                             ("18.50", "65.00", "false")])},
    {"id": "riser-count-zero", "case": "invalid", "covers": ["riser-count-min"], "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "280", "0", "30"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": S(BUYUK, "1", N32 + ".99999999"),
     "expected": SONUC(BUYUK, [("3" + "0" * 31 + ".00", "6" + "0" * 30 + "1.00", "true"),
                               ("5" + "0" * 31 + ".00", N32 + ".99", "true")])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": S([["A", "5" + "0" * 31, "1", "1"]], "1", N32)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": S([["B", N32 + ".99", "2", "0.005"]], "1", N32)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["exact-comparison", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": S(KESIR),
     "expected": SONUC(KESIR, [("17.00", "64.00", "false"), ("17.00", "64.00", "true"),
                               ("16.67", "61.33", "true")])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "272", "16", "30.000000001"]])},
    {"id": "fraction-digits-over-param", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": S([GECERLI_SATIR], "60", "64.000000001")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": S([], sutunlar=["H", "n", "g"]),
     "expected": {"table": T(["H", "n", "g", "riser_height", "blondel_value", "blondel_ok"], [])}},
    {"id": "no-rows-min-above-max", "case": "invalid", "covers": ["no-rows", "param-validity"],
     "oracle": "sozlesme", "input": S([], "65", "64", ["H", "n", "g"])},
    {"id": "no-rows-min-number", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": S([], 60, "64", ["H", "n", "g"])},
    {"id": "no-rows-output-column-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": S([], sutunlar=["H", "n", "g", "blondel_ok"])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["exact-b-from-exact-r", "half-up-tie"],
     "oracle": "half-up-tie", "input": S(YARI),
     "expected": SONUC(YARI, [("50.01", "110.01", "false"), ("17.51", "63.01", "true"),
                              ("17.00", "62.01", "true"), ("17.51", "63.02", "true"),
                              ("17.50", "63.01", "true"), ("17.51", "63.01", "true")])},
    {"id": "exact-comparison", "case": "edge", "covers": ["exact-comparison"], "oracle": "exact-comparison",
     "input": S(KESIN),
     "expected": SONUC(KESIN, [("17.00", "64.00", "false"), ("15.72", "60.00", "true"),
                               ("15.72", "60.00", "false"), ("16.87", "60.00", "false"),
                               ("17.00", "60.00", "false")])},
    {"id": "exact-b-from-exact-r", "case": "edge", "covers": ["exact-b-from-exact-r", "exact-comparison"],
     "oracle": "exact-b-from-exact-r", "input": S(KR),
     "expected": SONUC(KR, [("33.33", "67.67", "false"), ("96.67", "221.33", "false"),
                            ("17.00", "64.00", "true")])},
    {"id": "integer-valued-n", "case": "edge", "covers": ["integer-valued-n"], "oracle": "integer-valued-n",
     "input": S(TAMN), "expected": SONUC(TAMN, [("16.67", "61.33", "true")] * 4)},
    {"id": "non-integer-n", "case": "invalid", "covers": ["integer-valued-n"], "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "300", "17.5", "28"]])},
    {"id": "non-integer-n-tiny", "case": "invalid", "covers": ["integer-valued-n"], "oracle": "sozlesme",
     "input": S([["M1", "300", "18.00000001", "28"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "integer-valued-n", "range-edges"],
     "oracle": "decimal-forms", "input": S(BICIM, "060", "64.00"),
     "expected": SONUC(BICIM, [("16.67", "61.33", "true"), ("16.67", "61.33", "true"),
                               ("17.00", "64.00", "true"), ("17.00", "60.00", "true")])},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": S(DOKUN, sutunlar=DOKUN_C),
     "expected": SONUC(DOKUN, [("16.67", "61.33", "true"), ("16.67", "61.33", "true"),
                               ("20.00", "70.00", "false")], DOKUN_C)},
    {"id": "column-name-matching", "case": "edge", "covers": ["column-name-matching", "fixed-two-decimals"],
     "oracle": "column-name-matching", "input": S(ADLAR, sutunlar=AD_C, h="H", n=" ", g="g"),
     "expected": SONUC(ADLAR, [("17.00", "64.00", "true"), ("17.00", "62.00", "true")], AD_C)},
    # önkoşullar ve şema
    {"id": "column-case-mismatch", "case": "invalid", "covers": ["column-name-matching"], "oracle": "sozlesme",
     "input": S([["300", "18", "28"]], sutunlar=["h", "n", "g"], h="H")},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": S([GECERLI_SATIR], h="H", g="H")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": S([GECERLI_SATIR + ["16.67"]], sutunlar=C + ["riser_height"])},
    {"id": "height-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "+280", "14", "30"]])},
    {"id": "tread-empty", "case": "invalid", "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "280", "14", ""]])},
    {"id": "riser-count-negative", "case": "invalid", "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "280", "-2", "30"]])},
    {"id": "max-null", "case": "invalid", "oracle": "sozlesme", "input": S([GECERLI_SATIR], "60", None)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": S([GECERLI_SATIR, ["M2", "280", "14"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in S([GECERLI_SATIR]).items() if k != "blondel_max"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**S([GECERLI_SATIR]), "max_riser": "19"}},
]
