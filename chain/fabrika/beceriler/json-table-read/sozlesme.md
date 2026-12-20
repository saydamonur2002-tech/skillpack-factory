# json-table-read 0.1.0 sözleşmesi

Görev: JSON metnindeki nesne dizisini ortak tablo biçimine çevirir (csv-table-read’in JSON karşılığı). Kaynak: RFC 8259 JSON; özgün uygulama.

Girdi: `{"json_text": metin, "columns": [ad, ...]}`; iki alan zorunlu.

- `json_text` RFC 8259’a uygun tek bir JSON değeridir ve bir dizi olmalıdır; dizinin her öğesi bir nesnedir. Yinelenen nesne anahtarı, NaN/Infinity, metnin başında ya da sonunda boşluk dışında artık karakter geçersizdir (başta ve sonda JSON boşlukları serbest). Boş dizi `[]` geçerlidir.
- `columns` 1–256 öğeli, boş olmayan ve birbirinden farklı adlar dizisidir; tablonun sütunları bu sıradadır. Her nesne tam olarak bu anahtarları taşımalıdır (eksik ya da fazla anahtar geçersizdir); nesnedeki anahtar sırası önemsizdir.
- Hücre değerleri metne çevrilir: JSON metni olduğu gibi; `true` → `true`, `false` → `false`, `null` → boş metin `""`; sayı, JSON’daki yazımıyla aynen (`1.50` → `1.50`, `-0` → `-0`, `1e3` → `1e3`). İç içe dizi ya da nesne değeri geçersizdir.
- Çıktı: `{"ok":true,"result":{"table":{"columns": columns, "rows": [...]}}}`; satır sırası dizi sırası.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adlar harf duyarlı, kırpmasız birebir karşılaştırılır.
- Kurala uymayan tek bir alan, satır ya da hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"json_text":"[{\"ad\":\"a\",\"n\":1.50},{\"n\":null,\"ad\":\"b\"}]","columns":["ad","n"]}` → `{"table":{"columns":["ad","n"],"rows":[["a","1.50"],["b",""]]}}`.

Geçersiz: `json_text` `{"a":1}` (dizi değil); öğe `[1]`; eksik anahtar; fazla anahtar; iç içe `{"x":[1]}`; `[1,]` → INVALID_INPUT, çıkış 2.
