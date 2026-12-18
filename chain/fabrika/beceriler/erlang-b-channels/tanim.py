from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "erlang-b-channels"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find per row the fewest channels whose exact Erlang B blocking probability does not exceed the row "
            "target, and append the channel count and that blocking probability as two columns of the shared table.")
GOVDE = (
    "Her satırda sunulan trafik A (Erlang, `traffic_column`) ve hedef bloklama olasılığı t (`target_column`) "
    "okunur; Erlang B formülüne göre bloklama olasılığı hedefi aşmayan en küçük kanal sayısı N ve o N'deki bloklama "
    "olasılığı B(N) bulunur, tablonun en sonuna önce `channels_column`, sonra `blocking_column` adıyla eklenir. "
    "Kaynak: A. K. Erlang, 1917 (kayıplı sistem, Erlang B formülü; kamu malı). Kapsam dışı: Erlang C (bekleme), "
    "yeniden deneme, sonlu kaynak (Engset), taşma trafiği. Çıktı şebeke planlama ya da mühendislik onayı değildir; "
    "yalnız formülün sonucudur.\n\n"
    "Girdi: `table`, `traffic_column`, `target_column`, `decimals` (0–8 JSON tam sayısı; `4.0`, `\"4\"`, `true` "
    "geçersiz; satır olmasa da doğrulanır), `channels_column`, `blocking_column`. Bütün alanlar zorunludur; başka "
    "alan yoktur. Hedef satırdan okunur, istekte tek değer olarak verilmez.\n\n"
    "- Trafik A ve hedef t ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır); "
    "0 < A ≤ 1000, 0 < t < 1. Boş hücre, boşluklu hücre, virgüllü yazım geçersizdir.\n"
    "- Tanım: B(0) = 1; B(n) = A·B(n−1) / (n + A·B(n−1)). Kesin yol: I(n) = 1/B(n), I(0) = 1, "
    "I(n) = 1 + n·I(n−1)/A. Hesap kesin kesirledir (kayan nokta, logaritma ya da faktöriyel yaklaşımı yok).\n"
    "- N: B(N) ≤ t olan en küçük N ≥ 1; kesin karşılaştırma B(N) ≤ t ⇔ I(N) ≥ 1/t; eşitlik sağlar. "
    "N ≤ 2000; n = 1…2000 içinde koşulu sağlayan yoksa girdi geçersizdir (bu sürümün sınırları içinde en kötü "
    "durum A = 1000, t = 0.00000001 için N = 1172).\n"
    "- `channels_column` hücresi N'nin baştaki sıfırsız tam sayı metnidir. `blocking_column` hücresi B(N)'nin "
    "`decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmış, tam `decimals` kesir "
    "basamağıyla yazılmış metnidir (`decimals` 0 ise nokta yok). Yuvarlanmış değer sıfır olabilir (`0.0000`).\n"
    "- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla, değişmeden; en sona iki yeni sütun. "
    "Satırlar bağımsızdır; aynı değerli satırlar birleştirilmez. Adı geçmeyen sütunların hücreleri denetlenmez. "
    "Satırsız tablo: yalnız iki sütun adı eklenir.\n\n"
    "Önkoşullar: `traffic_column` ve `target_column` tabloda var ve birbirinden farklı; `channels_column` ve "
    "`blocking_column` tabloda yok ve birbirinden farklı. İstekteki her ad en az bir boşluk dışı karakter içerir "
    "(Python `str.isspace()` anlamında yalnız boşluk olan ad geçersiz); adlar kırpılmaz, karşılaştırma birebir ve "
    "harf duyarlıdır. Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "traffic_column", "target_column", "decimals", "channels_column", "blocking_column"],
    "description": "Tablo, trafik ve hedef bloklama sütunları, kesir basamağı ve iki yeni sütun adı.",
    "properties": {
        "table": TABLO, "traffic_column": SUTUN_ADI, "target_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "channels_column": SUTUN_ADI, "blocking_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fractional-traffic", "integer-traffic"]
SINIRLAR = ["blocking-equals-target", "decimal-digit-limits", "decimals-range", "no-rows", "target-range",
            "traffic-range"]
UCLAR = ["decimal-forms", "half-up-tie", "independent-rows", "name-matching", "not-a-tie", "rounded-to-zero",
         "worst-case-search"]
KAPSAM = {
    "integer-traffic": "Tam sayı trafik (A = 2, 10, 50, 100): A = 10, t = 0.01 → N = 18.",
    "fractional-traffic": "Ondalık trafik (A = 0.1, 0.75, 1.5, 12.5), satır başına farklı hedef.",
    "traffic-range": "A = 0.00000001 ve A = 1000 geçerli; `0`, `-0.0` ve `1000.00000001` INVALID_INPUT.",
    "target-range": "t = 0.00000001 ve t = 0.99999999 geçerli; `0` ve `1` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve `\"4\"` INVALID_INPUT.",
    "blocking-equals-target": "B(N) = t ise N kabul (A = 1, t = 0.2 → N = 2; A = 3, t = 0.75 → N = 1); hedef "
                              "B(N)'nin hemen altındaysa N + 1, hemen üstündeyse N.",
    "decimal-digit-limits": "32 tam basamaklı ve 8 kesir basamaklı hücre geçerli; 33 tam basamak ya da 9 kesir "
                            "basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; bilinmeyen sütun ya da `decimals` 9 yine INVALID_INPUT.",
    "half-up-tie": "Tam yarı yukarı: 3/8 → `0.38`, 7/8 → `0.88`, 1/16 → `0.063` (`decimals` 3), 1/2 → `1` "
                   "(`decimals` 0).",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan B(N) değerleri (0.52064999…, 0.89645000…) en yakına.",
    "rounded-to-zero": "Çok küçük B(N) `0.0000` yazılır; negatif sıfır oluşmaz.",
    "worst-case-search": "A = 1000, t = 0.00000001: N = 1172, B ≈ 9.59·10^-9 → `0.00000001`.",
    "decimal-forms": "`01.50`, `0.010`, `2.00000000`, `00.1`, `000.1` değeriyle hesaplanır; hücreler aynen kalır.",
    "name-matching": "`Traffic` ile `traffic`, `Channels` ile `channels` farklı adlardır; baştaki ve sondaki "
                     "boşluklu ad kırpılmaz.",
    "independent-rows": "Aynı satırlar ayrı ve aynı hesaplanır; adı geçmeyen sütunlardaki boş ya da sayı olmayan "
                        "hücreler denetlenmez.",
}
ORNEK_GECERLI = "ornek-1"
ORNEK_GECERSIZ = "traffic-over"
OGRETI = ("Erlang B bloklama olasılığı I(n) = 1 + n·I(n−1)/A özyinelemesiyle kesin kesir olarak hesaplanır, "
          "B(n) = 1/I(n). Kanal sayısı 1'den başlayarak birer artırılır; I(N) ≥ 1/t olan ilk N alınır (eşitlik "
          "kabul). Hedef her satırdan okunur. B(N) yalnız yazımda, tam yarıda yukarı, bir kez yuvarlanır.")
KAYNAK = ("Erlang B: A. K. Erlang, \"Løsning af nogle Problemer fra Sandsynlighedsregningen af Betydning for de "
          "automatiske Telefoncentraler\", Elektroteknikeren 13, 1917 (kamu malı). Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı: küçük N'li satırlarda I(n) kesirleri adım adım elle kuruldu; büyük N'li "
          "satırlarda (N = 17, 18, 20, 64, 128, 1029, 1172) yalnız aritmetik denetimi için `fractions.Fraction` ile "
          "kendi küçük I(n) döngüm kullanıldı (beceri kodu değil). A = 10, t = 0.01 → 18 kanal yayımlanmış Erlang B "
          "tablolarıyla uyumludur. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda I(0) = 1, I(n) = 1 + n·I(n−1)/A (kesin kesir); I(N) ≥ 1/t olan ilk N ≥ 1 alınır,
B(N) = 1/I(N). B(N) `decimals` kesir basamağına `half_up` ile yuvarlanır ve tam o kadar basamakla yazılır.
Yararlı özdeşlik: B(1) = A/(1 + A). N = 1 olması için A/(1 + A) ≤ t yeter.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle ifade edilemiyor):
- Sonuç `{"table": {...}}` biçimindedir.
- `decimals` için `4.0` geçersizdir; ama vectors.json JCS ile yazıldığından `4.0` → `4` olur ve girdi geçerli
  hâle gelir. Bu yüzden kesirli JSON sayısıyla geçersiz vektör yazılmadı (yalnız buraya not).
- N ≤ 2000 kanal sınırı sözleşmeye göre geçerli girdiyle tetiklenemez (en kötü durum N = 1172); vektörü yok.
- Yalnız boşluk kuralı istekteki adlara uygulanır; tablodaki adı geçmeyen yalnız boşluk sütun adı hakkında
  sözleşme sessizdir, sınanmadı. `-0` hedef (sıfır) sözleşmeye göre geçersizdir ama ayrıca sınanmadı.
- Hata yanıtı her geçersiz vektörde `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları
  karşılanmadı."}}`, çıkış 2.

## integer-traffic
Vektör ornek-1: sözleşmenin Örnek 1 girdisi, `decimals` 4. Elle yeniden hesaplandı:
AB-12: A = 1/10, 1/t = 10; I(1) = 1 + 10 = 11 ≥ 10 → N 1, B = 1/11 = 0.09090… → 0.0909.
BZ-14: A = 1, 1/t = 5; I(1) = 2, I(2) = 1 + 2·2 = 5 ≥ 5 → N 2, B = 1/5 → 0.2000.
HT-21: A = 1, 1/t = 100000/19999 ≈ 5.00025; I(2) = 5 < 1/t; I(3) = 1 + 3·5 = 16 → N 3, B = 1/16 → 0.0625.
KM-30: A = 2, 1/t = 10; I(1) = 3/2, I(2) = 5/2, I(3) = 19/4 < 10, I(4) = 1 + 4·(19/4)/2 = 21/2 → N 4,
B = 2/21 = 0.095238… → 0.0952.
CD-31: A = 3/2, 1/t = 100; I(1) = 5/3, I(2) = 29/9, I(3) = 67/9, I(4) = 563/27, I(5) = 5711/81 ≈ 70.5 < 100,
I(6) = 22925/81 ≈ 283 → N 6, B = 81/22925 = 0.0035332… → 0.0035.

Vektör integer-traffic (`decimals` 4; büyük N'ler Fraction döngüsüyle):
- A = 10, t = 0.01: B(17) = 0.012948875… > 0.01, B(18) = 0.007142438… → N 18, 0.0071.
- A = 10, t = 0.02: B(16) > 0.02 (yoksa N 16 olurdu), B(17) = 0.012948875… ≤ 0.02 → N 17, 0.0129.
  (B(16) = 0.022301872… Fraction döngüsünden.)
- A = 50, t = 0.01: B(63) = 0.010894408… > 0.01, B(64) = 0.008439426… → N 64, 0.0084.
- A = 100, t = 0.001: B(127) = 0.001239766… > 0.001, B(128) = 0.000967630… → N 128; 5. basamak 6 → 0.0010.

## fractional-traffic
`decimals` 4.
- A = 0.75, 1/t = 20: I(1) = 1 + 4/3 = 7/3, I(2) = 1 + 2·(7/3)·(4/3) = 65/9, I(3) = 1 + 3·(65/9)·(4/3) = 269/9
  ≈ 29.9 ≥ 20 (I(2) ≈ 7.2 < 20) → N 3, B = 9/269 = 0.033457… → 0.0335.
- A = 12.5, t = 0.02: B(19) = 0.021928501… > 0.02, B(20) = 0.013520017… → N 20, 0.0135 (Fraction döngüsü).
- A = 1.5, t = 0.01: ornek-1 CD-31 ile aynı → N 6, 0.0035.

## traffic-range
traffic-min (`decimals` 8): A = 0.00000001, t = 0.00000001; I(1) = 1 + 10^8 = 100000001 ≥ 10^8 → N 1,
B = 1/100000001 = 0.0000000099999999… → 9. basamak 9 → 0.00000001.
traffic-max (`decimals` 8): A = 1000, t = 0.99999999; B(1) = 1000/1001 = 0.99900099|9… ≤ t → N 1, 0.99900100.
A = 1000, t = 0.01: B(1028) = 0.010332929… > 0.01, B(1029) = 0.009941886|46… → N 1029, 0.00994189.
Geçersiz: `1000.00000001` (> 1000), `0`, `-0.0` (sıfır).

## target-range
t = 0.00000001 ve 0.99999999 traffic-min ve traffic-max vektörlerinde. `0` ve `1` INVALID_INPUT.

## decimals-range
`decimals` 0: A = 1, t = 0.5: B(1) = 1/2 = t → N 1, tam yarı → `1`. A = 0.5, t = 0.5: B(1) = (1/2)/(3/2) = 1/3
→ `0`. A = 1000, t = 0.99999999: B(1) = 1000/1001 → `1`.
`decimals` 8: A = 1.56, t = 0.7: B(1) = 1.56/2.56 = 39/64 = 0.609375 ≤ 0.7 → N 1, 0.60937500.
A = 1.5, t = 0.01: N 6, B = 81/22925 = 0.00353326|05… → 0.00353326.
`decimals` 9, -1, `"4"` INVALID_INPUT.

## blocking-equals-target
`decimals` 4, A = 1 için I(1) = 2, I(2) = 5, I(3) = 16:
- t = 0.2: 1/t = 5 = I(2) → N 2 (eşitlik kabul), 0.2000.
- t = 0.20000001: 1/t = 4.99999975… ≤ I(2) → N 2, 0.2000.
- t = 0.19999999: 1/t = 5.00000025… > I(2) → N 3, 1/16 → 0.0625.
A = 3: I(1) = 1 + 1/3 = 4/3, I(2) = 1 + 2·(4/3)/3 = 17/9.
- t = 0.75: 1/t = 4/3 = I(1) → N 1, B = 3/4 → 0.7500.
- t = 0.74999999: 1/t > 4/3 → I(2) = 17/9 ≈ 1.89 ≥ 1/t ≈ 1.3333 → N 2, B = 9/17 = 0.52941… → 0.5294.

## decimal-digit-limits
32 basamaklı `0000000000000000000000000000002` = 2, t `0.10000000` (8 kesir) = 0.1 → KM-30 gibi N 4, 0.0952.
Geçersiz: 33 basamaklı `000000000000000000000000000000002` ve trafik `0.100000000` (9 kesir basamağı).

## no-rows
columns [cell, a, t], rows [] → columns [cell, a, t, channels, blocking], rows []. Satırsızken bilinmeyen trafik
sütunu ve `decimals` 9 INVALID_INPUT.

## half-up-tie
`decimals` 2: A = 0.6, t = 0.5: B(1) = 0.6/1.6 = 3/8 = 0.375 → tam yarı → 0.38.
A = 7, t = 0.9: B(1) = 7/8 = 0.875 → 0.88. A = 0.28, t = 0.3: B(1) = 0.28/1.28 = 7/32 = 0.21875 → 0.22 (yarı
değil, 3. basamak 8). A = 1, t = 0.19999: N 3, 1/16 = 0.0625 → 0.06 (3. basamak 2).
ornek-2 (sözleşme Örnek 2, `decimals` 3): 1/16 = 0.0625 → tam yarı → 0.063.

## not-a-tie
`decimals` 4.
- A = 8.9, 1/t = 5/3: I(1) = 99/89, I(2) = 9901/7921, I(3) = 1001999/704969, I(4) = 102822201/62742241 ≈ 1.6388
  < 5/3, I(5) = 1 + 5·I(4)/8.9 ≈ 1.92070 → N 5,
  B = 1/I(5) = 0.5206|49995… (kesilen kısım yarının hemen altında) → 0.5206.
- A = 27.9, 1/t = 10/9: I(1) = 289/279, I(2) = 83621/77841 ≈ 1.0743 < 1.1111, I(3) = 8075423/7239213 ≈ 1.1155
  → N 3, B = 7239213/8075423 = 0.8964|50006… (kesilen kısım yarının hemen üstünde) → 0.8965.
- A = 13.2, 1/t = 10/9: I(1) = 71/66 ≈ 1.0758 < 1.1111, I(2) = 1 + 2·(71/66)/13.2 = 2533/2178 ≈ 1.1630 → N 2,
  B = 2178/2533 = 0.85984998… → 0.8598.
- A = 0.3, 1/t = 1000: I(1) = 13/3, I(2) = 269/9, I(3) = 2699/9 ≈ 299.9 < 1000, I(4) = 107987/27 ≈ 3999.5 → N 4,
  B = 27/107987 = 0.00025003… → 0.0003.

## rounded-to-zero
`decimals` 4: A = 0.00000001, t = 0.00000001 → N 1, B = 1/100000001 → 0.0000.
A = 0.001, t = 0.0001: I(1) = 1001 < 10000, I(2) = 1 + 2·1001·1000 = 2002001 → N 2, B = 1/2002001 → 0.0000.

## worst-case-search
`decimals` 8: A = 1000, t = 0.00000001. Fraction döngüsü: B(1171) = 0.0000000112… > 10^-8,
B(1172) = 0.0000000095919… ≤ 10^-8 → N 1172 (sözleşmedeki 1172 ile aynı). 8 basamakta 0.00000000|959… → 0.00000001.

## decimal-forms
`decimals` 4: `01.50` / `0.010` = A 1.5, t 0.01 → N 6, 0.0035. `2.00000000` / `00.1` = A 2, t 0.1 → N 4, 0.0952.
`000.1` / `0.1000` = A 0.1, t 0.1 → N 1, 0.0909. Hücreler olduğu gibi kalır.

## name-matching
Tablo [Traffic, traffic, t, Channels]: `traffic_column` `traffic` (küçük harf), `channels_column` `channels`
(`Channels` var ama farklı), `blocking_column` ` blocking ` (baştaki ve sondaki boşlukla, kırpılmaz). `Traffic`
ve `Channels` sütunlarındaki `x`, `` hücreleri denetlenmez. A = 2, t = 0.1 → 4, 0.0952; A = 1, t = 0.2 → 2, 0.2000.

## independent-rows
Aynı iki satır (A = 1, t = 0.2) ikisi de N 2, 0.2000; üçüncü satır A = 0.1, t = 0.1 → N 1, 0.0909. `not`
sütunundaki ``, `abc`, ` ` denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, trafik="a", hedef="t", kanal="channels", blok="blocking": {  # noqa: E731
    "table": tablo, "traffic_column": trafik, "target_column": hedef, "decimals": ondalik,
    "channels_column": kanal, "blocking_column": blok}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
AT = ["a", "t"]
ATS = ["a", "t", "channels", "blocking"]
ORNEK = [["AB-12", "0.1", "0.1"], ["BZ-14", "1", "0.2"], ["HT-21", "1", "0.19999"], ["KM-30", "2", "0.1"],
         ["CD-31", "1.5", "0.01"]]
ORNEK_SUT = ["cell", "traffic_erl", "target_b"]
TAM = [["10", "0.01"], ["10", "0.02"], ["50", "0.01"], ["100", "0.001"]]
KESIR = [["0.75", "0.05"], ["12.5", "0.02"], ["1.5", "0.01"]]
ESIT = [["1", "0.2"], ["1", "0.20000001"], ["1", "0.19999999"], ["3", "0.75"], ["3", "0.74999999"]]
YARI = [["0.6", "0.5"], ["7", "0.9"], ["0.28", "0.3"], ["1", "0.19999"]]
YAKIN = [["8.9", "0.6"], ["27.9", "0.9"], ["13.2", "0.9"], ["0.3", "0.001"]]
BICIM = [["01.50", "0.010"], ["2.00000000", "00.1"], ["000.1", "0.1000"]]
D0 = [["1", "0.5"], ["0.5", "0.5"], ["1000", "0.99999999"]]
D8 = [["1.56", "0.7"], ["1.5", "0.01"], ["1000", "0.01"]]
GECERSIZ_HUCRE = lambda trafik, hedef: B(T(AT, [["1", "0.2"], ["2", "0.1"], [trafik, hedef]]), 4)  # noqa: E731
VEKTORLER = [
    {"id": "ornek-1", "case": "typical", "covers": ["fractional-traffic", "integer-traffic"],
     "oracle": "integer-traffic",
     "input": B(T(ORNEK_SUT, ORNEK), 4, "traffic_erl", "target_b"),
     "expected": SONUC(ORNEK_SUT + ["channels", "blocking"],
                       EK(ORNEK, [("1", "0.0909"), ("2", "0.2000"), ("3", "0.0625"), ("4", "0.0952"),
                                  ("6", "0.0035")]))},
    {"id": "integer-traffic", "case": "typical", "covers": ["integer-traffic"], "oracle": "integer-traffic",
     "input": B(T(AT, TAM), 4),
     "expected": SONUC(ATS, EK(TAM, [("18", "0.0071"), ("17", "0.0129"), ("64", "0.0084"), ("128", "0.0010")]))},
    {"id": "fractional-traffic", "case": "typical", "covers": ["fractional-traffic"], "oracle": "fractional-traffic",
     "input": B(T(AT, KESIR), 4),
     "expected": SONUC(ATS, EK(KESIR, [("3", "0.0335"), ("20", "0.0135"), ("6", "0.0035")]))},
    # sınırlar
    {"id": "traffic-min", "case": "boundary", "covers": ["target-range", "traffic-range"], "oracle": "traffic-range",
     "input": B(T(AT, [["0.00000001", "0.00000001"]]), 8),
     "expected": SONUC(ATS, [["0.00000001", "0.00000001", "1", "0.00000001"]])},
    {"id": "traffic-max", "case": "boundary", "covers": ["target-range", "traffic-range"], "oracle": "traffic-range",
     "input": B(T(AT, [["1000", "0.99999999"], ["1000", "0.01"]]), 8),
     "expected": SONUC(ATS, [["1000", "0.99999999", "1", "0.99900100"], ["1000", "0.01", "1029", "0.00994189"]])},
    {"id": "traffic-over", "case": "invalid", "covers": ["traffic-range"], "oracle": "sozlesme",
     "input": B(T(AT, [["1000.00000001", "0.5"]]), 4)},
    {"id": "traffic-zero", "case": "invalid", "covers": ["traffic-range"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("0", "0.5")},
    {"id": "traffic-negative-zero", "case": "invalid", "covers": ["traffic-range"], "oracle": "sozlesme",
     "input": B(T(AT, [["-0.0", "0.5"]]), 4)},
    {"id": "target-zero", "case": "invalid", "covers": ["target-range"], "oracle": "sozlesme",
     "input": B(T(AT, [["1", "0"]]), 4)},
    {"id": "target-one", "case": "invalid", "covers": ["target-range"], "oracle": "sozlesme",
     "input": GECERSIZ_HUCRE("1", "1")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(AT, D0), 0),
     "expected": SONUC(ATS, EK(D0, [("1", "1"), ("1", "0"), ("1", "1")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(AT, D8), 8),
     "expected": SONUC(ATS, EK(D8, [("1", "0.60937500"), ("6", "0.00353326"), ("1029", "0.00994189")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(AT, [["1", "0.2"]]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(AT, [["1", "0.2"]]), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(AT, [["1", "0.2"]]), "4")},
    {"id": "blocking-equals-target", "case": "boundary", "covers": ["blocking-equals-target"],
     "oracle": "blocking-equals-target", "input": B(T(AT, ESIT), 4),
     "expected": SONUC(ATS, EK(ESIT, [("2", "0.2000"), ("2", "0.2000"), ("3", "0.0625"), ("1", "0.7500"),
                                      ("2", "0.5294")]))},
    {"id": "digit-limits", "case": "boundary", "covers": ["decimal-digit-limits", "decimal-forms"],
     "oracle": "decimal-digit-limits",
     "input": B(T(AT, [["0" * 31 + "2", "0.10000000"]]), 4),
     "expected": SONUC(ATS, [["0" * 31 + "2", "0.10000000", "4", "0.0952"]])},
    {"id": "traffic-33-digits", "case": "invalid", "covers": ["decimal-digit-limits"], "oracle": "sozlesme",
     "input": B(T(AT, [["0" * 32 + "2", "0.1"]]), 4)},
    {"id": "traffic-9-fraction", "case": "invalid", "covers": ["decimal-digit-limits"], "oracle": "sozlesme",
     "input": B(T(AT, [["0.100000000", "0.1"]]), 4)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["cell", "a", "t"], []), 4), "expected": SONUC(["cell", "a", "t", "channels", "blocking"], [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["cell", "a", "t"], []), 4, "traffic")},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(["cell", "a", "t"], []), 9)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(AT, YARI), 2),
     "expected": SONUC(ATS, EK(YARI, [("1", "0.38"), ("1", "0.88"), ("1", "0.22"), ("3", "0.06")]))},
    {"id": "ornek-2", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(ORNEK_SUT, [["HT-21", "1", "0.19999"]]), 3, "traffic_erl", "target_b"),
     "expected": SONUC(ORNEK_SUT + ["channels", "blocking"], [["HT-21", "1", "0.19999", "3", "0.063"]])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(AT, YAKIN), 4),
     "expected": SONUC(ATS, EK(YAKIN, [("5", "0.5206"), ("3", "0.8965"), ("2", "0.8598"), ("4", "0.0003")]))},
    {"id": "rounded-to-zero", "case": "edge", "covers": ["rounded-to-zero"], "oracle": "rounded-to-zero",
     "input": B(T(AT, [["0.00000001", "0.00000001"], ["0.001", "0.0001"]]), 4),
     "expected": SONUC(ATS, [["0.00000001", "0.00000001", "1", "0.0000"], ["0.001", "0.0001", "2", "0.0000"]])},
    {"id": "worst-case-search", "case": "edge", "covers": ["worst-case-search"], "oracle": "worst-case-search",
     "input": B(T(AT, [["1000", "0.00000001"]]), 8),
     "expected": SONUC(ATS, [["1000", "0.00000001", "1172", "0.00000001"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(AT, BICIM), 4),
     "expected": SONUC(ATS, EK(BICIM, [("6", "0.0035"), ("4", "0.0952"), ("1", "0.0909")]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(["Traffic", "traffic", "t", "Channels"], [["x", "2", "0.1", ""], ["", "1", "0.2", "x"]]), 4,
                "traffic", "t", "channels", " blocking "),
     "expected": SONUC(["Traffic", "traffic", "t", "Channels", "channels", " blocking "],
                       [["x", "2", "0.1", "", "4", "0.0952"], ["", "1", "0.2", "x", "2", "0.2000"]])},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": B(T(["a", "t", "not"], [["1", "0.2", ""], ["1", "0.2", "abc"], ["0.1", "0.1", " "]]), 4),
     "expected": SONUC(["a", "t", "not", "channels", "blocking"],
                       [["1", "0.2", "", "2", "0.2000"], ["1", "0.2", "abc", "2", "0.2000"],
                        ["0.1", "0.1", " ", "1", "0.0909"]])},
    # önkoşullar ve şema
    {"id": "traffic-comma", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1,5", "0.1")},
    {"id": "target-empty", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ_HUCRE("1", "")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AT, [["0.5", "0.5"]]), 4, "a", "a")},
    {"id": "same-output-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AT, [["1", "0.2"]]), 4, kanal="n", blok="n")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["a", "t", "blocking"], [["1", "0.2", "x"]]), 4)},
    {"id": "unknown-column-case", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(T(["Traffic", "t"], [["1", "0.2"]]), 4, "traffic")},
    {"id": "whitespace-name", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(T(AT, [["1", "0.2"]]), 4, blok="\u3000 ")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(AT, [["1", "0.2"], ["1"]]), 4)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(AT, [["1", "0.2"]]), 4).items() if k != "blocking_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(AT, [["1", "0.2"]]), 4), "target": "0.01"}},
]
