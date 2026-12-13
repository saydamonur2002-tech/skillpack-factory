from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "elevator-handling-capacity"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the classical up-peak round trip time, interval and five-minute handling capacity of each "
            "elevator group row exactly, with given stop and passenger transfer times, as three new columns.")
GOVDE = (
    "Her satır bir asansör grubudur. Ortalama yolcu sayısı P, ana kat üstündeki kat sayısı N, kat yüksekliği d_f "
    "(m), anma hızı v (m/s) ve asansör sayısı L sütunlarından; istekteki durak kaybı t_s ve yolcu geçiş süresi t_p "
    "(saniye) ile yükseliş tepe trafiği tur süresini (RTT), aralığı ve 5 dakikalık taşıma kapasitesini (HC5) "
    "hesaplar ve `rtt_s`, `interval_s`, `hc5` sütunlarını bu sırayla tablonun sonuna ekler. Diğer sütunlar, "
    "hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `passengers_column`, `floors_column`, `floor_height_column`, `speed_column`, `cars_column`, "
    "`stop_time_s`, `passenger_time_s` (ondalık metin), `decimals` (0–8 JSON tam sayısı); sekizi de zorunlu, başka "
    "alan yok; beş sütun adı birbirinden farklı ve tabloda var.\n\n"
    "- Ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar geçerli).\n"
    "- P değerce tam sayı, 1 ≤ P ≤ 100; N değerce tam sayı, 1 ≤ N ≤ 200; L değerce tam sayı, L ≥ 1; d_f > 0; "
    "v > 0; t_s ≥ 0; t_p ≥ 0 (t_s, t_p ve `decimals` satır olmasa da doğrulanır).\n"
    "- S = N·(1 − (1 − 1/N)^P); H = N − Σ_{i=1}^{N−1} (i/N)^P; RTT = 2·H·d_f/v + (S + 1)·t_s + 2·P·t_p; "
    "aralık = RTT / L; HC5 = 300·P·L / RTT. Hızlanma ve kapı süreleri t_s içindedir.\n"
    "- Kesin rasyonel hesap; üç değer kesin değerden ayrı ayrı `decimals` basamağına `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Aralık ve "
    "HC5 yuvarlanmış RTT'den değil kesin RTT'den hesaplanır. Yuvarlanmış değerlerden birinin tam kısmı 32 "
    "basamağı aşarsa girdi geçersizdir; sıfıra yuvarlanan HC5 geçerlidir.\n"
    "- Tabloda `rtt_s`, `interval_s` ya da `hc5` adlı sütun varsa girdi geçersizdir (harf duyarlı). Ad eşleşmesi "
    "birebir dizgi eşitliğidir; adı geçmeyen sütunlar denetlenmez; aynı satırlar ayrı ayrı işlenir.\n"
    "- Satırsız tablo: alanlar ve sütun adları denetlenir, yalnız üç sütun adı eklenir.\n\n"
    "Kapsam dışı: ekspres bölge, ana kat altı katlar, eşit olmayan kat nüfusu, inen ve katlar arası trafik, çift "
    "katlı kabin, hedef kat seçimli kontrol, yüzde kapasite. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "passengers_column", "floors_column", "floor_height_column", "speed_column",
                 "cars_column", "stop_time_s", "passenger_time_s", "decimals"],
    "description": "Asansör grubu tablosu, beş sütunun adı, durak kaybı ve yolcu geçiş süresi (saniye, ondalık "
                   "metin) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "passengers_column": SUTUN_ADI, "floors_column": SUTUN_ADI,
        "floor_height_column": SUTUN_ADI, "speed_column": SUTUN_ADI, "cars_column": SUTUN_ADI,
        "stop_time_s": {"type": "string", "pattern": ONDALIK},
        "passenger_time_s": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["carried-columns", "typical-groups"]
SINIRLAR = ["cars-min", "decimals-range", "floors-range", "integer-digits-max", "no-rows", "passengers-range",
            "positive-height-speed", "time-zero"]
UCLAR = ["column-names-exact", "duplicate-rows", "equal-decimal-forms", "exact-rtt-basis", "half-up-tie",
         "hc5-rounds-to-zero", "more-passengers-than-floors", "near-tie-exact", "single-floor"]
KAPSAM = {
    "typical-groups": "Sözleşmenin Örnek 1 ve Örnek 3 grupları (P 2, 1, 3 ve 12; N 4, 1, 2 ve 16).",
    "carried-columns": "Sözleşmenin Örnek 2'si: adı geçmeyen `not` sütunundaki boş ve metin hücreler taşınır.",
    "passengers-range": "P 1 ve 100 geçerli; 0, 101 ve tam sayı olmayan 2.5 INVALID_INPUT.",
    "floors-range": "N 1 ve 200 geçerli (P 1'de H = (N + 1)/2 = 100.5); 0 ve 201 INVALID_INPUT.",
    "cars-min": "L 1 geçerli; 0 ve tam sayı olmayan 1.5 INVALID_INPUT.",
    "positive-height-speed": "d_f ve v en küçük pozitif değer 0.00000001 geçerli; d_f `-0` ve v `0` INVALID_INPUT.",
    "time-zero": "t_s `0` ve `-0`, t_p `0` geçerli; -0.00000001 (iki alanda ayrı ayrı) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı RTT ve HC5 geçerli; yuvarlamayla 10^32'ye ulaşan RTT ve 33 basamaklı "
                          "HC5 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; sayı tipli `stop_time_s` ve tabloda olmayan sütun "
               "adı satırsızken de INVALID_INPUT.",
    "single-floor": "N = 1: S = 1, H = 1, RTT = 2·d_f/v + 2·t_s + 2·P·t_p.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.125 → 0.13, 2.5 → 3, 0.5 → 1 (`half_even` olsaydı 0.12, 2, 0).",
    "exact-rtt-basis": "Aralık ve HC5 kesin RTT'den: RTT 0.125, L 2 → aralık 0.06 (yuvarlanmış 0.13'ten 0.07 "
                       "olurdu), HC5 4800.00.",
    "near-tie-exact": "P 100, N 2: RTT = 1.5 − 0.75·2^-100, tam yarının hemen altında → `decimals` 0'da 1.",
    "more-passengers-than-floors": "P 10 > N 2: S = 1023/512 < 2 = min(P, N), H = 2047/1024.",
    "equal-decimal-forms": "`002.00`, `02`, `03.50`, `1.0`, `01`, `010.0`, `1.20` sayısal değerleriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
    "column-names-exact": "`RTT_s` ve `Hc5` çakışma sayılmaz ve taşınır; `p` ile `P` ayrı; yalnız boşluk olan `\" \"` "
                          "adı geçerli rol adıdır.",
    "duplicate-rows": "Aynı iki satır ayrı ayrı işlenir, birleştirilmez.",
    "hc5-rounds-to-zero": "Çok büyük RTT'de HC5 sıfıra yuvarlanır ve geçerlidir (`decimals` 0'da `0`).",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "passengers-zero"
OGRETI = ("Yükseliş tepe trafiğinde kabin ana katta P yolcu alır; yolcular N kattan birini bağımsız ve eşit "
          "olasılıkla seçer. Olası durak sayısı S = N·(1 − (1 − 1/N)^P), en yüksek dönüş katı "
          "H = N − Σ (i/N)^P. Tur süresi RTT = 2·H·d_f/v + (S + 1)·t_s + 2·P·t_p; aralık RTT/L; HC5 = 300·P·L/RTT. "
          "Hesap kesin kesirle yapılır; üç değer kesin değerden ayrı ayrı yarımda yukarı yuvarlanır.")
KAYNAK = ("Olası durak sayısı: Bassett Jones, \"The probable number of stops made by an elevator\", General "
          "Electric Review, 1923 (kamu malı). En yüksek dönüş katı: bağımsız ve eşit olasılıklı kat seçiminde en "
          "büyük katın beklenen değeri (temel olasılık türetmesi). RTT, aralık ve HC5 tanımları genel asansör "
          "trafik mühendisliği bilgisidir; telifli standart tablosu ya da katsayısı kullanılmadı. Beklenen "
          "sonuçlar beceri koşusundan önce, beceri kodunu görmeden elle hesaplandı (kapalı biçimler: P = 1'de "
          "H = (N + 1)/2, N = 1'de S = H = 1, N = 2'de S = 2 − 2^(1−P), H = 2 − 2^-P); yalnız aritmetik denetimi "
          "için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı (beceri kodu görülmeden). Gösterim: S olası durak sayısı, H en yüksek dönüş katı,
RTT = 2·H·d_f/v + (S + 1)·t_s + 2·P·t_p, aralık = RTT/L, HC5 = 300·P·L/RTT. Yuvarlama kesin değerden `half_up`.
Kapalı biçimler: P = 1 → S = 1, H = (N + 1)/2; N = 1 → S = 1, H = 1; N = 2 → S = 2 − 2^(1−P), H = 2 − 2^-P.
Aritmetik ayrıca `fractions.Fraction` ile denetlendi (beceri kodu değil).

Notlar ve varsayımlar (sözleşmeden türetilenler):
- t_s ve t_p için `-0` sıfırdır ve ≥ 0 koşulunu sağlar (sözleşme: "`-0` sıfırdır", "t_s ≥ 0, `0` geçerlidir").
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olarak serileşir ve girdi geçerli hâle gelir. Sözleşmede `2.0` geçersiz sayılsa da bu durum vektörle sınanamaz.
- 32 tam basamak sınırı yuvarlanmış yazılacak değere uygulanır (sözleşmede açık: 10^32'ye ulaşma dahil).
- P = 100 ile N = 200'ün birlikte olduğu (10 saniye sınırını zorlayan) satır için vektör yazılmadı; beklenen
  değeri elle türetmek pratik değil.

## contract-example-1 (typical-groups, single-floor, half-up-tie)
Sözleşme Örnek 1, t_s 10, t_p 1.2, decimals 2.
G1 P 2, N 4: S = 4·(1 − 9/16) = 7/4; H = 4 − 14/16 = 25/8. RTT = 2·25/8·3.5 + 11/4·10 + 4.8 = 21.875 + 27.5 +
4.8 = 54.175 → tam yarı → 54.18. Aralık 27.0875 → 27.09. HC5 = 1200/54.175 = 48000/2167 = 22.1504… → 22.15.
G2 N 1: RTT = 8 + 20 + 2.4 = 30.4 → 30.40; aralık 30.40; HC5 = 300/30.4 = 9.8684… → 9.87.
G3 P `3.0` = 3, N 2: S = 7/4, H = 15/8. RTT = 2·15/8·2 + 27.5 + 7.2 = 42.2 → 42.20; HC5 = 900/42.2 = 21.327… → 21.33.

## contract-example-2 (carried-columns)
t_s 6.5, t_p 1, decimals 1. A P 4, N 5: S = 5·369/625 = 2.952; H = 5 − 354/625 = 4.4336. RTT = 26.6016 + 25.688 +
8 = 60.2896 → 60.3; aralık 20.0965… → 20.1; HC5 = 3600/60.2896 = 59.71… → 59.7.
B P 1, N 3: S = 1, H = 2. RTT = 12 + 13 + 2 = 27 → 27.0; HC5 = 300/27 = 11.11… → 11.1. `not` hücreleri `` ve `x`
denetlenmeden taşınır.

## contract-example-3 (typical-groups)
P 12, N 16, d_f 3.3, v 1.6, L 4, t_s 7.5, t_p 1, decimals 1. S = 16·(1 − (15/16)^12) =
151728638820031/17592186044416 ≈ 8.6248; H = 16 − Σ_{i=1}^{15} (i/16)^12 = 535054916827623/35184372088832 ≈ 15.2072.
RTT = 2·H·2.0625 + (S + 1)·7.5 + 24 = 44730710680100943/281474976710656 ≈ 158.9154 → 158.9; aralık ≈ 39.7289 → 39.7;
HC5 = 14400/RTT ≈ 90.614 → 90.6.

## passengers-min-floors-max (passengers-range, floors-range, cars-min)
t_s 10, t_p 1, decimals 2, d_f 3, v 1, L 1.
P 1, N 200: S = 1, H = 201/2 = 100.5. RTT = 2·100.5·3 + 2·10 + 2·1·1 = 603 + 20 + 2 = 625 → 625.00; aralık 625.00;
HC5 = 300/625 = 0.48.
P 1, N 1: RTT = 6 + 20 + 2 = 28 → 28.00; HC5 = 300/28 = 10.714… → 10.71.

## passengers-max (passengers-range, floors-range, near-tie-exact, single-floor, time-zero)
t_s 0, t_p 0, decimals 0, v 1, L 1.
P 100, N 2, d_f 0.375: H = 2 − 2^-100. RTT = 2·(2 − 2^-100)·0.375 = 1.5 − 0.75·2^-100, tam yarının hemen altında →
1 (kayan nokta ya da ara yuvarlamayla 1.5 → 2 olurdu). Aralık 1. HC5 = 30000/RTT = 20000/(1 − 2^-101), 20000'in
hemen üstü → 20000.
P 100, N 1, d_f 3: RTT = 6 → 6; aralık 6; HC5 = 30000/6 = 5000.

## passengers-zero, passengers-over, passengers-not-integer
P `0`, `101`, `2.5` (diğer satırlar geçerli) → INVALID_INPUT.

## floors-zero, floors-over
N `0`, `201` → INVALID_INPUT.

## cars-zero, cars-not-integer
L `0`, `1.5` → INVALID_INPUT.

## tiny-height-speed (positive-height-speed, decimals-range)
t_s 0, t_p 0, decimals 8, P 1, N 1, L 1.
d_f 0.00000001, v 1: RTT = 0.00000002; aralık aynı; HC5 = 300/0.00000002 = 15000000000 → 15000000000.00000000.
d_f 1, v 0.00000001: RTT = 2/0.00000001 = 200000000 → 200000000.00000000; HC5 = 300/200000000 = 0.0000015 →
0.00000150.

## height-negative-zero, speed-zero
d_f `-0`, v `0` → INVALID_INPUT.

## stop-time-negative-zero (time-zero)
t_s `-0` (= 0), t_p `0`, decimals 3. P 2, N 4, d_f 3.5, v 1, L 2: H = 25/8. RTT = 2·25/8·3.5 = 21.875 → 21.875;
aralık 10.9375 → tam yarı → 10.938; HC5 = 1200/21.875 = 54.857142… → 54.857.

## stop-time-negative, passenger-time-negative
t_s ya da t_p `-0.00000001` → INVALID_INPUT.

## decimals-nine, decimals-negative, decimals-string
9, -1 ve `"2"` → INVALID_INPUT.

## integer-digits-max (integer-digits-max, hc5-rounds-to-zero, single-floor)
D = 99999999999999999999999999999999 (32 dokuz). P 1, N 1, d_f D, v 2, L 1, t_s 0, t_p 0, decimals 0.
RTT = 2·D/2 = D (32 basamak) → geçerli; aralık D; HC5 = 300/D ≈ 3·10^-30 → 0.

## integer-digits-over-by-rounding
Aynı, d_f `D.5`: RTT = D + 0.5 → decimals 0'da tam yarı → D + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## integer-digits-max-hc5 (integer-digits-max; L için üst sınır yalnız desen)
K = 666666666666666666666666666666 (30 altı). P 1, N 1, d_f 1, v 1, L K, t 0, decimals 2.
RTT = 2 → 2.00; aralık = 2/K ≈ 3·10^-30 → 0.00; HC5 = 150·K = 99999999999999999999999999999900 (32 basamak) →
99999999999999999999999999999900.00.

## integer-digits-over-hc5
L = K + 1 = 666666666666666666666666666667: HC5 = 150·(K + 1) = 100000000000000000000000000000050 (33 basamak) →
INVALID_INPUT.

## no-rows
columns [P, N, h, v, L], rows [] → columns [P, N, h, v, L, rtt_s, interval_s, hc5], rows [].
no-rows-stop-time-number: `stop_time_s` JSON sayısı 10 → INVALID_INPUT. no-rows-unknown-column: `cars_column`
`adet` tabloda yok → INVALID_INPUT.

## half-up-tie
decimals 2: P 1, N 1, d_f 0.0625, v 1, L 1, t 0: RTT = 0.125 → 0.13 (`half_even` 0.12); aralık 0.13;
HC5 = 300/0.125 = 2400 → 2400.00.

## half-up-tie-integer (half-up-tie, decimals-range)
decimals 0: d_f 1.25, v 1, L 5: RTT = 2.5 → 3 (`half_even` 2); aralık 0.5 → 1 (`half_even` 0); HC5 = 1500/2.5 = 600.

## exact-rtt-basis
decimals 2: d_f 0.0625, v 1, L 2: RTT 0.125 → 0.13; aralık = 0.0625 → 0.06 (yuvarlanmış RTT'den 0.065 → 0.07
olurdu); HC5 = 600/0.125 = 4800 → 4800.00 (yuvarlanmış RTT'den 600/0.13 = 4615.38 olurdu).

## more-passengers-than-floors
t_s 10, t_p 1, decimals 4. P 10, N 2, d_f 3, v 1.5, L 2: S = 2 − 2^-9 = 1023/512; H = 2 − 2^-10 = 2047/1024.
RTT = 2·(2047/1024)·2 + (1535/512)·10 + 20 = 2047/256 + 7675/256 + 20 = 9722/256 + 20 = 57.9765625 → 57.9766.
Aralık 28.98828125 → 28.9883. HC5 = 6000/57.9765625 = 768000/7421 = 103.49009… → 103.4901.

## equal-decimal-forms
P `002.00` = 2, N `02` = 2, d_f `03.50`, v `1.0`, L `01`, t_s `010.0` = 10, t_p `1.20` = 1.2, decimals 2.
S = 3/2, H = 7/4. RTT = 2·7/4·3.5 + 2.5·10 + 4.8 = 12.25 + 25 + 4.8 = 42.05 → 42.05; aralık 42.05;
HC5 = 600/42.05 = 14.2687… → 14.27. Hücreler olduğu gibi.

## column-names-exact
Sütunlar `RTT_s`, `p`, `P`, ` `, `h`, `v`, `L`, `Hc5`; N rolü ` ` sütununda. Satır P 2, N 4, d_f 3.5, v 1, L 2,
t_s 10, t_p 1.2, decimals 2 → Örnek 1 G1 ile aynı: 54.18, 27.09, 22.15. `RTT_s`, `p` (`abc`) ve `Hc5` taşınır.

## duplicate-rows
İki aynı G2 satırı (Örnek 1 alanları) → ikisi de 30.40, 30.40, 9.87.

## Diğer geçersizler
same-column-two-roles (`floor_height_column` ve `speed_column` ikisi `h`), output-column-exists (`hc5` var),
missing-cars-column, extra-field (`acceleration`), passengers-leading-space (` 8`, ikinci satırda) → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C5 = ["P", "N", "h", "v", "L"]
CIKIS = ["rtt_s", "interval_s", "hc5"]


def E(satirlar, ts="10", tp="1.2", ondalik=2, sutunlar=None, roller=("P", "N", "h", "v", "L")):
    return {"table": T(sutunlar or C5, satirlar), "passengers_column": roller[0], "floors_column": roller[1],
            "floor_height_column": roller[2], "speed_column": roller[3], "cars_column": roller[4],
            "stop_time_s": ts, "passenger_time_s": tp, "decimals": ondalik}


def SONUC(satirlar, sonuclar, sutunlar=None):
    return {"table": T((sutunlar or C5) + CIKIS, [s + r for s, r in zip(satirlar, sonuclar)])}


D32 = "9" * 32
K30 = "6" * 30
K30B = "6" * 29 + "7"
GECERLI1 = [["2", "4", "3.5", "1", "2"]]

ORN1_S = ["grup", "P", "N", "h", "v", "L"]
ORN1 = [["G1", "2", "4", "3.5", "1", "2"], ["G2", "1", "1", "4", "1", "1"], ["G3", "3.0", "2", "3", "1.5", "1"]]
ORN2_S = ["id", "yolcu", "kat", "kat_h", "hiz", "adet", "not"]
ORN2 = [["A", "4", "5", "3", "1", "3", ""], ["B", "1", "3", "3", "1", "1", "x"]]
ORN2_R = ("yolcu", "kat", "kat_h", "hiz", "adet")
B4 = [["1", "200", "3", "1", "1"], ["1", "1", "3", "1", "1"]]
B5 = [["100", "2", "0.375", "1", "1"], ["100", "1", "3", "1", "1"]]
TINY = [["1", "1", "0.00000001", "1", "1"], ["1", "1", "1", "0.00000001", "1"]]
ESIT = [["002.00", "02", "03.50", "1.0", "01"]]
ADLAR_S = ["RTT_s", "p", "P", " ", "h", "v", "L", "Hc5"]
ADLAR = [["x", "abc", "2", "4", "3.5", "1", "2", "y"]]
YINELENEN = [["G2", "1", "1", "4", "1", "1"], ["G2", "1", "1", "4", "1", "1"]]


def GEC(satirlar, **k):
    return E([["2", "4", "3.5", "1", "2"]] + satirlar, **k)


VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["half-up-tie", "single-floor", "typical-groups"],
     "oracle": "contract-example-1", "input": E(ORN1, sutunlar=ORN1_S),
     "expected": SONUC(ORN1, [["54.18", "27.09", "22.15"], ["30.40", "30.40", "9.87"],
                              ["42.20", "42.20", "21.33"]], ORN1_S)},
    {"id": "contract-example-2", "case": "typical", "covers": ["carried-columns"], "oracle": "contract-example-2",
     "input": E(ORN2, "6.5", "1", 1, ORN2_S, ORN2_R),
     "expected": SONUC(ORN2, [["60.3", "20.1", "59.7"], ["27.0", "27.0", "11.1"]], ORN2_S)},
    {"id": "contract-example-3", "case": "typical", "covers": ["typical-groups"], "oracle": "contract-example-3",
     "input": E([["12", "16", "3.3", "1.6", "4"]], "7.5", "1", 1),
     "expected": SONUC([["12", "16", "3.3", "1.6", "4"]], [["158.9", "39.7", "90.6"]])},
    # sınırlar
    {"id": "passengers-min-floors-max", "case": "boundary", "covers": ["cars-min", "floors-range", "passengers-range"],
     "oracle": "passengers-min-floors-max", "input": E(B4, "10", "1", 2),
     "expected": SONUC(B4, [["625.00", "625.00", "0.48"], ["28.00", "28.00", "10.71"]])},
    {"id": "passengers-max", "case": "boundary",
     "covers": ["floors-range", "near-tie-exact", "passengers-range", "single-floor", "time-zero"],
     "oracle": "passengers-max", "input": E(B5, "0", "0", 0),
     "expected": SONUC(B5, [["1", "1", "20000"], ["6", "6", "5000"]])},
    {"id": "passengers-zero", "case": "invalid", "covers": ["passengers-range"], "oracle": "sozlesme",
     "input": GEC([["0", "4", "3.5", "1", "2"]])},
    {"id": "passengers-over", "case": "invalid", "covers": ["passengers-range"], "oracle": "sozlesme",
     "input": GEC([["101", "4", "3.5", "1", "2"]])},
    {"id": "passengers-not-integer", "case": "invalid", "covers": ["passengers-range"], "oracle": "sozlesme",
     "input": GEC([["2.5", "4", "3.5", "1", "2"]])},
    {"id": "floors-zero", "case": "invalid", "covers": ["floors-range"], "oracle": "sozlesme",
     "input": GEC([["2", "0", "3.5", "1", "2"]])},
    {"id": "floors-over", "case": "invalid", "covers": ["floors-range"], "oracle": "sozlesme",
     "input": GEC([["1", "201", "3", "1", "1"]])},
    {"id": "cars-zero", "case": "invalid", "covers": ["cars-min"], "oracle": "sozlesme",
     "input": GEC([["2", "4", "3.5", "1", "0"]])},
    {"id": "cars-not-integer", "case": "invalid", "covers": ["cars-min"], "oracle": "sozlesme",
     "input": GEC([["2", "4", "3.5", "1", "1.5"]])},
    {"id": "tiny-height-speed", "case": "boundary", "covers": ["decimals-range", "positive-height-speed"],
     "oracle": "tiny-height-speed", "input": E(TINY, "0", "0", 8),
     "expected": SONUC(TINY, [["0.00000002", "0.00000002", "15000000000.00000000"],
                              ["200000000.00000000", "200000000.00000000", "0.00000150"]])},
    {"id": "height-negative-zero", "case": "invalid", "covers": ["positive-height-speed"], "oracle": "sozlesme",
     "input": GEC([["2", "4", "-0", "1", "2"]])},
    {"id": "speed-zero", "case": "invalid", "covers": ["positive-height-speed"], "oracle": "sozlesme",
     "input": GEC([["2", "4", "3.5", "0", "2"]])},
    {"id": "stop-time-negative-zero", "case": "boundary", "covers": ["half-up-tie", "time-zero"],
     "oracle": "stop-time-negative-zero", "input": E(GECERLI1, "-0", "0", 3),
     "expected": SONUC(GECERLI1, [["21.875", "10.938", "54.857"]])},
    {"id": "stop-time-negative", "case": "invalid", "covers": ["time-zero"], "oracle": "sozlesme",
     "input": E(GECERLI1, "-0.00000001", "1.2", 2)},
    {"id": "passenger-time-negative", "case": "invalid", "covers": ["time-zero"], "oracle": "sozlesme",
     "input": E(GECERLI1, "10", "-0.00000001", 2)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E(GECERLI1, ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E(GECERLI1, ondalik=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E(GECERLI1, ondalik="2")},
    {"id": "integer-digits-max", "case": "boundary",
     "covers": ["hc5-rounds-to-zero", "integer-digits-max", "single-floor"], "oracle": "integer-digits-max",
     "input": E([["1", "1", D32, "2", "1"]], "0", "0", 0),
     "expected": SONUC([["1", "1", D32, "2", "1"]], [[D32, D32, "0"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": E([["1", "1", D32 + ".5", "2", "1"]], "0", "0", 0)},
    {"id": "integer-digits-max-hc5", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max-hc5", "input": E([["1", "1", "1", "1", K30]], "0", "0", 2),
     "expected": SONUC([["1", "1", "1", "1", K30]], [["2.00", "0.00", "9" * 30 + "00.00"]])},
    {"id": "integer-digits-over-hc5", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": E([["1", "1", "1", "1", K30B]], "0", "0", 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": E([], "10", "1.2", 2), "expected": SONUC([], [])},
    {"id": "no-rows-stop-time-number", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": E([], 10, "1.2", 2)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": E([], roller=("P", "N", "h", "v", "adet"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": E([["1", "1", "0.0625", "1", "1"]], "0", "0", 2),
     "expected": SONUC([["1", "1", "0.0625", "1", "1"]], [["0.13", "0.13", "2400.00"]])},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie-integer", "input": E([["1", "1", "1.25", "1", "5"]], "0", "0", 0),
     "expected": SONUC([["1", "1", "1.25", "1", "5"]], [["3", "1", "600"]])},
    {"id": "exact-rtt-basis", "case": "edge", "covers": ["exact-rtt-basis"], "oracle": "exact-rtt-basis",
     "input": E([["1", "1", "0.0625", "1", "2"]], "0", "0", 2),
     "expected": SONUC([["1", "1", "0.0625", "1", "2"]], [["0.13", "0.06", "4800.00"]])},
    {"id": "more-passengers-than-floors", "case": "edge", "covers": ["more-passengers-than-floors"],
     "oracle": "more-passengers-than-floors", "input": E([["10", "2", "3", "1.5", "2"]], "10", "1", 4),
     "expected": SONUC([["10", "2", "3", "1.5", "2"]], [["57.9766", "28.9883", "103.4901"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": E(ESIT, "010.0", "1.20", 2), "expected": SONUC(ESIT, [["42.05", "42.05", "14.27"]])},
    {"id": "column-names-exact", "case": "edge", "covers": ["column-names-exact"], "oracle": "column-names-exact",
     "input": E(ADLAR, sutunlar=ADLAR_S, roller=("P", " ", "h", "v", "L")),
     "expected": SONUC(ADLAR, [["54.18", "27.09", "22.15"]], ADLAR_S)},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": E(YINELENEN, sutunlar=ORN1_S),
     "expected": SONUC(YINELENEN, [["30.40", "30.40", "9.87"], ["30.40", "30.40", "9.87"]], ORN1_S)},
    # alanlar arası kurallar ve şema
    {"id": "same-column-two-roles", "case": "invalid", "oracle": "sozlesme",
     "input": E(GECERLI1, roller=("P", "N", "h", "h", "L"))},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": E([["2", "4", "3.5", "1", "2", "0"]], sutunlar=C5 + ["hc5"])},
    {"id": "missing-cars-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in E(GECERLI1).items() if k != "cars_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**E(GECERLI1), "acceleration": "1"}},
    {"id": "passengers-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": GEC([[" 8", "4", "3.5", "1", "2"]])},
]
