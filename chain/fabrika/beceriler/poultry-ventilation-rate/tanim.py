from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "poultry-ventilation-rate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the minimum poultry house ventilation rate per row from bird count, live weight and house "
            "temperature as Q = N*W^0.75*(k_min + k_temp*max(0, T - T_base)) on a fixed 50-digit decimal path.")
GOVDE = (
    "Her satırda hayvan sayısı N, ortalama canlı ağırlık W ve kümes içi sıcaklık T'den, istekte verilen "
    "katsayılarla metabolik ağırlığa dayalı minimum havalandırma debisini hesaplar: Q = N × W^0.75 × (k_min + "
    "k_temp × max(0, T − T_base)), ve sabit adlı `ventilation_m3h` sütunu olarak tablonun sonuna ekler. Girdi "
    "sütunları, hücreleri ve satır sırası değişmez; satırlar bağımsızdır. Hiçbir katsayı değeri gömülü değildir.\n\n"
    "Girdi: `table`, `count_column`, `weight_column`, `temperature_column` (üç ad birbirinden farklı), `k_min`, "
    "`k_temp`, `t_base` (JSON metni olarak ondalık metin), `decimals` (JSON tam sayısı 0–8); sekizi de zorunludur, "
    "başka alan yoktur.\n\n"
    "- Birimler: N adet; W kg/hayvan; T ve T_base °C; `k_min` m³/saat per kg^0.75; `k_temp` m³/saat per kg^0.75 "
    "per °C; Q m³/saat. Birim dönüşümü ve denetimi yoktur.\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). N tam sayı "
    "değerli ve ≥ 0; W > 0; −60 ≤ T ≤ 60; `k_min` ≥ 0; `k_temp` ≥ 0; −60 ≤ `t_base` ≤ 60. Katsayılar ve "
    "`decimals` satır olmasa da denetlenir.\n"
    "- Bağlayıcı yol: K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, "
    "traps=[InvalidOperation, DivisionByZero, Overflow])`; L = K.ln(W); x = K.multiply(0.75, L); M = K.exp(x); "
    "d = K.subtract(T, t_base); d+ = 0 (d ≤ 0) ya da d; c1 = K.multiply(k_temp, d+); c = K.add(k_min, c1); "
    "q1 = K.multiply(N, M); Q50 = K.multiply(q1, c). Kayan nokta, `math`, `power` ve `**` ile kesirli üs yasaktır.\n"
    "- Q50 bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yok; sıfır ya da sıfıra yuvarlanan sonuç `0.00` gibi "
    "geçerli). Yuvarlanmış Q ≥ 10^32 ise girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır; `ventilation_m3h` tabloda "
    "yoktur. Ad eşleşmesi birebir dizgi eşitliğidir. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar; adı geçmeyen sütunlar denetlenmez. Satırsız tablo: yalnız `ventilation_m3h` "
    "eklenir.")
KATSAYI = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "count_column", "weight_column", "temperature_column", "k_min", "k_temp", "t_base",
                 "decimals"],
    "description": "Kümes tablosu, hayvan sayısı, canlı ağırlık ve sıcaklık sütunlarının adları, üç katsayı (taban "
                   "debi, sıcaklık ek debisi, taban sıcaklık) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "count_column": SUTUN_ADI, "weight_column": SUTUN_ADI, "temperature_column": SUTUN_ADI,
        "k_min": KATSAYI, "k_temp": KATSAYI, "t_base": KATSAYI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["above-base", "at-or-below-base"]
SINIRLAR = ["coefficient-nonnegative", "count-range", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "no-rows", "t-base-range", "temperature-range", "weight-positive"]
UCLAR = ["decimal-forms", "exact-names", "half-up-tie", "independent-rows", "negative-zero", "power-via-ln-exp",
         "temperature-at-base", "unnamed-columns", "weight-one", "zero-after-rounding", "zero-flow"]
KAPSAM = {
    "above-base": "T > T_base: taban debiye sıcaklık farkıyla doğrusal artan ek debi eklenir (sözleşme Örnek 1 B1, "
                  "B4; Örnek 2 K2; etlik piliç kümesi).",
    "at-or-below-base": "T ≤ T_base: ek debi sıfır, Q = N × W^0.75 × k_min (Örnek 1 B2, Örnek 2 K3).",
    "count-range": "N `0`, `-0.0` ve `12000.00000000` geçerli; `-1` ve `12000.00000001` (tam sayı değil) "
                   "INVALID_INPUT.",
    "weight-positive": "W en küçük pozitif `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "temperature-range": "T `60` ve `-60` geçerli; `60.00000001` ve `-60.00000001` INVALID_INPUT.",
    "t-base-range": "`t_base` `60` ve `-60` geçerli; `60.00000001` ve satırsız tabloda `-60.00000001` "
                    "INVALID_INPUT.",
    "coefficient-nonnegative": "`k_min` `-0`, `k_temp` `0` ve `-0` geçerli; `k_min` `-0.00000001` ve satırsız "
                               "tabloda `k_temp` `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 (satırsız) ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı Q geçerli (yuvarlamayla da); Q = 10^32 ve yuvarlamayla 10^32 "
                          "INVALID_INPUT; W'nin üst sınırı yok (32 basamaklı W geçerli).",
    "fraction-digits-max": "W, T ve `t_base` farkında 8 kesir basamağı geçerli; 9 kesir basamaklı W INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `ventilation_m3h` eklenir; katsayı, `decimals` ve ad kuralları yine "
               "denetlenir.",
    "weight-one": "W = 1 → M = 1 kesin; Q50 = N × c kesin değerdir.",
    "temperature-at-base": "T = T_base (`25.5` ile `25.5`, `-60` ile `-60`) → d = 0, ek debi yok.",
    "zero-flow": "N = 0 ya da c = 0 → `0.00` / `0`.",
    "zero-after-rounding": "Q50 > 0 ama yuvarlanınca sıfır: `0.00` yazılır; kesin değeri tam 0.005 olan, Q50'si "
                           "0.005'in az üstünde kalan satır → `0.01`.",
    "half-up-tie": "Q50 tam yarıda sıfırdan uzağa: 0.125 → 0.13, 0.625 → 0.63, 2.625 → 2.63, 2.5 → 3, 0.5 → 1.",
    "power-via-ln-exp": "W^0.75 ln/exp yoluyla: 16, 81, 10000, 10^16 için Q50 kesin değerden son basamakta "
                        "ayrılır (0.0625 için kesin 0.125 çıkar); `decimals` 8'de yine 8, 27, 0.125, 1000, 10^12 "
                        "yazılır.",
    "negative-zero": "N `-0`/`-0.0`, `k_min` `-0`, `k_temp` `-0`: Q50 −0 ya da sıfır olsa da `0.00` yazılır.",
    "decimal-forms": "`012000.0`, `002.50`, `028.000`, `0.60`, `0.050`, `020.0`, `0500`: değerleriyle hesaplanır, "
                     "hücreler aynen kalır.",
    "exact-names": "Yalnız boşluk ad `\" \"` geçerli sütun; `W` ile `w` farklı (yalnız `W` olan tabloda `w` adı "
                   "INVALID_INPUT); `Ventilation_m3h` adlı sütun çakışma sayılmaz.",
    "unnamed-columns": "Adı geçmeyen sütunlarda boş, `abc`, `1e3`, ` 2` hücreleri denetlenmez, aynen taşınır.",
    "independent-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; anahtar ya da teklik denetimi yok.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "weight-zero"
OGRETI = ("Isı üretimi metabolik ağırlık W^0.75 ile orantılıdır (Kleiber). Minimum debi metabolik kg başına bir taban "
          "debi ile sıcaklık taban değeri aştıkça doğrusal artan bir ek debinin toplamıdır; taban değerde ve altında "
          "ek debi sıfırdır. W^0.75 sabit 50 basamaklı bağlamda ln ve exp ile, sözleşmedeki işlem sırasıyla bulunur; "
          "sonuç yalnız sonda bir kez yarımda yukarı yuvarlanır.")
KAYNAK = ("Yöntem: metabolik vücut ağırlığı W^0.75 (M. Kleiber, \"Body size and metabolism\", Hilgardia 6(11), "
          "1932) ve taban debi + sıcaklıkla doğrusal ek debi biçimindeki minimum havalandırma yöntemi; katsayılar "
          "istekte verilir, hiçbir ırk kataloğundan değer alınmadı. Beklenen sonuçlar beceri koşusundan önce "
          "sözleşmedeki on adımın elle izlenmesiyle bulundu; ara değerler yalnız aritmetik denetimi için ayrı küçük "
          "bir `decimal` hesabıyla (sözleşmedeki bağlam, beceri kodu değil) doğrulandı ve sözleşmenin Örnek 1–2 ara "
          "değerleriyle karşılaştırıldı; kaba denetim yüksek duyarlıklı bağımsız W^0.75 ile yapıldı. Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda sözleşmedeki on adım (L = ln W, x = 0.75·L, M = exp x, d = T − T_base, d+ = max(0, d),
c1 = k_temp·d+, c = k_min + c1, q1 = N·M, Q50 = q1·c) 50 basamaklı bağlamda izlendi; Q50 `decimals` basamağına
`half_up` ile yuvarlandı. Aşağıdaki M ve Q50 değerleri adımların 50 basamaklı sonuçlarıdır; her satırda ayrıca kaba
denetim (W^0.75 yaklaşık değeri × N × c) yapıldı. Sözleşmenin Örnek 1 ve 2 ara değerleri aynı yöntemle birebir
yeniden bulundu.

Varsayımlar ve notlar (sözleşmenin açık söylemediği ya da vektörle sınanamayan noktalar):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; `ventilation_m3h` en sona eklenir.
- `decimals` için JSON `2.0` geçersiz sayılır (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı. Metin `"2"` girdi şemasındaki tam sayı
  tipiyle elenir; vektör sınırı (40) içinde yerini adı geçen sütunun tabloda olmaması kuralına bıraktı.
- Sözleşme alt taşmanın tuzak olmadığını söyler; izin verilen aralıklarda en küçük M ≈ 10^-6 olduğundan alt taşma
  doğmaz, vektör yazılmadı.
- K içinde Overflow/InvalidOperation: 32 tam basamaklı girdilerle ln W ≤ ~74 ve exp argümanı ≤ ~56 olduğundan K'de
  taşma doğmaz. `quantize` (prec=100) için de en büyük Q50 (~1.21·10^90) 8 kesirle 99 basamak ister; izin verilen
  girdilerle `quantize` InvalidOperation'ı da doğmaz. Yalnız yuvarlanmış Q ≥ 10^32 kuralı sınandı.
- `half_up` Q50'ye uygulanır, kesin değere değil: kesin değerle Q50'nin bir yarı noktasının iki yanına düştüğü
  girdi kurulamadı; power-via-ln-exp vektörü Q50'nin kesin değerden ayrıldığını ama yuvarlanmış sonucun
  değişmediğini gösterir.
- `d = -0` (ör. T `-0`, t_base `0`): 5. adımın harfi (`d < 0` yanlış) d+ = −0, parantezi d+ = 0 der; c1 = ±0 ve
  c = k_min olduğundan çıkışa etkisi yoktur, vektör yazılmadı.

## contract-example-1
Sözleşme Örnek 1 (k_min 0.6, k_temp 0.05, t_base 20, decimals 2), değerler sözleşmeden ve yeniden hesaptan:
B1 M = 1.6817928305074290860622509524664297900800685247136, d 8, c 1.00, Q50 = 16817.928305… → 16817.93.
B2 W 1 → M 1; d −2 → d+ 0; c 0.60; Q50 12000 → 12000.00. B3 N 0 → 0.00. B4 M = 0.0977033343648945871502…,
c 1.20, Q50 = 1758.6600185681… → 1758.66.

## contract-example-2
Sözleşme Örnek 2 (k_min 0, k_temp 0.1, t_base 25.5, decimals 0): K1 d 0 → c 0 → `0`; K2 M = 2.27950705695477…,
d 9.5, c 0.95, Q50 = 1082.7658520535… → 1083; K3 N `12000.0` = 12000, d −30.5 → c 0 → `0`.

## broiler-house
k_min 0.7, k_temp 0.04, t_base 21, decimals 1.
- 25000, 2.8, 26: M = 2.1645544919430471729317220903408840519136326913031 (2.8^0.75 ≈ 2.16455); d 5; c 0.90;
  Q50 = 48702.476068718561… → 48702.5.
- 8000, 1.75, 19: M = 1.5215230518074699109625602797799702367450165299049; d −2 → c 0.7;
  Q50 = 8520.5290901218315… → 8520.5.
- 18000, 0.62, 21: M = 0.69870486486694243083792454995645693390671418826898; d 0 → c 0.7;
  Q50 = 8803.6812973234746… → 8803.7.
- 12500, 3.4, 33.5: M = 2.5038550738729195407867678104449373927378303890322; d 12.5; c 0.7 + 0.5 = 1.2;
  Q50 = 37557.826108093793… → 37557.8.

## no-rows
Örnek 1 tablosu satırsız → columns + `ventilation_m3h`, rows []. Sözleşme Örnek 3.

## count-zero
k_min 0.6, k_temp 0.05, t_base 20, decimals 2; W 2 → M = 1.6817928305074290860622509524664297900800685247136.
N `0` → 0.00. N `-0.0` → q1 = −0, Q50 −0 → `0.00`. N `12000.00000000` (tam sayı değerli): T 30, d 10, c 1.10,
Q50 = 22199.665362698063936… → 22199.67 (12000 × 1.68179 × 1.1 ≈ 22199.7). N 1000: Q50 = 1849.9721135581719… →
1849.97.

## weight-min
k_min 1, k_temp 0.5, t_base 20, decimals 8; W 0.00000001 → M = 0.0000010000000000000000000000000000000000000000000000006
(kesin 10^-6; son basamak 50 basamaklı ln/exp yolundan).
- N 1, T 20: c 1 → Q50 0.0000010000…06 → 0.00000100.
- N 1000, T 30: d 10, c 6 → Q50 0.0060000…036 → 0.00600000.
- N 3, T 20.00000001: d 0.00000001, c1 0.000000005, c 1.000000005 → Q50 0.0000030000000150… → 0.00000300.

## t-base-min
k_min 0.5, k_temp 0.02, t_base -60, decimals 3; N 1000, W 2 (M = 1.68179283050742908606…).
- T 60: d 120, c 0.5 + 2.4 = 2.9 → Q50 4877.1992084715443… → 4877.199.
- T -60: d 0 → c 0.5 → Q50 840.89641525371454… → 840.896.
- T -59.99999999: d 0.00000001, c 0.5000000002 → Q50 840.89641559007310… → 840.896.

## t-base-max
Aynı katsayılar, t_base 60. T 60 (d 0), T 59.99999999 (d < 0), T -60 (d −120) → c 0.5 → Q50 840.89641525371454…
→ her biri 840.896.

## coefficients-zero
k_min `-0`, k_temp `0`, t_base 20, decimals 2. (1000, 2, 30): c1 0, c = −0 + 0 = 0 → 0.00. (5, 0.5, -10): c 0 →
0.00.

## integer-digits-max
N 8, W 1 (M 1), T 20, k_min 12499999999999999999999999999999.925, k_temp 0, t_base 20, decimals 0:
Q50 = 8 × 12499999999999999999999999999999.925 = 99999999999999999999999999999999.4 → 32 dokuz (0.4 < 0.5).
Geçersiz yanları: k_min …999.9375 → Q50 …999.5 → half_up 10^32 (33 basamak) → INVALID_INPUT; sözleşme Örnek 4
N 10000000000000000000000000000000 (10^31), W 1, k_min 10 → Q 10^32 → INVALID_INPUT.

## large-weight
k_min 1, k_temp 0, t_base 20, decimals 8, W'nin üst sınırı yok.
- W 99999999999999999999999999999999 (10^32 − 1): M = 999999999999999999999999.99999999250000000000000045
  (kaba: 10^24 × (1 − 0.75 × 10^-32) = 10^24 − 0.0000000075). N 100000000 (10^8): Q50 =
  99999999999999999999999999999999.250000000000000045 → 99999999999999999999999999999999.25000000 (32 tam basamak,
  geçerli). N 1: Q50 = M → 999999999999999999999999.99999999 (9. kesir basamağı 2).
- W 10000000000000000 (10^16): M = 999999999999.99999999999999999999999999999999999972 → 1000000000000.00000000.

## half-up-tie
k_min 0.125, k_temp 0.001, t_base 0, decimals 2, W 1 (M 1, Q50 kesin):
(1, T 0) c 0.125 → 0.125 → 0.13. (5, T -5) c 0.125 → 0.625 → 0.63. (21, T 0) → 2.625 → 2.63. (4, T 1) c 0.126 →
0.504 → 0.50 (yarı değil). (2, T 5) c 0.130 → 0.26. half_even olsaydı 0.12, 0.62, 2.62 çıkardı.

## half-up-tie-integer
k_min 0.5, k_temp 0, t_base 0, decimals 0, W 1, T 10: N 1 → 0.5 → 1; N 5 → 2.5 → 3; N 3 → 1.5 → 2; N 4 → 2.0 → 2.

## power-via-ln-exp
k_min 1, k_temp 0, t_base 20, decimals 8, N 1, T 20 → Q50 = M:
W 16 → 8.0000000000000000000000000000000000000000000000003 → 8.00000000.
W 81 → 26.999999999999999999999999999999999999999999999999 → 27.00000000.
W 0.0625 → 0.12500000000000000000000000000000000000000000000000 → 0.12500000.
W 10000 → 999.99999999999999999999999999999999999999999999998 → 1000.00000000.

## zero-after-rounding
k_min 1, k_temp 0, t_base 20, decimals 2, W 0.00000001 (M ≈ 10^-6), T 20:
N 1 → 0.000001… → 0.00; N 4000 → 0.0040000…024 → 0.00; N 5000 → 0.0050000…030 → 0.01 (kesin değer de tam yarı
0.005, half_up → 0.01).

## negative-zero
k_min 0.6, k_temp `-0`, t_base 20, decimals 2, W 2, T 30: c1 = −0 × 10 = −0, c = 0.6. N `-0` → Q50 −0 → `0.00`.
N 1000 → Q50 1009.0756983044574516… → 1009.08 (1000 × 1.68179 × 0.6 ≈ 1009.08).

## decimal-forms
k_min `0.60`, k_temp `0.050`, t_base `020.0`, decimals 2. N `012000.0` = 12000, W `002.50` = 2.5, T `028.000` = 28:
M = 1.9881768219176266629346691890671330752326472766212 (sözleşme Örnek 2 K1), d 8, c 1.0, Q50 =
23858.121863011519955… → 23858.12. Aynı değerlerin sade yazımı (12000, 2.5, 28) aynı sonucu verir. Hücreler aynen.

## exact-names
Sütunlar ` ` (N), `W`, `w`, `T`, `Ventilation_m3h`, `not`; count_column ` `, weight_column `W`; `w`,
`Ventilation_m3h` ve `not` denetlenmez. k_min 0.6, k_temp 0.05, t_base 20, decimals 2.
İlk iki satır birebir aynı (1000, 2, 30) → her biri 1849.97. Üçüncü satır N `0500`, W 1, T `-0`: d −20 → c 0.6,
Q50 300 → 300.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S4 = ["kumes", "N", "W", "T"]
CIKIS = "ventilation_m3h"


def PV(satirlar, k_min="0.6", k_temp="0.05", t_base="20", decimals=2, sutunlar=S4, n="N", w="W", t="T"):
    return {"table": T(sutunlar, satirlar), "count_column": n, "weight_column": w, "temperature_column": t,
            "k_min": k_min, "k_temp": k_temp, "t_base": t_base, "decimals": decimals}


def SONUC(satirlar, sonuclar, sutunlar=S4):
    return {"table": T(sutunlar + [CIKIS], [s + [r] for s, r in zip(satirlar, sonuclar)])}


def SAT(*uclu):
    return [[f"K{i + 1}", n, w, t] for i, (n, w, t) in enumerate(uclu)]


TEK = SAT(("1000", "2", "30"))
OTUZ_IKI = "9" * 32
ORNEK1 = [["B1", "10000", "2", "28"], ["B2", "20000", "1", "18"], ["B3", "0", "0.5", "30"],
          ["B4", "15000", "0.045", "32"]]
S_ORNEK1 = ["bolme", "N", "W", "T"]
ORNEK2 = [["K1", "1000", "2.5", "25.5"], ["K2", "500", "3", "35"], ["K3", "12000.0", "1.6", "-5"]]
S_ORNEK2 = ["kumes", "adet", "agirlik", "sicaklik"]
PILIC = SAT(("25000", "2.8", "26"), ("8000", "1.75", "19"), ("18000", "0.62", "21"), ("12500", "3.4", "33.5"))
SIFIR_N = SAT(("0", "2", "30"), ("-0.0", "2", "30"), ("12000.00000000", "2", "30"), ("1000", "2", "30"))
EN_KUCUK_W = SAT(("1", "0.00000001", "20"), ("1000", "0.00000001", "30"), ("3", "0.00000001", "20.00000001"))
TB_ALT = SAT(("1000", "2", "60"), ("1000", "2", "-60"), ("1000", "2", "-59.99999999"))
TB_UST = SAT(("1000", "2", "60"), ("1000", "2", "59.99999999"), ("1000", "2", "-60"))
KATSAYI_SIFIR = SAT(("1000", "2", "30"), ("5", "0.5", "-10"))
BUYUK_W = SAT(("100000000", OTUZ_IKI, "20"), ("1", OTUZ_IKI, "20"), ("1", "10000000000000000", "20"))
YARI2 = SAT(("1", "1", "0"), ("5", "1", "-5"), ("21", "1", "0"), ("4", "1", "1"), ("2", "1", "5"))
YARI0 = SAT(("1", "1", "10"), ("5", "1", "10"), ("3", "1", "10"), ("4", "1", "10"))
US = SAT(("1", "16", "20"), ("1", "81", "20"), ("1", "0.0625", "20"), ("1", "10000", "20"))
SIFIRA = SAT(("1", "0.00000001", "20"), ("4000", "0.00000001", "20"), ("5000", "0.00000001", "20"))
EKSI_SIFIR = SAT(("-0", "2", "30"), ("1000", "2", "30"))
BICIM = SAT(("012000.0", "002.50", "028.000"), ("12000", "2.5", "28"))
S_AD = [" ", "W", "w", "T", "Ventilation_m3h", "not"]
ADLAR = [["1000", "2", "abc", "30", "", "1e3"], ["1000", "2", "abc", "30", "", " 2"], ["0500", "1", "", "-0", "x", ""]]

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["above-base", "at-or-below-base", "weight-one", "zero-flow"],
     "input": PV(ORNEK1, sutunlar=S_ORNEK1),
     "expected": SONUC(ORNEK1, ["16817.93", "12000.00", "0.00", "1758.66"], S_ORNEK1)},
    {"id": "contract-example-2", "case": "typical", "oracle": "contract-example-2",
     "covers": ["above-base", "at-or-below-base", "decimal-forms", "decimals-range", "temperature-at-base",
                "zero-flow"],
     "input": PV(ORNEK2, "0", "0.1", "25.5", 0, S_ORNEK2, "adet", "agirlik", "sicaklik"),
     "expected": SONUC(ORNEK2, ["0", "1083", "0"], S_ORNEK2)},
    {"id": "broiler-house", "case": "typical", "oracle": "broiler-house",
     "covers": ["above-base", "at-or-below-base", "temperature-at-base"],
     "input": PV(PILIC, "0.7", "0.04", "21", 1),
     "expected": SONUC(PILIC, ["48702.5", "8520.5", "8803.7", "37557.8"])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": PV([], sutunlar=S_ORNEK1), "expected": SONUC([], [], S_ORNEK1)},
    {"id": "count-zero", "case": "boundary", "covers": ["count-range", "negative-zero", "zero-flow"],
     "oracle": "count-zero", "input": PV(SIFIR_N),
     "expected": SONUC(SIFIR_N, ["0.00", "0.00", "22199.67", "1849.97"])},
    {"id": "weight-min", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "weight-positive"],
     "oracle": "weight-min", "input": PV(EN_KUCUK_W, "1", "0.5", "20", 8),
     "expected": SONUC(EN_KUCUK_W, ["0.00000100", "0.00600000", "0.00000300"])},
    {"id": "t-base-min", "case": "boundary",
     "covers": ["fraction-digits-max", "t-base-range", "temperature-at-base", "temperature-range"],
     "oracle": "t-base-min", "input": PV(TB_ALT, "0.5", "0.02", "-60", 3),
     "expected": SONUC(TB_ALT, ["4877.199", "840.896", "840.896"])},
    {"id": "t-base-max", "case": "boundary", "covers": ["t-base-range", "temperature-at-base", "temperature-range"],
     "oracle": "t-base-max", "input": PV(TB_UST, "0.5", "0.02", "60", 3),
     "expected": SONUC(TB_UST, ["840.896", "840.896", "840.896"])},
    {"id": "coefficients-zero", "case": "boundary", "covers": ["coefficient-nonnegative", "negative-zero", "zero-flow"],
     "oracle": "coefficients-zero", "input": PV(KATSAYI_SIFIR, "-0", "0"),
     "expected": SONUC(KATSAYI_SIFIR, ["0.00", "0.00"])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "weight-one"],
     "oracle": "integer-digits-max",
     "input": PV(SAT(("8", "1", "20")), "12499999999999999999999999999999.925", "0", "20", 0),
     "expected": SONUC(SAT(("8", "1", "20")), [OTUZ_IKI])},
    {"id": "large-weight", "case": "boundary", "covers": ["integer-digits-max", "power-via-ln-exp"],
     "oracle": "large-weight", "input": PV(BUYUK_W, "1", "0", "20", 8),
     "expected": SONUC(BUYUK_W, [OTUZ_IKI + ".25000000", "9" * 24 + ".99999999", "1000000000000.00000000"])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "weight-one"], "oracle": "half-up-tie",
     "input": PV(YARI2, "0.125", "0.001", "0", 2),
     "expected": SONUC(YARI2, ["0.13", "0.63", "2.63", "0.50", "0.26"])},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie-integer", "input": PV(YARI0, "0.5", "0", "0", 0),
     "expected": SONUC(YARI0, ["1", "3", "2", "2"])},
    {"id": "power-via-ln-exp", "case": "edge", "covers": ["power-via-ln-exp"], "oracle": "power-via-ln-exp",
     "input": PV(US, "1", "0", "20", 8),
     "expected": SONUC(US, ["8.00000000", "27.00000000", "0.12500000", "1000.00000000"])},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["zero-after-rounding"], "oracle": "zero-after-rounding",
     "input": PV(SIFIRA, "1", "0", "20", 2), "expected": SONUC(SIFIRA, ["0.00", "0.00", "0.01"])},
    {"id": "negative-zero", "case": "edge", "covers": ["coefficient-nonnegative", "negative-zero"],
     "oracle": "negative-zero", "input": PV(EKSI_SIFIR, "0.6", "-0"),
     "expected": SONUC(EKSI_SIFIR, ["0.00", "1009.08"])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": PV(BICIM, "0.60", "0.050", "020.0"), "expected": SONUC(BICIM, ["23858.12", "23858.12"])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "independent-rows", "unnamed-columns"],
     "oracle": "exact-names", "input": PV(ADLAR, sutunlar=S_AD, n=" "),
     "expected": SONUC(ADLAR, ["1849.97", "1849.97", "300.00"], S_AD)},
    # geçersiz: aralıklar
    {"id": "count-negative", "case": "invalid", "covers": ["count-range"], "oracle": "sozlesme",
     "input": PV(SAT(("1000", "2", "30"), ("-1", "2", "30")))},
    {"id": "count-not-integer", "case": "invalid", "covers": ["count-range"], "oracle": "sozlesme",
     "input": PV(SAT(("12000.00000001", "2", "30")))},
    {"id": "weight-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": PV(SAT(("1000", "0", "30")))},
    {"id": "weight-negative-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": PV(SAT(("1000", "-0", "30")))},
    {"id": "temperature-over", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": PV(SAT(("1000", "2", "60.00000001")))},
    {"id": "temperature-under", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": PV(SAT(("1000", "2", "-60.00000001")))},
    {"id": "t-base-over", "case": "invalid", "covers": ["t-base-range"], "oracle": "sozlesme",
     "input": PV(TEK, t_base="60.00000001")},
    {"id": "t-base-under-no-rows", "case": "invalid", "covers": ["no-rows", "t-base-range"], "oracle": "sozlesme",
     "input": PV([], t_base="-60.00000001")},
    {"id": "k-min-negative", "case": "invalid", "covers": ["coefficient-nonnegative"], "oracle": "sozlesme",
     "input": PV(TEK, k_min="-0.00000001")},
    {"id": "k-temp-negative-no-rows", "case": "invalid", "covers": ["coefficient-nonnegative", "no-rows"],
     "oracle": "sozlesme", "input": PV([], k_temp="-0.00000001")},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": PV([], decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": PV(TEK, decimals=-1)},
    {"id": "column-missing", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": PV(TEK, w="w")},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": PV(SAT(("10000000000000000000000000000000", "1", "20")), "10", "0", "20", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": PV(SAT(("8", "1", "20")), "12499999999999999999999999999999.9375", "0", "20", 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": PV(SAT(("1000", "1.000000001", "30")))},
    # geçersiz: şema ve alanlar arası kurallar
    {"id": "k-temp-json-number-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": {**PV([]), "k_temp": 0.05}},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": PV(TEK, t="W")},
    {"id": "output-column-exists-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": PV([], sutunlar=S4 + [CIKIS])},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": PV(SAT(("1000", "2", "30"), ("", "2", "30")))},
    {"id": "missing-t-base", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in PV(TEK).items() if k != "t_base"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**PV(TEK), "exponent": "0.75"}},
]
