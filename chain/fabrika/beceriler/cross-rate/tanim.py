from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cross-rate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the A/B cross rate r1 / r2 from two rates quoted against a common currency, exactly, and "
            "append it rounded half-up as a new column of the shared table. Use it for currency cross rates.")
GOVDE = (
    "Her satırda ortak bir para birimi X üzerinden verilen iki kurdan (1 A = r1 X, 1 B = r2 X) A/B çapraz kurunu "
    "(1 A = r1 / r2 B) hesaplar ve `cross_rate_column` adıyla tablonun sonuna ekler. `rate_a_column` hücresi r1, "
    "`rate_b_column` hücresi r2'dir. A, B ve X beceriye verilmez; iki kurun aynı X'e göre yazılmış olması "
    "kullanıcının sorumluluğudur. Yalnız bu kotasyon yönü ve tek (orta) kur desteklenir; ters kotasyon, alış-satış "
    "makası, komisyon ve marj kapsam dışıdır. Döviz işlemi, kotasyon, yasal bildirim ya da vergi hesabı değildir.\n\n"
    "Girdi: `table`, `rate_a_column`, `rate_b_column`, `cross_rate_column` ve `decimals` (0–8 JSON tam sayısı); "
    "beşi de zorunludur, başka alan yoktur.\n\n"
    "- r1 ve r2 ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `+`, üs, virgül, baştaki ya da "
    "sondaki boşluk geçersiz; baştaki sıfırlar kabul edilir) ve > 0'dır (sıfır, `-0` ve negatif değer geçersiz).\n"
    "- Hesap: r1 / r2 kesin kesir olarak hesaplanır; yalnız yazılan değer `decimals` kesir basamağına `half_up` "
    "ile (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` "
    "0 ise nokta yazılmaz). Yuvarlanmış sonuç sıfır olabilir ve işaretsiz yazılır. Yuvarlanmış sonucun tam kısmı "
    "32 basamağı aşarsa bütün girdi geçersizdir.\n"
    "- `rate_a_column` ile `rate_b_column` farklıdır ve ikisi de tabloda vardır; `cross_rate_column` tabloda "
    "yoktur. Adlar birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan "
    "oluşan ad sıradan bir addır.\n"
    "- Her satır başlık genişliğindedir. Adı geçmeyen sütunların hücreleri denetlenmez ve olduğu gibi kopyalanır. "
    "Çıkış: girdi sütunları aynı sırayla, sonra yeni sütun; satırlar girdi sırasıyla, yinelenen satırlar ayrı "
    "ayrı işlenir. Satırsız tablo: yalnız sütun adı eklenir; `decimals` ve sütun kuralları yine denetlenir.\n\n"
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç verilmez. Yinelenen JSON anahtarı "
    "INVALID_JSON döndürür.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "rate_a_column", "rate_b_column", "cross_rate_column", "decimals"],
    "description": "Tablo, r1 (1 A kaç X) ve r2 (1 B kaç X) sütunlarının adları, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "rate_a_column": SUTUN_ADI, "rate_b_column": SUTUN_ADI, "cross_rate_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["rate-columns-only", "with-other-columns"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-rate",
            "result-integer-digits-max"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "half-up-tie", "name-matching", "not-a-tie", "unchecked-cells",
         "zero-result"]
KAPSAM = {
    "rate-columns-only": "Tabloda yalnız iki kur sütunu: tam bölünen, sonlu ve devirli oranlar.",
    "with-other-columns": "Tarih ve para birimi kodu sütunlarıyla, USD ortak birimli dört çapraz kur.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "positive-rate": "En küçük pozitif kur `0.00000001` her iki sütunda geçerli; `0`, `0.00000000`, `-0` ve "
                     "negatif kur INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı kur kesin bölünür; 9 kesir basamaklı kur INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı kur hücresi geçerli; 33 tam basamaklı hücre INVALID_INPUT.",
    "result-integer-digits-max": "32 tam basamaklı yuvarlanmış sonuç geçerli; bölmeyle ya da yuvarlamayla 33 "
                                 "basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adı eklenir; `decimals` 9 ve aynı iki kur sütunu satırsızken de "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.125 → 0.13, 0.135 → 0.14, 2.5 → 3, 0.000000005 → 0.00000001.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan oranlar (0.12499999, 0.12500001, 0.3125, 1/3, 2/3) en yakına.",
    "zero-result": "Sıfıra yuvarlanan çok küçük oran `0.00` ya da `0.00000000` olarak işaretsiz yazılır.",
    "equal-decimal-forms": "`007`, `002`, `01.5`, `1.50000000`, `0100` gibi yazımlar sayısal değeriyle bölünür; "
                           "hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı işlenir; tekilleştirme ve sıralama yok.",
    "name-matching": "Harf duyarlı eşleşme (`USD_TRY` ile `usd_try` ayrı sütun), kırpılmayan ad, yalnız boşluktan "
                     "oluşan sütun adları; `usd_try` ve `\" r2\"` tabloda yoksa INVALID_INPUT.",
    "unchecked-cells": "Adı geçmeyen sütunlarda boş metin, boşluk, harf, `-0`, `1e3` denetlenmez ve aynen kopyalanır.",
}
ORNEK_GECERLI = "with-other-columns"
ORNEK_GECERSIZ = "zero-rate-a"
OGRETI = ("Aynı ortak para birimine göre yazılmış iki kurun oranı çapraz kurdur: 1 A = r1 X ve 1 B = r2 X ise "
          "1 A = r1 / r2 B. Oran kesin kesir olarak hesaplanır ve yalnız sonda bir kez, tam yarıda sıfırdan uzağa "
          "yuvarlanır. Kurlar sıfırdan büyük olmalıdır; tek bir bozuk kur bütün girdiyi geçersiz kılar.")
KAYNAK = ("Genel kambiyo aritmetiği: ortak para birimine göre yazılmış iki kurun oranı. Kotasyon düzeni için kamuya "
          "açık başvuru ABD Federal Reserve Kurulu H.10 \"Foreign Exchange Rates\" yayınıdır (kurlar tek ortak birime, "
          "USD'ye göre verilir); yayından tablo ya da değer kopyalanmadı, vektörlerdeki kurlar örnek değerlerdir. "
          "Beklenen oranlar beceri koşusundan önce elle uzun bölmeyle hesaplandı; ayrıca yalnız aritmetik denetimi "
          "için `fractions.Fraction` ile kesin oran ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin oran r1 / r2 (kesir ya da uzun bölme), sonra `decimals` basamağından sonra kalan kısım
yarıyla karşılaştırılır; yarı ya da üstüyse son basamak bir artar (oran hep pozitif olduğundan `half_up` burada
yukarı demektir). Sonuç tam `decimals` kesir basamağıyla yazılır.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir, girdi hücreleri değişmez.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2`
  olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir; bu yalnız JSON çağrı testinde sınanabilir.
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle yazılamaz; vektör yok.
- Kur hücresinde sondaki satır sonu (`"1\\n"`) için vektör yok: sözleşme "sondaki boşluk geçersiz" der ama satır
  sonunun bu boşluğa girip girmediğini açıkça söylemez.
- 32 tam basamak sınırı sözleşmede açıkça yuvarlanmış sonuca uygulanır.

## rate-columns-only
Sütunlar r1, r2; yeni sütun `oran`, decimals 2.
32 / 8 = 4 → 4.00. 3 / 4 = 0.75 → 0.75. 10 / 3 = 3.333… → 3.33 (3. basamak 3). 1 / 7 = 0.142857… → 0.14.

## with-other-columns
Ortak birim USD; decimals 4; `tarih`, `a_kod`, `b_kod` denetlenmez.
EUR/GBP: 1.0850 / 1.2700 = 217/254. 254 × 0.8543 = 216.9922, kalan 0.0078 / 254 = 0.0000307… → 0.8543|307 →
0.8543.
GBP/JPY: 1.2700 / 0.0067 = 12700/67. 67 × 189 = 12663, kalan 37/67 = 0.552238… → 189.5522|38 → 189.5522.
CHF/EUR: 1.1300 / 1.0850 = 226/217. 1 + 9/217 = 1.041474… → 1.0414|74 → 1.0415.
TRY/EUR: 0.0290 / 1.0850 = 29/1085 = 0.026728… → 0.0267|28 → 0.0267.

## decimals-range
decimals 0: 7/2 = 3.5 → 4; 10/4 = 2.5 → 3; 1/4 = 0.25 → 0; 20/3 = 6.666… → 7; 1/2 = 0.5 → 1. Nokta yazılmaz.
decimals 8: 1/7 = 0.14285714|2857… → 0.14285714; 2/3 = 0.66666666|66… → 0.66666667; 5/4 = 1.25 → 1.25000000.
decimals 9, -1 ve `"2"` (metin) şemaya uymaz → INVALID_INPUT.

## positive-rate
decimals 8: 0.00000001 / 0.00000001 = 1 → 1.00000000; 0.00000001 / 1 → 0.00000001;
1 / 0.00000001 = 100000000 → 100000000.00000000.
Kur `0` (2. satırda, 1. satır geçerli), `0.00000000`, `-0` ve `-1.0850` → INVALID_INPUT (> 0 değil).

## fraction-digits-max
decimals 8: 1.12345678 / 1 → 1.12345678; 1 / 0.12345678 = 100000000/12345678 = 8.10000066|42… → 8.10000066;
0.99999999 / 0.00000001 = 99999999 → 99999999.00000000.
Kur `1.123456789` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. decimals 0: N / 1 → N; N.49999999 / 1 → N (kalan yarıdan küçük); N / N = 1 → 1.
Kur `1` ve ardından 32 sıfır (33 tam basamak) → INVALID_INPUT.

## result-integer-digits-max
decimals 0: 10^23 (`1` ve 23 sıfır) / 0.00000001 = 10^31 → `1` ve 31 sıfır (32 basamak, geçerli).
10^24 / 0.00000001 = 10^32 (33 basamak) → INVALID_INPUT.
N.5 / 1, decimals 0 → tam yarı, yukarı → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
columns [kod, r1, r2], rows [], decimals 0 → columns [kod, r1, r2, capraz_kur], rows [].
Satırsızken decimals 9 → INVALID_INPUT; rate_a_column = rate_b_column = r1 → INVALID_INPUT.

## half-up-tie
decimals 2: 1/8 = 0.125 → 0.13; 0.27/2 = 0.135 → 0.14; 3/8 = 0.375 → 0.38.
decimals 8: 0.00000001 / 2 = 0.000000005 → 0.00000001; 0.00000003 / 2 = 0.000000015 → 0.00000002;
0.00000001 / 4 = 0.0000000025 → 0.00000000 (yarının altında).
decimals 0 tam yarıları (2.5 → 3, 3.5 → 4, 0.5 → 1) decimals-range vektöründe.

## not-a-tie
decimals 2: 0.12499999 / 1 → 0.12; 0.12500001 / 1 → 0.13; 5/16 = 0.3125 → 0.31 (kalan 0.0025 < 0.005);
1/3 → 0.33; 2/3 → 0.67.

## zero-result
decimals 2: 1/300 = 0.00333… → 0.00; 0.00000001 / N → 0.00; 1/200 = 0.005 tam yarı → 0.01 (sıfır değil).
decimals 8 örneği (0.0000000025 → 0.00000000) half-up-tie vektöründe.

## equal-decimal-forms
decimals 2: 007 / 002 = 3.5 → 3.50; 1.50000000 / 01.5 = 1 → 1.00; 0100 / 10.0 = 10 → 10.00;
0.5 / 00.25 = 2 → 2.00. Hücreler olduğu gibi kalır.

## duplicate-rows
decimals 3: (A, 2, 4) üç kez → her biri 0.500; (B, 1, 3) → 0.333. Sıra girdideki gibi: A, A, B, A.

## name-matching
Tabloda `usd_try`, `USD_TRY`, `b` ayrı sütunlar; rate_a_column `USD_TRY` (9), rate_b_column `b` (3), yeni sütun
`Usd_try` (tabloda yok) → 9/3 = 3, decimals 0 → 3. Harfe duyarsız eşleşme `usd_try` (1) seçseydi 1/3 → 0 olurdu.
Yalnız boşluk adlar: sütunlar `r1`, `" "`; rate_b_column `" "`, yeni sütun `"  "` (iki boşluk) → 6/4 = 1.5,
decimals 1 → 1.5.
rate_a_column `usd_try`, tabloda yalnız `USD_TRY` varken → INVALID_INPUT. rate_b_column `" r2"`, tabloda `r2` varken
→ INVALID_INPUT (kırpma yok).

## unchecked-cells
decimals 1, sütunlar not, r1, r2, etiket. not ve etiket hücreleri (boş, boşluk, `abc`, `-0`, `1e3`, `-`) aynen
kopyalanır. 3/2 = 1.5 → 1.5; 1/4 = 0.25 → 0.3 (tam yarı, yukarı); 9/9 = 1 → 1.0.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, a="r1", b="r2", sonuc="oran": {  # noqa: E731
    "table": tablo, "rate_a_column": a, "rate_b_column": b, "cross_rate_column": sonuc, "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
R = ["r1", "r2"]
RO = ["r1", "r2", "oran"]
N = "9" * 32
YALIN = [["32", "8"], ["3", "4"], ["10", "3"], ["1", "7"]]
KURLAR = [["2026-12-01", "EUR", "GBP", "1.0850", "1.2700"], ["2026-12-01", "GBP", "JPY", "1.2700", "0.0067"],
          ["2026-12-02", "CHF", "EUR", "1.1300", "1.0850"], ["2026-12-02", "TRY", "EUR", "0.0290", "1.0850"]]
KUR_SUT = ["tarih", "a_kod", "b_kod", "a_usd", "b_usd"]
ONDALIK_SIFIR = [["7", "2"], ["10", "4"], ["1", "4"], ["20", "3"], ["1", "2"]]
ONDALIK_SEKIZ = [["1", "7"], ["2", "3"], ["5", "4"]]
EN_KUCUK = [["0.00000001", "0.00000001"], ["0.00000001", "1"], ["1", "0.00000001"]]
KESIR8 = [["1.12345678", "1"], ["1", "0.12345678"], ["0.99999999", "0.00000001"]]
TAM32 = [[N, "1"], [N + ".49999999", "1"], [N, N]]
YARI2 = [["1", "8"], ["0.27", "2"], ["3", "8"]]
YARI8 = [["0.00000001", "2"], ["0.00000003", "2"], ["0.00000001", "4"]]
YAKIN = [["0.12499999", "1"], ["0.12500001", "1"], ["5", "16"], ["1", "3"], ["2", "3"]]
SIFIR = [["1", "300"], ["0.00000001", N], ["1", "200"]]
BICIM = [["007", "002"], ["1.50000000", "01.5"], ["0100", "10.0"], ["0.5", "00.25"]]
YINE = [["A", "2", "4"], ["A", "2", "4"], ["B", "1", "3"], ["A", "2", "4"]]
DENETSIZ = [["", "3", "2", "abc"], [" ", "1", "4", "-0"], ["-", "9", "9", "1e3"]]
GECERLI = [["1.0850", "1.2700"]]
VEKTORLER = [
    {"id": "rate-columns-only", "case": "typical", "covers": ["rate-columns-only"], "oracle": "rate-columns-only",
     "input": B(T(R, YALIN), 2), "expected": SONUC(RO, EK(YALIN, ["4.00", "0.75", "3.33", "0.14"]))},
    {"id": "with-other-columns", "case": "typical", "covers": ["with-other-columns"], "oracle": "with-other-columns",
     "input": B(T(KUR_SUT, KURLAR), 4, "a_usd", "b_usd", "capraz"),
     "expected": SONUC(KUR_SUT + ["capraz"], EK(KURLAR, ["0.8543", "189.5522", "1.0415", "0.0267"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(R, ONDALIK_SIFIR), 0),
     "expected": SONUC(RO, EK(ONDALIK_SIFIR, ["4", "3", "0", "7", "1"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(R, ONDALIK_SEKIZ), 8),
     "expected": SONUC(RO, EK(ONDALIK_SEKIZ, ["0.14285714", "0.66666667", "1.25000000"]))},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(R, GECERLI), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(R, GECERLI), "2")},
    {"id": "smallest-positive-rate", "case": "boundary", "covers": ["positive-rate"], "oracle": "positive-rate",
     "input": B(T(R, EN_KUCUK), 8),
     "expected": SONUC(RO, EK(EN_KUCUK, ["1.00000000", "0.00000001", "100000000.00000000"]))},
    {"id": "zero-rate-a", "case": "invalid", "covers": ["positive-rate"], "oracle": "sozlesme",
     "input": B(T(R, [["1.0850", "1.2700"], ["0", "1.2700"]]), 4)},
    {"id": "zero-rate-b-fraction", "case": "invalid", "covers": ["positive-rate"], "oracle": "sozlesme",
     "input": B(T(R, [["1.0850", "0.00000000"]]), 4)},
    {"id": "negative-zero-rate-b", "case": "invalid", "covers": ["positive-rate"], "oracle": "sozlesme",
     "input": B(T(R, [["1.0850", "-0"]]), 4)},
    {"id": "negative-rate-a", "case": "invalid", "covers": ["positive-rate"], "oracle": "sozlesme",
     "input": B(T(R, [["-1.0850", "1.2700"]]), 4)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(R, KESIR8), 8),
     "expected": SONUC(RO, EK(KESIR8, ["1.12345678", "8.10000066", "99999999.00000000"]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(R, [["1", "1.123456789"]]), 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "result-integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(R, TAM32), 0), "expected": SONUC(RO, EK(TAM32, [N, N, "1"]))},
    {"id": "integer-digits-over-cell", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(R, [["1" + "0" * 32, "1"]]), 0)},
    {"id": "result-integer-digits-max", "case": "boundary", "covers": ["result-integer-digits-max"],
     "oracle": "result-integer-digits-max", "input": B(T(R, [["1" + "0" * 23, "0.00000001"]]), 0),
     "expected": SONUC(RO, [["1" + "0" * 23, "0.00000001", "1" + "0" * 31]])},
    {"id": "result-integer-digits-over", "case": "invalid", "covers": ["result-integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(R, [["2", "1"], ["1" + "0" * 24, "0.00000001"]]), 0)},
    {"id": "result-over-by-rounding", "case": "invalid", "covers": ["result-integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(R, [[N + ".5", "1"]]), 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["kod", "r1", "r2"], []), 0, sonuc="capraz_kur"),
     "expected": SONUC(["kod", "r1", "r2", "capraz_kur"], [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(R, []), 9)},
    {"id": "no-rows-same-columns", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(R, []), 2, "r1", "r1")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(R, YARI2), 2), "expected": SONUC(RO, EK(YARI2, ["0.13", "0.14", "0.38"]))},
    {"id": "half-up-tie-eighth", "case": "edge", "covers": ["half-up-tie", "zero-result"], "oracle": "half-up-tie",
     "input": B(T(R, YARI8), 8), "expected": SONUC(RO, EK(YARI8, ["0.00000001", "0.00000002", "0.00000000"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(R, YAKIN), 2), "expected": SONUC(RO, EK(YAKIN, ["0.12", "0.13", "0.31", "0.33", "0.67"]))},
    {"id": "zero-result", "case": "edge", "covers": ["zero-result"], "oracle": "zero-result",
     "input": B(T(R, SIFIR), 2), "expected": SONUC(RO, EK(SIFIR, ["0.00", "0.00", "0.01"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(R, BICIM), 2), "expected": SONUC(RO, EK(BICIM, ["3.50", "1.00", "10.00", "2.00"]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": B(T(["kod", "r1", "r2"], YINE), 3),
     "expected": SONUC(["kod", "r1", "r2", "oran"], EK(YINE, ["0.500", "0.500", "0.333", "0.500"]))},
    {"id": "name-case-sensitive", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(["usd_try", "USD_TRY", "b"], [["1", "9", "3"]]), 0, "USD_TRY", "b", "Usd_try"),
     "expected": SONUC(["usd_try", "USD_TRY", "b", "Usd_try"], [["1", "9", "3", "3"]])},
    {"id": "name-whitespace-only", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(["r1", " "], [["6", "4"]]), 1, "r1", " ", "  "),
     "expected": SONUC(["r1", " ", "  "], [["6", "4", "1.5"]])},
    {"id": "unchecked-cells", "case": "edge", "covers": ["unchecked-cells"], "oracle": "unchecked-cells",
     "input": B(T(["not", "r1", "r2", "etiket"], DENETSIZ), 1),
     "expected": SONUC(["not", "r1", "r2", "etiket", "oran"], EK(DENETSIZ, ["1.5", "0.3", "1.0"]))},
    # önkoşullar ve şema
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(T(["USD_TRY", "b"], [["9", "3"]]), 0, "usd_try", "b")},
    {"id": "name-not-trimmed", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(T(R, [["6", "4"]]), 1, "r1", " r2")},
    {"id": "rate-cell-empty", "case": "invalid", "oracle": "sozlesme", "input": B(T(R, [["1.0850", ""]]), 4)},
    {"id": "rate-cell-trailing-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(R, [["1.0850 ", "1.2700"]]), 4)},
    {"id": "rate-cell-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": B(T(R, [["+1.0850", "1.2700"]]), 4)},
    {"id": "rate-cell-exponent-comma", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(R, [["1.0850", "1e2"], ["1,0850", "1.2700"]]), 4)},
    {"id": "result-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["r1", "r2", "oran"], [["1", "2", "x"]]), 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": B(T(R, [["1", "2"], ["3"]]), 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(R, GECERLI), 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(R, GECERLI), 2), "direction": "inverse"}},
]
