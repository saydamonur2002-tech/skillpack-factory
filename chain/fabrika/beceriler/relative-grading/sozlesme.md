# relative-grading 0.1.0 sözleşmesi

Görev: her satırda ham puanı, bütün satırların ortalaması ve popülasyon standart sapmasıyla T puanına çevirir ve kesin T'nin düştüğü harf aralığı etiketini yazarak iki yeni sütun olarak en sona ekler. Kaynak: W. A. McCall'ın T puanı tanımı (ortalaması 50, standart sapması 10 olan doğrusal standart puan; T = 50 + 10z, z = (x − m) / s); atıf bellekten yapılmıştır, doğrulanmadı. Standart sapmanın n paydalı (popülasyon) alınması bu sözleşmenin kendi seçimidir. Tanımlar bu sözleşmenin kendi sözleriyle, sayısal olgu olarak verilir; yönetmelik, sınav kurumu belgesi, ders kitabı ya da yazılım belgesinden metin, tablo ya da kod kopyalanmamıştır.

Kapsam: beceri yalnız bu doğrusal dönüşümü ve istekte verilen aralıklara göre etiketlemeyi yapar; resmi not, karne notu, geçme kararı, yerleştirme ya da öğrenci hakkında değerlendirme değildir. Harf aralıkları ve etiketleri beceride gömülü değildir, her istekte verilir. Kapsam dışı: örneklem standart sapması (n − 1 paydalı; seçen alan yoktur), normalleştirilmiş (alan dönüşümlü) T puanı, z puanının ayrıca yazılması, grup (şube) içi ayrı ortalama, ağırlıklı puan, ham puan aralığına göre (mutlak) not verme. Kip alanı yoktur (standart §3).

## Girdi

```text
{"table": ortak tablo, "score_column": ad, "t_column": ad, "grade_column": ad, "decimals": tam sayı,
 "grade_bands": [{"label": metin, "min_t": ondalık metin}, ...], "fallback_label": metin}
```

- Yedi alanın hepsi zorunludur, başka alan yok.
- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py), başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün sütunlardaki bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir). Bir satır = bir öğrenci.
- `score_column` tabloda vardır. `t_column` ve `grade_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki adlar (`score_column`, `t_column`, `grade_column`) ve bütün etiketler (`label`, `fallback_label`) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme ve karşılaştırma birebir dizgi eşitliğidir: harf duyarlıdır (`Puan` ≠ `puan`, `A` ≠ `a`), kırpma ve Unicode normalleştirmesi yapılmaz. Tabloda yalnız boşluktan oluşan bir sütun adı bulunabilir, ama istekte adı geçemez.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `-1`, `9` geçersiz); yalnız T'nin yazımına uygulanır; satır olmasa da doğrulanır.
- `grade_bands`: 1–12 öğelik JSON dizisi. Her öğe tam olarak `label` ve `min_t` alanlarını taşıyan nesnedir (eksik ya da fazla alan geçersiz). `label` metindir; bütün `label` değerleri birbirinden farklıdır. `min_t` ondalık metindir; `min_t` değerleri dizi sırasında sayısal değerce kesin azalandır (`60` ile `60.0` eşittir → geçersiz; artan ya da eşit sıra geçersiz). `min_t` için aralık denetimi yoktur (eksi ya da 100'den büyük değer geçerlidir).
- `fallback_label` metindir ve hiçbir `label` ile aynı değildir.
- `grade_bands` ve `fallback_label` satır olmasa da doğrulanır.
- Puan hücresi ondalık metindir: `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır). İşaret serbesttir; değer aralığı denetlenmez. Boş hücre (`""`), boşluk içeren hücre, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir. Eksik puanlı satır atlanmaz; tek bir geçersiz puan bütün girdiyi geçersiz yapar.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya değişmeden geçer.
- Yinelenen değerler (aynı öğrenci kodu iki satırda) denetlenmez; her satır ayrı bir gözlem sayılır ve ortalama ile sapmaya girer.
- İstek JSON'unda yinelenen anahtar (üst düzeyde ya da bir bant nesnesinde) çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

## Hesap

Bütün hesap tam sayı ve kesin kesirle (Fraction) yapılır. Kayan nokta, `math.sqrt`, Decimal karekökü, kuvvetle kök alma ve herhangi bir yaklaşık kök kullanılmaz.

- n satır sayısı, x_i puanlar. Ortalama m = Σx_i / n; popülasyon varyansı V = Σ(x_i − m)² / n (kesin kesir); s = √V.
- Satırsız tablo (n = 0) geçerlidir: hesap yapılmaz, yalnız iki sütun adı eklenir.
- n ≥ 1 ve V = 0 ise (bütün puanlar sayısal değerce eşit; `70` ile `70.0` eşittir; tek satırlı tablo dahil) T tanımsızdır ve girdi geçersizdir.
- Kesin T = 50 + 10 × (x − m) / s. s irrasyonel olabilir (V bir rasyonel sayının karesi değilse); o zaman x ≠ m olan satırın T'si irrasyoneldir, tam yarıya ya da bir `min_t` değerine tam eşit olamaz. T aşağıdaki iki işlemde yalnız kesin tam sayı/kesir karşılaştırmasıyla kullanılır; T'nin yaklaşık bir değeri hiçbir adımda hesaplanmaz.

### T'nin yazılması

- k = `decimals`. Yazılan değer R = sgn(T) × ⌊|T| × 10^k + 1/2⌋ × 10^−k'dır: kesin T'nin k basamağa `half_up` yuvarlanmışı (tam yarıda sıfırdan uzağa).
- Hesap yolu (bağlayıcı değil, aynı sonucu verir): d = x − m, C = 50 × 10^k (tam sayı), Q = 10^(2k+2) × d² / V (kesin kesir, ≥ 0); o zaman |T × 10^k − C| = √Q.
  - H(Q) = √Q'nün `half_up` yuvarlanmışı = (2N − 1)² ≤ 4Q koşulunu sağlayan en büyük N ≥ 1 (yoksa 0) = ⌊(isqrt(⌊4Q⌋) + 1) / 2⌋.
  - L(Q) = √Q'nün yarıda sıfıra doğru yuvarlanmışı = (2M + 1)² ≥ 4Q koşulunu sağlayan en küçük M ≥ 0. c = ⌈4Q⌉ (kesin tavan) için c = 0 ise r = 0, değilse r = isqrt(c − 1) + 1 (r² ≥ c olan en küçük tam sayı); r tekse o = r, çiftse o = r + 1; L = (o − 1) / 2.
  - d ≥ 0 ise (T ≥ 50): N = C + H(Q).
  - d < 0 ve Q ≤ C² ise (0 ≤ T < 50): N = C − L(Q).
  - d < 0 ve Q > C² ise (T < 0): N = C − H(Q).
  - Yazılan değer N × 10^−k'dır. `math.isqrt` kullanılabilir.
- Yazım: her zaman tam k kesir basamağıyla (k 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (N = 0 → `0`, `0.00`).
- T < 0 olabilir, ama yalnız n ≥ 27 iken: popülasyon sapmasında |z| ≤ √(n − 1) olduğundan T < 0 için √(n − 1) > 5 gerekir. Aynı sınırla ve 65.536 baytlık istek sınırıyla |T| birkaç binin altında kalır; 32 tam basamak sınırına ulaşılamaz, ayrıca denetim gerekmez.

### Harf aralığı

- Harf etiketi yuvarlanmış R'den değil kesin T'den belirlenir. Satır, dizi sırasında `min_t` ≤ kesin T olan ilk banda düşer (`min_t` kesin azalan olduğundan bu, `min_t`'si T'yi aşmayan en büyük banttır; alt sınır dahildir). Hiçbir banda düşmeyen (T < son `min_t`) satıra `fallback_label` yazılır. Etiket hücreye birebir yazılır.
- Kesin karşılaştırma: t bir `min_t` değeri, u = t − 50, d = x − m olsun. "t ≤ T" ⇔ "u ≤ 10d / s" şöyle karar verilir (bütün terimler kesin kesir; paydalar çarpılarak tam sayı karşılaştırmasına indirgenebilir):
  - d ≥ 0 ve u ≤ 0: doğru.
  - d < 0 ve u ≥ 0: yanlış.
  - d ≥ 0 ve u > 0: doğru ⇔ u² × V ≤ 100 × d².
  - d < 0 ve u < 0: doğru ⇔ u² × V ≥ 100 × d².
- Bu kurala göre T = 50 (x = m) olan satır `min_t` = `50` olan banda düşer; kesin T bir `min_t`'ye tam eşitse satır o banttadır.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `t_column`, sonra `grade_column`.
- Satır sırası: girdi sırası; girdi hücreleri değişmeden kalır.
- Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir; ad kuralları, `decimals`, `grade_bands` ve `fallback_label` yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: yedi alandan biri eksik, fazla alan (ör. `"mode"`, `"sample_sd"`), bir ad ya da etiket metin değil, `grade_bands` dizi değil, boş dizi ya da 12'den fazla öğe, bir bant nesne değil ya da `label`/`min_t` dışında alan taşıyor ya da birini taşımıyor.
- Ortak tablo kuralı ihlali: `table` nesne değil ya da `columns`/`rows` dışında alan taşıyor, sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, herhangi bir sütunda metin olmayan hücre.
- `score_column` tabloda yok (harf duyarlı); `t_column` ya da `grade_column` tabloda var; `t_column` = `grade_column`; istekteki bir ad ya da etiket boş ya da yalnız boşluk.
- `decimals` JSON tam sayısı değil ya da 0–8 dışında.
- `min_t` ondalık metin değil; `min_t` değerleri kesin azalan değil; iki bandın `label`'ı aynı; `fallback_label` bir `label` ile aynı.
- Bir puan hücresi ondalık metin değil (boş metin dahil).
- n ≥ 1 ve V = 0 (tek satır ya da bütün puanlar eşit).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Bütün band kararları ve yuvarlamalar tam sayı karşılaştırmasıyla doğrulanmıştır.

Örnek 1 (rasyonel s, tam yarılar, banda tam eşit kesin T, yuvarlanmış T ile kesin T'nin farklı bant vermesi, `decimals` 0).

Girdi:

```json
{"table":{"columns":["kod","ham"],"rows":[["O-411","45"],["O-412","55"],["O-413","65"],["O-414","85"],["O-415","100"]]},"score_column":"ham","t_column":"t_puani","grade_column":"harf","decimals":0,"grade_bands":[{"label":"A","min_t":"65"},{"label":"B","min_t":"57.5"},{"label":"C","min_t":"48"},{"label":"D","min_t":"40"}],"fallback_label":"F"}
```

Elle yol:

- n = 5; m = 350 / 5 = 70; sapmalar −25, −15, −5, 15, 30; kareler 625 + 225 + 25 + 225 + 900 = 2000; V = 400; s = 20. T = 50 + (x − 70) / 2.
- Kesin T: 45 → 37.5; 55 → 42.5; 65 → 47.5; 85 → 57.5; 100 → 65. k = 0, C = 50, Q = 100 × d² / 400 = d² / 4.
- Yuvarlama: 100: d = 30, Q = 225, ⌊4Q⌋ = 900, isqrt = 30, H = ⌊31/2⌋ = 15 → 65. 85: d = 15, Q = 225/4, 4Q = 225, isqrt = 15, H = 8 → 58 (57.5 yukarı). 65: d = −5, Q = 25/4 ≤ 2500, c = 25, r = 5 (tek), L = 2 → 48 (47.5 yukarı). 55: d = −15, c = 225, r = 15, L = 7 → 43. 45: d = −25, c = 625, r = 25, L = 12 → 38.
- Bant (u² × V ile 100 × d²):
  - 100 (d = 30): A, u = 15: 225 × 400 = 90000 ≤ 100 × 900 = 90000 → doğru (tam eşit) → `A`.
  - 85 (d = 15): A, u = 15: 90000 ≤ 22500 yanlış; B, u = 7.5: (225/4) × 400 = 22500 ≤ 22500 → doğru (tam eşit) → `B`.
  - 65 (d = −5): A, B için u > 0 ve d < 0 → yanlış; C, u = −2: 4 × 400 = 1600 ≥ 100 × 25 = 2500 yanlış; D, u = −10: 100 × 400 = 40000 ≥ 2500 doğru → `D`. Yazılan T `48`'dir, ama kesin T = 47.5 < 48 olduğundan C değil D.
  - 55 (d = −15): C: 1600 ≥ 22500 yanlış; D: 40000 ≥ 22500 doğru → `D`.
  - 45 (d = −25): D: 40000 ≥ 62500 yanlış → `F`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","ham","t_puani","harf"],"rows":[["O-411","45","38","F"],["O-412","55","43","D"],["O-413","65","48","D"],["O-414","85","58","B"],["O-415","100","65","A"]]}}}
```

Örnek 2 (irrasyonel s, T = 50 olan satır, kare karşılaştırmasıyla sınır kararı, `decimals` 2).

Girdi:

```json
{"table":{"columns":["kod","puan","not"],"rows":[["O-421","88",""],["O-422","78",""],["O-423","68","x"],["O-424","58",""],["O-426","48",""]]},"score_column":"puan","t_column":"t","grade_column":"harf_notu","decimals":2,"grade_bands":[{"label":"A","min_t":"64.15"},{"label":"B","min_t":"57.07"},{"label":"C","min_t":"50"},{"label":"D","min_t":"42.93"}],"fallback_label":"F"}
```

Elle yol:

- n = 5; m = 340 / 5 = 68; sapmalar 20, 10, 0, −10, −20; kareler toplamı 1000; V = 200; s = √200 irrasyonel. Yaklaşık T (yalnız okuma kolaylığı için; hesapta kullanılmaz): 64.1421…, 57.0710…, 50, 42.9289…, 35.8578….
- k = 2, C = 5000, Q = 10^6 × d² / 200 = 5000 × d².
  - 88: d = 20, Q = 2000000, ⌊4Q⌋ = 8000000, isqrt = 2828 (2828² = 7997584 ≤ 8000000 < 2829² = 8003241), H = ⌊2829/2⌋ = 1414 → N = 6414 → `64.14`.
  - 78: d = 10, Q = 500000, ⌊4Q⌋ = 2000000, isqrt = 1414 (1414² = 1999396, 1415² = 2002225), H = 707 → N = 5707 → `57.07`.
  - 68: d = 0 → N = 5000 → `50.00`.
  - 58: d = −10, Q = 500000 ≤ C²; c = 2000000, r = isqrt(1999999) + 1 = 1415 (tek), L = 707 → N = 4293 → `42.93`.
  - 48: d = −20, c = 8000000, r = 2829 (tek), L = 1414 → N = 3586 → `35.86`.
- Bant (100 × d² ile u² × V; u = min_t − 50):
  - A, u = 14.15: u² × V = (2002225/10000) × 200 = 40044.5; B, u = 7.07: (499849/10000) × 200 = 9996.98, yani tam sayıyla 499849 × 200 = 99969800 ile 100 × d² × 10000 karşılaştırılır; C, u = 0; D, u = −7.07.
  - 88 (100d² = 40000): A: 40044.5 ≤ 40000 yanlış; B: 9996.98 ≤ 40000 doğru → `B` (yazılan `64.14` da 64.15'in altındadır).
  - 78 (100d² = 10000): A yanlış; B: 99969800 ≤ 100000000 doğru → `B` (kesin T = 57.0710… ≥ 57.07).
  - 68 (d = 0): A, B: u > 0, 100d² = 0 < u²V → yanlış; C: d ≥ 0 ve u = 0 → doğru → `C`.
  - 58 (100d² = 10000): A, B, C: d < 0 ve u ≥ 0 → yanlış; D: d < 0, u < 0: 99969800 ≥ 100000000 yanlış → `F`. Yazılan T `42.93` D'nin `min_t`'sine eşittir, ama kesin T = 42.9289… < 42.93 olduğundan satır D'ye düşmez.
  - 48 (100d² = 40000): D: 9996.98 ≥ 40000 yanlış → `F`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","puan","not","t","harf_notu"],"rows":[["O-421","88","","64.14","B"],["O-422","78","","57.07","B"],["O-423","68","x","50.00","C"],["O-424","58","","42.93","F"],["O-426","48","","35.86","F"]]}}}
```

Örnek 3 (kesirli varyans, irrasyonel s, `decimals` 1).

Girdi:

```json
{"table":{"columns":["kod","puan"],"rows":[["O-431","12"],["O-432","15"],["O-433","18"],["O-434","19"]]},"score_column":"puan","t_column":"t","grade_column":"harf","decimals":1,"grade_bands":[{"label":"A","min_t":"60"},{"label":"B","min_t":"55"},{"label":"C","min_t":"45"}],"fallback_label":"F"}
```

Elle yol:

- n = 4; m = 64 / 4 = 16; sapmalar −4, −1, 2, 3; kareler 16 + 1 + 4 + 9 = 30; V = 30 / 4 = 15/2; s = √(15/2) irrasyonel.
- k = 1, C = 500, Q = 10^4 × d² / (15/2) = 4000 × d² / 3.
  - 19: d = 3, Q = 12000, ⌊4Q⌋ = 48000, isqrt = 219 (219² = 47961, 220² = 48400), H = 110 → N = 610 → `61.0`.
  - 18: d = 2, Q = 16000/3, ⌊4Q⌋ = 21333, isqrt = 146 (146² = 21316, 147² = 21609), H = 73 → N = 573 → `57.3`.
  - 15: d = −1, Q = 4000/3, c = ⌈16000/3⌉ = 5334, r = isqrt(5333) + 1 = 74 (çift) → o = 75, L = 37 → N = 463 → `46.3`.
  - 12: d = −4, Q = 64000/3, c = ⌈256000/3⌉ = 85334, r = isqrt(85333) + 1 = 293 (292² = 85264 ≤ 85333 < 293² = 85849; tek), L = 146 → N = 354 → `35.4`.
- Bant (u² × V; V = 15/2): A, u = 10: 750; B, u = 5: 187.5; C, u = −5: 187.5.
  - 19 (100d² = 900): A: 750 ≤ 900 doğru → `A`.
  - 18 (100d² = 400): A: 750 ≤ 400 yanlış; B: 187.5 ≤ 400 doğru → `B`.
  - 15 (100d² = 100): A, B: d < 0, u > 0 → yanlış; C: 187.5 ≥ 100 doğru → `C`.
  - 12 (100d² = 1600): C: 187.5 ≥ 1600 yanlış → `F`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","puan","t","harf"],"rows":[["O-431","12","35.4","F"],["O-432","15","46.3","C"],["O-433","18","57.3","B"],["O-434","19","61.0","A"]]}}}
```

Örnek 4 (satırsız tablo; bantlar yine doğrulanır).

Girdi:

```json
{"table":{"columns":["kod","puan"],"rows":[]},"score_column":"puan","t_column":"t","grade_column":"harf","decimals":2,"grade_bands":[{"label":"A","min_t":"60"},{"label":"B","min_t":"45"}],"fallback_label":"C"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","puan","t","harf"],"rows":[]}}}
```

Örnek 5 (geçersiz): Örnek 3'te bütün puanlar `"70"`, `"70.0"`, `"70"`, `"070"` olursa (V = 0); tablo tek satırlı olursa; bir puan `""`, `"12,5"` ya da `" 12"` olursa; bir puan hücresi JSON sayısı `12` olursa; `grade_bands` `[]` olursa ya da 13 öğe taşırsa; `min_t` sırası `"55"`, `"60"` olursa (artan) ya da `"60"`, `"60.0"` olursa (eşit); bir bant `{"label":"A","min_t":"60","max_t":"70"}` olursa; iki bant `"A"` etiketini taşırsa; `fallback_label` `"C"` olursa (bir bant etiketiyle aynı); `fallback_label` `""` ya da `"  "` olursa; `t_column` `"puan"` olursa; `t_column` = `grade_column` olursa; `decimals` `9` ya da `"1"` olursa; üst düzeye `"sample_sd":true` eklenirse; Örnek 4'te `min_t` `"6O"` (harf O) olursa (satırsız tabloda da doğrulanır) çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız satır başına T puanını ve aralık etiketini ekler; ağırlıklı toplam puan zincirde önceden `table-column-multiply` ve `table-group-sum` ile, şube ayrımı `table-filter-rows` ile hazırlanır. Okuma `csv-table-read`, birleştirme `table-join`, sıralama `table-sort-rows`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer (073-07 Karne oluşturucu: `csv-table-read` → `relative-grading` → `table-xlsx-write`).
