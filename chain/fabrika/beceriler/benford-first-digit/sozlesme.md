# benford-first-digit 0.1.0 sözleşmesi

Görev: bir tutar sütunundaki sıfır dışı değerlerin ilk anlamlı hanesinin (1–9) gözlenen dağılımını logaritmik ilk hane beklentisiyle yan yana 9 satırlık bir tabloda verir. Kaynak: ilk anlamlı hanenin d olma olasılığı log10(1 + 1/d); kamu malı ilk yayın Simon Newcomb, "Note on the Frequency of Use of the Different Digits in Natural Numbers", *American Journal of Mathematics* 4 (1881). Beklenen oranlar formülden hesaplanır; Benford'un, Nigrini'nin ya da başka bir yayının tablosu kopyalanmaz.

Girdi: `{"table": ortak tablo, "amount_column": ad, "digit_column": ad, "observed_count_column": ad, "observed_share_column": ad, "expected_share_column": ad, "difference_column": ad, "count_total_column": ad, "zero_count_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok, eksik alan yok.

- `amount_column` tabloda vardır (birebir dizgi eşitliği, harf duyarlı, kırpma yok). Yedi çıktı sütunu adı boş değildir, yalnız boşluktan oluşmaz ve birbirinden farklıdır; çıkış yeni tablodur, girdi tablosundaki adlarla aynı olmaları sorun değildir. "Yalnız boşluk": boş olmayan ve Python `str.isspace()` sonucu doğru olan dizge.
- Tutar hücresi ondalık metindir (işaretli; boş hücre geçersiz). Adı geçmeyen sütunlar denetlenmez (yalnız ortak tablo kuralı: her hücre JSON dizgisidir).
- İlk anlamlı hane: mutlak değerin sıfır olmayan ilk rakamı; metinden işaret ve nokta atılınca soldan ilk `0` olmayan rakam (`123.45`→1, `-17.2`→1, `0.034`→3, `0007`→7). Sayısal değeri sıfır olan hücre (`0`, `-0`, `0.000`) sayılmaz; bunlar ayrıca sıfır sayısına eklenir.
- N = sayılan (sıfır dışı) satır sayısı, Z = sıfır satır sayısı. N = 0 ise girdi geçersizdir; satırsız tablo ve yalnız sıfırlardan oluşan tablo bu yüzden INVALID_INPUT'tur.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8.
- d = 1…9 için: adet c_d; gözlenen oran o_d = c_d / N kesin (Fraction); beklenen oran e_d = Python `decimal` bağlamında `Context(prec=50, rounding=ROUND_HALF_EVEN)` ile `ctx.log10(ctx.divide(Decimal(d + 1), Decimal(d)))` (50 anlamlı basamak); fark = o_d − e_d, kesin o_d ile 50 basamaklı e_d'nin kesin farkı. `decimals` ≤ 8 olduğu için 50 basamaklı doğru herhangi bir hesap yolu aynı yuvarlanmış sonucu verir.
- Gözlenen oran, beklenen oran ve fark yukarıdaki değerlerden ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `0.125`→`0.13`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Fark, yuvarlanmış iki oranın farkı değildir (Örnek 2, d = 1: `0.38` − `0.30` görünür ama fark `0.07`). Negatif sıfır yazılmaz (`-0.00` → `0.00`). Fark negatif olabilir.
- Hane, adet, N ve Z ondalıksız tam sayı metnidir, başında sıfır yoktur (`0` sıfırdır).
- Çıkış sütunları bu sırayla: `digit_column`, `observed_count_column`, `observed_share_column`, `expected_share_column`, `difference_column`, `count_total_column`, `zero_count_column`. Sonuç yalnız `{"table": ...}` taşıdığı için N ve Z her satırda tekrarlanır.
- Çıkış satırları her zaman tam 9 tanedir, hane 1'den 9'a artan sırayla; adedi 0 olan hane de yazılır.
- Kapsam dışı: ki-kare, MAD, Kolmogorov-Smirnov ya da başka uygunluk testi, eşik ve karar, ikinci hane ya da ilk iki hane analizi, alt kümeleme ve hile tespiti. Çıktı bir denetim görüşü değildir; beceri hile, vergi ya da hukuki görüş vermez.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Ortak tablo (10 satır):

```json
{"columns":["fis","tutar"],"rows":[["1","123.45"],["2","1890"],["3","-17.2"],["4","250"],["5","2999.99"],["6","0.034"],["7","31"],["8","0"],["9","-0.00"],["10","905"]]}
```

İlk haneler: 123.45→1, 1890→1, −17.2→1, 250→2, 2999.99→2, 0.034→3, 31→3, 905→9; `0` ve `-0.00` sayılmaz. N = 8, Z = 2; c_1 = 3, c_2 = 2, c_3 = 2, c_9 = 1, diğerleri 0. Beklenen oranlar (50 basamaktan ilk basamaklar): e_1 = 0.30102999566…, e_2 = 0.17609125905…, e_3 = 0.12493873660…, e_4 = 0.09691001300…, e_5 = 0.07918124604…, e_6 = 0.06694678963…, e_7 = 0.05799194697…, e_8 = 0.05115252244…, e_9 = 0.04575749056….

Örnek 1. Girdi:

```json
{"table":{"columns":["fis","tutar"],"rows":[["1","123.45"],["2","1890"],["3","-17.2"],["4","250"],["5","2999.99"],["6","0.034"],["7","31"],["8","0"],["9","-0.00"],["10","905"]]},"amount_column":"tutar","digit_column":"hane","observed_count_column":"adet","observed_share_column":"gozlenen","expected_share_column":"beklenen","difference_column":"fark","count_total_column":"sayilan","zero_count_column":"sifir","decimals":5}
```

Hesap: o_1 = 3/8 = 0.375, fark 0.375 − 0.30102999566… = 0.07397000433… → `0.07397`; o_9 = 1/8 = 0.125, fark 0.07924250943… → `0.07924`. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hane","adet","gozlenen","beklenen","fark","sayilan","sifir"],"rows":[["1","3","0.37500","0.30103","0.07397","8","2"],["2","2","0.25000","0.17609","0.07391","8","2"],["3","2","0.25000","0.12494","0.12506","8","2"],["4","0","0.00000","0.09691","-0.09691","8","2"],["5","0","0.00000","0.07918","-0.07918","8","2"],["6","0","0.00000","0.06695","-0.06695","8","2"],["7","0","0.00000","0.05799","-0.05799","8","2"],["8","0","0.00000","0.05115","-0.05115","8","2"],["9","1","0.12500","0.04576","0.07924","8","2"]]}}}
```

Örnek 2. Aynı girdi, yalnız `"decimals":2`. Hesap: o_1 = 0.375 → `0.38` ve o_9 = 0.125 → `0.13` (tam yarı, `half_up`); fark_1 = 0.07397… → `0.07`, fark_9 = 0.07924… → `0.08`. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hane","adet","gozlenen","beklenen","fark","sayilan","sifir"],"rows":[["1","3","0.38","0.30","0.07","8","2"],["2","2","0.25","0.18","0.07","8","2"],["3","2","0.25","0.12","0.13","8","2"],["4","0","0.00","0.10","-0.10","8","2"],["5","0","0.00","0.08","-0.08","8","2"],["6","0","0.00","0.07","-0.07","8","2"],["7","0","0.00","0.06","-0.06","8","2"],["8","0","0.00","0.05","-0.05","8","2"],["9","1","0.13","0.05","0.08","8","2"]]}}}
```

Örnek 3 (geçersiz). Tablo `{"columns":["fis","tutar"],"rows":[["1","0"],["2","-0.0"]]}` (N = 0) ya da satırsız tablo, Örnek 1'deki diğer alanlarla → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
