from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cdr-billing-rounding"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Round each call duration up to billed seconds with a first-interval and increment rule (60/60, 30/6, "
            "1/1), multiply by the per-minute rate exactly and append billed seconds and charge as two new columns.")
GOVDE = (
    "Her satırda (bir arama kaydı) görüşme süresini ilk dilim ve artım kuralıyla ücretlenen saniyeye yuvarlar, "
    "dakika ücretiyle çarpıp ücreti bulur ve `billed_seconds_column` ile `charge_column` adlı iki yeni sütunu "
    "tablonun sonuna (bu sırayla) ekler. Diğer sütunlar ve satır sırası değişmez. Kural telekom "
    "tarifelendirmesindeki \"ilk dilim/artım\" gösterimidir (60/60, 30/6, 1/1); bu sözleşmede kesin tanımlanır.\n\n"
    "Girdi: `table`, `duration_column`, `rate_column`, `first_interval`, `increment`, `decimals`, "
    "`billed_seconds_column`, `charge_column`; hepsi zorunlu, başka alan yoktur.\n\n"
    "- `first_interval` (F, saniye) ve `increment` (I, saniye) JSON tam sayısıdır, 1 ≤ değer ≤ 3600; `decimals` "
    "JSON tam sayısıdır, 0–8. Üçü de satır olmasa da doğrulanır.\n"
    "- Süre hücresi s (saniye) yalnız ASCII rakamlı, baştaki sıfırı olmayan tam sayı metnidir "
    "(`^(0|[1-9][0-9]{0,31})$`); ondalık yazım, baştaki sıfır, işaret, boşluk ve boş hücre geçersizdir.\n"
    "- Dakika ücreti hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç), değeri ≥ 0 "
    "(`-0` sıfırdır).\n"
    "- Ücretlenen saniye b: s = 0 ise 0; 0 < s ≤ F ise F; s > F ise F + ⌈(s − F) / I⌉ × I (tam sayı "
    "aritmetiği). `billed_seconds_column` b'nin baştaki sıfırsız yazımıdır.\n"
    "- Ücret = b / 60 × dakika ücreti, kesin kesirle; `decimals` basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz.\n"
    "- b ya da yuvarlanmış ücret 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: dört ad boş değildir ve en az bir boşluk dışı karakter taşır (Python `str.isspace()`); adlar "
    "kırpılmaz, harf duyarlı birebir karşılaştırılır. `duration_column` ve `rate_column` tabloda vardır ve "
    "birbirinden farklıdır; `billed_seconds_column` ve `charge_column` tabloda yoktur ve birbirinden farklıdır. "
    "Her satır başlık genişliğindedir; adı geçmeyen sütunlar denetlenmez, aynen kopyalanır. Yinelenen satırlar "
    "birleştirilmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız iki "
    "sütun adı eklenir, `rows` boş.\n\n"
    "Kapsam dışı: bağlantı ücreti, gün içi/hafta sonu tarifesi, paket dakikası, indirim, vergi, para birimi "
    "dönüşümü. Çıktı fatura ya da tarife taahhüdü değildir; yalnız verilen kurala göre hesaptır.")
_ARALIK = {"type": "integer", "minimum": 1, "maximum": 3600}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "duration_column", "rate_column", "first_interval", "increment", "decimals",
                 "billed_seconds_column", "charge_column"],
    "description": "Arama tablosu, süre ve dakika ücreti sütunları, ilk dilim ve artım (saniye), ücretin kesir "
                   "basamağı ve iki yeni sütun adı.",
    "properties": {
        "table": TABLO, "duration_column": SUTUN_ADI, "rate_column": SUTUN_ADI,
        "first_interval": _ARALIK, "increment": _ARALIK,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "billed_seconds_column": SUTUN_ADI, "charge_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["per-second", "split-rule", "uniform-rule"]
SINIRLAR = ["billed-digits-max", "charge-digits-max", "decimals-range", "duration-digits-max", "first-interval-edge",
            "increment-edge", "interval-range", "no-rows", "rate-fraction-digits", "rate-non-negative",
            "zero-duration"]
UCLAR = ["duplicate-rows", "exact-names", "half-up-tie", "increment-over-first", "not-a-tie", "rate-decimal-forms",
         "untouched-columns"]
KAPSAM = {
    "split-rule": "İlk dilim artımdan farklı (30/6, 45/10, 60/30): ilk dilimden sonra artım katlarına yukarı.",
    "uniform-rule": "İlk dilim artıma eşit (60/60, 3600/3600): b, F'nin bir üst katıdır.",
    "per-second": "1/1 kuralı: b = s; ücret saniye başına kesin oranla.",
    "zero-duration": "s = 0 → b = 0 ve ücret sıfır (dakika ücreti çok büyük olsa da); hemen üstü s = 1 → b = F.",
    "first-interval-edge": "s = 1, F − 1, F → b = F; s = F + 1 → b = F + I.",
    "increment-edge": "s − F artımın tam katı ise b = s; bir saniye fazlası bir sonraki kata.",
    "interval-range": "F ve I için 1 ve 3600 geçerli; 0 ve 3601 INVALID_INPUT (satırsız tabloda da).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "duration-digits-max": "32 basamaklı süre geçerli; 33 basamaklı süre INVALID_INPUT.",
    "billed-digits-max": "Yukarı yuvarlanan b 32 basamakta kalırsa geçerli; 33 basamağa çıkarsa INVALID_INPUT.",
    "charge-digits-max": "32 tam basamaklı ücret geçerli; çarpımla ya da `half_up` yuvarlamayla 33 basamak "
                         "INVALID_INPUT.",
    "rate-fraction-digits": "8 kesir basamaklı dakika ücreti kesin çarpılır; 9 kesir basamağı INVALID_INPUT.",
    "rate-non-negative": "Dakika ücreti `0`, `-0` ve `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki yeni sütun adı, `rows` boş; aralık dışı ilk dilim yine INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.05 → 0.1, 0.25 → 0.3, 0.125 → 0.13, 9. basamakta 5 → yukarı.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan ücretler (0.0049999998…, 0.0050000001…, 1/3, 2/3) en yakına.",
    "increment-over-first": "Artım ilk dilimden büyük (1/60): s = 2 ve s = 61 → b = 61, s = 62 → b = 121.",
    "rate-decimal-forms": "`01.20`, `1.20000000`, `007`, `-0.00` sayısal değeriyle çarpılır; hücreler aynen kalır.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, sayı olmayan ya da yalnız boşluklu hücreler ve yalnız "
                         "boşluklu başlık denetlenmez, aynen taşınır; yeni sütunlar en sonda.",
    "duplicate-rows": "Aynı arama kimliği ve aynı satır birleştirilmez; her satır ayrı hesaplanır.",
    "exact-names": "Adlar harf duyarlı (`duration` ile `Duration`, `rate` ile `Rate` ayrı) ve kırpılmadan "
                   "kullanılır; ` billed ` ve U+200B (boşluk sayılmaz) yeni sütun adı olarak geçerli.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "increment-zero"
OGRETI = ("Ücretlenen saniye tam sayı aritmetiğiyle bulunur: sıfır süre ücretlenmez, ilk dilime kadar olan süre ilk "
          "dilim kadar, fazlası artımın katlarına yukarı yuvarlanarak ücretlenir. Ücret b / 60 × dakika ücreti "
          "olarak kesin kesirle hesaplanır ve yalnız sonda bir kez `half_up` ile yuvarlanır; kayan nokta yoktur. "
          "Tek bir kural dışı hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Kural sözleşmenin özgün tanımıdır (telekom tarifelendirmesindeki yaygın \"ilk dilim/artım\" gösterimi; dış "
          "standart tablosuna ya da koduna dayanmaz). Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; "
          "yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu "
          "değil). Sözleşmenin iki elle hesaplanmış örneği ve satırsız örneği aynen vektördür. Ortak "
          "`fabrika/tablo.py` gömülü.")

N = "9" * 32
S31 = "1" + "0" * 31
S32 = "1" + "0" * 32
BMAX = "9" * 30 + "60"
BALT = "9" * 30 + "01"
BUST = "9" * 30 + "61"

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda süre s, ilk dilim F, artım I için: s = 0 ise b = 0; 0 < s ≤ F ise b = F; s > F
ise b = F + ⌈(s − F) / I⌉ × I. Ücret = b / 60 × dakika ücreti, kesin değer `decimals` basamağına `half_up`
yuvarlanır ve tam o kadar kesir basamağıyla yazılır. Yeni sütunlar en sona: önce `billed_seconds_column`, sonra
`charge_column`.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Başarı satırı).
- `-0.00` gibi sıfır değerli dakika ücreti, sözleşmenin "değer ≥ 0" kuralıyla kabul edilir (sözleşme yalnız `-0`
  örneğini anar).
- `first_interval`, `increment` ve `decimals` için JSON `60.0` / `2.0` değeri sözleşmeye göre geçersizdir; ama
  vectors.json JCS ile yazıldığından `60.0` `60` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum
  için vektör yazılmadı; yalnız burada not edildi.
- U+200B (sıfır genişlikli boşluk) Python `str.isspace()` için boşluk değildir, U+3000 boşluktur.
- `N` = 32 dokuz. `S31` = 1 ve 31 sıfır (10^31, 32 basamak). `S32` = 1 ve 32 sıfır (33 basamak).
  `BMAX` = 30 dokuz ve `60` (10^32 − 40). `BALT` = 30 dokuz ve `01` (10^32 − 99). `BUST` = 30 dokuz ve `61`
  (10^32 − 39).

## contract-example-1
Sözleşme Örnek 1 aynen; ayrıca bağımsız hesaplandı. F 30, I 6, ücret 0.25, decimals 2.
AB-12 s 0 → b 0 → `0.00`. BZ-14 12 ≤ 30 → b 30 → 30/60 × 0.25 = 1/8 = 0.125 → tam yarı → `0.13`.
HT-21 30 = F → b 30 → `0.13`. KM-30 ⌈12/6⌉ = 2 → b 42 → 42/60 × 0.25 = 7/40 = 0.175 → `0.18`.
CD-31 ⌈13/6⌉ = 3 → b 48 → 48/60 × 0.25 = 1/5 → `0.20`.

## contract-example-2
Sözleşme Örnek 2 aynen. F 60, I 60, ücret 1.20, decimals 2. 60 → b 60 → 1.2 → `1.20`.
61 → b 60 + ⌈1/60⌉ × 60 = 120 → 2 × 1.20 = 2.4 → `2.40`.

## no-rows
Sözleşme Örnek 4 aynen: columns + [billed_s, charge], rows [].

## per-second
F 1, I 1 → b = s. decimals 4. P1 1 × 0.60 / 60 = 0.01 → `0.0100`. P2 59 × 0.60 / 60 = 0.59 → `0.5900`.
P3 125 × 0.33 / 60 = 41.25 / 60 = 0.6875 → `0.6875`. P4 7 / 60 = 0.11666… → 5. basamak 6 → `0.1167`.
P5 3600 × 0.75 / 60 = 45 → `45.0000`.

## interval-edges
F 45, I 10, ücret 0.60, decimals 2; ücret = b / 100.
1 → 45; 44 → 45; 45 → 45 (`0.45`). 46 → 45 + ⌈1/10⌉ × 10 = 55; 54 → 45 + 10 = 55; 55 → 45 + 10 = 55
(`0.55`). 56 → 45 + ⌈11/10⌉ × 10 = 65 (`0.65`).

## zero-duration
F 60, I 60, decimals 3. s 0, ücret 9999.99 → b 0 → `0.000`. s 1, ücret 9999.99 → b 60 → 9999.99 →
`9999.990`. s 0, ücret 0 → `0`, `0.000`.

## interval-max
F 3600, I 3600, ücret 0.5, decimals 2; ücret = b / 120.
1, 3599, 3600 → b 3600 → 30 → `30.00`. 3601 → 3600 + 3600 = 7200 → `60.00`. 7200 → 7200 → `60.00`.
7201 → 3600 + ⌈3601/3600⌉ × 3600 = 10800 → `90.00`.

## decimals-zero
F 60, I 60, decimals 0 (nokta yazılmaz).
60 × 1.5 → b 60 → 1.5 → tam yarı → `2`. 1 × 1.5 → b 60 → `2`. 61 × 1.5 → b 120 → 3 → `3`.
60 × 0.49 → 0.49 → `0`. 60 × 0.5 → 0.5 → tam yarı → `1`.

## decimals-eight
F 1, I 1, decimals 8.
1 × 0.0000003 / 60 = 0.000000005 → 9. kesir basamağı 5, ardı sıfır, tam yarı → `0.00000001`.
1 × 0.00000003 / 60 = 0.0000000005 → 9. kesir basamağı 0 (5 onuncu basamakta) → `0.00000000`.
1 × 1 / 60 = 0.016666666… → `0.01666667`. 30 × 0.00000001 / 60 = 0.000000005 → tam yarı → `0.00000001`.
20 × 0.00000001 / 60 = 0.00000000333… → `0.00000000`.
decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT.

## duration-digits-max
F 1, I 1, decimals 2. S31 (32 basamak), ücret 0 → b S31 → `0.00`.
N, ücret 0.06 → b N; N × 0.06 / 60 = N / 1000 = 99999999999999999999999999999.999 → 3. kesir basamağı 9 →
yukarı → 100000000000000000000000000000.00 (30 tam basamak).
S32 (33 basamak) süre deseni dışında → INVALID_INPUT.

## billed-digits-max
F 60, I 60 → s > 60 için b = 60 × ⌈s / 60⌉. 10^32 ≡ 40 (mod 60).
BMAX = 10^32 − 40 ≡ 0 (mod 60) → b = BMAX (32 basamak), ücret 0 → `0.00`.
BALT = 10^32 − 99 ≡ 1 (mod 60) → b = BALT + 59 = BMAX → `0.00`.
BUST = 10^32 − 39 ≡ 1 (mod 60) → b = 10^32 + 20 (33 basamak) → INVALID_INPUT (ücret 0 olsa da).

## charge-digits-max
F 60, I 60, decimals 0. s 60 → b 60 → ücret = dakika ücreti.
60 × N → N. 60 × N.4 → N (0.4 < 0.5). 0 × N → b 0 → `0`.
60 × N.5 → tam yarı → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.
120 × N → b 120 → 2N = 199999999999999999999999999999998 (33 basamak) → INVALID_INPUT.

## rate-fraction-digits
F 1, I 1 (b = s), decimals 8. 60 × 0.12345678 / 60 → `0.12345678`. 1 × 0.12345678 / 60 = 0.002057613 →
9. kesir basamağı 3 → `0.00205761`. 30 × 0.00000001 / 60 = 0.000000005 → tam yarı → `0.00000001`.
Dakika ücreti `0.123456789` (9 kesir basamağı) → INVALID_INPUT.

## rate-non-negative
F 60, I 60, decimals 8. 60 × 0 → `0.00000000`. 60 × -0 → 0 → `0.00000000` (`-0` yazılmaz).
60 × 0.00000001 → `0.00000001`. 61 × 0.00000001 → b 120 → `0.00000002`.
Dakika ücreti `-0.00000001` → INVALID_INPUT.

## half-up-tie
F 1, I 1, ücret 1, decimals 1; ücret = s / 60.
3 → 0.05 → `0.1`; 9 → 0.15 → `0.2`; 15 → 0.25 → `0.3`; 21 → 0.35 → `0.4`; 27 → 0.45 → `0.5`.
(`half_even` olsaydı `0.0`, `0.2`, `0.2`, `0.4`, `0.4` olurdu.)

## not-a-tie
F 1, I 1, decimals 2. 20 × 1 / 60 = 1/3 → `0.33`; 40 × 1 / 60 = 2/3 → `0.67`; 1 / 60 = 0.01666… → `0.02`.
1 × 0.29 / 60 = 0.004833… → `0.00`; 1 × 0.31 / 60 = 0.005166… → `0.01`; 1 × 0.30 / 60 = 0.005 tam yarı →
`0.01`. 1 × 0.29999999 / 60 = 0.0049999998… → `0.00`; 1 × 0.30000001 / 60 = 0.0050000001… → `0.01`.

## increment-over-first
F 1, I 60, ücret 1.20, decimals 2; ücret = b × 0.02.
0 → 0 → `0.00`. 1 → 1 → `0.02`. 2 → 1 + ⌈1/60⌉ × 60 = 61 → `1.22`. 61 → 1 + 60 = 61 → `1.22`.
62 → 1 + ⌈61/60⌉ × 60 = 121 → `2.42`.

## rate-decimal-forms
F 60, I 60, decimals 2. 60 × `01.20` → 1.2 → `1.20`. 60 × `1.20000000` → `1.20`. 60 × `-0.00` → `0.00`.
60 × `007` → `7.00`. 90 × `0.5` → b 120 → 1 → `1.00`. Ücret hücreleri olduğu gibi kalır.

## untouched-columns
F 60, I 30, ücret 0.40, decimals 2. 75 → 60 + ⌈15/30⌉ × 30 = 90 → 90 / 60 × 0.40 = 0.6 → `0.60`.
0 → `0`, `0.00`. `note`, `  ` (iki boşluklu başlık) ve `code` sütunları (``, `abc`, ` `, `x`, `060`, `-1`,
`1e3`) denetlenmez, aynen kalır. İki özdeş `abc` satırı ayrı ayrı `90`, `0.60` alır.

## exact-names
F 30, I 6, decimals 2. Süre `duration` sütunundan, ücret `Rate` sütunundan; `Duration` ve `rate` denetlenmez
(`5.5`, ``, `bad`, `-9`).
90 → 30 + ⌈60/6⌉ × 6 = 90 → 90 / 60 × 1.00 = 1.5 → `1.50`. 31 → 30 + 6 = 36 → 36 / 60 × 2.50 = 1.5 → `1.50`.
Yeni adlar ` billed ` (kırpılmaz) ve U+200B aynen en sona eklenir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def B(tablo, F, I, ondalik, sure="duration_s", ucret="rate_per_min", ucretli="billed_s", bedel="charge"):
    return {"table": tablo, "duration_column": sure, "rate_column": ucret, "first_interval": F, "increment": I,
            "decimals": ondalik, "billed_seconds_column": ucretli, "charge_column": bedel}


CDR = ["call_id", "duration_s", "rate_per_min"]
CDRBC = CDR + ["billed_s", "charge"]
SR = ["duration_s", "rate_per_min"]
SRBC = SR + ["billed_s", "charge"]
ORNEK1 = [["AB-12", "0", "0.25"], ["BZ-14", "12", "0.25"], ["HT-21", "30", "0.25"], ["KM-30", "42", "0.25"],
          ["CD-31", "43", "0.25"]]
ORNEK2 = [["AB-12", "60", "1.20"], ["BZ-14", "61", "1.20"]]
E2 = lambda **k: {**B(T(CDR, ORNEK2), 60, 60, 2), **k}  # noqa: E731
SANIYE = [["P1", "1", "0.60"], ["P2", "59", "0.60"], ["P3", "125", "0.33"], ["P4", "7", "1"], ["P5", "3600", "0.75"]]
KENAR = [["1", "0.60"], ["44", "0.60"], ["45", "0.60"], ["46", "0.60"], ["54", "0.60"], ["55", "0.60"],
         ["56", "0.60"]]
SIFIR = [["0", "9999.99"], ["1", "9999.99"], ["0", "0"]]
UST = [["1", "0.5"], ["3599", "0.5"], ["3600", "0.5"], ["3601", "0.5"], ["7200", "0.5"], ["7201", "0.5"]]
OND0 = [["60", "1.5"], ["1", "1.5"], ["61", "1.5"], ["60", "0.49"], ["60", "0.5"]]
OND8 = [["1", "0.0000003"], ["1", "0.00000003"], ["1", "1"], ["30", "0.00000001"], ["20", "0.00000001"]]
SURE32 = [[S31, "0"], [N, "0.06"]]
B32 = [[BMAX, "0"], [BALT, "0"]]
U32 = [["60", N], ["60", N + ".4"], ["0", N]]
KESIR8 = [["60", "0.12345678"], ["1", "0.12345678"], ["30", "0.00000001"]]
NEGATIF = [["60", "0"], ["60", "-0"], ["60", "0.00000001"], ["61", "0.00000001"]]
YARI = [["3", "1"], ["9", "1"], ["15", "1"], ["21", "1"], ["27", "1"]]
YAKIN = [["20", "1"], ["40", "1"], ["1", "1"], ["1", "0.29"], ["1", "0.31"], ["1", "0.30"], ["1", "0.29999999"],
         ["1", "0.30000001"]]
ARTIM = [["0", "1.20"], ["1", "1.20"], ["2", "1.20"], ["61", "1.20"], ["62", "1.20"]]
BICIM = [["60", "01.20"], ["60", "1.20000000"], ["60", "-0.00"], ["60", "007"], ["90", "0.5"]]
DOKUNMA_S = ["note", "rate", "  ", "dur", "code"]
DOKUNMA = [["", "0.40", "x", "75", "060"], ["abc", "0.40", "", "75", "-1"], ["abc", "0.40", "", "75", "-1"],
           [" ", "0.40", " ", "0", "1e3"]]
ADLAR_S = ["Duration", "duration", "Rate", "rate"]
ADLAR = [["5.5", "90", "1.00", "bad"], ["", "31", "2.50", "-9"]]
YENI0 = "\u200b"

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["first-interval-edge", "half-up-tie", "split-rule", "zero-duration"], "oracle": "contract-example-1",
     "input": B(T(CDR, ORNEK1), 30, 6, 2),
     "expected": SONUC(CDRBC, EK(ORNEK1, [["0", "0.00"], ["30", "0.13"], ["30", "0.13"], ["42", "0.18"],
                                          ["48", "0.20"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["first-interval-edge", "uniform-rule"],
     "oracle": "contract-example-2", "input": B(T(CDR, ORNEK2), 60, 60, 2),
     "expected": SONUC(CDRBC, EK(ORNEK2, [["60", "1.20"], ["120", "2.40"]]))},
    {"id": "per-second", "case": "typical", "covers": ["interval-range", "per-second"], "oracle": "per-second",
     "input": B(T(["call_id", "dur", "rate"], SANIYE), 1, 1, 4, sure="dur", ucret="rate"),
     "expected": SONUC(["call_id", "dur", "rate", "billed_s", "charge"],
                       EK(SANIYE, [["1", "0.0100"], ["59", "0.5900"], ["125", "0.6875"], ["7", "0.1167"],
                                   ["3600", "45.0000"]]))},
    # sınırlar
    {"id": "interval-edges", "case": "boundary", "covers": ["first-interval-edge", "increment-edge", "split-rule"],
     "oracle": "interval-edges", "input": B(T(SR, KENAR), 45, 10, 2),
     "expected": SONUC(SRBC, EK(KENAR, [["45", "0.45"], ["45", "0.45"], ["45", "0.45"], ["55", "0.55"],
                                        ["55", "0.55"], ["55", "0.55"], ["65", "0.65"]]))},
    {"id": "zero-duration", "case": "boundary", "covers": ["zero-duration"], "oracle": "zero-duration",
     "input": B(T(SR, SIFIR), 60, 60, 3),
     "expected": SONUC(SRBC, EK(SIFIR, [["0", "0.000"], ["60", "9999.990"], ["0", "0.000"]]))},
    {"id": "interval-max", "case": "boundary", "covers": ["increment-edge", "interval-range", "uniform-rule"],
     "oracle": "interval-max", "input": B(T(SR, UST), 3600, 3600, 2),
     "expected": SONUC(SRBC, EK(UST, [["3600", "30.00"], ["3600", "30.00"], ["3600", "30.00"], ["7200", "60.00"],
                                      ["7200", "60.00"], ["10800", "90.00"]]))},
    {"id": "first-interval-zero", "case": "invalid", "covers": ["interval-range"], "oracle": "sozlesme",
     "input": E2(first_interval=0)},
    {"id": "first-interval-over", "case": "invalid", "covers": ["interval-range"], "oracle": "sozlesme",
     "input": E2(first_interval=3601)},
    {"id": "increment-zero", "case": "invalid", "covers": ["interval-range"], "oracle": "sozlesme",
     "input": E2(increment=0)},
    {"id": "increment-over", "case": "invalid", "covers": ["interval-range"], "oracle": "sozlesme",
     "input": E2(increment=3601)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"], "oracle": "decimals-zero",
     "input": B(T(SR, OND0), 60, 60, 0),
     "expected": SONUC(SRBC, EK(OND0, [["60", "2"], ["60", "2"], ["120", "3"], ["60", "0"], ["60", "1"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "per-second"],
     "oracle": "decimals-eight", "input": B(T(SR, OND8), 1, 1, 8),
     "expected": SONUC(SRBC, EK(OND8, [["1", "0.00000001"], ["1", "0.00000000"], ["1", "0.01666667"],
                                       ["30", "0.00000001"], ["20", "0.00000000"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E2(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E2(decimals=-1)},
    {"id": "duration-digits-max", "case": "boundary", "covers": ["duration-digits-max", "per-second"],
     "oracle": "duration-digits-max", "input": B(T(SR, SURE32), 1, 1, 2),
     "expected": SONUC(SRBC, EK(SURE32, [[S31, "0.00"], [N, "1" + "0" * 29 + ".00"]]))},
    {"id": "duration-digits-over", "case": "invalid", "covers": ["duration-digits-max"], "oracle": "sozlesme",
     "input": B(T(SR, [[S32, "0"]]), 1, 1, 2)},
    {"id": "billed-digits-max", "case": "boundary", "covers": ["billed-digits-max", "uniform-rule"],
     "oracle": "billed-digits-max", "input": B(T(SR, B32), 60, 60, 2),
     "expected": SONUC(SRBC, EK(B32, [[BMAX, "0.00"], [BMAX, "0.00"]]))},
    {"id": "billed-digits-over", "case": "invalid", "covers": ["billed-digits-max"], "oracle": "sozlesme",
     "input": B(T(SR, [[BUST, "0"]]), 60, 60, 2)},
    {"id": "charge-digits-max", "case": "boundary", "covers": ["charge-digits-max", "zero-duration"],
     "oracle": "charge-digits-max", "input": B(T(SR, U32), 60, 60, 0),
     "expected": SONUC(SRBC, EK(U32, [["60", N], ["60", N], ["0", "0"]]))},
    {"id": "charge-digits-over-rounding", "case": "invalid", "covers": ["charge-digits-max", "half-up-tie"],
     "oracle": "sozlesme", "input": B(T(SR, [["60", N + ".5"]]), 60, 60, 0)},
    {"id": "charge-digits-over-product", "case": "invalid", "covers": ["charge-digits-max"], "oracle": "sozlesme",
     "input": B(T(SR, [["120", N]]), 60, 60, 0)},
    {"id": "rate-fraction-digits", "case": "boundary", "covers": ["half-up-tie", "rate-fraction-digits"],
     "oracle": "rate-fraction-digits", "input": B(T(SR, KESIR8), 1, 1, 8),
     "expected": SONUC(SRBC, EK(KESIR8, [["60", "0.12345678"], ["1", "0.00205761"], ["30", "0.00000001"]]))},
    {"id": "rate-fraction-over", "case": "invalid", "covers": ["rate-fraction-digits"], "oracle": "sozlesme",
     "input": B(T(SR, [["60", "0.25"], ["60", "0.123456789"]]), 60, 60, 8)},
    {"id": "rate-non-negative", "case": "boundary", "covers": ["rate-non-negative"], "oracle": "rate-non-negative",
     "input": B(T(SR, NEGATIF), 60, 60, 8),
     "expected": SONUC(SRBC, EK(NEGATIF, [["60", "0.00000000"], ["60", "0.00000000"], ["60", "0.00000001"],
                                          ["120", "0.00000002"]]))},
    {"id": "rate-negative", "case": "invalid", "covers": ["rate-non-negative"], "oracle": "sozlesme",
     "input": B(T(SR, [["60", "0"], ["60", "-0.00000001"]]), 60, 60, 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(CDR, []), 60, 60, 2), "expected": SONUC(CDRBC, [])},
    {"id": "no-rows-interval-over", "case": "invalid", "covers": ["interval-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(CDR, []), 3601, 60, 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "per-second"], "oracle": "half-up-tie",
     "input": B(T(SR, YARI), 1, 1, 1),
     "expected": SONUC(SRBC, EK(YARI, [["3", "0.1"], ["9", "0.2"], ["15", "0.3"], ["21", "0.4"], ["27", "0.5"]]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(SR, YAKIN), 1, 1, 2),
     "expected": SONUC(SRBC, EK(YAKIN, [["20", "0.33"], ["40", "0.67"], ["1", "0.02"], ["1", "0.00"], ["1", "0.01"],
                                        ["1", "0.01"], ["1", "0.00"], ["1", "0.01"]]))},
    {"id": "increment-over-first", "case": "edge", "covers": ["increment-over-first", "split-rule"],
     "oracle": "increment-over-first", "input": B(T(SR, ARTIM), 1, 60, 2),
     "expected": SONUC(SRBC, EK(ARTIM, [["0", "0.00"], ["1", "0.02"], ["61", "1.22"], ["61", "1.22"],
                                        ["121", "2.42"]]))},
    {"id": "rate-decimal-forms", "case": "edge", "covers": ["rate-decimal-forms", "rate-non-negative"],
     "oracle": "rate-decimal-forms", "input": B(T(SR, BICIM), 60, 60, 2),
     "expected": SONUC(SRBC, EK(BICIM, [["60", "1.20"], ["60", "1.20"], ["60", "0.00"], ["60", "7.00"],
                                        ["120", "1.00"]]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["duplicate-rows", "split-rule", "untouched-columns"],
     "oracle": "untouched-columns", "input": B(T(DOKUNMA_S, DOKUNMA), 60, 30, 2, sure="dur", ucret="rate"),
     "expected": SONUC(DOKUNMA_S + ["billed_s", "charge"],
                       EK(DOKUNMA, [["90", "0.60"], ["90", "0.60"], ["90", "0.60"], ["0", "0.00"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(ADLAR_S, ADLAR), 30, 6, 2, sure="duration", ucret="Rate", ucretli=" billed ", bedel=YENI0),
     "expected": SONUC(ADLAR_S + [" billed ", YENI0], EK(ADLAR, [["90", "1.50"], ["36", "1.50"]]))},
    # önkoşullar ve şema
    {"id": "duration-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(CDR, [["AB-12", "60", "1.20"], ["BZ-14", "61.0", "1.20"]]), 60, 60, 2)},
    {"id": "duration-leading-zero", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(CDR, [["AB-12", "60", "1.20"], ["BZ-14", "061", "1.20"]]), 60, 60, 2)},
    {"id": "duration-non-ascii-digit", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(SR, [["\u0666\u0660", "1.20"]]), 60, 60, 2)},
    {"id": "name-whitespace-only", "case": "invalid", "oracle": "sozlesme", "input": E2(charge_column="\u3000")},
    {"id": "charge-column-exists", "case": "invalid", "oracle": "sozlesme", "input": E2(charge_column="call_id")},
    {"id": "duration-rate-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(SR, [["60", "60"]]), 60, 60, 2, ucret="duration_s")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E2(), "setup_fee": "0"}},
]
