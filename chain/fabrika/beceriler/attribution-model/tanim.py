from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "attribution-model"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split each conversion path value of the shared table among its channels with first-touch, last-touch, "
            "linear and geometric time-decay attribution, exactly, one row per channel. Use it for rule-based "
            "multi-touch attribution tables.")
GOVDE = (
    "Her satırı bir dönüşüm yolu ve dönüşüm değeri olan ortak tablodan, her kanalın ilk temas, son temas, doğrusal "
    "ve zamanla azalan atıf paylarını kanal başına bir satırlık yeni bir tablo olarak hesaplar. Kaynak: kural "
    "tabanlı (sezgisel) çok temaslı atıf modellerinin kamuya açık genel tanımları (belirli bir standart kuruluşu "
    "yoktur). Kaynaktan sapma: zamanla azalan model gün cinsinden yarı ömür yerine temasın dönüşüme sıra "
    "uzaklığına göre geometrik ağırlık (oran^k) kullanır. Konuma dayalı ve veriye dayalı modeller kapsam dışıdır.\n\n"
    "Girdi: `table`, `path_column`, `value_column`, `separator` (boş olmayan metin), `decay_ratio` (ondalık metin, "
    "0 < ρ ≤ 1), `decimals` (JSON tam sayı 0–8) ve çıkış sütun adları `channel_column`, `first_touch_column`, "
    "`last_touch_column`, `linear_column`, `time_decay_column`; on bir alanın hepsi zorunludur, başka alan yoktur. "
    "Kip alanı yoktur: tek çağrı dört modeli birlikte hesaplar.\n\n"
    "- Tablo: her hücre JSON metnidir; sütun ve kanal adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, "
    "kırpma ve Unicode normalleştirmesi yok); yalnız boşluktan oluşan ad geçerlidir, boş ad geçersizdir. "
    "`path_column` ve `value_column` tabloda vardır ve farklıdır; adı geçmeyen sütunlar denetlenmez ve çıkışa "
    "taşınmaz.\n"
    "- Bir satır = bir dönüşüm yolu. Yol hücresi `separator` ile Python `str.split(separator)` gibi bölünür (soldan "
    "sağa, örtüşmesiz); ilk parça ilk temas, son parça dönüşüme en yakın temastır. Parçalar kırpılmaz. Boş parça "
    "(boş yol, baştaki ya da sondaki ayırıcı, art arda iki ayırıcı) girdiyi geçersiz yapar. Ayırıcı geçmeyen yol "
    "tek temaslıdır.\n"
    "- Değer hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır) ve ≥ 0. "
    "Değeri 0 olan yolun kanalları çıkışta yer alır. Aynı yol metni birden çok satırda geçebilir; katkılar "
    "toplanır.\n"
    "- Yolun kanalları soldan sağa c1…cm, değeri v: ilk temas c1'e v; son temas cm'e v; doğrusal her temasa v/m "
    "(aynı kanal iki kez geçerse iki pay alır); zamanla azalan: k = m − j, ağırlık ρ^k, temas payı v·ρ^k/Σρ^k "
    "(ρ = 1 ise doğrusalla aynı). Kanal payı bütün yollardaki temas paylarının toplamıdır.\n"
    "- Hesap kesin kesirle yapılır; yalnız çıktıda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok). Ara yuvarlama ve düzeltme "
    "yoktur; yazılı payların toplamı toplam değerden sapabilir. Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış yeni tablodur: sütunlar sırasıyla `channel_column`, `first_touch_column`, `last_touch_column`, "
    "`linear_column`, `time_decay_column` (birbirinden farklı; girdi tablosundaki adlarla aynı olabilir); en az bir "
    "yolda geçen her kanal için bir satır, kanal adlarının Unicode kod noktası sırasıyla. Satırsız tablo: beş "
    "sütunlu satırsız sonuç; parametreler yine doğrulanır.\n\n"
    "Kural tabanlı atıf payları yalnız tanımlanan dağıtım hesabıdır; nedensel etki ölçüsü, bütçe kararı ya da "
    "yatırım tavsiyesi değildir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç "
    "yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "path_column", "value_column", "separator", "decay_ratio", "decimals", "channel_column",
                 "first_touch_column", "last_touch_column", "linear_column", "time_decay_column"],
    "description": ("Yol tablosu, yol ve değer sütunlarının adları, yol ayırıcısı, azalma oranı, kesir basamağı ve "
                    "beş çıkış sütun adı."),
    "properties": {
        "table": TABLO, "path_column": SUTUN_ADI, "value_column": SUTUN_ADI,
        "separator": {"type": "string", "minLength": 1},
        "decay_ratio": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "channel_column": SUTUN_ADI, "first_touch_column": SUTUN_ADI, "last_touch_column": SUTUN_ADI,
        "linear_column": SUTUN_ADI, "time_decay_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["decay-ratio-fraction", "multi-path", "repeated-channel", "unit-ratio"]
SINIRLAR = ["decay-ratio-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "single-touch", "value-zero"]
UCLAR = ["case-sensitive-channels", "codepoint-order", "duplicate-paths", "empty-parts", "equal-decimal-forms",
         "half-up-tie", "multi-char-separator", "output-name-reuse", "rounding-drift", "separator-literal",
         "unreferenced-columns", "untrimmed-parts", "whitespace-names"]
KAPSAM = {
    "multi-path": "Üç yol (üç, iki ve tek temaslı), ρ 0.5: dört model birlikte; azalan paylar tam sayı çıkar.",
    "repeated-channel": "Aynı kanal yolda iki kez: doğrusal iki pay, azalan iki ağırlığın toplamı; `arama>arama` "
                        "yolunda ilk ve son aynı kanal.",
    "unit-ratio": "ρ = 1: zamanla azalan sütun doğrusalla aynı.",
    "decay-ratio-fraction": "ρ 0.3 = 3/10: ağırlıklar 9/100, 3/10, 1 (tam sayı aritmetiğiyle 9, 30, 100).",
    "decay-ratio-range": "ρ 1 ve 0.00000001 geçerli; `0`, `-0`, `1.00000001` ve JSON sayısı 0.8 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer `0.00000003` kesin bölünür; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı değer ve paylar geçerli; tek modelde 33 basamağa çıkan toplam "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: beş sütunlu satırsız sonuç; satırsızken `decay_ratio` `-0` INVALID_INPUT.",
    "single-touch": "Ayırıcı geçmeyen yol tek temaslı: dört modelde de kanalın payı v.",
    "value-zero": "Değer `0` ve `-0` geçerli, kanalları sıfır paylarla çıkışta; `-0.00000001` INVALID_INPUT.",
    "case-sensitive-channels": "`ARAMA`, `Arama`, `arama` ayrı kanallar; kod noktası sırası `ARAMA` < `Arama` < "
                               "`arama`.",
    "codepoint-order": "Satır sırasından bağımsız kod noktası sırası: `B` < `a10` < `a9` < `z` < `Ç` < U+FF5E < "
                       "U+1F600 (UTF-16 sırası değil).",
    "duplicate-paths": "Aynı yol metni iki satırda: katkılar toplanır.",
    "empty-parts": "Boş yol hücresi, baştaki, sondaki ve art arda ayırıcı INVALID_INPUT.",
    "equal-decimal-forms": "`0100`, `05.50`, `2.000` değerleri ve `0.50` oranı sayısal değerleriyle hesaplanır.",
    "half-up-tie": "Tam yarıda yukarı (`0.125` → `0.13`, `0.015` → `0.02`, `0.005` → `0.01`); `0.12499999` ve "
                   "`0.12500001` yarı değil.",
    "multi-char-separator": "`>>` ayırıcısı örtüşmesiz: `a>>>b` → `a`, `>b`; `c>d>>e` → `c>d`, `e`; `a>>>>b` boş "
                            "parça verir, INVALID_INPUT.",
    "output-name-reuse": "Çıkış sütun adları girdi tablosundaki `yol`, `deger`, `kampanya`, `not` ile aynı olabilir.",
    "rounding-drift": "Değeri 2 olan üç temaslı yolda yazılı doğrusal toplam `2.1`; düzeltme yapılmaz. Beş temaslı "
                      "yolda (v 31) azalan paylar 1, 2, 4, 8, 16 tam çıkar.",
    "separator-literal": "`.` ayırıcısı birebir eşleşir (düzenli ifade değil); `a|b` ve `c>d` tek temaslı kanal adı.",
    "unreferenced-columns": "Adı geçmeyen sütundaki `abc` ve boş hücre denetlenmez, çıkışa taşınmaz; sayı ya da "
                            "`null` hücre yine INVALID_INPUT.",
    "untrimmed-parts": "`arama > eposta` ve `>` ayırıcısı `arama ` ve ` eposta` kanallarını verir; `arama` ve "
                       "`eposta`dan ayrıdır.",
    "whitespace-names": "Yalnız boşluk olan kanal (`a> ` yolundan), yol sütunu adı ve çıkış kanal sütunu adı geçerli.",
}
ORNEK_GECERLI = "multi-path"
ORNEK_GECERSIZ = "consecutive-separators"
OGRETI = ("Her yolun değeri dört modelde ayrı ayrı temaslara bölünür ve kanal başına toplanır: ilk temas en soldaki, "
          "son temas en sağdaki kanala bütün değeri verir; doğrusal eşit böler; zamanla azalan dönüşüme k adım "
          "uzaklıktaki temasa ρ^k ağırlık verir. Hesap kesin kesirledir ve yalnız sonda bir kez yukarı yarımla "
          "yuvarlanır; yazılı paylar toplamı tutmayabilir. Boş yol parçası ya da kurala uymayan tek hücre bütün "
          "girdiyi reddeder.")
KAYNAK = ("Modeller: kural tabanlı çok temaslı atıfın kamuya açık genel tanımları (ilk temas, son temas, doğrusal, "
          "zamanla azalan); belirli bir standart kuruluşu yoktur ve sözleşmedeki geometrik ağırlık ρ^k sapması "
          "uygulanır. Beklenen paylar beceri koşusundan önce elle kesirle hesaplandı; yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile ayrı küçük bir hesap karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her yol için kanallar soldan sağa c1…cm, değer v. İlk temas c1'e v, son temas cm'e v, doğrusal her
temasa v/m, zamanla azalan temas payı v·ρ^k/Σρ^k (k = m − j, en sağdaki temas k = 0). Kanal payları kesin kesir
olarak toplandı, sonra `decimals` basamağına yarımda yukarı yuvarlandı. Sütun sırası her vektörde: kanal, ilk, son,
doğrusal, azalan (aşağıda bu sırayla dört değer). Satırlar kanal adının kod noktası sırasıyla.

Varsayımlar (sözleşme açıkça söylemiyor):
- Ondalık metinler (değer hücresi ve `decay_ratio`) sayısal değerleriyle kullanılır: `0100` = 100, `05.50` = 5.5,
  `0.50` = 0.5.
- 32 tam basamak sınırı her model sütununda ayrı ayrı uygulanır: tek bir modelde (son temas) bir kanalın payı 10^32
  olursa girdi geçersizdir, diğer modeller sınır içinde olsa da.
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazılır ve `2.0` orada `2` olur,
  girdi geçerli hâle gelir. Sözleşmedeki `2.0 geçersiz` maddesi bu yüzden vektörle sınanmaz.

## multi-path
ρ 0.5, decimals 2.
Yol 1 `arama>sosyal>eposta`, v 70: ağırlıklar 1/4, 1/2, 1; Σ 7/4 → arama 70·(1/4)/(7/4) = 10, sosyal 20,
eposta 40. Doğrusal 70/3 her temasa.
Yol 2 `sosyal>eposta`, v 30: ağırlıklar 1/2, 1; Σ 3/2 → sosyal 10, eposta 20. Doğrusal 15.
Yol 3 `eposta`, v 50: dört modelde eposta 50.
arama: ilk 70, son 0, doğrusal 70/3 = 23.333… → 23.33, azalan 10 → 70.00, 0.00, 23.33, 10.00.
eposta: ilk 50, son 70 + 30 + 50 = 150, doğrusal 70/3 + 15 + 50 = 265/3 = 88.333… → 88.33, azalan 40 + 20 + 50 =
110 → 50.00, 150.00, 88.33, 110.00.
sosyal: ilk 30, son 0, doğrusal 70/3 + 15 = 115/3 = 38.333… → 38.33, azalan 20 + 10 = 30 → 30.00, 0.00, 38.33,
30.00.

## repeated-channel
ρ 0.5, decimals 2.
Yol 1 `eposta>arama>eposta>arama`, v 60: k = 3, 2, 1, 0 → ağırlıklar 1/8, 1/4, 1/2, 1; Σ 15/8. eposta
(1. ve 3. temas) 1/8 + 1/2 = 5/8 → 60·(5/8)/(15/8) = 20; arama 1/4 + 1 = 5/4 → 40. Doğrusal her temasa 15:
eposta 30, arama 30. İlk eposta 60, son arama 60.
Yol 2 `arama>arama`, v 10: ilk ve son arama 10; doğrusal 5 + 5 = 10; azalan 10.
arama: 10.00, 70.00, 40.00, 50.00. eposta: 60.00, 0.00, 30.00, 20.00.

## unit-ratio
ρ 1, decimals 3. Bütün ağırlıklar 1, azalan = doğrusal.
Yol 1 `a>b>c`, v 10: her temasa 10/3. Yol 2 `c>a`, v 5: her temasa 5/2.
a: ilk 10, son 5, doğrusal 10/3 + 5/2 = 35/6 = 5.8333… → 5.833 → 10.000, 5.000, 5.833, 5.833.
b: 0.000, 0.000, 10/3 = 3.333… → 3.333, 3.333.
c: ilk 5, son 10, 35/6 → 5.000, 10.000, 5.833, 5.833.

## decay-ratio-fraction
ρ 0.3 = 3/10, decimals 2.
Yol 1 `a>b>c`, v 139: ağırlıklar 9/100, 3/10, 1; ×100: 9, 30, 100; Σ 139 → a 9, b 30, c 100. Doğrusal 139/3.
Yol 2 `c>a`, v 13: ağırlıklar 3/10, 1; ×10: 3, 10; Σ 13 → c 3, a 10. Doğrusal 13/2.
a: ilk 139, son 13, doğrusal 139/3 + 13/2 = 317/6 = 52.8333… → 52.83, azalan 9 + 10 = 19 →
139.00, 13.00, 52.83, 19.00.
b: 0.00, 0.00, 139/3 = 46.333… → 46.33, 30.00.
c: ilk 13, son 139, 317/6 → 52.83, azalan 100 + 3 = 103 → 13.00, 139.00, 52.83, 103.00.

## decay-ratio-min
ρ 0.00000001 = 10^-8 (en küçük pozitif 8 kesirli oran), decimals 8.
Yol 1 `a>b`, v 1: ağırlıklar 10^-8, 1; Σ = 1 + 10^-8. a = 1/(10^8 + 1) = 0.00000000|99999999… → 9. basamaktan
sonrası yarının üstünde → 0.00000001. b = 10^8/(10^8 + 1) = 1 − a = 0.99999999|000000009… → 0.99999999.
Doğrusal 1/2 = 0.50000000.
Yol 2 `c>d>e`, v 1: ağırlıklar 10^-16, 10^-8, 1; Σ = 1 + 10^-8 + 10^-16 = S. c = 10^-16/S < 0.000000005 →
0.00000000. d = 10^-8/S: 10^8·d = 1/S, 1 − 10^-8 < 1/S < 1 → d = 0.00000000|9999999… → 0.00000001.
e = 1/S: 1 − 10^-8 < 1/S < 1 − 10^-8 + 10^-16, 8. basamaktan sonrası 0.5'in altında → 0.99999999.
Doğrusal 1/3 = 0.33333333|3… → 0.33333333.
a: 1.00000000, 0.00000000, 0.50000000, 0.00000001.
b: 0.00000000, 1.00000000, 0.50000000, 0.99999999.
c: 1.00000000, 0.00000000, 0.33333333, 0.00000000.
d: 0.00000000, 0.00000000, 0.33333333, 0.00000001.
e: 0.00000000, 1.00000000, 0.33333333, 0.99999999.

## decimals-zero
ρ 0.5, decimals 0. Yol `a>b`, v 3: ağırlıklar 1/2, 1; Σ 3/2 → a 1, b 2. Doğrusal 3/2 = 1.5 tam yarı → 2 (her
ikisi; yazılı toplam 4). a: 3, 0, 2, 1. b: 0, 3, 2, 2. Noktasız yazım.

## value-zero
ρ 0.5, decimals 1. Yol `a>b` v `0`, yol `c` v `-0` (sıfır), yol `b` v 0.1.
a: dört sütunda 0 → 0.0. b: yalnız `b` yolundan 0.1 → 0.1, 0.1, 0.1, 0.1. c: 0.0 dört sütunda (`-0.0` yazılmaz).

## single-touch
Ayırıcı `.`, ρ 1, decimals 1.
`a.b` v 2: a ve b iki temas; ilk a 2, son b 2, doğrusal ve azalan (ρ 1) 1 ve 1.
`a|b` v 3, `c>d` v 1, `arama` v 12.5: `.` geçmediğinden tek temaslı; kanal adları `a|b`, `c>d`, `arama`; dört
modelde payı v.
Sıra: `a` < `arama` < `a|b` (`r` 114 < `|` 124) < `b` < `c>d`.
a: 2.0, 0.0, 1.0, 1.0. arama: 12.5 ×4. a|b: 3.0 ×4. b: 0.0, 2.0, 1.0, 1.0. c>d: 1.0 ×4.

## no-rows
columns [yol, deger], rows [] → columns [kanal, ilk, son, dogrusal, azalan], rows [].

## integer-digits-max
N = 32 tane 9. ρ 0.5, decimals 0.
Yol `x` v N: x dört sütunda N.
Yol `a>b` v N: ağırlıklar 1/2, 1, Σ 3/2 → a N/3 = 32 tane 3, b 2N/3 = 32 tane 6 (N 3'e tam bölünür). Doğrusal
N/2 = (4 ve otuz tane 9).5 → tam yarı, yukarı → 5·10^31 (5 ve otuz bir 0; 32 basamak).
a: N, 0, 5·10^31, 32 tane 3. b: 0, N, 5·10^31, 32 tane 6. x: N, N, N, N.
Dışı (geçersiz): `a>b` v N ve `b` v 1 → son temas b = N + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
ρ 0.5, decimals 8. Yol `a>b`, v 0.00000003: azalan a 0.00000001, b 0.00000002 (Σ 3/2, tam). Doğrusal
0.000000015 tam yarı → 0.00000002 (her ikisi). a: 0.00000003, 0.00000000, 0.00000002, 0.00000001.
b: 0.00000000, 0.00000003, 0.00000002, 0.00000002. Dışı: değer `0.000000001` (9 kesir) → INVALID_INPUT.

## case-sensitive-channels
Ayırıcı ` > `, ρ 0.5, decimals 2. Yol `Arama > arama > ARAMA`, v 7: ağırlıklar 1/4, 1/2, 1; Σ 7/4 → Arama 1,
arama 2, ARAMA 4. Doğrusal 7/3 = 2.333… → 2.33. İlk Arama 7, son ARAMA 7.
Sıra: `ARAMA` < `Arama` (`R` 82 < `r` 114) < `arama`.
ARAMA: 0.00, 7.00, 2.33, 4.00. Arama: 7.00, 0.00, 2.33, 1.00. arama: 0.00, 0.00, 2.33, 2.00.

## untrimmed-parts
Ayırıcı `>`, ρ 0.5, decimals 2; yol sütununun adı ` ` (tek boşluk), çıkış kanal sütununun adı ` `.
`arama > eposta` v 10 → `arama ` ve ` eposta`: azalan 10/3 ve 20/3, doğrusal 5 ve 5, ilk `arama ` 10, son
` eposta` 10.
`arama>eposta` v 4 → `arama` 4/3, `eposta` 8/3; doğrusal 2 ve 2; ilk arama 4, son eposta 4.
`a> ` v 3 → `a` ve ` ` (tek boşluk kanal): a 1, ` ` 2; doğrusal 1.5 ve 1.5; ilk a 3, son ` ` 3.
Sıra: ` ` < ` eposta` < `a` < `arama` < `arama ` < `eposta`.
` `: 0.00, 3.00, 1.50, 2.00. ` eposta`: 0.00, 10.00, 5.00, 20/3 = 6.666… → 6.67. a: 3.00, 0.00, 1.50, 1.00.
arama: 4.00, 0.00, 2.00, 4/3 → 1.33. `arama `: 10.00, 0.00, 5.00, 10/3 → 3.33. eposta: 0.00, 4.00, 2.00,
8/3 → 2.67.

## multi-char-separator
Ayırıcı `>>`, ρ 0.5, decimals 2.
`a>>>b` v 6: soldan örtüşmesiz bölme → `a`, `>b`. Azalan a 2, `>b` 4; doğrusal 3 ve 3; ilk a 6, son `>b` 6.
`c>d>>e` v 3 → `c>d`, `e`: azalan 1 ve 2; doğrusal 1.5 ve 1.5; ilk `c>d` 3, son e 3.
Sıra: `>b` (62) < `a` < `c>d` < `e`.
>b: 0.00, 6.00, 3.00, 4.00. a: 6.00, 0.00, 3.00, 2.00. c>d: 3.00, 0.00, 1.50, 1.00. e: 0.00, 3.00, 1.50, 2.00.
Geçersiz: `a>>>>b` → `a`, boş, `b` → INVALID_INPUT.

## duplicate-paths
ρ 0.5, decimals 2. Satırlar `a>b` 1, `b>a` 2, `a>b` 3.
`a>b` toplam v 4: azalan a 4/3, b 8/3; doğrusal 2 ve 2; ilk a 4; son b 4.
`b>a` v 2: azalan b 2/3, a 4/3; doğrusal 1 ve 1; ilk b 2; son a 2.
a: 4.00, 2.00, 3.00, 8/3 = 2.666… → 2.67. b: 2.00, 4.00, 3.00, 10/3 = 3.333… → 3.33.

## codepoint-order
ρ 0.5, decimals 0. Yedi tek temaslı yol, satır sırası z 1, U+1F600 2, a9 3, Ç 4, B 5, U+FF5E 6, a10 7.
Kod noktası sırası: B (66) < a10 < a9 (`1` < `9`) < z (122) < Ç (199) < U+FF5E < U+1F600. UTF-16 kod birimi
sırasında U+1F600 (D83D…) U+FF5E'den önce gelirdi; sözleşme kod noktası ister.
Her kanalın dört sütunu kendi değeri: B 5, a10 7, a9 3, z 1, Ç 4, U+FF5E 6, U+1F600 2.

## equal-decimal-forms
ρ `0.50` = 1/2, decimals 2.
`a>b` v `0100` = 100: azalan a 100/3, b 200/3; doğrusal 50 ve 50; ilk a 100; son b 100.
`b` v `05.50` = 5.5; `a` v `2.000` = 2.
a: ilk 100 + 2 = 102, son 2, doğrusal 52, azalan 100/3 + 2 = 106/3 = 35.333… → 102.00, 2.00, 52.00, 35.33.
b: ilk 5.5, son 105.5, doğrusal 55.5, azalan 200/3 + 11/2 = 433/6 = 72.1666… → 5.50, 105.50, 55.50, 72.17.

## rounding-drift
ρ 0.5, decimals 1.
`a>b>c` v 2: azalan 2/7, 4/7, 8/7 = 0.2857…, 0.5714…, 1.1428… → 0.3, 0.6, 1.1 (yazılı toplam 2.0); doğrusal
2/3 = 0.666… → 0.7 her biri (yazılı toplam 2.1, değer 2; düzeltme yok).
`p1>p2>p3>p4>p5` v 31: ağırlıklar 1/16, 1/8, 1/4, 1/2, 1; Σ 31/16 → 1, 2, 4, 8, 16; doğrusal 31/5 = 6.2.
a: 2.0, 0.0, 0.7, 0.3. b: 0.0, 0.0, 0.7, 0.6. c: 0.0, 2.0, 0.7, 1.1.
p1: 31.0, 0.0, 6.2, 1.0. p2: 0.0, 0.0, 6.2, 2.0. p3: 0.0, 0.0, 6.2, 4.0. p4: 0.0, 0.0, 6.2, 8.0.
p5: 0.0, 31.0, 6.2, 16.0.

## unreferenced-columns
Sütunlar kampanya, yol, deger, not; kampanya ve not hücreleri (boş, `abc`, `x`) denetlenmez. Çıkış adları:
kanal sütunu `yol`, ilk `deger`, son `kampanya`, doğrusal `not`, azalan `azalan` (girdi adlarıyla aynı olabilir).
ρ 0.5, decimals 1. `a>b` v 4: azalan a 4/3, b 8/3; doğrusal 2 ve 2; ilk a 4, son b 4. `b` v 1: b dört sütunda 1.
a: 4.0, 0.0, 2.0, 4/3 = 1.333… → 1.3. b: 1.0, 5.0, 3.0, 8/3 + 1 = 11/3 = 3.666… → 3.7.

## half-up-tie
ρ 0.5, decimals 2.
`a` v 0.125 → 0.13 dört sütunda (tam yarı, yukarı).
`b>c` v 0.25: ilk b 0.25, son c 0.25; doğrusal 0.125 → 0.13 her biri; azalan b 0.25/3 = 0.08333… → 0.08,
c 0.5/3 = 0.1666… → 0.17.
`d` v 0.12499999 → 0.12 (yarının altında). `e` v 0.12500001 → 0.13 (yarının üstünde).
`f>g` v 0.015: ilk f 0.015 → 0.02, son g 0.02; doğrusal 0.0075 → 0.01; azalan f 0.005 tam yarı → 0.01, g 0.01.
a: 0.13 ×4. b: 0.25, 0.00, 0.13, 0.08. c: 0.00, 0.25, 0.13, 0.17. d: 0.12 ×4. e: 0.13 ×4.
f: 0.02, 0.00, 0.01, 0.01. g: 0.00, 0.02, 0.01, 0.01.
"""

OUT = ["kanal", "ilk", "son", "dogrusal", "azalan"]
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
YD = ["yol", "deger"]


def B(tablo, ayirici, oran, ondalik, yol="yol", deger="deger", adlar=OUT):
    return {"table": tablo, "path_column": yol, "value_column": deger, "separator": ayirici, "decay_ratio": oran,
            "decimals": ondalik, "channel_column": adlar[0], "first_touch_column": adlar[1],
            "last_touch_column": adlar[2], "linear_column": adlar[3], "time_decay_column": adlar[4]}


SONUC = lambda satirlar, adlar=OUT: {"table": T(adlar, satirlar)}  # noqa: E731
DORT = lambda kanal, deger: [kanal, deger, deger, deger, deger]  # noqa: E731
N = "9" * 32
YARIM31 = "5" + "0" * 31
UC32 = "3" * 32
ALTI32 = "6" * 32
TEMEL = T(YD, [["arama>eposta", "10"], ["eposta", "5"]])
VEKTORLER = [
    # bölümler
    {"id": "multi-path", "case": "typical", "covers": ["multi-path"], "oracle": "multi-path",
     "input": B(T(YD, [["arama>sosyal>eposta", "70"], ["sosyal>eposta", "30"], ["eposta", "50"]]), ">", "0.5", 2),
     "expected": SONUC([["arama", "70.00", "0.00", "23.33", "10.00"], ["eposta", "50.00", "150.00", "88.33", "110.00"],
                        ["sosyal", "30.00", "0.00", "38.33", "30.00"]])},
    {"id": "repeated-channel", "case": "typical", "covers": ["repeated-channel"], "oracle": "repeated-channel",
     "input": B(T(YD, [["eposta>arama>eposta>arama", "60"], ["arama>arama", "10"]]), ">", "0.5", 2),
     "expected": SONUC([["arama", "10.00", "70.00", "40.00", "50.00"], ["eposta", "60.00", "0.00", "30.00", "20.00"]])},
    {"id": "unit-ratio", "case": "typical", "covers": ["decay-ratio-range", "unit-ratio"], "oracle": "unit-ratio",
     "input": B(T(YD, [["a>b>c", "10"], ["c>a", "5"]]), ">", "1", 3),
     "expected": SONUC([["a", "10.000", "5.000", "5.833", "5.833"], ["b", "0.000", "0.000", "3.333", "3.333"],
                        ["c", "5.000", "10.000", "5.833", "5.833"]])},
    {"id": "decay-ratio-fraction", "case": "typical", "covers": ["decay-ratio-fraction"],
     "oracle": "decay-ratio-fraction",
     "input": B(T(YD, [["a>b>c", "139"], ["c>a", "13"]]), ">", "0.3", 2),
     "expected": SONUC([["a", "139.00", "13.00", "52.83", "19.00"], ["b", "0.00", "0.00", "46.33", "30.00"],
                        ["c", "13.00", "139.00", "52.83", "103.00"]])},
    # sınırlar
    {"id": "decay-ratio-min", "case": "boundary", "covers": ["decay-ratio-range", "decimals-range"],
     "oracle": "decay-ratio-min",
     "input": B(T(YD, [["a>b", "1"], ["c>d>e", "1"]]), ">", "0.00000001", 8),
     "expected": SONUC([["a", "1.00000000", "0.00000000", "0.50000000", "0.00000001"],
                        ["b", "0.00000000", "1.00000000", "0.50000000", "0.99999999"],
                        ["c", "1.00000000", "0.00000000", "0.33333333", "0.00000000"],
                        ["d", "0.00000000", "0.00000000", "0.33333333", "0.00000001"],
                        ["e", "0.00000000", "1.00000000", "0.33333333", "0.99999999"]])},
    {"id": "decay-ratio-zero", "case": "invalid", "covers": ["decay-ratio-range"], "oracle": "sozlesme",
     "input": B(TEMEL, ">", "0", 2)},
    {"id": "decay-ratio-above-one", "case": "invalid", "covers": ["decay-ratio-range"], "oracle": "sozlesme",
     "input": B(TEMEL, ">", "1.00000001", 2)},
    {"id": "decay-ratio-number", "case": "invalid", "covers": ["decay-ratio-range"], "oracle": "sozlesme",
     "input": B(TEMEL, ">", 0.8, 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-zero",
     "input": B(T(YD, [["a>b", "3"]]), ">", "0.5", 0),
     "expected": SONUC([["a", "3", "0", "2", "1"], ["b", "0", "3", "2", "2"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEMEL, ">", "0.5", 9)},
    {"id": "value-zero", "case": "boundary", "covers": ["value-zero"], "oracle": "value-zero",
     "input": B(T(YD, [["a>b", "0"], ["c", "-0"], ["b", "0.1"]]), ">", "0.5", 1),
     "expected": SONUC([DORT("a", "0.0"), DORT("b", "0.1"), DORT("c", "0.0")])},
    {"id": "value-below-zero", "case": "invalid", "covers": ["value-zero"], "oracle": "sozlesme",
     "input": B(T(YD, [["a>b", "0"], ["c", "-0.00000001"]]), ">", "0.5", 1)},
    {"id": "single-touch", "case": "boundary", "covers": ["separator-literal", "single-touch"],
     "oracle": "single-touch",
     "input": B(T(YD, [["a.b", "2"], ["a|b", "3"], ["c>d", "1"], ["arama", "12.5"]]), ".", "1", 1),
     "expected": SONUC([["a", "2.0", "0.0", "1.0", "1.0"], DORT("arama", "12.5"), DORT("a|b", "3.0"),
                        ["b", "0.0", "2.0", "1.0", "1.0"], DORT("c>d", "1.0")])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(YD, []), ">", "0.5", 2), "expected": SONUC([])},
    {"id": "no-rows-bad-decay-ratio", "case": "invalid", "covers": ["decay-ratio-range", "no-rows"],
     "oracle": "sozlesme", "input": B(T(YD, []), ">", "-0", 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(YD, [["x", N], ["a>b", N]]), ">", "0.5", 0),
     "expected": SONUC([["a", N, "0", YARIM31, UC32], ["b", "0", N, YARIM31, ALTI32], DORT("x", N)])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(YD, [["a>b", N], ["b", "1"]]), ">", "0.5", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(T(YD, [["a>b", "0.00000003"]]), ">", "0.5", 8),
     "expected": SONUC([["a", "0.00000003", "0.00000000", "0.00000002", "0.00000001"],
                        ["b", "0.00000000", "0.00000003", "0.00000002", "0.00000002"]])},
    {"id": "value-fraction-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(YD, [["a>b", "0.00000003"], ["a", "0.000000001"]]), ">", "0.5", 8)},
    # uçlar
    {"id": "case-sensitive-channels", "case": "edge", "covers": ["case-sensitive-channels", "multi-char-separator"],
     "oracle": "case-sensitive-channels",
     "input": B(T(YD, [["Arama > arama > ARAMA", "7"]]), " > ", "0.5", 2),
     "expected": SONUC([["ARAMA", "0.00", "7.00", "2.33", "4.00"], ["Arama", "7.00", "0.00", "2.33", "1.00"],
                        ["arama", "0.00", "0.00", "2.33", "2.00"]])},
    {"id": "untrimmed-parts", "case": "edge", "covers": ["untrimmed-parts", "whitespace-names"],
     "oracle": "untrimmed-parts",
     "input": B(T([" ", "deger"], [["arama > eposta", "10"], ["arama>eposta", "4"], ["a> ", "3"]]), ">", "0.5", 2,
                yol=" ", adlar=[" ", "ilk", "son", "dogrusal", "azalan"]),
     "expected": SONUC([[" ", "0.00", "3.00", "1.50", "2.00"], [" eposta", "0.00", "10.00", "5.00", "6.67"],
                        ["a", "3.00", "0.00", "1.50", "1.00"], ["arama", "4.00", "0.00", "2.00", "1.33"],
                        ["arama ", "10.00", "0.00", "5.00", "3.33"], ["eposta", "0.00", "4.00", "2.00", "2.67"]],
                       [" ", "ilk", "son", "dogrusal", "azalan"])},
    {"id": "multi-char-separator", "case": "edge", "covers": ["multi-char-separator"],
     "oracle": "multi-char-separator",
     "input": B(T(YD, [["a>>>b", "6"], ["c>d>>e", "3"]]), ">>", "0.5", 2),
     "expected": SONUC([[">b", "0.00", "6.00", "3.00", "4.00"], ["a", "6.00", "0.00", "3.00", "2.00"],
                        ["c>d", "3.00", "0.00", "1.50", "1.00"], ["e", "0.00", "3.00", "1.50", "2.00"]])},
    {"id": "overlapping-separator-empty-part", "case": "invalid", "covers": ["empty-parts", "multi-char-separator"],
     "oracle": "sozlesme", "input": B(T(YD, [["a>>>b", "6"], ["a>>>>b", "3"]]), ">>", "0.5", 2)},
    {"id": "duplicate-paths", "case": "edge", "covers": ["duplicate-paths"], "oracle": "duplicate-paths",
     "input": B(T(YD, [["a>b", "1"], ["b>a", "2"], ["a>b", "3"]]), ">", "0.5", 2),
     "expected": SONUC([["a", "4.00", "2.00", "3.00", "2.67"], ["b", "2.00", "4.00", "3.00", "3.33"]])},
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order"], "oracle": "codepoint-order",
     "input": B(T(YD, [["z", "1"], ["\U0001F600", "2"], ["a9", "3"], ["Ç", "4"], ["B", "5"], ["\uff5e", "6"],
                       ["a10", "7"]]), ">", "0.5", 0),
     "expected": SONUC([DORT("B", "5"), DORT("a10", "7"), DORT("a9", "3"), DORT("z", "1"), DORT("Ç", "4"),
                        DORT("\uff5e", "6"), DORT("\U0001F600", "2")])},
    {"id": "empty-path-cell", "case": "invalid", "covers": ["empty-parts"], "oracle": "sozlesme",
     "input": B(T(YD, [["arama", "10"], ["", "5"]]), ">", "0.5", 2)},
    {"id": "consecutive-separators", "case": "invalid", "covers": ["empty-parts"], "oracle": "sozlesme",
     "input": B(T(YD, [["arama", "10"], ["arama>>eposta", "5"]]), ">", "0.5", 2)},
    {"id": "leading-separator", "case": "invalid", "covers": ["empty-parts"], "oracle": "sozlesme",
     "input": B(T(YD, [["arama", "10"], [">arama", "5"]]), ">", "0.5", 2)},
    {"id": "trailing-separator", "case": "invalid", "covers": ["empty-parts"], "oracle": "sozlesme",
     "input": B(T(YD, [["arama", "10"], ["arama>", "5"]]), ">", "0.5", 2)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(YD, [["a>b", "0100"], ["b", "05.50"], ["a", "2.000"]]), ">", "0.50", 2),
     "expected": SONUC([["a", "102.00", "2.00", "52.00", "35.33"], ["b", "5.50", "105.50", "55.50", "72.17"]])},
    {"id": "value-not-decimal", "case": "invalid", "covers": ["equal-decimal-forms"], "oracle": "sozlesme",
     "input": B(T(YD, [["arama", "10"], ["eposta", " 10"]]), ">", "0.5", 2)},
    {"id": "rounding-drift", "case": "edge", "covers": ["rounding-drift"], "oracle": "rounding-drift",
     "input": B(T(YD, [["a>b>c", "2"], ["p1>p2>p3>p4>p5", "31"]]), ">", "0.5", 1),
     "expected": SONUC([["a", "2.0", "0.0", "0.7", "0.3"], ["b", "0.0", "0.0", "0.7", "0.6"],
                        ["c", "0.0", "2.0", "0.7", "1.1"], ["p1", "31.0", "0.0", "6.2", "1.0"],
                        ["p2", "0.0", "0.0", "6.2", "2.0"], ["p3", "0.0", "0.0", "6.2", "4.0"],
                        ["p4", "0.0", "0.0", "6.2", "8.0"], ["p5", "0.0", "31.0", "6.2", "16.0"]])},
    {"id": "unreferenced-columns", "case": "edge", "covers": ["output-name-reuse", "unreferenced-columns"],
     "oracle": "unreferenced-columns",
     "input": B(T(["kampanya", "yol", "deger", "not"], [["", "a>b", "4", "abc"], ["x", "b", "1", ""]]), ">", "0.5", 1,
                adlar=["yol", "deger", "kampanya", "not", "azalan"]),
     "expected": SONUC([["a", "4.0", "0.0", "2.0", "1.3"], ["b", "1.0", "5.0", "3.0", "3.7"]],
                       ["yol", "deger", "kampanya", "not", "azalan"])},
    {"id": "cell-not-string", "case": "invalid", "covers": ["unreferenced-columns"], "oracle": "sozlesme",
     "input": B(T(["yol", "deger", "not"], [["a>b", "4", "abc"], ["b", "1", None]]), ">", "0.5", 1)},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(YD, [["a", "0.125"], ["b>c", "0.25"], ["d", "0.12499999"], ["e", "0.12500001"], ["f>g", "0.015"]]),
                ">", "0.5", 2),
     "expected": SONUC([DORT("a", "0.13"), ["b", "0.25", "0.00", "0.13", "0.08"], ["c", "0.00", "0.25", "0.13", "0.17"],
                        DORT("d", "0.12"), DORT("e", "0.13"), ["f", "0.02", "0.00", "0.01", "0.01"],
                        ["g", "0.00", "0.02", "0.01", "0.01"]])},
    # önkoşullar ve şema
    {"id": "separator-empty", "case": "invalid", "covers": ["separator-literal"], "oracle": "sozlesme",
     "input": B(TEMEL, "", "0.5", 2)},
    {"id": "duplicate-output-names", "case": "invalid", "covers": ["output-name-reuse"], "oracle": "sozlesme",
     "input": B(TEMEL, ">", "0.5", 2, adlar=["kanal", "ilk", "son", "ilk", "azalan"])},
    {"id": "path-equals-value-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(YD, [["10", "10"]]), ">", "0.5", 2, yol="deger")},
    {"id": "value-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEMEL, ">", "0.5", 2, deger="tutar")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(TEMEL, ">", "0.5", 2), "mode": "linear"}},
]
