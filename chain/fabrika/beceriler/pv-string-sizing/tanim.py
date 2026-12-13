from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pv-string-sizing"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Size a PV string per row: temperature-corrected Voc_max and Vmp_min and the max and min series module "
            "count for the inverter voltage window, appended as four new columns of the shared table.")
GOVDE = (
    "Her satırda modülün STC gerilimleri, sıcaklık katsayıları, hücre sıcaklığı aralığı ve inverter gerilim "
    "sınırlarından bir dizideki en çok ve en az seri modül sayısını hesaplar ve `voc_max`, `vmp_min`, `n_max`, "
    "`n_min` sütunlarını bu sırayla en sona ekler. Kaynak: veri sayfasındaki STC (25 °C hücre) gerilimlerinin "
    "doğrusal sıcaklık katsayısıyla düzeltilmesi ve dizi geriliminin seri modül gerilimlerinin toplamı olması; "
    "belirli bir yönetmelik tablosu uygulanmaz.\n\n"
    "Girdi: `table`, `voc_column`, `vmp_column`, `beta_voc_column`, `beta_vmp_column`, `t_min_column`, "
    "`t_max_column`, `inverter_max_voltage_column`, `mppt_min_voltage_column`, `decimals` (0–8 JSON tam sayısı); "
    "başka alan yok, dokuzu da zorunlu; sekiz sütun adı birbirinden farklı.\n\n"
    "- Birimler: Voc, Vmp V (STC, tek modül); βVoc, βVmp %/°C (−0,27 %/°C için `-0.27`); Tmin, Tmax °C hücre "
    "sıcaklığı; Vinv_max ve Vmppt_min V. Birim ya da sıcaklık dönüşümü yok.\n"
    "- Değer koşulları (her satırda; ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, `-0` sıfırdır): "
    "0 < Vmp < Voc; Tmin ≤ Tmax; 0 < Vmppt_min < Vinv_max; katsayılar herhangi işaretli; Voc_max > 0 ve "
    "Vmp_min > 0.\n"
    "- Kesin hesap: Voc_max = Voc · (1 + βVoc/100 · (Tmin − 25)); Vmp_min = Vmp · (1 + βVmp/100 · (Tmax − 25)); "
    "n_max = floor(Vinv_max / Voc_max); n_min = ceil(Vmppt_min / Vmp_min). Formül yazıldığı gibi uygulanır; "
    "floor ve ceil kesin bölümden alınır.\n"
    "- n_max < 1 ya da n_min > n_max ise satır geçersiz değildir: `n_max` ve `n_min` `\"\"` yazılır, gerilimler "
    "yine yazılır.\n"
    "- `voc_max`, `vmp_min`: `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa), tam `decimals` "
    "basamakla (0 ise nokta yok). `n_max`, `n_min`: ondalıksız tam sayı metni. Yazılan bir hücre 32 tam basamağı "
    "aşarsa (elde dahil) girdi geçersizdir; boş yazılan hücre için bu denetim yapılmaz.\n"
    "- `decimals` satır olmasa da doğrulanır. Satırsız tablo: yalnız dört sütun adı eklenir.\n"
    "- Yeni sütun adları tabloda birebir eşitlikle bulunursa girdi geçersizdir (harf duyarlı). Adı geçen her "
    "sütun tabloda bulunmalıdır; adlar birebir eşlenir (`\" \"` sıradan ad, `\"\"` geçersiz).\n"
    "- Ortak tablo: `columns` en az bir öğeli, boş olmayan, benzersiz dizgiler; her satır başlık genişliğinde; "
    "bütün hücreler dizgi. Yalnız adı geçen sekiz sütun denetlenir; diğerleri aynen kopyalanır.\n\n"
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "voc_column", "vmp_column", "beta_voc_column", "beta_vmp_column", "t_min_column",
                 "t_max_column", "inverter_max_voltage_column", "mppt_min_voltage_column", "decimals"],
    "description": "Tablo, sekiz girdi sütununun adları (gerilimler V, katsayılar %/°C, hücre sıcaklıkları °C) "
                   "ve gerilim sütunlarının kesir basamağı.",
    "properties": {
        "table": TABLO, "voc_column": SUTUN_ADI, "vmp_column": SUTUN_ADI, "beta_voc_column": SUTUN_ADI,
        "beta_vmp_column": SUTUN_ADI, "t_min_column": SUTUN_ADI, "t_max_column": SUTUN_ADI,
        "inverter_max_voltage_column": SUTUN_ADI, "mppt_min_voltage_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["feasible-string", "no-feasible-string"]
SINIRLAR = ["decimals-range", "derated-voltage-positive", "exact-quotient", "feasibility-limits",
            "fraction-digits-max", "integer-digits-max", "inverter-voltage-order", "no-rows", "temperature-order",
            "vmp-below-voc"]
UCLAR = ["blank-skips-digit-check", "equal-decimal-forms", "exact-column-names", "formula-as-written",
         "half-up-tie", "negative-zero-input", "not-from-rounded-voltage", "rounds-to-zero", "unchecked-columns"]
KAPSAM = {
    "feasible-string": "Üç farklı modül-inverter eşleşmesi; eksi katsayılar, soğuk Tmin, sıcak Tmax.",
    "no-feasible-string": "Aynı modülle karışık tablo: n_max 0, n_min > n_max ve uygun satır; uygun olmayan "
                          "satırda `n_max`/`n_min` `\"\"`, gerilimler yazılır.",
    "decimals-range": "`decimals` 0 ve 8 geçerli (8'de 9. basamaktan yuvarlama); 9 ve -1 INVALID_INPUT, 9 "
                      "satırsız tabloda da.",
    "exact-quotient": "Bölüm tam sayıyken floor ve ceil o sayı (1000/50 = 20, 1056/52.8 = 20, 216/36 = 6); "
                      "0.00000001 aşağı/yukarı kaydırınca 19 ve 6, 19 ve 7.",
    "feasibility-limits": "n_max 1 uygun, 0 boş; n_min = n_max uygun, n_min = n_max + 1 boş.",
    "vmp-below-voc": "Vmp 49.99999999 < Voc 50 ve Vmp 0.00000001 geçerli; Vmp = Voc ve Vmp 0 INVALID_INPUT.",
    "temperature-order": "Tmin = Tmax geçerli; Tmin Tmax'tan 0.00000001 büyük INVALID_INPUT.",
    "inverter-voltage-order": "Vmppt_min 0.00000001 ve Vinv_max − 0.00000001 geçerli; Vmppt_min = Vinv_max "
                              "INVALID_INPUT.",
    "derated-voltage-positive": "Düzeltme çarpanı 10^-10 olan Voc_max ve Vmp_min geçerli (`0.00` yazılır); "
                                "çarpanı tam 0 olan Voc_max ya da Vmp_min INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı `voc_max` ve `n_max` geçerli; 33 basamaklı `voc_max` (çarpımla ya da "
                          "yuvarlama eldesiyle) ve `n_max` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin kullanılır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir; tabloda olmayan adlı sütun yine INVALID_INPUT.",
    "half-up-tie": "Gerilimde tam yarı sıfırdan uzağa: 51.5 → 52, 40.5 → 41, 42.5 → 43, 36.5 → 37, "
                   "54.17775 → 54.18.",
    "not-from-rounded-voltage": "Voc_max 50.004 `50` yazılır ama n_max = floor(1000/50.004) = 19; Vmp_min 39.996 "
                                "`40` yazılır ama n_min = ceil(200/39.996) = 6.",
    "formula-as-written": "Pozitif katsayı, 25 °C üstü Tmin ve 25 °C altı Tmax: sıcaklık ya da katsayı yer "
                          "değiştirilmez.",
    "negative-zero-input": "`-0` ve `-0.0` katsayı ve sıcaklık sıfır olarak kullanılır.",
    "equal-decimal-forms": "`049.50`, `41.70`, `-0.270`, `070`, `01000`, `200.00000000` sayısal değeriyle "
                           "kullanılır; hücreler olduğu gibi kalır.",
    "exact-column-names": "Tablodaki `Voc_max` ve `N_MAX` yeni sütunlarla çakışmaz; `\" \"` sıradan sütun adı.",
    "unchecked-columns": "Adı geçmeyen sütunlarda `abc` ve boş hücre aynen kopyalanır.",
    "rounds-to-zero": "`decimals` 0'da 0.4 ve 0.3 gerilimleri `0` yazılır; n hesabı kesin değerden.",
    "blank-skips-digit-check": "n_max 33, n_min 37 basamak ama n_min > n_max: ikisi `\"\"`, basamak denetimi "
                               "yapılmaz, girdi geçerli.",
}
ORNEK_GECERLI = "feasible-string"
ORNEK_GECERSIZ = "tmin-above-tmax"
OGRETI = ("Soğukta açık devre gerilimi yükselir, sıcakta MPP gerilimi düşer: Voc_max Tmin'de, Vmp_min Tmax'ta "
          "STC değerinin doğrusal katsayıyla düzeltilmesidir. En çok seri modül inverter azami gerilimini Voc_max'a, "
          "en az seri modül MPPT alt gerilimini Vmp_min'e bölüp kesin bölümün tabanı ve tavanıdır. Aralık boşsa "
          "satır reddedilmez, sayılar boş yazılır.")
KAYNAK = ("Genel tanım: modül veri sayfasındaki STC (25 °C hücre) gerilimlerinin doğrusal sıcaklık katsayısıyla "
          "düzeltilmesi, V(T) = V_STC · (1 + β/100 · (T − 25)), ve dizi geriliminin seri modül gerilimlerinin "
          "toplamı olması; yönetmelik tablosu uygulanmaz. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile kesin çarpım, bölüm, taban, "
          "tavan ve yarım karşılaştırması yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce çarpan 1 + β/100 · (T − 25) kesin, sonra gerilim, sonra kesin bölüm ve tabanı/tavanı.
Gerilim `decimals` basamağına `half_up` yuvarlanır; n'ler yuvarlanmamış gerilimden. Uygun değilse (n_max < 1 ya da
n_min > n_max) n hücreleri `""`. Sütunlar (aksi yazılmadıkça): id, voc, vmp, bvoc, bvmp, tmin, tmax, vinv, vmppt;
çıkış ek olarak voc_max, vmp_min, n_max, n_min.

Varsayımlar ve notlar (sözleşmenin açık söylemediği ya da vektörle sınanmayan noktalar):
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve
  girdi geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı. Metin `"2"` vektörü yazıldı.
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; n'ler baştaki sıfırsız.

## feasible-string
decimals 2.
R1: Voc 37.8, βVoc -0.29, Tmin -15 → 1 + (-0.0029)(-40) = 1.116 → 37.8 · 1.116 = 42.1848 → 42.18.
Vmp 31.4, βVmp -0.37, Tmax 65 → 1 - 0.0037 · 40 = 0.852 → 26.7528 → 26.75. n_max = floor(1100 / 42.1848) =
floor(26.0757…) = 26; n_min = ceil(180 / 26.7528) = ceil(6.7282…) = 7.
R2: 45.6 · (1 + 0.0025 · 45) = 45.6 · 1.1125 = 50.73; 38.2 · (1 - 0.003 · 50) = 38.2 · 0.85 = 32.47.
n_max = floor(600 / 50.73) = floor(11.8273…) = 11; n_min = ceil(150 / 32.47) = ceil(4.6196…) = 5.
R3: 22.5 · (1 + 0.0033 · 30) = 22.5 · 1.099 = 24.7275 → 24.73; 18.6 · (1 - 0.0042 · 30) = 18.6 · 0.874 =
16.2564 → 16.26. n_max = floor(150 / 24.7275) = floor(6.0661…) = 6; n_min = ceil(60 / 16.2564) = ceil(3.6908…) = 4.

## no-feasible-string
Modül: Voc 40, Vmp 33, βVoc -0.3, βVmp -0.4, Tmin -10, Tmax 60, decimals 2.
Voc_max = 40 · (1 + 0.003 · 35) = 40 · 1.105 = 44.2 → 44.20; Vmp_min = 33 · (1 - 0.004 · 35) = 33 · 0.86 = 28.38.
A (Vinv 40, Vmppt 20): n_max = floor(40 / 44.2) = 0 < 1 → `""`, `""`.
B (500, 450): n_max = floor(11.3122…) = 11; n_min = ceil(450 / 28.38) = ceil(15.8562…) = 16 > 11 → `""`, `""`.
C (1000, 200): n_max = floor(22.6244…) = 22; n_min = ceil(7.0472…) = 8.

## decimals-range
decimals 8. R1 modülü: 42.1848 → 42.18480000; 26.7528 → 26.75280000; 26, 7.
D: Voc 41.375, βVoc -0.2731, Tmin -7.35 → (-0.002731)(-32.35) = 0.08834785 → 41.375 · 1.08834785 =
45.03039229375 → 9. basamak 3 → 45.03039229. Vmp 34.65, βVmp -0.3612, Tmax 61.25 → (-0.003612)(36.25) =
-0.130935 → 34.65 · 0.869065 = 30.11310225 → 30.11310225. n_max = floor(1000 / 45.03039229375) =
floor(22.2072…) = 22; n_min = ceil(250 / 30.11310225) = ceil(8.3020…) = 9.
decimals 0: half-up-tie, rounds-to-zero. decimals 9, -1 → INVALID_INPUT; satırsız tabloda 9 → INVALID_INPUT.

## exact-quotient
decimals 2. E1: katsayı 0, T 25 → 50, 40; floor(1000 / 50) = 20, ceil(200 / 40) = 5.
E2: Vinv 999.99999999 → floor(19.9999999998) = 19; Vmppt 200.00000001 → ceil(5.00000000025) = 6.
E3: Voc 48, βVoc -0.25, Tmin -15 → 1.1 → 52.8; Vmp 40, βVmp -0.4, Tmax 50 → 0.9 → 36. 1056 / 52.8 = 20 → 20;
216 / 36 = 6 → 6. E4: 1055.99999999 → 19; 216.00000001 → 7.

## feasibility-limits
decimals 2, katsayı 0, T 25 → 50.00, 40.00. F1 (50, 30): n_max 1, n_min ceil(0.75) = 1 → 1, 1.
F2 (49.99999999, 30): n_max 0 → `""`. F3 (500, 400): 10, 10 → uygun. F4 (500, 400.00000001): n_min 11 > 10 → `""`.

## vmp-below-voc
Aynı vektör temperature-order ve inverter-voltage-order sınırlarını da kapsar.
decimals 2. L1: Voc 50, Vmp 49.99999999, katsayı 0 → 50.00 ve 49.99999999 → 50.00; n_max 20,
n_min = ceil(200 / 49.99999999) = ceil(4.0000000008) = 5.
L2: Voc 1, Vmp 0.00000001, Vinv 1000, Vmppt 0.00000001 → 1.00, 0.00; n_max 1000, n_min 1.
L3: Tmin = Tmax = 10, Voc 50, βVoc -0.3 → 1 + 0.003 · 15 = 1.045 → 52.25; Vmp 40, βVmp -0.4 → 1.06 → 42.40.
n_max = floor(19.1387…) = 19; n_min = ceil(4.7169…) = 5.
L4: 50, 40, Vinv 1000, Vmppt 999.99999999 → n_max 20, n_min = ceil(24.99999999975) = 25 > 20 → `""`.
INVALID_INPUT: Vmp = Voc (50, 50); Vmp 0; Tmin 10.00000001 > Tmax 10; Vmppt = Vinv (1000, 1000).

## derated-voltage-positive
decimals 2. Z1: Voc 50, βVoc 1, Tmin -74.99999999 → 1 + 0.01 · (-99.99999999) = 0.0000000001 → Voc_max =
0.000000005 → 0.00; Vinv 1 → n_max = 200000000; Vmp 40 → 40.00, Vmppt 0.5 → n_min 1.
Z2: Vmp 40, βVmp -1, Tmax 124.99999999 → 1 - 0.01 · 99.99999999 = 0.0000000001 → 0.000000004 → 0.00;
Voc 50 → 50.00, n_max 20; Vmppt 0.00000001 → n_min = ceil(2.5) = 3.
INVALID_INPUT: Tmin -75 → çarpan 0 → Voc_max 0; Tmax 125 → çarpan 0 → Vmp_min 0.

## integer-digits-max
N = 32 dokuz, decimals 0, katsayı 0, T 25. I1: Voc N, Vmp 1, Vinv N, Vmppt 1 → voc_max N, vmp_min 1, n_max 1,
n_min 1. I2: Voc 1, Vmp 0.5, Vinv N, Vmppt 1 → voc_max 1, vmp_min 0.5 → tam yarı → 1, n_max N, n_min 2.
INVALID_INPUT: Voc N, βVoc -1, Tmin 15 → 1.1 · N (33 basamak); Voc N.5 → yuvarlama eldesiyle 10^32 (33 basamak);
Voc 0.1, Vmp 0.05, Vinv N, Vmppt 1 → n_max 10N (33 basamak), n_min 20 → uygun, yazılır → geçersiz.

## fraction-digits-max
8 kesir basamağı vmp-below-voc, exact-quotient ve decimals-range vektörlerinde. βVoc `-0.270000001` →
INVALID_INPUT.

## no-rows
Satırsız tablo → sütunlar + voc_max, vmp_min, n_max, n_min, rows []. Satırsızken `vmppt_column` tabloda olmayan
`vmppt2` → INVALID_INPUT.

## half-up-tie
decimals 0. H1: Voc 50, βVoc -0.3, Tmin 15 → 1.03 → 51.5 → 52; Vmp 45, βVmp -0.4, Tmax 50 → 0.9 → 40.5 → 41;
n_max = floor(1000 / 51.5) = 19; n_min = ceil(200 / 40.5) = 5. H2: katsayı 0 → 42.5 → 43, 36.5 → 37;
floor(1000 / 42.5) = 23; ceil(200 / 36.5) = 6. (half_even olsaydı 52, 40, 42, 36.)

## not-from-rounded-voltage
decimals 0, katsayı 0. Voc 50.004 → `50`; Vmp 39.996 → `40`. n_max = floor(1000 / 50.004) = floor(19.9984…) = 19
(yuvarlanmış 50'den 20 çıkardı); n_min = ceil(200 / 39.996) = ceil(5.0005…) = 6 (yuvarlanmış 40'tan 5 çıkardı).

## formula-as-written
decimals 2. P: Voc 50, βVoc +0.1, Tmin -15 → 1 + 0.001 · (-40) = 0.96 → 48.00; Vmp 40, βVmp +0.05, Tmax 65 →
1.02 → 40.80; n_max = floor(20.8333…) = 20; n_min = ceil(4.9019…) = 5.
W: Tmin 35, Tmax 45, βVoc -0.3, βVmp -0.4 → 50 · 0.97 = 48.50, 40 · 0.92 = 36.80; floor(20.6185…) = 20,
ceil(5.4347…) = 6. C: Tmin -20, Tmax 0 → 50 · 1.135 = 56.75, 40 · 1.1 = 44.00; floor(17.6211…) = 17,
ceil(4.5454…) = 5.

## negative-zero-input
decimals 2. βVoc -0.3, Tmin `-0` → 1 + 0.003 · 25 = 1.075 → 53.75; βVmp `-0`, Tmax `-0.0` → 40.00.
floor(1000 / 53.75) = floor(18.6046…) = 18; ceil(200 / 40) = 5.

## equal-decimal-forms
decimals 2. `049.50`, `41.70`, `-0.270`, `-0.3500`, `-10.0`, `070`, `01000`, `200.00000000` = sözleşme
örneğindeki S1: 49.5 · 1.0945 = 54.17775 → tam yarı → 54.18; 41.7 · 0.8425 = 35.13225 → 35.13;
floor(18.4577…) = 18; ceil(5.6927…) = 6.

## exact-column-names
Aynı vektör unchecked-columns ucunu da kapsar.
columns [Voc_max, voc, " ", vmp, bvoc, bvmp, tmin, tmax, vinv, N_MAX]; vmppt sütunu `" "`. `Voc_max` (`abc`) ve
`N_MAX` (boş) denetlenmez. 50, 40, katsayı 0, Vinv 1000, Vmppt 200 → 50.00, 40.00, 20, 5.

## rounds-to-zero
decimals 0. Voc 0.4 → `0`, Vmp 0.3 → `0`; n_max = floor(1 / 0.4) = 2; n_min = ceil(0.5 / 0.3) = 2.

## blank-skips-digit-check
decimals 2. Voc 0.1, βVoc 0 → 0.10; Vmp 0.05, βVmp -1, Tmax 124.99999999 → 0.05 · 0.0000000001 =
0.000000000005 → 0.00. Vinv N → n_max = floor(N / 0.1) = 10N (33 basamak); Vmppt 10^25 → n_min = 10^25 /
0.000000000005 = 2 · 10^36 (37 basamak) > n_max → ikisi `""`; boş hücrede basamak denetimi yok → geçerli.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C = ["id", "voc", "vmp", "bvoc", "bvmp", "tmin", "tmax", "vinv", "vmppt"]
CO = C + ["voc_max", "vmp_min", "n_max", "n_min"]
ALAN = ["voc", "vmp", "bvoc", "bvmp", "tmin", "tmax", "vinv", "vmppt"]


def S(tablo, ondalik, **ad):
    adlar = dict(zip(ALAN, ALAN), **ad)
    return {"table": tablo, "voc_column": adlar["voc"], "vmp_column": adlar["vmp"],
            "beta_voc_column": adlar["bvoc"], "beta_vmp_column": adlar["bvmp"], "t_min_column": adlar["tmin"],
            "t_max_column": adlar["tmax"], "inverter_max_voltage_column": adlar["vinv"],
            "mppt_min_voltage_column": adlar["vmppt"], "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
INV = "sozlesme"
N = "9" * 32


def V(id_, case, covers, oracle, satirlar, ondalik, sonuclar=None):
    v = {"id": id_, "case": case, "covers": covers, "oracle": oracle, "input": S(T(C, satirlar), ondalik)}
    if sonuclar is not None:
        v["expected"] = SONUC(CO, EK(satirlar, sonuclar))
    return v


def SAT(id_, voc="50", vmp="40", bvoc="0", bvmp="0", tmin="25", tmax="25", vinv="1000", vmppt="200"):
    return [id_, voc, vmp, bvoc, bvmp, tmin, tmax, vinv, vmppt]


TIP = [["R1", "37.8", "31.4", "-0.29", "-0.37", "-15", "65", "1100", "180"],
       ["R2", "45.6", "38.2", "-0.25", "-0.3", "-20", "75", "600", "150"],
       ["R3", "22.5", "18.6", "-0.33", "-0.42", "-5", "55", "150", "60"]]
MOD = dict(voc="40", vmp="33", bvoc="-0.3", bvmp="-0.4", tmin="-10", tmax="60")
UYGUNSUZ = [SAT("A", vinv="40", vmppt="20", **MOD), SAT("B", vinv="500", vmppt="450", **MOD),
            SAT("C", **MOD)]
SEKIZ = [TIP[0], ["D", "41.375", "34.65", "-0.2731", "-0.3612", "-7.35", "61.25", "1000", "250"]]
TAM = [SAT("E1"), SAT("E2", vinv="999.99999999", vmppt="200.00000001"),
       SAT("E3", voc="48", bvoc="-0.25", tmin="-15", bvmp="-0.4", tmax="50", vinv="1056", vmppt="216"),
       SAT("E4", voc="48", bvoc="-0.25", tmin="-15", bvmp="-0.4", tmax="50", vinv="1055.99999999",
           vmppt="216.00000001")]
UYGUN = [SAT("F1", vinv="50", vmppt="30"), SAT("F2", vinv="49.99999999", vmppt="30"),
         SAT("F3", vinv="500", vmppt="400"), SAT("F4", vinv="500", vmppt="400.00000001")]
ALT = [SAT("L1", vmp="49.99999999"), SAT("L2", voc="1", vmp="0.00000001", vmppt="0.00000001"),
       SAT("L3", bvoc="-0.3", bvmp="-0.4", tmin="10", tmax="10"), SAT("L4", vmppt="999.99999999")]
KUCUK = [SAT("Z1", bvoc="1", tmin="-74.99999999", vinv="1", vmppt="0.5"),
         SAT("Z2", bvmp="-1", tmax="124.99999999", vmppt="0.00000001")]
BUYUK = [SAT("I1", voc=N, vmp="1", vinv=N, vmppt="1"), SAT("I2", voc="1", vmp="0.5", vinv=N, vmppt="1")]
YARI = [SAT("H1", bvoc="-0.3", tmin="15", vmp="45", bvmp="-0.4", tmax="50"), SAT("H2", voc="42.5", vmp="36.5")]
FORMUL = [SAT("P", bvoc="0.1", tmin="-15", bvmp="0.05", tmax="65"),
          SAT("W", bvoc="-0.3", tmin="35", bvmp="-0.4", tmax="45"),
          SAT("C", bvoc="-0.3", tmin="-20", bvmp="-0.4", tmax="0")]
AD_S = ["Voc_max", "voc", " ", "vmp", "bvoc", "bvmp", "tmin", "tmax", "vinv", "N_MAX"]
AD_R = [["abc", "50", "200", "40", "0", "0", "25", "25", "1000", ""]]
BIR = [SAT("S")]
VEKTORLER = [
    V("feasible-string", "typical", ["feasible-string"], "feasible-string", TIP, 2,
      [["42.18", "26.75", "26", "7"], ["50.73", "32.47", "11", "5"], ["24.73", "16.26", "6", "4"]]),
    V("no-feasible-string", "typical", ["feasibility-limits", "no-feasible-string"], "no-feasible-string", UYGUNSUZ,
      2, [["44.20", "28.38", "", ""], ["44.20", "28.38", "", ""], ["44.20", "28.38", "22", "8"]]),
    # sınırlar
    V("decimals-eight", "boundary", ["decimals-range", "fraction-digits-max"], "decimals-range", SEKIZ, 8,
      [["42.18480000", "26.75280000", "26", "7"], ["45.03039229", "30.11310225", "22", "9"]]),
    V("decimals-nine", "invalid", ["decimals-range"], INV, BIR, 9),
    V("decimals-negative", "invalid", ["decimals-range"], INV, BIR, -1),
    V("decimals-nine-no-rows", "invalid", ["decimals-range", "no-rows"], INV, [], 9),
    V("exact-quotient", "boundary", ["exact-quotient", "fraction-digits-max"], "exact-quotient", TAM, 2,
      [["50.00", "40.00", "20", "5"], ["50.00", "40.00", "19", "6"], ["52.80", "36.00", "20", "6"],
       ["52.80", "36.00", "19", "7"]]),
    V("feasibility-limits", "boundary", ["feasibility-limits"], "feasibility-limits", UYGUN, 2,
      [["50.00", "40.00", "1", "1"], ["50.00", "40.00", "", ""], ["50.00", "40.00", "10", "10"],
       ["50.00", "40.00", "", ""]]),
    V("strict-order-limits", "boundary",
      ["fraction-digits-max", "inverter-voltage-order", "temperature-order", "vmp-below-voc"],
      "vmp-below-voc", ALT, 2,
      [["50.00", "50.00", "20", "5"], ["1.00", "0.00", "1000", "1"], ["52.25", "42.40", "19", "5"],
       ["50.00", "40.00", "", ""]]),
    V("vmp-equals-voc", "invalid", ["vmp-below-voc"], INV, [SAT("S"), SAT("X", vmp="50")], 2),
    V("vmp-zero", "invalid", ["vmp-below-voc"], INV, [SAT("X", vmp="0")], 2),
    V("tmin-above-tmax", "invalid", ["temperature-order"], INV,
      [SAT("S"), SAT("X", bvoc="-0.3", bvmp="-0.4", tmin="10.00000001", tmax="10")], 2),
    V("vmppt-equals-vinv", "invalid", ["inverter-voltage-order"], INV, [SAT("X", vmppt="1000")], 2),
    V("derated-voltage-tiny", "boundary", ["derated-voltage-positive"], "derated-voltage-positive", KUCUK, 2,
      [["0.00", "40.00", "200000000", "1"], ["50.00", "0.00", "20", "3"]]),
    V("voc-max-zero", "invalid", ["derated-voltage-positive"], INV,
      [SAT("X", bvoc="1", tmin="-75", vinv="1", vmppt="0.5")], 2),
    V("vmp-min-zero", "invalid", ["derated-voltage-positive"], INV, [SAT("X", bvmp="-1", tmax="125")], 2),
    V("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max", BUYUK, 0,
      [[N, "1", "1", "1"], ["1", "1", N, "2"]]),
    V("voltage-digits-over", "invalid", ["integer-digits-max"], INV,
      [SAT("X", voc=N, vmp="1", bvoc="-1", tmin="15", vinv=N, vmppt="1")], 0),
    V("voltage-digits-over-by-rounding", "invalid", ["integer-digits-max"], INV,
      [SAT("X", voc=N + ".5", vmp="1", vinv=N, vmppt="1")], 0),
    V("n-max-digits-over", "invalid", ["integer-digits-max"], INV,
      [SAT("X", voc="0.1", vmp="0.05", vinv=N, vmppt="1")], 0),
    V("fraction-digits-over", "invalid", ["fraction-digits-max"], INV, [SAT("X", bvoc="-0.270000001")], 2),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": S(T(C, []), 2), "expected": SONUC(CO, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": INV,
     "input": S(T(C, []), 2, vmppt="vmppt2")},
    # uçlar
    V("half-up-tie", "edge", ["decimals-range", "half-up-tie"], "half-up-tie", YARI, 0,
      [["52", "41", "19", "5"], ["43", "37", "23", "6"]]),
    V("not-from-rounded-voltage", "edge", ["not-from-rounded-voltage"], "not-from-rounded-voltage",
      [SAT("X1", voc="50.004", vmp="39.996")], 0, [["50", "40", "19", "6"]]),
    V("formula-as-written", "edge", ["formula-as-written"], "formula-as-written", FORMUL, 2,
      [["48.00", "40.80", "20", "5"], ["48.50", "36.80", "20", "6"], ["56.75", "44.00", "17", "5"]]),
    V("negative-zero-input", "edge", ["negative-zero-input"], "negative-zero-input",
      [SAT("NZ", bvoc="-0.3", bvmp="-0", tmin="-0", tmax="-0.0")], 2, [["53.75", "40.00", "18", "5"]]),
    V("equal-decimal-forms", "edge", ["equal-decimal-forms", "half-up-tie"], "equal-decimal-forms",
      [["EQ", "049.50", "41.70", "-0.270", "-0.3500", "-10.0", "070", "01000", "200.00000000"]], 2,
      [["54.18", "35.13", "18", "6"]]),
    {"id": "exact-column-names", "case": "edge", "covers": ["exact-column-names", "unchecked-columns"],
     "oracle": "exact-column-names",
     "input": S(T(AD_S, AD_R), 2, vmppt=" "),
     "expected": SONUC(AD_S + ["voc_max", "vmp_min", "n_max", "n_min"],
                       [AD_R[0] + ["50.00", "40.00", "20", "5"]])},
    V("rounds-to-zero", "edge", ["rounds-to-zero"], "rounds-to-zero",
      [SAT("RZ", voc="0.4", vmp="0.3", vinv="1", vmppt="0.5")], 0, [["0", "0", "2", "2"]]),
    V("blank-skips-digit-check", "edge", ["blank-skips-digit-check"], "blank-skips-digit-check",
      [SAT("BL", voc="0.1", vmp="0.05", bvmp="-1", tmax="124.99999999", vinv=N, vmppt="1" + "0" * 25)], 2,
      [["0.10", "0.00", "", ""]]),
    # önkoşullar ve şema
    {"id": "same-column-twice", "case": "invalid", "oracle": INV, "input": S(T(C, BIR), 2, bvmp="bvoc")},
    {"id": "new-column-collision", "case": "invalid", "oracle": INV,
     "input": S(T(C + ["n_max"], [SAT("S") + ["x"]]), 2)},
    {"id": "row-width", "case": "invalid", "oracle": INV, "input": S(T(C, [SAT("S"), SAT("S")[:8]]), 2)},
    {"id": "number-cell", "case": "invalid", "oracle": INV, "input": S(T(C, [SAT("S", vinv=1000)]), 2)},
    V("empty-cell", "invalid", [], INV, [SAT("S"), SAT("X", tmax="")], 2),
    {"id": "decimals-string", "case": "invalid", "oracle": INV, "input": S(T(C, BIR), "2")},
    {"id": "missing-field", "case": "invalid", "oracle": INV,
     "input": {k: v for k, v in S(T(C, BIR), 2).items() if k != "t_max_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": INV, "input": {**S(T(C, []), 2), "parallel_strings": 2}},
]
