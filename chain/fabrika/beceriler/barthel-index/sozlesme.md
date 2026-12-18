# barthel-index 0.1.0 sözleşmesi

Görev: her satırda Barthel indeksinin (0–100 sürümü) on madde puanını toplayıp toplam puanı ve bu toplamın günlük yaşam bağımlılık düzeyi etiketini iki yeni sütun olarak en sona ekler. Kaynak: Mahoney ve Barthel'in 1965 tarihli Barthel indeksi yayınındaki genel yapı (on madde, her maddenin izinli puanları, toplamın 0–100 olması); bağımlılık düzeyleri Shah ve arkadaşlarının 1989 tarihli sınıflamasına göredir; atıflar bellekten yapılmıştır, doğrulanmadı. İndeksin form metni, madde tanımları, açıklama cümleleri, kılavuz ve ders kitabı metni kopyalanmamıştır (indeks metninin telif sahibi vardır); aşağıdaki izinli puanlar ve düzey sınırları sayısal olgu olarak kendi tablomuzla verilir, madde anahtarları bizim verdiğimiz kısa İngilizce adlardır. Kod kopyalama yoktur; yalnız tanım ve formül.

Kapsam: bu beceri bir toplama ve kesim noktası sınıflamasıdır; tıbbi tanı, bakım planı ya da klinik karar değildir. Madde puanını beceri belirlemez; puanlar girdiden alınır ve yalnız izinli değer olup olmadıkları denetlenir. Çıktı yalnız toplam puan ve düzey etiketidir; bakım gereksinimi ya da öneri üretilmez. Yalnız 0–100 sürümü uygulanır: 0–20 sürümü (Collin ve arkadaşları) kapsam dışıdır, sürüm seçen alan yoktur ve beceri 0–20 puanlarını dönüştürmez. 0–20 sürümünün çoğu puanı (ör. 1, 2, 3) bu sözleşmede izinli olmadığı için geçersiz sayılır; yalnız sıfırlardan oluşan bir satır iki sürümde aynı görünür ve 0–100 sürümü olarak okunur, beceri hangi sürümle puanlandığını bilemez. Değiştirilmiş (Shah) 0–100 ince puanlı sürümü ve kurumun kendi kesim noktaları da kapsam dışıdır; düzey sınırları sabittir.

## Girdi

```text
{"table": ortak tablo,
 "item_columns": {"feeding": ad, "bathing": ad, "grooming": ad, "dressing": ad, "bowels": ad,
                  "bladder": ad, "toilet_use": ad, "transfers": ad, "mobility": ad, "stairs": ad},
 "total_column": ad,
 "level_column": ad}
```

- Dört üst alanın hepsi zorunludur, başka alan yok. `item_columns` nesnesinde tam olarak bu on anahtar bulunur (eksik ya da fazla anahtar geçersiz); her anahtarın değeri, o maddenin puanlarının bulunduğu tablo sütununun adıdır. Anahtarların nesnedeki sırası önemsizdir.
- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` biçimindedir, başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün sütunlardaki bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir).
- On madde sütunu tabloda vardır ve birbirinden farklıdır (iki maddeyi aynı sütuna bağlamak geçersizdir). Madde sütunlarının tablodaki sırası önemsizdir.
- `total_column` ve `level_column` tabloda yoktur ve birbirinden farklıdır.
- Ad kuralları: istekteki on iki ad (on madde sütunu, iki yeni sütun) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Yemek` ≠ `yemek`), kırpma ve Unicode normalleştirmesi yapılmaz (`"banyo "` ≠ `"banyo"`).
- Kip alanı yoktur; beceri tek görev yapar (standart §3).
- İstek JSON'unda yinelenen anahtar (üst düzeyde ya da `item_columns` içinde) çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

## Puan kuralı

Her maddenin izinli puanları, 0'dan o maddenin en yüksek puanına kadar 5'in katlarıdır (0 dahil, en yüksek dahil):

| Madde anahtarı | En yüksek puan | İzinli puan sayısı |
| --- | --- | --- |
| `feeding` | 10 | 3 |
| `bathing` | 5 | 2 |
| `grooming` | 5 | 2 |
| `dressing` | 10 | 3 |
| `bowels` | 10 | 3 |
| `bladder` | 10 | 3 |
| `toilet_use` | 10 | 3 |
| `transfers` | 15 | 4 |
| `mobility` | 15 | 4 |
| `stairs` | 10 | 3 |

- Madde hücresi tam olarak o maddenin izinli puanlarından birinin baştaki sıfırsız ondalık yazımıdır (`15` gibi). Başka her metin geçersizdir: izinli küme dışı değer (5'in katı olmayan, ör. `"1"`, `"7"`; ya da en yüksekten büyük, ör. `bathing` için `"10"`, `stairs` için `"15"`), ondalık (`"10.0"`), baştaki sıfır (`"010"`, `"00"`), işaret (`"+10"`, `"-0"`), boşluk (`" 10"`), boş metin (`""`), tam genişlikli ya da başka yazı sistemindeki rakam. Tek bir geçersiz hücre bütün girdiyi INVALID_INPUT yapar.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya değişmeden geçer.
- Yinelenen değerler (aynı hasta kodu iki satırda) denetlenmez; her satır bağımsız hesaplanır.

## Hesap

- Toplam = on madde puanının tam sayı toplamı; aralığı 0–100'dür ve her zaman 5'in katıdır. Hesap tam sayıdır: kayan nokta, bölme ve yuvarlama yoktur, kesir basamağı 0'dır (Decimal/Fraction gerekmez; kullanılırsa sonuç aynıdır). Toplam ondalıksız, başında sıfır olmayan tam sayı metni olarak yazılır (`0`, `25`, `100`). Toplam en çok üç basamaktır; 32 tam basamak sınırına ulaşamaz, ayrıca denetim gerekmez.
- Bağımlılık düzeyi toplamdan, aşağıdaki kapalı aralıklarla belirlenir; her toplam tam bir düzeye düşer:

| Toplam | `level_column` etiketi |
| --- | --- |
| 0–20 | `total` |
| 21–60 | `severe` |
| 61–90 | `moderate` |
| 91–99 | `slight` |
| 100 | `independent` |

- Toplam 5'in katı olduğundan ulaşılabilen sınır değerleri şunlardır: 20 → `total`, 25 → `severe`, 60 → `severe`, 65 → `moderate`, 90 → `moderate`, 95 → `slight` (91–99 aralığında ulaşılabilen tek toplam), 100 → `independent`.
- Etiketler bu sabit İngilizce küçük harf ASCII dizgileridir: `total`, `severe`, `moderate`, `slight`, `independent`. Çeviri ya da başka etiket seçeneği yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `total_column`, sonra `level_column`.
- Satır sırası: girdi sırası; girdi hücreleri değişmeden kalır.
- Satırsız tablo: iki sütun adı eklenir, `rows` boş dizidir; ad kuralları (madde sütunlarının tabloda bulunması dahil) yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: eksik ya da fazla üst alan (ör. `"mode"`, `"version"`), `item_columns` nesne değil ya da on anahtardan biri eksik ya da fazladan anahtar var, bir ad metin değil.
- Ortak tablo kuralı ihlali: `table` nesne değil ya da `columns`/`rows` dışında alan taşıyor, sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, herhangi bir sütunda metin olmayan hücre.
- Bir madde sütunu tabloda yok (harf duyarlı); iki madde aynı sütunu gösteriyor; `total_column` ya da `level_column` tabloda var; `total_column` = `level_column`; istekteki bir ad boş ya da yalnız boşluk.
- Bir madde hücresi o maddenin izinli puan metni değil (yukarıdaki puan kuralı).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (bütün düzeyler ve ulaşılabilen sınırlar; madde sütunları tabloda anahtar sırasından farklı dizilmiş).

Girdi:

```json
{"table":{"columns":["hasta","banyo","bakim","yemek","giyinme","bagirsak","mesane","tuvalet","transfer","hareket","merdiven"],"rows":[["H-061","5","5","10","10","10","10","10","15","15","10"],["H-063","5","5","10","10","10","10","10","15","15","0"],["H-064","5","5","10","10","10","10","10","15","15","5"],["H-062","5","5","5","5","10","10","10","10","0","0"],["H-067","5","0","10","0","10","0","0","0","0","0"],["H-066","0","0","10","0","10","0","0","0","0","0"],["H-068","0","0","0","0","0","0","0","0","0","0"]]},"item_columns":{"feeding":"yemek","bathing":"banyo","grooming":"bakim","dressing":"giyinme","bowels":"bagirsak","bladder":"mesane","toilet_use":"tuvalet","transfers":"transfer","mobility":"hareket","stairs":"merdiven"},"total_column":"barthel_toplam","level_column":"bagimlilik"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","banyo","bakim","yemek","giyinme","bagirsak","mesane","tuvalet","transfer","hareket","merdiven","barthel_toplam","bagimlilik"],"rows":[["H-061","5","5","10","10","10","10","10","15","15","10","100","independent"],["H-063","5","5","10","10","10","10","10","15","15","0","90","moderate"],["H-064","5","5","10","10","10","10","10","15","15","5","95","slight"],["H-062","5","5","5","5","10","10","10","10","0","0","60","severe"],["H-067","5","0","10","0","10","0","0","0","0","0","25","severe"],["H-066","0","0","10","0","10","0","0","0","0","0","20","total"],["H-068","0","0","0","0","0","0","0","0","0","0","0","total"]]}}}
```

Elle yol: H-061: her madde en yüksek puanda, 5+5+10+10+10+10+10+15+15+10 = 100 → `independent`. H-063: merdiven 0, geri kalanı en yüksek → 90 → `moderate` (üst sınır). H-064: merdiven 5 → 95 → `slight`. H-062: 5+5+5+5+10+10+10+10 = 60 (hareket ve merdiven 0) → `severe` (üst sınır). H-067: banyo 5, yemek 10, bağırsak 10 → 25 → `severe` (ulaşılabilen alt sınır). H-066: yemek 10, bağırsak 10 → 20 → `total` (üst sınır). H-068: hepsi 0 → 0 → `total`.

Örnek 2 (madde sütunları anahtar sırasında; `not` sütunu denetlenmez).

Girdi:

```json
{"table":{"columns":["kod","yemek","banyo","bakim","giyinme","bagirsak","mesane","tuvalet","transfer","hareket","merdiven","not"],"rows":[["H-071","10","0","0","10","10","10","10","15","10","0",""],["H-072","10","0","0","0","10","10","0","10","0","0","?"],["H-073","10","0","0","10","10","10","10","15","10","10",""]]},"item_columns":{"stairs":"merdiven","mobility":"hareket","transfers":"transfer","toilet_use":"tuvalet","bladder":"mesane","bowels":"bagirsak","dressing":"giyinme","grooming":"bakim","bathing":"banyo","feeding":"yemek"},"total_column":"puan","level_column":"duzey"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","yemek","banyo","bakim","giyinme","bagirsak","mesane","tuvalet","transfer","hareket","merdiven","not","puan","duzey"],"rows":[["H-071","10","0","0","10","10","10","10","15","10","0","","75","moderate"],["H-072","10","0","0","0","10","10","0","10","0","0","?","40","severe"],["H-073","10","0","0","10","10","10","10","15","10","10","","85","moderate"]]}}}
```

Elle yol: H-071: 10+10+10+10+10+15+10 = 75 (banyo, bakım, merdiven 0) → 61–90 `moderate`. H-072: yemek 10, bağırsak 10, mesane 10, transfer 10 → 40 → 21–60 `severe`. H-073: H-071'e merdiven 10 eklenir → 85 → `moderate`.

Örnek 3 (satırsız tablo).

Girdi:

```json
{"table":{"columns":["hasta","yemek","banyo","bakim","giyinme","bagirsak","mesane","tuvalet","transfer","hareket","merdiven"],"rows":[]},"item_columns":{"feeding":"yemek","bathing":"banyo","grooming":"bakim","dressing":"giyinme","bowels":"bagirsak","bladder":"mesane","toilet_use":"tuvalet","transfers":"transfer","mobility":"hareket","stairs":"merdiven"},"total_column":"barthel_toplam","level_column":"bagimlilik"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["hasta","yemek","banyo","bakim","giyinme","bagirsak","mesane","tuvalet","transfer","hareket","merdiven","barthel_toplam","bagimlilik"],"rows":[]}}}
```

Örnek 4 (geçersiz): Örnek 1'de bir `banyo` hücresi `"10"` olursa (banyo en çok 5); bir `merdiven` hücresi `"15"` olursa; bir `yemek` hücresi `"2"` ya da `"7"` olursa (0–20 sürümü ya da 5'in katı değil); bir `transfer` hücresi `"15.0"`, `"015"`, `"+15"`, `" 15"` ya da `""` olursa; bir hücre JSON sayısı `10` olursa; `item_columns.feeding` `"Yemek"` olursa (tabloda yok); `item_columns.mobility` `"transfer"` olursa (iki madde aynı sütun); `total_column` `"hasta"` olursa; `total_column` = `level_column` olursa; `item_columns` içinde `stairs` yoksa; üst düzeye `"version":"0-20"` alanı eklenirse; Örnek 3'te `item_columns.bladder` `"idrar"` olursa (satırsız tabloda da sütun aranır) çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız satır başına Barthel toplamını ve bağımlılık düzeyini ekler. Okuma `csv-table-read`, birleştirme `table-join`, sıralama `table-sort-rows`, ek eşik işaretleme `table-threshold-flag`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer (069-10 Barthel bağımlılık indeksi: `csv-table-read` → `barthel-index` → `table-xlsx-write`).
