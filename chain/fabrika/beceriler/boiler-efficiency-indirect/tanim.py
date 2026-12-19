from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "boiler-efficiency-indirect"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute Siegert-type flue gas loss and indirect boiler efficiency per row from flue gas temperature, "
            "combustion air temperature and O2, with coefficients supplied in the request, as two new columns.")
GOVDE = (
    "Her satırda baca gazı sıcaklığı tA (`flue_temp_column`), yakma havası sıcaklığı tL (`air_temp_column`) ve "
    "baca gazı O2 oranından (`o2_column`, hacimce % kuru gaz) Siegert tipi formülle baca gazı kaybını ve dolaylı "
    "yöntemle kazan verimini hesaplar; sonuçları `flue_gas_loss` (qA) ve `efficiency` (η) adlı iki sabit sütun "
    "olarak bu sırayla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Formül: "
    "qA = (tA − tL)·(A/(21 − O2) + B) %, η = 100 − qA − Q %. Katsayılar istekte verilir (`a1` = A > 0, "
    "`b` = B ≥ 0); beceri yakıtı tanımaz, sonuç verilen katsayılar kadar doğrudur.\n\n"
    "Girdi: `table`, `flue_temp_column`, `air_temp_column`, `o2_column`, `a1`, `b` (ondalık metin), `decimals` "
    "(0–8 tam sayı) zorunlu; `other_losses` isteğe bağlı: tam olarak `{\"column\": ad}` ya da "
    "`{\"constant\": ondalık metin}` (yoksa Q = 0, `null` olamaz). Başka alan yoktur.\n\n"
    "Değerler: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Her satırda "
    "tA ≥ tL (eşitlik geçerli, qA = 0), 0 ≤ O2 < 21, Q ≥ 0; sıcaklıklarda işaret sınırı yoktur. `a1`, `b`, "
    "`other_losses.constant` ve `decimals` satır olmasa da doğrulanır. Adı geçen sütunlar (en çok dört) "
    "birbirinden farklıdır ve tabloda vardır; `flue_gas_loss` ve `efficiency` tabloda yoktur. Kesin η < 0 olan "
    "tek bir satır bütün girdiyi geçersiz yapar (η = 0 geçerli; karşılaştırma yuvarlamadan önce).\n\n"
    "Hesap kesin kesirle yapılır; η yuvarlanmamış qA'dan hesaplanır. qA ve η ayrı ayrı, tek adımda `decimals` "
    "kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam o kadar basamakla "
    "yazılır; `-0` yazılmaz. Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir. Adı geçmeyen "
    "sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız iki sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "flue_temp_column", "air_temp_column", "o2_column", "a1", "b", "decimals"],
    "description": "Tablo, baca gazı ve hava sıcaklığı ile O2 sütunlarının adları, Siegert katsayıları A ve B, "
                   "isteğe bağlı diğer kayıplar (sütun ya da sabit) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "flue_temp_column": SUTUN_ADI, "air_temp_column": SUTUN_ADI, "o2_column": SUTUN_ADI,
        "a1": {"type": "string", "pattern": ONDALIK},
        "b": {"type": "string", "pattern": ONDALIK},
        "other_losses": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-other-losses", "constant-other-losses", "no-other-losses"]
SINIRLAR = ["a1-positive", "b-nonnegative", "decimals-range", "efficiency-zero", "flue-vs-air",
            "fraction-digits-max", "large-values", "no-rows", "o2-range", "other-losses-nonnegative"]
UCLAR = ["case-sensitive-names", "equal-decimal-forms", "exact-efficiency", "half-up-tie", "kelvin-offset",
         "negative-temps", "negative-zero", "not-a-tie", "repeated-rows", "unchecked-columns", "whitespace-names"]
KAPSAM = {
    "constant-other-losses": "Sabit diğer kayıplar 1.5 bütün satırlarda; tam yarı, eksi hava sıcaklığı, tA = tL "
                             "(sözleşme Örnek 1).",
    "column-other-losses": "Diğer kayıplar satırdaki sütundan; denetlenmeyen ek sütun (sözleşme Örnek 2).",
    "no-other-losses": "`other_losses` yok: Q = 0, η = 100 − qA.",
    "a1-positive": "`a1` 0.00000001 geçerli; `-0` (sıfır, satırsız tabloda) INVALID_INPUT.",
    "b-nonnegative": "`b` `0` geçerli; `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "efficiency-zero": "Kesin η = 0 geçerli (`0.00`), kesin η = −0.001 ve η = −0.00000001 INVALID_INPUT; "
                       "η = 0.004 `0.00` yazılır.",
    "flue-vs-air": "tA = tL ve tA = tL + 0.00000001 geçerli; tA = tL − 0.00000001 (son satırda) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve katsayılar geçerli; 9 kesir basamaklı O2 hücresi "
                           "INVALID_INPUT.",
    "large-values": "32 basamaklı ve 3·10^15, 8·10^15 büyüklüğünde sıcaklıklar (fark küçük) geçerli; `a1` "
                    "2.1·10^11 ile kesin η = 0 geçerli.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı; `other_losses.constant` eksi ise yine INVALID_INPUT.",
    "o2-range": "O2 `0` ve `20.99999999` geçerli; `21` ve `-0.00000001` INVALID_INPUT.",
    "other-losses-nonnegative": "Sabit ya da sütun Q = 0 geçerli; sütunda `-0.01` INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 7.245 → 7.25, 91.255 → 91.26, 2.5 → 3, 0.5 → 1, 99.5 → 100.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan: 0.12499999 → 0.12, 99.87500001 → 99.88.",
    "exact-efficiency": "η yuvarlanmamış qA'dan: qA 0.005 → `0.01`, η 99.995 → `100.00` (yazılı toplam 100.01); "
                        "qA 99.996 → `100.00`, η 0.004 → `0.00`.",
    "negative-temps": "Eksi tA ve eksi tL; yalnız fark kullanılır.",
    "kelvin-offset": "Aynı satır °C ve K (273.15 kaydırılmış) ile aynı sonucu verir.",
    "equal-decimal-forms": "`0180`, `020.0`, `03.000`, `00.66`, `0.0090`, `01.50` sayısal değeriyle hesaplanır; "
                           "hücreler aynen kalır.",
    "negative-zero": "`-0` tA, tL, O2, `b`, sabit Q geçerli ve sıfırdır; `-0` yazılmaz.",
    "repeated-rows": "Aynı satır iki kez: her biri ayrı ve aynı hesaplanır.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `?`, `abc`, `1e3` hücreleri denetlenmez, aynen taşınır.",
    "case-sensitive-names": "`O2` ile `o2` ayrı sütunlardır; girdide `Efficiency` adlı sütun sorun değildir.",
    "whitespace-names": "Yalnız boşluktan oluşan sütun adları (`\" \"`, `\"  \"`) olduğu gibi eşlenir.",
}
ORNEK_GECERLI = "constant-other-losses"
ORNEK_GECERSIZ = "o2-at-21"
OGRETI = ("Baca gazı kaybı qA, baca gazı ile yakma havası arasındaki sıcaklık farkının (A/(21 − O2) + B) ile "
          "çarpımıdır; verim η = 100 − qA − diğer kayıplar. Her şey kesin kesirle hesaplanır, η yuvarlanmamış "
          "qA'dan bulunur ve ikisi ayrı ayrı yalnız sonda yarımda sıfırdan uzağa yuvarlanır. tA < tL, O2 ∉ [0, 21) "
          "ya da kesin η < 0 olan tek bir satır bütün girdiyi geçersiz kılar.")
KAYNAK = ("Siegert formülü genel tanımı: qA = (tA − tL)·(A/(21 − O2) + B), η = 100 − qA − diğer kayıplar; O2 "
          "biçimi 1. BImSchV'de (resmî eser) yer alır. Bütün katsayılar ve sıcaklıklar uydurma sayılardır, bir "
          "yakıtın resmî katsayısı değildir; EN 12952-15, BS 845 gibi telifli standartlardan değer alınmadı. "
          "Beklenen sonuçlar beceri koşusundan önce sözleşmeden elle hesaplandı; yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile kesin değer ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: d = tA − tL, qA = d·(A/(21 − O2) + B) kesir olarak, η = 100 − qA − Q kesin qA'dan; sonra qA ve
η ayrı ayrı `decimals` basamağında kalan kısım yarımla karşılaştırılarak yuvarlandı (tam yarıda sıfırdan uzağa).
Bütün katsayılar ve sıcaklıklar uydurmadır.

Varsayımlar (sözleşme açıkça söylemiyor ya da örtük):
- `other_losses` yoksa Q = 0 (sözleşme Örnek 3'te açıkça yazılı).
- 32 tam basamak sınırı geçerli girdide erişilemez: qA ≥ 0, Q ≥ 0 ve η ≥ 0 zorunlu olduğundan 0 ≤ qA ≤ 100 ve
  0 ≤ η ≤ 100'dür. Büyük katsayı ya da büyük fark her zaman önce η < 0 kuralına takılır. Bu yüzden 33 basamaklı
  yuvarlanmış sonuç vektörü yazılmadı.
- `decimals` için JSON `2.0` sözleşmede geçersiz sayılır, ama vektör dosyası JCS ile yazıldığında `2.0` `2`'ye
  dönüşür; bu yüzden o durum vektörlenmedi.

## constant-other-losses
Sözleşme Örnek 1: A 0.66, B 0.009, Q 1.5, decimals 2.
K1 d 160, O2 3: 0.66/18 + 0.009 = 137/3000; qA = 548/75 = 7.30666… → 7.31; η = 100 − 7.30666… − 1.5 = 91.19333… →
91.19. K2 d 105, O2 10: 0.06 + 0.009 = 0.069; qA 7.245 → 7.25 (tam yarı); η 91.255 → 91.26 (tam yarı).
K3 d 215.5, O2 4.5: 0.04 + 0.009 = 0.049; qA 10.5595 → 10.56; η 87.9405 → 87.94. K4 d 0 → 0.00; η 98.5 → 98.50.

## column-other-losses
Sözleşme Örnek 2: A 0.68, B 0.007, Q sütundan, decimals 1. `not` sütunu (`gece`, boş, `?`) denetlenmez.
B1 d 185, O2 6: 185·(0.68/15 + 0.007) = 5809/600 = 9.68166… → 9.7; η = 100 − 9.68166… − 2 = 88.31833… → 88.3.
B2 d 135, O2 8.5: 135·0.0614 = 8.289 → 8.3; η 91.711 → 91.7. B3 d 230, O2 2: 18699/1900 = 9.84157… → 9.8;
η = 86.90842… → 86.9.

## no-other-losses
A 0.65, B 0.01, Q yok (0), decimals 2.
R1 150/30, O2 6: 120·(0.65/15 + 0.01) = 5.2 + 1.2 = 6.4 → 6.40; η 93.60.
R2 230/15, O2 5: 215·(0.040625 + 0.01) = 215·0.050625 = 10.884375 → 10.88; η 89.115625 → 89.12.
R3 99.5/12.25, O2 11.5: 87.25·0.65/9.5 = 56.7125/9.5 = 5.969736842…; + 0.8725 = 6.842236842… → 6.84;
η 93.157763157… → 93.16.

## decimals-range
Örnek 1 satırları ve katsayıları, decimals 0: K1 7.306… → 7, η 91.193… → 91; K2 7.245 → 7, η 91.255 → 91;
K3 10.5595 → 11, η 87.9405 → 88; K4 0 → 0, η 98.5 → 99 (tam yarı). Nokta yazılmaz.
decimals 8: K1 548/75 = 7.30666666|666… → 7.30666667; η 91.19333333|333… → 91.19333333. K2 7.24500000,
91.25500000. K3 10.55950000, 87.94050000. K4 0.00000000, 98.50000000.
decimals 9 → INVALID_INPUT.

## o2-range
A 0.000001, B 0, Q yok, decimals 2, d = 0.5 (100.5 − 100).
O2 20.99999999: 21 − O2 = 0.00000001; A/0.00000001 = 100; qA = 0.5·100 = 50 → 50.00; η 50.00.
O2 0: qA = 0.5·0.000001/21 = 0.0000000238… → 0.00; η = 99.9999999761… → 100.00.
O2 21 ve O2 -0.00000001 → INVALID_INPUT.

## flue-vs-air
A 0.66, B 0.009, O2 3 (137/3000), Q yok, decimals 8.
20/20: qA 0 → 0.00000000; η 100.00000000. 20.00000001/20: qA = 0.00000001·137/3000 = 0.000000000456… →
0.00000000; η = 99.99999999|954… → 8. basamaktan sonra 954… ≥ yarım → 100.00000000.
Son satırda 19.99999999/20 (tA < tL) → INVALID_INPUT.

## efficiency-zero
A 1, B 0, O2 11 (A/10 = 0.1), Q yok, decimals 2.
1020/20: d 1000, qA 100 → 100.00; η 0 → 0.00 (geçerli). 1019.96/20: d 999.96, qA 99.996 → 100.00; η 0.004 → 0.00.
1020.01/20: qA 100.001, η = −0.001 < 0 → INVALID_INPUT (yuvarlansa 0.00 olurdu).
Q sütundan: 920/20, Q 10: qA 90 → 90.00; η 0 → 0.00. Sabit Q 10.00000001 ile 920/20: η = −0.00000001 →
INVALID_INPUT.

## a1-positive
A 0.00000001, B 0.01, 120/20, O2 1, Q yok, decimals 8: qA = 100·(0.00000001/20 + 0.01) = 0.00000005 + 1 =
1.00000005; η 98.99999995. `a1` -0 (sıfırdır; satırsız tabloda da) → INVALID_INPUT.

## b-nonnegative
A 1, B 0, 120/20, O2 1, sabit Q 0, decimals 2: qA = 100·0.05 = 5 → 5.00; η 95.00. B -0.00000001 → INVALID_INPUT.

## other-losses-nonnegative
Sabit Q 0: yukarıdaki b-nonnegative vektörü. Sütun Q 0: column-other-losses B2 satırı (0 → η 91.7).
Sütunda -0.01 → INVALID_INPUT; satırsız tabloda sabit -0.00000001 → INVALID_INPUT.

## fraction-digits-max
A 1.00000000, B 0.00000000, tA 100.00000001, tL 0.00000001, O2 1.00000000, sabit Q 0.00000000, decimals 8: d 100,
qA = 100·1/20 = 5 → 5.00000000; η 95.00000000. O2 hücresi 3.000000001 (9 kesir) → INVALID_INPUT.

## large-values
A 0.63, B 0.01, Q yok, decimals 2. N = 32 dokuz.
N / (31 dokuz ve 8): d 1, O2 0: 0.63/21 + 0.01 = 0.04 → qA 0.04; η 99.96.
3000000000000000 / 2999999999999900: d 100, O2 7.5: 0.63/13.5 = 0.04666…; + 0.01 = 0.05666…; qA 5.666… → 5.67;
η 94.333… → 94.33.
-7999999999999990 / -8000000000000000: d 10, O2 0: qA 0.4 → 0.40; η 99.60.
A 210000000000, B 0, 20.00000001/20, O2 0: qA = 0.00000001·210000000000/21 = 0.00000001·10^10 = 100 →
100.00; η 0 → 0.00 (geçerli).

## no-rows
columns ["id","tA","tL","O2"], rows []: sabit Q 2 ile ve sütun Q ile (`diger` sütunu) → columns + flue_gas_loss,
efficiency; rows []. Sözleşme Örnek 3: `other_losses` yok, rows [] → aynı biçim.
Satırsızken a1 -0 ve sabit Q -0.00000001 → INVALID_INPUT.

## half-up-tie
A 1, B 0, O2 1 (0.05 / derece), Q yok, decimals 0.
70/20: qA 2.5 → 3; η 97.5 → 98. 30/20: qA 0.5 → 1; η 99.5 → 100. 50/20: qA 1.5 → 2; η 98.5 → 99.

## not-a-tie
A 1, B 0, O2 1, Q yok, decimals 2.
22.4999998/20: d 2.4999998, qA 0.12499999 → 0.12; η 99.87500001 → 99.88.
22.5000002/20: d 2.5000002, qA 0.12500001 → 0.13; η 99.87499999 → 99.87.

## exact-efficiency
A 1, B 0, O2 1, Q yok, decimals 2. 20.1/20: qA 0.005 → 0.01 (tam yarı); η 99.995 → 100.00 (tam yarı);
yazılı toplam 100.01. Ayrıca efficiency-zero'daki 1019.96 satırı: qA 100.00, η 0.00, kesin η 0.004.

## negative-temps
A 0.66, B 0.009, O2 3 (137/3000), Q yok, decimals 2.
-10/-40: d 30, qA = 30·137/3000 = 1.37; η 98.63. 0/-20.5: d 20.5, qA = 2808.5/3000 = 0.936166… → 0.94;
η 99.063833… → 99.06.

## kelvin-offset
A 0.66, B 0.009, sabit Q 1.5, decimals 2. 180/20 (°C), 453.15/293.15 (K) ve yine 180/20 (°C): üçünde d 160 → 7.31, 91.19.

## equal-decimal-forms
tA 0180, tL 020.0, O2 03.000, A 00.66, B 0.0090, sabit Q 01.50, decimals 2 → Örnek 1 K1 ile aynı: 7.31, 91.19.
Hücreler aynen kalır.

## negative-zero
A 0.42, B -0, sabit Q -0, decimals 2.
-0/0, O2 -0: d 0 → 0.00; η 100.00. 5/-0, O2 -0.0: d 5, 0.42/21 = 0.02 → qA 0.1 → 0.10; η 99.90.

## repeated-rows
kelvin-offset vektöründe C satırı iki kez (1. ve 3. satır): ikisi de ayrı ayrı 7.31, 91.19.

## unchecked-columns
Örnek 2'deki `not` sütunu ve case-sensitive-names'teki `o2` (`abc`), `Efficiency` (`1e3`) sütunları denetlenmez.

## case-sensitive-names
columns O2, o2, Efficiency, t1, t2; o2_column O2. A 1, B 0, Q yok, decimals 2. Satır 1/abc/1e3/120/20: d 100,
qA 5 → 5.00; η 95.00. `o2` ve `Efficiency` adlı sütunlar aynen kalır.

## whitespace-names
columns " ", "  ", "x"; flue " ", air "  ", o2 "x"; A 1, B 0, Q yok, decimals 1. 120/20/1: qA 5.0; η 95.0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, ta, tl, o2, a1, b, ondalik, diger=None):
    girdi = {"table": tablo, "flue_temp_column": ta, "air_temp_column": tl, "o2_column": o2, "a1": a1, "b": b,
             "decimals": ondalik}
    if diger is not None:
        girdi["other_losses"] = diger
    return girdi


SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIK = ["flue_gas_loss", "efficiency"]
N = "9" * 32

# sözleşme Örnek 1 ve 2
K_SUT = ["kazan", "t_baca", "t_hava", "o2"]
K_SAT = [["K1", "180", "20", "3"], ["K2", "125", "20", "10"], ["K3", "210.5", "-5", "4.5"], ["K4", "20", "20", "0"]]
KB = lambda satirlar, ondalik, diger=SAB("1.5"), a1="0.66", b="0.009": B(  # noqa: E731
    T(K_SUT, satirlar), "t_baca", "t_hava", "o2", a1, b, ondalik, diger)
B_SUT = ["id", "tA", "tL", "O2", "diger", "not"]
B_SAT = [["B1", "200", "15", "6", "2.0", "gece"], ["B2", "160", "25", "8.5", "0", ""],
         ["B3", "240", "10", "2", "3.25", "?"]]
BB = lambda satirlar, diger=SUT("diger"), ondalik=1: B(  # noqa: E731
    T(B_SUT, satirlar), "tA", "tL", "O2", "0.68", "0.007", ondalik, diger)
# genel üç sütunlu tablo: sicaklik, hava, o2
G = ["ta", "tl", "o2"]
GB = lambda satirlar, a1, b, ondalik, diger=None, sutunlar=G: B(  # noqa: E731
    T(sutunlar, satirlar), "ta", "tl", "o2", a1, b, ondalik, diger)

R_SAT = [["R1", "150", "30", "6"], ["R2", "230", "15", "5"], ["R3", "99.5", "12.25", "11.5"]]
O2_SAT = [["100.5", "100", "20.99999999"], ["100.5", "100", "0"]]
FA_SAT = [["20", "20", "3"], ["20.00000001", "20", "3"]]
EZ_SAT = [["1020", "20", "11"], ["1019.96", "20", "11"]]
LV_SAT = [[N, "9" * 31 + "8", "0"], ["3000000000000000", "2999999999999900", "7.5"],
          ["-7999999999999990", "-8000000000000000", "0"]]
HU_SAT = [["70", "20", "1"], ["30", "20", "1"], ["50", "20", "1"]]
NT_SAT = [["22.4999998", "20", "1"], ["22.5000002", "20", "1"]]
NZ_SAT = [["-0", "0", "-0"], ["5", "-0", "-0.0"]]
CS_SUT = ["O2", "o2", "Efficiency", "t1", "t2"]
CS_SAT = [["1", "abc", "1e3", "120", "20"]]
FD_SAT = [["100.00000001", "0.00000001", "1.00000000"]]

VEKTORLER = [
    # bölümler
    {"id": "constant-other-losses", "case": "typical", "covers": ["constant-other-losses", "half-up-tie",
                                                                  "flue-vs-air"],
     "oracle": "constant-other-losses", "input": KB(K_SAT, 2),
     "expected": SONUC(K_SUT + CIK, EK(K_SAT, [("7.31", "91.19"), ("7.25", "91.26"), ("10.56", "87.94"),
                                               ("0.00", "98.50")]))},
    {"id": "column-other-losses", "case": "typical", "covers": ["column-other-losses", "other-losses-nonnegative",
                                                                "unchecked-columns"],
     "oracle": "column-other-losses", "input": BB(B_SAT),
     "expected": SONUC(B_SUT + CIK, EK(B_SAT, [("9.7", "88.3"), ("8.3", "91.7"), ("9.8", "86.9")]))},
    {"id": "no-other-losses", "case": "typical", "covers": ["no-other-losses"], "oracle": "no-other-losses",
     "input": B(T(["hat", "tf", "tt", "o"], R_SAT), "tf", "tt", "o", "0.65", "0.01", 2),
     "expected": SONUC(["hat", "tf", "tt", "o"] + CIK, EK(R_SAT, [("6.40", "93.60"), ("10.88", "89.12"),
                                                                 ("6.84", "93.16")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": KB(K_SAT, 0),
     "expected": SONUC(K_SUT + CIK, EK(K_SAT, [("7", "91"), ("7", "91"), ("11", "88"), ("0", "99")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": KB(K_SAT, 8),
     "expected": SONUC(K_SUT + CIK, EK(K_SAT, [("7.30666667", "91.19333333"), ("7.24500000", "91.25500000"),
                                               ("10.55950000", "87.94050000"), ("0.00000000", "98.50000000")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": KB(K_SAT, 9)},
    {"id": "o2-limits", "case": "boundary", "covers": ["o2-range", "no-other-losses"], "oracle": "o2-range",
     "input": GB(O2_SAT, "0.000001", "0", 2),
     "expected": SONUC(G + CIK, EK(O2_SAT, [("50.00", "50.00"), ("0.00", "100.00")]))},
    {"id": "o2-at-21", "case": "invalid", "covers": ["o2-range"], "oracle": "sozlesme",
     "input": BB([B_SAT[0], ["B2", "160", "25", "21", "0", ""]])},
    {"id": "o2-below-zero", "case": "invalid", "covers": ["o2-range"], "oracle": "sozlesme",
     "input": GB([["100.5", "100", "-0.00000001"]], "0.000001", "0", 2)},
    {"id": "flue-air-equal", "case": "boundary", "covers": ["flue-vs-air"], "oracle": "flue-vs-air",
     "input": GB(FA_SAT, "0.66", "0.009", 8),
     "expected": SONUC(G + CIK, EK(FA_SAT, [("0.00000000", "100.00000000"), ("0.00000000", "100.00000000")]))},
    {"id": "flue-below-air", "case": "invalid", "covers": ["flue-vs-air"], "oracle": "sozlesme",
     "input": GB(FA_SAT + [["19.99999999", "20", "3"]], "0.66", "0.009", 8)},
    {"id": "efficiency-zero", "case": "boundary", "covers": ["efficiency-zero", "exact-efficiency"],
     "oracle": "efficiency-zero", "input": GB(EZ_SAT, "1", "0", 2),
     "expected": SONUC(G + CIK, EK(EZ_SAT, [("100.00", "0.00"), ("100.00", "0.00")]))},
    {"id": "efficiency-zero-column", "case": "boundary", "covers": ["efficiency-zero", "column-other-losses"],
     "oracle": "efficiency-zero", "input": GB([["920", "20", "11", "10"]], "1", "0", 2, SUT("q"), G + ["q"]),
     "expected": SONUC(G + ["q"] + CIK, [["920", "20", "11", "10", "90.00", "0.00"]])},
    {"id": "efficiency-negative-tiny", "case": "invalid", "covers": ["efficiency-zero"], "oracle": "sozlesme",
     "input": GB([["1020.01", "20", "11"]], "1", "0", 2)},
    {"id": "efficiency-negative-constant", "case": "invalid", "covers": ["efficiency-zero"], "oracle": "sozlesme",
     "input": GB([["920", "20", "11"]], "1", "0", 2, SAB("10.00000001"))},
    {"id": "a1-tiny", "case": "boundary", "covers": ["a1-positive"], "oracle": "a1-positive",
     "input": GB([["120", "20", "1"]], "0.00000001", "0.01", 8),
     "expected": SONUC(G + CIK, [["120", "20", "1", "1.00000005", "98.99999995"]])},
    {"id": "a1-negative-zero-no-rows", "case": "invalid", "covers": ["a1-positive", "no-rows"],
     "oracle": "sozlesme", "input": KB([], 2, a1="-0")},
    {"id": "b-zero", "case": "boundary", "covers": ["b-nonnegative", "other-losses-nonnegative"],
     "oracle": "b-nonnegative", "input": GB([["120", "20", "1"]], "1", "0", 2, SAB("0")),
     "expected": SONUC(G + CIK, [["120", "20", "1", "5.00", "95.00"]])},
    {"id": "b-negative", "case": "invalid", "covers": ["b-nonnegative"], "oracle": "sozlesme",
     "input": KB(K_SAT, 2, b="-0.00000001")},
    {"id": "other-losses-cell-negative", "case": "invalid", "covers": ["other-losses-nonnegative"],
     "oracle": "sozlesme", "input": BB([B_SAT[0], ["B2", "160", "25", "8.5", "-0.01", ""]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": GB(FD_SAT, "1.00000000", "0.00000000", 8, SAB("0.00000000")),
     "expected": SONUC(G + CIK, EK(FD_SAT, [("5.00000000", "95.00000000")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": KB([["K1", "180", "20", "3.000000001"]], 2)},
    {"id": "large-values", "case": "boundary", "covers": ["large-values", "negative-temps"],
     "oracle": "large-values", "input": GB(LV_SAT, "0.63", "0.01", 2),
     "expected": SONUC(G + CIK, EK(LV_SAT, [("0.04", "99.96"), ("5.67", "94.33"), ("0.40", "99.60")]))},
    {"id": "large-coefficient-zero-efficiency", "case": "boundary", "covers": ["efficiency-zero", "large-values"],
     "oracle": "large-values", "input": GB([["20.00000001", "20", "0"]], "210000000000", "0", 2),
     "expected": SONUC(G + CIK, [["20.00000001", "20", "0", "100.00", "0.00"]])},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["no-rows", "constant-other-losses"],
     "oracle": "no-rows", "input": B(T(["id", "tA", "tL", "O2"], []), "tA", "tL", "O2", "0.68", "0.007", 1,
                                     SAB("2")),
     "expected": SONUC(["id", "tA", "tL", "O2"] + CIK, [])},
    {"id": "no-rows-absent", "case": "boundary", "covers": ["no-rows", "no-other-losses"], "oracle": "no-rows",
     "input": {k: v for k, v in BB([]).items() if k != "other_losses"},
     "expected": SONUC(B_SUT + CIK, [])},
    {"id": "no-rows-negative-constant", "case": "invalid", "covers": ["no-rows", "other-losses-nonnegative"],
     "oracle": "sozlesme", "input": KB([], 2, SAB("-0.00000001"))},
    # uçlar
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": GB(HU_SAT, "1", "0", 0),
     "expected": SONUC(G + CIK, EK(HU_SAT, [("3", "98"), ("1", "100"), ("2", "99")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": GB(NT_SAT, "1", "0", 2),
     "expected": SONUC(G + CIK, EK(NT_SAT, [("0.12", "99.88"), ("0.13", "99.87")]))},
    {"id": "rounded-sum-deviation", "case": "edge", "covers": ["exact-efficiency", "half-up-tie"],
     "oracle": "exact-efficiency", "input": GB([["20.1", "20", "1"]], "1", "0", 2),
     "expected": SONUC(G + CIK, [["20.1", "20", "1", "0.01", "100.00"]])},
    {"id": "negative-temps", "case": "edge", "covers": ["negative-temps"], "oracle": "negative-temps",
     "input": GB([["-10", "-40", "3"], ["0", "-20.5", "3"]], "0.66", "0.009", 2),
     "expected": SONUC(G + CIK, [["-10", "-40", "3", "1.37", "98.63"], ["0", "-20.5", "3", "0.94", "99.06"]])},
    {"id": "kelvin-offset", "case": "edge", "covers": ["kelvin-offset", "repeated-rows"], "oracle": "kelvin-offset",
     "input": KB([["C", "180", "20", "3"], ["K", "453.15", "293.15", "3"], ["C", "180", "20", "3"]], 2),
     "expected": SONUC(K_SUT + CIK, [["C", "180", "20", "3", "7.31", "91.19"],
                                     ["K", "453.15", "293.15", "3", "7.31", "91.19"],
                                     ["C", "180", "20", "3", "7.31", "91.19"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": KB([["K1", "0180", "020.0", "03.000"]], 2, SAB("01.50"), a1="00.66", b="0.0090"),
     "expected": SONUC(K_SUT + CIK, [["K1", "0180", "020.0", "03.000", "7.31", "91.19"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": GB(NZ_SAT, "0.42", "-0", 2, SAB("-0")),
     "expected": SONUC(G + CIK, EK(NZ_SAT, [("0.00", "100.00"), ("0.10", "99.90")]))},
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names", "unchecked-columns"],
     "oracle": "case-sensitive-names", "input": B(T(CS_SUT, CS_SAT), "t1", "t2", "O2", "1", "0", 2),
     "expected": SONUC(CS_SUT + CIK, EK(CS_SAT, [("5.00", "95.00")]))},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": B(T([" ", "  ", "x"], [["120", "20", "1"]]), " ", "  ", "x", "1", "0", 1),
     "expected": SONUC([" ", "  ", "x"] + CIK, [["120", "20", "1", "5.0", "95.0"]])},
    # önkoşullar ve şema (sözleşme Örnek 4)
    {"id": "same-flue-air-column", "case": "invalid", "oracle": "sozlesme",
     "input": GB([["120", "20", "1"]], "1", "0", 2) | {"air_temp_column": "ta"}},
    {"id": "other-losses-column-is-o2", "case": "invalid", "oracle": "sozlesme", "input": BB(B_SAT, SUT("O2"))},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["ta", "tl", "o2", "efficiency"], [["120", "20", "1", ""]]), "ta", "tl", "o2", "1", "0", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**BB(B_SAT), "fuel": "gas"}},
]
