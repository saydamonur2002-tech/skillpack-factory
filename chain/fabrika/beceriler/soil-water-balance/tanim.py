from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "soil-water-balance"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Track daily root zone depletion and deep percolation of one field from crop water use, rain and "
            "applied irrigation (FAO-56 checkbook method), flag days at the allowed depletion and append the "
            "suggested net irrigation as new columns of the shared table.")
GOVDE = (
    "Tek bir parselin gün sıralı tablosunda günlük bitki su tüketimi (ETc), yağış ve uygulanan sulamadan kök "
    "bölgesi tükenmesini ve derine sızmayı gün gün izler; tükenme izin verilen sınıra ulaştığı günleri işaretler "
    "ve önerilen net sulamayı yazar. Kaynak: FAO Irrigation and Drainage Paper No. 56, Bölüm 8 (Eş. 83, 85, 86, "
    "88) ve USDA NRCS NEH Part 623 Ch. 2 hesap defteri yöntemi; yalnız denklemler, kendi sözlerimizle.\n\n"
    "Girdi: `table`, `etc_column`, `rain_column`, `irrigation_column` (üçü tabloda var ve birbirinden farklı), "
    "`taw`, `depletion_fraction`, `initial_depletion` (JSON metni olarak ondalık metin) ve `decimals` (0–8 JSON "
    "tam sayısı); hepsi zorunlu, başka alan yok. Bir satır bir gündür; satır sırası gün sırasıdır; tarih sütunu "
    "alınmaz, sıralama ve parsel ayırma yapılmaz. Yüzey akışı, kılcal yükselme ve Ks yoktur. Bütün derinlikler "
    "aynı birimdedir (mm); p birimsizdir.\n\n"
    "- Değerler: ETc, yağış, sulama hücreleri ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; "
    "`-0` sıfırdır) ve ≥ 0; boş hücre geçersiz. TAW > 0; 0 < p ≤ 1; 0 ≤ Dr0 ≤ TAW. Parametreler ve `decimals` "
    "satır olmasa da doğrulanır.\n"
    "- Hesap (kesin kesir, ara yuvarlama yok): RAW = p × TAW; D_0 = Dr0; her satırda W = D_{i−1} − R − I + ETc; "
    "W ≤ 0 ise D = 0, 0 < W ≤ TAW ise D = W, W > TAW ise D = TAW (kurak sınır); DP = max(0, R + I − ETc − "
    "D_{i−1}); D ≥ RAW ise `irrigate` = `evet` ve öneri D, değilse `hayir` ve 0. Sonraki satıra kesin D aktarılır; "
    "önerilen sulama dengeye eklenmez.\n"
    "- Yazım: `depletion`, `deep_percolation`, `suggested_irrigation` ayrı ayrı bir kez `decimals` basamağına "
    "`half_up` ile yuvarlanır, tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` "
    "yazılmaz. Bayrak kesin D ile konur. Yuvarlanmış bir çıktının tam kısmı 32 basamağı aşarsa (≥ 10^32) girdi "
    "geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `depletion`, `deep_percolation`, `irrigate`, "
    "`suggested_irrigation`; satır sayısı ve sırası aynı. Bu dört addan biri tabloda zaten varsa (harf duyarlı) "
    "girdi geçersizdir. Satırsız tablo: yalnız dört sütun adı eklenir.\n\n"
    "Önkoşullar: ortak tablo kuralları; ad eşleşmesi birebir dizgi eşitliği; adı geçmeyen sütunların hücreleri "
    "denetlenmez ve aynen taşınır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
_PARAM = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "etc_column", "rain_column", "irrigation_column", "taw", "depletion_fraction",
                 "initial_depletion", "decimals"],
    "description": "Gün sıralı tablo, ETc, yağış ve sulama sütunlarının adları, TAW, p, başlangıç tükenmesi ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "etc_column": SUTUN_ADI, "rain_column": SUTUN_ADI, "irrigation_column": SUTUN_ADI,
        "taw": _PARAM, "depletion_fraction": _PARAM, "initial_depletion": _PARAM,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["daily-balance", "irrigation-season"]
SINIRLAR = ["decimals-range", "depletion-fraction-range", "dry-limit", "field-capacity", "fraction-digits-max",
            "initial-depletion-range", "integer-digits-max", "no-rows", "nonnegative-inputs", "raw-threshold",
            "taw-positive"]
UCLAR = ["column-name-exact", "decimal-forms", "exact-carry", "flag-uses-exact", "half-up-tie", "negative-zero",
         "row-order", "suggestion-not-applied"]
KAPSAM = {
    "daily-balance": "Sözleşmedeki iki elle hesaplanmış örnek: tükenme, derine sızma, bayrak ve öneri gün gün.",
    "irrigation-season": "Yedi günlük kurak dönem, RAW'ı aşan gün, uygulanan sulama ve yağışla derine sızma; tarih "
                         "ve parsel sütunları aynen taşınır.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; -1 ve 9 INVALID_INPUT.",
    "depletion-fraction-range": "p `1` (RAW = TAW) ve `0.00000001` geçerli; `0` ve `1.00000001` INVALID_INPUT.",
    "taw-positive": "TAW `0.00000001` geçerli; `0` ve JSON sayısı `100` INVALID_INPUT.",
    "initial-depletion-range": "Dr0 `0`, `-0` ve Dr0 = TAW geçerli; TAW + 0.00000001 ve `-0.00000001` "
                               "INVALID_INPUT.",
    "raw-threshold": "D = RAW `evet`; RAW'ın 0.00000001 altı `hayir`.",
    "dry-limit": "W = TAW'da D = TAW; W > TAW'da D yine TAW, aşan ETc taşınmaz.",
    "field-capacity": "W = 0'da D = 0 ve DP = 0; W = -0.00000001'de DP = 0.00000001.",
    "nonnegative-inputs": "`0` ve `-0` hücreler geçerli; `-0.00000001` ETc hücresi INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı TAW, tükenme ve DP geçerli; DP 10^32 (toplamla ya da yuvarlamayla) ve "
                          "yuvarlamayla 10^32 olan tükenme INVALID_INPUT; 33 basamaklı hücre INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin işlenir; 9 kesir basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir; Dr0 > TAW satırsız da INVALID_INPUT.",
    "exact-carry": "Sonraki güne kesin D taşınır: 0.4'lük adımlar `0`, `1`, `1`, `2` yazılır.",
    "flag-uses-exact": "D = 44.99999999, RAW 45, `decimals` 2: `45.00` yazılır ama `hayir`.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 4.25 → `4.3`, 12.5 → `13`, DP 0.5 → `1`, 1.5 → `2`.",
    "suggestion-not-applied": "Önerilen sulama dengeye girmez; yalnız `irrigation_column` değeri düşülür.",
    "negative-zero": "`-0`, `-0.0` hücreler ve Dr0 `-0` sıfırdır; çıktıda `-0.0` yazılmaz.",
    "decimal-forms": "`0100`, `0.50`, `045.0`, `05.50`, `007` sayısal değeriyle işlenir; hücreler olduğu gibi kalır.",
    "column-name-exact": "`Depletion` ve `etc` sütunları adı geçmeyen sütun olarak taşınır; yalnız boşluk olan ad "
                         "`\" \"` yağış sütunudur; adı geçmeyen hücreler denetlenmez.",
    "row-order": "Satırlar verilen sırayla işlenir: tarih sırasız ve iki parsel karışık olsa da tek parsel, birebir "
                 "aynı iki satır iki gün sayılır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "p-zero"
OGRETI = ("Kök bölgesi bir hesap defteridir: her gün tükenme ETc kadar artar, yağış ve uygulanan sulama kadar "
          "azalır. Tükenme sıfırın altına inemez (fazla su derine sızar) ve TAW'ı aşamaz (kurak sınır). Tükenme "
          "RAW = p × TAW'a ulaştığında sulama önerilir; öneri tükenmenin kendisidir ve dengeye eklenmez. Hesap "
          "kesin kesirle yapılır, sonraki güne yuvarlanmamış tükenme taşınır; yalnız yazımda yarımda yukarı "
          "yuvarlanır.")
KAYNAK = ("Denklemler: FAO Irrigation and Drainage Paper No. 56 (Allen, Pereira, Raes, Smith, 1998), Bölüm 8, "
          "Eş. 83 (RAW = p × TAW), Eş. 85 (kök bölgesi su dengesi), Eş. 86 (0 ≤ Dr ≤ TAW), Eş. 88 (derine "
          "sızma); RO = 0, CR = 0, Ks yok sadeleştirmeleriyle. Aynı yöntem USDA NRCS National Engineering "
          "Handbook Part 623, Chapter 2 (1993). Beklenen değerler beceri koşusundan önce elle, gün gün toplama ve "
          "çıkarmayla hesaplandı; yalnız aritmetik denetimi için tek tek işlemler `fractions.Fraction` ile "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her gün: W = D_önceki − yağış − sulama + ETc; W ≤ 0 → D = 0 ve DP = −W; 0 < W ≤ TAW → D = W,
DP = 0; W > TAW → D = TAW, DP = 0. D ≥ RAW → `evet`, öneri D; değilse `hayir`, öneri 0. Sonraki güne kesin D
geçer. Yazım her sayısal sütunda ayrı ayrı `half_up` ile tam `decimals` basamak.
Aksi yazılmadıkça sütunlar gun, etc, yagis, sulama; eklenen sütunlar depletion, deep_percolation, irrigate,
suggested_irrigation. Satırlar "ETc / yağış / sulama" diye kısaltıldı.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için JSON `2.0` geçersiz sayılır diye sözleşmede yazılıdır, ama vectors.json JCS ile yazıldığından
  `2.0` değeri `2` olur ve girdi geçerli hâle gelir; bu yüzden `2.0` ile geçersiz vektör yazılmadı.
- Girdi JSON'unda yinelenen anahtar (`INVALID_JSON`) JSON nesnesi olarak vektöre yazılamaz; sınanmadı.
- Ara değer W için basamak sınırı yoktur; sınır yalnız yuvarlanmış çıktılara uygulanır (sözleşmenin sözü).
  integer-digits-max vektöründe W = 10^32 olur ama D = TAW'a kesilir; girdi geçerlidir.

## daily-balance
Örnek 1 (TAW 100, p 0.5 → RAW 50, Dr0 40, decimals 1), sözleşmedeki hesap:
07-01: 40 + 6 = 46 → 46.0, hayir. 07-02: 46 + 5.5 = 51.5 ≥ 50 → evet, öneri 51.5.
07-03: 51.5 − 50 + 5 = 6.5 (uygulanan 50 düşülür, önerilen 51.5 değil). 07-04: 6.5 − 30 + 4 = −19.5 → D 0,
DP 19.5. 07-05: 0 + 4.25 = 4.25 → `4.3` (tam yarı). 07-06: 4.25 + 0.05 = 4.30 → `4.3` (yazılan 4.3 taşınsaydı
4.35 → 4.4 olurdu).
Örnek 2 (TAW 30, p 0.8 → RAW 24, Dr0 20, decimals 2; sütunlar gun, ETc, P, I, not):
Gün 1: 20 + 4 = 24 = RAW → evet, 24.00. Gün 2: 24 + 7.333 = 31.333 > 30 → D 30, evet, 30.00.
Gün 3: 30 − 12.5 − 20 + 2 = −0.5 → D 0, DP 0.50, hayir. `not` sütunundaki boş hücre denetlenmez.

## irrigation-season
Sütunlar tarih, parsel, ETc_mm, P_mm, I_mm. TAW 120, p 0.55 → RAW = 66, Dr0 30, decimals 2.
06-10: 30 + 7.2 = 37.2. 06-11: 37.2 + 7.8 = 45.0. 06-12: 45 + 8.1 = 53.1. 06-13: 53.1 + 8.4 = 61.5 (hepsi < 66,
hayir). 06-14: 61.5 − 2.5 + 8.0 = 67.0 ≥ 66 → evet, öneri 67.00. 06-15: 67 − 70 + 7.5 = 4.5 → D 4.50; DP =
max(0, 70 − 7.5 − 67) = max(0, −4.5) = 0. 06-16: 4.5 − 18.4 + 3.2 = −10.7 → D 0, DP 10.70.

## decimals-range
decimals 0: TAW 50, p 0.5 → RAW 25, Dr0 10. Gün 1: 10 + 2.5 = 12.5 → `13` (tam yarı). Gün 2: 12.5 + 0.4 = 12.9 →
`13`. Gün 3: 12.9 + 12.1 = 25 = RAW → evet, `25`, öneri `25`. Gün 4: yağış 25.5: 25 − 25.5 = −0.5 → D `0`, DP 0.5 →
`1` (tam yarı). Nokta yazılmaz.
decimals 8: TAW 10, p 0.3 → RAW 3, Dr0 0. Gün 1: ETc 0.00000001 → D 0.00000001, hayir. Gün 2: + 2.99999999 = 3 =
RAW → evet, 3.00000000. Gün 3: yağış 3.00000001: 3 − 3.00000001 = −0.00000001 → D 0, DP 0.00000001.
decimals 9 ve −1 → INVALID_INPUT.

## depletion-fraction-range
p 1: TAW 20 → RAW 20, Dr0 15, decimals 1. 15 + 4.9 = 19.9 hayir; + 0.1 = 20.0 = RAW evet 20.0; + 3 = 23 > 20 →
D 20.0, evet 20.0.
p 0.00000001: TAW 100 → RAW = 0.000001, Dr0 0, decimals 8. Gün 1: 0.00000099 < 0.000001 → hayir. Gün 2:
0.00000099 + 0.00000001 = 0.00000100 = RAW → evet, öneri 0.00000100. Gün 3: yağış 0.000001 → W 0 → D 0, DP 0.
p `0` ve `1.00000001` → INVALID_INPUT.

## taw-positive
TAW 0.00000001, p 0.5 → RAW 0.000000005, Dr0 0.00000001 (= TAW), decimals 8. Gün 1: 0/0/0 → W = 0.00000001 = TAW →
D 0.00000001 ≥ RAW → evet, öneri 0.00000001. Gün 2: sulama 0.00000001 → W 0 → D 0, DP 0, hayir. Gün 3: ETc
0.00000002 → W 0.00000002 > TAW → D 0.00000001, evet.
TAW `0` ve JSON sayısı 100 → INVALID_INPUT.

## initial-depletion-range
Dr0 = TAW: TAW 40, p 0.6 → RAW 24, Dr0 40, decimals 1. Gün 1: 40 − 10 = 30 ≥ 24 → evet 30.0. Gün 2: 30 − 30 + 1 =
1 → hayir; DP = max(0, 30 − 1 − 30) = 0.
Dr0 40.00000001 (TAW 40) ve −0.00000001 → INVALID_INPUT.

## raw-threshold
TAW 100, p 0.45 → RAW 45, Dr0 44.99999999, decimals 2. Gün 1: 0/0/0 → D 44.99999999 < 45 → hayir; yazılan
`45.00`. Gün 2: + 0.00000001 = 45 = RAW → evet, 45.00. Gün 3: sulama 45 → W 0 → D 0, DP 0.

## dry-limit
TAW 25, p 0.4 → RAW 10, Dr0 20, decimals 2. Gün 1: 20 + 5 = 25 = TAW → D 25, evet. Gün 2: 25 + 0.00000001 →
TAW'ı aşar → D 25, evet. Gün 3: 25 + 9 = 34 → D 25, evet. Gün 4: 25 − 25 + 2 = 2 → hayir (aşan ETc taşınsaydı 34 −
25 + 2 = 11 ≥ 10 → evet olurdu).

## field-capacity
TAW 50, p 0.5, Dr0 10, decimals 8. Gün 1: yağış 10 → W 0 → D 0, DP 0. Gün 2: 0 − 3.00000001 + 3 = −0.00000001 → D 0,
DP 0.00000001. Gün 3: ETc 4 → D 4. Gün 4: yağış 2, sulama 2 → W 0 → D 0, DP 0.

## nonnegative-inputs
Geçerli `0` ve `-0` hücreler decimal-forms vektöründe. ETc hücresi −0.00000001 (3. satırda) → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. TAW N, p 1 → RAW N, Dr0 N, decimals 0. Gün 1: ETc 1 → W = N + 1 = 10^32 > TAW → D N, evet, öneri N.
Gün 2: yağış N → W 0 → D 0, DP 0. Gün 3: yağış N → W = −N → D 0, DP N (32 basamak, geçerli).
TAW 10, p 0.5, Dr0 0, decimals 0: yağış N.4 → DP N.4 → `N` (0.4 < 0.5); sonraki 0/0/0 gün D 0.
Geçersiz: yağış N, sulama 1 → DP N + 1 = 10^32; yağış N.5, decimals 0 → DP yuvarlamayla 10^32; TAW = Dr0 = N.5,
p 1, decimals 0, gün 0/0/0 → D = N.5 → yuvarlamayla 10^32; 33 basamaklı ETc hücresi desene uymaz.

## fraction-digits-max
8 kesir basamağı decimals-range ve field-capacity vektörlerinde. Yağış hücresi `0.000000001` (9 basamak) →
INVALID_INPUT.

## no-rows
Örnek 2 tablosu, rows [] → dokuz sütun adı, rows []. Aynı satırsız girdide Dr0 30.5 > TAW 30 → INVALID_INPUT.

## exact-carry
TAW 100, p 0.5, Dr0 0, decimals 0. Kesin D: 0.4 → `0`; 0.8 → `1`; 1.2 → `1`; 1.2 + 0.3 = 1.5 → `2` (tam yarı).
Yazılan değer taşınsaydı: 0.4 → 0, 0 + 0.4 → 0, … hep `0` olurdu.

## column-name-exact
Sütunlar `Depletion`, `ETc`, `etc`, `" "`, `I`; etc_column `ETc`, rain_column `" "`, irrigation_column `I`. TAW 10,
p 0.5 → RAW 5, Dr0 0, decimals 1. Gün 1: ETc 3 → 3.0 hayir. Gün 2: 3 + 2.5 = 5.5 ≥ 5 → evet 5.5. Gün 3: 5.5 − 1.5 −
4 + 0 = 0 → D 0, DP 0. `Depletion` (`abc`, boş, `-`) ve `etc` (boş, ` x`, `1e2`) hücreleri denetlenmez, aynen
taşınır; `Depletion` ile `depletion` farklı adlardır.

## decimal-forms
TAW `0100` = 100, p `0.50` → RAW 50, Dr0 `-0` = 0, decimals 1. Gün 1: ETc `045.0` → 45, yağış `-0`, sulama `-0.0` →
45.0 hayir. Gün 2: + `05.50` = 50.5 ≥ 50 → evet 50.5 (yağış `0.0`, sulama `00`). Gün 3: 50.5 − `050.00` + `2.50` =
3 → hayir. Gün 4: yağış `007`: 3 − 7 = −4 → D `0.0` (`-0.0` değil), DP 4.0.

## row-order
Sütunlar parsel, tarih, etc, yagis, sulama. TAW 60, p 0.5 → RAW 30, Dr0 20, decimals 0. Verilen sırayla: A 07-02:
20 + 6 = 26 hayir; A 07-01: 32 evet; B 07-01: 32 + 5 = 37 evet (B, A'nın devamı sayılır); aynı B satırı yine: 42
evet. Sıralama ve parsel ayırma yok.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C = ["gun", "etc", "yagis", "sulama"]
N = "9" * 32


def SW(satirlar, taw, p, dr0, ondalik, sutunlar=C, etc="etc", yagis="yagis", sulama="sulama"):
    return {"table": T(sutunlar, satirlar), "etc_column": etc, "rain_column": yagis, "irrigation_column": sulama,
            "taw": taw, "depletion_fraction": p, "initial_depletion": dr0, "decimals": ondalik}


def SONUC(sutunlar, satirlar, ekler):
    return {"table": T(sutunlar + ["depletion", "deep_percolation", "irrigate", "suggested_irrigation"],
                       [s + e for s, e in zip(satirlar, ekler)])}


def G(satirlar):
    """gun numarası ekler: [etc, yagis, sulama] → [n, etc, yagis, sulama]."""
    return [[str(i + 1)] + s for i, s in enumerate(satirlar)]


ORNEK1 = [["2026-07-01", "6", "0", "0"], ["2026-07-02", "5.5", "0", "0"], ["2026-07-03", "5", "0", "50"],
          ["2026-07-04", "4", "30", "0"], ["2026-07-05", "4.25", "0", "0"], ["2026-07-06", "0.05", "0", "0"]]
C1 = ["tarih", "etc", "yagis", "sulama"]
ORNEK2 = [["1", "4", "0", "0", ""], ["2", "7.333", "0", "0", "sicak"], ["3", "2", "12.5", "20", ""]]
C2 = ["gun", "ETc", "P", "I", "not"]
SEZON = [["2026-06-10", "P-3", "7.2", "0", "0"], ["2026-06-11", "P-3", "7.8", "0", "0"],
         ["2026-06-12", "P-3", "8.1", "0", "0"], ["2026-06-13", "P-3", "8.4", "0", "0"],
         ["2026-06-14", "P-3", "8.0", "2.5", "0"], ["2026-06-15", "P-3", "7.5", "0", "70"],
         ["2026-06-16", "P-3", "3.2", "18.4", "0"]]
CS = ["tarih", "parsel", "ETc_mm", "P_mm", "I_mm"]
D0 = G([["2.5", "0", "0"], ["0.4", "0", "0"], ["12.1", "0", "0"], ["0", "25.5", "0"]])
D8 = G([["0.00000001", "0", "0"], ["2.99999999", "0", "0"], ["0", "3.00000001", "0"]])
P1 = G([["4.9", "0", "0"], ["0.1", "0", "0"], ["3", "0", "0"]])
PMIN = G([["0.00000099", "0", "0"], ["0.00000001", "0", "0"], ["0", "0.000001", "0"]])
TMIN = G([["0", "0", "0"], ["0", "0", "0.00000001"], ["0.00000002", "0", "0"]])
DRTAW = G([["0", "10", "0"], ["1", "0", "30"]])
RAWE = G([["0", "0", "0"], ["0.00000001", "0", "0"], ["0", "0", "45"]])
KURAK = G([["5", "0", "0"], ["0.00000001", "0", "0"], ["9", "0", "0"], ["2", "0", "25"]])
TK = G([["0", "10", "0"], ["3", "3.00000001", "0"], ["4", "0", "0"], ["0", "2", "2"]])
BUYUK = G([["1", "0", "0"], ["0", N, "0"], ["0", N, "0"]])
BUYUK_DP = G([["0", N + ".4", "0"], ["0", "0", "0"]])
TASIMA = G([["0.4", "0", "0"], ["0.4", "0", "0"], ["0.4", "0", "0"], ["0.3", "0", "0"]])
CAD = ["Depletion", "ETc", "etc", " ", "I"]
ADLAR = [["abc", "3", "", "0", "0"], ["", "2.5", " x", "0", "0"], ["-", "0", "1e2", "1.5", "4"]]
BICIM = G([["045.0", "-0", "-0.0"], ["05.50", "0.0", "00"], ["2.50", "-0", "050.00"], ["0", "007", "-0"]])
CSIRA = ["parsel", "tarih", "etc", "yagis", "sulama"]
SIRA = [["A", "2026-07-02", "6", "0", "0"], ["A", "2026-07-01", "6", "0", "0"], ["B", "2026-07-01", "5", "0", "0"],
        ["B", "2026-07-01", "5", "0", "0"]]
TEK = G([["3", "0", "0"]])
UC = G([["3", "0", "0"], ["2", "0", "0"], ["1", "0", "0"]])

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["daily-balance", "exact-carry", "half-up-tie", "suggestion-not-applied"], "oracle": "daily-balance",
     "input": SW(ORNEK1, "100", "0.5", "40", 1, sutunlar=C1),
     "expected": SONUC(C1, ORNEK1, [["46.0", "0.0", "hayir", "0.0"], ["51.5", "0.0", "evet", "51.5"],
                                    ["6.5", "0.0", "hayir", "0.0"], ["0.0", "19.5", "hayir", "0.0"],
                                    ["4.3", "0.0", "hayir", "0.0"], ["4.3", "0.0", "hayir", "0.0"]])},
    {"id": "contract-example-2", "case": "typical", "covers": ["daily-balance", "dry-limit", "raw-threshold"],
     "oracle": "daily-balance",
     "input": SW(ORNEK2, "30", "0.8", "20", 2, sutunlar=C2, etc="ETc", yagis="P", sulama="I"),
     "expected": SONUC(C2, ORNEK2, [["24.00", "0.00", "evet", "24.00"], ["30.00", "0.00", "evet", "30.00"],
                                    ["0.00", "0.50", "hayir", "0.00"]])},
    {"id": "irrigation-season", "case": "typical", "covers": ["irrigation-season", "suggestion-not-applied"],
     "oracle": "irrigation-season",
     "input": SW(SEZON, "120", "0.55", "30", 2, sutunlar=CS, etc="ETc_mm", yagis="P_mm", sulama="I_mm"),
     "expected": SONUC(CS, SEZON, [["37.20", "0.00", "hayir", "0.00"], ["45.00", "0.00", "hayir", "0.00"],
                                   ["53.10", "0.00", "hayir", "0.00"], ["61.50", "0.00", "hayir", "0.00"],
                                   ["67.00", "0.00", "evet", "67.00"], ["4.50", "0.00", "hayir", "0.00"],
                                   ["0.00", "10.70", "hayir", "0.00"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "raw-threshold"],
     "oracle": "decimals-range", "input": SW(D0, "50", "0.5", "10", 0),
     "expected": SONUC(C, D0, [["13", "0", "hayir", "0"], ["13", "0", "hayir", "0"], ["25", "0", "evet", "25"],
                               ["0", "1", "hayir", "0"]])},
    {"id": "decimals-eight", "case": "boundary",
     "covers": ["decimals-range", "field-capacity", "fraction-digits-max", "raw-threshold"],
     "oracle": "decimals-range", "input": SW(D8, "10", "0.3", "0", 8),
     "expected": SONUC(C, D8, [["0.00000001", "0.00000000", "hayir", "0.00000000"],
                               ["3.00000000", "0.00000000", "evet", "3.00000000"],
                               ["0.00000000", "0.00000001", "hayir", "0.00000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SW(TEK, "50", "0.5", "10", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SW(TEK, "50", "0.5", "10", -1)},
    {"id": "p-one", "case": "boundary", "covers": ["depletion-fraction-range", "dry-limit", "raw-threshold"],
     "oracle": "depletion-fraction-range", "input": SW(P1, "20", "1", "15", 1),
     "expected": SONUC(C, P1, [["19.9", "0.0", "hayir", "0.0"], ["20.0", "0.0", "evet", "20.0"],
                               ["20.0", "0.0", "evet", "20.0"]])},
    {"id": "p-smallest", "case": "boundary", "covers": ["depletion-fraction-range", "raw-threshold"],
     "oracle": "depletion-fraction-range", "input": SW(PMIN, "100", "0.00000001", "0", 8),
     "expected": SONUC(C, PMIN, [["0.00000099", "0.00000000", "hayir", "0.00000000"],
                                 ["0.00000100", "0.00000000", "evet", "0.00000100"],
                                 ["0.00000000", "0.00000000", "hayir", "0.00000000"]])},
    {"id": "p-zero", "case": "invalid", "covers": ["depletion-fraction-range"], "oracle": "sozlesme",
     "input": SW(TEK, "50", "0", "10", 1)},
    {"id": "p-above-one", "case": "invalid", "covers": ["depletion-fraction-range"], "oracle": "sozlesme",
     "input": SW(TEK, "50", "1.00000001", "10", 1)},
    {"id": "taw-smallest", "case": "boundary", "covers": ["dry-limit", "initial-depletion-range", "taw-positive"],
     "oracle": "taw-positive", "input": SW(TMIN, "0.00000001", "0.5", "0.00000001", 8),
     "expected": SONUC(C, TMIN, [["0.00000001", "0.00000000", "evet", "0.00000001"],
                                 ["0.00000000", "0.00000000", "hayir", "0.00000000"],
                                 ["0.00000001", "0.00000000", "evet", "0.00000001"]])},
    {"id": "taw-zero", "case": "invalid", "covers": ["taw-positive"], "oracle": "sozlesme",
     "input": SW(TEK, "0", "0.5", "0", 1)},
    {"id": "taw-json-number", "case": "invalid", "covers": ["taw-positive"], "oracle": "sozlesme",
     "input": SW(TEK, 100, "0.5", "10", 1)},
    {"id": "initial-at-taw", "case": "boundary", "covers": ["initial-depletion-range"],
     "oracle": "initial-depletion-range", "input": SW(DRTAW, "40", "0.6", "40", 1),
     "expected": SONUC(C, DRTAW, [["30.0", "0.0", "evet", "30.0"], ["1.0", "0.0", "hayir", "0.0"]])},
    {"id": "initial-above-taw", "case": "invalid", "covers": ["initial-depletion-range"], "oracle": "sozlesme",
     "input": SW(DRTAW, "40", "0.6", "40.00000001", 1)},
    {"id": "initial-negative", "case": "invalid", "covers": ["initial-depletion-range"], "oracle": "sozlesme",
     "input": SW(DRTAW, "40", "0.6", "-0.00000001", 1)},
    {"id": "raw-threshold", "case": "boundary", "covers": ["flag-uses-exact", "raw-threshold"],
     "oracle": "raw-threshold", "input": SW(RAWE, "100", "0.45", "44.99999999", 2),
     "expected": SONUC(C, RAWE, [["45.00", "0.00", "hayir", "0.00"], ["45.00", "0.00", "evet", "45.00"],
                                 ["0.00", "0.00", "hayir", "0.00"]])},
    {"id": "dry-limit", "case": "boundary", "covers": ["dry-limit", "suggestion-not-applied"], "oracle": "dry-limit",
     "input": SW(KURAK, "25", "0.4", "20", 2),
     "expected": SONUC(C, KURAK, [["25.00", "0.00", "evet", "25.00"], ["25.00", "0.00", "evet", "25.00"],
                                  ["25.00", "0.00", "evet", "25.00"], ["2.00", "0.00", "hayir", "0.00"]])},
    {"id": "field-capacity", "case": "boundary", "covers": ["field-capacity", "fraction-digits-max"],
     "oracle": "field-capacity", "input": SW(TK, "50", "0.5", "10", 8),
     "expected": SONUC(C, TK, [["0.00000000", "0.00000000", "hayir", "0.00000000"],
                               ["0.00000000", "0.00000001", "hayir", "0.00000000"],
                               ["4.00000000", "0.00000000", "hayir", "0.00000000"],
                               ["0.00000000", "0.00000000", "hayir", "0.00000000"]])},
    {"id": "negative-etc-cell", "case": "invalid", "covers": ["nonnegative-inputs"], "oracle": "sozlesme",
     "input": SW(G([["3", "0", "0"], ["2", "0", "0"], ["-0.00000001", "0", "0"]]), "50", "0.5", "10", 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["dry-limit", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": SW(BUYUK, N, "1", N, 0),
     "expected": SONUC(C, BUYUK, [[N, "0", "evet", N], ["0", "0", "hayir", "0"], ["0", N, "hayir", "0"]])},
    {"id": "percolation-digits-max-rounding", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": SW(BUYUK_DP, "10", "0.5", "0", 0),
     "expected": SONUC(C, BUYUK_DP, [["0", N, "hayir", "0"], ["0", "0", "hayir", "0"]])},
    {"id": "percolation-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": SW(G([["0", N, "1"]]), "10", "0.5", "0", 0)},
    {"id": "percolation-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": SW(G([["0", N + ".5", "0"]]), "10", "0.5", "0", 0)},
    {"id": "depletion-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": SW(G([["0", "0", "0"]]), N + ".5", "1", N + ".5", 0)},
    {"id": "cell-33-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": SW(G([["1" + "0" * 32, "0", "0"]]), "10", "0.5", "0", 0)},
    {"id": "fraction-nine-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": SW(G([["1", "0.000000001", "0"]]), "10", "0.5", "0", 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SW([], "30", "0.8", "20", 2, sutunlar=C2, etc="ETc", yagis="P", sulama="I"),
     "expected": SONUC(C2, [], [])},
    {"id": "no-rows-initial-above-taw", "case": "invalid", "covers": ["initial-depletion-range", "no-rows"],
     "oracle": "sozlesme", "input": SW([], "30", "0.8", "30.5", 2, sutunlar=C2, etc="ETc", yagis="P", sulama="I")},
    # uçlar
    {"id": "exact-carry", "case": "edge", "covers": ["exact-carry", "half-up-tie"], "oracle": "exact-carry",
     "input": SW(TASIMA, "100", "0.5", "0", 0),
     "expected": SONUC(C, TASIMA, [["0", "0", "hayir", "0"], ["1", "0", "hayir", "0"], ["1", "0", "hayir", "0"],
                                   ["2", "0", "hayir", "0"]])},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": SW(ADLAR, "10", "0.5", "0", 1, sutunlar=CAD, etc="ETc", yagis=" ", sulama="I"),
     "expected": SONUC(CAD, ADLAR, [["3.0", "0.0", "hayir", "0.0"], ["5.5", "0.0", "evet", "5.5"],
                                    ["0.0", "0.0", "hayir", "0.0"]])},
    {"id": "decimal-forms", "case": "edge",
     "covers": ["decimal-forms", "initial-depletion-range", "negative-zero", "nonnegative-inputs"],
     "oracle": "decimal-forms", "input": SW(BICIM, "0100", "0.50", "-0", 1),
     "expected": SONUC(C, BICIM, [["45.0", "0.0", "hayir", "0.0"], ["50.5", "0.0", "evet", "50.5"],
                                  ["3.0", "0.0", "hayir", "0.0"], ["0.0", "4.0", "hayir", "0.0"]])},
    {"id": "row-order", "case": "edge", "covers": ["row-order"], "oracle": "row-order",
     "input": SW(SIRA, "60", "0.5", "20", 0, sutunlar=CSIRA),
     "expected": SONUC(CSIRA, SIRA, [["26", "0", "hayir", "0"], ["32", "0", "evet", "32"], ["37", "0", "evet", "37"],
                                     ["42", "0", "evet", "42"]])},
    # önkoşullar ve şema
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": SW(UC, "50", "0.5", "10", 1, yagis="rain")},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": SW(UC, "50", "0.5", "10", 1, yagis="sulama")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": SW([r + ["x"] for r in UC], "50", "0.5", "10", 1, sutunlar=C + ["irrigate"])},
    {"id": "empty-rain-cell", "case": "invalid", "oracle": "sozlesme",
     "input": SW(G([["3", "0", "0"], ["2", "", "0"]]), "50", "0.5", "10", 1)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**SW(UC, "50", "0.5", "10", 1), "date_column": "gun"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in SW(UC, "50", "0.5", "10", 1).items() if k != "decimals"}},
]
