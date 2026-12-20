# table-csv-write 0.1.0 sözleşmesi

Görev: ortak tabloyu CSV metnine yazar (csv-table-read’in tersi). Kaynak: RFC 4180; özgün uygulama.

Girdi: `{"table": ortak tablo, "delimiter": ","|";"|"\t", "line_ending": "lf"|"crlf"}`; üçü de zorunlu.

- İlk satır başlık adlarıdır, ardından satırlar sırasıyla. Her satır seçilen satır sonuyla biter (son satır dahil).
- Bir alan şu durumlarda çift tırnak içine alınır: ayracı, `"`, LF ya da CR içeriyorsa, boşsa ve tablo tek sütunluysa (boş satırla karışmasın diye), ya da başında veya sonunda boşluk (U+0020) ya da sekme varsa. Tırnak içinde `"` iki kez yazılır. Öteki alanlar aynen yazılır.
- BOM yazılmaz. Satırsız tablo yalnız başlık satırını verir.
- Çıktı: `{"ok":true,"result":{"csv_text": metin}}`.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adlar harf duyarlı, kırpmasız birebir karşılaştırılır.
- Kurala uymayan tek bir alan, satır ya da hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["ad","not"],"rows":[["a,b","x\"y"],["c",""]]},"delimiter":",","line_ending":"lf"}` → `ad,not\n"a,b","x""y"\nc,\n`.

Tek sütun, boş hücre: `{"columns":["v"],"rows":[[""]]}`, `;`, `crlf` → `v\r\n""\r\n`.

Geçersiz: `delimiter` `|`; `line_ending` `cr`; satır genişliği tutmayan tablo → INVALID_INPUT, çıkış 2.
