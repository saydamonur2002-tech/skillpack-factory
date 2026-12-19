from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "westgard-rules"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply single-level Westgard multirule checks (1-2s, 1-3s, 2-2s, R-4s, 4-1s, 10x) to ordered control "
            "measurements with a given target mean and SD, appending exact z, violated rules and status columns.")
GOVDE = (
    "Tek kontrol materyalinin tek düzeyine ait, ölçüm sırasıyla dizilmiş kontrol ölçümlerine verilen hedef "
    "ortalama (`mean`) ve standart sapmayla (`sd`) Westgard çok kurallı denetimini uygular; her satıra z değerini, "
    "ihlal edilen kuralları ve durum etiketini `z_column`, `rule_column`, `status_column` adlı üç yeni sütun "
    "olarak en sona ekler. Diğer sütunlar, satır sırası ve sayısı değişmez. Bu beceri tıbbi tanı, klinik karar, "
    "hasta sonucu onayı ya da akreditasyon denetimi değildir; yalnız verilen sayılara aritmetik kuralları "
    "uygular.\n\n"
    "Girdi: `table`, `value_column`, `mean`, `sd`, `z_column`, `rule_column`, `status_column`, `decimals` (0–8 JSON "
    "tam sayısı); sekizi de zorunlu, başka alan yok.\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır). Değer hücreleri, `mean` ve `sd` bu desene uyar; `sd` > 0. `mean`, `sd`, `decimals` satır olmasa da "
    "doğrulanır; veriden tahmin edilmez.\n"
    "- z = (değer − `mean`) / `sd`, kesin kesirle. Bütün kurallar yazılan değil kesin z ile ve kesin "
    "büyüktür/küçüktür ile değerlendirilir (|z| = 2, 3, 1 sınırı aşmış sayılmaz).\n"
    "- `1-2s`: |zᵢ| > 2. `1-3s`: |zᵢ| > 3. `2-2s`: zᵢ₋₁ ve zᵢ ikisi de > 2 ya da ikisi de < −2. `R-4s`: biri > 2, "
    "öteki < −2 (ardışık iki ölçüm, tek düzey). `4-1s`: zᵢ₋₃…zᵢ dördü de > 1 ya da dördü de < −1. `10x`: "
    "zᵢ₋₉…zᵢ onu da > 0 ya da onu da < 0; z = 0 hiçbir yana ait değildir.\n"
    "- Pencere ilk satırdan önceye uzanmaz, örtüşür ve ihlal pencerenin son satırına yazılır; reddedilen ölçümler "
    "sonraki pencerelerde kullanılır.\n"
    "- `z_column`: kesin z `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır, tam o kadar "
    "kesir basamağıyla yazılır; `-0` yazılmaz. Yazılacak z 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- `rule_column`: kurallar `;` ile, şu sırayla: `1-2s;1-3s;2-2s;R-4s;4-1s;10x`; kural yoksa `\"\"`. "
    "`status_column`: kural yoksa `accept`, yalnız `1-2s` varsa `warning`, diğerlerinden biri varsa `reject`.\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşleşir; `value_column` tabloda vardır; üç yeni ad tabloda "
    "yoktur ve birbirinden farklıdır; her satır başlık genişliğinde ve bütün hücreler JSON metnidir; adı geçmeyen "
    "sütunlar denetlenmez ve aynen taşınır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT "
    "yapar. Satırsız tablo: üç yeni sütun adı eklenir, `rows` boş.\n\n"
    "Kapsam dışı: çok düzeyli kurallar, düzeyler arası R-4s, ortalama ve standart sapmanın veriden tahmini, "
    "koşu/gün gruplaması, sigma metriği, kural seçimi ve sonuç onayı.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "value_column", "mean", "sd", "z_column", "rule_column", "status_column", "decimals"],
    "description": "Ölçüm tablosu, ölçüm sütunu, hedef ortalama ve standart sapma, üç yeni sütun adı ve z'nin kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI, "mean": _ONDALIK, "sd": _ONDALIK,
        "z_column": SUTUN_ADI, "rule_column": SUTUN_ADI, "status_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["in-control", "run-rules", "single-point-rules"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "limit-equality", "no-rows",
            "sd-positive", "window-start"]
UCLAR = ["decimal-forms", "exact-name-match", "exact-z-rules", "half-up-z", "negative-zero", "overlapping-windows",
         "zero-breaks-10x"]
KAPSAM = {
    "in-control": "Bütün ölçümler ±2 sd içinde ve dizi kuralı yok: hepsi `accept`; adı geçmeyen sütunlardaki boş ve "
                  "sayı olmayan hücreler aynen taşınır.",
    "single-point-rules": "Araya kontrol içi ölçümler girmiş tekil ihlaller: `1-2s` (`warning`), `1-3s` "
                          "(`1-2s;1-3s`) ve ardışık zıt yönlü iki ölçümle `R-4s`.",
    "run-rules": "Dizi kuralları: `4-1s` dördüncü ölçümde, `2-2s` ile `4-1s` birlikte; ortalamanın altında on "
                 "ölçümle `10x`.",
    "limit-equality": "|z| = 2, 3 ve 1 sınırı aşmaz (`1-2s`, `1-3s`, `2-2s`, `R-4s`, `4-1s` yok); hemen dışı "
                      "2.00000001, 3.00000001, 1.00000001 aşar.",
    "decimals-range": "`decimals` 0 (nokta yok, 2.5 → `3`) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "sd-positive": "`sd` 0.00000001 geçerli; `0`, `-0` ve `-0.00000001` INVALID_INPUT.",
    "window-start": "Pencere ilk satırdan önceye uzanmaz: 2-2s/R-4s ilk satırda yok, ikinci satırda var; 4-1s "
                    "dördüncü, 10x onuncu satırda ilk kez.",
    "integer-digits-max": "32 tam basamaklı z (eksi dahil) geçerli; bölmeyle ya da `half_up` yuvarlamayla 33 "
                          "basamaklı z INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer, `mean` ve `sd` kesin hesaplanır (1/3, 2/3); 9 kesir basamağı "
                           "hücrede ya da `mean`'de INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç yeni sütun adı eklenir, `rows` boş; `sd` 0 ya da `decimals` 9 yine "
               "INVALID_INPUT.",
    "exact-z-rules": "Kurallar yazılan değil kesin z ile: 2.004 ve 1.996 ikisi `2.00` yazılır, yalnız ilki 2 sd'yi "
                     "aşar; `decimals` 0'da bütün değerler `1` yazılsa da 4-1s yalnız kesin z > 1 dörtlüde.",
    "half-up-z": "z tam yarıda sıfırdan uzağa: 1.25 → `1.3`, -2.25 → `-2.3`, 0.05 → `0.1`, -0.05 → `-0.1`; "
                 "yarı olmayan 0.04999 → `0.0`.",
    "negative-zero": "Sıfıra yuvarlanan negatif z (-0.01, -0.45, -0.04999) ve `-0` değer `0`, `0.0`, `0.00` "
                     "yazılır; kesin z negatif kaldığı için 10x'te ortalamanın altında sayılır.",
    "overlapping-windows": "Örtüşen pencereler: art arda üç z > 2'de 2-2s ikinci ve üçüncü satırda, 4-1s art arda "
                           "iki satırda, 10x onuncu ve on birinci satırda; reddedilen ölçümler sonraki pencerelerde "
                           "kalır; beş kurallı etiket sabit sırayla.",
    "zero-breaks-10x": "Ortalamaya tam eşit ölçüm (z = 0) içinde bulunduğu her on'luk pencereyi bozar; 10x ancak "
                       "sıfırdan sonraki onuncu pozitif ölçümde.",
    "exact-name-match": "Adlar harf duyarlı ve birebir: `Value` ile `value` ayrı sütundur, yalnız boşluk `\" \"` "
                        "geçerli bir değer sütunu adıdır.",
    "decimal-forms": "`-0` ortalama, `002.50` sd ve `05.0`, `-0`, `-0.0`, `0002.5`, `-007.50` değerleri sayısal "
                     "değerleriyle hesaplanır; hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "single-point-rules"
ORNEK_GECERSIZ = "sd-zero"
OGRETI = ("Her ölçüm verilen ortalama ve standart sapmayla kesin z'ye çevrilir. Tekil kurallar (1-2s, 1-3s) ölçümün "
          "kendisine, dizi kuralları (2-2s, R-4s, 4-1s, 10x) o satırla biten ardışık pencereye bakar; sınırın tam "
          "üstü aşım sayılmaz ve z = 0 hiçbir yana ait değildir. Yazılan z yuvarlanmıştır, kararlar yuvarlanmamış "
          "z ile verilir. Yalnız 1-2s uyarıdır, diğer her kural reddir.")
KAYNAK = ("Kurallar: Westgard, Barry, Hunt ve Groth'un çok kurallı Shewhart kontrol şeması (Clinical Chemistry, "
          "1981; atıf sözleşmeden, bellekten, doğrulanmadı), sözleşmede kendi sözlerimizle tanımlandığı biçimde, "
          "tek düzey için. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: z kesir olarak, kurallar her "
          "satırın penceresine tek tek bakılarak; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin "
          "z ve `half_up` yuvarlaması karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda önce kesin z = (değer − mean) / sd kesir olarak, sonra `decimals` basamağına `half_up`
(tam yarıda sıfırdan uzağa) yazım; kurallar kesin z ile, sınırlar kesin büyüktür/küçüktür. Pencere i. satırla biten
ardışık satırlardır, ilk satırdan önceye uzanmaz. Etiket sırası `1-2s;1-3s;2-2s;R-4s;4-1s;10x`. Durum: kural yok
`accept`, yalnız `1-2s` `warning`, başka kural `reject`. Aksi yazılmadıkça yeni sütun adları z, rules, status.
Kısaltma: A = accept, W = warning, R = reject.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için JSON `2.0` sözleşmede geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`, `2` olur ve
  girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı.
- (değer − mean) farkı 32 tam basamağı aşıp z'nin 32 basamağa sığdığı durum (ör. değer 32 dokuz, mean eksi 32
  dokuz, sd 2) için sözleşme yalnız "yazılacak z"den söz eder; ara değer için kural yoktur. Vektör yazılmadı.
- 32 tam basamak sınırı eksi işaretini saymaz (desen `-?`); `-` + 32 dokuz geçerli z'dir.

## in-control
mean 200, sd 4, decimals 2. note sütunundaki boş, `abc`, `x`, `-` denetlenmez ve aynen kalır.
203 → 3/4 = 0.75; 197.5 → −5/8 = −0.625 → tam yarı → −0.63; 205 → 5/4 = 1.25; 194 → −3/2 → −1.50; 200.8 → 1/5 →
0.20; 192 → −2 → −2.00 (sınırda, aşmaz). Hiçbir |z| > 2; 4-1s pencereleri karışık; altı satır < 10. Hepsi A.

## single-point-rules
mean 50, sd 2.5, decimals 2. 50 → 0.00 A. 55.5 → 5.5/2.5 = 11/5 = 2.20 → 1-2s W. 51 → 2/5 = 0.40 A.
42 → −8/2.5 = −16/5 = −3.20 → 1-2s;1-3s R (önceki 0.4 → 2-2s/R-4s yok). 49 → −0.40 A. 44.5 → −11/5 = −2.20 →
1-2s W (önceki −0.4). 56 → 6/2.5 = 12/5 = 2.40 → 1-2s; önceki −11/5 < −2 → R-4s → R. 50.5 → 0.20 A.

## run-rules
(a) mean 10, sd 0.5, decimals 1: 10.6 → 6/5 = 1.2; 10.7 → 1.4; 10.55 → 11/10 = 1.1; 10.8 → 1.6 → satır 1–4 dördü
> 1 → 4-1s R; 11.2 → 12/5 = 2.4 → 1-2s;4-1s R (önceki 1.6, 2-2s yok); 11.1 → 11/5 = 2.2 → 1-2s;2-2s;4-1s R;
9.9 → −0.2 A (pencere 4–7'de −0.2).
(b) mean 100, sd 10, decimals 1, on ölçüm ortalamanın altında: 95 → −0.5; 99 → −0.1; 92 → −0.8; 97.5 → −0.25 →
−0.3; 99.9 → −1/100 → `0.0` (kesin z < 0); 96 → −0.4; 91 → −0.9; 98 → −0.2; 94 → −0.6; 99.5 → −1/20 → −0.1 → on
satırın onu da < 0 → 10x R. 103 → 0.3 A (pencere 2–11'de pozitif). |z| > 1 yok.

## limit-equality
(a) mean −5, sd 1, decimals 2: −3 → 2.00 A; −3 → 2.00 A (2 > 2 değil, 2-2s yok); −7 → −2.00 A (R-4s yok);
−2 → 3.00 → 1-2s W (3 > 3 değil; önceki −2 < −2 değil); −8 → −3.00 → 1-2s; önceki 3 > 2 ve −3 < −2 → R-4s → R;
−4 ×4 → 1.00 A (dördü = 1, 4-1s yok).
(b) mean 0, sd 1, decimals 8: 2.00000001 → 1-2s W; 2.00000001 → 1-2s;2-2s R; −2.00000001 → 1-2s;R-4s R;
−3.00000001 → 1-2s;1-3s;2-2s R; 3.00000001 → 1-2s;1-3s;R-4s R; −1.00000001 ×4: satır 6, 7, 8 pencerelerinde pozitif
ölçüm var → A; satır 9 (6–9 dördü < −1) → 4-1s R.
(c) mean 0, sd 1, decimals 0: 1.4, 1, 1.4, 1.4, 1.4, 1.4 → hepsi `1` yazılır. Satır 4 (1–4) ve 5 (2–5) penceresinde
kesin 1 var → A; satır 6 (3–6 dördü 1.4) → 4-1s R.

## decimals-range
mean 10, sd 2, decimals 0: 15 → 5/2 = 2.5 → `3`, 1-2s W; 9 → −1/2 → `-1` A (önceki 2.5 > 2 ama −0.5 < −2 değil);
10.9 → 0.45 → `0` A; 9.1 → −0.45 → `0` A (`-0` değil). decimals 8: limit-equality (b). decimals 9 ve −1 →
INVALID_INPUT.

## sd-positive
mean 0, sd 0.00000001, decimals 0: 0.00000001 → 1 A; 0.00000003 → 3 → 1-2s W; −0.00000003 → −3 → 1-2s;R-4s R;
0.00000002 → 2 A (2 > 2 değil). sd `0`, `-0`, `-0.00000001` → INVALID_INPUT.

## window-start
(a) mean 50, sd 2, decimals 1: 55 → 2.5 → 1-2s W (önceki satır yok); 53 ×3 → 1.5: satır 2, 3 A, satır 4 (1–4 dördü
> 1) → 4-1s R; 51 ×6 → 0.5: satır 5–9 A (4-1s penceresinde 0.5 var; 10x için dokuz satır), satır 10 → 1–10 onu da
> 0 → 10x R.
(b) mean 0, sd 1, decimals 1: −3.5 → 1-2s;1-3s R (ilk satır, R-4s yok); 2.5 → 1-2s;R-4s R; 2.5 → 1-2s;2-2s R.

## integer-digits-max
N = 32 dokuz. mean 0, sd 1, decimals 0: N → N, 1-2s;1-3s R; −N → −N, 1-2s;1-3s;R-4s R; N.4 → N (0.4 < 0.5),
1-2s;1-3s;R-4s R. N / 0.1 = 10N (33 basamak) → INVALID_INPUT. N.5 / 1 → half_up → N + 1 = 10^32 (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
mean 0.00000001, sd 0.00000003, decimals 8: 0.00000002 → 1/3 → 0.33333333 A; 0.00000003 → 2/3 → 0.66666667 A;
0.00000010 → 9/3 = 3 → 3.00000000, 1-2s W; −0.00000005 → −6/3 = −2 → −2.00000000 A (R-4s yok). Değer
`100.000000001` ya da mean `100.000000001` → INVALID_INPUT.

## no-rows
columns [lot, value], rows [] → [lot, value, z, rules, status], rows []. Satırsızken sd `0` ya da decimals 9 →
INVALID_INPUT.

## exact-z-rules
mean 10, sd 1, decimals 2: 12.004 → 2.004 → `2.00`, 1-2s W; 11.996 → 1.996 → `2.00` A (2-2s yok); 7.996 → −2.004
→ `-2.00`, 1-2s W (R-4s yok: önceki 1.996); 12.004 → 1-2s;R-4s R; 13.004 → 3.004 → `3.00`, 1-2s;1-3s;2-2s R;
12.996 → 2.996 → `3.00`, 1-2s;2-2s R (1-3s yok). 4-1s pencerelerinde −2.004 var. decimals 0 durumu:
limit-equality (c).

## half-up-z
mean 0, sd 4, decimals 1: 5 → 5/4 = 1.25 → 1.3 A; −9 → −9/4 = −2.25 → −2.3, 1-2s W; 0.2 → 1/20 → 0.1 A; −0.2 →
−0.1 A; 0.19996 → 0.04999 → 0.0 A; −0.19996 → −0.04999 → `0.0` A.

## overlapping-windows
mean 20, sd 2, decimals 1: 25 25 25 23 23 21 23 23 25 27 21 → z 2.5 2.5 2.5 1.5 1.5 0.5 1.5 1.5 2.5 3.5 0.5.
1: 1-2s W. 2: 1-2s;2-2s R. 3: 1-2s;2-2s R (örtüşen). 4: 4-1s R (1–4). 5: 4-1s R (2–5). 6: A (3–6'da 0.5).
7, 8: A (pencerede 0.5). 9: 1-2s W (önceki 1.5). 10: 3.5 → 1-2s;1-3s;2-2s (önceki 2.5);4-1s (7–10);10x (1–10) R.
11: 10x (2–11) R; 4-1s (8–11) yok.

## zero-breaks-10x
mean 5, sd 1, decimals 0: dokuz 6 (z 1), bir 5.0 (z 0), on 6. z = 1 4-1s için sınırı aşmaz. Satır 1–9: dokuz satır,
10x değerlendirilmez. Satır 10: z 0 → `0` A. Satır 11–19: pencerede satır 10 var → A. Satır 20: 11–20 onu da > 0 →
10x R.

## exact-name-match
columns [Value, " "], value_column " ", z_column `value` (tabloda yalnız `Value` var, farklı ad), rule_column
`Rules`, status_column `STATUS`. mean 1, sd 1, decimals 0. `Value` hücreleri `abc` ve boş denetlenmez.
1 → 0 A; 3.5 → 2.5 → `3`, 1-2s W. value_column `Value` iken tabloda yalnız `value` → INVALID_INPUT.

## decimal-forms
mean −0, sd 002.50, decimals 2: 05.0 → 2.00 A; −0 → 0.00 A; −0.0 → 0.00 A; 0002.5 → 1.00 A; −007.50 → −3.00 →
1-2s W (önceki 1). Hücreler olduğu gibi kalır.

## Geçersizler
Her biri tek kusurlu, gerisi geçerli istek (mean 100, sd 2, decimals 2): boş değer hücresi; ` 101`; `+101`;
`1e2`; tabloda zaten olan `z`; rule_column = status_column; değer sütunu adı harf farkı; ek `mode` alanı; adı
geçmeyen sütunda JSON sayısı hücre.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
V = ["value"]
VZRS = ["value", "z", "rules", "status"]
A, U, R = "accept", "warning", "reject"


def W(satirlar, mean, sd, decimals, sutunlar=V, value="value", z="z", rule="rules", status="status"):
    return {"table": T(sutunlar, satirlar), "value_column": value, "mean": mean, "sd": sd, "z_column": z,
            "rule_column": rule, "status_column": status, "decimals": decimals}


def TEK(degerler):
    return [[d] for d in degerler]


def SONUC(sutunlar, satirlar, ekler):
    assert len(satirlar) == len(ekler)
    return {"table": T(sutunlar, [s + list(e) for s, e in zip(satirlar, ekler)])}


N = "9" * 32
KONTROL = [["R1", "203", ""], ["R2", "197.5", "abc"], ["R3", "205", "x"], ["R4", "194", ""], ["R5", "200.8", "-"],
           ["R6", "192", ""]]
TEKIL = [["S1", "50"], ["S2", "55.5"], ["S3", "51"], ["S4", "42"], ["S5", "49"], ["S6", "44.5"], ["S7", "56"],
         ["S8", "50.5"]]
DIZI = TEK(["10.6", "10.7", "10.55", "10.8", "11.2", "11.1", "9.9"])
ALT10 = TEK(["95", "99", "92", "97.5", "99.9", "96", "91", "98", "94", "99.5", "103"])
CIZGI = TEK(["-3", "-3", "-7", "-2", "-8", "-4", "-4", "-4", "-4"])
DIS = TEK(["2.00000001", "2.00000001", "-2.00000001", "-3.00000001", "3.00000001", "-1.00000001", "-1.00000001",
           "-1.00000001", "-1.00000001"])
BIR = TEK(["1.4", "1", "1.4", "1.4", "1.4", "1.4"])
ONDALIK0 = TEK(["15", "9", "10.9", "9.1"])
KUCUK_SD = TEK(["0.00000001", "0.00000003", "-0.00000003", "0.00000002"])
BASLA = TEK(["55", "53", "53", "53", "51", "51", "51", "51", "51", "51"])
ILK = TEK(["-3.5", "2.5", "2.5"])
BUYUK = TEK([N, "-" + N, N + ".4"])
KESIR = TEK(["0.00000002", "0.00000003", "0.00000010", "-0.00000005"])
KESIN = TEK(["12.004", "11.996", "7.996", "12.004", "13.004", "12.996"])
YARI = TEK(["5", "-9", "0.2", "-0.2", "0.19996", "-0.19996"])
ORTUS = TEK(["25", "25", "25", "23", "23", "21", "23", "23", "25", "27", "21"])
SIFIR = TEK(["6"] * 9 + ["5.0"] + ["6"] * 10)
ADLAR = [["abc", "1"], ["", "3.5"]]
BICIM = TEK(["05.0", "-0", "-0.0", "0002.5", "-007.50"])
TABAN = TEK(["100", "101"])

VEKTORLER = [
    # bölümler
    {"id": "in-control", "case": "typical", "covers": ["in-control"], "oracle": "in-control",
     "input": W(KONTROL, "200", "4", 2, ["run", "value", "note"]),
     "expected": SONUC(["run", "value", "note", "z", "rules", "status"], KONTROL, [
         ("0.75", "", A), ("-0.63", "", A), ("1.25", "", A), ("-1.50", "", A), ("0.20", "", A), ("-2.00", "", A)])},
    {"id": "single-point-rules", "case": "typical", "covers": ["single-point-rules"], "oracle": "single-point-rules",
     "input": W(TEKIL, "50", "2.5", 2, ["sample", "value"]),
     "expected": SONUC(["sample", "value", "z", "rules", "status"], TEKIL, [
         ("0.00", "", A), ("2.20", "1-2s", U), ("0.40", "", A), ("-3.20", "1-2s;1-3s", R), ("-0.40", "", A),
         ("-2.20", "1-2s", U), ("2.40", "1-2s;R-4s", R), ("0.20", "", A)])},
    {"id": "run-rules-2-2s-4-1s", "case": "typical", "covers": ["run-rules"], "oracle": "run-rules",
     "input": W(DIZI, "10", "0.5", 1),
     "expected": SONUC(VZRS, DIZI, [
         ("1.2", "", A), ("1.4", "", A), ("1.1", "", A), ("1.6", "4-1s", R), ("2.4", "1-2s;4-1s", R),
         ("2.2", "1-2s;2-2s;4-1s", R), ("-0.2", "", A)])},
    {"id": "run-rules-10x-below", "case": "typical", "covers": ["half-up-z", "negative-zero", "run-rules"],
     "oracle": "run-rules", "input": W(ALT10, "100", "10", 1),
     "expected": SONUC(VZRS, ALT10, [
         ("-0.5", "", A), ("-0.1", "", A), ("-0.8", "", A), ("-0.3", "", A), ("0.0", "", A), ("-0.4", "", A),
         ("-0.9", "", A), ("-0.2", "", A), ("-0.6", "", A), ("-0.1", "10x", R), ("0.3", "", A)])},
    # sınırlar
    {"id": "limits-on-line", "case": "boundary", "covers": ["limit-equality"], "oracle": "limit-equality",
     "input": W(CIZGI, "-5", "1", 2),
     "expected": SONUC(VZRS, CIZGI, [
         ("2.00", "", A), ("2.00", "", A), ("-2.00", "", A), ("3.00", "1-2s", U), ("-3.00", "1-2s;R-4s", R),
         ("1.00", "", A), ("1.00", "", A), ("1.00", "", A), ("1.00", "", A)])},
    {"id": "limits-just-outside", "case": "boundary", "covers": ["decimals-range", "limit-equality"],
     "oracle": "limit-equality", "input": W(DIS, "0", "1", 8),
     "expected": SONUC(VZRS, DIS, [
         ("2.00000001", "1-2s", U), ("2.00000001", "1-2s;2-2s", R), ("-2.00000001", "1-2s;R-4s", R),
         ("-3.00000001", "1-2s;1-3s;2-2s", R), ("3.00000001", "1-2s;1-3s;R-4s", R), ("-1.00000001", "", A),
         ("-1.00000001", "", A), ("-1.00000001", "", A), ("-1.00000001", "4-1s", R)])},
    {"id": "limits-one-sd-rounded", "case": "boundary", "covers": ["exact-z-rules", "limit-equality"],
     "oracle": "limit-equality", "input": W(BIR, "0", "1", 0),
     "expected": SONUC(VZRS, BIR, [("1", "", A)] * 5 + [("1", "4-1s", R)])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-z", "negative-zero"],
     "oracle": "decimals-range", "input": W(ONDALIK0, "10", "2", 0),
     "expected": SONUC(VZRS, ONDALIK0, [("3", "1-2s", U), ("-1", "", A), ("0", "", A), ("0", "", A)])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": W(TABAN, "100", "2", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": W(TABAN, "100", "2", -1)},
    {"id": "sd-tiny", "case": "boundary", "covers": ["sd-positive"], "oracle": "sd-positive",
     "input": W(KUCUK_SD, "0", "0.00000001", 0),
     "expected": SONUC(VZRS, KUCUK_SD, [("1", "", A), ("3", "1-2s", U), ("-3", "1-2s;R-4s", R), ("2", "", A)])},
    {"id": "sd-zero", "case": "invalid", "covers": ["sd-positive"], "oracle": "sozlesme",
     "input": W(TABAN, "100", "0", 2)},
    {"id": "sd-negative-zero", "case": "invalid", "covers": ["sd-positive"], "oracle": "sozlesme",
     "input": W(TABAN, "100", "-0", 2)},
    {"id": "sd-negative-tiny", "case": "invalid", "covers": ["sd-positive"], "oracle": "sozlesme",
     "input": W(TABAN, "100", "-0.00000001", 2)},
    {"id": "window-start", "case": "boundary", "covers": ["window-start"], "oracle": "window-start",
     "input": W(BASLA, "50", "2", 1),
     "expected": SONUC(VZRS, BASLA, [("2.5", "1-2s", U), ("1.5", "", A), ("1.5", "", A), ("1.5", "4-1s", R)]
                       + [("0.5", "", A)] * 5 + [("0.5", "10x", R)])},
    {"id": "window-first-row", "case": "boundary", "covers": ["window-start"], "oracle": "window-start",
     "input": W(ILK, "0", "1", 1),
     "expected": SONUC(VZRS, ILK, [("-3.5", "1-2s;1-3s", R), ("2.5", "1-2s;R-4s", R), ("2.5", "1-2s;2-2s", R)])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": W(BUYUK, "0", "1", 0),
     "expected": SONUC(VZRS, BUYUK, [(N, "1-2s;1-3s", R), ("-" + N, "1-2s;1-3s;R-4s", R),
                                     (N, "1-2s;1-3s;R-4s", R)])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": W(TEK([N]), "0", "0.1", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": W(TEK([N + ".5"]), "0", "1", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": W(KESIR, "0.00000001", "0.00000003", 8),
     "expected": SONUC(VZRS, KESIR, [("0.33333333", "", A), ("0.66666667", "", A), ("3.00000000", "1-2s", U),
                                     ("-2.00000000", "", A)])},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": W(TEK(["100", "100.000000001"]), "100", "2", 2)},
    {"id": "fraction-digits-over-mean", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": W(TABAN, "100.000000001", "2", 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": W([], "100", "2", 2, ["lot", "value"]),
     "expected": SONUC(["lot", "value", "z", "rules", "status"], [], [])},
    {"id": "no-rows-sd-zero", "case": "invalid", "covers": ["no-rows", "sd-positive"], "oracle": "sozlesme",
     "input": W([], "100", "0", 2, ["lot", "value"])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": W([], "100", "2", 9, ["lot", "value"])},
    # uçlar
    {"id": "exact-z-rules", "case": "edge", "covers": ["exact-z-rules"], "oracle": "exact-z-rules",
     "input": W(KESIN, "10", "1", 2),
     "expected": SONUC(VZRS, KESIN, [
         ("2.00", "1-2s", U), ("2.00", "", A), ("-2.00", "1-2s", U), ("2.00", "1-2s;R-4s", R),
         ("3.00", "1-2s;1-3s;2-2s", R), ("3.00", "1-2s;2-2s", R)])},
    {"id": "half-up-z", "case": "edge", "covers": ["half-up-z", "negative-zero"], "oracle": "half-up-z",
     "input": W(YARI, "0", "4", 1),
     "expected": SONUC(VZRS, YARI, [("1.3", "", A), ("-2.3", "1-2s", U), ("0.1", "", A), ("-0.1", "", A),
                                    ("0.0", "", A), ("0.0", "", A)])},
    {"id": "overlapping-windows", "case": "edge", "covers": ["overlapping-windows"], "oracle": "overlapping-windows",
     "input": W(ORTUS, "20", "2", 1),
     "expected": SONUC(VZRS, ORTUS, [
         ("2.5", "1-2s", U), ("2.5", "1-2s;2-2s", R), ("2.5", "1-2s;2-2s", R), ("1.5", "4-1s", R),
         ("1.5", "4-1s", R), ("0.5", "", A), ("1.5", "", A), ("1.5", "", A), ("2.5", "1-2s", U),
         ("3.5", "1-2s;1-3s;2-2s;4-1s;10x", R), ("0.5", "10x", R)])},
    {"id": "zero-breaks-10x", "case": "edge", "covers": ["zero-breaks-10x"], "oracle": "zero-breaks-10x",
     "input": W(SIFIR, "5", "1", 0),
     "expected": SONUC(VZRS, SIFIR, [("1", "", A)] * 9 + [("0", "", A)] + [("1", "", A)] * 9 + [("1", "10x", R)])},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match"], "oracle": "exact-name-match",
     "input": W(ADLAR, "1", "1", 0, ["Value", " "], value=" ", z="value", rule="Rules", status="STATUS"),
     "expected": SONUC(["Value", " ", "value", "Rules", "STATUS"], ADLAR, [("0", "", A), ("3", "1-2s", U)])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "negative-zero"], "oracle": "decimal-forms",
     "input": W(BICIM, "-0", "002.50", 2),
     "expected": SONUC(VZRS, BICIM, [("2.00", "", A), ("0.00", "", A), ("0.00", "", A), ("1.00", "", A),
                                     ("-3.00", "1-2s", U)])},
    # önkoşullar ve şema
    {"id": "value-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": W(TEK(["100", ""]), "100", "2", 2)},
    {"id": "value-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": W(TEK(["100", " 101"]), "100", "2", 2)},
    {"id": "value-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": W(TEK(["100", "+101"]), "100", "2", 2)},
    {"id": "value-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": W(TEK(["100", "1e2"]), "100", "2", 2)},
    {"id": "z-column-exists", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": W([["100", "x"]], "100", "2", 2, ["value", "z"])},
    {"id": "rule-status-same", "case": "invalid", "oracle": "sozlesme",
     "input": W(TABAN, "100", "2", 2, rule="flag", status="flag")},
    {"id": "value-column-case", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": W(TABAN, "100", "2", 2, value="Value")},
    {"id": "extra-field-mode", "case": "invalid", "oracle": "sozlesme",
     "input": {**W(TABAN, "100", "2", 2), "mode": "single"}},
    {"id": "number-cell-other-column", "case": "invalid", "oracle": "sozlesme",
     "input": W([[1, "100"]], "100", "2", 2, ["lot", "value"])},
]
