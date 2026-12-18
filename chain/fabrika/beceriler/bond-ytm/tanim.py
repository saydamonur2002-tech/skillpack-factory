from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "bond-ytm"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Solve the yield to maturity of a bond valued on a coupon date from clean price, face, coupon rate and "
            "remaining periods, exactly, and append it half-up rounded as a new column of the shared table.")
GOVDE = (
    "Her satırda (bir tahvil, kupon tarihinde değerleme) temiz fiyat, nominal, yıllık kupon oranı ve kalan kupon "
    "dönemi sayısından vadeye kadar getiriyi (yıllık nominal oran, kesir; `0.0997` = %9,97) kesin yöntemle bulur "
    "ve `output_column` adlı tek yeni sütun olarak tablonun sonuna ekler. Diğer sütunlar ve satır sırası "
    "değişmez. Kaynak: genel tahvil matematiğinin fiyat-getiri denklemi; kamu malı tanımı 31 CFR Part 356 Ek B, "
    "birikmiş faizsiz kupon tarihi hâli. Yatırım tavsiyesi değildir; yalnız aritmetik yapar.\n\n"
    "Girdi: `table`, `id_column`, `price_column`, `face_column`, `coupon_rate_column`, `periods_column`, "
    "`frequency`, `lower_rate`, `upper_rate`, `output_column`, `decimals`; on bir alanın hepsi zorunludur, başka "
    "alan yoktur.\n\n"
    "- Model: değerleme kupon ödendikten hemen sonra; kalan n kuponun ilki bir dönem sonra, anapara son kuponla. "
    "Birikmiş faiz sıfır, temiz fiyat = kirli fiyat. Dönem kuponu C = c × F / f; dönemlik getiri y / f.\n"
    "- P(y) = Σ_{k=1..n} C / (1 + y/f)^k + F / (1 + y/f)^n (y > −f); P kesin azalandır, kök y* tektir.\n"
    "- Fiyat ve nominal ondalık metin ve > 0, aynı ölçekte (beceri ölçek dönüşümü yapmaz). Kupon oranı ondalık "
    "metin, 0 ≤ c ≤ 1 (`-0` geçerli). Kalan dönem `^[1-9][0-9]{0,3}$`, değeri 1–1200.\n"
    "- `frequency` JSON tam sayısı 1, 2, 4 ya da 12. `lower_rate`, `upper_rate` ondalık metin ve "
    "−`frequency` < `lower_rate` < `upper_rate` ≤ 100. `decimals` JSON tam sayısı 1–8. Bu dört alan satır "
    "olmasa da doğrulanır.\n"
    "- Kök arama aralığı: P(`upper_rate`) ≤ fiyat ≤ P(`lower_rate`) (iki uç dahil); bir satırda sağlanmazsa "
    "bütün girdi geçersizdir.\n"
    "- Sonuç y*'ın `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışıdır; tam `decimals` "
    "kesir basamağıyla yazılır, `-0` yazılmaz. Bütün hesap kesin rasyoneldir (kayan nokta yok).\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Bütün "
    "hücreler metindir. Adlar birebir dizgidir (kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad geçerli). "
    "Beş girdi sütunu tabloda vardır ve birbirinden farklıdır; `output_column` tabloda yoktur. Kimlik hücresi "
    "`\"\"` olamaz, kimlikler birbirinden farklıdır. Adı geçmeyen sütunlar denetlenmez, aynen kopyalanır. Kurala "
    "uymayan tek bir hücre ya da tek satırın aralık dışı kökü bütün girdiyi INVALID_INPUT yapar. Satırsız "
    "tablo: yalnız `output_column` adı eklenir.\n\n"
    "Kapsam dışı: birikmiş faiz, iki kupon arası değerleme, düzensiz ilk/son dönem, gün sayımı, takvim, vergi, "
    "komisyon, opsiyonlu, değişken ya da enflasyona bağlı kupon, amortismanlı anapara, getiri eğrisi.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "price_column", "face_column", "coupon_rate_column", "periods_column",
                 "frequency", "lower_rate", "upper_rate", "output_column", "decimals"],
    "description": "Tahvil tablosu, kimlik, fiyat, nominal, kupon oranı ve kalan dönem sütunlarının adları, yılda "
                   "kupon sayısı, kök arama aralığı (alt ve üst oran), yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "price_column": SUTUN_ADI, "face_column": SUTUN_ADI,
        "coupon_rate_column": SUTUN_ADI, "periods_column": SUTUN_ADI,
        "frequency": {"type": "integer", "enum": [1, 2, 4, 12]},
        "lower_rate": _ONDALIK, "upper_rate": _ONDALIK, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 1, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["coupon-bond", "negative-yield", "zero-coupon"]
SINIRLAR = ["coupon-rate-range", "decimal-digits", "decimals-range", "frequency-values", "lower-rate-bound",
            "no-rows", "periods-range", "positive-values", "rate-order", "root-range", "upper-rate-bound"]
UCLAR = ["equal-decimal-forms", "exact-names", "half-point-tie", "negative-zero", "other-columns", "par-bond"]
KAPSAM = {
    "coupon-bond": "Kuponlu tahvil, yıllık ve yarıyıllık: iskontolu ve primli fiyat (sözleşme Örnek 1).",
    "zero-coupon": "Sıfır kuponlu tahvil: P = F / (1 + y/f)^n; kapalı biçimli kökler (2/9, 0.08, 1).",
    "negative-yield": "Fiyatın nakit akışları toplamını aştığı satırlar: eksi getiri, eksi kol.",
    "periods-range": "Kalan dönem `1` ve `1200` geçerli; `0`, `1201` ve `6.0` INVALID_INPUT.",
    "coupon-rate-range": "Kupon `0`, `-0`, `1` geçerli; `1.00000001` ve `-0.00000001` INVALID_INPUT.",
    "frequency-values": "`frequency` 1, 2, 4 ve 12 geçerli; 3 INVALID_INPUT.",
    "lower-rate-bound": "`frequency` 2 iken `-1.99999999` geçerli, `-2` INVALID_INPUT; `frequency` 4 iken `-2` "
                        "geçerli; `frequency` 1 iken `-0.99999999` geçerli.",
    "upper-rate-bound": "`upper_rate` `100` geçerli (kök tam 100); `100.00000001` INVALID_INPUT.",
    "rate-order": "`lower_rate` `0`, `upper_rate` `0.00000001` geçerli; eşit oranlar (satırsız tabloda) "
                  "INVALID_INPUT.",
    "root-range": "Kök tam `lower_rate` ya da tam `upper_rate` üzerinde geçerli; 0.00000001 dışında, tek satırda "
                  "bile olsa, INVALID_INPUT.",
    "decimals-range": "`decimals` 1 ve 8 geçerli; 0 ve 9 INVALID_INPUT.",
    "positive-values": "Fiyat ve nominal `0.00000001` geçerli; fiyat `0` ve nominal `-0` INVALID_INPUT.",
    "decimal-digits": "32 tam basamaklı fiyat geçerli; 9 kesir basamaklı fiyat INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` adı eklenir; eşit oranlar satırsız tabloda da "
               "INVALID_INPUT.",
    "half-point-tie": "Kök tam yarım noktada: artıda ve eksikte sıfırdan uzağa (`0.125` → `0.13`, "
                      "`-0.12345675` → `-0.1234568`).",
    "negative-zero": "−½·s ile 0 arasındaki kök `0.000` yazılır; tam −½·s `-0.001`, tam 0 `0.000`.",
    "par-bond": "Fiyat = nominal ise getiri = kupon oranı (her sıklıkta ve n'de, n = 1200 dahil).",
    "exact-names": "Yalnız boşluktan oluşan sütun adı ve kimlikler (`\" \"` ≠ `\"  \"`), harf duyarlı kimlikler "
                   "(`a` ≠ `A`) geçerli; `Fiyat` ≠ `fiyat`.",
    "other-columns": "Adı geçmeyen sütunlardaki boş ya da sayı olmayan metin denetlenmez, aynen kopyalanır.",
    "equal-decimal-forms": "`0100.0`, `100.00`, `0.060`, `-0`, `01.0` sayısal değeriyle okunur; hücreler aynen "
                           "kalır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "root-above-upper-second-row"
OGRETI = ("Getiri, fiyat denkleminin köküdür: kalan kuponların ve anaparanın dönemlik getiriyle iskonto edilmiş "
          "toplamı fiyata eşittir. P azalan olduğundan kökün yuvarlanmış değeri, ızgaranın yarım noktalarında "
          "kesin işaret testiyle bulunur; kök tam yarım noktadaysa sıfırdan uzağa yuvarlanır. Kök verilen arama "
          "aralığında değilse bütün girdi geçersizdir.")
KAYNAK = ("Fiyat-getiri denklemi: genel tahvil matematiği; kamu malı tanım 31 CFR Part 356 Ek B (ABD Hazinesi ihale "
          "yönetmeliği), birikmiş faizsiz kupon tarihi hâli. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı: kapalı biçimli kökler (n = 1 doğrusal, n = 2 ikinci derece, sıfır kupon için kök alma, "
          "fiyat = nominal için y = c) ve kapalı biçimi olmayanlarda yarım noktalarda g(q) = P(q) − fiyat "
          "işaretiyle; ayrıca yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` betiğiyle yarım "
          "noktalardaki işaretler kesin olarak karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda g(q) = P(q) − fiyat; P(q) = C·Σ_{k=1..n} v^k + F·v^n, v = 1/(1 + q/f),
C = c·F/f. Yazılan m·s (s = 10^−decimals) şöyle gösterildi: g(0) ≥ 0 (artı kol) ise g((m − ½)s) ≥ 0 ve
g((m + ½)s) < 0; g(0) < 0 (eksi kol) ise g((m − ½)s) > 0 ve g((m + ½)s) ≤ 0. Aralık denetimi:
g(lower_rate) ≥ 0 ve g(upper_rate) ≤ 0. Sütunlar aksi yazılmadıkça kod, fiyat, nominal, kupon, donem;
yeni sütun `vkg`.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunları sınayan vektör yok):
- Hata öncelikleri (aynı girdide birden çok kural ihlali) sınanmadı; her geçersiz vektör tek kuralı bozar.
- `decimals` ve `frequency` için JSON `2.0`: sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından
  `2.0` → `2` olur ve girdi geçerli hâle gelir; bu yüzden vektör olarak yazılmadı, yalnız burada not edildi.
- Sözleşme 10 s süreyi bir tasarım gerekçesi olarak anar (n ≤ 1200, upper_rate ≤ 100); en kötü durum süresi
  (n = 1200, upper_rate 100, decimals 8) bir sözleşme sonucu olarak yazılmadığından sınanmadı.
- Fiyat ile nominalin farklı ölçekte verilmesi beceri için ayırt edilemez (ölçek dönüşümü yok); sınanmadı.
- Satır sayısı ve girdi boyutu için sözleşmede ayrı sınır yok (yalnız sarmalayıcının 65536 bayt sınırı).

## contract-example-1
f = 2, decimals 6, aralık [0, 1]. Sözleşme Örnek 1; değerler yeniden hesaplandı.
T1: C = 0.06·100/2 = 3; q = 0.06'da dönemlik 0.03 = C/F → P = 100 = fiyat → y* = 0.06 → 0.060000.
T2: C = 40, n = 6. P(0) = 1240 ≥ 950 → artı kol. g(0.0996915) = +0.001344, g(0.0996925) = −0.001116 →
m = 99692 → 0.099692 (y* ≈ 0.0996920464).
T3: C = 40, n = 6. g(0.0724625) = +0.001018, g(0.0724635) = −0.001668 → 0.072463 (y* ≈ 0.0724628791).
T4: 100/(1 + y/2)² = 81 → 1 + y/2 = 10/9 → y* = 2/9 = 0.2222… → 0.222222.
Aralık: her satırda P(1) < fiyat ≤ P(0). `not` sütunu ("par", "", "x", "sifir kupon") aynen.

## annual-coupon
f = 1, decimals 4, aralık [0, 1].
A: fiyat 98, nominal 100, c 0.05, n 2 → x = 1/(1+y): 5x + 105x² = 98 → x = (−5 + √41185)/210 = 0.94257561…
→ y* = 0.06092285 → g(0.06085) = +0.01314, g(0.06095) = −0.00490 → 0.0609.
B: fiyat 105, nominal 100, c 0.1, n 1 → 110/(1+y) = 105 → y* = 1/21 = 0.047619… → 0.0476.
C: fiyat 1043.5, nominal 1000, c 0.04, n 5 (C = 40): g(0.03045) = +0.1801, g(0.03055) = −0.2896 →
0.0305 (y* ≈ 0.0304883).

## quarterly-zero-coupon
f = 4, decimals 4, aralık [0, 1], kupon 0.
Q1: 104.04/(1 + y/4)² = 100 → 1 + y/4 = 1.02 → y* = 0.08 → 0.0800.
Q2: 156.25/(1 + y/4)² = 100 → 1 + y/4 = 1.25 → y* = 1 (tam upper_rate) → 1.0000.
Q3: 100/(1 + y/4)^20 = 50 → y* = 4·(2^(1/20) − 1) = 0.14105970 → g(0.14105) = +0.00234, g(0.14115) = −0.02180 →
0.1411.

## negative-yield
f = 1, decimals 6, aralık [−0.5, 0.5].
N1: fiyat 104, nominal 100, c 0.01, n 2: P(0) = 102 < 104 → eksi kol. x = 1/(1+y): x + 101x² = 104 →
x = (−1 + √42017)/202 = 1.00980439… → y* = −0.00970920 → g(−0.0097095) = +0.0000632 > 0,
g(−0.0097085) = −0.000146 ≤ 0 → −0.009709.
N2: sıfır kupon, fiyat 103, nominal 100, n 3: (1+y)³ = 100/103 → y* = −0.00980455 → g(−0.0098055) = +0.000296,
g(−0.0098045) = −0.0000165 → −0.009805.

## periods-min-max
f = 12, decimals 6, aralık [0, 1].
P1: fiyat 1000 = nominal 1000, c 0.05, n 1200: q = 0.05'te dönemlik 0.05/12 = C/F → P = F → y* = 0.05 →
0.050000 (g(0.0499995) = +0.00993, g(0.0500005) = −0.00993).
P2: fiyat 100.25, nominal 100, c 0.06, n 1 (C = 0.5): 100.5/(1 + y/12) = 100.25 → y/12 = 0.25/100.25 = 1/401 →
y* = 12/401 = 0.02992518… → 0.029925.
Geçersiz: dönem `0`, `1201`, `6.0`.

## coupon-rate-range
f = 1, decimals 3, aralık [0, 1].
Z1: kupon `0`, n 1: 110/(1+y) = 100 → y* = 0.1 → 0.100.
Z2: kupon `-0` (= 0), n 2: 121/(1+y)² = 100 → 1 + y = 1.1 → 0.100.
K1: kupon `1`, fiyat = nominal = 100, n 3 → y* = c = 1 (tam upper_rate) → 1.000.
Geçersiz: kupon `1.00000001`, `-0.00000001`.

## lower-near-minus-f
f = 2, decimals 8, lower `-1.99999999` (−f'nin hemen üstü), upper `0`.
Sıfır kupon, nominal 1, fiyat 200000000, n 1: 1/(1 + y/2) = 200000000 → 1 + y/2 = 0.000000005 →
y* = −1.99999999 tam lower_rate → g(lower) = 0 ≥ 0 geçerli → −1.99999999.
Yarım noktalar: g(−1.999999995) = +200000000 > 0, g(−1.999999985) = −66666666.67 ≤ 0.
Geçersiz: f = 2 iken lower `-2`.

## lower-minus-two-quarterly
f = 4, decimals 1, lower `-2` (−4 < −2 geçerli), upper `1`. Sıfır kupon, nominal 50, fiyat 100, n 1:
50/(1 + y/4) = 100 → 1 + y/4 = 0.5 → y* = −2 tam lower_rate → −2.0 (g(−2.05) = +2.56, g(−1.95) = −2.44).

## upper-max
f = 1, decimals 2, aralık [0, 100]. Sıfır kupon, nominal 101, fiyat 1, n 1: 101/(1+y) = 1 → y* = 100 tam
upper_rate → g(100) = 0 ≤ 0 geçerli → 100.00.
Geçersiz: upper `100.00000001`.

## rates-adjacent
f = 1, decimals 8, lower `0`, upper `0.00000001`. Sıfır kupon, fiyat 100, n 1.
R1: nominal 100 → y* = 0 tam lower_rate → 0.00000000.
R2: nominal 100.000001 → 1 + y = 1.00000001 → y* = 0.00000001 tam upper_rate → 0.00000001.
Geçersiz: satırsız tabloda lower = upper = `0.05`.

## root-at-bounds
f = 2, decimals 4, lower `0.05`, upper `0.07`, fiyat = nominal = 100, n 10 → y* = c.
B1: c 0.05 → tam lower_rate → 0.0500. B2: c 0.07 → tam upper_rate → 0.0700.
Geçersiz: c 0.04999999 (kök lower'ın 0.00000001 altında: g(0.05) < 0); ikinci satırda c 0.07000001 (kök
upper'ın üstünde: g(0.07) > 0; ilk satır geçerli olsa da bütün girdi geçersiz).

## positive-minimum
f = 1, decimals 2, aralık [−0.5, 1]. Sıfır kupon, n 1.
M1: fiyat 0.00000001, nominal 0.00000001 → y* = 0 → 0.00.
M2: fiyat 0.00000001, nominal 0.00000002 → 1 + y = 2 → y* = 1 → 1.00.
Geçersiz: fiyat `0`, nominal `-0`.

## price-integer-digits-max
f = 1, decimals 8, lower `-0.99999999`, upper `0`. Sıfır kupon, nominal 1, n 4, fiyat 10^31 (32 basamak):
(1 + y)^4 = 10^−31 → 1 + y = 10^−7.75 = 0.0000000177828 → y* = −0.9999999822… → eksi kol;
g(−0.999999985) = +9.75·10^30 > 0, g(−0.999999975) = −7.44·10^30 ≤ 0 → −0.99999998.
Aralık: P(−0.99999999) = 10^32 ≥ fiyat, P(0) = 1 ≤ fiyat.
Geçersiz: fiyat `98.123456789` (9 kesir basamağı).

## no-rows
columns [kod, fiyat, nominal, kupon, donem], rows [] → yalnız `vkg` eklenir, rows [].

## contract-example-2
f = 1, decimals 2, aralık [−0.9, 0.9]. Sözleşme Örnek 2.
Y1: 112.5/(1+y) = 100 → y* = 0.125 tam yarım nokta → g(0.125) = 0 ≥ 0, g(0.135) < 0 → 0.13.
Y2: 87.5/(1+y) = 100 → y* = −0.125 → eksi kol: g(−0.135) > 0, g(−0.125) = 0 ≤ 0 → −0.13.

## tie-eight-decimals
f = 4, decimals 7, aralık [−0.5, 0.5].
H1: fiyat = nominal = 100, c 0.12345675, n 8 → y* = 0.12345675 = (1234567.5)·10^−7 tam yarım nokta →
g(0.12345675) = 0 ≥ 0, g(0.12345685) < 0 → 0.1234568.
H2: sıfır kupon, nominal 96.91358125, fiyat 100, n 1: 1 + y/4 = 0.9691358125 → y/4 = −0.0308641875 →
y* = −0.12345675 tam yarım nokta → g(−0.12345685) = +0.0000026 > 0, g(−0.12345675) = 0 ≤ 0 → −0.1234568.

## negative-zero
f = 1, decimals 3, aralık [−0.5, 0.5]. Sıfır kupon, fiyat 100, n 1, 1 + y = nominal/100.
S1: nominal 99.96 → y* = −0.0004 ∈ (−0.0005, 0) → m = 0 → 0.000 (−0.000 yazılmaz).
S2: nominal 99.95 → y* = −0.0005 tam −½s → eksi kol: g(−0.0015) > 0, g(−0.0005) = 0 ≤ 0 → m = −1 → −0.001.
S3: nominal 100.05 → y* = 0.0005 tam ½s → g(0.0005) = 0 ≥ 0 → m = 1 → 0.001.
S4: nominal 100 → y* = 0 → 0.000.

## exact-names
Sütunlar [" ", "fiyat", "Nominal", "kupon orani", "donem", "aciklama"]; id_column " ", output_column "  " (iki
boşluk, tabloda yok). Kimlikler " ", "  ", "a", "A" birbirinden farklı (birebir). f = 2, decimals 5, aralık
[0, 1], n 4. aciklama ("", "abc", "-", "1e5") denetlenmez.
E1: fiyat = nominal 100, c 0.04 → 0.04000. E2: fiyat = nominal 100, c 0.05 → 0.05000.
E3: fiyat 99, nominal 100, c 0.04 (C = 2): g(0.045285) = +0.000227, g(0.045295) = −0.001653 → 0.04529.
E4: fiyat 101, nominal 100, c 0.05 (C = 2.5): g(0.044715) = +0.000462, g(0.044725) = −0.001443 → 0.04472.
Geçersiz: price_column `Fiyat` (tabloda `fiyat`).

## equal-decimal-forms
f = 2, decimals 2, lower `-0`, upper `01.0`. Fiyat `0100.0` = 100, nominal `100.00` = 100, kupon `0.060` = 0.06,
n 4 → fiyat = nominal → y* = 0.06 → 0.06. Hücreler yazıldığı gibi kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S5 = ["kod", "fiyat", "nominal", "kupon", "donem"]
S5O = S5 + ["vkg"]
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def Y(satirlar, frekans, alt, ust, ondalik, sutunlar=S5, kimlik="kod", fiyat="fiyat", nominal="nominal",
      kupon="kupon", donem="donem", cikti="vkg"):
    return {"table": T(sutunlar, satirlar), "id_column": kimlik, "price_column": fiyat, "face_column": nominal,
            "coupon_rate_column": kupon, "periods_column": donem, "frequency": frekans, "lower_rate": alt,
            "upper_rate": ust, "output_column": cikti, "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


ORNEK1 = [["T1", "100", "100", "0.06", "10", "par"], ["T2", "950", "1000", "0.08", "6", ""],
          ["T3", "1020", "1000", "0.08", "6", "x"], ["T4", "81", "100", "0", "2", "sifir kupon"]]
ORNEK2 = [["Y1", "100", "112.5", "0", "1"], ["Y2", "100", "87.5", "0", "1"]]
YILLIK = [["A", "98", "100", "0.05", "2"], ["B", "105", "100", "0.1", "1"], ["C", "1043.5", "1000", "0.04", "5"]]
CEYREK = [["Q1", "100", "104.04", "0", "2"], ["Q2", "100", "156.25", "0", "2"], ["Q3", "50", "100", "0", "20"]]
EKSI = [["N1", "104", "100", "0.01", "2"], ["N2", "103", "100", "0", "3"]]
DONEM = [["P1", "1000", "1000", "0.05", "1200"], ["P2", "100.25", "100", "0.06", "1"]]
KUPON = [["Z1", "100", "110", "0", "1"], ["Z2", "100", "121", "-0", "2"], ["K1", "100", "100", "1", "3"]]
ALT = [["L1", "200000000", "1", "0", "1"]]
CEYREK_ALT = [["L2", "100", "50", "0", "1"]]
UST = [["U1", "1", "101", "0", "1"]]
BITISIK = [["R1", "100", "100", "0", "1"], ["R2", "100", "100.000001", "0", "1"]]
UCLAR_SATIR = [["B1", "100", "100", "0.05", "10"], ["B2", "100", "100", "0.07", "10"]]
ENKUCUK = [["M1", "0.00000001", "0.00000001", "0", "1"], ["M2", "0.00000001", "0.00000002", "0", "1"]]
BUYUK = [["G1", "1" + "0" * 31, "1", "0", "4"]]
YARI = [["H1", "100", "100", "0.12345675", "8"], ["H2", "100", "96.91358125", "0", "1"]]
EKSI_SIFIR = [["S1", "100", "99.96", "0", "1"], ["S2", "100", "99.95", "0", "1"], ["S3", "100", "100.05", "0", "1"],
              ["S4", "100", "100", "0", "1"]]
ADLAR_S = [" ", "fiyat", "Nominal", "kupon orani", "donem", "aciklama"]
ADLAR = [[" ", "100", "100", "0.04", "4", ""], ["  ", "100", "100", "0.05", "4", "abc"],
         ["a", "99", "100", "0.04", "4", "-"], ["A", "101", "100", "0.05", "4", "1e5"]]
ADLAR_Y = lambda satirlar, fiyat="fiyat": Y(satirlar, 2, "0", "1", 5, sutunlar=ADLAR_S, kimlik=" ",  # noqa: E731
                                           fiyat=fiyat, nominal="Nominal", kupon="kupon orani", cikti="  ")
BICIM = [["F1", "0100.0", "100.00", "0.060", "4"]]
TEK = lambda **d: [["X1", d.get("p", "100"), d.get("f", "100"), d.get("c", "0.05"), d.get("n", "4")]]  # noqa: E731

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["coupon-bond", "other-columns", "zero-coupon"],
     "oracle": "contract-example-1",
     "input": Y(ORNEK1, 2, "0", "1", 6, sutunlar=S5 + ["not"]),
     "expected": SONUC(S5 + ["not", "vkg"], EK(ORNEK1, ["0.060000", "0.099692", "0.072463", "0.222222"]))},
    {"id": "annual-coupon", "case": "typical", "covers": ["coupon-bond", "frequency-values"],
     "oracle": "annual-coupon", "input": Y(YILLIK, 1, "0", "1", 4),
     "expected": SONUC(S5O, EK(YILLIK, ["0.0609", "0.0476", "0.0305"]))},
    {"id": "quarterly-zero-coupon", "case": "typical", "covers": ["frequency-values", "root-range", "zero-coupon"],
     "oracle": "quarterly-zero-coupon", "input": Y(CEYREK, 4, "0", "1", 4),
     "expected": SONUC(S5O, EK(CEYREK, ["0.0800", "1.0000", "0.1411"]))},
    {"id": "negative-yield", "case": "typical", "covers": ["negative-yield"], "oracle": "negative-yield",
     "input": Y(EKSI, 1, "-0.5", "0.5", 6), "expected": SONUC(S5O, EK(EKSI, ["-0.009709", "-0.009805"]))},
    # sınırlar
    {"id": "periods-min-max", "case": "boundary", "covers": ["frequency-values", "par-bond", "periods-range"],
     "oracle": "periods-min-max", "input": Y(DONEM, 12, "0", "1", 6),
     "expected": SONUC(S5O, EK(DONEM, ["0.050000", "0.029925"]))},
    {"id": "periods-zero", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": Y(TEK(n="0"), 2, "0", "1", 4)},
    {"id": "periods-over", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": Y(TEK(n="1201"), 2, "0", "1", 4)},
    {"id": "periods-decimal-form", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": Y(TEK(n="6.0"), 2, "0", "1", 4)},
    {"id": "coupon-rate-range", "case": "boundary", "covers": ["coupon-rate-range", "par-bond", "root-range"],
     "oracle": "coupon-rate-range", "input": Y(KUPON, 1, "0", "1", 3),
     "expected": SONUC(S5O, EK(KUPON, ["0.100", "0.100", "1.000"]))},
    {"id": "coupon-rate-over", "case": "invalid", "covers": ["coupon-rate-range"], "oracle": "sozlesme",
     "input": Y(TEK(c="1.00000001"), 2, "0", "1", 4)},
    {"id": "coupon-rate-negative", "case": "invalid", "covers": ["coupon-rate-range"], "oracle": "sozlesme",
     "input": Y(TEK(c="-0.00000001"), 2, "-0.5", "1", 4)},
    {"id": "frequency-three", "case": "invalid", "covers": ["frequency-values"], "oracle": "sozlesme",
     "input": Y(TEK(), 3, "0", "1", 4)},
    {"id": "lower-near-minus-f", "case": "boundary", "covers": ["decimals-range", "lower-rate-bound", "root-range"],
     "oracle": "lower-near-minus-f", "input": Y(ALT, 2, "-1.99999999", "0", 8),
     "expected": SONUC(S5O, EK(ALT, ["-1.99999999"]))},
    {"id": "lower-equals-minus-f", "case": "invalid", "covers": ["lower-rate-bound"], "oracle": "sozlesme",
     "input": Y(TEK(), 2, "-2", "1", 4)},
    {"id": "lower-minus-two-quarterly", "case": "boundary",
     "covers": ["decimals-range", "frequency-values", "lower-rate-bound", "root-range"],
     "oracle": "lower-minus-two-quarterly", "input": Y(CEYREK_ALT, 4, "-2", "1", 1),
     "expected": SONUC(S5O, EK(CEYREK_ALT, ["-2.0"]))},
    {"id": "upper-max", "case": "boundary", "covers": ["root-range", "upper-rate-bound"], "oracle": "upper-max",
     "input": Y(UST, 1, "0", "100", 2), "expected": SONUC(S5O, EK(UST, ["100.00"]))},
    {"id": "upper-over", "case": "invalid", "covers": ["upper-rate-bound"], "oracle": "sozlesme",
     "input": Y(TEK(), 2, "0", "100.00000001", 4)},
    {"id": "rates-adjacent", "case": "boundary", "covers": ["decimals-range", "rate-order", "root-range"],
     "oracle": "rates-adjacent", "input": Y(BITISIK, 1, "0", "0.00000001", 8),
     "expected": SONUC(S5O, EK(BITISIK, ["0.00000000", "0.00000001"]))},
    {"id": "root-at-bounds", "case": "boundary", "covers": ["par-bond", "root-range"], "oracle": "root-at-bounds",
     "input": Y(UCLAR_SATIR, 2, "0.05", "0.07", 4), "expected": SONUC(S5O, EK(UCLAR_SATIR, ["0.0500", "0.0700"]))},
    {"id": "root-below-lower", "case": "invalid", "covers": ["root-range"], "oracle": "sozlesme",
     "input": Y([["B0", "100", "100", "0.04999999", "10"]], 2, "0.05", "0.07", 4)},
    {"id": "root-above-upper-second-row", "case": "invalid", "covers": ["root-range"], "oracle": "sozlesme",
     "input": Y([["B1", "100", "100", "0.05", "10"], ["B3", "100", "100", "0.07000001", "10"]], 2, "0.05", "0.07",
                4)},
    {"id": "decimals-zero", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": Y(TEK(), 2, "0", "1", 0)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": Y(TEK(), 2, "0", "1", 9)},
    {"id": "positive-minimum", "case": "boundary", "covers": ["positive-values"], "oracle": "positive-minimum",
     "input": Y(ENKUCUK, 1, "-0.5", "1", 2), "expected": SONUC(S5O, EK(ENKUCUK, ["0.00", "1.00"]))},
    {"id": "price-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": Y(TEK(p="0"), 2, "0", "1", 4)},
    {"id": "face-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": Y(TEK(f="-0"), 2, "0", "1", 4)},
    {"id": "price-integer-digits-max", "case": "boundary", "covers": ["decimal-digits", "lower-rate-bound"],
     "oracle": "price-integer-digits-max", "input": Y(BUYUK, 1, "-0.99999999", "0", 8),
     "expected": SONUC(S5O, EK(BUYUK, ["-0.99999998"]))},
    {"id": "price-fraction-digits-over", "case": "invalid", "covers": ["decimal-digits"], "oracle": "sozlesme",
     "input": Y(TEK(p="98.123456789"), 2, "0", "1", 4)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": Y([], 2, "0", "1", 6), "expected": SONUC(S5O, [])},
    {"id": "no-rows-rates-equal", "case": "invalid", "covers": ["no-rows", "rate-order"], "oracle": "sozlesme",
     "input": Y([], 2, "0.05", "0.05", 6)},
    # uçlar
    {"id": "contract-example-2", "case": "edge", "covers": ["half-point-tie", "negative-yield"],
     "oracle": "contract-example-2", "input": Y(ORNEK2, 1, "-0.9", "0.9", 2, cikti="y"),
     "expected": SONUC(S5 + ["y"], EK(ORNEK2, ["0.13", "-0.13"]))},
    {"id": "tie-eight-decimals", "case": "edge", "covers": ["half-point-tie", "par-bond"],
     "oracle": "tie-eight-decimals", "input": Y(YARI, 4, "-0.5", "0.5", 7),
     "expected": SONUC(S5O, EK(YARI, ["0.1234568", "-0.1234568"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["half-point-tie", "negative-zero"], "oracle": "negative-zero",
     "input": Y(EKSI_SIFIR, 1, "-0.5", "0.5", 3),
     "expected": SONUC(S5O, EK(EKSI_SIFIR, ["0.000", "-0.001", "0.001", "0.000"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "other-columns"], "oracle": "exact-names",
     "input": ADLAR_Y(ADLAR),
     "expected": SONUC(ADLAR_S + ["  "], EK(ADLAR, ["0.04000", "0.05000", "0.04529", "0.04472"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": Y(BICIM, 2, "-0", "01.0", 2),
     "expected": SONUC(S5O, EK(BICIM, ["0.06"]))},
    # önkoşullar
    {"id": "price-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": ADLAR_Y(ADLAR, fiyat="Fiyat")},
    {"id": "id-empty", "case": "invalid", "oracle": "sozlesme",
     "input": Y([["A1", "100", "100", "0.05", "4"], ["", "100", "100", "0.05", "4"]], 2, "0", "1", 4)},
    {"id": "id-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": Y([["A1", "100", "100", "0.05", "4"], ["A1", "99", "100", "0.05", "4"]], 2, "0", "1", 4)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": Y(TEK(), 2, "0", "1", 4, cikti="donem")},
    {"id": "same-input-column", "case": "invalid", "oracle": "sozlesme",
     "input": Y([["A1", "100", "100", "0.05", "4"]], 2, "0", "1", 4, nominal="fiyat")},
]
