# awb-check-digit 0.1.0 sözleşmesi

Görev: her satırda hava yolu konşimentosu (AWB) numarasından 8 haneli seri numarasını ayırır, son hanenin mod 7 kontrol hanesi olup olmadığını doğrular ve seri ile doğrulama sonucunu iki yeni sütun olarak en sona ekler. Kaynak: hava kargoda genel bilinen mod 7 kontrol hanesi kuralı (8 haneli seri numarasının ilk 7 hanesinin tam sayı olarak 7'ye bölümünden kalan = 8. hane); tanım kendi sözlerimizle yazılmıştır, IATA yayınlarından (Cargo Interchange Message Procedures vb.) ya da ticari yazılımlardan metin, tablo veya kod alınmamıştır.

Bu beceri yalnız biçim ve kontrol hanesi doğrulamasıdır: konşimentonun gerçekten düzenlendiği, geçerli bir sevkiyata ait olduğu ya da hukuki geçerliliği hakkında görüş vermez.

Girdi: `{"table": ortak tablo, "awb_column": ad, "serial_column": ad, "valid_column": ad}`; bütün alanlar zorunlu, başka alan yok.

- Bir satır = bir konşimento. `awb_column` tabloda bulunur. `serial_column` ve `valid_column` boş olmayan metinlerdir, tabloda bulunmaz ve birbirinden farklıdır. Sütun adı karşılaştırmaları birebir ve harf duyarlıdır, kırpma yoktur (`AWB` ile `awb` ayrı addır; yalnız boşluktan oluşan ad, ör. `" "`, geçerli bir addır).
- Geçerli hücre biçimi tam olarak ikiden biridir (d = yalnız ASCII rakam `0`–`9`): `ddd-dddddddd` (3 haneli havayolu öneki, tek ASCII tire `-`, 8 haneli seri; 12 karakter) ya da tiresiz `ddddddddddd` (11 hane: 3 önek + 8 seri). Kırpma yapılmaz.
- Başka her hücre (boş `""`, baştaki/sondaki ya da aradaki boşluk, harf, başka ayraç, yanlış yerde ya da birden çok tire, eksik ya da fazla hane, ASCII dışı rakam ör. tam genişlikli `０`) girdiyi geçersiz yapmaz; o satırda `serial_column` boş metin `""`, `valid_column` `"false"` yazılır. Bu bir veri doğrulama becerisidir: biçimi bozuk konşimento bir bulgudur, istek hatası değildir.
- Biçimi geçerli hücrede seri = son 8 hane (önek ayrılır; baştaki sıfırlar korunur, ör. `00000007`). `serial_column` bu 8 haneli seriyi, kontrol hanesi tutsun tutmasın, her zaman yazar.
- Kontrol: n = serinin ilk 7 hanesinin tam sayı değeri (baştaki sıfırlar değeri değiştirmez), c = serinin 8. hanesi. n mod 7 (0–6) = c ise `valid_column` `"true"`, değilse `"false"`. c 7, 8 ya da 9 ise kalan bu değerleri alamayacağından sonuç her zaman `"false"`'tur. Hesap tam sayı aritmetiğiyledir; kayan nokta yok.
- Önek denetlenmez: gerçek bir havayoluna ait olup olmadığı aranmaz (`000` da kabul edilir) ve havayolu adı yazılmaz.
- Satırlar birbirinden bağımsızdır: aynı konşimento numarası birden çok satırda geçerse her satır ayrı doğrulanır, mükerrerlik işaretlenmez.
- Doğrulama metinleri küçük harfle tam olarak `"true"` ya da `"false"`'tur.
- Adı geçmeyen sütunların hücre içeriği denetlenmez; bütün hücreler ortak tablo kuralı gereği JSON metnidir (`awb_column` hücresinin metin olmaması, ör. sayı ya da `null`, girdiyi geçersiz yapar).

Çıkış: `{"ok":true,"result":{"table":{"columns":[girdi sütunları..., serial_column, valid_column],"rows":[...]}}}`; girdi sütunları ve hücreleri değişmeden ve aynı sırayla, iki yeni sütun bu sırayla en sona eklenir; satır sırası korunur. Satırsız tablo: yalnız iki sütun adı eklenir, satırsız sonuç.

Kapsam dışı: önekin geçerli havayolu kodu olup olmadığı, havayolu adı, mükerrer konşimento tespiti, AWB stok yönetimi ve numara üretimi, ev (house) konşimentosu numaraları.

Örnek 1 (geçerli biçimler):

Girdi:
```json
{"table":{"columns":["shipment","awb"],"rows":[["S1","020-12345675"],["S2","020-12345676"],["S3","17699999992"],["S4","074-00000007"],["S5","000-00000000"],["S6","020-12345675"]]},"awb_column":"awb","serial_column":"serial","valid_column":"awb_valid"}
```

Elle hesap: S1: seri `12345675`, 1234567 = 7 × 176366 + 5, kalan 5 = son hane 5 → `true`. S2: aynı ilk 7 hane, kalan 5 ≠ 6 → `false` (seri yine yazılır). S3 (tiresiz): seri `99999992`, 9999999 = 7 × 1428571 + 2, kalan 2 = 2 → `true`. S4: seri `00000007`, ilk 7 hane 0, kalan 0 ≠ 7 → `false` (son hane 7 her zaman `false`). S5: önek `000` denetlenmez, kalan 0 = 0 → `true`. S6: S1 ile aynı numara, ayrı doğrulanır → `true`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["shipment","awb","serial","awb_valid"],"rows":[["S1","020-12345675","12345675","true"],["S2","020-12345676","12345676","false"],["S3","17699999992","99999992","true"],["S4","074-00000007","00000007","false"],["S5","000-00000000","00000000","true"],["S6","020-12345675","12345675","true"]]}}}
```

Örnek 2 (bozuk biçimler satır hatası değildir):

Girdi:
```json
{"table":{"columns":["id","awb"],"rows":[["T1","020 12345675"],["T2",""],["T3"," 020-12345675"],["T4","020-1234567"],["T5","AB0-12345675"],["T6","0201-2345675"],["T7","020-123456750"],["T8","02012345675"]]},"awb_column":"awb","serial_column":"serial","valid_column":"ok"}
```

Elle hesap: T1 tire yerine boşluk; T2 boş; T3 baştaki boşluk (kırpma yok); T4 seri 7 hane; T5 harf; T6 tire yanlış yerde; T7 seri 9 hane → hepsi `""`, `"false"`. T8 tiresiz 11 hane, geçerli biçim: seri `12345675`, kalan 5 = 5 → `true`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["id","awb","serial","ok"],"rows":[["T1","020 12345675","","false"],["T2","","","false"],["T3"," 020-12345675","","false"],["T4","020-1234567","","false"],["T5","AB0-12345675","","false"],["T6","0201-2345675","","false"],["T7","020-123456750","","false"],["T8","02012345675","12345675","true"]]}}}
```

Örnek 3 (satırsız tablo): `{"table":{"columns":["awb"],"rows":[]},"awb_column":"awb","serial_column":"serial","valid_column":"valid"}` → `{"ok":true,"result":{"table":{"columns":["awb","serial","valid"],"rows":[]}}}`. Aynı istekte `"valid_column":"serial"` ya da `"valid_column":"awb"` verilirse satır olmasa da INVALID_INPUT.

Geçersiz girdi (her biri INVALID_INPUT):

- Eksik ya da fazladan alan; ad alanında metin olmayan değer.
- `awb_column` tabloda yok (harf duyarlı).
- `serial_column` ya da `valid_column` boş (`""`), tabloda zaten var ya da ikisi aynı ad.
- `awb_column` sütununda JSON metni olmayan hücre.

- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yalnız tam sayı aritmetiği, kayan nokta yok.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
