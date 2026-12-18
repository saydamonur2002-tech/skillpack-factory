from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "chain-ladder"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute volume-weighted chain-ladder development factors from a long-format cumulative triangle and "
            "return one row per origin with latest value, cumulative factor, ultimate and reserve, exactly.")
GOVDE = (
    "Uzun biçimli kümülatif gelişim üçgeninden hacim ağırlıklı gelişim faktörlerini hesaplar ve her köken dönemi "
    "için kümülatif faktörü, nihai hasar tahminini ve rezervi (nihai − son değer) köken başına bir satırlık yeni "
    "tablo olarak döndürür. Aktüer görüşü, rezerv yeterlilik raporu, yasal karşılık hesabı ya da hukuki görüş "
    "değildir; yalnız verilen üçgen ve kuyruk faktörüyle aritmetik yapar.\n\n"
    "Girdi: `table`, `origin_column`, `dev_column`, `value_column`, `tail_factor` (ondalık metin), "
    "`latest_dev_column`, `latest_column`, `cdf_column`, `ultimate_column`, `reserve_column`, `decimals` (0–8 "
    "JSON tam sayısı), `factor_decimals` (1–10 JSON tam sayısı); hepsi zorunlu, başka alan ve `null` yok. "
    "`tail_factor` JSON dizgisidir, ondalık metin desenine uyar ve değeri ≥ 1'dir (`\"1\"` kuyruk yok). İstek "
    "alanları satır olmasa da doğrulanır.\n\n"
    "- Adlar boş olmayan dizgidir, kırpılmaz, harf duyarlıdır, birebir eşleşir. Üç girdi sütunu tabloda bulunur "
    "ve birbirinden farklıdır. Altı çıkış adı (`origin_column` ve beş yeni ad) birbirinden farklıdır; yeni adların "
    "girdi tablosunda bulunması sorun değildir.\n"
    "- Bir satır = bir (köken, gelişim) çifti ve kümülatif tutar. Köken hücresi boş olmayan metin etikettir, "
    "kırpılmaz, birebir ayırt edilir, sıralanmaz. Gelişim hücresi `^[1-9][0-9]?$`, değer 1–50. Tutar hücresi "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, değer ≥ 0 (`-0` sıfırdır); dönemden döneme azalabilir. Yinelenen (köken, "
    "gelişim) çifti geçersizdir. Her kökenin gelişim değerleri tam {1, …, m} kümesidir; satır sırası serbest, "
    "üçgen şekli zorunlu değil. Adı geçmeyen sütunlar denetlenmez ve çıkışa alınmaz.\n"
    "- Hesap kesin kesirle: n = en büyük m; k = 1…n−1 için f_k = Σ C(i,k+1) / Σ C(i,k), toplamlar m_i ≥ k+1 olan "
    "kökenler üzerinden; payda 0 ise girdi geçersiz. cdf_i = f_(m_i) × … × f_(n−1) × tail_factor (m_i = n ise "
    "tail_factor). Nihai = son tutar × cdf; rezerv = nihai − son tutar; ara değerler yuvarlanmaz.\n"
    "- Çıkış sütunları: `origin_column`, `latest_dev_column` (m, tam sayı metni), `latest_column`, `cdf_column`, "
    "`ultimate_column`, `reserve_column`. Satırlar kökenlerin girdide ilk göründüğü sırayla, köken hücresi aynen. "
    "Son tutar, nihai ve rezerv `decimals`, cdf `factor_decimals` basamağına kesin değerden tek adımda `half_up` "
    "(tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar basamakla yazılır (0 ise nokta yok); `-0` yazılmaz. "
    "Yazılan bir değerin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. Satırsız tablo: altı sütun adı, "
    "`rows` boş.\n\n"
    "Kurala uymayan tek bir alan ya da hücre bütün girdiyi INVALID_INPUT yapar. Kapsam dışı: Bornhuetter-Ferguson, "
    "Mack standart hatası, enflasyon ve kur ayarı, artımlı veri, başka faktör tanımları, faktör seçimi, kuyruk "
    "tahmini, iskonto.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "origin_column", "dev_column", "value_column", "tail_factor", "latest_dev_column",
                 "latest_column", "cdf_column", "ultimate_column", "reserve_column", "decimals", "factor_decimals"],
    "description": "Uzun biçimli kümülatif üçgen tablosu, köken, gelişim ve tutar sütunları, kuyruk faktörü, beş "
                   "yeni sütun adı ve iki kesir basamağı.",
    "properties": {
        "table": TABLO, "origin_column": SUTUN_ADI, "dev_column": SUTUN_ADI, "value_column": SUTUN_ADI,
        "tail_factor": _ONDALIK,
        "latest_dev_column": SUTUN_ADI, "latest_column": SUTUN_ADI, "cdf_column": SUTUN_ADI,
        "ultimate_column": SUTUN_ADI, "reserve_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "factor_decimals": {"type": "integer", "minimum": 1, "maximum": 10},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["irregular-shape", "standard-triangle", "tail-factor"]
SINIRLAR = ["contiguous-dev", "decimals-range", "dev-range", "factor-decimals-range", "fraction-digits-max",
            "integer-digits-max", "no-rows", "single-period", "tail-factor-min", "value-min", "zero-denominator"]
UCLAR = ["equal-decimal-forms", "exact-names", "exact-origins", "factor-below-one", "first-appearance-order",
         "half-up-tie", "independent-rounding", "negative-zero", "output-names-reuse", "unnamed-columns",
         "zero-factor"]
KAPSAM = {
    "standard-triangle": "Dört kökenli üçgen, kuyruk yok (sözleşme Örnek 1).",
    "tail-factor": "Kuyruk faktörü 1.02 ve 1.05: her cdf'ye çarpan olarak girer; n = m kökenlerde cdf = kuyruk.",
    "irregular-shape": "Üçgen olmayan şekil: m değerleri karışık sırada, birden çok köken aynı m'ye sahip.",
    "single-period": "n = 1: faktör yok, her kökende cdf = tail_factor.",
    "tail-factor-min": "`\"1.0\"` ve `\"1.00000001\"` geçerli; `\"0.99999999\"` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "factor-decimals-range": "`factor_decimals` 1 ve 10 (cdf 10 kesir basamağı) geçerli; 0 ve 11 INVALID_INPUT.",
    "dev-range": "Gelişim 1–50 geçerli (50 dönemli köken); 0 ve 51 INVALID_INPUT.",
    "contiguous-dev": "Her kökende tam {1, …, m}; ara (1 ve 3 var, 2 yok) INVALID_INPUT.",
    "value-min": "Tutar `0` ve `-0` geçerli; `-0.00000001` INVALID_INPUT.",
    "zero-denominator": "Payda 0.00000001 geçerli (f = 10^8); payda 0 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı cdf, nihai ve rezerv geçerli; nihai, son tutar (yuvarlamayla) ya da "
                          "cdf 10^32 olunca INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı tutarlar kesin işlenir; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı sütun adı, `rows` boş (sözleşme Örnek 3); JSON sayısı kuyruk satırsız da "
               "INVALID_INPUT.",
    "half-up-tie": "Son tutar, cdf, nihai ve rezervde tam yarı sıfırdan uzağa: 0.05 → 0.1, 1.125 → 1.13, "
                   "-2.025 → -2.03.",
    "factor-below-one": "Azalan kümülatif tutar: f = 0.8, cdf < 1, negatif rezerv.",
    "zero-factor": "f = 0: sonraki dönem tutarları sıfır; cdf 0, nihai 0, rezerv = − son tutar.",
    "negative-zero": "`-0` ve `-0.0` tutar `0` yazılır; sıfıra yuvarlanan negatif rezerv (-0.004) `0.00` yazılır.",
    "independent-rounding": "Rezerv kesin değerden yuvarlanır: yuvarlanmış nihai − yuvarlanmış son tutar farklı "
                            "olabilir (2 − 2 ≠ 1).",
    "exact-names": "Sütun adları harf duyarlı (`Koken` ≠ `koken`), yalnız boşluktan oluşan ad (`\" \"`) geçerli.",
    "exact-origins": "`2021`, `2021 ` ve `\" \"` ayrı kökenlerdir; `a` ile `A` ayrıdır.",
    "output-names-reuse": "Yeni adlar girdi tablosundaki adları (tutar, gelişim, adı geçmeyen sütun) yeniden "
                          "kullanabilir.",
    "unnamed-columns": "Adı geçmeyen sütunların hücreleri (boş, kural dışı) denetlenmez ve çıkışa alınmaz.",
    "first-appearance-order": "Çıkış satırları kökenlerin girdide ilk göründüğü sırayla; etiketler sıralanmaz.",
    "equal-decimal-forms": "`0100`, `0110.0`, `05.50`, `-0.0` tutarları ve `01.020` kuyruğu sayısal değeriyle "
                           "işlenir.",
}
ORNEK_GECERLI = "standard-triangle"
ORNEK_GECERSIZ = "dev-gap"
OGRETI = ("Her k için gelişim faktörü, k+1 dönemine ulaşmış kökenlerin k+1 dönemi toplamının aynı kökenlerin k "
          "dönemi toplamına oranıdır. Bir kökenin kümülatif faktörü, son döneminden n−1'e kadarki faktörlerin ve "
          "kuyruk faktörünün çarpımıdır. Nihai = son tutar × cdf; rezerv = nihai − son tutar. Bütün hesap kesin "
          "kesirle yapılır, ara değerler yuvarlanmaz; son tutar, cdf, nihai ve rezerv yalnız sonda bağımsız olarak "
          "`half_up` ile yuvarlanır. Tek bir kural dışı hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Chain-ladder (zincir merdiven) yönteminin kamuya açık genel tanımı; hacim ağırlıklı faktör ve nihai "
          "tanımı için Mack, T. (1993), ASTIN Bulletin 23(2) (yalnız faktör ve nihai tanımı). Beklenen sonuçlar "
          "beceri koşusundan önce elle kesir aritmetiğiyle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin üç örneği yeniden "
          "hesaplanarak vektör yapıldı. Ortak `fabrika/tablo.py` gömülü.")

N31 = "9" * 31
N32 = "9" * 32
E23 = "1" + "0" * 23
E24 = "1" + "0" * 24
E31 = "1" + "0" * 31

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. n = en büyük son gelişim; k = 1…n−1 için f_k = Σ C(i,k+1) / Σ C(i,k) (k+1'e ulaşan kökenler);
cdf_i = f_(m_i) × … × f_(n−1) × kuyruk; U = son × cdf; R = U − son. Kesin kesirle; son tutar, U ve R `decimals`,
cdf `factor_decimals` basamağına kesin değerden `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır. Çıkış sütunları:
köken, m, son, cdf, U, R; satırlar kökenlerin ilk görünme sırasıyla.

Notlar:
- `decimals` ya da `factor_decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile
  yazıldığından `2.0` `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı.
- Sözleşmede sessiz olduğu için sınanmayanlar: hata önceliği (hepsi aynı INVALID_INPUT); hiçbir kökenin cdf'sinde
  kullanılmayan bir f_k'nin paydasının 0 olması (ör. bütün kökenler m = n); `tail_factor` için üst sınır.
- `N31` = 31 dokuz, `N32` = 32 dokuz; `E23` = 10^23, `E24` = 10^24, `E31` = 10^31.

## standard-triangle
Sözleşme Örnek 1 yeniden hesaplandı. f_1 = 4800/3300 = 16/11; f_2 = 3900/3200 = 39/32; f_3 = 1872/1800 = 26/25.
2021 m 4: cdf 1 → `1.000000`, U 1872, R 0. 2022 m 3: cdf 26/25 = 1.04, U 2100 × 1.04 = 2184, R 84.
2023 m 2: cdf 39/32 × 26/25 = 1014/800 = 1.2675, U 1600 × 1.2675 = 2028, R 428.
2024 m 1: cdf 16/11 × 1.2675 = 20.28/11 = 1.843636…(36) → `1.843636`; U 1300 × 20.28 / 11 = 26364/11 =
2396.7272… → `2396.73`; R 1096.7272… → `1096.73`. `not` sütunu çıkışta yok.

## tail-factor
Sözleşme Örnek 2 yeniden hesaplandı. f_1 = (90 + 196)/(100 + 200) = 143/150; f_2 = 96.4/90 = 241/225. Kuyruk 1.02.
Y m 2: cdf 241/225 × 1.02 = 1.0925333… → `1.0925`; U 196 × 1.0925333… = 214.1365… → `214`; R 18.1365… → `18`.
X m 3: cdf 1.02 → `1.0200`; son 96.4 → `96`; U 98.328 → `98`; R 1.928 → `2`.
Z m 1: cdf 143/150 × 241/225 × 1.02 = 1.0415484… → `1.0415`; son 200.4 → `200`; U 200.4 × 1.0415484… =
208.7263… → `209`; R 8.3263… → `8` (209 − 200 = 9 değil). Kökenler ilk görünme sırasıyla Y, X, Z.

## irregular-shape
Kuyruk `1.0`, decimals 2, factor_decimals 4. Kökenler ilk görünme sırası B, D, A, E, C; m: B 4, D 1, A 2, E 4, C 2.
f_1 (A, B, C, E) = (150 + 260 + 390 + 500)/(100 + 200 + 300 + 400) = 1300/1000 = 1.3.
f_2 (B, E) = (312 + 600)/(260 + 500) = 912/760 = 1.2. f_3 (B, E) = (327.6 + 630)/(312 + 600) = 957.6/912 = 1.05.
B: cdf 1, U 327.6, R 0. D: cdf 1.3 × 1.2 × 1.05 = 1.638, U 50 × 1.638 = 81.9, R 31.9. A: cdf 1.2 × 1.05 = 1.26,
U 189, R 39. E: cdf 1, U 630, R 0. C: cdf 1.26, U 390 × 1.26 = 491.4, R 101.4. `not` sütunu denetlenmez.

## single-period
n = 1, kuyruk 1.05, decimals 1, factor_decimals 3. P 100: cdf `1.050`, U 105 → `105.0`, R `5.0`.
Q 33.33: son → `33.3`; U 33.33 × 1.05 = 34.9965 → `35.0`; R 1.6665 → `1.7`.

## decimals-eight
Örnek 1, decimals 8, factor_decimals 10. 2021: `1872.00000000`, cdf `1.0000000000`, R `0.00000000`.
2022: cdf `1.0400000000`, U `2184.00000000`, R `84.00000000`. 2023: cdf `1.2675000000`, U `2028.00000000`,
R `428.00000000`. 2024: cdf 20.28/11 = 1.84363636|3636… → `1.8436363636`; U 26364/11 = 2396.72727272|7272… →
9. basamak 7 → `2396.72727273`; R 12064/11 = 1096.72727272|72… → `1096.72727273`. cdf 10 kesir basamağı taşır.

## decimals-zero-fd-one
Örnek 1, decimals 0, factor_decimals 1. cdf: 1 → `1.0`; 1.04 → `1.0`; 1.2675 → `1.3`; 1.8436… → `1.8`.
Son: 1872, 2100, 1600, 1300. U: 1872, 2184, 2028, 2396.727… → `2397`. R: 0, 84, 428, 1096.727… → `1097`.

## tail-just-above
n = 1, kuyruk 1.00000001, decimals 0, factor_decimals 8. A 100000000: cdf `1.00000001`, U 100000001, R 1.

## dev-fifty
A: gelişim 1–50, 1–49 tutar 10, 50. dönem 11. B: yalnız 1, tutar 7. n = 50. f_1…f_48 = 10/10 = 1 (yalnız A
ulaşır), f_49 = 11/10 = 1.1. decimals 1, factor_decimals 2, kuyruk 1.
A m 50: cdf `1.00`, son `11.0`, U `11.0`, R `0.0`. B m 1: cdf 1.1 → `1.10`, U 7.7, R 0.7.

## tiny-denominator
A: 1 → 0.00000001, 2 → 1; B: 1 → 5. f_1 = 1/0.00000001 = 10^8. decimals 0, factor_decimals 1, kuyruk 1.
A m 2: son C(A,2) = 1 → `1`, cdf `1.0`, U `1`, R `0` (1. dönemin 0.00000001'i yalnız paydadadır). B m 1: cdf `100000000.0`, U 500000000, R 499999995.

## integer-digits-max
A: 1 → 0.00000001, 2 → E23; B: 1 → 0; C: 1 → 9.99999999. f_1 = 10^23 / 10^-8 = 10^31. decimals 0,
factor_decimals 1, kuyruk 1. A m 2: son E23, cdf `1.0`, U E23, R `0`.
B m 1: son `0`, cdf 10^31 → `10000000000000000000000000000000.0` (32 tam basamak), U `0`, R `0`.
C m 1: son 9.99999999 → `10`; U 9.99999999 × 10^31 = 99999999900000000000000000000000 (32 basamak);
R = U − 9.99999999 = 99999999899999999999999999999990.00000001 → `99999999899999999999999999999990`.
Dışı (INVALID_INPUT): `integer-digits-over` C: 10 → U 10^32 (33 basamak); `integer-digits-over-latest` son
N32.5, decimals 0 → 10^32; `integer-digits-over-cdf` A 2 → E24, f_1 = 10^32 → B cdf 10^32 (U 0 olsa da).

## fraction-digits-max
A: 1 → 0.00000003, 2 → 0.00000004; B: 1 → 0.00000001. f_1 = 4/3. decimals 8, factor_decimals 8, kuyruk 1.
A m 2: `0.00000004`, cdf `1.00000000`, U `0.00000004`, R `0.00000000`.
B m 1: cdf 1.33333333|3 → `1.33333333`; U 0.0000000133… → `0.00000001`; R 0.0000000033… → `0.00000000`.

## no-rows
Sözleşme Örnek 3: Örnek 1 isteği `rows` boş → altı sütun adı, `rows` boş.

## half-up-tie
n = 1, kuyruk 1.125, decimals 1, factor_decimals 2. cdf 1.125 → tam yarı → `1.13`.
A 2: son `2.0`; U 2.25 → `2.3`; R 0.25 → `0.3`. B 0.05: son tam yarı → `0.1`; U 0.05625 → `0.1`; R 0.00625 → `0.0`.

## factor-below-one
A: 100, 80; B: 300, 240; C: 1 → 10.125; D: 1 → 0.02. f_1 = 320/400 = 0.8. decimals 2, factor_decimals 3, kuyruk 1.
A m 2: cdf `1.000`, U 80, R 0. B m 2: U 240, R 0. C m 1: son 10.125 → tam yarı → `10.13`; cdf `0.800`;
U 8.1 → `8.10`; R −2.025 → tam yarı, sıfırdan uzağa → `-2.03`. D m 1: son `0.02`; U 0.016 → `0.02`;
R −0.004 → `0.00` (`-0.00` değil).

## zero-factor
A: 1 → 50, 2 → `-0`; B: 1 → 20. f_1 = 0/50 = 0. Kuyruk 1.5, decimals 1, factor_decimals 2.
A m 2: son 0 → `0.0`, cdf `1.50`, U 0, R 0. B m 1: cdf 0 × 1.5 = 0 → `0.00`, U `0.0`, R −20 → `-20.0`.

## independent-rounding
n = 1, kuyruk 1.5, decimals 0, factor_decimals 1. X 1.6: son → `2`; U 2.4 → `2`; R 0.8 → `1` (2 − 2 = 0 değil).

## exact-names
Sütunlar `Koken`, `koken`, `" "`, `v`, `not`; köken `koken`, gelişim `" "`, tutar `v`. `Koken` sütununda boş hücre
denetlenmez. Yeni adlar: m `Koken`, son `v`, cdf `not`, nihai `" "`, rezerv `"  "` (iki boşluk); altısı farklı.
a: 10, 12; A: 1 → 20. f_1 = 12/10 = 1.2. decimals 0, factor_decimals 1, kuyruk 1.
a m 2: `12`, `1.0`, `12`, `0`. A m 1: `20`, `1.2`, U 24, R 4.

## exact-origins
`2021`: 100, 110; `" "`: 50, 60; `2021 `: 1 → 200. f_1 = (110 + 60)/(100 + 50) = 17/15. decimals 2,
factor_decimals 4, kuyruk 1. Sıra 2021, `" "`, `2021 `.
2021 m 2: `110.00`, `1.0000`, `110.00`, `0.00`. `" "` m 2: `60.00`, `1.0000`, `60.00`, `0.00`.
`2021 ` m 1: cdf 1.13333… → `1.1333`; U 200 × 17/15 = 226.666… → `226.67`; R 26.666… → `26.67`.

## equal-decimal-forms
A: 1 → `0100`, 2 → `0110.0`; B: 1 → `05.50`; C: 1 → `-0.0`. Kuyruk `01.020` = 1.02. f_1 = 110/100 = 1.1.
decimals 2, factor_decimals 3. A m 2: son `110.00`, cdf `1.020`, U 112.2, R 2.2.
B m 1: cdf 1.1 × 1.02 = 1.122, U 5.5 × 1.122 = 6.171 → `6.17`, R 0.671 → `0.67`.
C m 1: son 0 → `0.00`, cdf `1.122`, U `0.00`, R `0.00`. Hücreler sayısal değeriyle işlenir.
"""

NAMES = {"latest_dev_column": "m", "latest_column": "son", "cdf_column": "cdf", "ultimate_column": "nihai",
         "reserve_column": "rezerv"}
SC = ["k", "m", "son", "cdf", "nihai", "rezerv"]


def B(rows, tail="1", dec=2, fdec=4, cols=("k", "d", "v"), o="k", d="d", v="v", **ad):
    return {"table": {"columns": list(cols), "rows": rows}, "origin_column": o, "dev_column": d, "value_column": v,
            "tail_factor": tail, **{**NAMES, **ad}, "decimals": dec, "factor_decimals": fdec}


SONUC = lambda sutunlar, satirlar: {"table": {"columns": sutunlar, "rows": satirlar}}  # noqa: E731
TEMEL = [["A", "1", "100"], ["A", "2", "110"], ["B", "1", "200"]]

ORNEK1_SATIR = [["2021", "1", "1000", "x"], ["2021", "2", "1500", ""], ["2021", "3", "1800", ""],
                ["2021", "4", "1872", ""], ["2022", "1", "1200", ""], ["2022", "2", "1700", ""],
                ["2022", "3", "2100", ""], ["2023", "1", "1100", ""], ["2023", "2", "1600", ""],
                ["2024", "1", "1300", "y"]]


def ORNEK1(rows=ORNEK1_SATIR, dec=2, fdec=6):
    return {"table": {"columns": ["kaza_yili", "gelisim", "kumulatif", "not"], "rows": rows},
            "origin_column": "kaza_yili", "dev_column": "gelisim", "value_column": "kumulatif", "tail_factor": "1",
            "latest_dev_column": "son_gelisim", "latest_column": "son_tutar", "cdf_column": "kum_faktor",
            "ultimate_column": "nihai", "reserve_column": "rezerv", "decimals": dec, "factor_decimals": fdec}


O1C = ["kaza_yili", "son_gelisim", "son_tutar", "kum_faktor", "nihai", "rezerv"]
DUZENSIZ = [["B", "1", "200", ""], ["D", "1", "50", "?"], ["A", "1", "100", ""], ["B", "2", "260", ""],
            ["E", "1", "400", ""], ["B", "3", "312", ""], ["C", "2", "390", "x"], ["E", "4", "630", ""],
            ["A", "2", "150", ""], ["E", "2", "500", ""], ["B", "4", "327.6", ""], ["C", "1", "300", ""],
            ["E", "3", "600", ""]]
ELLI = [["A", "1", "10"], ["B", "1", "7"]] + [["A", str(k), "10"] for k in range(2, 50)] + [["A", "50", "11"]]
ELLI_BIR = [["A", str(k), "10"] for k in range(1, 52)]

VEKTORLER = [
    {"id": "standard-triangle", "case": "typical", "covers": ["standard-triangle", "unnamed-columns"],
     "oracle": "standard-triangle", "input": ORNEK1(),
     "expected": SONUC(O1C, [["2021", "4", "1872.00", "1.000000", "1872.00", "0.00"],
                             ["2022", "3", "2100.00", "1.040000", "2184.00", "84.00"],
                             ["2023", "2", "1600.00", "1.267500", "2028.00", "428.00"],
                             ["2024", "1", "1300.00", "1.843636", "2396.73", "1096.73"]])},
    {"id": "tail-factor", "case": "typical",
     "covers": ["decimals-range", "first-appearance-order", "independent-rounding", "output-names-reuse",
                "tail-factor"], "oracle": "tail-factor",
     "input": {"table": {"columns": ["koken", "d", "c"],
                         "rows": [["Y", "2", "196"], ["X", "1", "100"], ["Z", "1", "200.4"], ["X", "3", "96.4"],
                                  ["Y", "1", "200"], ["X", "2", "90"]]},
               "origin_column": "koken", "dev_column": "d", "value_column": "c", "tail_factor": "1.02",
               "latest_dev_column": "m", "latest_column": "c", "cdf_column": "cdf", "ultimate_column": "nihai",
               "reserve_column": "rezerv", "decimals": 0, "factor_decimals": 4},
     "expected": SONUC(["koken", "m", "c", "cdf", "nihai", "rezerv"],
                       [["Y", "2", "196", "1.0925", "214", "18"], ["X", "3", "96", "1.0200", "98", "2"],
                        ["Z", "1", "200", "1.0415", "209", "8"]])},
    {"id": "irregular-shape", "case": "typical",
     "covers": ["first-appearance-order", "irregular-shape", "tail-factor-min", "unnamed-columns"],
     "oracle": "irregular-shape", "input": B(DUZENSIZ, "1.0", 2, 4, cols=("k", "d", "v", "not")),
     "expected": SONUC(SC, [["B", "4", "327.60", "1.0000", "327.60", "0.00"],
                            ["D", "1", "50.00", "1.6380", "81.90", "31.90"],
                            ["A", "2", "150.00", "1.2600", "189.00", "39.00"],
                            ["E", "4", "630.00", "1.0000", "630.00", "0.00"],
                            ["C", "2", "390.00", "1.2600", "491.40", "101.40"]])},
    # sınırlar
    {"id": "single-period", "case": "boundary", "covers": ["single-period", "tail-factor"],
     "oracle": "single-period", "input": B([["P", "1", "100"], ["Q", "1", "33.33"]], "1.05", 1, 3),
     "expected": SONUC(SC, [["P", "1", "100.0", "1.050", "105.0", "5.0"], ["Q", "1", "33.3", "1.050", "35.0", "1.7"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "factor-decimals-range"],
     "oracle": "decimals-eight", "input": ORNEK1(dec=8, fdec=10),
     "expected": SONUC(O1C, [["2021", "4", "1872.00000000", "1.0000000000", "1872.00000000", "0.00000000"],
                             ["2022", "3", "2100.00000000", "1.0400000000", "2184.00000000", "84.00000000"],
                             ["2023", "2", "1600.00000000", "1.2675000000", "2028.00000000", "428.00000000"],
                             ["2024", "1", "1300.00000000", "1.8436363636", "2396.72727273", "1096.72727273"]])},
    {"id": "decimals-zero-fd-one", "case": "boundary", "covers": ["decimals-range", "factor-decimals-range"],
     "oracle": "decimals-zero-fd-one", "input": ORNEK1(dec=0, fdec=1),
     "expected": SONUC(O1C, [["2021", "4", "1872", "1.0", "1872", "0"], ["2022", "3", "2100", "1.0", "2184", "84"],
                             ["2023", "2", "1600", "1.3", "2028", "428"],
                             ["2024", "1", "1300", "1.8", "2397", "1097"]])},
    {"id": "tail-just-above", "case": "boundary", "covers": ["single-period", "tail-factor-min"],
     "oracle": "tail-just-above", "input": B([["A", "1", "100000000"]], "1.00000001", 0, 8),
     "expected": SONUC(SC, [["A", "1", "100000000", "1.00000001", "100000001", "1"]])},
    {"id": "dev-fifty", "case": "boundary", "covers": ["contiguous-dev", "dev-range"], "oracle": "dev-fifty",
     "input": B(ELLI, "1", 1, 2),
     "expected": SONUC(SC, [["A", "50", "11.0", "1.00", "11.0", "0.0"], ["B", "1", "7.0", "1.10", "7.7", "0.7"]])},
    {"id": "tiny-denominator", "case": "boundary", "covers": ["zero-denominator"], "oracle": "tiny-denominator",
     "input": B([["A", "1", "0.00000001"], ["A", "2", "1"], ["B", "1", "5"]], "1", 0, 1),
     "expected": SONUC(SC, [["A", "2", "1", "1.0", "1", "0"],
                            ["B", "1", "5", "100000000.0", "500000000", "499999995"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "value-min"],
     "oracle": "integer-digits-max",
     "input": B([["A", "1", "0.00000001"], ["A", "2", E23], ["B", "1", "0"], ["C", "1", "9.99999999"]], "1", 0, 1),
     "expected": SONUC(SC, [["A", "2", E23, "1.0", E23, "0"], ["B", "1", "0", E31 + ".0", "0", "0"],
                            ["C", "1", "10", E31 + ".0", "999999999" + "0" * 23,
                             "999999998" + "9" * 22 + "0"]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B([["A", "1", "0.00000003"], ["A", "2", "0.00000004"], ["B", "1", "0.00000001"]], "1", 8, 8),
     "expected": SONUC(SC, [["A", "2", "0.00000004", "1.00000000", "0.00000004", "0.00000000"],
                            ["B", "1", "0.00000001", "1.33333333", "0.00000001", "0.00000000"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": ORNEK1(rows=[]),
     "expected": SONUC(O1C, [])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "single-period"], "oracle": "half-up-tie",
     "input": B([["A", "1", "2"], ["B", "1", "0.05"]], "1.125", 1, 2),
     "expected": SONUC(SC, [["A", "1", "2.0", "1.13", "2.3", "0.3"], ["B", "1", "0.1", "1.13", "0.1", "0.0"]])},
    {"id": "factor-below-one", "case": "edge", "covers": ["factor-below-one", "half-up-tie", "negative-zero"],
     "oracle": "factor-below-one",
     "input": B([["A", "1", "100"], ["A", "2", "80"], ["B", "1", "300"], ["B", "2", "240"], ["C", "1", "10.125"],
                 ["D", "1", "0.02"]], "1", 2, 3),
     "expected": SONUC(SC, [["A", "2", "80.00", "1.000", "80.00", "0.00"],
                            ["B", "2", "240.00", "1.000", "240.00", "0.00"],
                            ["C", "1", "10.13", "0.800", "8.10", "-2.03"],
                            ["D", "1", "0.02", "0.800", "0.02", "0.00"]])},
    {"id": "zero-factor", "case": "edge", "covers": ["negative-zero", "value-min", "zero-factor"],
     "oracle": "zero-factor", "input": B([["A", "1", "50"], ["A", "2", "-0"], ["B", "1", "20"]], "1.5", 1, 2),
     "expected": SONUC(SC, [["A", "2", "0.0", "1.50", "0.0", "0.0"], ["B", "1", "20.0", "0.00", "0.0", "-20.0"]])},
    {"id": "independent-rounding", "case": "edge", "covers": ["independent-rounding"],
     "oracle": "independent-rounding", "input": B([["X", "1", "1.6"]], "1.5", 0, 1),
     "expected": SONUC(SC, [["X", "1", "2", "1.5", "2", "1"]])},
    {"id": "exact-names", "case": "edge",
     "covers": ["exact-names", "exact-origins", "output-names-reuse", "unnamed-columns"], "oracle": "exact-names",
     "input": B([["", "a", "1", "10", "x"], ["", "A", "1", "20", ""], ["?", "a", "2", "12", ""]], "1", 0, 1,
                cols=("Koken", "koken", " ", "v", "not"), o="koken", d=" ", v="v", latest_dev_column="Koken",
                latest_column="v", cdf_column="not", ultimate_column=" ", reserve_column="  "),
     "expected": SONUC(["koken", "Koken", "v", "not", " ", "  "],
                       [["a", "2", "12", "1.0", "12", "0"], ["A", "1", "20", "1.2", "24", "4"]])},
    {"id": "exact-origins", "case": "edge", "covers": ["exact-origins", "first-appearance-order"],
     "oracle": "exact-origins",
     "input": B([["2021", "1", "100"], [" ", "2", "60"], ["2021 ", "1", "200"], ["2021", "2", "110"],
                 [" ", "1", "50"]], "1", 2, 4),
     "expected": SONUC(SC, [["2021", "2", "110.00", "1.0000", "110.00", "0.00"],
                            [" ", "2", "60.00", "1.0000", "60.00", "0.00"],
                            ["2021 ", "1", "200.00", "1.1333", "226.67", "26.67"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "negative-zero"],
     "oracle": "equal-decimal-forms",
     "input": B([["A", "1", "0100"], ["A", "2", "0110.0"], ["B", "1", "05.50"], ["C", "1", "-0.0"]], "01.020", 2, 3),
     "expected": SONUC(SC, [["A", "2", "110.00", "1.020", "112.20", "2.20"],
                            ["B", "1", "5.50", "1.122", "6.17", "0.67"],
                            ["C", "1", "0.00", "1.122", "0.00", "0.00"]])},
    # geçersiz
    {"id": "tail-below-one", "case": "invalid", "covers": ["tail-factor-min"], "oracle": "sozlesme",
     "input": B(TEMEL, "0.99999999")},
    {"id": "tail-number-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": {**B([]), "tail_factor": 1.02}},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEMEL, "1", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEMEL, "1", -1)},
    {"id": "factor-decimals-zero", "case": "invalid", "covers": ["factor-decimals-range"], "oracle": "sozlesme",
     "input": B(TEMEL, "1", 2, 0)},
    {"id": "factor-decimals-eleven", "case": "invalid", "covers": ["factor-decimals-range"], "oracle": "sozlesme",
     "input": B(TEMEL, "1", 2, 11)},
    {"id": "dev-zero", "case": "invalid", "covers": ["dev-range"], "oracle": "sozlesme",
     "input": B([["A", "0", "90"], ["A", "1", "100"], ["A", "2", "110"]])},
    {"id": "dev-fifty-one", "case": "invalid", "covers": ["dev-range"], "oracle": "sozlesme",
     "input": B(ELLI_BIR, "1", 1, 2)},
    {"id": "dev-gap", "case": "invalid", "covers": ["contiguous-dev"], "oracle": "sozlesme",
     "input": B([["A", "1", "100"], ["A", "3", "120"], ["B", "1", "200"]])},
    {"id": "value-negative", "case": "invalid", "covers": ["value-min"], "oracle": "sozlesme",
     "input": B([["A", "1", "100"], ["A", "2", "110"], ["B", "1", "-0.00000001"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B([["A", "1", "100"], ["A", "2", "110"], ["B", "1", "1.000000001"]], "1", 8, 8)},
    {"id": "zero-denominator", "case": "invalid", "covers": ["zero-denominator"], "oracle": "sozlesme",
     "input": B([["A", "1", "0"], ["A", "2", "10"], ["B", "1", "0"], ["B", "2", "20"], ["C", "1", "30"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B([["A", "1", "0.00000001"], ["A", "2", E23], ["C", "1", "10"]], "1", 0, 1)},
    {"id": "integer-digits-over-latest", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B([["A", "1", N32 + ".5"]], "1", 0, 1)},
    {"id": "integer-digits-over-cdf", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B([["A", "1", "0.00000001"], ["A", "2", E24], ["B", "1", "0"]], "1", 0, 1)},
    {"id": "origin-empty", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL + [["", "1", "5"]])},
    {"id": "duplicate-key", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL + [["A", "2", "110"]])},
    {"id": "output-name-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEMEL, reserve_column="nihai")},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, v="d")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: w for k, w in B(TEMEL).items() if k != "tail_factor"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(TEMEL), "method": "volume"}},
]
