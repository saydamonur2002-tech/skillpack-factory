# westgard-rules 0.1.0 sözleşmesi

Görev: tek kontrol materyalinin tek düzeyine ait, ölçüm sırasıyla dizilmiş kontrol ölçümlerine verilen hedef ortalama ve standart sapmayla Westgard çok kurallı denetimini uygular; her satıra z değerini, ihlal edilen kuralları ve durum etiketini üç yeni sütun olarak en sona ekler. Kaynak: Westgard, Barry, Hunt ve Groth'un çok kurallı Shewhart kontrol şeması (Clinical Chemistry, 1981; atıf bellekten, doğrulanmadı) ve genel istatistiksel kalite kontrol tanımları; kurallar bu sözleşmede kendi sözlerimizle tanımlanır, kitap, web sitesi ya da CLSI metni kopyalanmamıştır.

Bu beceri tıbbi tanı, klinik karar, hasta sonucu onayı, akreditasyon denetimi ya da tedavi önerisi değildir; yalnız verilen sayılara aşağıdaki aritmetik kuralları uygular. Sonucun laboratuvarda nasıl kullanılacağı kullanıcının kalite planına aittir.

Girdi: `{"table": ortak tablo, "value_column": ad, "mean": ondalık metin, "sd": ondalık metin, "z_column": ad, "rule_column": ad, "status_column": ad, "decimals": 0–8 tam sayı}`; sekiz alanın hepsi zorunludur, başka alan yok. Kip (`mode`, `action` vb.) alanı yoktur.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`Value` ile `value` farklıdır), kırpma ve Unicode normalleştirme yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tabloda birebir varsa bulunur.
- `value_column` tabloda vardır. `z_column`, `rule_column`, `status_column` tabloda yoktur ve üçü birbirinden farklıdır.
- Bir tablo tek bir ölçüm dizisidir: bir kontrol materyali, tek düzey, satır sırası ölçüm sırasıdır. Beceri satırları sıralamaz, tarih ya da koşu sütunu okumaz, gruplama yapmaz; birden çok materyal ya da düzey varsa zincirde önce ayrılmalıdır.
- `value_column` hücreleri ondalık metindir. Boş hücre (`""`), yalnız boşluk, baştaki ya da sondaki boşluk, `+` işareti, `.5` ya da `5.` biçimi, üs gösterimi ve virgül ayraç geçersizdir.
- `mean` ondalık metindir (negatif ya da sıfır olabilir). `sd` ondalık metin ve `sd` > 0'dır (`0`, `-0`, negatif geçersiz). `mean` ve `sd` veriden tahmin edilmez; istekte verilen sabittir. İkisi de satır olmasa da doğrulanır.
- `decimals` 0 ile 8 arasında JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Bu desen hem hücrelere hem `mean` ve `sd` alanlarına uygulanır.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız "her hücre JSON metni" kuralı uygulanır; boş olabilir) ve aynen taşınır.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.

## Hesap

- Her satırda z = (değer − `mean`) / `sd`, kesin kesirle (Fraction) hesaplanır. Kayan nokta kullanılmaz.
- Bütün kurallar yazılan (yuvarlanmış) z ile değil, kesin z ile değerlendirilir. Örneğin `decimals` 0 iken z = 2 de z = 12/5 de `2` yazılır, ama yalnız ikincisi 2 sd sınırını aşar.
- Sınır kararı: bütün kurallarda sınır kesin büyüktür/küçüktür ile denetlenir; sınırın tam üstündeki ölçüm (|z| = 2, |z| = 3, |z| = 1) sınırı aşmış sayılmaz. Gerekçe: kontrol sınırı kabul bölgesinin kenarıdır; "2 sd dışında" sınırın ötesi demektir. Bu karar bütün kurallarda aynıdır, böylece 1-2s ile 2-2s, 1-3s ve R-4s aynı eşiği paylaşır.
- Kurallar (i, tablodaki satır sırası; "pencere" i. satırla biten ardışık satırlardır):
  - `1-2s`: |zᵢ| > 2.
  - `1-3s`: |zᵢ| > 3. (|z| > 3 her zaman |z| > 2'yi de sağladığı için bu satırda `1-2s` de yazılır.)
  - `2-2s`: art arda iki ölçüm aynı yönde 2 sd dışında: (zᵢ₋₁ > 2 ve zᵢ > 2) ya da (zᵢ₋₁ < −2 ve zᵢ < −2).
  - `R-4s`: art arda iki ölçümden biri +2 sd'nin üstünde, öteki −2 sd'nin altında: (zᵢ₋₁ > 2 ve zᵢ < −2) ya da (zᵢ₋₁ < −2 ve zᵢ > 2). Sınırlama: özgün kullanımda R-4s aynı koşudaki iki farklı kontrol düzeyi arasında da aranır; bu beceri tek düzey gördüğü için R-4s'i yalnız aynı düzeyin ardışık iki ölçümü olarak tanımlar.
  - `4-1s`: art arda dört ölçüm aynı yönde 1 sd dışında: zᵢ₋₃, zᵢ₋₂, zᵢ₋₁, zᵢ dördü de > 1 ya da dördü de < −1.
  - `10x`: art arda on ölçüm ortalamanın aynı yanında: zᵢ₋₉ … zᵢ onu da > 0 ya da onu da < 0. Karar: ortalamaya tam eşit ölçüm (z = 0) hiçbir yana ait değildir, içinde bulunduğu her on'luk pencereyi bozar (dizi sıfırlanır). Gerekçe: "aynı yanında" iki yandan birinde olmayı gerektirir; sıfırı bir yana saymak keyfi bir yön seçimi olurdu.
- Pencere tablonun ilk satırından önceye uzanmaz: 2-2s ve R-4s ilk satırda, 4-1s ilk üç satırda, 10x ilk dokuz satırda değerlendirilemez ve ihlal yazılmaz.
- Pencereler örtüşür: her satır kendi penceresiyle bağımsız değerlendirilir. Örneğin art arda üç ölçüm z > 2 ise 2-2s hem ikinci hem üçüncü satıra yazılır; on bir ardışık pozitif ölçümde 10x onuncu ve on birinci satıra yazılır.
- İhlal, diziyi tamamlayan satıra (pencerenin son satırı, i) yazılır; penceredeki önceki satırlara geriye dönük yazılmaz.
- Reddedilen ya da uyarı alan ölçümler diziden çıkarılmaz; sonraki pencerelerde aynen kullanılır. Kurallar birbirinden bağımsız ve her satırda uygulanır (1-2s uyarısı diğer kuralların aranması için ön koşul değildir).

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynen ve aynı sırada, ardından `z_column`, `rule_column`, `status_column`. Satır sırası ve sayısı değişmez.
- `z_column`: kesin z, `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.25`→`1.3`, `-2.25`→`-2.3`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanmış değer sıfırsa `-0` yazılmaz (`0.00`).
- Yazılacak z 32 tam basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.
- `rule_column`: satırda sağlanan kurallar `;` ile, boşluksuz ve şu sabit sırayla: `1-2s;1-3s;2-2s;R-4s;4-1s;10x`. Kural yoksa boş metin `""`. Etiketler bu yazımla, harf duyarlı ASCII'dir.
- `status_column` sabit ASCII etiket: kural yoksa `accept`; yalnız `1-2s` varsa `warning`; `1-3s`, `2-2s`, `R-4s`, `4-1s` ya da `10x`'ten en az biri varsa `reject`.
- Satırsız tablo: üç yeni sütun adı eklenir, `rows` boş dizidir (`mean`, `sd`, `decimals` yine doğrulanır).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Belirlenimlilik

Hesap yalnız kesin kesir ve tamsayı karşılaştırmasıdır; kayan nokta, yerel ayar ya da saat kullanılmaz. Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Kapsam dışı

Çok düzeyli kurallar (iki ya da üç düzey birlikte, ör. düzeyler arası 2 of 3 2s, 3-1s, düzeyler arası R-4s), düzeyler arası R-4s, ortalama ve standart sapmanın veriden tahmini, koşu/gün gruplaması, toplam izin verilen hata ve sigma metriği, kural seçimi (hangi kuralların kullanılacağı) ve sonuçların onaylanması bu becerinin işi değildir.

## Elle hesaplanmış örnekler

Örnek 1 (sınırlar ve R-4s). İstek: `mean` `"100"`, `sd` `"2"`, `decimals` 2, `value_column` `"value"`, `z_column` `"z"`, `rule_column` `"rules"`, `status_column` `"status"`. Tablo sütunları `["ctrl","value"]`; `ctrl` adı geçmeyen sütundur.

| ctrl | value | kesin z | 1-2s | 1-3s | 2-2s | R-4s | sonuç |
| --- | --- | --- | --- | --- | --- | --- | --- |
| K-01 | 100 | 0 | hayır | hayır | — | — | accept |
| K-02 | 106 | 3 | evet | hayır (3 > 3 değil) | hayır | hayır | warning |
| K-03 | 103 | 3/2 | hayır | hayır | hayır | hayır | accept |
| K-04 | 95.6 | −11/5 | evet | hayır | hayır | hayır (önceki 3/2) | warning |
| K-11 | 106.6 | 33/10 | evet | evet | hayır | evet (önceki −11/5 < −2, şimdiki > 2) | reject |
| K-12 | 104 | 2 | hayır (2 > 2 değil) | hayır | hayır | hayır | accept |

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["ctrl","value","z","rules","status"],"rows":[
["K-01","100","0.00","","accept"],
["K-02","106","3.00","1-2s","warning"],
["K-03","103","1.50","","accept"],
["K-04","95.6","-2.20","1-2s","warning"],
["K-11","106.6","3.30","1-2s;1-3s;R-4s","reject"],
["K-12","104","2.00","","accept"]]}}}
```

Örnek 2 (4-1s, 2-2s, 10x ve sıfırın diziyi bozması). İstek: `mean` `"5.0"`, `sd` `"0.2"`, `decimals` 1, aynı sütun adları; tablo sütunları `["value"]`.

| satır | value | kesin z | yazılan | açıklama |
| --- | --- | --- | --- | --- |
| 1 | 5.12 | 3/5 | 0.6 | |
| 2 | 5.3 | 3/2 | 1.5 | |
| 3 | 5.25 | 5/4 | 1.3 | half_up: 1.25 → 1.3 |
| 4 | 5.22 | 11/10 | 1.1 | 4-1s yok: satır 1'de z = 3/5 ≤ 1 |
| 5 | 5.24 | 6/5 | 1.2 | 4-1s: satır 2–5'in dördü de > 1 |
| 6 | 5.45 | 9/4 | 2.3 | 1-2s; 4-1s (satır 3–6); 2-2s yok (önceki 6/5) |
| 7 | 5.48 | 12/5 | 2.4 | 1-2s; 2-2s (önceki 9/4 > 2); 4-1s (satır 4–7) |
| 8 | 5.14 | 7/10 | 0.7 | |
| 9 | 5.04 | 1/5 | 0.2 | |
| 10 | 5.12 | 3/5 | 0.6 | 10x: satır 1–10'un onu da > 0 |
| 11 | 5.0 | 0 | 0.0 | z = 0: 10x penceresi (2–11) bozulur |
| 12 | 4.92 | −2/5 | -0.4 | |

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["value","z","rules","status"],"rows":[
["5.12","0.6","","accept"],
["5.3","1.5","","accept"],
["5.25","1.3","","accept"],
["5.22","1.1","","accept"],
["5.24","1.2","4-1s","reject"],
["5.45","2.3","1-2s;4-1s","reject"],
["5.48","2.4","1-2s;2-2s;4-1s","reject"],
["5.14","0.7","","accept"],
["5.04","0.2","","accept"],
["5.12","0.6","10x","reject"],
["5.0","0.0","","accept"],
["4.92","-0.4","","accept"]]}}}
```

Örnek 3 (kural yazılan değerle değil kesin z ile). İstek: `mean` `"10"`, `sd` `"1"`, `decimals` 0, aynı sütun adları; değerler `12`, `12.4`, `7.6`. Kesin z: 2, 12/5, −12/5; yazılan: `2`, `2`, `-2`. Satır 1: 2 > 2 değil → `""`, `accept`. Satır 2: 12/5 > 2 → `1-2s`; 2-2s yok (önceki z = 2 sınırı aşmamış) → `warning`. Satır 3: −12/5 < −2 → `1-2s`; önceki 12/5 > 2 → `R-4s` → `reject`.

```json
{"ok":true,"result":{"table":{"columns":["value","z","rules","status"],"rows":[["12","2","","accept"],["12.4","2","1-2s","warning"],["7.6","-2","1-2s;R-4s","reject"]]}}}
```

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): `sd` `"0"`; `sd` `"-1"`; `decimals` `9`; bir değer hücresi `""` ya da `" 101"`; `z_column` tabloda zaten var; `rule_column` ile `status_column` aynı ad; `value_column` `"Value"` iken tabloda yalnız `"value"` var; bilinmeyen ek alan (ör. `"mode"`).
