# braden-score 0.1.0 sözleşmesi

Görev: her satırda Braden ölçeğinin altı alt ölçek puanını toplayıp toplam puanı ve bu toplamın risk düzeyi etiketini iki yeni sütun olarak en sona ekler. Kaynak: Bergstrom, Braden ve arkadaşlarının 1987 tarihli Braden ölçeği yayınındaki genel yapı (altı alt ölçek, her birinin puan aralığı, toplamın 6–23 olması) ve kesim noktalarının yaygın kullanımı; atıf bellekten yapılmıştır, doğrulanmadı. Ölçeğin form metni, alt ölçek tanımları, açıklama cümleleri, kılavuz ve ders kitabı metni kopyalanmamıştır (ölçek metninin telif sahibi vardır); aşağıdaki puan aralıkları ve kesim noktaları sayısal olgu olarak kendi tablomuzla verilir, alt ölçek anahtarları bizim verdiğimiz kısa İngilizce adlardır. Kod kopyalama yoktur; yalnız tanım ve formül.

Kapsam: bu beceri bir toplama ve kesim noktası sınıflamasıdır; tıbbi tanı, bakım planı ya da klinik karar değildir. Alt ölçek puanını beceri belirlemez; puanlar girdiden alınır ve yalnız izinli değer olup olmadıkları denetlenir. Çıktı yalnız toplam puan ve düzey etiketidir; önlem, bakım sıklığı ya da öneri üretilmez. Kurumun kendi kesim noktaları, Braden Q (çocuk) ve başka uyarlamalar kapsam dışıdır; kesim noktaları sabittir ve istekle değiştirilmez.

## Girdi

```text
{"table": ortak tablo,
 "item_columns": {"sensory_perception": ad, "moisture": ad, "activity": ad, "mobility": ad, "nutrition": ad, "friction_shear": ad},
 "total_column": ad,
 "level_column": ad}
```

- Dört üst alanın hepsi zorunludur, başka alan yok. `item_columns` nesnesinde tam olarak bu altı anahtar bulunur (eksik ya da fazla anahtar geçersiz); her anahtarın değeri, o alt ölçeğin puanlarının bulunduğu tablo sütununun adıdır. Anahtarların nesnedeki sırası önemsizdir.
- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir, başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün sütunlardaki bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir).
- Altı madde sütunu tabloda vardır ve birbirinden farklıdır (iki alt ölçeği aynı sütuna bağlamak geçersizdir). Madde sütunlarının tablodaki sırası önemsizdir.
- `total_column` ve `level_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki sekiz ad (altı madde sütunu, iki yeni sütun) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Nem` ≠ `nem`; `Puan` adlı sütun varken `puan` yeni ad olarak kabul edilir), kırpma ve Unicode normalleştirmesi yapılmaz (`" nem"` ≠ `"nem"`).
- Kip alanı yoktur; beceri tek görev yapar (standart §3).
- İstek JSON'unda yinelenen anahtar (üst düzeyde ya da `item_columns` içinde) çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

## Puan kuralı

| Alt ölçek anahtarı | İzinli puanlar |
| --- | --- |
| `sensory_perception` | 1, 2, 3, 4 |
| `moisture` | 1, 2, 3, 4 |
| `activity` | 1, 2, 3, 4 |
| `mobility` | 1, 2, 3, 4 |
| `nutrition` | 1, 2, 3, 4 |
| `friction_shear` | 1, 2, 3 |

- Madde hücresi tam olarak izinli puanlardan birinin tek rakamlı metnidir (`"1"`…`"4"`; `friction_shear` için `"1"`…`"3"`). Başka her metin geçersizdir: aralık dışı (`"0"`, `"5"`; `friction_shear` için `"4"`), ondalık (`"3.0"`), baştaki sıfır (`"03"`), işaret (`"+3"`, `"-1"`), boşluk (`" 3"`, `"3 "`), boş metin (`""`), tam genişlikli ya da başka yazı sistemindeki rakam. Tek bir aralık dışı ya da biçim dışı hücre bütün girdiyi INVALID_INPUT yapar.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya değişmeden geçer.
- Yinelenen değerler (aynı hasta kodu iki satırda) denetlenmez; her satır bağımsız hesaplanır.

## Hesap

- Toplam = altı alt ölçek puanının tam sayı toplamı; aralığı 6–23'tür. Hesap tam sayıdır: kayan nokta, bölme ve yuvarlama yoktur, kesir basamağı 0'dır (Decimal/Fraction gerekmez; kullanılırsa sonuç aynıdır). Toplam ondalıksız, başında sıfır olmayan tam sayı metni olarak yazılır (`6`, `14`, `23`). Toplam en çok iki basamaktır; 32 tam basamak sınırına ulaşamaz, ayrıca denetim gerekmez.
- Risk düzeyi toplamdan, aşağıdaki kapalı aralıklarla belirlenir; her toplam tam bir düzeye düşer:

| Toplam | `level_column` etiketi |
| --- | --- |
| 6–9 (≤ 9) | `very_high` |
| 10–12 | `high` |
| 13–14 | `moderate` |
| 15–18 | `mild` |
| 19–23 | `none` |

- Sınırlar: 9 → `very_high`, 10 → `high`, 12 → `high`, 13 → `moderate`, 14 → `moderate`, 15 → `mild`, 18 → `mild`, 19 → `none`.
- Etiketler bu sabit İngilizce küçük harf ASCII dizgileridir: `very_high`, `high`, `moderate`, `mild`, `none`. Çeviri ya da başka etiket seçeneği yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `total_column`, sonra `level_column`.
- Satır sırası: girdi sırası; girdi hücreleri değişmeden kalır.
- Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir; ad kuralları (madde sütunlarının tabloda bulunması dahil) yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: eksik ya da fazla üst alan (ör. `"mode"`), `item_columns` nesne değil ya da altı anahtardan biri eksik ya da fazladan anahtar var, bir ad metin değil.
- Ortak tablo kuralı ihlali: `table` nesne değil ya da `columns`/`rows` dışında alan taşıyor, sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, herhangi bir sütunda metin olmayan hücre.
- Bir madde sütunu tabloda yok (harf duyarlı); iki madde aynı sütunu gösteriyor; `total_column` ya da `level_column` tabloda var; `total_column` = `level_column`; istekteki bir ad boş ya da yalnız boşluk.
- Bir madde hücresi izinli puan metni değil (yukarıdaki puan kuralı).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (bütün düzeyler ve sınırlar; `not` sütunu denetlenmez).

Girdi:

```json
{"table":{"columns":["hasta","duyu","nem","aktivite","hareket","beslenme","surtunme","not"],"rows":[["H-012","4","3","3","3","3","2",""],["H-013","1","1","1","1","1","1","x"],["H-014","2","2","2","2","1","1",""],["H-015","3","2","2","3","2","2",""],["H-016","4","4","4","4","4","3",""],["H-017","4","4","3","3","3","2",""],["H-018","3","2","1","1","1","1",""]]},"item_columns":{"sensory_perception":"duyu","moisture":"nem","activity":"aktivite","mobility":"hareket","nutrition":"beslenme","friction_shear":"surtunme"},"total_column":"braden_toplam","level_column":"braden_risk"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","duyu","nem","aktivite","hareket","beslenme","surtunme","not","braden_toplam","braden_risk"],"rows":[["H-012","4","3","3","3","3","2","","18","mild"],["H-013","1","1","1","1","1","1","x","6","very_high"],["H-014","2","2","2","2","1","1","","10","high"],["H-015","3","2","2","3","2","2","","14","moderate"],["H-016","4","4","4","4","4","3","","23","none"],["H-017","4","4","3","3","3","2","","19","none"],["H-018","3","2","1","1","1","1","","9","very_high"]]}}}
```

Elle yol: H-012: 4+3+3+3+3+2 = 18 → 15–18 `mild`. H-013: altı kez 1 = 6 (en düşük) → `very_high`. H-014: 2+2+2+2+1+1 = 10 → `high` (alt sınır). H-015: 3+2+2+3+2+2 = 14 → `moderate` (üst sınır). H-016: 4+4+4+4+4+3 = 23 (en yüksek) → `none`. H-017: 4+4+3+3+3+2 = 19 → `none` (alt sınır). H-018: 3+2+1+1+1+1 = 9 → `very_high` (üst sınır).

Örnek 2 (madde sütunları tabloda farklı sırada; `Nem` sütunu adı geçmediği için denetlenmez, harf duyarlılığı nedeniyle `nem` ile karışmaz).

Girdi:

```json
{"table":{"columns":["surtunme","beslenme","kod","hareket","aktivite","nem","duyu","Nem"],"rows":[["1","2","H-021","2","2","3","3","?"],["1","2","H-022","2","2","3","2",""],["2","2","H-023","2","3","3","3","9"]]},"item_columns":{"friction_shear":"surtunme","nutrition":"beslenme","mobility":"hareket","activity":"aktivite","moisture":"nem","sensory_perception":"duyu"},"total_column":"puan","level_column":"risk"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["surtunme","beslenme","kod","hareket","aktivite","nem","duyu","Nem","puan","risk"],"rows":[["1","2","H-021","2","2","3","3","?","13","moderate"],["1","2","H-022","2","2","3","2","","12","high"],["2","2","H-023","2","3","3","3","9","15","mild"]]}}}
```

Elle yol: H-021: duyu 3, nem 3, aktivite 2, hareket 2, beslenme 2, sürtünme 1 → 13 → `moderate` (alt sınır). H-022: duyu 2, diğerleri aynı → 12 → `high` (üst sınır). H-023: 3+3+3+2+2+2 = 15 → `mild` (alt sınır). `Nem` sütunundaki `?` ve `9` denetlenmez.

Örnek 3 (satırsız tablo).

Girdi:

```json
{"table":{"columns":["hasta","duyu","nem","aktivite","hareket","beslenme","surtunme"],"rows":[]},"item_columns":{"sensory_perception":"duyu","moisture":"nem","activity":"aktivite","mobility":"hareket","nutrition":"beslenme","friction_shear":"surtunme"},"total_column":"braden_toplam","level_column":"braden_risk"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","duyu","nem","aktivite","hareket","beslenme","surtunme","braden_toplam","braden_risk"],"rows":[]}}}
```

Örnek 4 (geçersiz): Örnek 1'de H-012'nin `surtunme` hücresi `"4"` olursa (sürtünme en çok 3); `nem` hücresi `"5"`, `"0"`, `"3.0"`, `"03"`, `"+3"`, `" 3"` ya da `""` olursa; bir hücre JSON sayısı `3` olursa; `item_columns.moisture` `"Nem"` olursa (Örnek 1 tablosunda böyle sütun yok); `item_columns.activity` `"nem"` olursa (iki madde aynı sütun); `total_column` `"hasta"` olursa (tabloda var); `level_column` `"braden_toplam"` olursa (iki yeni ad aynı); `total_column` `" "` olursa; `item_columns` içinde `friction_shear` yoksa ya da fazladan `"pain"` anahtarı varsa; üst düzeye `"mode"` alanı eklenirse; Örnek 3'te `item_columns.nutrition` `"diyet"` olursa (satırsız tabloda da sütun aranır) çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız satır başına Braden toplamını ve düzey etiketini ekler. Okuma `csv-table-read`, birleştirme `table-join`, sıralama `table-sort-rows`, ek eşik işaretleme `table-threshold-flag`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer (069-02 Basınç yarası riski: `csv-table-read` → `braden-score` → `table-xlsx-write`).
