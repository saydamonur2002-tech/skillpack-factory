from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "truck-cycle-count"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the truck mixer cycle time and the number of trucks needed for continuous placement, exactly, "
            "and append them as two columns of the shared table. Use it for concrete delivery planning.")
GOVDE = (
    "Her satırda (bir döküm ya da sevkiyat planı) döküm hızı, araç kapasitesi, mesafe, hız ve yükleme, boşaltma, "
    "bekleme sürelerinden araç çevrim süresini ve sürekli döküm için gereken transmikser sayısını hesaplar ve "
    "`cycle_time`, `truck_count` sütunlarını bu sırayla tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır "
    "sırası değişmez. Kaynak: çevrim süresinin tanımı (sabit süreler + gidiş ve dönüş yol süresi), US Army FM "
    "5-434, ve üretim dengesi. Yedek araç eklenmez.\n\n"
    "Girdi: `table`, yedi sütun adı (`placement_rate_column` Q m³/saat, `truck_capacity_column` K m³, "
    "`distance_column` D km tek yön, `speed_column` V km/saat, `loading_time_column` t_y, `unloading_time_column` "
    "t_b, `waiting_time_column` t_k saat) ve `decimals` (0–8 tam sayı); hepsi zorunlu, başka alan yok. Beceri birim "
    "dönüşümü yapmaz.\n\n"
    "- Hesap: T_ç = t_y + t_b + t_k + 2 × D / V; N = ⌈Q × T_ç / K⌉ (tam sayıysa değişmez).\n"
    "- Aralıklar: Q, K, V > 0; D, t_y, t_b, t_k ≥ 0. T_ç = 0 olan tek satır bütün girdiyi geçersiz yapar.\n"
    "- Hesap kesindir; N kesin T_ç'den hesaplanır. `cycle_time` kesin T_ç'den bir kez `decimals` kesir basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` basamakla yazılır (`decimals` 0 ise nokta "
    "yok). `truck_count` ondalıksız tam sayı metnidir. Yuvarlanmış `cycle_time`'ın ya da `truck_count`'un tam "
    "kısmı 32 basamağı aşarsa (≥ 10^32) girdi geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfır geçerli; `-0` sıfırdır) "
    "adı geçen yedi sütunun hücrelerine uygulanır; `0:15` gibi süre biçimi geçersizdir; adı geçmeyen sütunlar "
    "denetlenmez.\n\n"
    "Önkoşullar: yedi ad tabloda vardır ve birbirinden farklıdır (birebir, harf duyarlı eşleşme); iki çıkış adı "
    "tabloda yoktur; her satır başlık genişliğindedir. Kurala uymayan tek bir hücre, alan ya da satır bütün "
    "girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "placement_rate_column", "truck_capacity_column", "distance_column", "speed_column",
                 "loading_time_column", "unloading_time_column", "waiting_time_column", "decimals"],
    "description": "Plan tablosu, yedi girdi sütununun adları ve çevrim süresinin kesir basamağı.",
    "properties": {
        "table": TABLO, "placement_rate_column": SUTUN_ADI, "truck_capacity_column": SUTUN_ADI,
        "distance_column": SUTUN_ADI, "speed_column": SUTUN_ADI, "loading_time_column": SUTUN_ADI,
        "unloading_time_column": SUTUN_ADI, "waiting_time_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["passthrough-columns", "typical-plans"]
SINIRLAR = ["ceiling-boundary", "cycle-time-zero", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "no-rows", "nonnegative-values", "positive-inputs"]
UCLAR = ["count-from-exact-time", "decimal-forms", "duplicate-rows", "exact-arithmetic", "half-up-tie",
         "name-matching", "zero-distance"]
KAPSAM = {
    "typical-plans": "İki plan, `decimals` 2: tam bölünen araç sayısı (10) ve tavana yuvarlanan (7.125 → 8).",
    "passthrough-columns": "Adı geçen sütunlar karışık sırada, `decimals` 3; adı geçmeyen sütunlarda boş, `abc`, "
                           "`0:15` hücreler denetlenmeden aynen taşınır.",
    "decimals-range": "`decimals` 0 (1.5 → `2`, noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "cycle-time-zero": "T_ç = 0 olan satır INVALID_INPUT (önündeki geçerli satır da yazılmaz); T_ç = 10^-8 üç "
                       "ayrı yoldan geçerli, araç sayısı 1.",
    "ceiling-boundary": "Q × T_ç / K tam 10 → `10`; 10.0000000666… → `11`; 9.99999993… → `10`.",
    "nonnegative-values": "Mesafe ve süreler `0` ve `-0` geçerli; bekleme `-0.1` ve mesafe `-0.00000001` "
                          "INVALID_INPUT.",
    "positive-inputs": "Q, K, V `0.00000001` geçerli; kapasite `0`, hız `-0`, döküm hızı `0` INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı `cycle_time` ve `truck_count` geçerli; çevrim süresi 2·10^32 civarı, "
                          "yuvarlamayla 10^32 ve tavanla 10^32 olan araç sayısı INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli; 9 kesir basamaklı yükleme süresi INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; `decimals` 9 ve tabloda olmayan sütun adı yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.125 → `1.13`, 2.005 → `2.01`, 0.125 → `0.13`, 1.5 → `2`.",
    "count-from-exact-time": "N kesin T_ç'den: 1.124 (`1.12` yazılır) ile 100.357… → `101`; 1.004 (`1.00`) ile "
                             "1.004 → `2`.",
    "exact-arithmetic": "0.1 + 0.2, 0.1 + 0.1 + 0.1 ve 7 × 0.1 / 0.7 kesin 0.3 ve 1 verir; kayan noktada tavan "
                        "2 olurdu, beklenen 1.",
    "zero-distance": "Santral şantiyede (D = 0): çevrim yalnız sabit sürelerdir.",
    "decimal-forms": "`060`, `09.0`, `15.000`, `040`, `0.250`, `00.25`, `0.25000000` sayısal değeriyle "
                     "hesaplanır; hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı hesaplanır; yinelenen satır hata değildir.",
    "name-matching": "`Hiz` ile `hiz` ayrı sütun; yalnız boşluk olan ad (` `) eşlenir; `Truck_count` çakışma "
                     "sayılmaz ve aynen taşınır.",
}
ORNEK_GECERLI = "typical-plans"
ORNEK_GECERSIZ = "cycle-time-zero"
OGRETI = ("Bir transmikserin çevrimi santralde yükleme, şantiyede boşaltma, bekleme ve iki yönlü yol süresidir. "
          "Döküm sürekliyse bir çevrimde istenen beton hacmi döküm hızı × çevrim süresidir; bunu araç kapasitesine "
          "bölüp tavana yuvarlamak gereken araç sayısını verir. Araç sayısı yazılan yuvarlanmış süreden değil, "
          "kesin süreden hesaplanır; sıfır çevrim süresi geçersizdir.")
KAYNAK = ("Çevrim süresi tanımı: US Army Field Manual FM 5-434, Earthmoving Operations (ABD hükümeti yayını, kamu "
          "malı); araç sayısı üretim dengesinden: ⌈döküm hızı × çevrim süresi / kapasite⌉. Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin "
          "değer, yarım farkı ve tavan karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı (KUDÜS, beceri kodu görülmeden). Her satır için T_ç = t_y + t_b + t_k + 2 × D / V ve
N = ⌈Q × T_ç / K⌉. `cycle_time` kesin T_ç'den bir kez half_up; N kesin T_ç'den. Satırlar aksi yazılmadıkça
(ad, Q, K, D, V, t_y, t_b, t_k) sırasıyla verilir.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunları sınayan vektör yok):
- Kesin T_ç > 0 ama küçük `decimals` ile `cycle_time`'ın `0` ya da `0.00` yazılması (ör. T_ç = 10^-8,
  decimals 2): sözleşme "Sonuçlar > 0'dır" der ama yuvarlanmış sıfırın geçerli mi geçersiz mi olduğunu
  söylemez (concrete-mix-quantities ince agrega için açıkça izin verir). T_ç = 10^-8 vektörü decimals 8 ile
  yazıldı.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`,
  `2` olur ve girdi geçerli hâle gelir. Sözleşmedeki `2.0` geçersizliği bu nedenle vektörle sınanmadı.
- 32 basamak sınırı yalnız yazılan sonuçlara uygulanır; Q × T_ç ara çarpımının büyüklüğü için kural yoktur.
- Hata öncelikleri tek hata kodu olduğundan sonucu değiştirmez.

## typical-plans
Sözleşme Örnek 1, decimals 2.
A (60, 9, 15, 40, 0.25, 0.25, 0.25): T_ç = 0.75 + 30/40 = 1.5 → 1.50; 60 × 1.5 / 9 = 10 (tam) → 10.
B (45, 8, 12, 36, 0.2, 0.3, 0.1): T_ç = 0.6 + 24/36 = 19/15 = 1.2666… → 1.27; 45 × 19/15 / 8 = 57/8 = 7.125 → 8.

Sözleşme Örnek 2 (example-two), decimals 2: C (40, 10, 10, 40, 0.125, 0.25, 0.25): T_ç = 0.625 + 0.5 = 1.125
tam yarı → 1.13; 40 × 1.125 / 10 = 4.5 → 5. D (30, 7, 0, 25, 0.1, 0.15, 0): T_ç = 0.25 → 0.25; 30 × 0.25 / 7 =
15/14 → 2. `not` sütunundaki boş hücre denetlenmez.

## passthrough-columns
Sütunlar no, tb, notlar, Q, tk, V, ek, K, D, ty (adı geçenler karışık sırada); decimals 3.
P1 (Q 50, K 8, D 20, V 48, ty 0.2, tb 0.3, tk 0.15): T_ç = 0.65 + 40/48 = 39/60 + 50/60 = 89/60 = 1.48333… →
1.483; 50 × 89/60 / 8 = 445/48 = 9.27… → 10.
P2 (Q 120, K 12, D 5, V 30, ty 0.1, tb 0.25, tk 0): T_ç = 0.35 + 10/30 = 41/60 = 0.68333… → 0.683;
120 × 41/60 / 12 = 41/6 = 6.83… → 7. notlar (`abc`, boş) ve ek (`0:15`, `-`) aynen taşınır.

## decimals-range
Örnek 1 satırları. decimals 0: A 1.5 tam yarı → 2, B 1.2666… → 1; araç 10 ve 8. decimals 8: A 1.50000000;
B 19/15 = 1.26666666|666… → 1.26666667; araç 10 ve 8. decimals 9 ve -1 → INVALID_INPUT.

## cycle-time-zero
Sözleşme Örnek 4: E (30, 7, 0, 25, 0, 0, 0) → T_ç = 0 → INVALID_INPUT (önündeki A satırı da yazılmaz).
Hemen içi, decimals 8, Q = K = 1: M1 (D 0, V 1, t_y 0.00000001) → T_ç = 10^-8; M2 (D 0.00000001, V 2) → T_ç =
2 × 10^-8 / 2 = 10^-8; M3 (t_k 0.00000001) → 10^-8. Hepsi `0.00000001`, araç ⌈10^-8⌉ = 1.

## ceiling-boundary
decimals 2, Q 60, K 9, D 15, V 40, t_y = t_b = 0.25.
t_k 0.25 → T_ç 1.5 → 1.50; 60 × 1.5 / 9 = 10 → 10.
t_k 0.25000001 → T_ç 1.50000001 → 1.50; 60 × 1.50000001 / 9 = 10.0000000666… → 11.
t_k 0.24999999 → T_ç 1.49999999 → 1.50; 60 × 1.49999999 / 9 = 9.9999999333… → 10.

## nonnegative-values
decimals 2. Z1 (30, 7, 0, 25, 0.1, 0.15, 0) → 0.25, 15/14 → 2. Z2 (30, 7, -0, 25, -0, 0.25, -0) → T_ç = 0.25 →
0.25, 2. Z3 (40, 10, 10, 40, 0, 0, 0) → T_ç = 20/40 = 0.5 → 0.50; 40 × 0.5 / 10 = 2 → 2.
Bekleme `-0.1` ve mesafe `-0.00000001` → INVALID_INPUT.

## positive-inputs
decimals 2. P1 (0.00000001, 10, 1, 0.00000001, 0, 0, 0): T_ç = 2 / 10^-8 = 200000000 → 200000000.00;
10^-8 × 2·10^8 / 10 = 0.2 → 1. P2 (1, 0.00000001, 0, 1, 1, 0, 0): T_ç = 1 → 1.00; 1 / 10^-8 = 100000000 →
100000000. Kapasite `0`, hız `-0`, döküm hızı `0` → INVALID_INPUT.

## integer-digits-max
decimals 0. I1 (32 dokuz, 1, 0, 1, 1, 0, 0): T_ç = 1 → 1; araç 32 dokuz (32 basamak) → geçerli.
I2 (1, 10^31, 32 dokuz, 2, 0, 0, 0): T_ç = 2 × D / 2 = 32 dokuz → geçerli; 32 dokuz / 10^31 = 9.99… → 10.
Hemen dışı: (1, 10^31, 32 dokuz, 1, 0, 0, 0) → T_ç = 2 × 32 dokuz (33 basamak) → INVALID_INPUT.
(1, 10^31, 0, 1, 32 dokuz.5, 0, 0) → T_ç yuvarlamayla 10^32 → INVALID_INPUT (araç 10 olurdu).
(32 dokuz.5, 1, 0, 1, 1, 0, 0) → Q × T_ç / K = 32 dokuz.5 → tavan 10^32 → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı hücreler cycle-time-minimum, ceiling-boundary ve positive-minimum vektörlerinde geçerli.
Yükleme `0.250000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 1 sütunları, rows [] → 10 sütun, rows []. Satırsızken decimals 9 ve tabloda olmayan sütun → INVALID_INPUT.

## half-up-tie
decimals 2. C (40, 10, 10, 40, 0.125, 0.25, 0.25) → 1.125 → 1.13; 4.5 → 5. H2 (10, 10, 0, 25, 2.005, 0, 0) →
2.005 → 2.01; 10 × 2.005 / 10 = 2.005 → 3. H3 (8, 1, 0, 25, 0.125, 0, 0) → 0.125 → 0.13; 8 × 0.125 = 1 → 1.
decimals 0 için 1.5 → 2 decimals-range bölümünde.

## count-from-exact-time
decimals 2. X1 (100, 1.12, 0, 25, 1.124, 0, 0): T_ç 1.124 → 1.12; 100 × 1.124 / 1.12 = 1405/14 = 100.357… →
101 (yuvarlanmış 1.12 ile tam 100 çıkardı). X2 (10, 10, 0, 25, 1.004, 0, 0): T_ç 1.004 → 1.00; 1.004 → 2
(yuvarlanmış 1.00 ile 1 çıkardı).

## exact-arithmetic
decimals 2. F1 (10, 3, 0, 25, 0.1, 0.2, 0): T_ç = 0.3 → 0.30; 10 × 0.3 / 3 = 1 → 1. F2 (7, 0.7, 0, 25, 0.1, 0, 0):
T_ç = 0.1 → 0.10; 7 × 0.1 / 0.7 = 1 → 1. F3 (30, 9, 0, 25, 0.1, 0.1, 0.1): T_ç = 0.3 → 0.30; 30 × 0.3 / 9 = 1 → 1.
İkili kayan noktada üçü de 1 + 2·10^-16 civarı bir değer verir ve tavan 2 olurdu.

## decimal-forms
decimals 2. A1 (`060`, `09.0`, `15.000`, `040`, `0.250`, `00.25`, `0.25000000`) = (60, 9, 15, 40, 0.25, 0.25,
0.25) → 1.50, 10. Ardından Örnek 1 A satırı birebir iki kez → her biri 1.50, 10 (yinelenen satır hata değil).
Hücreler olduğu gibi taşınır.

## name-matching
Sütunlar ` `, `kap`, `mesafe`, `Hiz`, `hiz`, `yukle`, `bosalt`, `bekle`, `Truck_count`; placement_rate_column ` `,
speed_column `hiz`. Satır: ` ` 60, kap 9, mesafe 15, Hiz 20 (kullanılmaz), hiz 40, süreler 0.25, Truck_count
`eski` → T_ç 1.5 → 1.50, araç 10 (yanlışlıkla `Hiz` kullanılsaydı T_ç 2.25 ve araç 15 olurdu).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S1 = ["santiye", "q", "kap", "mesafe", "hiz", "yukle", "bosalt", "bekle"]
S2 = ["plan", "not", "Q", "K", "D", "V", "ty", "tb", "tk"]
EK = ["cycle_time", "truck_count"]


def B(tablo, ondalik, q="q", kap="kap", mesafe="mesafe", hiz="hiz", yukle="yukle", bosalt="bosalt",
      bekle="bekle"):
    return {"table": tablo, "placement_rate_column": q, "truck_capacity_column": kap, "distance_column": mesafe,
            "speed_column": hiz, "loading_time_column": yukle, "unloading_time_column": bosalt,
            "waiting_time_column": bekle, "decimals": ondalik}


def B2(tablo, ondalik):
    return B(tablo, ondalik, "Q", "K", "D", "V", "ty", "tb", "tk")


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": T(sutunlar + EK, [s + r for s, r in zip(satirlar, sonuclar)])}


A = ["A", "60", "9", "15", "40", "0.25", "0.25", "0.25"]
ORNEK1 = [A, ["B", "45", "8", "12", "36", "0.2", "0.3", "0.1"]]
ORNEK2 = [["C", "", "40", "10", "10", "40", "0.125", "0.25", "0.25"],
          ["D", "santralde", "30", "7", "0", "25", "0.1", "0.15", "0"]]
SP = ["no", "tb", "notlar", "Q", "tk", "V", "ek", "K", "D", "ty"]
TASI = [["1", "0.3", "abc", "50", "0.15", "48", "0:15", "8", "20", "0.2"],
        ["2", "0.25", "", "120", "0", "30", "-", "12", "5", "0.1"]]
MINIMUM = [["M1", "1", "1", "0", "1", "0.00000001", "0", "0"], ["M2", "1", "1", "0.00000001", "2", "0", "0", "0"],
           ["M3", "1", "1", "0", "1", "0", "0", "0.00000001"]]
TAVAN = [A, ["A+", "60", "9", "15", "40", "0.25", "0.25", "0.25000001"],
         ["A-", "60", "9", "15", "40", "0.25", "0.25", "0.24999999"]]
SIFIRLAR = [["Z1", "30", "7", "0", "25", "0.1", "0.15", "0"], ["Z2", "30", "7", "-0", "25", "-0", "0.25", "-0"],
            ["Z3", "40", "10", "10", "40", "0", "0", "0"]]
POZITIF = [["P1", "0.00000001", "10", "1", "0.00000001", "0", "0", "0"],
           ["P2", "1", "0.00000001", "0", "1", "1", "0", "0"]]
OTUZ_IKI = "9" * 32
ON31 = "1" + "0" * 31
BUYUK = [["I1", OTUZ_IKI, "1", "0", "1", "1", "0", "0"], ["I2", "1", ON31, OTUZ_IKI, "2", "0", "0", "0"]]
YARI = [["C", "40", "10", "10", "40", "0.125", "0.25", "0.25"], ["H2", "10", "10", "0", "25", "2.005", "0", "0"],
        ["H3", "8", "1", "0", "25", "0.125", "0", "0"]]
KESIN_T = [["X1", "100", "1.12", "0", "25", "1.124", "0", "0"], ["X2", "10", "10", "0", "25", "1.004", "0", "0"]]
KAYAN = [["F1", "10", "3", "0", "25", "0.1", "0.2", "0"], ["F2", "7", "0.7", "0", "25", "0.1", "0", "0"],
         ["F3", "30", "9", "0", "25", "0.1", "0.1", "0.1"]]
BICIM = [["A1", "060", "09.0", "15.000", "040", "0.250", "00.25", "0.25000000"], A, A]
ADLAR = [" ", "kap", "mesafe", "Hiz", "hiz", "yukle", "bosalt", "bekle", "Truck_count"]
AD_SATIR = [["60", "9", "15", "20", "40", "0.25", "0.25", "0.25", "eski"]]


def A_ILE(**degis):
    """A satırında tek hücreyi değiştirir (sütun adına göre)."""
    satir = list(A)
    for ad, deger in degis.items():
        satir[S1.index(ad)] = deger
    return [satir]


VEKTORLER = [
    # bölümler
    {"id": "typical-plans", "case": "typical", "covers": ["typical-plans"], "oracle": "typical-plans",
     "input": B(T(S1, ORNEK1), 2), "expected": SONUC(S1, ORNEK1, [["1.50", "10"], ["1.27", "8"]])},
    {"id": "example-two", "case": "typical", "covers": ["half-up-tie", "passthrough-columns", "typical-plans",
                                                        "zero-distance"],
     "oracle": "typical-plans", "input": B2(T(S2, ORNEK2), 2),
     "expected": SONUC(S2, ORNEK2, [["1.13", "5"], ["0.25", "2"]])},
    {"id": "passthrough-columns", "case": "typical", "covers": ["passthrough-columns"],
     "oracle": "passthrough-columns", "input": B2(T(SP, TASI), 3),
     "expected": SONUC(SP, TASI, [["1.483", "10"], ["0.683", "7"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(S1, ORNEK1), 0),
     "expected": SONUC(S1, ORNEK1, [["2", "10"], ["1", "8"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(S1, ORNEK1), 8), "expected": SONUC(S1, ORNEK1, [["1.50000000", "10"], ["1.26666667", "8"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(S1, [A]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(S1, [A]), -1)},
    {"id": "cycle-time-zero", "case": "invalid", "covers": ["cycle-time-zero"], "oracle": "sozlesme",
     "input": B(T(S1, [A, ["E", "30", "7", "0", "25", "0", "0", "0"]]), 2)},
    {"id": "cycle-time-minimum", "case": "boundary", "covers": ["cycle-time-zero", "fraction-digits-max",
                                                                "zero-distance"],
     "oracle": "cycle-time-zero", "input": B(T(S1, MINIMUM), 8),
     "expected": SONUC(S1, MINIMUM, [["0.00000001", "1"]] * 3)},
    {"id": "ceiling-boundary", "case": "boundary", "covers": ["ceiling-boundary", "fraction-digits-max"],
     "oracle": "ceiling-boundary", "input": B(T(S1, TAVAN), 2),
     "expected": SONUC(S1, TAVAN, [["1.50", "10"], ["1.50", "11"], ["1.50", "10"]])},
    {"id": "nonnegative-zero-values", "case": "boundary", "covers": ["nonnegative-values", "zero-distance"],
     "oracle": "nonnegative-values", "input": B(T(S1, SIFIRLAR), 2),
     "expected": SONUC(S1, SIFIRLAR, [["0.25", "2"], ["0.25", "2"], ["0.50", "2"]])},
    {"id": "waiting-negative", "case": "invalid", "covers": ["nonnegative-values"], "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(bekle="-0.1")), 2)},
    {"id": "distance-negative", "case": "invalid", "covers": ["nonnegative-values"], "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(mesafe="-0.00000001")), 2)},
    {"id": "positive-minimum", "case": "boundary", "covers": ["fraction-digits-max", "positive-inputs"],
     "oracle": "positive-inputs", "input": B(T(S1, POZITIF), 2),
     "expected": SONUC(S1, POZITIF, [["200000000.00", "1"], ["1.00", "100000000"]])},
    {"id": "capacity-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(kap="0")), 2)},
    {"id": "speed-negative-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(hiz="-0")), 2)},
    {"id": "placement-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(q="0")), 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(S1, BUYUK), 0),
     "expected": SONUC(S1, BUYUK, [["1", OTUZ_IKI], [OTUZ_IKI, "10"]])},
    {"id": "cycle-time-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(S1, [["O", "1", ON31, OTUZ_IKI, "1", "0", "0", "0"]]), 0)},
    {"id": "cycle-time-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(S1, [["O", "1", ON31, "0", "1", OTUZ_IKI + ".5", "0", "0"]]), 0)},
    {"id": "count-over-by-ceiling", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(S1, [["O", OTUZ_IKI + ".5", "1", "0", "1", "1", "0", "0"]]), 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(yukle="0.250000001")), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(S1, []), 2), "expected": {"table": T(S1 + EK, [])}},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(S1, []), 9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(S1, []), 2, bekle="tk")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(S1, YARI), 2), "expected": SONUC(S1, YARI, [["1.13", "5"], ["2.01", "3"], ["0.13", "1"]])},
    {"id": "count-from-exact-time", "case": "edge", "covers": ["count-from-exact-time"],
     "oracle": "count-from-exact-time", "input": B(T(S1, KESIN_T), 2),
     "expected": SONUC(S1, KESIN_T, [["1.12", "101"], ["1.00", "2"]])},
    {"id": "exact-arithmetic", "case": "edge", "covers": ["exact-arithmetic"], "oracle": "exact-arithmetic",
     "input": B(T(S1, KAYAN), 2), "expected": SONUC(S1, KAYAN, [["0.30", "1"], ["0.10", "1"], ["0.30", "1"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "duplicate-rows"], "oracle": "decimal-forms",
     "input": B(T(S1, BICIM), 2), "expected": SONUC(S1, BICIM, [["1.50", "10"]] * 3)},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(ADLAR, AD_SATIR), 2, q=" "), "expected": SONUC(ADLAR, AD_SATIR, [["1.50", "10"]])},
    # önkoşullar ve şema
    {"id": "cell-duration-format", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(bosalt="0:15")), 2)},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": B(T(S1, A_ILE(yukle="")), 2)},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, A_ILE(yukle=" 0.25")), 2)},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": B(T(S1, A_ILE(mesafe="1e1")), 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(S1, ORNEK1), 2).items() if k != "waiting_time_column"}},
    {"id": "null-field", "case": "invalid", "oracle": "sozlesme", "input": B(T(S1, ORNEK1), 2, bekle=None)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, ORNEK1), 2, bosalt="yukle")},
    {"id": "case-mismatch-name", "case": "invalid", "oracle": "sozlesme", "input": B(T(S1, ORNEK1), 2, hiz="Hiz")},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1 + ["cycle_time"], [A + ["1"]]), 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(S1, ORNEK1), 2), "spare_trucks": 1}},
]
