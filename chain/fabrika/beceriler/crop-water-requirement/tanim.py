from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "crop-water-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute crop evapotranspiration ETc = ET0 x Kc and net irrigation requirement max(0, ETc - Pe) per row, "
            "exactly, and append both as new columns of the shared table. Use it for FAO-56 single crop coefficient work.")
GOVDE = (
    "Her satırda referans evapotranspirasyon ET0 (`et0_column`), bitki katsayısı Kc (`kc_column`) ve etkili yağış "
    "Pe (`effective_rainfall_column`) değerlerinden bitki su tüketimini ETc = ET0 × Kc ve net sulama ihtiyacını "
    "max(0, ETc − Pe) hesaplar; sonuçları sabit adlı `etc` ve `net_irrigation` sütunları olarak tablonun sonuna "
    "ekler. Diğer sütunlar, hücreleri ve satır sırası değişmez. Kaynak: FAO-56 tek bitki katsayısı yaklaşımı "
    "(Bölüm 6) ve USDA NRCS NEH Part 623, Chapter 2.\n\n"
    "Girdi: `table`, `et0_column`, `kc_column`, `effective_rainfall_column`, `decimals` (0–8 JSON tam sayısı); "
    "hepsi zorunlu, başka alan yok. Üç sütun adı tabloda vardır ve birbirinden farklıdır.\n\n"
    "Birimler: beceri birim dönüşümü yapmaz. ET0 ve Pe aynı derinlik biriminde ve aynı süre içindir (ikisi de "
    "günlük ya da ikisi de aynı dönemin toplamı); ETc ve net ihtiyaç aynı birimdedir. Kc birimsizdir.\n\n"
    "Değerler: ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır). ET0 ≥ 0, Kc ≥ 0 (üst sınır yok), Pe ≥ 0; boş hücre geçersizdir. Adı geçmeyen sütunların hücreleri "
    "denetlenmez.\n\n"
    "Hesap: kesin kesir aritmetiği. ETc = ET0 × Kc; N = ETc − Pe kesin ETc ile; net = N > 0 ise N, değilse 0. "
    "`etc` ve `net_irrigation` ayrı ayrı bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. Yuvarlanmış "
    "`etc` ya da `net_irrigation` 10^32'ye ulaşırsa girdi geçersizdir.\n\n"
    "Önkoşullar: `etc` ya da `net_irrigation` adlı sütun tabloda varsa (harf duyarlı) girdi geçersizdir. Ad eşleşmesi "
    "birebir dizgi eşitliğidir. Satırsız tablo: yalnız iki ad eklenir; adlar ve `decimals` yine denetlenir. Satırlar "
    "bağımsızdır; birleştirme ya da toplama yoktur. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "et0_column", "kc_column", "effective_rainfall_column", "decimals"],
    "description": "Tablo, ET0, Kc ve etkili yağış sütunlarının adları ve çıktı kesir basamağı.",
    "properties": {
        "table": TABLO, "et0_column": SUTUN_ADI, "kc_column": SUTUN_ADI, "effective_rainfall_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["daily-values", "monthly-totals"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "net-zero-clamp", "no-rows",
            "zero-values"]
UCLAR = ["case-sensitive-names", "duplicate-rows", "exact-net", "half-up-tie", "high-kc", "leading-zeros",
         "unnamed-cells", "whitespace-name"]
KAPSAM = {
    "monthly-totals": "Aylık toplamlar (sözleşme Örnek 1): pozitif net, tam yarı ve sıfıra kırpılan net.",
    "daily-values": "Günlük değerler (sözleşme Örnek 2): ayrı yuvarlama, sıfır ET0 ve Kc, adı geçmeyen boş hücre.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin çarpılır; 9 kesir basamaklı hücre INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `etc` ve `net_irrigation` geçerli; çarpımla ya da yuvarlamayla 10^32 "
                          "INVALID_INPUT, net küçük olsa da.",
    "net-zero-clamp": "N = 0 → 0; N = −0.00000001 → 0; N = 0.00000001 → 0.00000001.",
    "no-rows": "Satırsız tablo: yalnız `etc` ve `net_irrigation` eklenir; `decimals`, sütun varlığı, ad farklılığı "
               "ve sabit ad çakışması yine denetlenir.",
    "zero-values": "ET0, Kc, Pe `0` ve `-0` geçerli; −0.00000001 her üç sütunda INVALID_INPUT.",
    "case-sensitive-names": "`Kc` ile `kc` farklı sütun; kullanılmayan `Kc` hücresi denetlenmez; `ETc` adlı girdi "
                            "sütunu aynen taşınır.",
    "duplicate-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır; birleştirme yok.",
    "exact-net": "N kesin ETc ile bulunur, yazılan `etc` ile değil: 1.25 − 0.05 → `1.2`; 1.75 − 1.75 → `0.0`.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa (0.125 → 0.13, N 0.005 → 0.01); yarının hemen altı aşağı.",
    "high-kc": "Kc üst sınırı yok: `5`, `12.5`, `1.4` kabul edilir.",
    "leading-zeros": "`007`, `0.40`, `000.5`, `01`, `4.10000000` sayısal değerleriyle; hücreler aynen kalır.",
    "unnamed-cells": "Adı geçmeyen sütunlarda boş, `abc`, `-5`, `1e2`, boşluk hücreleri denetlenmez, aynen taşınır.",
    "whitespace-name": "Yalnız boşluktan oluşan `\" \"` sütun adı geçerlidir ve birebir eşlenir.",
}
ORNEK_GECERLI = "monthly-totals"
ORNEK_GECERSIZ = "negative-pe"
OGRETI = ("Bitki su tüketimi ETc, referans evapotranspirasyonun bitki katsayısıyla çarpımıdır; net sulama ihtiyacı "
          "ETc'den etkili yağışın düşülmesiyle bulunur ve eksiye düşerse sıfırdır. Fark kesin ETc ile alınır; iki "
          "sonuç ayrı ayrı, yalnız sonda bir kez yuvarlanır. ET0 ile Pe aynı birim ve aynı süre için verilmelidir.")
KAYNAK = ("Denklemler: FAO Irrigation and Drainage Paper No. 56 (Allen, Pereira, Raes, Smith, 1998), Bölüm 6, "
          "ETc = Kc × ET0; USDA NRCS National Engineering Handbook Part 623, Chapter 2 (1993), net ihtiyaç = ETc − "
          "etkili yağış. Kc tablosu yoktur. Beklenen sonuçlar beceri koşusundan önce elle çarpma ve çıkarmayla "
          "hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri "
          "kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32
BIR31 = "1" + "0" * 31          # 10^31
UC31 = "3" + "0" * 31           # 3·10^31
DOKUZ31 = "9" + "0" * 31        # 9·10^31
SEKIZ31 = "8" + "0" * 31        # 8·10^31

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: ETc = ET0 × Kc kesin çarpım; N = ETc − Pe kesin (yazılan `etc` değil); net = max(0, N). `etc` ve
`net_irrigation` ayrı ayrı `decimals` basamağına half_up (tam yarıda sıfırdan uzağa) yuvarlanır, tam o kadar kesir
basamağıyla yazılır. Çıkış sütunları: girdi sütunları, sonra `etc`, sonra `net_irrigation`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız örnekle gösteriyor):
- Yazılan sayıların tam kısmı baştaki sıfırsızdır ve 1'den küçük değerde `0` ile başlar (`0.5`, `0.00`); sözleşme
  örnekleri (`0.0`, `0.5`, `16.00`) böyle yazıyor.
- 32 tam basamak sınırı yuvarlanmış yazılacak değere uygulanır (sözleşmede açık).
- `decimals` için JSON `2.0` geçersizdir (sözleşmede açık), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- Satır genişliği ve yinelenen sütun adı ortak tablo kuralıdır; burada ayrıca vektörlenmedi.

## monthly-totals
Sözleşme Örnek 1, decimals 2. Nisan: 90 × 0.4 = 36 → 36.00; N = 36 − 20 = 16 → 16.00.
Mayis: 150.5 × 0.85 = 127.925 → 127.93 (tam yarı); N = 127.925 − 30.25 = 97.675 → 97.68 (tam yarı).
Haziran: 180 × 1.15 = 207 → 207.00; N = 207 − 250 = −43 → net 0 → 0.00.

## daily-values
Sözleşme Örnek 2, decimals 1. S1: 4.1 × 0.4 = 1.64 → 1.6; N = 1.64 − 0.09 = 1.55 → 1.6 (tam yarı; yazılan 1.6 −
0.09 = 1.51 → 1.5 yanlış yol). S2: 0 × 0.7 = 0 → 0.0; N = 0 → 0.0. S3: Kc 0 → 0.0; N = −1 → 0.0. S4: 3.3 × 0.5 =
1.65 → 1.7 (tam yarı); N = 1.65 − 1.15 = 0.5 → 0.5. `not` sütunundaki boş ve `x` aynen.

## decimals-range
decimals 0 (sözleşme Örnek 3, Örnek 2 girdisiyle): S1 1.64 → 2, N 1.55 → 2; S2 0, 0; S3 0, 0; S4 1.65 → 2,
N 0.5 → 1 (tam yarı). Nokta yazılmaz.
decimals 8: 6.4 × 1.05 = 6.72 → 6.72000000; N = 6.72 − 2.33333333 = 4.38666667 → 4.38666667 (kesin, 8 basamak).
0.33333333 × 0.33333333 = 0.1111111088888889 (33333333² = 1111111088888889) → 8. basamaktan sonra 88888889 >
yarı → 0.11111111; N = 0.1111111088888889 − 0.11111111 = −0.0000000011111111 < 0 → net 0 → 0.00000000.
Yazılan `etc` Pe'ye eşit görünse de net kesin hesaptan 0'dır.
decimals 9, -1, `"2"`, `true` → INVALID_INPUT (şema).

## fraction-digits-max
decimals 8. 0.00000001 × 0.5 = 0.000000005 → tam yarı → 0.00000001; Pe 0 → net aynı 0.00000001.
0.00000001 × 0.49999999 = 0.0000000049999999 → yarının altı → 0.00000000; net 0.00000000.
1.12345678 × 1 = 1.12345678; N = 1.12345678 − 0.00000001 = 1.12345677.
ET0 `1.123456789` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N32 = 32 dokuz. decimals 8. N32 × 1 = N32 → N32.00000000, Pe 0 → net aynı.
N32.99999999 × 1 → N32.99999999 (32 tam basamak, yuvarlama yok); net aynı.
3·10^31 × 3 = 9·10^31 → 32 basamak; N = 9·10^31 − 10^31 = 8·10^31.
Dışı: ET0 10^31 × Kc 10 = 10^32 → INVALID_INPUT (sözleşme Örnek 5). N32.99999999 × 1, decimals 7 → yuvarlamayla
10^32 → INVALID_INPUT. ET0 10^31 × Kc 10, Pe N32: net = 10^32 − (10^32 − 1) = 1 küçük ama `etc` 10^32 →
INVALID_INPUT.

## net-zero-clamp
decimals 8, ETc = 4 × 0.5 = 2 → her satırda 2.00000000. Pe 2 → N 0 → 0.00000000. Pe 2.00000001 → N −0.00000001 →
0.00000000 (`-0` değil). Pe 1.99999999 → N 0.00000001 → 0.00000001. ET0 1, Kc 1, Pe 250 → 1.00000000, 0.00000000.

## no-rows
Sözleşme Örnek 4: columns [ay, et0, kc, pe], rows [] → columns [ay, et0, kc, pe, etc, net_irrigation], rows [].
Satırsızken decimals 9, kc_column `yok`, tabloda `net_irrigation` sütunu → INVALID_INPUT.

## zero-values
decimals 2. -0 × 1.2 = 0 → 0.00, Pe 0 → 0.00. 3 × -0 = 0 → 0.00; Pe -0 → 0.00. 2 × 0.5 = 1 → 1.00; Pe -0 → N 1 →
1.00. 0 × 0, Pe 0 → 0.00, 0.00. Hiçbir yerde `-0.00` yazılmaz.
ET0, Kc ya da Pe `-0.00000001` → INVALID_INPUT.

## half-up-tie
decimals 2. 0.5 × 0.25 = 0.125 → 0.13 (tam yarı); net 0.13. 1 × 1 = 1 → 1.00; N = 1 − 0.995 = 0.005 → 0.01 (tam
yarı). 1 × 1, Pe 0.99500001 → N = 0.00499999 → 0.00. 0.5 × 0.24999999 = 0.124999995 → 0.12 (yarının altı); net 0.12.

## exact-net
decimals 1. 2.5 × 0.5 = 1.25 → 1.3 (tam yarı); N = 1.25 − 0.05 = 1.2 → 1.2 (yazılan 1.3 − 0.05 = 1.25 → 1.3 yanlış
yol). 3.5 × 0.5 = 1.75 → 1.8; N = 1.75 − 1.75 = 0 → 0.0 (yazılan 1.8 − 1.75 = 0.05 → 0.1 yanlış yol).
4.1 × 0.4 = 1.64 → 1.6; N = 1.55 → 1.6.

## high-kc
decimals 1. 2 × 5 = 10 → 10.0; N = 10 − 3 = 7 → 7.0. 5 × 1.4 = 7 → 7.0; N 7 → 7.0. 0.4 × 12.5 = 5 → 5.0; N = 5 −
1 = 4 → 4.0.

## leading-zeros
decimals 2. `007` × `0.40` = 2.8 → 2.80; N = 2.8 − `000.5` = 2.3 → 2.30. `4.10000000` × `01` = 4.1 → 4.10; Pe 0 →
4.10. Girdi hücreleri olduğu gibi kalır.

## case-sensitive-names
columns [Kc, kc, ET0, Pe, ETc]; kc_column `kc`. decimals 0. 4 × 0.5 = 2 → 2; N = 2 − 1 = 1 → 1. `Kc` sütunundaki
`abc` denetlenmez; `ETc` sütunu (`x`) aynen taşınır; sonra `etc`, `net_irrigation`.

## whitespace-name
et0_column `" "`. decimals 0. 5 × 1 = 5 → 5; N = 5 − 2 = 3 → 3.

## duplicate-rows
decimals 1. İki birebir aynı satır A: 6 × 0.8 = 4.8 → 4.8; N = 4.8 − 1.2 = 3.6 → 3.6 (her ikisi). Üçüncü A: Pe 5 →
N −0.2 → 0.0.

## unnamed-cells
decimals 0. Her satırda 3 × 1 = 3 → 3; N = 3 − 1 = 2 → 2. `not` ve `tarih` sütunlarındaki boş, `abc`, `-5`, `1e2`,
`" "` denetlenmez, aynen taşınır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIK = ["etc", "net_irrigation"]


def CW(satirlar, ondalik=2, sutunlar=None, et0="et0", kc="kc", pe="pe"):
    return {"table": T(sutunlar if sutunlar is not None else ["et0", "kc", "pe"], satirlar), "et0_column": et0,
            "kc_column": kc, "effective_rainfall_column": pe, "decimals": ondalik}


def VEK(kimlik, durum, covers, kehanet, satirlar, sonuclar, ondalik, **kw):
    girdi = CW(satirlar, ondalik, **kw)
    return {"id": kimlik, "case": durum, "covers": covers, "oracle": kehanet, "input": girdi,
            "expected": SONUC(girdi["table"]["columns"] + CIK, EK(satirlar, sonuclar))}


def GEC(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


AYLIK_S = ["ay", "et0", "kc", "pe"]
AYLIK = [["Nisan", "90", "0.4", "20"], ["Mayis", "150.5", "0.85", "30.25"], ["Haziran", "180", "1.15", "250"]]
GUNLUK_S = ["gun", "ET0", "Kc", "Pe", "not"]
GUNLUK = [["S1", "4.1", "0.4", "0.09", ""], ["S2", "0", "0.7", "0", "x"], ["S3", "5.2", "0", "1", ""],
          ["S4", "3.3", "0.5", "1.15", ""]]
GUNLUK_AD = {"sutunlar": GUNLUK_S, "et0": "ET0", "kc": "Kc", "pe": "Pe"}
TEMEL = [["5", "0.8", "1"]]

VEKTORLER = [
    VEK("monthly-totals", "typical", ["half-up-tie", "monthly-totals", "net-zero-clamp"], "monthly-totals",
        AYLIK, [("36.00", "16.00"), ("127.93", "97.68"), ("207.00", "0.00")], 2, sutunlar=AYLIK_S),
    VEK("daily-values", "typical", ["daily-values", "exact-net", "unnamed-cells", "zero-values"], "daily-values",
        GUNLUK, [("1.6", "1.6"), ("0.0", "0.0"), ("0.0", "0.0"), ("1.7", "0.5")], 1, **GUNLUK_AD),
    # sınırlar
    VEK("decimals-zero", "boundary", ["decimals-range", "half-up-tie"], "decimals-range",
        GUNLUK, [("2", "2"), ("0", "0"), ("0", "0"), ("2", "1")], 0, **GUNLUK_AD),
    VEK("decimals-eight", "boundary", ["decimals-range", "exact-net"], "decimals-range",
        [["6.4", "1.05", "2.33333333"], ["0.33333333", "0.33333333", "0.11111111"]],
        [("6.72000000", "4.38666667"), ("0.11111111", "0.00000000")], 8),
    GEC("decimals-nine", CW(TEMEL, 9), ["decimals-range"]),
    GEC("decimals-negative", CW(TEMEL, -1), ["decimals-range"]),
    GEC("decimals-string", CW(TEMEL, "2"), ["decimals-range"]),
    GEC("decimals-bool", CW(TEMEL, True), ["decimals-range"]),
    VEK("fraction-digits-max", "boundary", ["fraction-digits-max", "half-up-tie"], "fraction-digits-max",
        [["0.00000001", "0.5", "0"], ["0.00000001", "0.49999999", "0"], ["1.12345678", "1", "0.00000001"]],
        [("0.00000001", "0.00000001"), ("0.00000000", "0.00000000"), ("1.12345678", "1.12345677")], 8),
    GEC("fraction-digits-over", CW([["1.123456789", "1", "0"]], 8), ["fraction-digits-max"]),
    VEK("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max",
        [[N32, "1", "0"], [N32 + ".99999999", "1", "0"], [UC31, "3", BIR31]],
        [(N32 + ".00000000", N32 + ".00000000"), (N32 + ".99999999", N32 + ".99999999"),
         (DOKUZ31 + ".00000000", SEKIZ31 + ".00000000")], 8),
    GEC("integer-digits-over", CW([[BIR31, "10", "0"]], 0), ["integer-digits-max"]),
    GEC("integer-digits-over-by-rounding", CW([[N32 + ".99999999", "1", "0"]], 7), ["integer-digits-max"]),
    GEC("etc-over-net-small", CW([[BIR31, "10", N32]], 0), ["integer-digits-max"]),
    VEK("net-zero-clamp", "boundary", ["net-zero-clamp"], "net-zero-clamp",
        [["4", "0.5", "2"], ["4", "0.5", "2.00000001"], ["4", "0.5", "1.99999999"], ["1", "1", "250"]],
        [("2.00000000", "0.00000000"), ("2.00000000", "0.00000000"), ("2.00000000", "0.00000001"),
         ("1.00000000", "0.00000000")], 8),
    VEK("no-rows", "boundary", ["no-rows"], "no-rows", [], [], 2, sutunlar=AYLIK_S),
    GEC("no-rows-bad-decimals", CW([], 9, sutunlar=AYLIK_S), ["decimals-range", "no-rows"]),
    GEC("no-rows-unknown-column", CW([], 2, sutunlar=AYLIK_S, kc="yok"), ["no-rows"]),
    GEC("no-rows-fixed-name", CW([], 2, sutunlar=AYLIK_S + ["net_irrigation"]), ["no-rows"]),
    VEK("zero-values", "boundary", ["zero-values"], "zero-values",
        [["-0", "1.2", "0"], ["3", "-0", "-0"], ["2", "0.5", "-0"], ["0", "0", "0"]],
        [("0.00", "0.00"), ("0.00", "0.00"), ("1.00", "1.00"), ("0.00", "0.00")], 2),
    GEC("negative-et0", CW([["-0.00000001", "1", "0"]]), ["zero-values"]),
    GEC("negative-kc", CW([["5", "-0.00000001", "0"]]), ["zero-values"]),
    GEC("negative-pe", CW([["5", "0.8", "1"], ["5", "0.8", "-0.00000001"]]), ["zero-values"]),
    # uçlar
    VEK("half-up-tie", "edge", ["half-up-tie"], "half-up-tie",
        [["0.5", "0.25", "0"], ["1", "1", "0.995"], ["1", "1", "0.99500001"], ["0.5", "0.24999999", "0"]],
        [("0.13", "0.13"), ("1.00", "0.01"), ("1.00", "0.00"), ("0.12", "0.12")], 2),
    VEK("exact-net", "edge", ["exact-net", "half-up-tie"], "exact-net",
        [["2.5", "0.5", "0.05"], ["3.5", "0.5", "1.75"], ["4.1", "0.4", "0.09"]],
        [("1.3", "1.2"), ("1.8", "0.0"), ("1.6", "1.6")], 1),
    VEK("high-kc", "edge", ["high-kc"], "high-kc",
        [["2", "5", "3"], ["5", "1.4", "0"], ["0.4", "12.5", "1"]],
        [("10.0", "7.0"), ("7.0", "7.0"), ("5.0", "4.0")], 1),
    VEK("leading-zeros", "edge", ["leading-zeros"], "leading-zeros",
        [["007", "0.40", "000.5"], ["4.10000000", "01", "0"]], [("2.80", "2.30"), ("4.10", "4.10")], 2),
    VEK("case-sensitive-names", "edge", ["case-sensitive-names"], "case-sensitive-names",
        [["abc", "0.5", "4", "1", "x"]], [("2", "1")], 0,
        sutunlar=["Kc", "kc", "ET0", "Pe", "ETc"], et0="ET0", kc="kc", pe="Pe"),
    VEK("whitespace-name", "edge", ["whitespace-name"], "whitespace-name",
        [["5", "1", "2"]], [("5", "3")], 0, sutunlar=[" ", "kc", "pe"], et0=" "),
    VEK("duplicate-rows", "edge", ["duplicate-rows"], "duplicate-rows",
        [["A", "6", "0.8", "1.2"], ["A", "6", "0.8", "1.2"], ["A", "6", "0.8", "5"]],
        [("4.8", "3.6"), ("4.8", "3.6"), ("4.8", "0.0")], 1, sutunlar=["parsel", "et0", "kc", "pe"]),
    VEK("unnamed-cells", "edge", ["unnamed-cells"], "unnamed-cells",
        [["3", "1", "1", "", ""], ["3", "1", "1", "abc", "-5"], ["3", "1", "1", "1e2", " "]],
        [("3", "2"), ("3", "2"), ("3", "2")], 0, sutunlar=["et0", "kc", "pe", "not", "tarih"]),
    # önkoşullar ve şema
    GEC("fixed-name-etc", CW([["5", "0.8", "1", "x"]], sutunlar=["et0", "kc", "pe", "etc"])),
    GEC("fixed-name-net-irrigation", CW([["5", "0.8", "1", "x"]], sutunlar=["et0", "kc", "pe", "net_irrigation"])),
    GEC("same-column", CW(TEMEL, kc="et0")),
    GEC("unknown-column", CW(TEMEL, pe="Pe")),
    GEC("pe-empty-cell", CW([["5", "0.8", "1"], ["5", "0.8", ""]])),
    GEC("kc-leading-space", CW([["5", " 0.8", "1"]])),
    GEC("et0-comma", CW([["2,5", "0.8", "1"]])),
    GEC("extra-field", {**CW(TEMEL), "efficiency": "0.8"}),
    GEC("missing-field", {k: v for k, v in CW(TEMEL).items() if k != "effective_rainfall_column"}),
]
