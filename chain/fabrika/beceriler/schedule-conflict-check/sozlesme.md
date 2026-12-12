# schedule-conflict-check 0.1.0 sözleşmesi

Görev: aynı kaynağa (makine, hat) planlanmış işlerin zaman aralıklarını denetler ve çakışan her iş çiftini bir satır olarak yazar.

Girdi: `{"table": ortak tablo, "resource_column": ad, "job_column": ad, "start_column": ad, "end_column": ad}`; başka alan yok; dört ad birbirinden farklıdır.

- Zaman biçimi `YYYY-MM-DD HH:MM` (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$`); gün takvimde var olmalı (proleptik Gregoryen, `0001-01-01`–`9999-12-31`); saat 00–23, dakika 00–59. Saat dilimi yoktur. Her satırda başlangıç < bitiş (sıfır süreli ya da ters iş geçersiz).
- Kaynak ve iş hücreleri boş olamaz; iş kimlikleri bütün tabloda birbirinden farklıdır. Eşitlik birebir dizgi eşitliğidir.
- İş aralığı [başlangıç, bitiş) dir. Aynı kaynaktaki a ve b işleri a.başlangıç < b.bitiş ve b.başlangıç < a.bitiş ise çakışır. Uç uca değme (a.bitiş = b.başlangıç) çakışma değildir. Farklı kaynaklar çakışmaz.
- Çıkış sütunları: `resource_column`, `job_a`, `job_b`, `overlap_start`, `overlap_end`, `overlap_minutes`. Her çakışan çift bir kez yazılır; `job_a` tabloda önce gelen satırın işidir. Satırlar `job_a` satırının tablo sırası, eşitlikte `job_b` satırının tablo sırasıyla.
- `overlap_start` = iki başlangıcın büyüğü, `overlap_end` = iki bitişin küçüğü, girdiyle aynı biçimde; `overlap_minutes` ondalık metin desenine (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uyan, ondalıksız, > 0 tam sayı metni.
- Çakışma yoksa ya da tablo satırsızsa altı sütunlu satırsız sonuç.
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: sabit adların girdi tablosunda bulunması sorun değildir, ama `resource_column` sabit adlardan biriyse girdi geçersizdir (çıkış sütunları birbirinden farklıdır).
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
