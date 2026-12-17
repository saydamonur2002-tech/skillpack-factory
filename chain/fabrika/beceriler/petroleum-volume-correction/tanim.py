from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "petroleum-volume-correction"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Correct observed liquid volumes to a reference temperature with a per-row volumetric expansion "
            "coefficient (linear model, exact fractions) and append the result as a new column of the shared table.")
GOVDE = (
    "Uyarı (kapsam): Bu beceri resmî ölçü, gümrük, vergi ya da ticari teslim hesabının yerine geçmez. ASTM D1250 / "
    "API MPMS Bölüm 11.1 hacim düzeltme tabloları kullanılmaz; beceri yalnız genel doğrusal ısıl genleşme modelini "
    "uygular, sonuçlar resmî tabloyla bulunan değerden farklı olur.\n\n"
    "Her satırda gözlenen hacmi (litre), gözlenen sıcaklık (°C) ve satırın hacimsel genleşme katsayısıyla (1/°C) "
    "referans sıcaklıktaki hacme çevirir ve sonucu `output_column` adıyla tablonun sonuna ekler: "
    "payda = 1 + α · (T − T_ref), V_ref = V / payda. Bütün adımlar kesin kesirle yapılır; ara yuvarlama yoktur.\n\n"
    "Girdi: `table`, `volume_column`, `temperature_column`, `coefficient_column`, `reference_temperature` (ondalık "
    "metin), `output_column`, `decimals` (0–8 tam sayı); yedi alan zorunlu, başka alan yok.\n\n"
    "- Ad eşleşmesi birebir dizgi eşitliğidir: harf duyarlı, kırpma ya da Unicode normalleştirme yok. Yalnız "
    "boşluktan oluşan ad geçerlidir; boş ad geçersizdir. Üç girdi sütunu tabloda bulunur ve birbirinden farklıdır; "
    "`output_column` tabloda yoktur.\n"
    "- Adı geçen üç sütunun hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki "
    "sıfırlar kabul, `-0` sıfırdır): V ≥ 0; −50 ≤ T ≤ 100; 0 ≤ α ≤ 0.01. Adı geçmeyen sütunlar denetlenmez, "
    "birebir kopyalanır.\n"
    "- `reference_temperature` JSON dizgisi olarak ondalık metin, −50 ≤ T_ref ≤ 100; `decimals` JSON tam sayısı "
    "0–8. İkisi de satır olmasa da doğrulanır.\n"
    "- payda ≤ 0 ise bütün girdi geçersizdir.\n"
    "- Sonuç yalnız son adımda `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa) ve "
    "her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). `-0` yazılmaz. Yuvarlanmış "
    "sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları aynı sırayla, sonra `output_column`; satırlar girdi sırasıyla, hücreler değişmeden. "
    "Satırsız tablo: yalnız sütun adı eklenir.\n\n"
    "Kapsam dışı: yoğunluk düzeltmesi ve yoğunluktan katsayı türetme, basınç düzeltmesi, API gravite, kütle, resmî "
    "tablo yuvarlama kuralları, birim dönüşümü, ürün sınıfı seçimi.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "volume_column", "temperature_column", "coefficient_column", "reference_temperature",
                 "output_column", "decimals"],
    "description": "Tablo, hacim, sıcaklık ve katsayı sütunlarının adları, referans sıcaklık, yeni sütun adı, "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "volume_column": SUTUN_ADI, "temperature_column": SUTUN_ADI,
        "coefficient_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "reference_temperature": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["unchecked-columns", "warm-and-cold"]
SINIRLAR = ["coefficient-range", "decimals-range", "denominator-positive", "fraction-digits-max",
            "integer-digits-max", "no-rows", "reference-temperature-range", "temperature-range", "volume-min"]
UCLAR = ["equal-decimal-forms", "exact-name-match", "half-up-tie", "negative-zero", "not-a-tie",
         "temperature-at-reference", "whitespace-name"]
KAPSAM = {
    "warm-and-cold": "T_ref 15: T_ref üstündeki sıcaklıkta hacim küçülür, altındakinde büyür; sıfır hacim ve "
                     "T = T_ref satırı aynı tabloda.",
    "unchecked-columns": "Adı geçmeyen `not` sütunundaki boş ve boşluklu hücreler denetlenmez, aynen kopyalanır; "
                         "`decimals` 0 ve tam yarı.",
    "temperature-range": "T −50 ve 100 geçerli; −50.00000001 ve 100.00000001 INVALID_INPUT.",
    "coefficient-range": "α 0 ve 0.01 geçerli; 0.01000001 ve −0.00000001 INVALID_INPUT.",
    "volume-min": "V 0, -0 ve 0.00000001 geçerli; −0.00000001 INVALID_INPUT.",
    "reference-temperature-range": "T_ref −50 ve 100 geçerli; −50.00000001 (satırsız tabloda da) ve 100.00000001 "
                                   "ile JSON sayısı 15 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 (satırsız tabloda da) ve −1 INVALID_INPUT.",
    "denominator-positive": "payda 0 ve −0.5 INVALID_INPUT (diğer satırlar geçerli olsa da); hemen içindeki "
                            "payda 0.0000000001 geçerli.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; bölmeyle ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve T_ref kesin hesaplanır; hücrede 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sütun adı eklenir; adı geçen sütun yine tabloda bulunmalıdır.",
    "half-up-tie": "Bölüm tam yarıda sıfırdan uzağa: 0.125 → 0.13, 2.005 → 2.01, 100.5 → 101.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan bölümler (0.12499999, 0.12500001, 2/3, 5/6) en yakına.",
    "negative-zero": "Hacim `-0` ve `-0.0`, sıcaklık `-0`: sonuç `0`, `-0` yazılmaz.",
    "equal-decimal-forms": "`010`, `025.0`, `0.00100`, `00.0`, `-0010`, `0.0100` ve T_ref `015.000` sayısal "
                           "değeriyle hesaplanır; hücreler olduğu gibi kalır.",
    "temperature-at-reference": "T = T_ref (yazımı farklı olsa da) iken payda 1; α 0.01 olsa da hacim değişmez.",
    "whitespace-name": "Yalnız boşluktan oluşan sütun adları (`\" \"`, `\"  \"`) geçerli ve birbirinden farklı.",
    "exact-name-match": "`Hacim` ile `hacim` ayrı adlardır; birleşik ve ayrık yazılmış `ölçüm` eşleşmez.",
}
ORNEK_GECERLI = "warm-and-cold"
ORNEK_GECERSIZ = "denominator-zero"
OGRETI = ("Gözlenen hacim, doğrusal ısıl genleşme modeliyle referans sıcaklığa çevrilir: payda = 1 + α · (T − T_ref), "
          "V_ref = V / payda. Hesap kesin kesirle yapılır ve yalnız sonda bir kez `half_up` ile yuvarlanır. Payda "
          "sıfır ya da eksiyse, ya da yuvarlanmış sonuç 32 tam basamağı aşarsa, tek bir satırda bile olsa bütün "
          "girdi geçersizdir. Resmî petrol ölçüm tablolarının yerine geçmez.")
KAYNAK = ("Model: hacimsel ısıl genleşmenin genel fizik tanımı, V_T = V_ref · (1 + α · (T − T_ref)) (kamuya açık "
          "ders kitabı tanımı, ör. OpenStax University Physics Volume 2, \"Thermal Expansion\"); V_ref bu tanımdan "
          "bölmeyle bulunur. Resmî hacim düzeltme tablolarından hiçbir değer kullanılmadı. Yuvarlama: tam yarıda "
          "sıfırdan uzağa (IEEE 754-2008 roundTiesToAway, ondalık basamağa uygulanmış). Beklenen sonuçlar beceri "
          "koşusundan önce elle uzun bölmeyle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce payda = 1 + α · (T − T_ref) kesin olarak, sonra V / payda uzun bölmeyle; `decimals`
basamağından sonraki kalan yarıyla karşılaştırılır, tam yarıda ve üstünde yukarı (V ≥ 0 ve payda > 0 olduğundan
sonuç hiç eksi değildir; yukarı = sıfırdan uzağa). Aksi belirtilmedikçe sütunlar V, T, a; T_ref 15; yeni sütun V15.

Varsayımlar (sözleşme açıkça söylemiyor ya da yalnız örnekle gösteriyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; yeni sütun en sona eklenir.
- Sonucun tam kısmı baştaki sıfırsız yazılır; 1'den küçük sonuç `0.` ile başlar (`0.13`). Sözleşme bunu yalnız
  `0.00` örneğiyle gösterir.
- Sondaki sıfırlı yazım (`0.0100`) sayısal değeriyle karşılaştırılır: α = 0.01, sınır içinde.
- Sabit `decimals` 2.0 (JSON ondalık sayı) sözleşmeye göre geçersizdir, ama vectors.json JCS ile yazıldığından
  2.0 `2` olur ve girdi geçerli hâle gelir; bu yüzden bu durum için vektör yazılmadı.

## warm-and-cold (sözleşme Örnek 1)
decimals 2, sütunlar tank, hacim, sicaklik, alfa; yeni sütun hacim_15.
T1 payda 1 + 0.00095 · 10 = 1.0095; 1.0095 · 9905 = 9999.0975, kalan 0.9025 / 1.0095 = 0.894… → 9905.894… →
9905.89. T2 payda 1 + 0.0012 · (−10) = 0.988; 5000 / 0.988 = 5060.7287… → 5060.73. T3 0 → 0.00.
T4 T = T_ref → payda 1 → 2000.00. T5 payda 1 + 0.00085 · (−27.5) = 0.976625; 0.976625 · 31982 = 31234.42075,
kalan 0.07925 / 0.976625 = 0.0811… → 31982.0811… → 31982.08.

## unchecked-columns (sözleşme Örnek 2)
decimals 0, sütunlar V, T, a, not. 101.505 / 1.01 = 100.5 tam yarı → 101. α 0 → payda 1 → 1000.5 → 1001.
payda 1 + 0.0004 · (−65) = 0.974; 2500 / 0.974 = 2566.735… → 2567. `not` hücreleri `""`, `x`, `" "` aynen.

## temperature-range
decimals 4. T −50: payda 1 + 0.001 · (−65) = 0.935; 1000 / 0.935 = 200000 / 187 = 1069.51871… → 1069.5187.
T 100: payda 1 + 0.001 · 85 = 1.085; 1000 / 1.085 = 200000 / 217 = 921.65898… → 921.6590.
V 0, T 100, α 0.01 → payda 1.85 → 0.0000.
T −50.00000001 ve 100.00000001 → INVALID_INPUT.

## coefficient-range
decimals 2. α 0 → 500.00. α 0.01, T 40: payda 1.25 → 500 / 1.25 = 400.00. α 0.01, T −50: payda 1 − 0.65 = 0.35 →
500 / 0.35 = 1428.5714… → 1428.57. α 0.01000001 ve −0.00000001 → INVALID_INPUT.

## volume-min
decimals 8. V 0 ve -0, T 30, α 0.001 → 0.00000000. V 0.00000001, T 15, α 0.005 → payda 1 → 0.00000001.
V 0.00000001, T −35, α 0.01 → payda 0.5 → 0.00000002. V −0.00000001 → INVALID_INPUT.

## reference-temperature-range
decimals 3. T_ref −50: T 100, α 0.002 → payda 1 + 0.002 · 150 = 1.3 → 1000 / 1.3 = 769.2307… → 769.231;
T −50 → payda 1 → 1000.000.
T_ref 100: T −50, α 0.002 → payda 1 − 0.3 = 0.7 → 1000 / 0.7 = 1428.5714… → 1428.571; T 100 → 1000.000.
T_ref −50.00000001 (satırsız) ve 100.00000001 → INVALID_INPUT; JSON sayısı 15 → INVALID_INPUT.

## decimals-range
0 ve 8 yukarıdaki vektörlerde (unchecked-columns, negative-zero; volume-min). 9 (satırsız) ve −1 → INVALID_INPUT.

## denominator-positive
T_ref 50, α 0.01, T −50, V 0 → payda 1 + 0.01 · (−100) = 0 → INVALID_INPUT (ilk satırın paydası 0.97, geçerli).
T_ref 100, α 0.01, T −50 → payda 1 − 1.5 = −0.5 → INVALID_INPUT.
Hemen içi: T_ref 49.99999999, α 0.01, T −50 → T − T_ref = −99.99999999 → α · fark = −0.9999999999 →
payda 0.0000000001. decimals 2: 0.00000001 / 0.0000000001 = 100 → 100.00; 0.5 / 0.0000000001 = 5000000000 →
5000000000.00. α 0, T 80 → payda 1 → 7.00. T = T_ref → 1.00.

## integer-digits-max
N = 32 dokuz. decimals 0. N, T 15 → payda 1 → N. N.4, α 0 → N (0.4 < 0.5). 1 → 1.
N, T 40, α 0.01 → payda 1.25 → N · 0.8 = 79999999999999999999999999999999.2 → 7 ve 31 dokuz (32 basamak).
N, T 5, α 0.001 → payda 0.99 → 1010101…01.0… (33 tam basamak) → INVALID_INPUT.
N.5, payda 1 → yarım yukarı → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı değerler (0.00000001, 49.99999999) volume-min ve denominator-positive vektörlerinde kesin
hesaplanır. V `1.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
columns [V, T, a], rows [] → columns [V, T, a, V15], rows []. Satırsızken bilinmeyen `volume_column` →
INVALID_INPUT.

## half-up-tie
decimals 2. α 0.01, T 40 → payda 1.25: 0.15625 / 1.25 = 0.125 → 0.13; 2.50625 / 1.25 = 2.005 → 2.01.
α 0.01, T −5 → payda 0.8: 0.1 / 0.8 = 0.125 → 0.13. α 0 → 0.005 → 0.01.

## not-a-tie
decimals 2, α 0: 0.12499999 → 0.12; 0.12500001 → 0.13. α 0.01, T 65 → payda 1.5 → 1 / 1.5 = 0.666… → 0.67.
α 0.01, T 35 → payda 1.2 → 1 / 1.2 = 0.8333… → 0.83.

## negative-zero
decimals 0. V -0, T 20, α 0.001 → 0 → `0`. V -0.0, T -0, α 0 → `0`. V 0.4, α 0 → 0.4 → `0`.

## equal-decimal-forms
decimals 2, T_ref `015.000` = 15. `010`, `025.0`, `0.00100` → payda 1 + 0.001 · 10 = 1.01 → 10 / 1.01 =
9.90099… → 9.90. `0100.50`, `15`, `00.0` → 100.50. `2000`, `-0010`, `0.0005` → payda 1 + 0.0005 · (−25) = 0.9875
→ 2025.3164… → 2025.32. `500`, `40`, `0.0100` → payda 1.25 → 400.00. `500`, `40`, `-0` → payda 1 → 500.00.

## temperature-at-reference
decimals 2, T_ref −12.5. 123.456, −12.5, α 0.01 → payda 1 → 123.456 → 123.46. 7, `-12.50`, 0.0099 → 7.00.
0.005, −12.5, 0.001 → 0.005 tam yarı → 0.01.

## whitespace-name
sütunlar `" "`, T, a; volume_column `" "`, output_column `"  "` (iki boşluk, tabloda yok). decimals 1.
100, 25, 0.001 → payda 1.01 → 99.0099… → 99.0.

## exact-name-match
sütunlar `Hacim`, `ölçüm` (birleşik ö, ç, ü), a; output_column `hacim` (tabloda yok, harf duyarlı). decimals 2.
1000, 35, 0.001 → payda 1.02 → 980.3921… → 980.39.
volume_column `hacim` (tabloda `Hacim`) → INVALID_INPUT. temperature_column ayrık yazılmış `ölçüm`
(o + U+0308, c + U+0327, u + U+0308) → INVALID_INPUT.

## Diğer geçersizler (sözleşme maddeleri)
Adı geçen sütunda boş hücre; `volume_column` = `temperature_column`; `output_column` tabloda var;
eksik `decimals`; bilinmeyen alan → hepsi INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def P(tablo, tref="15", ondalik=2, hacim="V", sicaklik="T", katsayi="a", cikti="V15"):
    return {"table": tablo, "volume_column": hacim, "temperature_column": sicaklik, "coefficient_column": katsayi,
            "reference_temperature": tref, "output_column": cikti, "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
VTA = ["V", "T", "a"]
VTAO = ["V", "T", "a", "V15"]
N = "9" * 32
OLCUM = "\u00f6l\u00e7\u00fcm"
OLCUM_AYRIK = "o\u0308lc\u0327u\u0308m"

ORNEK1 = [["T1", "10000", "25", "0.00095"], ["T2", "5000", "5", "0.0012"], ["T3", "0", "40", "0.0007"],
          ["T4", "2000", "15", "0.00095"], ["T5", "31234.5", "-12.5", "0.00085"]]
ORNEK2 = [["101.505", "25", "0.001", ""], ["1000.5", "30", "0", "x"], ["2500", "-50", "0.0004", " "]]
SICAKLIK = [["1000", "-50", "0.001"], ["1000", "100", "0.001"], ["0", "100", "0.01"]]
KATSAYI = [["500", "40", "0"], ["500", "40", "0.01"], ["500", "-50", "0.01"]]
HACIM = [["0", "30", "0.001"], ["-0", "30", "0.001"], ["0.00000001", "15", "0.005"], ["0.00000001", "-35", "0.01"]]
TREF_ALT = [["1000", "100", "0.002"], ["1000", "-50", "0.002"]]
TREF_UST = [["1000", "-50", "0.002"], ["1000", "100", "0.002"]]
KUCUK_PAYDA = [["0.00000001", "-50", "0.01"], ["0.5", "-50", "0.01"], ["7", "80", "0"], ["1", "49.99999999", "0.01"]]
BASAMAK = [[N, "15", "0.001"], [N + ".4", "15", "0"], ["1", "15", "0"], [N, "40", "0.01"]]
YARI = [["0.15625", "40", "0.01"], ["2.50625", "40", "0.01"], ["0.1", "-5", "0.01"], ["0.005", "15", "0"]]
YARI_DEGIL = [["0.12499999", "15", "0"], ["0.12500001", "15", "0"], ["1", "65", "0.01"], ["1", "35", "0.01"]]
EKSI_SIFIR = [["-0", "20", "0.001"], ["-0.0", "-0", "0"], ["0.4", "15", "0"]]
YAZIMLAR = [["010", "025.0", "0.00100"], ["0100.50", "15", "00.0"], ["2000", "-0010", "0.0005"],
            ["500", "40", "0.0100"], ["500", "40", "-0"]]
REFERANS = [["123.456", "-12.5", "0.01"], ["7", "-12.50", "0.0099"], ["0.005", "-12.5", "0.001"]]

VEKTORLER = [
    {"id": "warm-and-cold", "case": "typical", "covers": ["warm-and-cold"], "oracle": "warm-and-cold",
     "input": P(T(["tank", "hacim", "sicaklik", "alfa"], ORNEK1), hacim="hacim", sicaklik="sicaklik",
                katsayi="alfa", cikti="hacim_15"),
     "expected": SONUC(["tank", "hacim", "sicaklik", "alfa", "hacim_15"],
                       EK(ORNEK1, ["9905.89", "5060.73", "0.00", "2000.00", "31982.08"]))},
    {"id": "unchecked-columns", "case": "typical", "covers": ["decimals-range", "half-up-tie", "unchecked-columns"],
     "oracle": "unchecked-columns",
     "input": P(T(["V", "T", "a", "not"], ORNEK2), ondalik=0),
     "expected": SONUC(["V", "T", "a", "not", "V15"], EK(ORNEK2, ["101", "1001", "2567"]))},
    # sınırlar
    {"id": "temperature-range-edges", "case": "boundary", "covers": ["temperature-range"],
     "oracle": "temperature-range", "input": P(T(VTA, SICAKLIK), ondalik=4),
     "expected": SONUC(VTAO, EK(SICAKLIK, ["1069.5187", "921.6590", "0.0000"]))},
    {"id": "temperature-below-min", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "15", "0.001"], ["1000", "-50.00000001", "0.001"]]))},
    {"id": "temperature-above-max", "case": "invalid", "covers": ["temperature-range"], "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "100.00000001", "0.001"]]))},
    {"id": "coefficient-range-edges", "case": "boundary", "covers": ["coefficient-range"],
     "oracle": "coefficient-range", "input": P(T(VTA, KATSAYI)),
     "expected": SONUC(VTAO, EK(KATSAYI, ["500.00", "400.00", "1428.57"]))},
    {"id": "coefficient-above-max", "case": "invalid", "covers": ["coefficient-range"], "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "20", "0.01000001"]]))},
    {"id": "coefficient-negative", "case": "invalid", "covers": ["coefficient-range"], "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "20", "-0.00000001"]]))},
    {"id": "volume-zero-and-tiny", "case": "boundary",
     "covers": ["decimals-range", "fraction-digits-max", "negative-zero", "volume-min"], "oracle": "volume-min",
     "input": P(T(VTA, HACIM), ondalik=8),
     "expected": SONUC(VTAO, EK(HACIM, ["0.00000000", "0.00000000", "0.00000001", "0.00000002"]))},
    {"id": "volume-negative", "case": "invalid", "covers": ["volume-min"], "oracle": "sozlesme",
     "input": P(T(VTA, [["-0.00000001", "20", "0.001"]]))},
    {"id": "reference-temperature-min", "case": "boundary", "covers": ["reference-temperature-range"],
     "oracle": "reference-temperature-range", "input": P(T(VTA, TREF_ALT), tref="-50", ondalik=3),
     "expected": SONUC(VTAO, EK(TREF_ALT, ["769.231", "1000.000"]))},
    {"id": "reference-temperature-max", "case": "boundary", "covers": ["reference-temperature-range"],
     "oracle": "reference-temperature-range", "input": P(T(VTA, TREF_UST), tref="100", ondalik=3),
     "expected": SONUC(VTAO, EK(TREF_UST, ["1428.571", "1000.000"]))},
    {"id": "reference-temperature-below-no-rows", "case": "invalid",
     "covers": ["no-rows", "reference-temperature-range"], "oracle": "sozlesme",
     "input": P(T(VTA, []), tref="-50.00000001")},
    {"id": "reference-temperature-above", "case": "invalid", "covers": ["reference-temperature-range"],
     "oracle": "sozlesme", "input": P(T(VTA, [["1000", "20", "0.001"]]), tref="100.00000001")},
    {"id": "reference-temperature-number", "case": "invalid", "covers": ["reference-temperature-range"],
     "oracle": "sozlesme", "input": P(T(VTA, [["1000", "20", "0.001"]]), tref=15)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": P(T(VTA, []), ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "20", "0.001"]]), ondalik=-1)},
    {"id": "denominator-zero", "case": "invalid", "covers": ["denominator-positive"], "oracle": "sozlesme",
     "input": P(T(VTA, [["10", "20", "0.001"], ["0", "-50", "0.01"]]), tref="50")},
    {"id": "denominator-negative", "case": "invalid", "covers": ["denominator-positive"], "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "-50", "0.01"]]), tref="100")},
    {"id": "denominator-tiny", "case": "boundary", "covers": ["denominator-positive", "fraction-digits-max"],
     "oracle": "denominator-positive", "input": P(T(VTA, KUCUK_PAYDA), tref="49.99999999"),
     "expected": SONUC(VTAO, EK(KUCUK_PAYDA, ["100.00", "5000000000.00", "7.00", "1.00"]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": P(T(VTA, BASAMAK), ondalik=0),
     "expected": SONUC(VTAO, EK(BASAMAK, [N, N, "1", "7" + "9" * 31]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": P(T(VTA, [[N, "5", "0.001"]]), ondalik=0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": P(T(VTA, [[N + ".5", "15", "0"]]), ondalik=0)},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": P(T(VTA, [["1.000000001", "20", "0.001"]]), ondalik=8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": P(T(VTA, [])), "expected": SONUC(VTAO, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": P(T(VTA, []), hacim="Hacim")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": P(T(VTA, YARI)), "expected": SONUC(VTAO, EK(YARI, ["0.13", "2.01", "0.13", "0.01"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": P(T(VTA, YARI_DEGIL)), "expected": SONUC(VTAO, EK(YARI_DEGIL, ["0.12", "0.13", "0.67", "0.83"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["decimals-range", "negative-zero"], "oracle": "negative-zero",
     "input": P(T(VTA, EKSI_SIFIR), ondalik=0), "expected": SONUC(VTAO, EK(EKSI_SIFIR, ["0", "0", "0"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": P(T(VTA, YAZIMLAR), tref="015.000"),
     "expected": SONUC(VTAO, EK(YAZIMLAR, ["9.90", "100.50", "2025.32", "400.00", "500.00"]))},
    {"id": "temperature-at-reference", "case": "edge", "covers": ["half-up-tie", "temperature-at-reference"],
     "oracle": "temperature-at-reference", "input": P(T(VTA, REFERANS), tref="-12.5"),
     "expected": SONUC(VTAO, EK(REFERANS, ["123.46", "7.00", "0.01"]))},
    {"id": "whitespace-name", "case": "edge", "covers": ["whitespace-name"], "oracle": "whitespace-name",
     "input": P(T([" ", "T", "a"], [["100", "25", "0.001"]]), ondalik=1, hacim=" ", cikti="  "),
     "expected": SONUC([" ", "T", "a", "  "], [["100", "25", "0.001", "99.0"]])},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match"], "oracle": "exact-name-match",
     "input": P(T(["Hacim", OLCUM, "a"], [["1000", "35", "0.001"]]), hacim="Hacim", sicaklik=OLCUM, cikti="hacim"),
     "expected": SONUC(["Hacim", OLCUM, "a", "hacim"], [["1000", "35", "0.001", "980.39"]])},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": P(T(["Hacim", "T", "a"], [["1000", "35", "0.001"]]), hacim="hacim")},
    {"id": "name-not-normalized", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": P(T(["V", OLCUM, "a"], [["1000", "35", "0.001"]]), sicaklik=OLCUM_AYRIK)},
    # önkoşullar ve şema
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "20", "0.001"], ["1000", "", "0.001"]]))},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "20", "0.001"]]), sicaklik="V")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": P(T(VTA, [["1000", "20", "0.001"]]), cikti="a")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in P(T(VTA, [["1000", "20", "0.001"]])).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**P(T(VTA, [["1000", "20", "0.001"]])), "density_column": "d"}},
]
