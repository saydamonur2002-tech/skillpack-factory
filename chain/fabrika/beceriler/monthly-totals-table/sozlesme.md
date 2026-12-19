# monthly-totals-table 0.1.0 sözleşmesi

Görev: sales-monthly-total 0.1.1 çıktısındaki aylık toplam listesini (`monthly_totals`) değerleri değiştirmeden fabrikanın ortak tablosuna çevirir. Kaynak: bu bir biçim dönüşümüdür; hesap, birim ya da iş kuralı içermediği için dış standart gerekmez ve gösterilmez. Bağlayıcı iki belge: (1) fabrika ortak tablo kuralı, `chain/fabrika/tablo.py` 0.1.0 (SHA-256 `4ad607ec474f723816f4470980fed8210adb244e3a5ce6878f649e39ef8d5e43`): sütun adları boş olmayan ve benzersiz metin, her satır başlık genişliğinde, hücreler metin; (2) sales-monthly-total 0.1.1 çıktı şeması, `chain/catalog/sales-monthly-total-0.1.1.zip` (SHA-256 `96f5e28550cc5d666dde51c85a2667062d0eabaf38b9151a40f3cef1f0a1b2e4`) içindeki `schema/output.schema.json` (SHA-256 `7a3ae77201718d8a424589e0b315309f8fcc4046501425001c7c3bd8a6383d8e`), `result.monthly_totals` dizisi. Kod alınmamıştır; yalnız tanım.

Girdi: `{"monthly_totals": [öğe, ...], "month_header": metin, "total_header": metin, "currency_header": metin}`; `monthly_totals` zorunludur; üç başlık alanı isteğe bağlıdır; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Kapsam

- Tek işlev: listeyi tabloya çevirmek. Toplama (sales-monthly-total), sıralama (table-sort-rows), yuvarlama ya da sayı biçimlendirme, para birimi dönüşümü, teklik denetimi ve Excel yazımı (table-xlsx-write) kapsam dışıdır.
- 038-01 aylık satış raporu zincirinde yeri: `sales-csv-read` → `sales-monthly-total` → **monthly-totals-table** → `table-xlsx-write` 0.1.0. Bağlama: `monthly_totals` ← `steps.<topla>.result.monthly_totals`; bu becerinin `result.table` alanı table-xlsx-write'ın `table` girdisine bağlanır. Satış paketleri (sales-csv-read, sales-monthly-total, sales-xlsx-write) değiştirilmez.
- Girdi alanı bütün sales-monthly-total yanıtı değildir: `{"ok":true,"result":{...}}` sarmalı verilirse `monthly_totals` eksik ve fazla alan olduğu için girdi geçersizdir.

## Girdi değerleri

`monthly_totals`: JSON dizisi (`null`, nesne ya da metin geçersiz). Her öğe sales-monthly-total 0.1.1 çıktı şemasındaki öğenin aynısıdır, kapalı nesnedir: tam olarak `month`, `total`, `currency` alanları, üçü de zorunlu JSON metni, başka alan yok (ör. `"note"` geçersiz). Öğe içinde anahtar sırası önemsizdir.

- `month`: `^[0-9]{4}-(0[1-9]|1[0-2])$`. Ay 01–12, iki basamak; yıl tam dört ASCII rakam, `0000` dahil (kaynak şema yılı sınırlamaz). Geçersiz örnekler: `2026-1`, `2026-00`, `2026-13`, `26-01`, `2026/01`, `2026-01-01`, `" 2026-01"`, `""`.
- `total`: ondalık metin `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; tam kısım 1–32, kesir 0–8 basamak). Geçersiz örnekler: `""`, `" 1"`, `+1`, `.5`, `1.`, `1,5`, `1e2`, `NaN`, 33 basamaklı tam kısım, 9 kesir basamağı, JSON sayısı `1.5`.
- `currency`: `^[A-Z]{3}$` (yalnız ASCII büyük harf). Geçersiz örnekler: `try`, `Try`, `TL`, `TRYY`, `""`.
- Desenler metnin tamamına uygulanır (tam eşleşme): sondaki satır sonu dahil hiçbir fazla karakter kabul edilmez (`"2026-01\n"`, `"TRY\n"` geçersiz). `[0-9]` yalnız ASCII rakamdır; başka yazı sistemlerinin rakamları (ör. tam genişlikli `２０２６`) geçersizdir.

Başlık alanları `month_header`, `total_header`, `currency_header`:

- Verilmezse varsayılanlar sırasıyla `month`, `total`, `currency` (kaynak öğenin anahtar adları).
- Verilirse JSON metni ve en az 1 karakter. `""`, `null`, sayı, dizi geçersizdir (`null` verilmemiş sayılmaz).
- Yalnız boşluktan oluşan başlık (`" "`) ve başında/sonunda boşluk olan başlık geçerlidir ve kırpılmadan aynen yazılır. Unicode normalleştirmesi yoktur. Uzunluk üst sınırı yoktur (yalnız standart girdi bayt sınırı).
- Benzersizlik, varsayılanlar uygulandıktan sonraki üç başlık arasında birebir dizgi eşitliğiyle denetlenir; harf duyarlıdır (`Total` ile `total` farklıdır ve birlikte geçerlidir). Örnek: `month_header` `"total"` verilip `total_header` verilmezse iki başlık `total` olur, girdi geçersizdir.
- Bu becerinin başlık kuralı yalnız ortak tablo kuralıdır. Excel'e özgü kurallar (ör. table-xlsx-write'ın reddettiği denetim karakterleri) burada denetlenmez; zincirdeki sonraki adımın işidir.
- Başlıklar `monthly_totals` boş olsa da doğrulanır.

## Dönüşüm

- Sütunlar her zaman şu sırayla üç sütundur: `[month_header, total_header, currency_header]` (verilmemişse varsayılan adlarla).
- Her öğe tek satır olur: `[month, total, currency]`. Satır sırası girdi dizisinin sırasıdır; sıralama yapılmaz (aylar sırasız gelirse sırasız kalır).
- Değerler girdiden değiştirilmeden kopyalanır: ayrıştırma, yeniden yuvarlama, sıfır ekleme ya da kırpma, işaret düzeltme yoktur; toplam metninin karakterleri aynen kalır (`007.10` yine `007.10`, `-0` yine `-0`, `-0.00` yine `-0.00`, `5` yine `5`, `5.00` yine `5.00`). Hesap yapılmadığı için kayan nokta, Decimal ya da 32 tam basamak taşması söz konusu değildir; 32 basamak sınırı yalnız girdi deseninin parçasıdır.
- Yinelenen ay ya da birebir aynı öğe: her öğe ayrı satır olarak yazılır; birleştirme, toplama, teklik denetimi yoktur (sales-monthly-total her ayı bir kez verir; bu adım bunu varsaymaz ve denetlemez).
- Karışık para birimi: serbesttir; her satır kendi `currency` değerini taşır, dönüşüm ya da denetim yoktur.
- Boş dizi (`[]`): üç başlıklı satırsız tablo, `{"ok":true,"result":{"table":{"columns":[...],"rows":[]}}}`.
- Dizi boyu: becerinin kendi öğe sınırı yoktur; tek sınır standart §5.2'deki 65.536 baytlık girdi sınırıdır (aşan girdi Runner/giriş katmanında `INPUT_TOO_LARGE`, çıkış 2; bu becerinin kuralı değildir). Her öğe satıra çevrilince kısaldığından (anahtar adları düşer) çıktı, girdinin bayt boyunu en çok 100 bayt aşar.
- Belirlenimli: saat, yerel ayar, saat dilimi ya da ortam değişkeni kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdideki anahtar sırası ve JSON boşlukları sonucu değiştirmez.

## Hata ve ortak kurallar

- Girdi JSON'unda yinelenen anahtar, BOM, bozuk UTF-8 ya da eşsiz vekil standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir).
- Geçersiz durumlar (her biri INVALID_INPUT): `monthly_totals` eksik, `null` ya da dizi değil; öğe nesne değil (`null`, dizi, metin); öğede alan eksik ya da fazla; `month`, `total`, `currency` metin değil ya da desene uymuyor; başlık `""`, `null` ya da metin değil; varsayılanlar uygulandıktan sonra iki başlık aynı; kökte bilinmeyen alan (ör. `sheet_name`, `ok`, `result`).
- Kurala uymayan tek bir öğe ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi tablo yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (038-01 başlıkları; sıralı aylar, eksi toplam):

Girdi: `{"monthly_totals":[{"month":"2026-01","total":"1250.50","currency":"TRY"},{"month":"2026-02","total":"-35.5","currency":"TRY"},{"month":"2026-03","total":"0","currency":"TRY"}],"month_header":"Ay","total_header":"Toplam","currency_header":"Para birimi"}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["Ay","Toplam","Para birimi"],"rows":[["2026-01","1250.50","TRY"],["2026-02","-35.5","TRY"],["2026-03","0","TRY"]]}}}`, çıkış 0.

Örnek 2 (varsayılan başlıklar; sırasız ay, yinelenen ay, karışık para birimi, baytı korunan toplamlar; öğe anahtar sırası farklı):

Girdi: `{"monthly_totals":[{"currency":"USD","total":"007.10","month":"2026-03"},{"month":"2026-01","total":"-0","currency":"TRY"},{"month":"2026-03","total":"99999999999999999999999999999999.12345678","currency":"TRY"}]}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["month","total","currency"],"rows":[["2026-03","007.10","USD"],["2026-01","-0","TRY"],["2026-03","99999999999999999999999999999999.12345678","TRY"]]}}}`, çıkış 0.

Örnek 3 (boş dizi, tek başlık verilmiş; yalnız boşluklu ve harf farklı başlıklar):

Girdi: `{"monthly_totals":[],"month_header":" ","total_header":"Total"}`

Çıktı: `{"ok":true,"result":{"table":{"columns":[" ","Total","currency"],"rows":[]}}}`, çıkış 0.

Örnek 4 (zincir: sales-monthly-total 0.1.1 `sum` vektörünün `result.monthly_totals` değeri):

Girdi: `{"monthly_totals":[{"currency":"TRY","month":"2026-01","total":"0.3"}]}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["month","total","currency"],"rows":[["2026-01","0.3","TRY"]]}}}`, çıkış 0.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): `{}`; `{"monthly_totals":null}`; `{"monthly_totals":{}}`; öğe `null`; öğede `currency` eksik; öğede fazladan `"note":"x"`; `month` `"2026-13"`, `"2026-00"`, `"2026-1"`, `"2026-01-01"`, `"2026-01\n"`; `total` `""`, `" 1"`, `"+1"`, `"1,5"`, `"1.123456789"`, 33 basamaklı `"100000000000000000000000000000000"`, JSON sayısı `1.5`; `currency` `"try"`, `"TL"`; `month_header` `""` ya da `null`; `total_header` ile `currency_header` ikisi `"Tutar"`; `month_header` `"total"` ve `total_header` verilmemiş; fazladan kök alan `"sheet_name":"Rapor"`; bütün sales-monthly-total yanıtı `{"ok":true,"result":{"monthly_totals":[]}}`.
