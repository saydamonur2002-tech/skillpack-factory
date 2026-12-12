# table-filter-rows 0.1.0 sözleşmesi

Görev: ortak tablonun satırlarını tek bir koşula göre süzer; koşulu sağlayan satırlar girdideki sırasıyla kalır, sütunlar değişmez.

Girdi: `{"table": ortak tablo, "column": ad, "operator": "eq"|"ne"|"lt"|"le"|"gt"|"ge", "type": "text"|"decimal"|"date", "value": metin}`; başka alan yok.

- Koşul: `hücre <operator> value` (eq =, ne ≠, lt <, le ≤, gt >, ge ≥).
- `text`: karşılaştırma Unicode kod noktası sırasıyla, eşitlik birebir dizgi eşitliğidir; desen uygulanmaz.
- `decimal`: hücre ve `value` ondalık metin desenine uyar (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`); sayısal değerle karşılaştırılır (`1.0` = `1`, `-0` = `0`).
- `date`: hücre ve `value` `YYYY-MM-DD` biçiminde, takvimde var olan gün (proleptik Gregoryen, `0001-01-01`–`9999-12-31`); tarih sırasıyla karşılaştırılır.
- `decimal` ve `date` türünde sütundaki her hücre, satır elenecek olsa da, kurala uymalıdır; uymayan tek hücre bütün girdiyi INVALID_INPUT yapar. `value` satır olmasa da türün kuralına uymalıdır.
- Her satır başlık genişliğindedir; `column` tabloda vardır. Hiç satır kalmazsa sonuç satırsız tablodur. Hücreler değiştirilmeden aynen döner.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
