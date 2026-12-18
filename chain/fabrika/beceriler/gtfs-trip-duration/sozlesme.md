# gtfs-trip-duration 0.1.0 sözleşmesi

Görev: GTFS stop_times biçimine benzer bir tablodan (her satır bir sefer-durak) her sefer için ilk kalkışı, son varışı, dakika cinsinden seyir süresini ve durak sayısını hesaplayıp sefer başına bir satırlık yeni tablo döndürür. Kaynak: kamuya açık GTFS Schedule başvuru belirtimi (gtfs.org, Apache-2.0 lisanslı); `trip_id`, `stop_sequence`, `arrival_time`, `departure_time` alan adları ve zamanın hizmet gününe göre saat:dakika:saniye yazımı bu belirtime atıfla kullanılır, belirtimden metin kopyalanmaz. Süre = son varış − ilk kalkış.

Girdi: `{"table": ortak tablo, "trip_column": ad, "sequence_column": ad, "arrival_column": ad, "departure_column": ad, "first_departure_column": ad, "last_arrival_column": ad, "duration_column": ad, "stops_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunlu; başka alan yok.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, `true`/`false` geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır, kırpma yapılmaz. İstekteki her ad alanı boş olmayan JSON metnidir; yalnız boşluktan oluşan ad boş sayılmaz, birebir kullanılır.
- Dört girdi sütunu (`trip_column`, `sequence_column`, `arrival_column`, `departure_column`) tabloda vardır ve birbirinden farklıdır. Adı geçmeyen sütunlar (ör. `stop_id`) denetlenmez ve çıktıya alınmaz.
- Çıkış yeni tablodur: sütunları `trip_column`, `first_departure_column`, `last_arrival_column`, `duration_column`, `stops_column` sırasıyladır; bu beş ad birbirinden farklı olmalıdır. Yeni adların girdi tablosunda bulunması sorun değildir.
- Sefer hücresi boş (`""`) ya da yalnız boşluktan (`str.strip()` sonrası boş) olamaz. Seferler birebir dizgi eşitliğiyle gruplanır (harf duyarlı, kırpma yok: `"T1"`, `"t1"` ve `" T1"` üç ayrı seferdir). Girdi satırlarının seferlere göre bitişik ya da sıralı olması gerekmez.
- Sıra hücresi `^[0-9]{1,32}$` desenine uyan negatif olmayan tam sayı metnidir; değeri sayısal alınır (`"01"` ile `"1"` aynı sıradır). Aynı seferde sayısal değerce aynı sıra numarası iki kez geçerse girdi geçersizdir. Sıra numaralarının ardışık olması gerekmez.
- Zaman hücresi ya tam olarak boş metin `""` ya da `H:MM:SS` / `HH:MM:SS` biçimidir: saat bir ya da iki ASCII rakam ve 0–47, dakika ve saniye iki rakam ve 00–59 (`"7:05:00"`, `"07:05:00"`, `"25:10:00"` geçerli; `"48:00:00"`, `"7:5:00"`, `"007:05:00"`, `"07:05"`, `" 07:05:00"`, `" "` geçersiz). GTFS'te zaman hizmet gününün başlangıcına göre sayılır; gece yarısını geçen seferler için 24 ve üstü saat olağandır. Zamanın saniye değeri = saat × 3600 + dakika × 60 + saniye.
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.

Hesap (sefer başına; kesin, Fraction; kayan nokta yok):

- Seferin satırları sıra numarasına göre sayısal artan dizilir (metin sırası değil: `5`, `7`, `10`). Bir seferin en az 2 satırı olmalıdır; tek satırlı sefer geçersizdir.
- Uç satırlar: ilk kalkış = en küçük sıradaki satırın kalkışı, boşsa aynı satırın varışı; son varış = en büyük sıradaki satırın varışı, boşsa aynı satırın kalkışı. Uç satırda iki zaman da boşsa girdi geçersizdir.
- Ara satırlarda boş zaman serbesttir (GTFS'te ara durak zamanı boş bırakılabilir) ve hesaba girmez.
- Sıralama denetimi: seferin dolu zamanları sıra numarası düzeninde, her satırda önce varış sonra kalkış olmak üzere art arda dizilir; bu dizi azalmamalıdır (eşitlik serbest). Bir satırda varış > kalkış ya da bir satırın herhangi bir dolu zamanı önceki satırların dolu zamanlarından küçükse girdi geçersizdir. Bu kural sağlanınca süre negatif olamaz; 0 olabilir.
- Süre (dakika) = (son varış − ilk kalkış) saniye / 60, kesin; `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: 90 s, `decimals` 0 → `2`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz).
- İlk kalkış ve son varış iki basamaklı saatle `HH:MM:SS` olarak yazılır (`"8:00:00"` → `"08:00:00"`; `"24:20:00"` aynen).
- Durak sayısı = seferin satır sayısı, ondalıksız tam sayı metni.

Çıkış: sefer başına bir satır; seferler girdi tablosunda ilk görüldükleri satır sırasıyla. Satırsız tablo: beş sütunlu satırsız sonuç.

Kapsam dışı: saat dilimi ve yaz saati, `calendar.txt`/`calendar_dates.txt` (hangi gün çalıştığı), `frequencies.txt`, blok ve aktarma bağlantıları, `timepoint` ve gerçek zamanlı (GTFS Realtime) veri. Beceri hizmet günü içi zaman farkını hesaplar; işletme onayı, güvenlik kararı ya da hukuki görüş vermez.

Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Örnek 1 (`decimals` 2; sırasız satırlar, boş ara zaman, 24 üstü saat)

Girdi:

```json
{"table":{"columns":["trip_id","arrival_time","departure_time","stop_id","stop_sequence"],"rows":[["T1","08:10:00","08:12:00","B","2"],["T1","","8:00:00","A","1"],["T2","23:50:00","23:55:00","X","5"],["T1","08:30:30","","C","3"],["T2","24:20:00","","Z","10"],["T2","","","Y","7"]]},"trip_column":"trip_id","sequence_column":"stop_sequence","arrival_column":"arrival_time","departure_column":"departure_time","first_departure_column":"first_departure","last_arrival_column":"last_arrival","duration_column":"duration_min","stops_column":"stops","decimals":2}
```

Elle hesap: T1 sırası 1, 2, 3; dolu zamanlar 08:00:00, 08:10:00, 08:12:00, 08:30:30 azalmıyor. İlk kalkış sıra 1 kalkışı `08:00:00`; son varış sıra 3 varışı `08:30:30`; 1830 s / 60 = 30.5 → `30.50`; 3 durak. T2 sırası 5, 7, 10 (sayısal); sıra 7'nin iki zamanı boş (ara satır, serbest); ilk kalkış 23:55:00 = 86100 s, son varış 24:20:00 = 87600 s; 1500 s / 60 = 25 → `25.00`; 3 durak.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["trip_id","first_departure","last_arrival","duration_min","stops"],"rows":[["T1","08:00:00","08:30:30","30.50","3"],["T2","23:55:00","24:20:00","25.00","3"]]}}}
```

## Örnek 2 (`decimals` 0; uç satırda boş zamanın yerine diğeri, yarıda yukarı)

Girdi:

```json
{"table":{"columns":["sefer","sira","varis","kalkis"],"rows":[["T8","1","07:00:00","07:00:00"],["T8","2","07:01:30","07:02:00"],["T9","0","6:00:00",""],["T9","1","","6:00:20"]]},"trip_column":"sefer","sequence_column":"sira","arrival_column":"varis","departure_column":"kalkis","first_departure_column":"ilk_kalkis","last_arrival_column":"son_varis","duration_column":"sure_dk","stops_column":"durak","decimals":0}
```

Elle hesap: T8: ilk kalkış 07:00:00, son varış sıra 2 varışı 07:01:30 (kalkış 07:02:00 kullanılmaz); 90 s / 60 = 1.5 → `half_up` → `2`. T9: sıra 0 kalkışı boş → varışı `06:00:00`; sıra 1 varışı boş → kalkışı `06:00:20`; 20 s / 60 = 0.333… → `0`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["sefer","ilk_kalkis","son_varis","sure_dk","durak"],"rows":[["T8","07:00:00","07:01:30","2","2"],["T9","06:00:00","06:00:20","0","2"]]}}}
```

## Örnek 3 (azalan zaman → geçersiz)

Örnek 2'deki tabloda T8 sıra 2 varışı `"06:59:00"` olsaydı dolu zaman dizisi 07:00:00, 07:00:00, 06:59:00 azalırdı; çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Geçersiz girdi

Aşağıdakilerin her biri INVALID_INPUT verir: zorunlu alan eksik, fazladan alan, yanlış JSON tipi; adı geçen sütun tabloda yok; dört girdi sütun adı birbirinden farklı değil; beş çıkış sütun adı birbirinden farklı değil; tablo başlığı ya da satır genişliği kurala uymuyor; metin olmayan hücre; boş ya da yalnız boşluklu sefer; sıra hücresi desen dışı; aynı seferde yinelenen sıra numarası; zaman hücresi ne `""` ne geçerli biçim; tek satırlı sefer; uç satırda iki zaman da boş; dolu zamanlar azalıyor (satır içinde varış > kalkış dahil); `decimals` tam sayı değil ya da 0–8 dışında. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.

Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
