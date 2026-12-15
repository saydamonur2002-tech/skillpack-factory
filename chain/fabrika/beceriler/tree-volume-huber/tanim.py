from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tree-volume-huber"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each log's volume in cubic metres from its mid diameter (cm) and length (m) with Huber's "
            "formula V = pi/4 * (d/100)^2 * L on a fixed 50-digit decimal path and append it as volume_m3.")
GOVDE = (
    "Her satırda tomruğun orta çapı d ve boyu L'den Huber formülüyle tomruk hacmini hesaplar: V = π/4 × (d/100)² "
    "× L, ve sabit adlı `volume_m3` sütunu olarak tablonun sonuna ekler. Girdi sütunları, hücreleri ve satır sırası "
    "değişmez; satırlar bağımsızdır. Kaynak: Huber'in orta kesit formülü (kamu malı genel ölçme bilgisi).\n\n"
    "Girdi: `table`, `diameter_column`, `length_column` (iki ad birbirinden farklı), `decimals` (JSON tam sayısı "
    "0–8); dördü de zorunludur, başka alan yoktur.\n\n"
    "- Birimler: d santimetre, L metre, V metreküp. `d/100` dışında birim dönüşümü ve denetimi yoktur.\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). d > 0 ve L > 0; "
    "üst sınır yoktur. `decimals` satır olmasa da denetlenir.\n"
    "- Bağlayıcı yol: K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, "
    "traps=[InvalidOperation, DivisionByZero, Overflow])`; PI = `3.1415926535897932384626433832795028841971693993751` "
    "(yalnız bu literal); a1 = K.divide(d, 100); a2 = K.multiply(a1, a1); a3 = K.multiply(PI, a2); "
    "a4 = K.divide(a3, 4); V50 = K.multiply(a4, L). Kayan nokta, `math`, `power` ve `**` yasaktır.\n"
    "- V50 bir kez `decimals` basamağına `half_up` ile yuvarlanır ve tam `decimals` kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok; `-0` ve üslü biçim yok; sıfıra yuvarlanan sonuç `0.000` gibi geçerli). "
    "Yuvarlanmış V ≥ 10^32 ise ya da K'de veya yuvarlamada `InvalidOperation`/`Overflow` doğarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen iki sütun tabloda vardır; `volume_m3` tabloda yoktur. "
    "Ad eşleşmesi birebir dizgi eşitliğidir (kırpma yok, harf duyarlı). Adı geçen sütunlarda kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar; adı geçmeyen sütunlar denetlenmez. Satırsız tablo: yalnız "
    "`volume_m3` eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "diameter_column", "length_column", "decimals"],
    "description": "Tomruk tablosu, orta çap (cm) ve boy (m) sütunlarının adları ve kesir basamağı.",
    "properties": {
        "table": TABLO, "diameter_column": SUTUN_ADI, "length_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["log-volume"]
SINIRLAR = ["decimals-range", "diameter-positive", "fraction-digits-max", "integer-digits-max", "length-positive",
            "no-rows"]
UCLAR = ["decimal-forms", "exact-names", "independent-rows", "large-value-exact", "unnamed-columns",
         "zero-after-rounding"]
KAPSAM = {
    "log-volume": "Tomruk başına Huber hacmi: sözleşme Örnek 1 ve 2 ile üç ağaç türünden yeni bir tomruk listesi.",
    "decimals-range": "`decimals` 0 (nokta yok; 0.785 → `1`, 0.283 → `0`) ve 8 geçerli; 9, -1, `\"4\"` ve `true` "
                      "INVALID_INPUT.",
    "diameter-positive": "d en küçük pozitif `0.00000001` geçerli; `0`, `-0` ve `-0.00000001` INVALID_INPUT.",
    "length-positive": "L en küçük pozitif `0.00000001` geçerli; `0.0` ve `-4` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı V (d = 10^18, L = 1 ve 1.27) ve 32 tam basamaklı L geçerli; L = 1.28 "
                          "(V ≈ 1.005 × 10^32) ve 33 tam basamaklı L INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı d ve L kesin işlenir; 9 kesir basamaklı d INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `volume_m3` eklenir; `decimals` 9, tabloda olmayan sütun ve var olan "
               "`volume_m3` satırsız da INVALID_INPUT.",
    "exact-names": "Yalnız boşluktan oluşan ad (`\" \"`) ve büyük harfli `D` birebir eşlenir; küçük `d` ve "
                   "`Volume_m3` başka sütunlardır.",
    "unnamed-columns": "Adı geçmeyen sütunlardaki boş, harfli hücreler denetlenmez ve aynen taşınır.",
    "decimal-forms": "`030.0`, `30.00000000`, `0030`, `04`, `4.0` sayısal değeriyle işlenir; hücreler olduğu gibi "
                     "kalır.",
    "independent-rows": "Birebir aynı iki satır ayrı ayrı ve aynı sonuçla hesaplanır.",
    "zero-after-rounding": "Çok küçük hacimler (7.85 × 10^-13, 7.85 × 10^-29 m³) `0.00000000` yazılır; üslü biçim "
                           "ya da `-0` yazılmaz.",
    "large-value-exact": "Büyük hacimde 8 kesir basamağı kesin: 785398163.39744831 ve 78539816.33974483 (kayan "
                         "noktanın çözünürlüğünü aşar).",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "diameter-zero"
OGRETI = ("Huber formülü tomruk hacmini boyun ortasındaki kesit alanı ile boyun çarpımı olarak verir: önce çap "
          "santimetreden metreye çevrilir, karesi π ile çarpılıp 4'e bölünür, sonra boyla çarpılır. Her adım sabit "
          "50 basamaklı Decimal bağlamında ve yazılı sırayla yapılır; π sözleşmedeki 50 basamaklı literaldir. "
          "Yuvarlama yalnız sonda, 50 basamaklı V50'ye `half_up` ile bir kez uygulanır.")
KAYNAK = ("Formül: Huber'in orta kesit formülü (ormancılık ölçme bilgisi, genellikle M. Huber 1828'e atfedilir; "
          "USDA Forest Service ölçme yayınlarında da anlatılır); bağlayıcı olan sözleşmedeki işlem sırasıdır. "
          "Beklenen sonuçlar beceri koşusundan önce, beceri kodu görülmeden, sözleşme adımları tek tek izlenerek "
          "elle hesaplandı; 50 basamaklı çarpım ve bölümler yalnız aritmetik denetimi için ayrı, küçük bir Python "
          "`decimal`/`fractions` hesabıyla bulundu (beceri kodu değil) ve bu hesap önce sözleşmenin elle "
          "hesaplanmış iki örneğini ara değerleriyle birlikte basamak basamak yeniden üretti. Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda sözleşmenin beş adımı K bağlamında (prec 50, ROUND_HALF_EVEN) sırayla izlendi:
a1 = d/100, a2 = a1·a1, a3 = PI·a2, a4 = a3/4, V50 = a4·L; sonra V50 `decimals` basamağına `half_up` ile
yuvarlandı. PI sözleşmedeki 50 basamaklı literaldir. Her satır için kaba denetim: V ≈ 0.785398 × (d/100)² × L.
Hiçbir beklenen değer yarım noktaya yakın değildir (en yakın durumda bile kesilen kısım yarıdan 0.01 birimden
çok uzaktır), bu yüzden V50'nin son basamaklarındaki belirsizlik sonucu değiştirmez.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- `decimals` için JSON `2.0` geçersiz sayılır (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- "Yuvarlamayla 10^32'ye ulaşma" durumu bu formülde kurulamadı: V50'nin 10^32 − 0.5 × 10^-8 ile 10^32 arasına
  düşmesi için girdilerin sağlayamadığı (yaklaşık 10^-40 göreli) bir ince ayar gerekir; bu sınır yalnız
  10^32'yi açıkça aşan V ile sınandı.
- Girdi JSON'unda yinelenen anahtar (`INVALID_JSON`) vektör nesnesiyle ifade edilemez; sınanmadı.
- Tam yarım noktaya düşen bir V50 bu formülde (π çarpanı yüzünden) kurulamadığından `half_up` ile `half_even`
  ayrımı bu becerinin vektörleriyle sınanamadı.

## contract-example-1
Sözleşme Örnek 1 (`decimals` 4), ara değerler sözleşmeyle basamak basamak aynı.
T1: a1 0.3, a2 0.09, V50 = 0.28274333882308139146163790449515525957774524594376 → 0.2827 (0.09 × π ≈ 0.28274).
T2: a1 0.455, a2 0.207025, V50 = 1.0081017396196117650487295569563305811314244421037 → 1.0081.
T3: a1 0.2, a2 0.04, V50 = 0.078539816339744830961566084581987572104929234984375 → 0.0785.

## contract-example-2
Sözleşme Örnek 2 (`decimals` 3); `not` sütunu (boş, `kabuklu`, `x`) denetlenmez.
K1: V50 = 0.0000078539816339744830961566084581987572104929234984378 → 0.000.
K2: a1 0.3825, a2 0.14630625, V50 = 1.3789039205228150609844753554848103065532163463120 → 1.379.
K3: a1 1E-10, a2 1E-20, V50 = 7.8539816339744830961566084581987572104929234984378E-21 → 0.000.

## log-volume-mixed
`decimals` 3; `tur` sütunu taşınır.
L1 d 25, L 3: a1 0.25, a2 0.0625; V50 = 0.14726215563702155805293640859122669769674231559570 → 0.147
(0.785398 × 0.0625 × 3 ≈ 0.14726).
L2 d 52.3, L 8.4: a1 0.523, a2 0.273529; V50 = 1.8045650635819013649192416021686242032642918521475 → 1.805
(0.785398 × 0.273529 × 8.4 ≈ 1.80457; 4. kesir basamağı 5, sonrası 65… → yukarı).
L3 d 14, L 1.2: a1 0.14, a2 0.0196; V50 = 0.018472564803107984242160343093683476959079356068326 → 0.018.

## decimals-zero
`decimals` 0, nokta yazılmaz. (100, 1): V50 = 0.78539816339744830961566084581987572104929234984378 → 1.
(30, 4): 0.28274… → 0. (45.5, 6.2): 1.00810… → 1. (60, 10): a2 0.36, V50 =
2.8274333882308139146163790449515525957774524594375 → 3.

## decimals-eight
`decimals` 8. (30, 4): 0.28274333|88… → 0.28274334. (200, 1): a1 2, a2 4, a3 = 12.566370614359172953850573533118011536788677597500
(50 basamağa yuvarlandı), a4 = V50 = 3.1415926535897932384626433832795028841971693993750 → 3.14159265.

## diameter-min
d 0.00000001 (en küçük pozitif), L 99999999999999999999999999999999 (32 tam basamak), `decimals` 8.
a1 1E-10, a2 1E-20, a4 = 7.8539816339744830961566084581987572104929234984378E-21; V50 = a4 × L =
785398163397.44830961566084581986786706765837536068 → 785398163397.44830962 (≈ 7.854 × 10^-21 × 10^32).

## length-min
d 100000000, L 0.00000001 (en küçük pozitif), `decimals` 8. a1 1000000, a2 10^12, a4 ≈ 785398163397.4483 m²;
V50 = 7853.9816339744830961566084581987572104929234984378 → 7853.98163397.

## integer-digits-max
`decimals` 2, d 1000000000000000000 (10^18): a1 10^16, a2 10^32, a4 = 7.8539816339744830961566084581987572104929234984378E+31.
L 1: V50 = 78539816339744830961566084581987.572104929234984378 → 78539816339744830961566084581987.57 (32 tam basamak).
L 1.27: V50 = 99745566751475935321188927419124.216573260128430160 → 99745566751475935321188927419124.22 (32 tam basamak).
Hemen dışı (geçersiz vektör): L 1.28 → V50 = 100530964914873383630804588264944.09229430942078000 ≥ 10^32.

## fraction-digits-max
`decimals` 8, d 30.12345678, L 4.00000001 (sekizer kesir basamağı): a1 0.3012345678, a2 = 0.09074226483765279684 (kesin);
V50 = 0.28507523329675752002165330870265540911756697700886 → 0.28507523 (0.785398 × 0.0907423 × 4 ≈ 0.28508).

## no-rows
Sözleşme Örnek 3: satırsız tablo, columns sonuna `volume_m3`, rows boş.

## exact-names
`diameter_column` `" "` (yalnız boşluk), `length_column` `D` (büyük harf). Küçük `d` (abc, boş) ve `Volume_m3`
(boş, x) adı geçmeyen sütunlardır, denetlenmez. `decimals` 4: (30, 4) → 0.2827; (45.5, 6.2) → 1.0081 (Örnek 1).

## decimal-forms
`decimals` 4; üç satırın değeri d = 30, L = 4: `030.0`/`4`, `30.00000000`/`04`, `0030`/`4.0` → hepsi 0.2827
(Örnek 1 T1). Hücreler olduğu gibi taşınır.

## independent-rows
`decimals` 4; birebir aynı iki T1 satırı (30, 4) ikisi de 0.2827; T2 (20, 2.5) → 0.0785.

## zero-after-rounding
`decimals` 8. (1, 0.00000001): a1 0.01, a2 0.0001, a4 = 0.000078539816…; V50 = 7.8539816339744830961566084581987572104929234984378E-13 → 0.00000000.
(0.00000001, 0.00000001): V50 = 7.8539816339744830961566084581987572104929234984378E-29 → 0.00000000.
(1, 0.1): V50 = 0.0000078539816339744830961566084581987572104929234984378 → 0.00000785 (9. kesir 3, aşağı).

## large-value-exact
`decimals` 8. (100000, 1000): a1 1000, a2 1000000, a4 = 785398.16339744830961566…; V50 =
785398163.39744830961566084581987572104929234984378 → 785398163.39744831.
(1000000, 1): a1 10000, a2 10^8; V50 = 78539816.339744830961566084581987572104929234984378 → 78539816.33974483.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, dec, d="d", L="L": {  # noqa: E731
    "table": tablo, "diameter_column": d, "length_column": L, "decimals": dec}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
DL = ["d", "L"]
DLV = ["d", "L", "volume_m3"]
C1 = ["tomruk", "d", "L"]
C1V = C1 + ["volume_m3"]
R1 = [["T1", "30", "4"], ["T2", "45.5", "6.2"], ["T3", "20", "2.5"]]
C2 = ["no", "orta_cap", "boy", "not"]
R2 = [["K1", "1", "0.1", ""], ["K2", "38.25", "12", "kabuklu"], ["K3", "0.00000001", "1", "x"]]
C3 = ["tomruk", "tur", "d", "L"]
R3 = [["L1", "karacam", "25", "3"], ["L2", "kayin", "52.3", "8.4"], ["L3", "ladin", "14", "1.2"]]
R0 = [["100", "1"], ["30", "4"], ["45.5", "6.2"], ["60", "10"]]
E18 = "1" + "0" * 18
N32 = "9" * 32
CN = [" ", "D", "d", "Volume_m3"]
RN = [["30", "4", "abc", ""], ["45.5", "6.2", "", "x"]]
RF = [["a", "030.0", "4"], ["b", "30.00000000", "04"], ["c", "0030", "4.0"]]
CF = ["etiket", "d", "L"]
RI = [["T1", "30", "4"], ["T1", "30", "4"], ["T2", "20", "2.5"]]
RZ = [["1", "0.00000001"], ["0.00000001", "0.00000001"], ["1", "0.1"]]
RB = [["100000", "1000"], ["1000000", "1"]]
GT = lambda satirlar: T(DL, satirlar)  # noqa: E731
VEKTORLER = [
    # tipik
    {"id": "contract-example-1", "case": "typical", "covers": ["log-volume"], "oracle": "contract-example-1",
     "input": B(T(C1, R1), 4), "expected": SONUC(C1V, EK(R1, ["0.2827", "1.0081", "0.0785"]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["log-volume", "unnamed-columns", "zero-after-rounding"],
     "oracle": "contract-example-2", "input": B(T(C2, R2), 3, "orta_cap", "boy"),
     "expected": SONUC(C2 + ["volume_m3"], EK(R2, ["0.000", "1.379", "0.000"]))},
    {"id": "log-volume-mixed", "case": "typical", "covers": ["log-volume"], "oracle": "log-volume-mixed",
     "input": B(T(C3, R3), 3), "expected": SONUC(C3 + ["volume_m3"], EK(R3, ["0.147", "1.805", "0.018"]))},
    # decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-zero",
     "input": B(GT(R0), 0), "expected": SONUC(DLV, EK(R0, ["1", "0", "1", "3"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": B(GT([["30", "4"], ["200", "1"]]), 8),
     "expected": SONUC(DLV, [["30", "4", "0.28274334"], ["200", "1", "3.14159265"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT([["30", "4"]]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT([["30", "4"]]), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT([["30", "4"]]), "4")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT([["30", "4"]]), True)},
    # çap
    {"id": "diameter-min", "case": "boundary", "covers": ["diameter-positive", "integer-digits-max"],
     "oracle": "diameter-min", "input": B(GT([["0.00000001", N32]]), 8),
     "expected": SONUC(DLV, [["0.00000001", N32, "785398163397.44830962"]])},
    {"id": "diameter-zero", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "4"], ["0", "4"]]), 4)},
    {"id": "diameter-negative-zero", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["-0", "4"]]), 4)},
    {"id": "diameter-negative", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["-0.00000001", "4"]]), 4)},
    # boy
    {"id": "length-min", "case": "boundary", "covers": ["length-positive"], "oracle": "length-min",
     "input": B(GT([["100000000", "0.00000001"]]), 8),
     "expected": SONUC(DLV, [["100000000", "0.00000001", "7853.98163397"]])},
    {"id": "length-zero", "case": "invalid", "covers": ["length-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "0.0"]]), 4)},
    {"id": "length-negative", "case": "invalid", "covers": ["length-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "-4"]]), 4)},
    # 32 tam basamak
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(GT([[E18, "1"], [E18, "1.27"]]), 2),
     "expected": SONUC(DLV, [[E18, "1", "78539816339744830961566084581987.57"],
                             [E18, "1.27", "99745566751475935321188927419124.22"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(GT([[E18, "1.27"], [E18, "1.28"]]), 2)},
    {"id": "length-33-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(GT([["0.00000001", "1" + "0" * 32]]), 8)},
    # kesir basamağı
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(GT([["30.12345678", "4.00000001"]]), 8),
     "expected": SONUC(DLV, [["30.12345678", "4.00000001", "0.28507523"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(GT([["30.123456789", "4"]]), 8)},
    # satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C1, []), 4), "expected": SONUC(C1V, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(C1, []), 9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(C1, []), 4, "d", "boy")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(C1V, []), 4)},
    # uçlar
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unnamed-columns"], "oracle": "exact-names",
     "input": B(T(CN, RN), 4, " ", "D"), "expected": SONUC(CN + ["volume_m3"], EK(RN, ["0.2827", "1.0081"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(CF, RF), 4), "expected": SONUC(CF + ["volume_m3"], EK(RF, ["0.2827", "0.2827", "0.2827"]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": B(T(C1, RI), 4), "expected": SONUC(C1V, EK(RI, ["0.2827", "0.2827", "0.0785"]))},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["zero-after-rounding"], "oracle": "zero-after-rounding",
     "input": B(GT(RZ), 8), "expected": SONUC(DLV, EK(RZ, ["0.00000000", "0.00000000", "0.00000785"]))},
    {"id": "large-value-exact", "case": "edge", "covers": ["large-value-exact"], "oracle": "large-value-exact",
     "input": B(GT(RB), 8), "expected": SONUC(DLV, EK(RB, ["785398163.39744831", "78539816.33974483"]))},
    # önkoşullar ve şema
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30", "4"]]), 4, "d", "d")},
    {"id": "case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(GT([["30", "4"]]), 4, "D", "L")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(DLV, [["30", "4", ""]]), 4)},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30", "4"], ["", "4"]]), 4)},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme", "input": B(GT([[" 30", "4"]]), 4)},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30", "4e0"]]), 4)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30", "4"], ["20"]]), 4)},
    {"id": "duplicate-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["d", "L", "d"], [["30", "4", "1"]]), 4)},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GT([["30", "4"]]), "diameter_column": "d", "length_column": "L"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(GT([["30", "4"]]), 4), "formula": "smalian"}},
]
