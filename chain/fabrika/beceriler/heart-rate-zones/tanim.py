from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "heart-rate-zones"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute one Karvonen heart rate reserve target zone per row from age and resting heart rate, with "
            "maximum heart rate 220 minus age, exactly, and append its lower and upper bpm as two new columns.")
GOVDE = (
    "Her satırda yaş ve dinlenik nabızdan Karvonen (yedek nabız) yöntemiyle tek bir hedef nabız bölgesinin alt ve "
    "üst sınırını vuruş/dakika (bpm) olarak hesaplar ve bunları `lower_column` ve `upper_column` adlarıyla "
    "tablonun en sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: Karvonen ve ark. 1957 yedek nabız "
    "yöntemi ve Fox ve ark. 1971 \"220 − yaş\" en yüksek nabız tahmini.\n\n"
    "Kapsam: tıbbi değerlendirme, egzersiz reçetesi, antrenman programı ya da sağlık tavsiyesi değildir. Çıktı "
    "yalnız formülün verdiği iki sayıdır; bölge adı, güvenli/güvensiz yargısı ya da yoğunluk önerisi üretilmez. "
    "En yüksek nabız yalnız 220 − yaş ile tahmin edilir; başka tahminler ve ölçülmüş en yüksek nabız kapsam "
    "dışıdır. Bir çağrı tek bölge hesaplar; beş bölge isteyen zincir beceriyi beş kez, başka yüzde çiftleri ve "
    "başka yeni sütun adlarıyla çağırır. Komşu bölgelerin ortak sınır yüzdesi iki çağrıda aynı nabzı verir.\n\n"
    "Girdi: `table`, `age_column`, `resting_hr_column`, `lower_percent`, `upper_percent`, `lower_column`, "
    "`upper_column`; yedisi de zorunlu, başka alan yoktur.\n\n"
    "- Yaş ve dinlenik nabız hücreleri tam sayı metnidir (`^[0-9]{1,32}$`; nokta, işaret, boşluk yok; baştaki "
    "sıfır kabul edilir, `040` = 40). 10 ≤ yaş ≤ 100 ve 30 ≤ dinlenik ≤ 120 (uçlar dahil).\n"
    "- M = 220 − yaş; yedek nabız R = M − dinlenik > 0 olmalıdır (dinlenik ≥ M ise bütün girdi geçersizdir; "
    "dinlenik = M − 1 geçerlidir).\n"
    "- `lower_percent` ve `upper_percent` JSON tam sayılarıdır ve 0 < `lower_percent` < `upper_percent` ≤ 100; "
    "satır olmasa da doğrulanır.\n"
    "- Hedef = H + R × p / 100, kesin kesirle; tam sayı bpm'ye `half_up` ile (tam yarıda yukarı) yuvarlanır ve "
    "baştaki sıfırsız tam sayı metni olarak yazılır. `upper_percent` 100 ise üst sınır M'dir. En yüksek nabız ve "
    "yedek nabız çıktıya yazılmaz.\n"
    "- Çıkış sütunları: girdi sütunları aynı sırayla, sonra `lower_column`, sonra `upper_column`. Satırsız "
    "tablo: iki sütun adı eklenir, `rows` boş dizidir.\n\n"
    "Önkoşullar: istekteki dört ad boş değildir ve yalnız boşluk karakterlerinden oluşmaz; eşleşme harf duyarlı, "
    "kırpmasız dizgi eşitliğidir. `age_column` ve `resting_hr_column` tabloda vardır ve farklıdır; "
    "`lower_column` ve `upper_column` tabloda yoktur ve farklıdır; her satır başlık genişliğindedir, her hücre "
    "dizgidir. Adı geçmeyen sütunlar denetlenmez; yinelenen satırlar her biri bağımsız hesaplanır. Kurala uymayan "
    "tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
_YUZDE = {"type": "integer", "minimum": 1, "maximum": 100}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "age_column", "resting_hr_column", "lower_percent", "upper_percent", "lower_column",
                 "upper_column"],
    "description": "Tablo, yaş ve dinlenik nabız sütunlarının adları, bölgenin alt ve üst yüzdesi (yedek nabız "
                   "yüzdesi) ve iki yeni sütun adı.",
    "properties": {
        "table": TABLO, "age_column": SUTUN_ADI, "resting_hr_column": SUTUN_ADI,
        "lower_percent": _YUZDE, "upper_percent": _YUZDE,
        "lower_column": SUTUN_ADI, "upper_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["member-table", "zone-percent-pairs"]
SINIRLAR = ["age-range", "integer-text-max", "no-rows", "percent-order", "percent-range", "reserve-positive",
            "resting-range"]
UCLAR = ["adjacent-zones", "column-order", "duplicate-rows", "half-up-tie", "leading-zeros", "names-exact-match",
         "not-a-tie", "unnamed-columns", "upper-is-max"]
KAPSAM = {
    "member-table": "Üye ölçüm tablosu (kod, şube, yaş, dinlenik, tarih), yüzde 65–75; adı geçmeyen sütunlar "
                    "aynen taşınır.",
    "zone-percent-pairs": "Aynı dört kişilik tablo üç ayrı çağrıda: 50–60, 60–70 ve 90–100 yüzde çiftleri, her "
                          "çağrıda başka yeni sütun adları.",
    "age-range": "Yaş 10 ve 100 geçerli; 9 ve 101 INVALID_INPUT.",
    "resting-range": "Dinlenik 30 ve 120 (yaş 99) geçerli; 29 ve 121 INVALID_INPUT.",
    "reserve-positive": "Dinlenik = M − 1 (yaş 100 dinlenik 119, yaş 99 dinlenik 120) geçerli; dinlenik = M (yaş "
                        "100, dinlenik 120) INVALID_INPUT.",
    "percent-range": "`lower_percent` 1 ve `upper_percent` 100 geçerli; `lower_percent` 0 ve `upper_percent` 101 "
                     "INVALID_INPUT.",
    "percent-order": "`lower_percent` = `upper_percent` − 1 (69–70) geçerli; eşit (70–70) ve ters (80–70) "
                     "INVALID_INPUT.",
    "integer-text-max": "Baştaki sıfırlarla 32 haneli yaş ve dinlenik metni geçerli; 33 hane INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir, `rows` boş; `lower_percent` 0 satırsız da INVALID_INPUT.",
    "half-up-tie": "Tam yarı yukarı: 125.5 → 126, 122.5 → 123, 143.5 → 144, 97.5 → 98, 120.5 → 121.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan: 131.49 → 131, 120.51 → 121, 134.49 → 134, 197.51 → 198, "
                 "110.01 → 110, 168.99 → 169.",
    "leading-zeros": "`040`, `060`, `025`, `072`, `0100`, `0119` sayısal değeriyle hesaplanır; hücreler olduğu "
                     "gibi kalır, yeni hücreler baştaki sıfırsız yazılır.",
    "names-exact-match": "`HR_ALT` ve `HR_UST` sütunları varken `hr_alt` ve `hr_ust` yeni ad olarak geçerli; "
                         "`age_column` `Yas` iken tablo sütunu `yas` INVALID_INPUT.",
    "unnamed-columns": "Adı geçmeyen sütunlarda boş, yalnız boşluklu ve sayısal olmayan metin denetlenmez; sayı "
                       "türünde hücre INVALID_INPUT.",
    "duplicate-rows": "Aynı üye kodu ve aynı değerler iki satırda: her satır bağımsız hesaplanır, birleştirilmez.",
    "column-order": "Yeni sütunlar `lower_column` sonra `upper_column` sırasıyla eklenir; adların alfabetik "
                    "sırası (`z_alt`, `a_ust`) bunu değiştirmez.",
    "adjacent-zones": "50–60 çağrısının üst sınırı ile 60–70 çağrısının alt sınırı her satırda aynı nabızdır.",
    "upper-is-max": "`upper_percent` 100 ise üst sınır M = 220 − yaş.",
}
ORNEK_GECERLI = "member-table"
ORNEK_GECERSIZ = "age-below-min"
OGRETI = ("Karvonen yönteminde hedef nabız, dinlenik nabza yedek nabzın (en yüksek nabız eksi dinlenik nabız) "
          "istenen yüzdesi eklenerek bulunur; en yüksek nabız 220 − yaş ile tahmin edilir. Hesap kesin kesirle "
          "yapılır ve her sınır yalnız sonda bir kez, tam yarıda yukarı, tam sayı bpm'ye yuvarlanır. Yedek nabız "
          "sıfır ya da eksiyse, tek bir satırda bile olsa, bütün girdi geçersizdir.")
KAYNAK = ("Yöntem: Karvonen, Kentala ve Mustala 1957 yedek nabız (heart rate reserve) yöntemi; en yüksek nabız "
          "tahmini Fox, Naughton ve Haskell 1971 \"220 − yaş\". Atıflar sözleşmede olduğu gibi bellekten, "
          "doğrulanmadı; formül ve katsayılar sayısal olgudur, kılavuz metni ya da bölge tablosu kopyalanmadı. "
          "Beklenen sınırlar beceri koşusundan önce elle hesaplandı (M, R, R × p / 100, toplam, yarımla "
          "karşılaştırma); ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin değer ve yarım "
          "farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satır için: M = 220 − yaş, R = M − dinlenik, sınır = dinlenik + R × p / 100 (kesin), sonra
tam sayıya `half_up` (kesir kısmı ≥ 0.5 ise yukarı, < 0.5 ise aşağı; sonuçlar hep pozitif). Yazım baştaki
sıfırsız tam sayı metni. Yeni sütunlar en sona, önce alt sonra üst.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Dinlenik > M durumu geçerli aralıklarda oluşamaz: en küçük M 120 (yaş 100), en büyük dinlenik 120; bu yüzden
  yalnız dinlenik = M sınanır.
- `lower_percent` için `60.0` (JSON kesirli yazım) geçersizdir, ama `tests/vectors.json` JCS ile yazıldığından
  `60.0` dosyada `60` olur ve girdi geçerli hâle gelir; bu kural vektörle sınanmaz.
- İstekte yinelenen anahtar `INVALID_JSON` hatasıdır; JSON nesnesi olarak yazılan vektörde ifade edilemez,
  sınanmaz.
- İstekteki anahtar sırası çıktıyı değiştirmez; vektör dosyası anahtarları JCS ile sıraladığından farklı anahtar
  sırası sınanamaz. Yerine adların alfabetik sırasının çıktı sırasını değiştirmediği sınanır (`column-order`).
- Desen sonu: hücrenin sonunda satır sonu karakteri (`"40\\n"`) olduğunda ne olacağı sözleşmede açık değil
  (Python `re` `$` satır sonundan önce de eşleşir); sınanmaz.
- Tablodaki (istekte adı geçmeyen) sütun adlarının yalnız boşluk olması hakkında kural yok; sınanmaz.

## member-table
Yüzde 65–75, yeni sütunlar hedef_alt, hedef_ust. sube ve olcum_tarihi denetlenmez.
K-101 yaş 44, dinlenik 63: M 176, R 113. Alt 63 + 73.45 = 136.45 → 136. Üst 63 + 84.75 = 147.75 → 148.
K-102 yaş 31, dinlenik 75: M 189, R 114. Alt 75 + 74.1 = 149.1 → 149. Üst 75 + 85.5 = 160.5 → tam yarı → 161.
K-103 yaş 58, dinlenik 52: M 162, R 110. Alt 52 + 71.5 = 123.5 → 124. Üst 52 + 82.5 = 134.5 → 135.
K-104 yaş 69, dinlenik 88: M 151, R 63. Alt 88 + 40.95 = 128.95 → 129. Üst 88 + 47.25 = 135.25 → 135.

## zone-percent-pairs
Tablo (uye, yas, dinlenik): A 35/65 (M 185, R 120); B 48/70 (M 172, R 102); C 61/54 (M 159, R 105);
D 52/59 (M 168, R 109).
50–60 (z1_alt, z1_ust): A 65 + 60 = 125, 65 + 72 = 137. B 70 + 51 = 121, 70 + 61.2 = 131.2 → 131.
C 54 + 52.5 = 106.5 → 107, 54 + 63 = 117. D 59 + 54.5 = 113.5 → 114, 59 + 65.4 = 124.4 → 124.
60–70 (z2_alt, z2_ust): A 137, 65 + 84 = 149. B 131, 70 + 71.4 = 141.4 → 141. C 117, 54 + 73.5 = 127.5 → 128.
D 124, 59 + 76.3 = 135.3 → 135.
90–100 (z5_alt, z5_ust): A 65 + 108 = 173, 185. B 70 + 91.8 = 161.8 → 162, 172. C 54 + 94.5 = 148.5 → 149, 159.
D 59 + 98.1 = 157.1 → 157, 168.

## adjacent-zones
50–60 çağrısının üst sütunu ile 60–70 çağrısının alt sütunu her satırda aynı: 137, 131, 117, 124 (yüzde 60
ikisinde de aynı kesin değeri, aynı yuvarlamayı verir).

## upper-is-max
upper_percent 100 olan her satırda üst = M: 90–100 çağrısında 185, 172, 159, 168; percent-range
vektöründe 175 ve 200.

## age-range
Yüzde 40–80, sütunlar alt, ust. Yaş 10, dinlenik 45: M 210, R 165; 45 + 66 = 111; 45 + 132 = 177.
Yaş 100, dinlenik 60: M 120, R 60; 60 + 24 = 84; 60 + 48 = 108.
Yaş 9 ve 101 (ikinci satırda, ilk satır geçerli) → INVALID_INPUT.

## resting-range
Yüzde 40–80. Yaş 40, dinlenik 30: M 180, R 150; 30 + 60 = 90; 30 + 120 = 150.
Yaş 99, dinlenik 120: M 121, R 1; 120 + 0.4 = 120.4 → 120; 120 + 0.8 = 120.8 → 121.
Dinlenik 29 (yaş 40) ve 121 (yaş 50, M 170 olduğundan yedek nabız pozitif olurdu) → INVALID_INPUT.

## reserve-positive
Yüzde 50–99. Yaş 100, dinlenik 119: M 120, R 1; 119 + 0.5 = 119.5 → 120; 119 + 0.99 = 119.99 → 120.
Yaş 99, dinlenik 120: M 121, R 1; 120.5 → 121; 120.99 → 121.
Yaş 98, dinlenik 120: M 122, R 2; 120 + 1 = 121; 120 + 1.98 = 121.98 → 122.
Yaş 100, dinlenik 120: M 120, R 0 → INVALID_INPUT (ilk satır geçerli olsa da).

## percent-range
Yüzde 1–100. Yaş 45, dinlenik 62: M 175, R 113; 62 + 1.13 = 63.13 → 63; 62 + 113 = 175 = M.
Yaş 20, dinlenik 50: M 200, R 150; 50 + 1.5 = 51.5 → tam yarı → 52; 200 = M.
lower_percent 0 ve upper_percent 101 → INVALID_INPUT.

## percent-order
Yüzde 69–70. Yaş 45, dinlenik 62: R 113; 62 + 77.97 = 139.97 → 140; 62 + 79.1 = 141.1 → 141.
Yaş 20, dinlenik 50: R 150; 50 + 103.5 = 153.5 → 154; 50 + 105 = 155.
70–70 ve 80–70 → INVALID_INPUT.

## integer-text-max
Yüzde 60–70. Yaş hücresi 30 sıfır + `40` (32 hane) = 40, dinlenik 30 sıfır + `60` = 60: M 180, R 120;
60 + 72 = 132; 60 + 84 = 144. Yaş 29 sıfır + `100` (32 hane) = 100, dinlenik 30 sıfır + `75` = 75: M 120, R 45;
75 + 27 = 102; 75 + 31.5 = 106.5 → 107. Hücreler olduğu gibi kalır.
31 sıfır + `40` (33 hane) → INVALID_INPUT (desen 1–32 hane).

## no-rows
columns [yas, dinlenik], rows [], yüzde 70–80, sütunlar z3_alt, z3_ust → columns [yas, dinlenik, z3_alt, z3_ust],
rows []. Satırsızken lower_percent 0 → INVALID_INPUT.

## half-up-tie
Yüzde 50–70, sütunlar alt, ust.
Yaş 30, dinlenik 61: M 190, R 129; 61 + 64.5 = 125.5 → 126; 61 + 90.3 = 151.3 → 151.
Yaş 45, dinlenik 70: M 175, R 105; 70 + 52.5 = 122.5 → 123; 70 + 73.5 = 143.5 → 144.
Yaş 65, dinlenik 40: M 155, R 115; 40 + 57.5 = 97.5 → 98; 40 + 80.5 = 120.5 → 121.

## not-a-tie
Yüzde 51–99, sütunlar alt, ust.
Yaş 40, dinlenik 81: M 180, R 99; 81 + 50.49 = 131.49 → 131; 81 + 98.01 = 179.01 → 179.
Yaş 50, dinlenik 69: M 170, R 101; 69 + 51.51 = 120.51 → 121; 69 + 99.99 = 168.99 → 169.
Yaş 21, dinlenik 50: M 199, R 149; 50 + 75.99 = 125.99 → 126; 50 + 147.51 = 197.51 → 198.
Yaş 85, dinlenik 84: M 135, R 51; 84 + 26.01 = 110.01 → 110; 84 + 50.49 = 134.49 → 134.

## leading-zeros
Yüzde 60–70. `040`/`060` = 40/60: M 180, R 120; 132; 144. `025`/`072` = 25/72: M 195, R 123;
72 + 73.8 = 145.8 → 146; 72 + 86.1 = 158.1 → 158. `0100`/`0119` = 100/119: M 120, R 1; 119.6 → 120;
119.7 → 120.

## names-exact-match
Tabloda HR_ALT, HR_UST var; yeni adlar hr_alt, hr_ust (harf duyarlı, farklı ad). Yüzde 60–80.
Yaş 36, dinlenik 68: M 184, R 116; 68 + 69.6 = 137.6 → 138; 68 + 92.8 = 160.8 → 161.
age_column `Yas`, tablo sütunu `yas` → INVALID_INPUT.

## unnamed-columns
Sütunlar uye, not, yas, dinlenik, kilo; not ve kilo denetlenmez (`""`, `" "`, `12.5`, `abc`, `-`). Yüzde 70–80.
U-7 yaş 42, dinlenik 66: M 178, R 112; 66 + 78.4 = 144.4 → 144; 66 + 89.6 = 155.6 → 156 (iki satırda aynı).
U-8 yaş 57, dinlenik 61: M 163, R 102; 61 + 71.4 = 132.4 → 132; 61 + 81.6 = 142.6 → 143.
Adı geçmeyen sütunda sayı türünde (dizgi olmayan) hücre → INVALID_INPUT.

## duplicate-rows
U-7 iki satırda aynı yaş ve dinlenikle: iki satır da 144, 156; satırlar birleştirilmez, sıra korunur.

## column-order
lower_column z_alt, upper_column a_ust; yüzde 60–75. Yaş 50, dinlenik 60: M 170, R 110; 60 + 66 = 126;
60 + 82.5 = 142.5 → 143. Sütunlar [yas, dinlenik, z_alt, a_ust] (alfabetik değil, alt önce).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731


def B(tablo, alt, ust, alt_ad="alt", ust_ad="ust", yas="yas", dinlenik="dinlenik"):
    return {"table": tablo, "age_column": yas, "resting_hr_column": dinlenik, "lower_percent": alt,
            "upper_percent": ust, "lower_column": alt_ad, "upper_column": ust_ad}


YD = ["yas", "dinlenik"]
YDAU = YD + ["alt", "ust"]
UYD = ["uye", "yas", "dinlenik"]
TEMEL = T(UYD, [["U-1", "40", "60"]])
GEC = lambda **k: B(TEMEL, 60, 70, "hr_alt", "hr_ust", **k)  # noqa: E731
UYE_SUT = ["kod", "sube", "yas", "dinlenik", "olcum_tarihi"]
UYE = [["K-101", "Kadikoy", "44", "63", "2026-11-03"], ["K-102", "Besiktas", "31", "75", "2026-11-03"],
       ["K-103", "Uskudar", "58", "52", "2026-11-04"], ["K-104", "Kadikoy", "69", "88", "2026-11-05"]]
ZON = [["A", "35", "65"], ["B", "48", "70"], ["C", "61", "54"], ["D", "52", "59"]]
YAS_UC = [["10", "45"], ["100", "60"]]
DIN_UC = [["40", "30"], ["99", "120"]]
YEDEK = [["100", "119"], ["99", "120"], ["98", "120"]]
YUZDE = [["45", "62"], ["20", "50"]]
Z = lambda n: "0" * n  # noqa: E731
UZUN = [[Z(30) + "40", Z(30) + "60"], [Z(29) + "100", Z(30) + "75"]]
YARI = [["30", "61"], ["45", "70"], ["65", "40"]]
YAKIN = [["40", "81"], ["50", "69"], ["21", "50"], ["85", "84"]]
SIFIR = [["040", "060"], ["025", "072"], ["0100", "0119"]]
ADSIZ_SUT = ["uye", "not", "yas", "dinlenik", "kilo"]
ADSIZ = [["U-7", "", "42", "66", "abc"], ["U-7", " ", "42", "66", ""], ["U-8", "12.5", "57", "61", "-"]]

VEKTORLER = [
    {"id": "member-table", "case": "typical", "covers": ["member-table"], "oracle": "member-table",
     "input": B(T(UYE_SUT, UYE), 65, 75, "hedef_alt", "hedef_ust"),
     "expected": SONUC(UYE_SUT + ["hedef_alt", "hedef_ust"],
                       EK(UYE, [("136", "148"), ("149", "161"), ("124", "135"), ("129", "135")]))},
    {"id": "zone-50-60", "case": "typical", "covers": ["adjacent-zones", "zone-percent-pairs"],
     "oracle": "zone-percent-pairs", "input": B(T(UYD, ZON), 50, 60, "z1_alt", "z1_ust"),
     "expected": SONUC(UYD + ["z1_alt", "z1_ust"],
                       EK(ZON, [("125", "137"), ("121", "131"), ("107", "117"), ("114", "124")]))},
    {"id": "zone-60-70", "case": "typical", "covers": ["adjacent-zones", "zone-percent-pairs"],
     "oracle": "zone-percent-pairs", "input": B(T(UYD, ZON), 60, 70, "z2_alt", "z2_ust"),
     "expected": SONUC(UYD + ["z2_alt", "z2_ust"],
                       EK(ZON, [("137", "149"), ("131", "141"), ("117", "128"), ("124", "135")]))},
    {"id": "zone-90-100", "case": "typical", "covers": ["upper-is-max", "zone-percent-pairs"],
     "oracle": "zone-percent-pairs", "input": B(T(UYD, ZON), 90, 100, "z5_alt", "z5_ust"),
     "expected": SONUC(UYD + ["z5_alt", "z5_ust"],
                       EK(ZON, [("173", "185"), ("162", "172"), ("149", "159"), ("157", "168")]))},
    # sınırlar
    {"id": "age-limits", "case": "boundary", "covers": ["age-range"], "oracle": "age-range",
     "input": B(T(YD, YAS_UC), 40, 80), "expected": SONUC(YDAU, EK(YAS_UC, [("111", "177"), ("84", "108")]))},
    {"id": "age-below-min", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": B(T(YD, [["40", "60"], ["9", "60"]]), 40, 80)},
    {"id": "age-above-max", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": B(T(YD, [["40", "60"], ["101", "60"]]), 40, 80)},
    {"id": "resting-limits", "case": "boundary", "covers": ["resting-range"], "oracle": "resting-range",
     "input": B(T(YD, DIN_UC), 40, 80), "expected": SONUC(YDAU, EK(DIN_UC, [("90", "150"), ("120", "121")]))},
    {"id": "resting-below-min", "case": "invalid", "covers": ["resting-range"], "oracle": "sozlesme",
     "input": B(T(YD, [["40", "29"]]), 40, 80)},
    {"id": "resting-above-max", "case": "invalid", "covers": ["resting-range"], "oracle": "sozlesme",
     "input": B(T(YD, [["50", "121"]]), 40, 80)},
    {"id": "reserve-one", "case": "boundary", "covers": ["reserve-positive"], "oracle": "reserve-positive",
     "input": B(T(YD, YEDEK), 50, 99),
     "expected": SONUC(YDAU, EK(YEDEK, [("120", "120"), ("121", "121"), ("121", "122")]))},
    {"id": "reserve-zero", "case": "invalid", "covers": ["reserve-positive"], "oracle": "sozlesme",
     "input": B(T(YD, [["100", "119"], ["100", "120"]]), 50, 99)},
    {"id": "percent-extremes", "case": "boundary", "covers": ["percent-range", "upper-is-max"],
     "oracle": "percent-range", "input": B(T(YD, YUZDE), 1, 100),
     "expected": SONUC(YDAU, EK(YUZDE, [("63", "175"), ("52", "200")]))},
    {"id": "lower-percent-zero", "case": "invalid", "covers": ["percent-range"], "oracle": "sozlesme",
     "input": B(T(YD, YUZDE), 0, 100)},
    {"id": "upper-percent-over", "case": "invalid", "covers": ["percent-range"], "oracle": "sozlesme",
     "input": B(T(YD, YUZDE), 1, 101)},
    {"id": "percent-adjacent", "case": "boundary", "covers": ["percent-order"], "oracle": "percent-order",
     "input": B(T(YD, YUZDE), 69, 70), "expected": SONUC(YDAU, EK(YUZDE, [("140", "141"), ("154", "155")]))},
    {"id": "percent-equal", "case": "invalid", "covers": ["percent-order"], "oracle": "sozlesme",
     "input": B(T(YD, YUZDE), 70, 70)},
    {"id": "percent-reversed", "case": "invalid", "covers": ["percent-order"], "oracle": "sozlesme",
     "input": B(T(YD, YUZDE), 80, 70)},
    {"id": "integer-text-max", "case": "boundary", "covers": ["integer-text-max", "leading-zeros"],
     "oracle": "integer-text-max", "input": B(T(YD, UZUN), 60, 70),
     "expected": SONUC(YDAU, EK(UZUN, [("132", "144"), ("102", "107")]))},
    {"id": "integer-text-over", "case": "invalid", "covers": ["integer-text-max"], "oracle": "sozlesme",
     "input": B(T(YD, [[Z(31) + "40", "60"]]), 60, 70)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(YD, []), 70, 80, "z3_alt", "z3_ust"), "expected": SONUC(YD + ["z3_alt", "z3_ust"], [])},
    {"id": "no-rows-bad-percent", "case": "invalid", "covers": ["no-rows", "percent-range"], "oracle": "sozlesme",
     "input": B(T(YD, []), 0, 80, "z3_alt", "z3_ust")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(YD, YARI), 50, 70),
     "expected": SONUC(YDAU, EK(YARI, [("126", "151"), ("123", "144"), ("98", "121")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(YD, YAKIN), 51, 99),
     "expected": SONUC(YDAU, EK(YAKIN, [("131", "179"), ("121", "169"), ("126", "198"), ("110", "134")]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": B(T(YD, SIFIR), 60, 70),
     "expected": SONUC(YDAU, EK(SIFIR, [("132", "144"), ("146", "158"), ("120", "120")]))},
    {"id": "names-case-distinct", "case": "edge", "covers": ["names-exact-match"], "oracle": "names-exact-match",
     "input": B(T(UYD + ["HR_ALT", "HR_UST"], [["U-1", "36", "68", "x", "y"]]), 60, 80, "hr_alt", "hr_ust"),
     "expected": SONUC(UYD + ["HR_ALT", "HR_UST", "hr_alt", "hr_ust"], [["U-1", "36", "68", "x", "y", "138", "161"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["names-exact-match"], "oracle": "sozlesme",
     "input": GEC(yas="Yas")},
    {"id": "unnamed-columns", "case": "edge", "covers": ["duplicate-rows", "unnamed-columns"],
     "oracle": "unnamed-columns", "input": B(T(ADSIZ_SUT, ADSIZ), 70, 80),
     "expected": SONUC(ADSIZ_SUT + ["alt", "ust"], EK(ADSIZ, [("144", "156"), ("144", "156"), ("132", "143")]))},
    {"id": "unnamed-numeric-cell", "case": "invalid", "covers": ["unnamed-columns"], "oracle": "sozlesme",
     "input": B(T(ADSIZ_SUT, [["U-7", "", "42", "66", 12]]), 70, 80)},
    {"id": "column-order", "case": "edge", "covers": ["column-order"], "oracle": "column-order",
     "input": B(T(YD, [["50", "60"]]), 60, 75, "z_alt", "a_ust"),
     "expected": SONUC(YD + ["z_alt", "a_ust"], [["50", "60", "126", "143"]])},
    # önkoşullar ve şema
    {"id": "age-decimal-text", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(UYD, [["U-1", "40.0", "60"]]), 60, 70, "hr_alt", "hr_ust")},
    {"id": "age-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(UYD, [["U-1", "40", "60"], ["U-2", "", "60"]]), 60, 70, "hr_alt", "hr_ust")},
    {"id": "resting-trailing-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(UYD, [["U-1", "40", "72 "]]), 60, 70, "hr_alt", "hr_ust")},
    {"id": "lower-percent-string", "case": "invalid", "oracle": "sozlesme",
     "input": {**GEC(), "lower_percent": "60"}},
    {"id": "lower-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(UYD + ["hr_alt"], [["U-1", "40", "60", ""]]), 60, 70, "hr_alt", "hr_ust")},
    {"id": "same-new-columns", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, 60, 70, "hr", "hr")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme", "input": GEC(dinlenik="yas")},
    {"id": "upper-column-blank", "case": "invalid", "oracle": "sozlesme", "input": B(TEMEL, 60, 70, "hr_alt", " ")},
    {"id": "missing-upper-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in GEC().items() if k != "upper_column"}},
    {"id": "extra-decimals", "case": "invalid", "oracle": "sozlesme", "input": {**GEC(), "decimals": 0}},
]
