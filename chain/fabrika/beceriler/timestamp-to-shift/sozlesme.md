# timestamp-to-shift 0.1.0 sözleşmesi

Görev: her satırdaki zaman damgasını verilen vardiya tablosuna göre vardiya koduna ve vardiya gününe çevirir; ikisini iki yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "time_column": ad, "shifts": [{"code": metin, "start": "HH:MM", "end": "HH:MM"}, ...], "shift_column": ad, "shift_day_column": ad}`; başka alan yok; vardiya nesnelerinde başka alan yok.

- Zaman damgası `YYYY-MM-DD HH:MM` ya da `YYYY-MM-DD HH:MM:SS` (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}(:[0-9]{2})?$`); gün takvimde var olmalı (proleptik Gregoryen, `0001-01-01`–`9999-12-31`); saat 00–23, dakika ve saniye 00–59. Saat dilimi ve yaz saati yoktur. Saniye karşılaştırmaya girer (`05:59:59` 06:00'dan öncedir).
- Vardiya saati `HH:MM` (00:00–23:59). Vardiya [start, end) aralığıdır: başlangıç dahil, bitiş hariç. `end` < `start` ise vardiya gece yarısını aşar (22:00–06:00 = 22:00'dan ertesi gün 06:00'ya); `start` = `end` geçersizdir.
- `shifts` en az 2 öğe; kodlar boş olmayan ve birbirinden farklı; aralıklar örtüşmez ve birlikte günün 1440 dakikasını boşluksuz kaplar. Vardiya tablosu satır olmasa da doğrulanır.
- Vardiya günü, vardiyanın başladığı takvim günüdür: gece yarısını aşan vardiyada 00:00'dan sonraki zaman damgaları bir önceki güne yazılır (22:00–06:00 vardiyasında `2026-03-02 03:15` → `2026-03-01`; `2026-03-01 23:00` → `2026-03-01`). Diğer vardiyalarda gün zaman damgasının tarihidir.
- `shift_column` vardiya kodunu, `shift_day_column` günü `YYYY-MM-DD` olarak alır. Vardiya günü `0001-01-01` öncesine düşerse girdi geçersizdir.
- Satırsız tablo: yalnız iki sütun adı eklenir. Bu beceride ondalık hücre yoktur; ondalık metin deseni (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uygulanmaz.
- Her satır başlık genişliğindedir; `time_column` tabloda vardır; iki çıkış sütunu tabloda yoktur ve birbirinden farklıdır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
