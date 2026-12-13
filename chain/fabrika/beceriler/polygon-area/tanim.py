from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "polygon-area"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the exact area of each polygon in a vertex coordinate table with the Gauss shoelace formula "
            "and return one rounded half-up row per polygon. Use it for parcel, floor and plate area reports.")
GOVDE = (
    "Köşe koordinatları tablosundan her çokgenin alanını Gauss (ayakkabı bağı) formülüyle hesaplar ve çokgen başına "
    "bir satırlık yeni tablo döndürür: A = |Σ (xᵢ·yᵢ₊₁ − xᵢ₊₁·yᵢ)| / 2, toplam i = 1…k üzerinden ve son köşeden "
    "sonra birinci köşeye dönülerek (xₖ₊₁ = x₁, yₖ₊₁ = y₁).\n\n"
    "Girdi: `table`, `polygon_column`, `x_column`, `y_column` ve `decimals` (0–8 JSON tam sayısı); beş alanın hepsi "
    "zorunludur, başka alan yoktur; üç sütun adı birbirinden farklıdır.\n\n"
    "- Bir satır = bir köşe. Köşe sırası satır sırasıdır: bir çokgenin köşeleri, o kimliği taşıyan satırların "
    "tablodaki sırasıyla alınır; satırların bitişik olması gerekmez. Sıra no sütunu yoktur; satır sırasını değiştiren "
    "bir adım bu becerinin önüne konmamalıdır.\n"
    "- Kimlik eşitliği birebir dizgi eşitliğidir (harf duyarlı, kırpma yok); yalnız boşluktan oluşan kimlik geçerlidir, "
    "boş kimlik hücresi (`\"\"`) geçersizdir.\n"
    "- Koordinatlar ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerlidir); negatif ve sıfır geçerlidir. x ve y aynı uzunluk birimindedir, alan o birimin karesidir; birim "
    "dönüşümü ve denetimi yoktur.\n"
    "- Her çokgende en az 3 köşe (satır) bulunur. Çokgen otomatik kapatılır; sonda yinelenen ilk köşe silinmez, sıfır "
    "katkı verir ve köşe sayısına sayılır. Ardışık aynı köşeler ve aynı doğru üzerindeki köşeler geçerlidir; alan "
    "`0` çıkabilir.\n"
    "- Yön alanı değiştirmez (mutlak değer). Kendini kesen çokgen denetlenmez: formülün verdiği işaretli alt alanlar "
    "farkının mutlak değeri yazılır. Delikli ya da çok parçalı çokgen desteklenmez.\n"
    "- Hesap kesindir (kayan nokta yok); yuvarlama yalnız en sonda, mutlak değerden sonra bir kez, `decimals` kesir "
    "basamağına `half_up` (tam yarıda sıfırdan uzağa) ile yapılır. `area` her zaman tam `decimals` kesir basamağıyla "
    "yazılır (`decimals` 0 ise nokta yok); negatif ya da `-0` yazılmaz.\n"
    "- Çıkış sütunları sırasıyla `polygon_column` (girdideki adıyla) ve `area`; satırlar kimliklerin tabloda ilk "
    "görüldüğü sırayla, her kimlik bir kez. `polygon_column` `area` adını taşıyorsa girdi geçersizdir; tablodaki başka "
    "bir `area` sütunu sorun değildir. Satırsız tablo: `decimals` yine doğrulanır, satırsız sonuç.\n"
    "- Yuvarlanmış alan 32'den fazla tam basamak taşıyorsa bütün girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen üç sütun tabloda birebir adla vardır. Adı geçmeyen "
    "sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da tek bir çokgen bütün girdiyi INVALID_INPUT yapar; "
    "kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "polygon_column", "x_column", "y_column", "decimals"],
    "description": "Köşe tablosu, çokgen kimliği, x ve y sütunlarının adları ve alanın kesir basamağı.",
    "properties": {
        "table": TABLO, "polygon_column": SUTUN_ADI, "x_column": SUTUN_ADI, "y_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["irregular-parcel", "mixed-row-order"]
SINIRLAR = ["coordinate-pattern", "decimals-range", "integer-digits-max", "no-rows", "vertex-count-min"]
UCLAR = ["closing-vertex-repeated", "degenerate-zero-area", "exact-arithmetic", "first-seen-order", "half-up-tie",
         "id-exact-equality", "orientation", "self-intersecting", "unused-columns"]
KAPSAM = {
    "mixed-row-order": "Sözleşme örneği 1: iki çokgenin satırları karışık sıralı; köşeler kimlik başına satır "
                       "sırasıyla alınır.",
    "irregular-parcel": "Ondalık ve negatif koordinatlı beş köşeli parsel ile saat yönünde dikdörtgen, satırları "
                        "araya karışık.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1, metin `\"2\"` ve `true` INVALID_INPUT, satırsız "
                      "tabloda da.",
    "vertex-count-min": "Tam 3 satırlı çokgen ve kapanış yinelemesiyle 3 satıra ulaşan çokgen geçerli; 2 ya da 1 "
                        "satırlı tek çokgen bütün girdiyi INVALID_INPUT yapar.",
    "integer-digits-max": "Yuvarlanmış alan 32 tam basamakta geçerli; yuvarlamayla ya da doğrudan 33 basamak "
                          "INVALID_INPUT. Ara terimlerin büyüklüğü sınıra girmez.",
    "coordinate-pattern": "`-0`, baştaki sıfırlar, 8 kesir basamağı ve 32 tam basamak geçerli; boş, virgül, boşluk, "
                          "`+`, üslü, 9 kesir ve 33 tam basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: `[polygon_column, \"area\"]` sütunlu satırsız sonuç; `decimals` yine doğrulanır.",
    "closing-vertex-repeated": "İlk köşe sonda yinelenmiş çokgen: yineleme sıfır katkı verir, alan değişmez.",
    "degenerate-zero-area": "Doğrudaş köşeler, tek noktaya çakışan köşeler ve ardışık yinelenen köşe geçerli; alan "
                            "`0` ya da değişmeden.",
    "exact-arithmetic": "Kayan noktanın şaşırdığı değerler: 1.005 → `1.01`; 3·10^15 kenarında birim kare → `1.00`.",
    "first-seen-order": "Çıkış satırları kimliklerin ilk görüldüğü sırayla, ada göre sıralanmaz.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.5 → 1, 1.5 → 2, 2.5 → 3 (çifte değil), saat yönünde 2.5 → 3; 0.0005 → "
                   "0.001; 8. basamakta yarı ve yarının hemen altı.",
    "id-exact-equality": "`A`, `a`, `A ` ve ` ` dört ayrı çokgendir.",
    "orientation": "Aynı üçgen saat yönü tersi ve saat yönünde aynı alanı verir; negatif koordinatlar.",
    "self-intersecting": "Kelebek çokgenler: formül alt alanların farkını verir (2 ve 0), geometrik alan değil.",
    "unused-columns": "Adı geçmeyen sütunlardaki boş ve sayı olmayan hücreler denetlenmez, çıkışa girmez; tabloda "
                      "ayrıca `area` sütunu ve yalnız boşluktan oluşan sütun adı ` ` geçerli; ad eşleşmesi harf "
                      "duyarlı.",
}
ORNEK_GECERLI = "mixed-row-order"
ORNEK_GECERSIZ = "vertex-two"
OGRETI = ("Her kimliğin köşeleri satır sırasıyla alınır ve son köşeden ilk köşeye dönülerek kapatılır. Ayakkabı "
          "bağı toplamı kesin kesirle hesaplanır, mutlak değeri ikiye bölünür ve yalnız sonda bir kez yarıda "
          "sıfırdan uzağa yuvarlanır. Yön alanı değiştirmez; kendini kesen çokgende sonuç alt alanların farkıdır. "
          "Üçten az köşeli tek bir çokgen ya da tek bir bozuk koordinat bütün girdiyi reddeder.")
KAYNAK = ("Alan formülü: Gauss alan formülü (ayakkabı bağı ya da ölçmeci formülü; Meister 1769, Gauss 1795; kamu "
          "malı genel matematik bilgisi). Beklenen alanlar beceri koşusundan önce elle, her köşe çifti için "
          "xᵢ·yᵢ₊₁ − xᵢ₊₁·yᵢ terimi ayrı ayrı yazılarak hesaplandı; terimler ve toplamlar yalnız aritmetik "
          "denetimi için `fractions.Fraction` ile karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her köşe çifti için terim xᵢ·yᵢ₊₁ − xᵢ₊₁·yᵢ (son terim son köşeden ilk köşeye) yazıldı, terimler
toplandı, mutlak değer ikiye bölündü, sonra `decimals` basamağında kalan kısım yarıyla karşılaştırılıp `half_up`
(tam yarıda sıfırdan uzağa) yuvarlandı. Sonuç `{"table": {"columns": [polygon_column, "area"], "rows": [...]}}`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da bilerek sınanmadı):
- `decimals` için JSON `2.0` geçersiz sayılır (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı. `"2"`, `true`, `9`, `-1` sınandı.
- Ara terimlerin ya da toplamın 32 basamağı aşması sınır değildir; sözleşme sınırı yalnız yuvarlanmış alana koyar
  (`integer-digits-max` vektöründe ara terim −2·N 33 basamaklıdır, alan 0).
- Sözleşmenin sessiz kaldığı iki nokta için vektör yazılmadı: `x_column` ya da `y_column` adının `area` olması
  (yalnız `polygon_column` için kural var) ve kimliklerde Unicode normalleştirme (birebir dizgi eşitliği dışında).

## mixed-row-order
Sözleşme örneği 1, `decimals` 2. A: (0,0), (10,0), (10,5), (0,5) → 0, 50, 50, 0 → 100 → 50 → `50.00`.
B: (0,0), (0,3), (4,0) → 0, −12, 0 → |−12| / 2 = 6 → `6.00`. `not` sütunu çıkışa girmez.

## irregular-parcel
`decimals` 2, sütunlar parsel, x, y; P1 ve P2 satırları araya karışık.
P1 köşeleri (12.5, −3.25), (40.75, −1.5), (45.2, 18.4), (20.05, 25.6), (−4.8, 10.3):
t1 = 12.5·(−1.5) − 40.75·(−3.25) = −18.75 + 132.4375 = 113.6875
t2 = 40.75·18.4 − 45.2·(−1.5) = 749.8 + 67.8 = 817.6
t3 = 45.2·25.6 − 20.05·18.4 = 1157.12 − 368.92 = 788.2
t4 = 20.05·10.3 − (−4.8)·25.6 = 206.515 + 122.88 = 329.395
t5 = (−4.8)·(−3.25) − 12.5·10.3 = 15.6 − 128.75 = −113.15
Toplam 1935.7325 → 967.86625 → 3. basamak 6 → `967.87`.
P2 (saat yönü) (−10, −10), (−10, 5.5), (8.25, 5.5), (8.25, −10): −155, −100.375, −127.875, −182.5 → −565.75 →
282.875 (= 18.25 × 15.5) → tam yarı → `282.88`.

## decimals-range
Örnek 1 girdisi `decimals` 0 → `50`, `6` (nokta yok).
`decimals` 8: Y1 (0,0), (1,0), (0, 0.00000001) → 0, 0.00000001, 0 → 0.000000005 → tam yarı → `0.00000001`.
Y2 (0,0), (0.99999999, 0), (0, 0.00000001) → 0.0000000099999999 → 0.00000000499999995 → yarının altı →
`0.00000000`. Y3 (0,0), (3,0), (0,1) → 3 → 1.5 → `1.50000000`.
`decimals` 9, −1, `"2"`, `true` → INVALID_INPUT; satırsız tabloda `decimals` 9 → INVALID_INPUT.

## vertex-count-min
`decimals` 0. V3 (0,0), (4,0), (0,3) → 0, 12, 0 → 6 → `6`. Z (0,0), (1,1), (0,0): üç satır (sonuncusu kapanış
yinelemesi) → 0, 0, 0 → `0`.
Geçersiz: geçerli bir üçgenin yanında yalnız 2 satırlı Q (0,0), (1,0); yalnız 1 satırlı çokgen.

## integer-digits-max
`decimals` 1. G (0,0), (20000000000000000, 1), (1, 10000000000000000): t1 = 0; t2 = 2·10^16·10^16 − 1·1 =
2·10^32 − 1; t3 = 1·0 − 0·10^16 = 0 → alan 10^32 − 0.5 = 99999999999999999999999999999999.5 (32 dokuz) → 32 tam
basamak → `99999999999999999999999999999999.5`.
N = 32 dokuz. C (N,0), (N,1), (N,2) doğrudaş: N·1 − N·0 = N; N·2 − N·1 = N; N·0 − N·2 = −2N → 0 → `0.0`
(32 tam basamaklı koordinat geçerli; ara terim 33 basamak).
Aynı G, `decimals` 0 → half_up → 10^32 (33 basamak) → INVALID_INPUT.
(0,0), (20000000000000000, 0), (0, 10000000000000000) → 2·10^32 / 2 = 10^32 (33 basamak), `decimals` 2 →
INVALID_INPUT.

## coordinate-pattern
`decimals` 8. C (−0, −0), (004, 0), (0, 002.50000000) = (0,0), (4,0), (0,2.5) → 0, 10, 0 → 5 → `5.00000000`.
E (0,0), (0.00000002, 0), (0,1) → 0.00000002 / 2 = 0.00000001 → `0.00000001`.
Geçersiz (her biri ikinci çokgende, ilk çokgen geçerliyken): `1.000000001` (9 kesir), 33 tam basamak (1 ve 32
sıfır), `+1`, `1,5`, ` 3`, boş hücre, `1e3`.

## no-rows
columns [p, x, y], rows [], `decimals` 2 → columns [p, area], rows [].

## contract-example-2
Sözleşme örneği 2, `decimals` 3. T: 0, 0.001, 0 → 0.0005 → `0.001`. R (5 satır, son satır kapanış yinelemesi): 0,
2, 2, 0, 0 → 2 → `2.000`. K kelebek: 0, −4, 4, 0 → 0 → `0.000`.

## half-up-tie
`decimals` 0. H1 (0,0), (1,0), (0,1) → 0.5 → `1`. H2 (0,0), (3,0), (0,1) → 1.5 → `2`. H3 (0,0), (5,0), (0,1) → 2.5
→ `3` (çifte yuvarlama 2 verirdi). H4 saat yönünde (0,0), (0,1), (5,0) → 0, −5, 0 → |−5| / 2 = 2.5 → `3`.

## exact-arithmetic
`decimals` 2. F1 (0,0), (2.01,0), (0,1) → 0, 2.01, 0 → 1.005 → tam yarı → `1.01` (ikili kayan nokta 1.00 verir).
F2 X = 3000000000000000: (X,X), (X+1,X), (X+1,X+1), (X,X+1) → −X, X+1, X+1, −X → 2 → 1 → `1.00`.

## id-exact-equality
`decimals` 1; kimlikler `a`, `A`, ` `, `A ` bu sırayla ilk görülür. A (0,0), (1,0), (0,1) → 0.5; a (0,0), (2,0),
(0,1) → 1.0; `A ` (0,0), (3,0), (0,1) → 1.5; ` ` (0,0), (4,0), (0,1) → 2.0.
Çıkış: a 1.0, A 0.5, ` ` 2.0, `A ` 1.5.
Geçersiz: kimlik hücresi boş.

## orientation
`decimals` 2. ccw (−2,−1), (3,−1), (3,4) → 5, 15, 5 → 25 → `12.50`. cw (−2,−1), (3,4), (3,−1) → −5, −15, −5 →
|−25| / 2 → `12.50`.

## self-intersecting
`decimals` 2. W (0,0), (4,0), (0,2), (2,2) → 0, 8, −4, 0 → 4 → `2.00`. Kenarlar (4/3, 4/3)'te kesişir: alt üçgen
8/3, üst üçgen 2/3 ters yönde; formül 8/3 − 2/3 = 2 verir, geometrik alan 10/3 değil. K kelebek (sözleşme): 0 →
`0.00`.

## degenerate-zero-area
`decimals` 2. L (0,0), (1,1), (2,2) → 0, 0, 0 → `0.00`. S (1,1), (1,1), (1,1) → `0.00`. D (0,0), (2,0), (2,0),
(2,2), (0,2) → 0, 0, 4, 4, 0 → 8 → 4 → `4.00` (ardışık yinelenen köşe alanı değiştirmez).

## unused-columns
`decimals` 2. Sütunlar not, ` `, X, x, y, area; `polygon_column` ` `, `x_column` x, `y_column` y. not, X ve area
hücreleri boş, `abc`, `1,5` gibi değerler taşır ve denetlenmez. Kimlikler z, b, a sırasıyla ilk görülür.
z dikdörtgen (0,0), (6,0), (6,1), (0,1) → 0, 6, 6, 0 → 12 → `6.00`. b saat yönünde (0,0), (0,2), (2,0) → 0, −4, 0
→ `2.00`. a (0,0), (1,0), (0,1) → `0.50`. Çıkış sütunları [` `, area]; sıra z, b, a (ada göre değil).

## sozlesme
Şema ve alanlar arası kurallar: `polygon_column` `area`; `x_column` = `y_column`; `polygon_column` = `x_column`;
tabloda olmayan sütun (`X`, tabloda yalnız `x` var); satır genişliği farklı; fazladan alan `order_column`; eksik
`decimals`. Hepsi INVALID_INPUT, çıkış 2.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
PXY = ["p", "x", "y"]


def PA(satirlar, ondalik=2, sutunlar=PXY, cokgen="p", x="x", y="y"):
    return {"table": T(sutunlar, satirlar), "polygon_column": cokgen, "x_column": x, "y_column": y,
            "decimals": ondalik}


def SONUC(satirlar, cokgen="p"):
    return {"table": T([cokgen, "area"], satirlar)}


def K(ad, kose):
    return [[ad, x, y] for x, y in kose]


ORNEK1 = [["A", "0", "0", ""], ["A", "10", "0", ""], ["B", "0", "0", "ucgen"], ["A", "10", "5", ""],
          ["B", "0", "3", ""], ["A", "0", "5", ""], ["B", "4", "0", ""]]
OB = ["blok", "x", "y", "not"]
ORNEK2 = [["T", "0", "0"], ["T", "1", "0"], ["T", "0", "0.001"],
          ["R", "0", "0"], ["R", "2", "0"], ["R", "2", "1"], ["R", "0", "1"], ["R", "0", "0"],
          ["K", "0", "0"], ["K", "2", "2"], ["K", "2", "0"], ["K", "0", "2"]]
P1 = K("P1", [("12.5", "-3.25"), ("40.75", "-1.5"), ("45.2", "18.4"), ("20.05", "25.6"), ("-4.8", "10.3")])
P2 = K("P2", [("-10", "-10"), ("-10", "5.5"), ("8.25", "5.5"), ("8.25", "-10")])
PARSEL = [P1[0], P1[1], P2[0], P1[2], P2[1], P2[2], P1[3], P2[3], P1[4]]
UCGEN = K("U", [("0", "0"), ("4", "0"), ("0", "3")])
N = "9" * 32
X0, X1 = "3000000000000000", "3000000000000001"
G = K("G", [("0", "0"), ("20000000000000000", "1"), ("1", "10000000000000000")])


def KOORD(deger):
    return PA(UCGEN + K("V", [("0", "0"), ("1", "0"), ("0", deger)]))


KIMLIK = [["a", "0", "0"], ["A", "0", "0"], [" ", "0", "0"], ["A ", "0", "0"], ["a", "2", "0"], ["A", "1", "0"],
          [" ", "4", "0"], ["A ", "3", "0"], ["A ", "0", "1"], [" ", "0", "1"], ["A", "0", "1"], ["a", "0", "1"]]
BOS = ["not", " ", "X", "x", "y", "area"]
BOS_SATIR = [["", "z", "abc", "0", "0", ""], ["x", "b", "", "0", "0", "1,5"], ["1,5", "z", "-", "6", "0", "abc"],
             ["", "a", "", "0", "0", ""], ["abc", "b", "1e3", "0", "2", " "], ["", "z", "", "6", "1", ""],
             ["", "a", "", "1", "0", ""], ["", "b", "", "2", "0", ""], ["", "z", "", "0", "1", ""],
             ["", "a", "", "0", "1", ""]]
VEKTORLER = [
    {"id": "mixed-row-order", "case": "typical", "covers": ["mixed-row-order", "unused-columns"],
     "oracle": "mixed-row-order",
     "input": PA(ORNEK1, 2, OB, "blok"), "expected": SONUC([["A", "50.00"], ["B", "6.00"]], "blok")},
    {"id": "irregular-parcel", "case": "typical", "covers": ["half-up-tie", "irregular-parcel", "orientation"],
     "oracle": "irregular-parcel",
     "input": PA(PARSEL, 2, ["parsel", "x", "y"], "parsel"),
     "expected": SONUC([["P1", "967.87"], ["P2", "282.88"]], "parsel")},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": PA(ORNEK1, 0, OB, "blok"), "expected": SONUC([["A", "50"], ["B", "6"]], "blok")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": PA(K("Y1", [("0", "0"), ("1", "0"), ("0", "0.00000001")])
                 + K("Y2", [("0", "0"), ("0.99999999", "0"), ("0", "0.00000001")])
                 + K("Y3", [("0", "0"), ("3", "0"), ("0", "1")]), 8),
     "expected": SONUC([["Y1", "0.00000001"], ["Y2", "0.00000000"], ["Y3", "1.50000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": PA(UCGEN, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": PA(UCGEN, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": PA(UCGEN, "2")},
    {"id": "decimals-bool", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": PA(UCGEN, True)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": PA([], 9)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PA([]), "expected": SONUC([])},
    {"id": "vertex-three", "case": "boundary", "covers": ["closing-vertex-repeated", "vertex-count-min"],
     "oracle": "vertex-count-min",
     "input": PA(K("V3", [("0", "0"), ("4", "0"), ("0", "3")]) + K("Z", [("0", "0"), ("1", "1"), ("0", "0")]), 0),
     "expected": SONUC([["V3", "6"], ["Z", "0"]])},
    {"id": "vertex-two", "case": "invalid", "covers": ["vertex-count-min"], "oracle": "sozlesme",
     "input": PA(UCGEN + K("Q", [("0", "0"), ("1", "0")]))},
    {"id": "vertex-one", "case": "invalid", "covers": ["vertex-count-min"], "oracle": "sozlesme",
     "input": PA(K("Q", [("0", "0")]) + UCGEN)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["coordinate-pattern", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": PA(G + K("C", [(N, "0"), (N, "1"), (N, "2")]), 1),
     "expected": SONUC([["G", "9" * 32 + ".5"], ["C", "0.0"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": PA(G, 0)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": PA(K("O", [("0", "0"), ("20000000000000000", "0"), ("0", "10000000000000000")]))},
    {"id": "coordinate-forms", "case": "boundary", "covers": ["coordinate-pattern"], "oracle": "coordinate-pattern",
     "input": PA(K("C", [("-0", "-0"), ("004", "0"), ("0", "002.50000000")])
                 + K("E", [("0", "0"), ("0.00000002", "0"), ("0", "1")]), 8),
     "expected": SONUC([["C", "5.00000000"], ["E", "0.00000001"]])},
    {"id": "coordinate-nine-fraction", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": KOORD("1.000000001")},
    {"id": "coordinate-33-digits", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": KOORD("1" + "0" * 32)},
    {"id": "coordinate-plus", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": KOORD("+1")},
    {"id": "coordinate-comma", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": KOORD("1,5")},
    {"id": "coordinate-space", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": KOORD(" 3")},
    {"id": "coordinate-empty", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": KOORD("")},
    {"id": "coordinate-exponent", "case": "invalid", "covers": ["coordinate-pattern"], "oracle": "sozlesme",
     "input": KOORD("1e3")},
    # uçlar
    {"id": "contract-example-2", "case": "edge",
     "covers": ["closing-vertex-repeated", "half-up-tie", "self-intersecting"], "oracle": "contract-example-2",
     "input": PA(ORNEK2, 3, ["id", "x", "y"], "id"),
     "expected": SONUC([["T", "0.001"], ["R", "2.000"], ["K", "0.000"]], "id")},
    {"id": "half-up-tie", "case": "edge", "covers": ["decimals-range", "half-up-tie", "orientation"],
     "oracle": "half-up-tie",
     "input": PA(K("H1", [("0", "0"), ("1", "0"), ("0", "1")]) + K("H2", [("0", "0"), ("3", "0"), ("0", "1")])
                 + K("H3", [("0", "0"), ("5", "0"), ("0", "1")]) + K("H4", [("0", "0"), ("0", "1"), ("5", "0")]), 0),
     "expected": SONUC([["H1", "1"], ["H2", "2"], ["H3", "3"], ["H4", "3"]])},
    {"id": "exact-arithmetic", "case": "edge", "covers": ["exact-arithmetic"], "oracle": "exact-arithmetic",
     "input": PA(K("F1", [("0", "0"), ("2.01", "0"), ("0", "1")])
                 + K("F2", [(X0, X0), (X1, X0), (X1, X1), (X0, X1)])),
     "expected": SONUC([["F1", "1.01"], ["F2", "1.00"]])},
    {"id": "id-exact-equality", "case": "edge", "covers": ["first-seen-order", "id-exact-equality"],
     "oracle": "id-exact-equality",
     "input": PA(KIMLIK, 1), "expected": SONUC([["a", "1.0"], ["A", "0.5"], [" ", "2.0"], ["A ", "1.5"]])},
    {"id": "id-empty", "case": "invalid", "covers": ["id-exact-equality"], "oracle": "sozlesme",
     "input": PA(UCGEN + K("", [("0", "0"), ("1", "0"), ("0", "1")]))},
    {"id": "orientation", "case": "edge", "covers": ["orientation"], "oracle": "orientation",
     "input": PA(K("ccw", [("-2", "-1"), ("3", "-1"), ("3", "4")]) + K("cw", [("-2", "-1"), ("3", "4"), ("3", "-1")])),
     "expected": SONUC([["ccw", "12.50"], ["cw", "12.50"]])},
    {"id": "self-intersecting", "case": "edge", "covers": ["self-intersecting"], "oracle": "self-intersecting",
     "input": PA(K("W", [("0", "0"), ("4", "0"), ("0", "2"), ("2", "2")])
                 + K("K", [("0", "0"), ("2", "2"), ("2", "0"), ("0", "2")])),
     "expected": SONUC([["W", "2.00"], ["K", "0.00"]])},
    {"id": "degenerate-zero-area", "case": "edge", "covers": ["degenerate-zero-area"],
     "oracle": "degenerate-zero-area",
     "input": PA(K("L", [("0", "0"), ("1", "1"), ("2", "2")]) + K("S", [("1", "1"), ("1", "1"), ("1", "1")])
                 + K("D", [("0", "0"), ("2", "0"), ("2", "0"), ("2", "2"), ("0", "2")])),
     "expected": SONUC([["L", "0.00"], ["S", "0.00"], ["D", "4.00"]])},
    {"id": "unused-columns", "case": "edge", "covers": ["first-seen-order", "unused-columns"],
     "oracle": "unused-columns",
     "input": PA(BOS_SATIR, 2, BOS, " "), "expected": SONUC([["z", "6.00"], ["b", "2.00"], ["a", "0.50"]], " ")},
    # alanlar arası kurallar ve şema
    {"id": "polygon-column-area", "case": "invalid", "oracle": "sozlesme",
     "input": PA(K("U", [("0", "0"), ("4", "0"), ("0", "3")]), 2, ["area", "x", "y"], "area")},
    {"id": "x-equals-y", "case": "invalid", "oracle": "sozlesme", "input": PA(UCGEN, y="x")},
    {"id": "polygon-equals-x", "case": "invalid", "oracle": "sozlesme", "input": PA(UCGEN, cokgen="x")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": PA(UCGEN, x="X")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": PA(UCGEN + [["U", "1"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**PA(UCGEN), "order_column": "n"}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in PA(UCGEN).items() if k != "decimals"}},
]
