# json-pretty-format 0.1.0 sözleşmesi

Görev: JSON metnini denetler ve seçilen girintiyle yeniden yazar. Kaynak: RFC 8259 (JSON); dizgi kaçışları RFC 8785 (JCS) §3.2.2.2 kuralıyla; özgün uygulama.

Girdi: `{"json_text": metin, "indent": 0–8 tam sayı, "sort_keys": mantıksal}`; hepsi zorunlu.

- Ayrıştırma RFC 8259’a tam uyar: tek değer, çevresinde yalnız boşluk (U+0020, U+0009, U+000A, U+000D); `NaN`, `Infinity`, yorum, sondaki virgül, tek tırnak, yinelenen nesne anahtarı (kaçışlar çözüldükten sonra birebir aynı), eşi olmayan vekil `\uD800` geçersizdir. İç içe derinlik en çok 100.
- Sayılar yazıldığı gibi korunur (sayının kendi metni: `1.0`, `1E2`, `-0` değişmez).
- Dizgiler yeniden kodlanır: `"` → `\"`, `\` → `\\`, U+0008 `\b`, U+0009 `\t`, U+000A `\n`, U+000C `\f`, U+000D `\r`, öteki U+0000–U+001F `\u00xx` (küçük onaltılık); geri kalan karakterler (`/` ve ASCII dışı dahil) olduğu gibi.
- `sort_keys` doğruysa nesne anahtarları UTF-16 kod birimi sırasıyla (JCS sırası), yanlışsa metindeki sırayla.
- `indent` 0: hiç boşluk yok (`{"a":[1,2]}`). `indent` n > 0: boş olmayan dizi ve nesnede her öğe kendi satırında, derinlik × n boşlukla girintili; öğeler `,` ile ayrılır, satır sonu LF; anahtardan sonra `": "`; boş dizi `[]`, boş nesne `{}`. Çıktının sonunda satır sonu yoktur.
- Çıktı: `{"ok":true,"result":{"text": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"json_text":" {\"b\": [1.0, {}], \"a\": \"x\\u0041/\"} ","indent":2,"sort_keys":true}` → anahtarlar a, b; `\u0041` A olur →
`{"text":"{\n  \"a\": \"xA/\",\n  \"b\": [\n    1.0,\n    {}\n  ]\n}"}`.
Aynı girdi `indent` 0, `sort_keys` false → `{"text":"{\"b\":[1.0,{}],\"a\":\"xA/\"}"}`.

Geçersiz: `json_text` `"{\"a\":1,}"`; `"{\"a\":1,\"a\":2}"`; `"NaN"`; `indent` 9 → INVALID_INPUT, çıkış 2.
