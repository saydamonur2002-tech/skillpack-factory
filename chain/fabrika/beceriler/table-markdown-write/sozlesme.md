# table-markdown-write 0.1.0 sözleşmesi

Görev: ortak tabloyu GitHub Flavored Markdown (GFM) tablo metnine yazar. Kaynak: GitHub Flavored Markdown Spec, Tables (extension); özgün uygulama.

Girdi: `{"table": ortak tablo, "align": {ad: "left"|"center"|"right", ...}}`; iki alan zorunlu. `align` boş nesne olabilir; anahtarları tabloda bulunan sütun adlarıdır.

- Satırlar: başlık satırı, hizalama satırı, sonra veri satırları; her satır `| ` ile başlar, hücreler ` | ` ile ayrılır, ` |` ile biter, `\n` ile sonlanır (son satır dahil).
- Hizalama satırı her sütun için: hizasız `---`, `left` `:---`, `center` `:---:`, `right` `---:`.
- Hücre ve başlık kaçırma: `\` → `\\`, `|` → `\|`; LF ya da CR ya da CRLF → `<br>` (CRLF tek `<br>`). Başka değişiklik yok; dolgu ya da sütun genişliği eşitleme yapılmaz.
- Boş hücre `|  |` gibi iki boşlukla görünür (`| ` + `` + ` |`).
- Satırsız tablo yalnız başlık ve hizalama satırını verir.
- Çıktı: `{"ok":true,"result":{"markdown_text": metin}}`.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adlar harf duyarlı, kırpmasız birebir karşılaştırılır.
- Kurala uymayan tek bir alan, satır ya da hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["ad","tutar"],"rows":[["a|b","10"],["c\nd",""]]},"align":{"tutar":"right"}}` →
`| ad | tutar |\n| --- | ---: |\n| a\|b | 10 |\n| c<br>d |  |\n`.

Geçersiz: `align` değeri `justify`; tabloda olmayan ad → INVALID_INPUT, çıkış 2.
