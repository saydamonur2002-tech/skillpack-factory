# date-diff-days 0.1.0 sözleşmesi

Görev: her satırda iki tarih arasındaki takvim günü farkını (bitiş − başlangıç) hesaplar ve tek yeni sütun olarak en sona yazar. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "start": {"column": ad} | {"constant": tarih}, "end": {"column": ad} | {"constant": tarih}, "output_column": ad}`; başka alan yok; `start` ve `end` nesnelerinde tam olarak birer alan.

- Tarih biçimi `YYYY-MM-DD` (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`), takvimde var olan gün (proleptik Gregoryen; `2025-02-29` geçersiz, `2024-02-29` geçerli), aralık `0001-01-01`–`9999-12-31`. Boş hücre, saat kısmı ya da başka biçim geçersizdir.
- Fark = bitiş tarihinin gün sırası − başlangıç tarihinin gün sırası. İşaret: bitiş sonra ise pozitif, önce ise negatif, aynı gün `0` (`start` `2026-01-01`, `end` `2026-01-31` → `30`; tersi → `-30`). Takvim günü sayılır; iş günü, tatil, saat dilimi yoktur.
- Sonuç ondalık metin desenine (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uyan ondalıksız tam sayı metnidir (`30`, `-30`, `0`); `-0` yazılmaz.
- `start` ve `end` aynı sütunu gösterebilir. Sabit tarihler satır olmasa da doğrulanır. Satırsız tablo: yalnız sütun adı eklenir.
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
