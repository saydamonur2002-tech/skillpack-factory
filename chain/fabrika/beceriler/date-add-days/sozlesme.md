# date-add-days 0.1.0 sözleşmesi

Görev: ortak tablonun her satırında bir tarihe gün sayısı ekler ve sonucu tek yeni sütun olarak en sona yazar.

Girdi: `{"table": ortak tablo, "date_column": ad, "days": {"column": ad} | {"constant": metin}, "output_column": ad}`; başka alan yok. `days` nesnesinde tam olarak bir alan bulunur.

- Tarih biçimi `YYYY-MM-DD` (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`), takvimde var olan bir gün olmalı (proleptik Gregoryen; `2025-02-29` geçersiz, `2024-02-29` geçerli). Aralık `0001-01-01` ile `9999-12-31`.
- Gün sayısı desen `^-?[0-9]{1,7}$` (tam sayı; `-0` sıfırdır). Negatif gün geri gider.
- Sonuç tarihi aynı biçimde yazılır; aralık dışına çıkarsa bütün girdi INVALID_INPUT.
- Her satır başlık genişliğindedir. `date_column` ve `days.column` tabloda var; `output_column` tabloda yok. Satırsız tablo: yalnız sütun adı eklenir. `days.constant` satır olmasa da desene uymalıdır.
- Kurallara uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
