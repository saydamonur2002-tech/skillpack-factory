from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gold-fineness-value"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute pure metal grams from gross weight and millesimal fineness per row, and their value at a given "
            "pure gram price, exactly, appending both as new columns of the shared table.")
GOVDE = (
    "Her satırda brüt ağırlık ve milyemden (binde saflık) has gramı, istekte verilen has gram fiyatıyla da saf "
    "metal değerini hesaplar ve iki yeni sütun olarak tablonun en sonuna ekler.\n\n"
    "Girdi: `table`, `gross_column`, `fineness_column`, `pure_price` (ondalık metin), `pure_column`, "
    "`value_column`, `weight_decimals` ve `value_decimals` (0–8 JSON tam sayısı); sekiz alanın hepsi zorunludur, "
    "başka alan yoktur. `gross_column` ile `fineness_column` birbirinden, `pure_column` ile `value_column` "
    "birbirinden farklıdır.\n\n"
    "Anlam: bir satır bir ürün ya da partidir. Brüt ağırlık gramdır, `pure_price` saf metalin bir gramının "
    "fiyatıdır; beceri birim denetlemez ve dönüştürmez. Para birimi istekte ve sonuçta yoktur. Milyem olduğu gibi "
    "binde saflık sayılır: `22` binde 22'dir (22 ayar değil), `0.916` binde 0.916'dır (oran değil); ayar ya da oran "
    "algılanmaz. Sonuç yalnız saf metal değeridir: işçilik, fire, vergi, makas ve canlı fiyat yoktur; ayar → milyem "
    "çevrimi ve para birimi çevrimi kapsam dışıdır.\n\n"
    "Değerler: brüt ağırlık G ondalık metin ve G > 0; milyem m ondalık metin ve 0 < m ≤ 1000 (`1000.0` geçerli, "
    "ondalıklı milyem geçerli); `pure_price` p JSON metni, ondalık metin ve p > 0, satır olmasa da doğrulanır; "
    "`weight_decimals` ve `value_decimals` satır olmasa da doğrulanır. Ondalık metin deseni "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Adı geçen iki sütunda boş, boşluklu, `+2`, "
    "`.5`, `2.`, `2,5`, `1e2` gibi hücreler geçersizdir.\n\n"
    "Hesap (kesin kesir; kayan nokta ve ara yuvarlama yok): P = G × m / 1000; V = P × p, yuvarlanmamış P'den. "
    "P `weight_decimals`, V `value_decimals` kesir basamağına ayrı ayrı `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam o sayıda kesir basamağıyla yazılır (0 ise nokta yok); üs yazılmaz. Çok küçük sonuç `0.00` "
    "gibi yazılır. Yuvarlanmış P ya da V'nin tam kısmı 32 basamağı aşarsa (10^32'ye ulaşma dahil) bütün girdi "
    "geçersizdir.\n\n"
    "Çıkış: girdi sütunları kendi sırasıyla ve hücreleri değişmeden, ardından `pure_column`, sonra `value_column`. "
    "Satır sayısı ve sırası değişmez; satırlar bağımsızdır, yinelenen satır ayrı hesaplanır. Satırsız tablo: "
    "yalnız iki sütun adı eklenir, alan kuralları yine denetlenir.\n\n"
    "Önkoşullar: adlar birebir ve harf duyarlı eşlenir (yalnız boşluktan oluşan ad geçerlidir); `gross_column` ve "
    "`fineness_column` tabloda vardır; `pure_column` ve `value_column` tabloda yoktur; her satır başlık "
    "genişliğindedir; adı geçmeyen sütunlar denetlenmez ve aynen taşınır. Kurala uymayan tek bir hücre ya da alan "
    "bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "gross_column", "fineness_column", "pure_price", "pure_column", "value_column",
                 "weight_decimals", "value_decimals"],
    "description": "Tablo, brüt gram ve milyem sütunlarının adları, has gram fiyatı (ondalık metin), iki yeni "
                   "sütun adı ve has gram ile değer için kesir basamakları.",
    "properties": {
        "table": TABLO, "gross_column": SUTUN_ADI, "fineness_column": SUTUN_ADI,
        "pure_price": {"type": "string", "pattern": ONDALIK},
        "pure_column": SUTUN_ADI, "value_column": SUTUN_ADI,
        "weight_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "value_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-order", "jewelry-items", "scrap-lots"]
SINIRLAR = ["decimals-range", "fineness-range", "fraction-digits-max", "gross-positive", "integer-digits-max",
            "no-rows", "price-positive"]
UCLAR = ["decimal-forms", "duplicate-rows", "fineness-as-given", "half-up-tie", "name-matching", "not-a-tie",
         "rounds-to-zero", "value-from-exact-pure"]
KAPSAM = {
    "jewelry-items": "Sözleşme Örnek 1: dört ürün, fiyat `3000`, 3 ve 2 kesir basamağı; ondalıklı milyem, tam yarı "
                     "ve adı geçmeyen boş hücre.",
    "scrap-lots": "Sözleşme Örnek 2: hurda partileri, kesirli fiyat `2500.75`; değer yuvarlanmamış has gramdan.",
    "column-order": "Milyem sütunu brüt sütunundan önce ve araya adı geçmeyen sütunlar girmiş; eşleme addan, "
                    "sütun ve satır sırası korunur.",
    "fineness-range": "Milyem `1000`, `1000.0`, `999.99999999` ve `0.00000001` geçerli; `1000.00000001` ve `0` "
                      "INVALID_INPUT.",
    "gross-positive": "Brüt `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "price-positive": "Fiyat `0.00000001` geçerli; `0` INVALID_INPUT, satırsız tabloda da.",
    "decimals-range": "Basamaklar 0 (noktasız) ve 8 geçerli, iki alan ayrı ayrı; `weight_decimals` 9 ve "
                      "`value_decimals` -1 INVALID_INPUT, satırsızken 9 da.",
    "fraction-digits-max": "8 kesir basamaklı brüt, milyem ve fiyat kesin çarpılır; milyem hücresinde 9 kesir "
                           "basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı has gram ve değer (N, yuvarlanınca N kalan N.4) geçerli; has gram "
                          "yuvarlamayla 10^32'ye ulaşınca ya da değer 10^32 olunca INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki yeni sütun adı eklenir; satırsızken fiyat `0` ya da basamak 9 yine "
               "INVALID_INPUT.",
    "half-up-tie": "Has gram ve değerde tam yarılar sıfırdan uzağa: `0.7605` → `0.761`, `7.605` → `7.61`, "
                   "`0.9995` → `1.000`, `9.995` → `10.00`.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan değerler en yakına: `0.760499987` → `0.760`, `0.760500013` → "
                 "`0.761`, 2/3'e yakın `0.6666666` → `0.667`.",
    "value-from-exact-pure": "Değer yuvarlanmamış has gramdan: has gram `2` yazılsa da değer 1.5 × fiyat; `0` "
                             "yazılan has gramın değeri `333.17`.",
    "fineness-as-given": "Milyem olduğu gibi binde: `22` binde 22 (22 ayar değil), `0.916` binde 0.916 (oran "
                         "değil), `24` binde 24.",
    "rounds-to-zero": "Çok küçük has gram ve değer `0.00` yazılır ve geçerlidir; `0.00` yazılan has gramın değeri "
                      "sıfır olmayabilir.",
    "decimal-forms": "`12.350`, `0012.35`, `0916`, `916.0`, `1000.00000000` ve fiyat `03000.00` sayısal değeriyle "
                     "hesaplanır; hücreler olduğu gibi kalır.",
    "name-matching": "Adlar harf duyarlı ve birebir: tabloda `Milyem` ile `milyem` ayrı; yalnız boşluk ad `\" \"` "
                     "brüt sütunu, `\"  \"` (iki boşluk) yeni ad olarak geçerli; tabloda olmayan `Brut_g` "
                     "INVALID_INPUT.",
    "duplicate-rows": "Birebir aynı iki satır ve aynı ürün kodu ayrı ayrı hesaplanır; birleştirme yok.",
}
ORNEK_GECERLI = "jewelry-items"
ORNEK_GECERSIZ = "fineness-zero"
OGRETI = ("Has gram, brüt ağırlık ile milyemin binde birinin kesin çarpımıdır; değer yuvarlanmamış has gram ile has "
          "gram fiyatının çarpımıdır. Yuvarlama yalnız sonda, iki sonuç için ayrı ayrı `half_up` ile bir kez "
          "yapılır; bu yüzden değer, yazılan has gram × fiyattan farklı çıkabilir. Milyem olduğu gibi binde sayılır, "
          "ayar ya da oran tahmin edilmez.")
KAYNAK = ("Tanım: milyem (binde incelik), alaşımın her 1000 kütle biriminde bulunan saf metal kütlesi; has kütle = "
          "brüt kütle × incelik. Değerli metal inceliğinin ifadesi için ABD hükümeti metinleri: 15 U.S.C. §§ 291–300 "
          "(National Gold and Silver Stamping Act) ve 16 CFR Part 23 (FTC Guides for the Jewelry, Precious Metals, "
          "and Pewter Industries), kamu malı. Telifli standart metni ve piyasa fiyatı kullanılmadı. Beklenen sonuçlar "
          "beceri koşusundan önce elle ondalık çarpma ve basamak yuvarlamasıyla hesaplandı; yalnız aritmetik "
          "denetimi için `fractions.Fraction` ile kesin çarpım ve yarım farkı karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda P = G × m / 1000 ve V = P × p kesin ondalık çarpımdır (kesir basamakları toplanır,
1000'e bölme virgülü üç basamak kaydırır); V yuvarlanmamış P'den hesaplanır. Yalnız sonda P `weight_decimals`,
V `value_decimals` basamağına ayrı ayrı yuvarlanır: kesilen kısım yarıdan büyük ya da yarıya eşitse son basamak
bir artar (`half_up`, bütün değerler > 0). Sonuçlar tam o sayıda kesir basamağıyla yazılır (0 ise nokta yok).
Yeni sütunlar en sona `pure_column`, `value_column` sırasıyla eklenir; girdi hücreleri değişmez.

N = 99999999999999999999999999999999 (32 dokuz).

Notlar:
- `weight_decimals` ya da `value_decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS
  ile yazılır, `2.0` orada `2` olur ve girdi geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız burada
  not edilir.
- Yinelenen JSON anahtarı (`INVALID_JSON`) vektörle ifade edilemez (vektör girdisi ayrıştırılmış JSON nesnesidir);
  vektör yazılmadı.
- Baştaki sıfırlar (`0916`, `0012.35`, fiyat `03000.00`) desene uyar ve sayısal değeriyle okunur; bu, sözleşmedeki
  ondalık metin deseninin ve "`-0` sıfırdır" kuralının doğal okumasıdır.

Sözleşmenin sessiz kaldığı noktalar (vektör yok):
- Hücre ya da fiyat sonunda satır sonu (`"916\\n"`): sözleşme başı/sonu boşluklu hücreyi geçersiz sayar ama satır
  sonu, sekme gibi boşluk dışı beyaz karakterleri ayrıca saymaz; `$` çapasının satır sonundan önce eşleşip
  eşleşmediği söylenmez.
- `pure_price` için desenin 32 tam basamağından başka üst sınır yoktur; büyük fiyat yalnız V'nin 32 basamak
  sınırıyla sınandı.
- Birden çok hata aynı girdide olduğunda hangisinin önce denetlendiği söylenmez; hepsi aynı INVALID_INPUT
  zarfını verdiğinden çıktıda fark yoktur.
- Sütun adlarında Unicode eşdeğerliği (NFC/NFD) söylenmez; yalnız birebir dizgi eşitliği sınandı.

## jewelry-items
Sözleşme Örnek 1. p 3000, weight 3, value 2.
Bilezik-1: 12.35 × 916 = 11312.6 → P 11.3126 → 11.313 (4. basamak 6); V = 11.3126 × 3000 = 33937.8 → 33937.80.
Kolye: 8.4 × 585 = 4914 → P 4.914; V = 14742 → 14742.00.
Kulce: 100 × 999.9 = 99990 → P 99.99 → 99.990; V = 299970 → 299970.00.
Kupe: 1.3 × 585 = 760.5 → P 0.7605 → tam yarı → 0.761; V = 0.7605 × 3000 = 2281.5 → 2281.50 (yazılmış 0.761 ×
3000 = 2283 olurdu). `ayar_notu` boş hücre denetlenmez.

## scrap-lots
Sözleşme Örnek 2. p 2500.75, weight 2, value 2.
H-1: 10.5 × 585 = 6142.5 → P 6.1425 → 6.14; V = 6.1425 × 2500 + 6.1425 × 0.75 = 15356.25 + 4.606875 =
15360.856875 → 15360.86 (yazılmış 6.14'ten 15354.61 olurdu).
H-2: 0.01 × 999.9 = 9.999 → P 0.009999 → 0.01; V = 0.009999 × 2500.75 = 24.9975 + 0.00749925 = 25.00499925 →
25.00 (yazılmış 0.01'den 25.01 olurdu).

## column-order
Sütunlar `milyem, not, brut, kod`; brüt `brut`, milyem `milyem`; p 2000, weight 2, value 2. `not` (boş, `x`,
`14 ayar?`) denetlenmez.
750 / 5: P = 3.75 → 3.75; V = 7500 → 7500.00 (iki birebir aynı satır, ikisi de).
585 / 4: P = 2.34 → 2.34; V = 4680 → 4680.00.
916 / 2.5: P = 2.29 → 2.29; V = 4580 → 4580.00 (kod A1 üçüncü kez; ayrı satır).

## fineness-range
G 10, p 100, weight 8, value 8.
m 1000: P = 10 → 10.00000000; V = 1000 → 1000.00000000. m 1000.0: aynı.
m 999.99999999: P = 9.9999999999 → 8. basamaktan sonra 99 → yukarı → 10.00000000; V = 999.99999999 →
999.99999999.
m 0.00000001: P = 10 × 0.00000001 / 1000 = 0.0000000001 → 0.00000000; V = 0.00000001 → 0.00000001.
Geçersiz: m `1000.00000001` (> 1000); m `0`.

## gross-positive
m 1000 ve 500, p 1, weight 8, value 8.
G 0.00000001, m 1000: P = 0.00000001; V = 0.00000001.
G 0.00000001, m 500: P = 0.000000005 → tam yarı → 0.00000001; V = 0.000000005 → 0.00000001.
Geçersiz: G `0`; G `-0`.

## price-positive
p 0.00000001, weight 0, value 8.
G 1000, m 1000: P = 1000 → 1000; V = 1000 × 0.00000001 = 0.00001 → 0.00001000.
G 1, m 500: P = 0.5 → tam yarı → 1; V = 0.5 × 0.00000001 = 0.000000005 → tam yarı → 0.00000001.
Geçersiz: p `0`; satırsız tabloda p `0`.

## decimals-range
Sözleşme Örnek 3: G 7.5, m 916, p 2950.5, weight 0, value 0: P = 6.87 → 7; V = 6.87 × 2950.5 = 20266.5 + 3.435 =
20269.935 → 20270.
weight 8, value 0, p 2950.5: G 7.5, m 916 → P 6.87000000, V 20270. G 1.23456789, m 999.9: P = 1.23456789 ×
0.9999 = 1.23456789 − 0.000123456789 = 1.234444433211 → 1.23444443 (kesilen 3211 < 5000); V = 1.234444433211 ×
2950.5 = 3642.2283001890555 → 3642 (kesir 0.228… < 0.5).
Geçersiz: weight_decimals 9; value_decimals -1; satırsızken value_decimals 9.

## fraction-digits-max
G 1.00000001, m 500.00000005, p 2.00000002, weight 8, value 8.
G × m = 500.00000005 × (1 + 10⁻⁸) = 500.00000005 + 0.00000500000000050 (kesin, 17 kesir basamağıyla);
P = 0.5000000050500000005 → 8. basamaktan sonra kalan 5.05 × 10⁻⁹ > 5 × 10⁻⁹ (yarım birim) → 0.50000001.
V = P × 2 + P × 0.00000002 = 1.000000010100000001 + 0.000000010000000101 = 1.000000020100000102 → 1.00000002.
Geçersiz: milyem `916.000000001` (9 kesir basamağı).

## integer-digits-max
m 1000, weight 0, value 0.
G N, p 1: P = N → N; V = N → N (32 basamak).
G N.4, p 1: P = N.4 → N (0.4 < 0.5); V = N.4 → N.
Geçersiz: G N.9, m 1000, p 1, weight 0, value 1: P = N.9 → yukarı → 10^32 (33 basamak); V = N.9 yazılabilir
olsa da girdi geçersiz. G 1000, m 1000, p 10^29, weight 0, value 0: P 1000, V = 10^32 → 33 basamak → geçersiz.

## no-rows
Sözleşme Örnek 4: columns [g, m], rows [] → columns [g, m, has_g, deger], rows []. Satırsızken p `0` ya da
value_decimals 9 → INVALID_INPUT.

## half-up-tie
p 10, weight 3, value 2.
1.3 × 585 = 760.5 → P 0.7605 → 0.761; V 7.605 → 7.61.
0.5 × 1 = 0.5 → P 0.0005 → 0.001; V 0.005 → 0.01.
2.5 × 999 = 2497.5 → P 2.4975 → 2.498; V 24.975 → 24.98.
1 × 999.5 = 999.5 → P 0.9995 → taşmayla 1.000; V 9.995 → 10.00.

## not-a-tie
p 10, weight 3, value 2.
1.3 × 584.99999 = 760.499987 → P 0.760499987 → 0.760 (kesilen 499987 < 500000); V 7.60499987 → 7.60.
1.3 × 585.00001 = 760.500013 → P 0.760500013 → 0.761; V 7.60500013 → 7.61.
1 × 333.3 → P 0.3333 → 0.333; V 3.333 → 3.33.
2 × 333.3333 = 666.6666 → P 0.6666666 → 0.667; V 6.666666 → 6.67.

## value-from-exact-pure
p 1000.5, weight 0, value 2.
2 × 750 = 1500 → P 1.5 → tam yarı → 2; V = 1.5 × 1000.5 = 1500.75 → 1500.75 (yazılmış 2'den 2001.00 olurdu).
1 × 333 → P 0.333 → 0; V = 0.333 × 1000.5 = 333.1665 → 333.17 (yazılmış 0'dan 0.00 olurdu).
10 × 916.5 = 9165 → P 9.165 → 9; V = 9.165 × 1000.5 = 9165 + 4.5825 = 9169.5825 → 9169.58 (yazılmış 9'dan
9004.50 olurdu).

## fineness-as-given
G 100, p 3000, weight 3, value 2.
m 22: P = 2.2 → 2.200; V = 6600 → 6600.00 (22 ayar sayılsaydı 91.667 olurdu).
m 0.916: P = 0.0916 → 0.092; V = 274.8 → 274.80 (oran sayılsaydı 91.600 olurdu).
m 24: P = 2.4 → 2.400; V = 7200 → 7200.00.
m 916: P = 91.6 → 91.600; V = 274800 → 274800.00.

## rounds-to-zero
p 3000, weight 2, value 2.
G 0.00000001, m 0.00000001: P = 10⁻⁸ × 10⁻⁸ / 1000 = 10⁻¹⁹ → 0.00; V = 3 × 10⁻¹⁶ → 0.00.
G 0.00000001, m 1000: P = 0.00000001 → 0.00; V = 0.00003 → 0.00.
G 0.004, m 1000: P = 0.004 → 0.00; V = 12 → 12.00.
G 1, m 1: P = 0.001 → 0.00; V = 3 → 3.00.

## decimal-forms
p `03000.00` = 3000, weight 3, value 2.
`12.350` × `916.0` = 12.35 × 916 → P 11.3126 → 11.313; V 33937.80.
`0012.35` × `0916` → aynı: 11.313, 33937.80.
`8.40000000` × `585.00` = 8.4 × 585 → P 4.914; V 14742.00.
`5` × `1000.00000000` → P 5 → 5.000; V 15000 → 15000.00.

## name-matching
Sütunlar `" "`, `Milyem`, `milyem`, `Brut`; brüt `" "`, milyem `milyem`, yeni adlar `"  "` (iki boşluk) ve
`Deger`; p 1000, weight 2, value 2.
Satır 1: G 10, m 750 → P 7.5 → 7.50; V 7500 → 7500.00 (`Milyem` 585 kullanılsaydı 5.85 olurdu).
Satır 2: G 4, m 500 → P 2 → 2.00; V 2000 → 2000.00.
Geçersiz: Örnek 1 tablosunda `gross_column` `Brut_g` (tabloda `brut_g` var).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, fiyat, wd, vd, brut="brut_g", milyem="milyem", has="has_g", deger="deger"):
    return {"table": tablo, "gross_column": brut, "fineness_column": milyem, "pure_price": fiyat,
            "pure_column": has, "value_column": deger, "weight_decimals": wd, "value_decimals": vd}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
GM = ["brut_g", "milyem"]
GMY = ["brut_g", "milyem", "has_g", "deger"]
TEK = lambda g, m: B(T(GM, [[g, m]]), "3000", 3, 2)  # noqa: E731

S1 = ["urun", "ayar_notu", "brut_g", "milyem"]
R1 = [["Bilezik-1", "22 ayar", "12.35", "916"], ["Kolye", "14 ayar", "8.4", "585"], ["Kulce", "24", "100", "999.9"],
      ["Kupe", "", "1.3", "585"]]
ORNEK1 = B(T(S1, R1), "3000", 3, 2)
R2 = [["H-1", "10.5", "585"], ["H-2", "0.01", "999.9"]]
SIRA = ["milyem", "not", "brut", "kod"]
RS = [["750", "", "5", "A1"], ["750", "", "5", "A1"], ["585", "x", "4", "A2"], ["916", "14 ayar?", "2.5", "A1"]]
FR = [["10", "1000"], ["10", "1000.0"], ["10", "999.99999999"], ["10", "0.00000001"]]
GP = [["0.00000001", "1000"], ["0.00000001", "500"]]
PP = [["1000", "1000"], ["1", "500"]]
D80 = [["7.5", "916"], ["1.23456789", "999.9"]]
YARI = [["1.3", "585"], ["0.5", "1"], ["2.5", "999"], ["1", "999.5"]]
YAKIN = [["1.3", "584.99999"], ["1.3", "585.00001"], ["1", "333.3"], ["2", "333.3333"]]
KESIN = [["2", "750"], ["1", "333"], ["10", "916.5"]]
AYAR = [["100", "22"], ["100", "0.916"], ["100", "24"], ["100", "916"]]
SIFIR = [["0.00000001", "0.00000001"], ["0.00000001", "1000"], ["0.004", "1000"], ["1", "1"]]
BICIM = [["12.350", "916.0"], ["0012.35", "0916"], ["8.40000000", "585.00"], ["5", "1000.00000000"]]
ADLAR = [" ", "Milyem", "milyem", "Brut"]
RA = [["10", "585", "750", "99"], ["4", "916", "500", "1"]]

VEKTORLER = [
    # bölümler
    {"id": "jewelry-items", "case": "typical", "covers": ["jewelry-items"], "oracle": "jewelry-items",
     "input": ORNEK1,
     "expected": SONUC(S1 + ["has_g", "deger"],
                       EK(R1, [["11.313", "33937.80"], ["4.914", "14742.00"], ["99.990", "299970.00"],
                               ["0.761", "2281.50"]]))},
    {"id": "scrap-lots", "case": "typical", "covers": ["scrap-lots", "value-from-exact-pure"], "oracle": "scrap-lots",
     "input": B(T(["parti", "gram", "binde"], R2), "2500.75", 2, 2, "gram", "binde", "has", "tutar"),
     "expected": SONUC(["parti", "gram", "binde", "has", "tutar"],
                       EK(R2, [["6.14", "15360.86"], ["0.01", "25.00"]]))},
    {"id": "column-order", "case": "typical", "covers": ["column-order", "duplicate-rows"], "oracle": "column-order",
     "input": B(T(SIRA, RS), "2000", 2, 2, "brut", "milyem", "saf", "tutar"),
     "expected": SONUC(SIRA + ["saf", "tutar"],
                       EK(RS, [["3.75", "7500.00"], ["3.75", "7500.00"], ["2.34", "4680.00"],
                               ["2.29", "4580.00"]]))},
    # sınırlar
    {"id": "fineness-range", "case": "boundary", "covers": ["fineness-range"], "oracle": "fineness-range",
     "input": B(T(GM, FR), "100", 8, 8),
     "expected": SONUC(GMY, EK(FR, [["10.00000000", "1000.00000000"], ["10.00000000", "1000.00000000"],
                                    ["10.00000000", "999.99999999"], ["0.00000000", "0.00000001"]]))},
    {"id": "fineness-over", "case": "invalid", "covers": ["fineness-range"], "oracle": "sozlesme",
     "input": TEK("12.35", "1000.00000001")},
    {"id": "fineness-zero", "case": "invalid", "covers": ["fineness-range"], "oracle": "sozlesme",
     "input": TEK("12.35", "0")},
    {"id": "gross-min", "case": "boundary", "covers": ["gross-positive"], "oracle": "gross-positive",
     "input": B(T(GM, GP), "1", 8, 8),
     "expected": SONUC(GMY, EK(GP, [["0.00000001", "0.00000001"], ["0.00000001", "0.00000001"]]))},
    {"id": "gross-zero", "case": "invalid", "covers": ["gross-positive"], "oracle": "sozlesme",
     "input": TEK("0", "916")},
    {"id": "gross-negative-zero", "case": "invalid", "covers": ["gross-positive"], "oracle": "sozlesme",
     "input": TEK("-0", "916")},
    {"id": "price-min", "case": "boundary", "covers": ["price-positive"], "oracle": "price-positive",
     "input": B(T(GM, PP), "0.00000001", 0, 8),
     "expected": SONUC(GMY, EK(PP, [["1000", "0.00001000"], ["1", "0.00000001"]]))},
    {"id": "price-zero", "case": "invalid", "covers": ["price-positive"], "oracle": "sozlesme",
     "input": B(T(GM, [["12.35", "916"]]), "0", 3, 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(["g", "m"], [["7.5", "916"]]), "2950.5", 0, 0, "g", "m"),
     "expected": SONUC(["g", "m", "has_g", "deger"], [["7.5", "916", "7", "20270"]])},
    {"id": "decimals-eight-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(GM, D80), "2950.5", 8, 0),
     "expected": SONUC(GMY, EK(D80, [["6.87000000", "20270"], ["1.23444443", "3642"]]))},
    {"id": "weight-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GM, [["12.35", "916"]]), "3000", 9, 2)},
    {"id": "value-decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GM, [["12.35", "916"]]), "3000", 3, -1)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(T(GM, [["1.00000001", "500.00000005"]]), "2.00000002", 8, 8),
     "expected": SONUC(GMY, [["1.00000001", "500.00000005", "0.50000001", "1.00000002"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK("12.35", "916.000000001")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B(T(["brut_g", "milyem", "fiyat_notu"], [[N, "1000", "a"], [N + ".4", "1000", "b"]]), "1", 0, 0),
     "expected": SONUC(["brut_g", "milyem", "fiyat_notu", "has_g", "deger"],
                       [[N, "1000", "a", N, N], [N + ".4", "1000", "b", N, N]])},
    {"id": "pure-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(GM, [[N + ".9", "1000"]]), "1", 0, 1)},
    {"id": "value-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(GM, [["1000", "1000"]]), "1" + "0" * 29, 0, 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["g", "m"], []), "3000", 3, 2, "g", "m"),
     "expected": SONUC(["g", "m", "has_g", "deger"], [])},
    {"id": "no-rows-zero-price", "case": "invalid", "covers": ["no-rows", "price-positive"], "oracle": "sozlesme",
     "input": B(T(GM, []), "0", 3, 2)},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(GM, []), "3000", 3, 9)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(GM, YARI), "10", 3, 2),
     "expected": SONUC(GMY, EK(YARI, [["0.761", "7.61"], ["0.001", "0.01"], ["2.498", "24.98"],
                                      ["1.000", "10.00"]]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(GM, YAKIN), "10", 3, 2),
     "expected": SONUC(GMY, EK(YAKIN, [["0.760", "7.60"], ["0.761", "7.61"], ["0.333", "3.33"],
                                       ["0.667", "6.67"]]))},
    {"id": "value-from-exact-pure", "case": "edge", "covers": ["half-up-tie", "value-from-exact-pure"],
     "oracle": "value-from-exact-pure",
     "input": B(T(GM, KESIN), "1000.5", 0, 2),
     "expected": SONUC(GMY, EK(KESIN, [["2", "1500.75"], ["0", "333.17"], ["9", "9169.58"]]))},
    {"id": "fineness-as-given", "case": "edge", "covers": ["fineness-as-given"], "oracle": "fineness-as-given",
     "input": B(T(GM, AYAR), "3000", 3, 2),
     "expected": SONUC(GMY, EK(AYAR, [["2.200", "6600.00"], ["0.092", "274.80"], ["2.400", "7200.00"],
                                      ["91.600", "274800.00"]]))},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": B(T(GM, SIFIR), "3000", 2, 2),
     "expected": SONUC(GMY, EK(SIFIR, [["0.00", "0.00"], ["0.00", "0.00"], ["0.00", "12.00"], ["0.00", "3.00"]]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(GM, BICIM), "03000.00", 3, 2),
     "expected": SONUC(GMY, EK(BICIM, [["11.313", "33937.80"], ["11.313", "33937.80"], ["4.914", "14742.00"],
                                       ["5.000", "15000.00"]]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(ADLAR, RA), "1000", 2, 2, " ", "milyem", "  ", "Deger"),
     "expected": SONUC(ADLAR + ["  ", "Deger"], EK(RA, [["7.50", "7500.00"], ["2.00", "2000.00"]]))},
    # önkoşullar ve şema
    {"id": "gross-column-case", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": {**ORNEK1, "gross_column": "Brut_g"}},
    {"id": "price-json-number", "case": "invalid", "oracle": "sozlesme", "input": {**ORNEK1, "pure_price": 3000}},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, R1[:3] + [["Kupe", "", "1.3", ""]]), "3000", 3, 2)},
    {"id": "padded-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, [["Bilezik-1", "22 ayar", " 12.35", "916"]] + R1[1:]), "3000", 3, 2)},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": {**ORNEK1, "gross_column": "milyem"}},
    {"id": "same-new-columns", "case": "invalid", "oracle": "sozlesme", "input": {**ORNEK1, "pure_column": "deger"}},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": {**ORNEK1, "value_column": "milyem"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, R1[:3] + [["Kupe", "1.3", "585"]]), "3000", 3, 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**ORNEK1, "currency": "TRY"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in ORNEK1.items() if k != "value_decimals"}},
]
