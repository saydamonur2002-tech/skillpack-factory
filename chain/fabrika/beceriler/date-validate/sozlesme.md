# date-validate 0.1.0 sözleşmesi

Görev: verilen biçimdeki bir tarihin Gregoryen takvimde geçerli olup olmadığını denetler; geçerliyse ISO tarihini, haftanın gününü ve yılın gününü verir. Kaynak: ISO 8601 (takvim tarihi, ISO hafta günü 1 = pazartesi), proleptik Gregoryen takvim; özgün uygulama.

Girdi: `{"date": metin, "format": "YYYY-MM-DD"|"DD.MM.YYYY"|"DD/MM/YYYY"|"MM/DD/YYYY"}`; ikisi zorunlu. `date` en çok 100 karakter.

Denetim sırası (ilk tutmayan kural `reason`):
1. `format`: metin, biçimin tam deseni olmalı (YYYY 4, MM ve DD 2 ASCII rakam, ayraçlar birebir, başka karakter yok); değilse `format`.
2. Yıl 0001–9999 değilse `year`.
3. Ay 01–12 değilse `month`.
4. Gün 01’den o ayın gün sayısına kadar değilse `day` (şubat artık yılda 29: 4’e bölünen, 100’e bölünüyorsa 400’e de bölünen yıl).
5. Hepsi tutuyorsa `ok`.

- Çıktı: `{"ok":true,"result":{"valid": mantıksal,"reason": kod,"iso": "YYYY-MM-DD" ya da null,"weekday": 1–7 ya da null,"day_of_year": 1–366 ya da null}}`; geçersiz tarihte üç alan null.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"date":"29.02.2024","format":"DD.MM.YYYY"}` → 2024 artık yıl; 31+29 = 60. gün; 29 Şubat 2024 perşembe →
`{"valid":true,"reason":"ok","iso":"2024-02-29","weekday":4,"day_of_year":60}`.
`{"date":"02/30/2026","format":"MM/DD/YYYY"}` → `{"valid":false,"reason":"day","iso":null,"weekday":null,"day_of_year":null}`; `{"date":"2026-1-05","format":"YYYY-MM-DD"}` → `format`.

Geçersiz girdi: `format` `"YYYY/MM/DD"`; `date` sayı → INVALID_INPUT, çıkış 2.
