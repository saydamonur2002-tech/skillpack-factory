# timezone-convert 0.1.0 sözleşmesi

Görev: her satırdaki yerel zaman damgasını, istekte adı verilen kaynak saat diliminden hedef saat dilimine, bu sözleşmede sabit veri olarak yazılan yaz saati kurallarıyla çevirir ve sonucu (isteğe bağlı olarak hedefin UTC ofsetini de) yeni sütun olarak en sona ekler. Kaynak: IANA Time Zone Database (tz; kamu malı) dilim adları ve bugünkü kuralları; ABD kuralı için 109. Kongre'nin Energy Policy Act yasası §110 (15 U.S.C. §260a; ABD hükümeti metni, kamu malı); AB kuralı için 2000/84/EC sayılı Yönerge (AB resmî metni, serbestçe yeniden kullanılabilir); Birleşik Krallık'ın aynı tarihleri uygulayan yaz saati düzenlemesi; Türkiye'nin 2016'dan beri kalıcı +03:00 uygulaması; Japonya ve Birleşik Arap Emirlikleri'nde yaz saati uygulanmaması. Kurallar bugünkü hâliyle varsayılır, gelecekteki yasal değişiklikler yansımaz; atıf bellekten, doğrulanmadı. tz veritabanının dosya metni ve kod kopyalanmamıştır; kurallar aşağıda kendi sözlerimizle ve sayısal olgu olarak yazılmıştır.

Bu becerinin hiçbir çıktısı resmî uçuş saati, bilet, rezervasyon onayı ya da seyahat belgesi değildir; yalnız verilen zaman damgasına aşağıdaki sabit kural tablosunu uygular. Gerçek kalkış ve varış saatleri taşıyıcının ve havalimanının resmî duyurusundan doğrulanmalıdır.

Girdi: `{"table": ortak tablo, "time_column": ad, "source_zone": dilim adı, "target_zone": dilim adı, "ambiguous": "earlier" | "later", "output_column": ad, "offset_column": ad}`; `offset_column` isteğe bağlıdır, diğer altı alan zorunludur; başka alan yok. Kip alanı yoktur (standart §3): `ambiguous` bağımsız bir görev seçmez, aynı dönüşümün belirsiz saatlerdeki çözümleme kuralıdır. Kaynak ve hedef dilim istekte birer sabit addır; satır başına dilim sütunu kapsam dışıdır. Zincirde önceki adım csv-table-read, sonraki table-xlsx-write'tır.

## Kapsam (desteklenen dilimler)

Dilim adı şu sekiz metinden biriyle birebir eşit olmalıdır (harf duyarlı; kırpma ve Unicode normalleştirmesi yok): `UTC`, `Europe/Istanbul`, `Europe/London`, `Europe/Berlin`, `Europe/Paris`, `America/New_York`, `Asia/Tokyo`, `Asia/Dubai`. Başka her ad geçersizdir; tz takma adları da dahil (`Etc/UTC`, `GMT`, `Z`, `Turkey`, `Asia/Istanbul`, `US/Eastern`, `Europe/Kiev` gibi), küçük harfli yazım (`utc`, `europe/istanbul`), baştaki ya da sondaki boşluk (`"Europe/Istanbul "`), boş metin ve yalnız boşluktan oluşan metin. `source_zone` ile `target_zone` aynı olabilir (bkz. Hesap).

Geçerli yıl aralığı 2017–2099'dur: Türkiye'nin kalıcı +03:00 uygulaması 2016 sonbaharında başladığı için 2017, kuralların bugünkü hâlinin varsayıldığı üst sınır olarak 2099 seçilmiştir. Hem girdi zaman damgasının hem çevrilmiş sonucun (kendi yerel takvimlerinde) yılı 2017 ile 2099 arasında (iki uç dahil) olmalıdır; değilse bütün girdi geçersizdir.

## Kural verisi (sabit, beceri içinde taşınır)

Ofsetler tamsayı dakikadır (UTC'nin doğusu artı). Yaz saati aralığı [başlangıç, bitiş) UTC anı aralığıdır: başlangıç anı dahil yaz saatidir, bitiş anı dahil standart saattir.

| Dilim | Standart ofset | Yaz saati ofseti | Yaz saati başlangıcı (UTC anı) | Yaz saati bitişi (UTC anı) |
| --- | --- | --- | --- | --- |
| `UTC` | 0 | yok | — | — |
| `Europe/Istanbul` | +180 | yok | — | — |
| `Europe/London` | 0 | +60 | mart ayının son pazarı 01:00 UTC | ekim ayının son pazarı 01:00 UTC |
| `Europe/Berlin` | +60 | +120 | mart ayının son pazarı 01:00 UTC | ekim ayının son pazarı 01:00 UTC |
| `Europe/Paris` | +60 | +120 | mart ayının son pazarı 01:00 UTC | ekim ayının son pazarı 01:00 UTC |
| `America/New_York` | −300 | −240 | mart ayının ikinci pazarı 07:00 UTC (yerel standart 02:00) | kasım ayının ilk pazarı 06:00 UTC (yerel yaz saati 02:00) |
| `Asia/Tokyo` | +540 | yok | — | — |
| `Asia/Dubai` | +240 | yok | — | — |

- Gün adları proleptik Gregoryen takvimdedir. "Son pazar" ayın son pazar günü, "ikinci pazar" ayın ikinci pazar günü, "ilk pazar" ayın ilk pazar günüdür (ay 1'i pazarsa ilk pazar 1'idir).
- Bir u UTC anında dilimin ofseti off(Z, u): dilimde yaz saati yoksa standart ofset; varsa Y = u'nun UTC takvim yılı olmak üzere B_Y ≤ u < E_Y ise yaz saati ofseti, değilse standart ofset (B_Y, E_Y o yılın başlangıç ve bitiş anları). Formül her yıl için aynı biçimde uygulanır; ara UTC anının yılı 2016 ya da 2100 olabilir (ör. `2017-01-01 01:00` İstanbul), bu yalnız ofset bulmak içindir, yıl denetimi yerel zamanlara yapılır.
- Bu kurallardan çıkan yerel duvar saati olguları (2026 için; başka yıllarda aynı kural): Londra'da `2026-03-29 01:00`–`01:59` yoktur, `2026-10-25 01:00`–`01:59` iki kez yaşanır; Berlin ve Paris'te `2026-03-29 02:00`–`02:59` yoktur, `2026-10-25 02:00`–`02:59` iki kez yaşanır; New York'ta `2026-03-08 02:00`–`02:59` yoktur, `2026-11-01 01:00`–`01:59` iki kez yaşanır.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`Saat` ile `saat` farklıdır), kırpma ve Unicode normalleştirmesi yoktur. Boş ad (`""`) geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tabloda birebir varsa bulunur.
- `time_column` tabloda vardır. `output_column` tabloda yoktur. `offset_column` verilmişse boş olmayan bir JSON metnidir, tabloda yoktur ve `output_column`'dan farklıdır; `null` ya da metin dışı değer geçersizdir (alanı vermemek için alan hiç yazılmaz).
- Zaman hücresi tam olarak `YYYY-MM-DD HH:MM` biçimindedir (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$`, tarih ile saat arasında tek ASCII boşluk). Gün takvimde var olmalıdır (`2026-02-29` geçersiz, `2028-02-29` geçerli); saat 23'ü, dakika 59'u aşmaz; iki basamak her zaman yazılır (`24:00`, `09:60` geçersiz); yıl 2017–2099. Saniyeli yazım (`2026-07-14 09:00:00`), `T` ayracı (`2026-07-14T09:00`), ofset ya da dilim eki (`Z`, `+03:00`), başta/sonda boşluk, tek basamaklı alan (`2026-7-14 9:00`), boş hücre ve yalnız boşluklu hücre geçersizdir.
- Saniye kararı: girdi ve çıktı dakika çözünürlüğündedir; saniye kabul edilmez. Gerekçe: kapsamdaki bütün ofsetler ve geçiş anları tam dakikadır, saniye hiçbir hesabı değiştirmez; saniye taşımak yalnız biçim farkı üretirdi.
- `ambiguous` tam olarak `"earlier"` ya da `"later"` metnidir (harf duyarlı; `"Earlier"`, `"first"`, `"last"`, `null`, boolean geçersiz). Zorunludur; kaynak dilimde yaz saati olmasa da ve satır olmasa da verilir ve doğrulanır. Varsayılan değer yoktur, böylece belirsiz saat hiçbir zaman sessizce çözülmez.
- `source_zone`, `target_zone` ve `ambiguous` satır olmasa da doğrulanır.
- Adı geçmeyen sütunların hücreleri denetlenmez (yalnız "her hücre JSON metni" kuralı uygulanır; boş olabilir) ve aynen taşınır.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur. Aynı zaman damgası ya da birebir aynı satır birden çok kez gelirse her biri ayrı çevrilir (yinelenen satır hata değildir).
- Bu beceride ondalık hücre ve sayısal sonuç yoktur; ondalık metin deseni (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) ve 32 tam basamak sınırı uygulanmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.

## Hesap

Bütün hesap tamsayı dakikayla yapılır; kayan nokta, kesir ya da ondalık yoktur.

1. Yerel zaman L = (tarih, saat, dakika) tek bir tamsayıya çevrilir: m(L) = gün_sırası(tarih) × 1440 + saat × 60 + dakika; gün_sırası proleptik Gregoryen gün sayısıdır (ör. `datetime.date.toordinal()`; başlangıç noktası sonucu değiştirmez). UTC anları aynı ölçekte tutulur.
2. Kaynak dilim S için aday UTC anları: dilimdeki her olası ofset o (standart ve, varsa, yaz saati) için u = m(L) − o; yalnız off(S, u) = o olan adaylar tutulur.
   - Tek aday: o an kullanılır.
   - Aday yok (ileri geçişte var olmayan saat, "boşluk"): bütün girdi geçersizdir.
   - İki aday (geri geçişte iki kez yaşanan saat, "belirsizlik"): `ambiguous` `"earlier"` ise küçük u (ilk yaşanış, yaz saati ofseti), `"later"` ise büyük u (ikinci yaşanış, standart ofset) kullanılır.
3. Hedef dilim T için o' = off(T, u); sonuç yerel zaman m' = u + o' tamsayısından geri çevrilir (gün = m' div 1440, kalan dakika saat ve dakikaya bölünür; ör. `datetime.date.fromordinal()`). Hedef tarafta boşluk ya da belirsizlik olmaz: her UTC anının tek yerel karşılığı vardır.
4. Sonucun yılı 2017–2099 dışındaysa bütün girdi geçersizdir.

Kararlar ve gerekçeleri:
- Boşluk geçersizdir: var olmayan bir yerel saat ya veri hatasıdır ya da yanlış dilim seçilmiştir. Saati bir saat ileri ya da geri kaydırmak, kullanıcıya hiç verilmemiş bir saati doğru gibi gösterir ve yanlış transfer ya da buluşma saatine yol açabilir; beceri tahmin yapmaz, kullanıcı satırı düzeltir.
- Belirsizlik istekle çözülür: iki an da gerçektir ve veri ikisinden hangisinin kastedildiğini söylemez. Bütün tabloyu geçersiz saymak, geri geçiş gecesine düşen her geçerli kaydı reddederdi; bu yüzden istekte zorunlu, varsayılansız bir çözümleme kuralı (`earlier`/`later`) alınır. Bu kural istek başınadır; satır başına çözümleme kapsam dışıdır.
- `source_zone` = `target_zone` serbesttir: geçerli saat aynen yazılır (biçimi zaten tek olduğundan metin değişmez), ofset sütunu `ambiguous` kuralıyla seçilen anın ofsetini gösterir; boşluk yine geçersizdir.

Belirlenimlilik kararı: Python `zoneinfo`, `datetime` saat dilimi nesneleri (`tzinfo`, `astimezone`, `timezone`), sistem tzdata'sı, `tzdata` paketi, `time.localtime`/`time.mktime`, `TZ` ya da başka ortam değişkeni ve gerçek saat KULLANILMAZ; bunlar makineye ve sürüme göre farklı sonuç verir. Kurallar yalnız bu sözleşmedeki sabit tablodan gelir. Pazar günü bulmak ve gün sırası çevirmek için saat dilimi içermeyen takvim işlevleri (`datetime.date`, `toordinal`, `fromordinal`, `weekday`) kullanılabilir. Aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynen ve aynı sırada (zaman sütunu dahil, hücreleri değiştirilmeden), ardından `output_column`, ardından verilmişse `offset_column`. Satır sayısı ve sırası değişmez.
- `output_column`: çevrilmiş yerel zaman, girdiyle aynı biçimde `YYYY-MM-DD HH:MM`, bütün alanlar sıfır dolgulu.
- `offset_column`: hedef dilimin o andaki UTC ofseti, `+HH:MM` ya da `-HH:MM` (işaret her zaman yazılır; sıfır ofset `+00:00`, `-00:00` yazılmaz). Örnek değerler: `+00:00`, `+01:00`, `+02:00`, `+03:00`, `+04:00`, `+09:00`, `-04:00`.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş dizidir; dilim adları, `ambiguous`, sütun varlığı ve ad çakışmaları yine denetlenir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Kapsam dışı

Listede olmayan dilimler ve takma adlar, 2017 öncesi tarihsel kurallar ve gelecekteki yasal değişiklikler, satır başına kaynak ya da hedef dilim, saniye ve saniye altı, girdide ofsetli zaman (`+03:00`, `Z`), ISO 8601 `T` biçimi, Unix zaman damgası, uçuş süresi ya da iki saat arası fark hesabı, dilimin havalimanı ya da şehir adından tahmini, saat biçimini 12 saatlik yazıma çevirme ve sıralama bu becerinin işi değildir (sıralama için table-sort-rows).

## Elle hesaplanmış örnekler

Örnek 1 (sabit ofsetler: İstanbul → Tokyo; yıl değişimi; AB geçiş gecesi İstanbul'u etkilemez). İstek: `{"table":{"columns":["kod","yerel"],"rows":[["UC-11","2026-07-14 09:00"],["UC-12","2026-12-31 22:30"],["UC-13","2026-03-29 02:30"]]},"time_column":"yerel","source_zone":"Europe/Istanbul","target_zone":"Asia/Tokyo","ambiguous":"earlier","output_column":"tokyo","offset_column":"tokyo_ofset"}`

| kod | yerel (İstanbul, +180) | UTC | Tokyo (+540) |
| --- | --- | --- | --- |
| UC-11 | 2026-07-14 09:00 | 2026-07-14 06:00 | 2026-07-14 15:00 |
| UC-12 | 2026-12-31 22:30 | 2026-12-31 19:30 | 2027-01-01 04:30 |
| UC-13 | 2026-03-29 02:30 | 2026-03-28 23:30 | 2026-03-29 08:30 |

UC-13: Avrupa'da boşluk olan saat İstanbul'da yaz saati olmadığı için geçerlidir. Fark her satırda +6 saattir.

```json
{"ok":true,"result":{"table":{"columns":["kod","yerel","tokyo","tokyo_ofset"],"rows":[
["UC-11","2026-07-14 09:00","2026-07-14 15:00","+09:00"],
["UC-12","2026-12-31 22:30","2027-01-01 04:30","+09:00"],
["UC-13","2026-03-29 02:30","2026-03-29 08:30","+09:00"]]}}}
```

Örnek 2 (AB yaz saati sınırının hemen öncesi ve sonrası, hedef tarafta: İstanbul → Berlin). 2026'da mart ayının son pazarı 29, ekim ayının son pazarı 25'tir; iki geçiş de 01:00 UTC'dedir. İstek: `{"table":{"columns":["kod","yerel"],"rows":[["UC-21","2026-03-29 03:59"],["UC-22","2026-03-29 04:00"],["UC-23","2026-10-25 03:59"],["UC-24","2026-10-25 04:00"]]},"time_column":"yerel","source_zone":"Europe/Istanbul","target_zone":"Europe/Berlin","ambiguous":"later","output_column":"berlin","offset_column":"berlin_ofset"}`

| kod | yerel (İstanbul) | UTC anı geçişe göre | Berlin ofseti | Berlin |
| --- | --- | --- | --- | --- |
| UC-21 | 2026-03-29 03:59 | 01:00 UTC'den 1 dk önce | +60 | 2026-03-29 01:59 |
| UC-22 | 2026-03-29 04:00 | tam 01:00 UTC (başlangıç dahil) | +120 | 2026-03-29 03:00 |
| UC-23 | 2026-10-25 03:59 | 01:00 UTC'den 1 dk önce | +120 | 2026-10-25 02:59 |
| UC-24 | 2026-10-25 04:00 | tam 01:00 UTC (bitiş anı standart) | +60 | 2026-10-25 02:00 |

Bir dakikalık fark Berlin'de martta 01:59'dan 03:00'e atlar, ekimde 02:59'dan 02:00'ye döner. Kaynak İstanbul olduğu için `ambiguous` sonucu etkilemez.

```json
{"ok":true,"result":{"table":{"columns":["kod","yerel","berlin","berlin_ofset"],"rows":[
["UC-21","2026-03-29 03:59","2026-03-29 01:59","+01:00"],
["UC-22","2026-03-29 04:00","2026-03-29 03:00","+02:00"],
["UC-23","2026-10-25 03:59","2026-10-25 02:59","+02:00"],
["UC-24","2026-10-25 04:00","2026-10-25 02:00","+01:00"]]}}}
```

Örnek 3 (aynı sınır kaynak tarafta: Paris → İstanbul, ofset sütunu yok). İstek: `{"table":{"columns":["kod","yerel"],"rows":[["UC-25","2026-03-29 01:59"],["UC-26","2026-03-29 03:00"]]},"time_column":"yerel","source_zone":"Europe/Paris","target_zone":"Europe/Istanbul","ambiguous":"earlier","output_column":"istanbul"}`

- UC-25: adaylar u = L − 60 (off = +60 ✓, geçişten 1 dk önce) ve u = L − 120 (geçişten önce, off = +60 ≠ +120 ✗); tek aday → İstanbul = u + 180 → `2026-03-29 03:59`.
- UC-26: u = L − 60 (tam 02:00 UTC, yaz saati, off = +120 ≠ +60 ✗) ve u = L − 120 (tam 01:00 UTC, off = +120 ✓) → İstanbul `2026-03-29 04:00`.

```json
{"ok":true,"result":{"table":{"columns":["kod","yerel","istanbul"],"rows":[
["UC-25","2026-03-29 01:59","2026-03-29 03:59"],
["UC-26","2026-03-29 03:00","2026-03-29 04:00"]]}}}
```

Örnek 4 (ABD ileri geçişinde var olmayan saat: New York → İstanbul). 2026'da mart ayının ikinci pazarı 8'idir; geçiş 07:00 UTC'dedir (yerel 02:00 → 03:00).

İstek A: `{"table":{"columns":["kod","yerel"],"rows":[["UC-31","2026-03-08 01:59"],["UC-32","2026-03-08 03:00"]]},"time_column":"yerel","source_zone":"America/New_York","target_zone":"Europe/Istanbul","ambiguous":"earlier","output_column":"istanbul"}`

- UC-31: u = L + 300 = `2026-03-08 06:59` UTC (geçişten önce, off = −300 ✓); u = L + 240 (off = −300 ≠ −240 ✗) → İstanbul `2026-03-08 09:59`.
- UC-32: u = L + 300 (`2026-03-08 08:00` UTC, yaz saati ✗); u = L + 240 = `2026-03-08 07:00` UTC (başlangıç dahil, off = −240 ✓) → İstanbul `2026-03-08 10:00`.

```json
{"ok":true,"result":{"table":{"columns":["kod","yerel","istanbul"],"rows":[
["UC-31","2026-03-08 01:59","2026-03-08 09:59"],
["UC-32","2026-03-08 03:00","2026-03-08 10:00"]]}}}
```

İstek B: İstek A'ya `["UC-33","2026-03-08 02:30"]` satırı eklenir. Adaylar: u = L + 300 = 07:30 UTC (geçişten sonra, off = −240 ≠ −300 ✗); u = L + 240 = 06:30 UTC (geçişten önce, off = −300 ≠ −240 ✗). Aday yok → bütün girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2 (UC-31 ve UC-32 de yazılmaz; `ambiguous` boşluğu çözmez).

Örnek 5 (geri geçişte belirsiz saat: Londra → Berlin). 2026-10-25'te Londra'da 01:00–01:59 iki kez yaşanır. İstek: `{"table":{"columns":["kod","yerel"],"rows":[["UC-41","2026-10-25 00:40"],["UC-42","2026-10-25 01:30"],["UC-43","2026-10-25 02:10"]]},"time_column":"yerel","source_zone":"Europe/London","target_zone":"Europe/Berlin","ambiguous":"earlier","output_column":"berlin","offset_column":"berlin_ofset"}`

| kod | aday u = L − 60 (yaz) | aday u = L − 0 (standart) | seçilen | Berlin |
| --- | --- | --- | --- | --- |
| UC-41 | 2026-10-24 23:40 UTC ✓ | 00:40 UTC, geçişten önce ✗ | tek aday | +120 → 2026-10-25 01:40 |
| UC-42 | 00:30 UTC ✓ | 01:30 UTC ✓ | `earlier`: 00:30 UTC | +120 → 2026-10-25 02:30 |
| UC-43 | 01:10 UTC, geçişten sonra ✗ | 02:10 UTC ✓ | tek aday | +60 → 2026-10-25 03:10 |

```json
{"ok":true,"result":{"table":{"columns":["kod","yerel","berlin","berlin_ofset"],"rows":[
["UC-41","2026-10-25 00:40","2026-10-25 01:40","+02:00"],
["UC-42","2026-10-25 01:30","2026-10-25 02:30","+02:00"],
["UC-43","2026-10-25 02:10","2026-10-25 03:10","+01:00"]]}}}
```

Aynı istek `"ambiguous":"later"` ile: UC-42 için 01:30 UTC seçilir, Berlin'de standart saattir (+60) → yine `2026-10-25 02:30` ama ofset `+01:00`; UC-41 ve UC-43 değişmez.

```json
{"ok":true,"result":{"table":{"columns":["kod","yerel","berlin","berlin_ofset"],"rows":[
["UC-41","2026-10-25 00:40","2026-10-25 01:40","+02:00"],
["UC-42","2026-10-25 01:30","2026-10-25 02:30","+01:00"],
["UC-43","2026-10-25 02:10","2026-10-25 03:10","+01:00"]]}}}
```

Örnek 6 (geriye gün ve yıl değiştiren çevirme: Tokyo → New York, ofset sütunu yok). İstek: `{"table":{"columns":["kod","yerel","not"],"rows":[["UC-61","2027-01-01 08:30",""],["UC-62","2026-07-01 07:30","x"]]},"time_column":"yerel","source_zone":"Asia/Tokyo","target_zone":"America/New_York","ambiguous":"later","output_column":"new_york"}`

- UC-61: u = L − 540 = `2026-12-31 23:30` UTC; aralık yaz saati dışında, New York standart saatte (−300 dakika) → `2026-12-31 18:30` (yıl 2027'den 2026'ya döner).
- UC-62: u = `2026-06-30 22:30` UTC; yaz saati (−240) → `2026-06-30 18:30` (gün geri döner).
- `not` sütunu adı geçmediği için denetlenmez; boş hücre aynen taşınır.

```json
{"ok":true,"result":{"table":{"columns":["kod","yerel","not","new_york"],"rows":[
["UC-61","2027-01-01 08:30","","2026-12-31 18:30"],
["UC-62","2026-07-01 07:30","x","2026-06-30 18:30"]]}}}
```

Örnek 7 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["kod","yerel","tokyo","tokyo_ofset"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `target_zone` `"Asia/Seoul"` ya da `ambiguous` eksikse INVALID_INPUT verir.

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2):
- Yıl aralığı: İstanbul → Tokyo `2099-12-31 22:30` (sonuç `2100-01-01 04:30`); İstanbul → UTC `2017-01-01 01:00` (sonuç `2016-12-31 22:00`); girdi `2016-12-31 23:00`.
- Zaman hücresi: `"2026-07-14 09:00:00"`, `"2026-07-14T09:00"`, `"2026-02-29 10:00"`, `"2026-07-14 24:00"`, `" 2026-07-14 09:00"`, `"2026-07-14 09:00+03:00"`, `""`.
- Dilim: `"utc"`, `"Etc/UTC"`, `"Turkey"`, `"Europe/Istanbul "`, `"Asia/Seoul"`, `""`.
- `ambiguous`: eksik, `"first"`, `"Later"`, `null`, `true`.
- Adlar: `time_column` tabloda yok; `output_column` tabloda zaten var; `offset_column` ile `output_column` aynı; `offset_column` `null` ya da `""`.
- Fazladan alan (ör. `"mode":"auto"` ya da `"seconds":true`); bir hücre JSON sayısı.
