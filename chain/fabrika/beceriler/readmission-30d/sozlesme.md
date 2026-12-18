# readmission-30d 0.1.0 sözleşmesi

Görev: her yatış satırında, aynı hastanın yatış tarihine göre bir önceki yatışının taburcu tarihinden bu yatışa geçen takvim günü farkını hesaplar ve fark 0 ile `window_days` arasındaysa (iki uç dahil) yatışı yeniden yatış olarak işaretler; işareti ve gün farkını iki yeni sütun olarak en sona ekler. Kaynak: ABD federal sağlık yayınlarında (AHRQ HCUP istatistik özetleri ve CMS yeniden yatış ölçü açıklamaları; ABD hükümeti eseri, kamu malı) kullanılan genel "tüm nedenli yeniden yatış" kavramı: bir taburcudan sonraki belirli gün penceresi içinde başlayan yeni yatış. Tanım bu sözleşmenin kendi sözleriyledir; bu belgelerin metni, dışlama listeleri, risk ayarı ve ölçü tabloları alınmamıştır. Kod alınmamıştır.

Girdi: `{"table": ortak tablo, "patient_column": ad, "admit_column": ad, "discharge_column": ad, "window_days": tam sayı, "readmit_column": ad, "days_since_column": ad}`; yedi alan zorunludur (varsayılan yoktur); başka alan yok.

## Kapsam

- Yalnız tarih aritmetiğiyle "önceki taburcudan sonra pencere içinde başlayan yatış" işareti konur. Planlı ve plansız yeniden yatış ayrımı, servisler ya da hastaneler arası transfer, ölüm, taburcu şekli, tanı ya da işlem ilişkisi (aynı ya da ilişkili neden), dışlama kuralları, yaş ve risk ayarı kapsam dışıdır.
- Bu beceri resmî bir kalite ölçüsünün (ör. bir ödeme programının yeniden yatış ölçüsünün) uygulaması değildir; tıbbi tanı, klinik karar, resmî kodlama denetimi ya da geri ödeme hesabı değildir. Oran hesabı (yeniden yatış sayısı / yatış sayısı) zincirdeki başka becerilerin işidir (ör. table-group-count, table-column-divide).
- Beceri adındaki 30 yalnız tipik kullanımı gösterir; pencere her istekte `window_days` ile açıkça verilir.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. `columns` en az bir öğeli; adlar boş olmayan (`""` geçersiz), birebir eşitlikle birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler, adı geçmeyen sütunlarda da, JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne hücre geçersizdir).
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz. Yalnız boşluktan oluşan sütun adı (ör. `" "`) boş sayılmaz ve sıradan bir ad gibi birebir eşleşir.
- `patient_column`, `admit_column`, `discharge_column` tabloda bulunur ve üçü birbirinden farklıdır. `readmit_column` ve `days_since_column` tabloda bulunmaz (üzerine yazılmaz) ve birbirinden farklıdır.
- `window_days`: JSON tam sayısı, 1 ≤ `window_days` ≤ 365. `30.0`, `"30"`, `true`, `null`, `0`, `366` ve negatif değer geçersizdir. Satır olmasa da doğrulanır.
- Bir satır = bir yatış (yatış epizodu).
- Hasta kimliği hücresi boş olmayan metindir; `""` ya da yalnız boşluk karakterlerinden (Python `str.isspace()` anlamında) oluşan hücre girdiyi geçersiz yapar. Kimlikler birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlıdır ve kırpma yapılmaz (`H-012`, `h-012` ve `H-012 ` üç ayrı hastadır).
- Yatış ve taburcu hücreleri `YYYY-MM-DD` biçiminde tarihtir: desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` (ASCII rakam), takvimde var olan gün (proleptik Gregoryen; `2025-02-29` geçersiz, `2024-02-29` geçerli), aralık `0001-01-01`–`9999-12-31`. Boş hücre, saat kısmı (`2026-01-10T08:00`), baştaki/sondaki boşluk, başka ayraç (`2026/01/10`) ya da başka biçim geçersizdir. Saat ve saat dilimi yoktur; yalnız takvim günü kullanılır.
- Her satırda taburcu ≥ yatış (aynı gün yatıp çıkma geçerlidir); taburcu < yatış geçersizdir.
- Aynı hastanın aynı yatış tarihli iki ya da daha çok satırı varsa girdi geçersizdir (hangisinin "önceki" olduğu tarihten belirlenemez; satır sırasına bağlamak sonucu dosya düzenine bağlı kılar). Farklı hastaların aynı tarihli yatışları serbesttir.
- Çakışan yatış geçersizdir: bir yatışın tarihi, aynı hastanın bir önceki yatışının (aşağıdaki tanım) taburcu tarihinden önceyse (gün farkı < 0) girdi geçersizdir. Gerekçe: önceki yatış bitmeden başlayan yatış ya transferdir ya kayıt hatasıdır; ikisi de kapsam dışıdır; ayrı bir üçüncü işaret `"true"`/`"false"` sütununun zincirde ikili kullanımını bozar ve negatif gün farkı yazılmaz.
- Adı geçmeyen sütunların hücreleri (boş dahil, herhangi bir metin) denetlenmez ve aynen kopyalanır.
- Kurala uymayan tek bir hücre ya da tek bir satır çifti bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Hesap

- Hastanın yatışları yatış tarihine göre değerlendirilir; satırların tablodaki sırası bu değerlendirmeyi etkilemez ve aynı hastanın satırları bitişik olmak zorunda değildir.
- Bir satırın **önceki yatışı**: aynı hasta kimliğine sahip satırlardan yatış tarihi bu satırın yatış tarihinden kesin küçük olanlar içinde yatış tarihi en büyük olanı. Böyle bir satır yoksa bu satır hastanın **ilk yatışı**dır. (Aynı tarih yasak olduğundan önceki yatış her zaman tektir.) Her yatış, kendisi yeniden yatış olsa da olmasa da, sonraki yatış için önceki yatıştır; karşılaştırma yalnız hemen önceki yatışla yapılır, daha eski yatışlarla yapılmaz.
- Gün farkı d = bu satırın yatış tarihinin gün sırası − önceki yatışın taburcu tarihinin gün sırası (takvim günü; taburcu günü 0. gündür). Örnek: taburcu `2026-01-14`, yatış `2026-02-13` → d = 30.
- d < 0 → girdi geçersiz (çakışan yatış, yukarıda).
- 0 ≤ d ≤ `window_days` → yeniden yatış: `readmit_column` = `"true"`. Aynı gün taburcu ve yeni yatış (d = 0) dahildir; d = `window_days` dahildir.
- d > `window_days` → `readmit_column` = `"false"`.
- İlk yatış → `readmit_column` = `"false"`, `days_since_column` = `""`.
- `days_since_column`: ilk yatış dışındaki her satırda d, işaretsiz ondalıksız tam sayı metni olarak, baştaki sıfır olmadan yazılır (`0`, `7`, `30`, `54`); işaret `"false"` olsa da yazılır. d en çok `0001-01-01` ile `9999-12-31` arasındaki gün sayısı olabilir (en çok yedi basamak); 32 tam basamak sınırına hiçbir zaman ulaşmaz. `-0` ve negatif değer oluşmaz.
- Hesap tam sayı gün sırasıyla (ör. proleptik Gregoryen gün numarası) yapılır; kayan nokta, saat, saat dilimi ve yerel ayar kullanılmaz; yuvarlama yoktur. Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları kendi sırasıyla, ardından `readmit_column`, sonra `days_since_column`. Girdi hücreleri değiştirilmez.
- Satır sayısı ve sırası girdiyle aynıdır; satırlar yatış tarihine göre sıralanmaz, eklenmez, silinmez, birleştirilmez. (Tarih sırasıyla görmek gerekirse table-sort-rows ayrı adımdır.)
- `readmit_column` değerleri küçük harfli sabit metinlerdir: `"true"`, `"false"`.
- Satırsız tablo (`rows` `[]`): yalnız iki sütun adı eklenir, `rows` boş kalır; sütun varlığı, ad çakışmaları ve `window_days` yine denetlenir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur.

## Elle hesaplanmış örnekler

Hasta kimlikleri ve tarihler uydurmadır; gerçek hasta verisi değildir.

Örnek 1 (`window_days` 30; satırlar tarih sırasında değil):

Girdi:

```json
{"table":{"columns":["yatis","hasta","giris","cikis"],"rows":[["Y1","H-012","2026-03-02","2026-03-09"],["Y2","H-013","2026-01-20","2026-01-22"],["Y3","H-012","2026-01-10","2026-01-14"],["Y4","H-012","2026-02-13","2026-02-20"],["Y5","H-013","2026-02-22","2026-02-24"],["Y6","H-014","2026-03-10","2026-03-10"],["Y7","H-012","2026-04-09","2026-04-11"],["Y8","H-013","2026-01-22","2026-01-27"]]},"patient_column":"hasta","admit_column":"giris","discharge_column":"cikis","window_days":30,"readmit_column":"yeniden","days_since_column":"gun"}
```

Elle değerlendirme (2026 artık yıl değildir; ocak 31, şubat 28, mart 31 gün):

- H-012, yatış tarihine göre: Y3 (01-10 → 01-14), Y4 (02-13 → 02-20), Y1 (03-02 → 03-09), Y7 (04-09 → 04-11).
  - Y3 ilk yatış → `false`, `""`.
  - Y4: önceki Y3, 01-14'ten 02-13'e: 17 (ocak sonuna) + 13 = 30 → 30 ≤ 30 → `true`, `30` (pencere üst ucu dahil).
  - Y1: önceki Y4, 02-20'den 03-02'ye: 8 (şubat sonuna) + 2 = 10 → `true`, `10`.
  - Y7: önceki Y1, 03-09'dan 04-09'a: 22 (mart sonuna) + 9 = 31 → 31 > 30 → `false`, `31`.
- H-013: Y2 (01-20 → 01-22), Y8 (01-22 → 01-27), Y5 (02-22 → 02-24).
  - Y2 ilk → `false`, `""`.
  - Y8: önceki Y2, taburcu 01-22, yatış 01-22 → 0 → `true`, `0` (aynı gün dahil).
  - Y5: önceki Y8, 01-27'den 02-22'ye: 4 + 22 = 26 → `true`, `26`.
- H-014: Y6 tek ve aynı gün yatış-taburcu → ilk → `false`, `""`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["yatis","hasta","giris","cikis","yeniden","gun"],"rows":[["Y1","H-012","2026-03-02","2026-03-09","true","10"],["Y2","H-013","2026-01-20","2026-01-22","false",""],["Y3","H-012","2026-01-10","2026-01-14","false",""],["Y4","H-012","2026-02-13","2026-02-20","true","30"],["Y5","H-013","2026-02-22","2026-02-24","true","26"],["Y6","H-014","2026-03-10","2026-03-10","false",""],["Y7","H-012","2026-04-09","2026-04-11","false","31"],["Y8","H-013","2026-01-22","2026-01-27","true","0"]]}}}
```

Örnek 2 (`window_days` 7; yıl geçişi, artık gün, harf duyarlı kimlik, hasta sütunu ortada):

Girdi:

```json
{"table":{"columns":["giris","hasta","cikis","servis"],"rows":[["2023-12-28","H-021","2024-01-02","A"],["2024-01-09","H-021","2024-01-09",""],["2024-01-03","h-021","2024-01-04","B"],["2024-02-26","H-022","2024-02-27","A"],["2024-03-04","H-022","2024-03-04","A"],["2024-03-03","H-021","2024-03-06","C"],["2024-03-12","H-022","2024-03-13",""]]},"patient_column":"hasta","admit_column":"giris","discharge_column":"cikis","window_days":7,"readmit_column":"r7","days_since_column":"fark"}
```

Elle değerlendirme (2024 artık yıldır; şubat 29 gün):

- `H-021`: 1. satır (2023-12-28 → 2024-01-02), 2. satır (2024-01-09 → 2024-01-09), 6. satır (2024-03-03 → 2024-03-06).
  - 1. satır ilk → `false`, `""` (yıl geçen yatış tek yatıştır).
  - 2. satır: 01-02'den 01-09'a 7 → 7 ≤ 7 → `true`, `7`.
  - 6. satır: önceki 2. satır, 01-09'dan 03-03'e: 22 (ocak sonuna) + 29 (şubat) + 3 = 54 → `false`, `54`.
- `h-021` (küçük harf, ayrı hasta): 3. satır ilk → `false`, `""`. Tarihi `H-021`'in 1. yatışıyla çakışsa da başka hastadır.
- `H-022`: 4. satır (02-26 → 02-27), 5. satır (03-04 → 03-04), 7. satır (03-12 → 03-13).
  - 4. satır ilk → `false`, `""`.
  - 5. satır: 02-27'den 03-04'e: 2 (şubat 29'a) + 4 = 6 → `true`, `6` (artık yıl olmasaydı 5 olurdu).
  - 7. satır: önceki 5. satır, 03-04'ten 03-12'ye 8 → 8 > 7 → `false`, `8`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["giris","hasta","cikis","servis","r7","fark"],"rows":[["2023-12-28","H-021","2024-01-02","A","false",""],["2024-01-09","H-021","2024-01-09","","true","7"],["2024-01-03","h-021","2024-01-04","B","false",""],["2024-02-26","H-022","2024-02-27","A","false",""],["2024-03-04","H-022","2024-03-04","A","true","6"],["2024-03-03","H-021","2024-03-06","C","false","54"],["2024-03-12","H-022","2024-03-13","","false","8"]]}}}
```

Örnek 3 (satırsız tablo):

Girdi: `{"table":{"columns":["hasta","giris","cikis"],"rows":[]},"patient_column":"hasta","admit_column":"giris","discharge_column":"cikis","window_days":30,"readmit_column":"yeniden","days_since_column":"gun"}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["hasta","giris","cikis","yeniden","gun"],"rows":[]}}}`

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):

- Çakışan yatış: `H-012` için `2026-01-10` → `2026-01-20` ve `2026-01-15` → `2026-01-16` (ikinci yatış, önceki taburcudan 5 gün önce başlar; d = −5).
- Aynı hastanın aynı yatış tarihli iki satırı: `H-012`, `2026-01-10` → `2026-01-12` ve `H-012`, `2026-01-10` → `2026-01-14` (taburcu tarihleri farklı olsa da).
- Taburcu yatıştan önce: `2026-01-14` → `2026-01-10`.
- Takvimde olmayan gün `2026-02-30`; `2026-1-10`; `2026-01-10 ` (sondaki boşluk); boş tarih hücresi.
- Hasta kimliği `""` ya da `" "`.
- `window_days` `0`, `366`, `-30`, `30.0`, `"30"`, `true` ya da alan eksik.
- `patient_column` tabloda yok ya da harf farkıyla yazılmış (`"Hasta"`); `admit_column` ile `discharge_column` aynı ad; `readmit_column` tabloda zaten var; `readmit_column` ile `days_since_column` aynı ad.
- Herhangi bir sütunda JSON sayısı ya da `null` hücre; satır başlıktan kısa ya da uzun; fazladan alan (ör. `"planned_column":"p"`).
