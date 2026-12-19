# table-json-write 0.1.0 sözleşmesi

Görev: ortak tabloyu JSON metnine, her satır bir nesne olan bir dizi olarak yazar. Kaynak: RFC 8259 JSON; özgün uygulama.

Girdi: `{"table": ortak tablo, "number_columns": [ad, ...]}`; iki alan zorunlu; `number_columns` boş olabilir, öğeleri tabloda bulunan, birbirinden farklı adlardır.

- `number_columns` içindeki sütunların hücreleri ondalık metin (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) olmalı ve JSON sayısı olarak, hücredeki yazımla aynen yazılır (`1.50` → `1.50`; `-0` → `-0`). Öteki hücreler JSON metni olarak yazılır.
- Metin yazımı: `"` → `\"`, `\` → `\\`, U+0008 → `\b`, U+000C → `\f`, U+000A → `\n`, U+000D → `\r`, U+0009 → `\t`, öteki U+0000–U+001F → `\u00XX` (küçük harf onaltılık); başka hiçbir karakter kaçırılmaz (ASCII dışı ve `/` aynen UTF-8). Sütun adları da aynı kuralla yazılır.
- Biçim tam olarak: boşluksuz tek satır; dizi `[`, nesneler `,` ile ayrılır, `]`; her nesne `{` + `"ad":değer` çiftleri tablo sütun sırasıyla `,` ile + `}`. Sonda satır sonu yok. Satırsız tablo `[]`.
- Çıktı: `{"ok":true,"result":{"json_text": metin}}`.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adlar harf duyarlı, kırpmasız birebir karşılaştırılır.
- Kurala uymayan tek bir alan, satır ya da hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["ad","n"],"rows":[["a\"b","1.50"],["ç","-0"]]},"number_columns":["n"]}` → `json_text` `[{"ad":"a\"b","n":1.50},{"ad":"ç","n":-0}]`.

Geçersiz: `number_columns` içinde `abc` hücreli sütun; tabloda olmayan ad; yinelenen ad → INVALID_INPUT, çıkış 2.
