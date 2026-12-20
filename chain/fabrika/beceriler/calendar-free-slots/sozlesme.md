# calendar-free-slots 0.1.0 sözleşmesi

Görev: bir günün çalışma aralığında dolu zamanlar dışında kalan, en az belli uzunluktaki boş aralıkları verir. Kaynak: aralık birleşimi ve fark işlemi; özgün uygulama. Saat dilimi yoktur; bütün saatler aynı günün yerel duvar saatidir.

Girdi: `{"day_start": "HH:MM", "day_end": "HH:MM", "busy": [{"start": "HH:MM", "end": "HH:MM"}, ...], "min_minutes": 1–1440 tam sayı}`; hepsi zorunlu.

- Saat: `HH:MM`, 2+2 ASCII rakam, `00:00`–`23:59`; ayrıca `24:00` günün sonu olarak kabul edilir. Dakikaya çevrilir.
- `day_start` < `day_end` olmalı. Her dolu aralıkta `start` < `end` olmalı; en çok 500 dolu aralık, sırasız ve örtüşebilir. Çalışma aralığının dışına taşan kısım yok sayılır.
- Aralıklar yarı açıktır [başlangıç, bitiş): 10:00’da biten ile 10:00’da başlayan arasında boşluk yoktur.
- Boş aralıklar: [day_start, day_end) içinde hiçbir dolu aralığa düşmeyen en uzun parçalar, zaman sırasıyla; uzunluğu `min_minutes`’tan kısa olanlar yazılmaz.
- Çıktı: `{"ok":true,"result":{"slots": [{"start": "HH:MM","end": "HH:MM","minutes": n}, ...]}}`; gün sonu `24:00` yazılır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"day_start":"09:00","day_end":"17:00","busy":[{"start":"12:00","end":"13:00"},{"start":"09:30","end":"10:00"},{"start":"12:30","end":"14:00"},{"start":"16:50","end":"18:00"}],"min_minutes":30}` →
birleşik dolu 09:30–10:00, 12:00–14:00, 16:50–17:00; boş 09:00–09:30 (30), 10:00–12:00 (120), 14:00–16:50 (170) →
`{"slots":[{"start":"09:00","end":"09:30","minutes":30},{"start":"10:00","end":"12:00","minutes":120},{"start":"14:00","end":"16:50","minutes":170}]}`.

Geçersiz: `24:01`; `9:00`; `day_start` = `day_end`; `start` = `end` olan dolu aralık → INVALID_INPUT, çıkış 2.
