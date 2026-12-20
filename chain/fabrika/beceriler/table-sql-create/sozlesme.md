# table-sql-create 0.1.0 sözleşmesi

Görev: ortak tabloyu SQLite için `CREATE TABLE` ve `INSERT` deyimlerine çevirir. Kaynak: SQLite SQL sözdizimi (CREATE TABLE, INSERT, tırnaklı ad ve dizgi kuralı, sqlite.org/lang.html); özgün uygulama.

Girdi: `{"table": ortak tablo, "table_name": metin}`; ikisi zorunlu. `table_name` 1–128 karakter; NUL içeremez.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre metin; en çok 1000 satır.
- Sütun türü: boş olmayan bütün hücreleri `-?[0-9]{1,18}` ise `INTEGER`; değilse ve hepsi `-?[0-9]{1,18}(\.[0-9]{1,18})?` ise `REAL`; değilse ya da bütün hücreleri boşsa `TEXT`.
- Ad yazımı: `"` içinde, içteki `"` ikilenir. Değer yazımı: boş hücre `NULL`; `INTEGER` ve `REAL` sütunlarında hücre metni olduğu gibi; `TEXT` sütununda `'` içinde, içteki `'` ikilenir.
- Metin: ilk satır `CREATE TABLE "ad" ("c1" TÜR, "c2" TÜR);`, sonra her veri satırı için `INSERT INTO "ad" ("c1", "c2") VALUES (d1, d2);`; her satır LF ile biter.
- Çıktı: `{"ok":true,"result":{"sql": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["id","fiyat","ad"],"rows":[["1","9.5","O'Neil"],["2","","x"]]},"table_name":"urun"}` →
`{"sql":"CREATE TABLE \"urun\" (\"id\" INTEGER, \"fiyat\" REAL, \"ad\" TEXT);\nINSERT INTO \"urun\" (\"id\", \"fiyat\", \"ad\") VALUES (1, 9.5, 'O''Neil');\nINSERT INTO \"urun\" (\"id\", \"fiyat\", \"ad\") VALUES (2, NULL, 'x');\n"}`.

Geçersiz: `table_name` boş; tablo satırı kısa; yinelenen sütun adı → INVALID_INPUT, çıkış 2.
