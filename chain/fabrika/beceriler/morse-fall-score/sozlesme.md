# morse-fall-score 0.1.0 sözleşmesi

Görev: her satırda Morse düşme ölçeğinin altı madde puanını toplayıp toplam puanı ve istekte verilen iki eşiğe göre risk düzeyi etiketini iki yeni sütun olarak en sona ekler. Kaynak: Morse, Morse ve Tylko'nun 1989 tarihli Morse düşme ölçeği yayınındaki genel yapı (altı madde, her maddenin izinli puanları, toplamın 0–125 olması); atıf bellekten yapılmıştır, doğrulanmadı. Ölçeğin form metni, madde tanımları, açıklama cümleleri, kılavuz ve ders kitabı metni kopyalanmamıştır; aşağıdaki izinli puanlar sayısal olgu olarak kendi tablomuzla verilir, madde anahtarları bizim verdiğimiz kısa İngilizce adlardır. Kesim noktaları kurumdan kuruma değiştiği için sözleşmede sabit tutulmaz, istekte verilir; örneklerde yaygın 25 ve 45 eşikleri kullanılır. Kod kopyalama yoktur; yalnız tanım ve formül.

Kapsam: bu beceri bir toplama ve eşik sınıflamasıdır; tıbbi tanı, bakım planı ya da klinik karar değildir. Madde puanını beceri belirlemez; puanlar girdiden alınır ve yalnız izinli değer olup olmadıkları denetlenir. Çıktı yalnız toplam puan ve düzey etiketidir; önlem ya da öneri üretilmez. Hangi eşiklerin kullanılacağı kurumun ve kullanıcının kararıdır; beceri eşik önermez.

## Girdi

```text
{"table": ortak tablo,
 "item_columns": {"history_of_falling": ad, "secondary_diagnosis": ad, "ambulatory_aid": ad, "iv_access": ad, "gait": ad, "mental_status": ad},
 "total_column": ad,
 "level_column": ad,
 "moderate_from": tam sayı,
 "high_from": tam sayı}
```

- Altı üst alanın hepsi zorunludur, başka alan yok. `item_columns` nesnesinde tam olarak bu altı anahtar bulunur (eksik ya da fazla anahtar geçersiz); her anahtarın değeri, o maddenin puanlarının bulunduğu tablo sütununun adıdır. Anahtarların nesnedeki sırası önemsizdir.
- Eşikler kip değildir: `moderate_from` ve `high_from` aynı görevin (toplamı üç düzeye ayırma) parametreleridir, bağımsız görev seçmez (standart §3). Başka kip alanı yoktur.
- `moderate_from` ve `high_from` JSON tam sayısıdır (`25.0`, `"25"`, `true`, `null` geçersiz) ve 0 < `moderate_from` < `high_from` ≤ 125 olmalıdır (yani `moderate_from` en az 1, `high_from` en çok 125, iki eşik eşit olamaz). Eşiklerin 5'in katı olması gerekmez. Eşikler satır olmasa da doğrulanır.
- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir, başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün sütunlardaki bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir).
- Altı madde sütunu tabloda vardır ve birbirinden farklıdır (iki maddeyi aynı sütuna bağlamak geçersizdir). Madde sütunlarının tablodaki sırası önemsizdir.
- `total_column` ve `level_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki sekiz ad (altı madde sütunu, iki yeni sütun) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Yuruyus` ≠ `yuruyus`), kırpma ve Unicode normalleştirmesi yapılmaz (`"iv "` ≠ `"iv"`).
- İstek JSON'unda yinelenen anahtar (üst düzeyde ya da `item_columns` içinde) çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

## Puan kuralı

| Madde anahtarı | İzinli puanlar |
| --- | --- |
| `history_of_falling` | 0, 25 |
| `secondary_diagnosis` | 0, 15 |
| `ambulatory_aid` | 0, 15, 30 |
| `iv_access` | 0, 20 |
| `gait` | 0, 10, 20 |
| `mental_status` | 0, 15 |

- Madde hücresi tam olarak o maddenin izinli puanlarından birinin baştaki sıfırsız ondalık yazımıdır. Başka her metin geçersizdir: izinli küme dışı değer (ör. `"5"`, `"26"`; `secondary_diagnosis` için `"10"` ya da `"25"`), ondalık (`"25.0"`), baştaki sıfır (`"015"`, `"00"`), işaret (`"+15"`, `"-0"`), boşluk (`" 15"`), boş metin (`""`), tam genişlikli ya da başka yazı sistemindeki rakam. Tek bir geçersiz hücre bütün girdiyi INVALID_INPUT yapar.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya değişmeden geçer.
- Yinelenen değerler (aynı hasta kodu iki satırda) denetlenmez; her satır bağımsız hesaplanır.

## Hesap

- Toplam = altı madde puanının tam sayı toplamı; aralığı 0–125'tir. Hesap tam sayıdır: kayan nokta, bölme ve yuvarlama yoktur, kesir basamağı 0'dır (Decimal/Fraction gerekmez; kullanılırsa sonuç aynıdır). Toplam ondalıksız, başında sıfır olmayan tam sayı metni olarak yazılır (`0`, `40`, `125`). Toplam en çok üç basamaktır; 32 tam basamak sınırına ulaşamaz, ayrıca denetim gerekmez.
- Risk düzeyi toplam (T) ve eşiklerle belirlenir; alt sınır dahil, üst sınır hariçtir, her toplam tam bir düzeye düşer:

| Koşul | `level_column` etiketi |
| --- | --- |
| T < `moderate_from` | `low` |
| `moderate_from` ≤ T < `high_from` | `moderate` |
| T ≥ `high_from` | `high` |

- Eşikler 25 ve 45 iken: 20 → `low`, 25 → `moderate`, 40 → `moderate`, 45 → `high`, 125 → `high`.
- Etiketler bu sabit İngilizce küçük harf ASCII dizgileridir: `low`, `moderate`, `high`. Çeviri ya da başka etiket seçeneği yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `total_column`, sonra `level_column`.
- Satır sırası: girdi sırası; girdi hücreleri değişmeden kalır.
- Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir; eşikler ve ad kuralları (madde sütunlarının tabloda bulunması dahil) yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: eksik ya da fazla üst alan (ör. `"mode"`), `item_columns` nesne değil ya da altı anahtardan biri eksik ya da fazladan anahtar var, bir ad metin değil, bir eşik JSON tam sayısı değil.
- Eşik kuralı ihlali: `moderate_from` ≤ 0, `moderate_from` ≥ `high_from`, `high_from` > 125.
- Ortak tablo kuralı ihlali: `table` nesne değil ya da `columns`/`rows` dışında alan taşıyor, sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, herhangi bir sütunda metin olmayan hücre.
- Bir madde sütunu tabloda yok (harf duyarlı); iki madde aynı sütunu gösteriyor; `total_column` ya da `level_column` tabloda var; `total_column` = `level_column`; istekteki bir ad boş ya da yalnız boşluk.
- Bir madde hücresi o maddenin izinli puan metni değil (yukarıdaki puan kuralı).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (eşikler 25 ve 45; bütün düzeyler ve sınırlar).

Girdi:

```json
{"table":{"columns":["hasta","dusme","ikincil","destek","iv","yuruyus","bilinc"],"rows":[["H-031","0","0","0","0","0","0"],["H-032","25","0","0","0","0","0"],["H-033","0","15","15","0","10","0"],["H-034","25","15","30","20","20","15"],["H-035","0","15","0","20","10","0"],["H-036","0","0","0","20","0","0"]]},"item_columns":{"history_of_falling":"dusme","secondary_diagnosis":"ikincil","ambulatory_aid":"destek","iv_access":"iv","gait":"yuruyus","mental_status":"bilinc"},"total_column":"morse_toplam","level_column":"morse_risk","moderate_from":25,"high_from":45}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","dusme","ikincil","destek","iv","yuruyus","bilinc","morse_toplam","morse_risk"],"rows":[["H-031","0","0","0","0","0","0","0","low"],["H-032","25","0","0","0","0","0","25","moderate"],["H-033","0","15","15","0","10","0","40","moderate"],["H-034","25","15","30","20","20","15","125","high"],["H-035","0","15","0","20","10","0","45","high"],["H-036","0","0","0","20","0","0","20","low"]]}}}
```

Elle yol: H-031: hepsi 0 → 0 (en düşük) → 0 < 25 `low`. H-032: yalnız düşme öyküsü 25 → 25 = `moderate_from` → `moderate` (alt sınır dahil). H-033: 15+15+10 = 40 → 25 ≤ 40 < 45 `moderate`. H-034: 25+15+30+20+20+15 = 125 (en yüksek) → `high`. H-035: 15+20+10 = 45 = `high_from` → `high` (alt sınır dahil). H-036: yalnız damar yolu 20 → 20 < 25 `low`.

Örnek 2 (eşikler 25 ve 45; madde sütunları tabloda farklı sırada; `not` sütunu denetlenmez).

Girdi:

```json
{"table":{"columns":["kod","bilinc","yuruyus","not","iv","destek","ikincil","dusme"],"rows":[["H-041","0","20","","0","15","15","25"],["H-042","0","10","?","0","30","0","0"],["H-043","0","0","","0","0","15","0"]]},"item_columns":{"mental_status":"bilinc","gait":"yuruyus","iv_access":"iv","ambulatory_aid":"destek","secondary_diagnosis":"ikincil","history_of_falling":"dusme"},"total_column":"puan","level_column":"risk","moderate_from":25,"high_from":45}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","bilinc","yuruyus","not","iv","destek","ikincil","dusme","puan","risk"],"rows":[["H-041","0","20","","0","15","15","25","75","high"],["H-042","0","10","?","0","30","0","0","40","moderate"],["H-043","0","0","","0","0","15","0","15","low"]]}}}
```

Elle yol: H-041: yürüyüş 20, destek 15, ikincil tanı 15, düşme 25 → 75 ≥ 45 `high`. H-042: yürüyüş 10, destek 30 → 40 → `moderate`. H-043: ikincil tanı 15 → 15 < 25 `low`.

Örnek 3 (satırsız tablo; eşikler yine doğrulanır).

Girdi:

```json
{"table":{"columns":["hasta","dusme","ikincil","destek","iv","yuruyus","bilinc"],"rows":[]},"item_columns":{"history_of_falling":"dusme","secondary_diagnosis":"ikincil","ambulatory_aid":"destek","iv_access":"iv","gait":"yuruyus","mental_status":"bilinc"},"total_column":"morse_toplam","level_column":"morse_risk","moderate_from":25,"high_from":45}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","dusme","ikincil","destek","iv","yuruyus","bilinc","morse_toplam","morse_risk"],"rows":[]}}}
```

Örnek 4 (geçersiz): Örnek 1'de bir `dusme` hücresi `"26"` ya da `"5"` olursa; bir `ikincil` hücresi `"10"` olursa (izinli küme 0 ve 15); bir `destek` hücresi `"15.0"`, `"015"`, `"+15"`, `" 15"` ya da `""` olursa; bir hücre JSON sayısı `15` olursa; `high_from` `45` yerine `25` olursa (eşikler eşit); `moderate_from` `0` olursa; `high_from` `126` olursa; `moderate_from` `"25"` ya da `25.0` olursa; `item_columns.gait` `"Yuruyus"` olursa (tabloda yok); `item_columns.mental_status` `"iv"` olursa (iki madde aynı sütun); `level_column` `"hasta"` olursa; `total_column` = `level_column` olursa; üst düzeye `"mode"` alanı eklenirse; Örnek 3'te `high_from` `20` olursa (satırsız tabloda da eşik doğrulanır) çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız satır başına Morse toplamını ve eşik düzeyini ekler. Okuma `csv-table-read`, birleştirme `table-join`, sıralama `table-sort-rows`, ek eşik işaretleme `table-threshold-flag`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer (Düşme riski skoru uygulaması: `csv-table-read` → `morse-fall-score` → `table-xlsx-write`).
