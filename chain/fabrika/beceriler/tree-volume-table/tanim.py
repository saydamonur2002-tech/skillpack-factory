from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tree-volume-table"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each tree's volume in cubic metres from breast-height diameter (cm) and height (m) with the "
            "Schumacher-Hall form V = a*d^b*h^c and caller-given coefficients, via a fixed 50-digit ln/exp path.")
GOVDE = (
    "Her satırda ağacın göğüs çapı d ve boyu h'den, istekte verilen a, b, c katsayılarıyla Schumacher–Hall biçimli "
    "hacim denklemi V = a × d^b × h^c ile tek ağaç hacmini hesaplar ve sabit adlı `volume_m3` sütunu olarak "
    "tablonun sonuna ekler. Hiçbir tür ya da bölge katsayısı gömülü değildir. Girdi sütunları, hücreleri ve satır "
    "sırası değişmez; satırlar bağımsızdır. Kaynak: Schumacher ve Hall 1933 (USDA, kamu malı) genel biçimi.\n\n"
    "Girdi: `table`, `diameter_column`, `height_column` (iki ad birbirinden farklı), `a`, `b`, `c` (JSON metni "
    "olarak ondalık metin), `decimals` (JSON tam sayısı 0–8); yedisi de zorunludur, başka alan yoktur.\n\n"
    "- Birimler: d santimetre, h metre, V metreküp; katsayılar bu birimler için olmalıdır. Birim dönüşümü ve "
    "denetimi yoktur.\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; üslü yazım "
    "geçersiz). d > 0, h > 0, a > 0; b ve c işaretli ya da sıfır olabilir. Katsayılar ve `decimals` satır olmasa da "
    "denetlenir.\n"
    "- Bağlayıcı yol: K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, "
    "traps=[InvalidOperation, DivisionByZero, Overflow])`; La = K.ln(a); Ld = K.ln(d); Lh = K.ln(h); "
    "x1 = K.multiply(b, Ld); x2 = K.multiply(c, Lh); s1 = K.add(La, x1); s2 = K.add(s1, x2); V50 = K.exp(s2). "
    "Tam sayı üste de kesin kuvvet yolu yoktur; kayan nokta, `math`, `power` ve `**` yasaktır.\n"
    "- V50 bir kez `decimals` basamağına `half_up` ile yuvarlanır (kesin matematik değere değil, V50'ye) ve tam "
    "`decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` ve üslü biçim yok; sıfıra yuvarlanan "
    "sonuç `0.0000` gibi geçerli). Yuvarlanmış V ≥ 10^32, K.exp'te `Overflow` ya da K'de veya yuvarlamada "
    "`InvalidOperation` girdiyi geçersiz yapar; alt taşma tuzak değildir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen iki sütun tabloda vardır; `volume_m3` tabloda yoktur. "
    "Ad eşleşmesi birebir dizgi eşitliğidir (kırpma yok, harf duyarlı). Adı geçen sütunlarda kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar; adı geçmeyen sütunlar (tür dahil) denetlenmez. Satırsız tablo: "
    "yalnız `volume_m3` eklenir.")
KATSAYI = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "diameter_column", "height_column", "a", "b", "c", "decimals"],
    "description": "Ağaç tablosu, göğüs çapı (cm) ve boy (m) sütunlarının adları, denklemin a, b, c katsayıları ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "diameter_column": SUTUN_ADI, "height_column": SUTUN_ADI,
        "a": KATSAYI, "b": KATSAYI, "c": KATSAYI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["schumacher-hall", "signed-exponents"]
SINIRLAR = ["coefficient-a-positive", "decimals-range", "diameter-positive", "exp-range", "fraction-digits-max",
            "height-positive", "integer-digits-max", "no-rows"]
UCLAR = ["decimal-forms", "exact-names", "exponent-zero", "half-up-on-v50", "integer-exponent-ln-exp", "ln-zero",
         "negative-zero", "unnamed-columns"]
KAPSAM = {
    "schumacher-hall": "Pozitif b ve c ile tür denklemi: sözleşme Örnek 1 ve yeni bir katsayı üçlüsü (a 0.00006, "
                       "b 1.9, c 0.95).",
    "signed-exponents": "Eksi üslü denklem: Örnek 2 (b 2, c -0.5) ve a 0.5, b -0.5, c 2.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1 ve `\"4\"` INVALID_INPUT.",
    "coefficient-a-positive": "a en küçük pozitif `0.00000001` geçerli; `0` (satırsız da) ve `-0.00000001` "
                              "INVALID_INPUT.",
    "diameter-positive": "d `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "height-positive": "h `0.00000001` geçerli; `0.0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı V (a = 32 dokuz; 10^31.99999999) geçerli; 10^32 (b 32, d 10; V50 ≥ "
                          "10^32) INVALID_INPUT.",
    "exp-range": "Çok küçük s2 (b -1000000, d 100) alt taşar ve `0.0000` yazılır; çok büyük s2 (b 1000000) K.exp'te "
                 "Overflow, INVALID_INPUT.",
    "fraction-digits-max": "Sekiz kesir basamaklı katsayı ve hücreler kesin işlenir; 9 kesir basamaklı a "
                           "INVALID_INPUT; üslü a ve JSON sayısı b INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `volume_m3` eklenir; a `0` satırsız da INVALID_INPUT.",
    "half-up-on-v50": "Yuvarlama V50'ye uygulanır: kesin değeri tam yarı olan 0.0225, 0.1225, 2.5, 1.5 için V50 "
                      "yarının hemen altındadır ve aşağı yuvarlanır; V50'si tam yarı olan 0.225, 0.5, 3.5 yukarı.",
    "integer-exponent-ln-exp": "Tam sayı üs (b 2, c 1) de ln/exp yolundan geçer; V50 tam sayıdan 50. basamakta "
                               "ayrılır, yazım 0.0648, 17.5000, 0.0800, 25.0000.",
    "exponent-zero": "b = c = 0: V = a (d ve h etkisiz; 32 tam basamaklı h de).",
    "ln-zero": "a = d = h = 1: ln değerleri kesin 0, V50 = 1 (`1.0000`).",
    "negative-zero": "b ve c `-0`: çarpım `-0`, sonuç değişmez (V = a = 0.125).",
    "decimal-forms": "`01.850`, `1.10000000`, `030.0`, `20.00`, `020` sayısal değeriyle işlenir; hücreler olduğu "
                     "gibi kalır.",
    "exact-names": "Yalnız boşluktan oluşan ad ve `DBH` birebir eşlenir; `dbh` ve `Volume_m3` başka sütunlardır.",
    "unnamed-columns": "Tür sütunu ve adı geçmeyen sütunlardaki boş ya da harfli hücreler denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "a-zero"
OGRETI = ("Schumacher–Hall denklemi ağaç hacmini çapın ve boyun kuvvetlerinin çarpımı olarak verir: V = a·d^b·h^c. "
          "Kuvvetler hiçbir zaman doğrudan alınmaz: ln a + b·ln d + c·ln h toplanır ve tek bir exp ile hacme dönülür; "
          "her adım sabit 50 basamaklı Decimal bağlamındadır. Tam sayı üslerde de bu yol izlendiğinden V50 son "
          "basamakta kesin değerden ayrılabilir; `half_up` yuvarlama bu 50 basamaklı V50'ye bir kez uygulanır.")
KAYNAK = ("Denklem biçimi: F. X. Schumacher ve F. dos S. Hall, Logarithmic expression of timber-tree volume, Journal "
          "of Agricultural Research 47(9), 1933; bağlayıcı olan sözleşmedeki işlem sırasıdır. Beklenen sonuçlar "
          "beceri koşusundan önce, beceri kodu görülmeden, sözleşme adımları tek tek izlenerek elle hesaplandı; "
          "50 basamaklı ln ve exp değerleri yalnız aritmetik denetimi için ayrı, küçük bir Python `decimal` "
          "hesabıyla bulundu (beceri kodu değil). Bu hesap önce sözleşmenin iki elle hesaplanmış örneğini ara "
          "değerleriyle basamak basamak yeniden üretti; ayrıca her adım 120 basamakta hesaplanıp elle 50 basamağa "
          "yuvarlanarak çapraz denetlendi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda sözleşmenin sekiz adımı K bağlamında (prec 50, ROUND_HALF_EVEN) sırayla izlendi:
La = ln a, Ld = ln d, Lh = ln h, x1 = b·Ld, x2 = c·Lh, s1 = La + x1, s2 = s1 + x2, V50 = exp s2; sonra V50
`decimals` basamağına `half_up` ile yuvarlandı. Her adım ayrıca 120 basamakta hesaplanıp 50 basamağa elle
(ROUND_HALF_EVEN) yuvarlanarak çapraz denetlendi; bütün V50 değerleri aynı çıktı. Kaba denetim satırlarda verildi.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- `decimals` için JSON `2.0` geçersiz sayılır (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- `half-up-on-v50`: sözleşme yuvarlamanın kesin matematik değere değil V50'ye uygulanacağını söyler; beklenenler
  buna göredir (kesin 0.0225 için V50 = 0.022499…9 → `0.022`, kesin değerle `half_up` `0.023` verirdi).
- `integer-digits-over` (b 32, d 10): kesin değer tam 10^32'dir; V50 = 1.0000…00013E+32 ≥ 10^32, geçersiz. V50
  10^32'nin hemen altında çıksaydı da `decimals` 0 yuvarlaması 10^32'ye ulaşır ve yine geçersiz olurdu.
- Alt taşmada K.exp sonucu `0E-1000048` olur (tuzak yok); `quantize` ile `0.0000` yazılır.
- Girdi JSON'unda yinelenen anahtar (`INVALID_JSON`) vektör nesnesiyle ifade edilemez; sınanmadı.

## contract-example-1
Sözleşme Örnek 1: a 0.0000403, b 1.85, c 1.1, `decimals` 4; La = -10.119159089011636806143288416682873637952503545161.
A1 (30, 20): s2 = -0.5316384320272592688500546034533324470483464739378; V50 = 0.58764137005643321825143253311158611144085286956176 → 0.5876.
A2 (18.5, 14.2): s2 = -1.8027170735877838550826261307567919327196625677811; V50 = 0.16485036858467173031917053121940561466736137451135 → 0.1649.
A3 (45, 27): s2 = 0.5485870696682167266348330082432534277022928649949; V50 = 1.7308057814002451143027574476712468586762494528583 → 1.7308.
(Kaba: 0.0000403 × 30^1.85 × 20^1.1 ≈ 0.0000403 × 540.3 × 26.99 ≈ 0.588.)

## contract-example-2
Sözleşme Örnek 2: a 1, b 2, c -0.5, `decimals` 4; La = 0.
B1 (1, 1): Ld = Lh = 0, x2 = -0.0, s2 = 0.0, V50 = 1 → 1.0000.
B2 (3, 5): s2 = 1.3925056211191691954901108072319575895321804385112; V50 = 4.0249223594996214535365126037162972237931130473006 → 4.0249 (9/√5).
B3 (10, 16): s2 = 3.2188758248682007492015186664523752790512027085371; V50 = 25.000000000000000000000000000000000000000000000002 → 25.0000.

## species-equation
a 0.00006, b 1.9, c 0.95, `decimals` 4; `tur` sütunu taşınır.
(22, 17): V50 = 0.31454357552596360527734233785902752188211378323168 → 0.3145 (22^1.9 ≈ 355.3; 17^0.95 ≈ 14.75; × 0.00006 ≈ 0.3145).
(36.4, 24.5): V50 = 1.1586483819120410297748643546278804879053035734945 → 1.1586 (36.4^1.9 ≈ 924.9; 24.5^0.95 ≈ 20.88; × 0.00006 ≈ 1.159).
(8, 6.5): V50 = 0.018462474754960922610313088091916191649451553309732 → 0.0185.

## signed-exponents-mixed
a 0.5, b -0.5, c 2, `decimals` 2: V = 0.5 × h² / √d.
(4, 3): kesin 2.25; V50 = 2.2499999999999999999999999999999999999999999999998 → 2.25 (2. basamakta yarı değil).
(25, 1.5): kesin 0.225; V50 = 0.22500000000000000000000000000000000000000000000000 (tam yarı) → `half_up` 0.23.
(1, 10): kesin 50; V50 = 50.000000000000000000000000000000000000000000000000 → 50.00.

## decimals-zero
Örnek 1 katsayıları, `decimals` 0: 0.58764… → 1; 0.16485… → 0; 1.73080… → 2. Nokta yazılmaz.

## decimals-eight
Örnek 1 katsayıları, `decimals` 8: 0.58764137|0056… → 0.58764137; 0.16485036|8584… → 0.16485037;
1.73080578|1400… → 1.73080578.

## a-min
a 0.00000001, b 2, c 1, (100, 10), `decimals` 8: kesin 10^-8 × 10^4 × 10 = 0.001; V50 =
0.0010000000000000000000000000000000000000000000000001 → 0.00100000.

## height-diameter-min
a 1, b 1, c 1, `decimals` 8. (0.00000001, 1) ve (1, 0.00000001): kesin 10^-8; V50 =
1.0000000000000000000000000000000000000000000000002E-8 → 0.00000001.

## integer-digits-max-a
a 99999999999999999999999999999999 (32 dokuz), b 0, c 0, (1, 1), `decimals` 0: V50 =
99999999999999999999999999999999.000000000000000026 → 99999999999999999999999999999999 (32 tam basamak).

## integer-digits-max-b
a 1, b 31.99999999, c 0, (10, 1), `decimals` 0: V = 10^31.99999999 ≈ 10^32 × (1 − 2.3 × 10^-8); V50 =
99999997697414933515444664906140.540031491570707688 → 99999997697414933515444664906141 (kesir 0.54, yukarı).

## exp-underflow
a 1, b -1000000, c 0, (100, 1), `decimals` 4: s2 = -1000000 × ln 100 ≈ -4605170.19; exp ≈ 10^-2000000, Emin
altında, alt taşar: V50 = 0E-1000048 → 0.0000.

## fraction-digits-max
a 0.00004321, b 1.12345678, c 0.87654321, (20.00000001, 15.5), `decimals` 8: V50 =
0.013823321340078669239805335454568952426318754023758 → 0.01382332 (20^1.1235 ≈ 29.0; 15.5^0.8765 ≈ 11.05;
× 0.00004321 ≈ 0.0138).

## no-rows
Sözleşme Örnek 3: satırsız tablo, columns sonuna `volume_m3`, rows boş.

## half-up-on-v50
a 1, b 2, c 0, `decimals` 3 (h = 7 etkisiz, c·ln 7 = 0).
0.15: kesin 0.0225 (yarı); V50 = 0.022499999999999999999999999999999999999999999999999 → 0.022.
0.35: kesin 0.1225 (yarı); V50 = 0.12249999999999999999999999999999999999999999999999 → 0.122.
0.25: kesin 0.0625; V50 = 0.062500000000000000000000000000000000000000000000001 → 0.063.
1.25: kesin 1.5625; V50 = 1.5625000000000000000000000000000000000000000000000 (tam yarı) → 0.5 yukarı → 1.563.

## half-up-on-v50-integer
a 0.5, b 1, c 0, `decimals` 0: V = d/2.
5: kesin 2.5; V50 = 2.4999999999999999999999999999999999999999999999999 → 2.
1: V50 = 0.50000000000000000000000000000000000000000000000000 (tam yarı) → 1.
7: V50 = 3.5000000000000000000000000000000000000000000000000 (tam yarı) → 4.
3: kesin 1.5; V50 = 1.4999999999999999999999999999999999999999999999999 → 1.

## exponent-zero
a 2.5, b 0, c 0, `decimals` 0: x1 = x2 = 0, V50 = exp(ln 2.5) = 2.5000000000000000000000000000000000000000000000000
(tam yarı) → 3, bütün satırlarda (d 30 h 20; d 1 h 1; d 0.00000001 h 32 dokuz).

## negative-zero
a 0.125, b -0, c -0, `decimals` 3: x1 = -0 × Ld, x2 = -0 × Lh; s2 = La; V50 = 0.12500000000000000000000000000000000000000000000000 → 0.125.

## integer-exponent
a 0.00005, b 2, c 1, `decimals` 4: kesin 0.00005 × d² × h.
(12, 9): kesin 0.0648; V50 = 0.064800000000000000000000000000000000000000000000008 → 0.0648.
(100, 35): kesin 17.5; V50 = 17.500000000000000000000000000000000000000000000000 → 17.5000.
(10, 16): kesin 0.08; V50 = 0.080000000000000000000000000000000000000000000000006 → 0.0800.

## decimal-forms
a `0.0000403`, b `01.850`, c `1.10000000` (Örnek 1 ile aynı değerler), `decimals` 4: (`030.0`, `20.00`) ve
(`30`, `020`) ikisi de Örnek 1 A1 → 0.5876.

## exact-names
`diameter_column` `" "`, `height_column` `DBH`; Örnek 2 katsayıları (a 1, b 2, c -0.5), `decimals` 4.
(3, 5) → 4.0249; (10, 16) → 25.0000 (Örnek 2 B2, B3). `dbh` (harf, boş) ve `Volume_m3` denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, a, b, c, dec, d="d", h="h": {  # noqa: E731
    "table": tablo, "diameter_column": d, "height_column": h, "a": a, "b": b, "c": c, "decimals": dec}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
DH = ["d", "h"]
DHV = ["d", "h", "volume_m3"]
GT = lambda satirlar: T(DH, satirlar)  # noqa: E731
C1 = ["agac", "tur", "dbh", "boy"]
C1V = C1 + ["volume_m3"]
R1 = [["A1", "karacam", "30", "20"], ["A2", "karacam", "18.5", "14.2"], ["A3", "karacam", "45", "27"]]
K1 = ("0.0000403", "1.85", "1.1")
R1D = [["30", "20"], ["18.5", "14.2"], ["45", "27"]]
C2 = ["no", "d", "h"]
R2 = [["B1", "1", "1"], ["B2", "3", "5"], ["B3", "10", "16"]]
RS = [["S1", "saricam", "22", "17"], ["S2", "saricam", "36.4", "24.5"], ["S3", "saricam", "8", "6.5"]]
RM = [["4", "3"], ["25", "1.5"], ["1", "10"]]
N32 = "9" * 32
RH = [["0.15", "7"], ["0.35", "7"], ["0.25", "7"], ["1.25", "7"]]
RI = [["5", "1"], ["1", "1"], ["7", "1"], ["3", "1"]]
RZ = [["30", "20"], ["1", "1"], ["0.00000001", N32]]
RE = [["12", "9"], ["100", "35"], ["10", "16"]]
RF = [["030.0", "20.00"], ["30", "020"]]
CN = [" ", "DBH", "dbh", "Volume_m3"]
RN = [["3", "5", "abc", ""], ["10", "16", "", "x"]]
VEKTORLER = [
    # tipik
    {"id": "contract-example-1", "case": "typical", "covers": ["schumacher-hall", "unnamed-columns"],
     "oracle": "contract-example-1", "input": B(T(C1, R1), *K1, 4, "dbh", "boy"),
     "expected": SONUC(C1V, EK(R1, ["0.5876", "0.1649", "1.7308"]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["integer-exponent-ln-exp", "ln-zero", "signed-exponents"],
     "oracle": "contract-example-2", "input": B(T(C2, R2), "1", "2", "-0.5", 4),
     "expected": SONUC(C2 + ["volume_m3"], EK(R2, ["1.0000", "4.0249", "25.0000"]))},
    {"id": "species-equation", "case": "typical", "covers": ["schumacher-hall", "unnamed-columns"],
     "oracle": "species-equation", "input": B(T(C1, RS), "0.00006", "1.9", "0.95", 4, "dbh", "boy"),
     "expected": SONUC(C1V, EK(RS, ["0.3145", "1.1586", "0.0185"]))},
    {"id": "signed-exponents-mixed", "case": "typical", "covers": ["half-up-on-v50", "signed-exponents"],
     "oracle": "signed-exponents-mixed", "input": B(GT(RM), "0.5", "-0.5", "2", 2),
     "expected": SONUC(DHV, EK(RM, ["2.25", "0.23", "50.00"]))},
    # decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-zero",
     "input": B(GT(R1D), *K1, 0), "expected": SONUC(DHV, EK(R1D, ["1", "0", "2"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": B(GT(R1D), *K1, 8), "expected": SONUC(DHV, EK(R1D, ["0.58764137", "0.16485037", "1.73080578"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT(R1D), *K1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT(R1D), *K1, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT(R1D), *K1, "4")},
    # a
    {"id": "a-min", "case": "boundary", "covers": ["coefficient-a-positive"], "oracle": "a-min",
     "input": B(GT([["100", "10"]]), "0.00000001", "2", "1", 8),
     "expected": SONUC(DHV, [["100", "10", "0.00100000"]])},
    {"id": "a-zero", "case": "invalid", "covers": ["coefficient-a-positive"], "oracle": "sozlesme",
     "input": B(GT(R1D), "0", "1.85", "1.1", 4)},
    {"id": "a-negative", "case": "invalid", "covers": ["coefficient-a-positive"], "oracle": "sozlesme",
     "input": B(GT(R1D), "-0.00000001", "1.85", "1.1", 4)},
    {"id": "a-exponent", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(GT(R1D), "4.03e-5", "1.85", "1.1", 4)},
    {"id": "b-json-number", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(GT(R1D), "0.0000403", 1.85, "1.1", 4)},
    {"id": "c-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GT(R1D), "diameter_column": "d", "height_column": "h", "a": "0.0000403", "b": "1.85",
               "decimals": 4}},
    # d ve h
    {"id": "height-diameter-min", "case": "boundary", "covers": ["diameter-positive", "height-positive"],
     "oracle": "height-diameter-min", "input": B(GT([["0.00000001", "1"], ["1", "0.00000001"]]), "1", "1", "1", 8),
     "expected": SONUC(DHV, [["0.00000001", "1", "0.00000001"], ["1", "0.00000001", "0.00000001"]])},
    {"id": "diameter-zero", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "20"], ["0", "20"]]), *K1, 4)},
    {"id": "diameter-negative-zero", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["-0", "20"]]), *K1, 4)},
    {"id": "height-zero", "case": "invalid", "covers": ["height-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "0.0"]]), *K1, 4)},
    # 32 tam basamak ve exp aralığı
    {"id": "integer-digits-max-a", "case": "boundary", "covers": ["exponent-zero", "integer-digits-max"],
     "oracle": "integer-digits-max-a", "input": B(GT([["1", "1"]]), N32, "0", "0", 0),
     "expected": SONUC(DHV, [["1", "1", N32]])},
    {"id": "integer-digits-max-b", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max-b", "input": B(GT([["10", "1"]]), "1", "31.99999999", "0", 0),
     "expected": SONUC(DHV, [["10", "1", "99999997697414933515444664906141"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(GT([["10", "1"]]), "1", "32", "0", 0)},
    {"id": "exp-overflow", "case": "invalid", "covers": ["exp-range"], "oracle": "sozlesme",
     "input": B(GT([["100", "1"]]), "1", "1000000", "0", 4)},
    {"id": "exp-underflow", "case": "boundary", "covers": ["exp-range"], "oracle": "exp-underflow",
     "input": B(GT([["100", "1"]]), "1", "-1000000", "0", 4), "expected": SONUC(DHV, [["100", "1", "0.0000"]])},
    # kesir basamağı
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(GT([["20.00000001", "15.5"]]), "0.00004321", "1.12345678",
                                                 "0.87654321", 8),
     "expected": SONUC(DHV, [["20.00000001", "15.5", "0.01382332"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(GT(R1D), "0.000040312", "1.85", "1.1", 4)},
    # satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C1, []), *K1, 4, "dbh", "boy"), "expected": SONUC(C1V, [])},
    {"id": "no-rows-a-zero", "case": "invalid", "covers": ["coefficient-a-positive", "no-rows"], "oracle": "sozlesme",
     "input": B(T(C1, []), "0", "1.85", "1.1", 4, "dbh", "boy")},
    # uçlar
    {"id": "half-up-on-v50", "case": "edge", "covers": ["half-up-on-v50", "integer-exponent-ln-exp"],
     "oracle": "half-up-on-v50", "input": B(GT(RH), "1", "2", "0", 3),
     "expected": SONUC(DHV, EK(RH, ["0.022", "0.122", "0.063", "1.563"]))},
    {"id": "half-up-on-v50-integer", "case": "edge", "covers": ["half-up-on-v50"],
     "oracle": "half-up-on-v50-integer", "input": B(GT(RI), "0.5", "1", "0", 0),
     "expected": SONUC(DHV, EK(RI, ["2", "1", "4", "1"]))},
    {"id": "exponent-zero", "case": "edge", "covers": ["exponent-zero"], "oracle": "exponent-zero",
     "input": B(GT(RZ), "2.5", "0", "0", 0), "expected": SONUC(DHV, EK(RZ, ["3", "3", "3"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(GT([["30", "20"], ["0.5", "7"]]), "0.125", "-0", "-0", 3),
     "expected": SONUC(DHV, [["30", "20", "0.125"], ["0.5", "7", "0.125"]])},
    {"id": "integer-exponent", "case": "edge", "covers": ["integer-exponent-ln-exp"], "oracle": "integer-exponent",
     "input": B(GT(RE), "0.00005", "2", "1", 4), "expected": SONUC(DHV, EK(RE, ["0.0648", "17.5000", "0.0800"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(GT(RF), "0.0000403", "01.850", "1.10000000", 4),
     "expected": SONUC(DHV, EK(RF, ["0.5876", "0.5876"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unnamed-columns"], "oracle": "exact-names",
     "input": B(T(CN, RN), "1", "2", "-0.5", 4, " ", "DBH"),
     "expected": SONUC(CN + ["volume_m3"], EK(RN, ["4.0249", "25.0000"]))},
    # önkoşullar ve şema
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": B(GT(R1D), *K1, 4, "d", "d")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(DHV, [["30", "20", ""]]), *K1, 4)},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30", "20,5"]]), *K1, 4)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30", "20"], ["18.5"]]), *K1, 4)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(GT(R1D), *K1, 4), "species": "karacam"}},
]
