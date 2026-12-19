from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "great-circle-distance"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the great-circle distance between two latitude/longitude points per row with the haversine "
            "formula on a sphere of given radius, and append it as a new column of the shared table.")
GOVDE = (
    "Her satırda iki noktanın enlem ve boylamından (ondalık derece) büyük daire uzaklığını haversine formülüyle "
    "hesaplar ve `output_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Küresel "
    "yaklaşımdır: Dünya `radius` yarıçaplı tam küre sayılır; elipsoid jeodezisi kapsam dışıdır; uzaklığa çarpan "
    "uygulanmaz.\n\n"
    "Girdi: `table`, `lat1_column`, `lon1_column`, `lat2_column`, `lon2_column`, `radius` (ondalık metin), "
    "`output_column`, `decimals` (0–8 JSON tam sayısı); yedi alanın hepsi zorunludur, başka alan yoktur; dört "
    "girdi sütun adı birbirinden farklıdır.\n\n"
    "- Sütun adları birebir dizgi eşitliğiyle bulunur (harf duyarlı, kırpma yok; yalnız boşluktan oluşan ad "
    "geçerlidir). Dört girdi sütunu tabloda olmalı; `output_column` tabloda olmamalı.\n"
    "- Enlem ve boylam hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `+`, üs, "
    "virgül, boşluk, boş hücre geçersiz; `-0` sıfırdır). −90 ≤ enlem ≤ 90, −180 ≤ boylam ≤ 180, uçlar dahil. "
    "Adı geçmeyen sütunlar denetlenmez.\n"
    "- `radius` aynı desende, 0 < R ≤ 1000000; uzaklık R ile aynı birimdedir. `radius` ve `decimals` satır "
    "olmasa da doğrulanır.\n"
    "- Hesap: `a = sin²(Δφ/2) + cos φ1 · cos φ2 · sin²(Δλ/2)`, `c = 2 · asin(√a)`, `d = R · c`; Δλ 2π'ye "
    "indirgenmez. Kayan nokta kullanılmaz; Decimal ile |d − d*| < 1e-40.\n"
    "- Yazım: d önce 30 kesir basamağına `half_even`, sonra `decimals` basamağına `half_up` yuvarlanır ve tam "
    "`decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Aynı nokta ve kutupta farklı boylam 0, "
    "karşıt noktalar π·R verir.\n\n"
    "Satırsız tablo: yalnız sütun adı eklenir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "lat1_column", "lon1_column", "lat2_column", "lon2_column", "radius", "output_column",
                 "decimals"],
    "description": "Tablo, iki noktanın enlem/boylam sütun adları, küre yarıçapı, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "lat1_column": SUTUN_ADI, "lon1_column": SUTUN_ADI, "lat2_column": SUTUN_ADI,
        "lon2_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "radius": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["custom-radius", "earth-radius-km"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "latitude-range", "longitude-range", "no-rows",
            "radius-range"]
UCLAR = ["antimeridian", "antipodal", "column-name-exact", "equal-decimal-forms", "near-antipodal", "near-half",
         "pole", "rounding-carry", "same-point", "symmetry-duplicates"]
KAPSAM = {
    "earth-radius-km": "R = 6371.0088 km (IUGG ortalama yarıçap): Ankara–İstanbul, JFK–Heathrow, Sidney–Santiago, "
                       "İzmir–Antalya; denetlenmeyen ek sütun aynen aktarılır.",
    "custom-radius": "Başka birimde yarıçap: R = 3958.7613 (mil) ve birim küre R = 1; birim dönüşümü yoktur.",
    "latitude-range": "Enlem 90 ve -90 geçerli; 90.00000001 ve -90.00000001 INVALID_INPUT.",
    "longitude-range": "Boylam 180 ve -180 geçerli; 180.00000001 ve -180.00000001 INVALID_INPUT.",
    "radius-range": "R 0.00000001 ve 1000000 geçerli; 0 ve 1000000.00000001 (satırsız tabloda da) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 (satırsız tabloda da) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı koordinat (0.00000001) geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` adı eklenir; `radius` ve `decimals` yine doğrulanır.",
    "same-point": "Aynı nokta: a = 0, `0.000` yazılır.",
    "pole": "Kutupta boylam fark etmez: (90, 0)–(90, 123) ve (-90, -180)–(-90, 45.5) sıfır; kutuptan ekvatora "
            "çeyrek çevre, (-90, 10)–(45, -100) 3/4 yarım çevre.",
    "antipodal": "Karşıt noktalar a = 1, d = π·R (ekvatorda, kutuplar arası, genel konumda).",
    "near-antipodal": "Karşıt noktaya 1e-8 derece yakın üç girdi (asin kötü koşullu): d = R·(π − 1e-8·π/180).",
    "antimeridian": "-180 ile 180 aynı meridyen (0); 179 ile -179 arası 2 derece; -170 ile 170 arası 20 derece "
                    "(Δλ = 340 indirgenmez, sin² periyodik).",
    "symmetry-duplicates": "Nokta sırası değişince aynı uzaklık; yinelenen satır ayrı ayrı hesaplanır.",
    "equal-decimal-forms": "`-0`, `-0.0`, `0.00000000`, `090.0`, `-0090`, `0180`, R `06371.00880` sayısal "
                           "değerleriyle; hücreler olduğu gibi kalır.",
    "near-half": "Yarıma 1e-10 mertebesinde yakın ama yarı olmayan değerler: R 57.29577951 ile 0.499999999973 → "
                 "0, 2.499999999866 → 2; R 57.29577952 ile 0.500000000060 → 1, 2.500000000302 → 3.",
    "rounding-carry": "8 basamakta yukarı yuvarlama eldesi: 0.999999999946 → 1.00000000, 89.999999995158 → "
                      "90.00000000.",
    "column-name-exact": "`Lat1` ve `lat1` ayrı sütunlar; yalnız boşluktan oluşan ` ` adı kullanılır; `Distance` "
                         "varken `distance` yeni sütun olabilir.",
}
ORNEK_GECERLI = "earth-km-routes"
ORNEK_GECERSIZ = "latitude-above-max"
OGRETI = ("Haversine, küre üzerinde iki nokta arasındaki merkez açıyı a = sin²(Δφ/2) + cos φ1 cos φ2 sin²(Δλ/2), "
          "c = 2 asin(√a) ile verir; uzaklık d = R·c, R'nin biriminde. Kutupta boylam anlamsızdır, karşıt noktalar "
          "yarım çevreyi (π·R) verir. Değer yüksek kesinlikle hesaplanır ve yalnız sonda istenen kesir basamağına "
          "yarımda yukarı yuvarlanır.")
KAYNAK = ("Haversine formülü: R. W. Sinnott, \"Virtues of the Haversine\", Sky and Telescope 68(2), 1984, s. 159; "
          "küresel trigonometri. Ekvator ve meridyen üzerindeki noktalarda merkez açı doğrudan Δλ ya da Δφ'dir; "
          "kutup ve karşıt nokta değerleri π·R kesirleridir. Bunlar elle π'nin 40 basamağıyla çarpılarak bulundu. "
          "Genel konumdaki rotaların ara değerleri ayrı, yalnız aritmetik denetimi için yazılmış bir Decimal "
          "seri hesabıyla (Machin π, Taylor sin/cos, atan) denetlendi ve sözleşmedeki Örnek 1 ara değerleriyle "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. π = 3.14159265358979323846264338327950288419716939937510…; açılar radyan, derece → radyan
x·π/180. Yazım: `decimals` basamağına yarımda yukarı (half_up). Her geçerli girdide d*, hedef yarım noktalardan
en az 1e-12 uzaktadır (sözleşmenin 1e-30 koşulunu sağlar) ya da tam 0'dır; tam yarı (bağ) hiçbir vektörde yoktur
(sıfır olmayan d* aşkın sayıdır, 30 basamaklı ızgarada bulunamaz).

Kısayollar (formülden doğrudan): iki nokta ekvatordaysa (φ1 = φ2 = 0) ve |Δλ| ≤ 180 ise c = |Δλ|·π/180; Δλ > 180
ise c = (360 − |Δλ|)·π/180. Aynı meridyende (λ1 = λ2) c = |Δφ|·π/180. (φ1, λ) ile (φ2, λ + 180) için
c = π − |φ1 + φ2|·π/180. Kutupta cos φ = 0 olduğundan boylam terimi düşer.

Sık kullanılan değerler, R = 6371.0088:
- π·R = 20015.114442035924312… → 3 basamak `20015.114`.
- π·R/2 = 10007.557221017962156… → `10007.557`.
- 3π·R/4 = 15011.335831526943234… → `15011.336`.

Varsayımlar ve notlar (sözleşmenin açıkça söylemediği ya da sınanamayan noktalar):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir; girdi hücreleri aynen kalır.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`
  `2` olur ve girdi geçerli hâle gelir. Sözleşmedeki `2.0` maddesi bu yüzden vektörle sınanmadı.
- Tam yarı (bağ) durumu sıfırdan başka bir uzaklıkta oluşamaz; `half_up` yönü yalnız yarıma yakın değerlerle
  (`near-half`) sınandı.
- Sözleşmedeki "30 basamağa half_even ara yuvarlama" adımı yalnız hedef yarım noktalara 1e-30'dan yakın
  girdilerde fark yaratır; böyle girdi seçilmedi.

## earth-km-routes
R = 6371.0088, decimals 3. `not` sütunu (`x y`, boş, `1e9`, `-`) denetlenmez, aynen kalır.
ESB-IST (39.93, 32.86)–(41.01, 28.98): Δφ = 0.018849555922, Δλ = −0.067718774977, a = 0.000751963184,
c = 0.054850770021, d = 349.454738492… → `349.455` (sözleşme Örnek 1 ile aynı).
JFK-LHR (40.6413, −73.7781)–(51.47, −0.4543): a = 0.177421277055, c = 0.869566993875, d = 5540.018970166… →
`5540.019`.
SYD-SCL (−33.9399, 151.1753)–(−33.393, −70.7858): Δλ = −221.9611° (indirgenmez; sin²(Δλ/2) periyodik),
sin²(Δλ/2) = sin²(110.98055°) ≈ 0.871799, cos φ1·cos φ2 ≈ 0.692665, a = 0.603888061338, c = 1.780097242261,
d = 11341.015195298… → `11341.015`.
ADB-AYT (38.2924, 27.157)–(36.8987, 30.8005): a = 0.000782227746, c = 0.055943964514, d = 356.419490228… →
`356.419`.

## miles-radius
R = 3958.7613 (mil; yalnız R çarpanı değişir, c aynı), decimals 2.
JFK-LHR c = 0.869566993875 → d = 3442.408163109… → `3442.41`.
ESB-IST c = 0.054850770021 → d = 217.141105636… → `217.14`.
(41.2753, 28.7519)–(40.9769, 28.8146): a = 0.000006950834, c = 0.005272893075, d = 20.874125044… → `20.87`.

## unit-sphere
R = 1, decimals 8.
(0, 0)–(90, 0): meridyen, c = π/2 = 1.570796326|79… → `1.57079633`.
(0, 0)–(0, 180): karşıt, c = π = 3.141592653|58… → `3.14159265`.
(0, 0)–(0, 1): ekvator, c = π/180 = 0.017453292|51… → `0.01745329`.
(10, 20)–(10, 20): aynı nokta → `0.00000000`.

## coordinate-limits
R = 6371.0088, decimals 3. (90, 180)–(−90, −180): kutuplar arası π·R → `20015.114`. (−90, 0)–(0, 0): meridyen
90° → `10007.557`. (0, −180)–(0, 90): ekvator, Δλ = 270 > 180 → c = 90° → `10007.557` (a = sin²(135°) = 0.5).
(−90, −180)–(90, 180) → `20015.114`.
Dışı: enlem 90.00000001 ve −90.00000001, boylam 180.00000001 ve −180.00000001 → INVALID_INPUT.

## radius-min
R = 0.00000001, decimals 8. (0, 0)–(0, 180): π·1e-8 = 0.0000000314159… → `0.00000003`. (0, 0)–(0, 0) →
`0.00000000`. R = 0 → INVALID_INPUT.

## radius-max
R = 1000000, decimals 8. (0, 0)–(0, 180): 3141592.65358979|3238… → `3141592.65358979`. (0, 0)–(0, 90):
1570796.32679489|6619… → yukarı → `1570796.32679490`. (0, 0)–(0, 0.00000001) ve (0.00000001, 0)–(0, 0):
c = 1e-8·π/180, d = 0.01·π/180 = 0.00017453|2925… → `0.00017453` (8 kesir basamaklı hücre geçerli).
R = 1000000.00000001 satırsız tabloda → INVALID_INPUT. Koordinat 0.000000001 (9 kesir) → INVALID_INPUT.

## no-rows
columns [e1, b1, e2, b2], rows [] → columns [e1, b1, e2, b2, d], rows []. decimals −1 satırsız tabloda →
INVALID_INPUT.

## same-point
R = 6371.0088, decimals 3. (10, 20)–(10, 20), (−33.9399, 151.1753) iki kez, (0, 0)–(0, 0): a = 0 → `0.000`.

## pole
R = 6371.0088, decimals 3. (90, 0)–(90, 123): Δφ = 0, cos 90° = 0 → a = 0 → `0.000`. (−90, −180)–(−90, 45.5)
→ `0.000`. (90, 0)–(0, 77): a = sin²(−45°) + 0 = 0.5 → c = π/2 → `10007.557`. (−90, 10)–(45, −100):
Δφ = 135°, a = sin²(67.5°) = (2 + √2)/4 = 0.853553390593 → c = 135° = 3π/4 → `15011.336`.

## antipodal
R = 6371.0088, decimals 3. (0, 0)–(0, 180), (90, 0)–(−90, 0), (30, 40)–(−30, −140), (−45.5, 10.25)–(45.5,
−169.75): her biri (φ, λ) ile (−φ, λ ± 180) → a = 1, c = π → `20015.114`.

## near-antipodal
R = 6371.0088, decimals 8. (0, 0)–(0, 179.99999999): ekvator, c = (180 − 1e-8)·π/180. (45, 0)–(−44.99999999,
180): c = π − |45 − 44.99999999|·π/180 = π − 1e-8·π/180. (0, 0)–(0.00000001, 180): aynı. d = π·R·(1 − 1e-8/180)
= 20015.114442035924 − 0.000001111951 = 20015.11444092|3973… → `20015.11444092`.

## antimeridian
R = 6371.0088, decimals 3. (51.5, −180)–(51.5, 180): Δλ = 360°, sin²(180°) = 0 → a = 0 → `0.000`.
(0, 179)–(0, −179): Δλ = −358 → c = 2° → R·π/90 = 222.390160467… → `222.390`. (0, −170)–(0, 170): Δλ = 340 →
c = 20° → 2223.901604670… → `2223.902`. (−16.5, 179.5)–(−16.5, −179.5): Δφ = 0, Δλ = −359°,
sin²(179.5°) = sin²(0.5°) = 0.0000761524, cos²(16.5°) = 0.919335, a = 0.000070009608, c = 0.016734544173,
d = 106.615928189… → `106.616`.

## symmetry-duplicates
R = 6371.0088, decimals 3. ESB-IST, ters sırada IST-ESB ve yine ESB-IST: üçü de `349.455`.

## equal-decimal-forms
R `06371.00880` = 6371.0088, decimals 3. (−0, −0.0)–(0, 180): karşıt → `20015.114`. (090.0, 0)–(−0090, 0180):
kutuplar arası → `20015.114`. (0.00000000, −0)–(0, 090.000): ekvator 90° → `10007.557`. (−0, 0)–(0, −0): aynı
nokta → `0.000`.

## near-half
R = 57.29577951 ise R·π/180 = 0.999999999946203352… (180/π = 57.295779513082320876…, fark 3.08e-9).
decimals 0, ekvator ya da meridyen: Δ = 0.5° → d = 0.499999999973… → `0` (yarının altında, yarıya uzaklık
2.7e-11); Δ = 2.5° → 2.499999999866 → `2`; (0, 10)–(0, 11.5): Δ = 1.5° → 1.499999999919 → `1`; meridyen
(0, 0)–(0.5, 0) → `0`.
R = 57.29577952 ise R·π/180 = 1.000000000120736277…: Δ = 0.5° → 0.500000000060 → `1`; 2.5° → 2.500000000302 →
`3`; meridyen 1.5° → 1.500000000181 → `2`.

## rounding-carry
R = 57.29577951, decimals 8. Δ = 1° (ekvator ve meridyen): 0.99999999|994620… → 9. basamak 9 → yukarı, elde
yayılır → `1.00000000`. Δλ = 90°: 89.99999999|515830… → 5 ve ardı sıfır değil → `90.00000000`.

## column-name-exact
R = 6371.0088, decimals 3. Sütunlar `Lat1` (içinde `abc`, denetlenmez), `lat1`, ` ` (tek boşluk), `lon1`,
`LAT2`, `lon2`, `Distance`. lat1_column `lat1`, lon1_column ` `, lat2_column `LAT2`, lon2_column `lon2`,
output_column `distance`. Satır ESB-IST → `349.455`. lat1_column `E1` (tabloda `e1`) → INVALID_INPUT.

## sozlesme
Geçersiz vektörler sözleşmenin Girdi kuralları ve Hata bölümüne dayanır: aralık dışı koordinat, boş/boşluklu/
virgüllü/üslü hücre, R = 0 ya da > 1000000, R JSON sayısı ya da eksik, decimals 9, −1 ya da metin, var olan
output_column, aynı girdi sütun adı, tabloda olmayan ad, satır genişliği, fazla alan.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
E4 = ["e1", "b1", "e2", "b2"]


def B(satirlar, yaricap="6371.0088", ondalik=3, sutunlar=None, cikis="d", alanlar=("e1", "b1", "e2", "b2")):
    return {"table": T(sutunlar or E4, satirlar), "lat1_column": alanlar[0], "lon1_column": alanlar[1],
            "lat2_column": alanlar[2], "lon2_column": alanlar[3], "radius": yaricap, "output_column": cikis,
            "decimals": ondalik}


def S(satirlar, sonuclar, sutunlar=None, cikis="d"):
    return {"table": T((sutunlar or E4) + [cikis], [s + [r] for s, r in zip(satirlar, sonuclar)])}


ESB_IST = ["39.93", "32.86", "41.01", "28.98"]
ROTALAR = [["ESB-IST"] + ESB_IST + ["x y"],
           ["JFK-LHR", "40.6413", "-73.7781", "51.47", "-0.4543", ""],
           ["SYD-SCL", "-33.9399", "151.1753", "-33.393", "-70.7858", "1e9"],
           ["ADB-AYT", "38.2924", "27.157", "36.8987", "30.8005", "-"]]
ROTA_SUT = ["sefer", "e1", "b1", "e2", "b2", "not"]
MIL = [["40.6413", "-73.7781", "51.47", "-0.4543"], ESB_IST, ["41.2753", "28.7519", "40.9769", "28.8146"]]
BIRIM = [["0", "0", "90", "0"], ["0", "0", "0", "180"], ["0", "0", "0", "1"], ["10", "20", "10", "20"]]
UCLAR_K = [["90", "180", "-90", "-180"], ["-90", "0", "0", "0"], ["0", "-180", "0", "90"],
           ["-90", "-180", "90", "180"]]
RMIN = [["0", "0", "0", "180"], ["0", "0", "0", "0"]]
RMAX = [["0", "0", "0", "180"], ["0", "0", "0", "90"], ["0", "0", "0", "0.00000001"], ["0.00000001", "0", "0", "0"]]
AYNI = [["10", "20", "10", "20"], ["-33.9399", "151.1753", "-33.9399", "151.1753"], ["0", "0", "0", "0"]]
KUTUP = [["90", "0", "90", "123"], ["-90", "-180", "-90", "45.5"], ["90", "0", "0", "77"],
         ["-90", "10", "45", "-100"]]
KARSIT = [["0", "0", "0", "180"], ["90", "0", "-90", "0"], ["30", "40", "-30", "-140"],
          ["-45.5", "10.25", "45.5", "-169.75"]]
YAKIN_KARSIT = [["0", "0", "0", "179.99999999"], ["45", "0", "-44.99999999", "180"], ["0", "0", "0.00000001", "180"]]
MERIDYEN180 = [["51.5", "-180", "51.5", "180"], ["0", "179", "0", "-179"], ["0", "-170", "0", "170"],
               ["-16.5", "179.5", "-16.5", "-179.5"]]
SIMETRI = [ESB_IST, ["41.01", "28.98", "39.93", "32.86"], ESB_IST]
BICIM = [["-0", "-0.0", "0", "180"], ["090.0", "0", "-0090", "0180"], ["0.00000000", "-0", "0", "090.000"],
         ["-0", "0", "0", "-0"]]
YARI_ALT = [["0", "0", "0", "0.5"], ["0", "0", "0", "2.5"], ["0", "10", "0", "11.5"], ["0", "0", "0.5", "0"]]
YARI_UST = [["0", "0", "0", "0.5"], ["0", "0", "0", "2.5"], ["0", "0", "1.5", "0"]]
ELDE = [["0", "0", "0", "1"], ["0", "0", "0", "90"], ["0", "0", "1", "0"]]
AD_SUT = ["Lat1", "lat1", " ", "lon1", "LAT2", "lon2", "Distance"]
AD_SATIR = [["abc", "39.93", "32.86", "x", "41.01", "28.98", "349"]]
AD_ALAN = ("lat1", " ", "LAT2", "lon2")
YARIM = "20015.114"
CEYREK = "10007.557"

VEKTORLER = [
    # bölümler
    {"id": "earth-km-routes", "case": "typical", "covers": ["earth-radius-km"], "oracle": "earth-km-routes",
     "input": B(ROTALAR, sutunlar=ROTA_SUT, cikis="km"),
     "expected": S(ROTALAR, ["349.455", "5540.019", "11341.015", "356.419"], ROTA_SUT, "km")},
    {"id": "miles-radius", "case": "typical", "covers": ["custom-radius"], "oracle": "miles-radius",
     "input": B(MIL, "3958.7613", 2, cikis="mil"),
     "expected": S(MIL, ["3442.41", "217.14", "20.87"], cikis="mil")},
    {"id": "unit-sphere", "case": "typical", "covers": ["custom-radius", "decimals-range"], "oracle": "unit-sphere",
     "input": B(BIRIM, "1", 8),
     "expected": S(BIRIM, ["1.57079633", "3.14159265", "0.01745329", "0.00000000"])},
    # sınırlar
    {"id": "coordinate-limits", "case": "boundary", "covers": ["latitude-range", "longitude-range"],
     "oracle": "coordinate-limits", "input": B(UCLAR_K),
     "expected": S(UCLAR_K, [YARIM, CEYREK, CEYREK, YARIM])},
    {"id": "latitude-above-max", "case": "invalid", "covers": ["latitude-range"], "oracle": "sozlesme",
     "input": B([["90.00000001", "0", "0", "0"]])},
    {"id": "latitude-below-min", "case": "invalid", "covers": ["latitude-range"], "oracle": "sozlesme",
     "input": B([["0", "0", "-90.00000001", "0"]])},
    {"id": "longitude-above-max", "case": "invalid", "covers": ["longitude-range"], "oracle": "sozlesme",
     "input": B([["0", "0", "0", "180.00000001"]])},
    {"id": "longitude-below-min", "case": "invalid", "covers": ["longitude-range"], "oracle": "sozlesme",
     "input": B([["0", "-180.00000001", "0", "0"]])},
    {"id": "radius-min", "case": "boundary", "covers": ["radius-range"], "oracle": "radius-min",
     "input": B(RMIN, "0.00000001", 8), "expected": S(RMIN, ["0.00000003", "0.00000000"])},
    {"id": "radius-zero", "case": "invalid", "covers": ["radius-range"], "oracle": "sozlesme",
     "input": B([ESB_IST], "0")},
    {"id": "radius-max", "case": "boundary", "covers": ["fraction-digits-max", "radius-range"],
     "oracle": "radius-max", "input": B(RMAX, "1000000", 8),
     "expected": S(RMAX, ["3141592.65358979", "1570796.32679490", "0.00017453", "0.00017453"])},
    {"id": "radius-above-max-no-rows", "case": "invalid", "covers": ["no-rows", "radius-range"],
     "oracle": "sozlesme", "input": B([], "1000000.00000001")},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B([["0.000000001", "0", "0", "0"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B([ESB_IST], ondalik=9)},
    {"id": "decimals-negative-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": B([], ondalik=-1)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B([]), "expected": S([], [])},
    # uçlar
    {"id": "same-point", "case": "edge", "covers": ["same-point"], "oracle": "same-point",
     "input": B(AYNI), "expected": S(AYNI, ["0.000", "0.000", "0.000"])},
    {"id": "pole", "case": "edge", "covers": ["pole"], "oracle": "pole",
     "input": B(KUTUP), "expected": S(KUTUP, ["0.000", "0.000", CEYREK, "15011.336"])},
    {"id": "antipodal", "case": "edge", "covers": ["antipodal"], "oracle": "antipodal",
     "input": B(KARSIT), "expected": S(KARSIT, [YARIM] * 4)},
    {"id": "near-antipodal", "case": "edge", "covers": ["near-antipodal"], "oracle": "near-antipodal",
     "input": B(YAKIN_KARSIT, ondalik=8), "expected": S(YAKIN_KARSIT, ["20015.11444092"] * 3)},
    {"id": "antimeridian", "case": "edge", "covers": ["antimeridian"], "oracle": "antimeridian",
     "input": B(MERIDYEN180), "expected": S(MERIDYEN180, ["0.000", "222.390", "2223.902", "106.616"])},
    {"id": "symmetry-duplicates", "case": "edge", "covers": ["symmetry-duplicates"], "oracle": "symmetry-duplicates",
     "input": B(SIMETRI), "expected": S(SIMETRI, ["349.455"] * 3)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(BICIM, "06371.00880"), "expected": S(BICIM, [YARIM, YARIM, CEYREK, "0.000"])},
    {"id": "near-half-below", "case": "edge", "covers": ["decimals-range", "near-half"], "oracle": "near-half",
     "input": B(YARI_ALT, "57.29577951", 0), "expected": S(YARI_ALT, ["0", "2", "1", "0"])},
    {"id": "near-half-above", "case": "edge", "covers": ["decimals-range", "near-half"], "oracle": "near-half",
     "input": B(YARI_UST, "57.29577952", 0), "expected": S(YARI_UST, ["1", "3", "2"])},
    {"id": "rounding-carry", "case": "edge", "covers": ["decimals-range", "rounding-carry"],
     "oracle": "rounding-carry", "input": B(ELDE, "57.29577951", 8),
     "expected": S(ELDE, ["1.00000000", "90.00000000", "1.00000000"])},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": B(AD_SATIR, sutunlar=AD_SUT, cikis="distance", alanlar=AD_ALAN),
     "expected": S(AD_SATIR, ["349.455"], AD_SUT, "distance")},
    # önkoşullar ve şema
    {"id": "unknown-column-case", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": B([ESB_IST], alanlar=("E1", "b1", "e2", "b2"))},
    {"id": "empty-cell-second-row", "case": "invalid", "oracle": "sozlesme",
     "input": B([ESB_IST, ["", "32.86", "41.01", "28.98"]])},
    {"id": "whitespace-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B([[" 39.93", "32.86", "41.01", "28.98"]])},
    {"id": "comma-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B([["39,93", "32.86", "41.01", "28.98"]])},
    {"id": "exponent-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B([["39.93", "32.86", "41.01", "2e1"]])},
    {"id": "radius-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": {**B([ESB_IST]), "radius": 6371.0088}},
    {"id": "radius-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B([ESB_IST]).items() if k != "radius"}},
    {"id": "decimals-string", "case": "invalid", "oracle": "sozlesme",
     "input": B([ESB_IST], ondalik="2")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B([["ESB-IST"] + ESB_IST], sutunlar=["sefer"] + E4, cikis="sefer")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B([ESB_IST], alanlar=("e1", "b1", "e1", "b2"))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B([ESB_IST, ["39.93", "32.86", "41.01"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B([ESB_IST]), "route_factor": "1.08"}},
]
