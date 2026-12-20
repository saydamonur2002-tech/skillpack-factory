# cron-next-runs 0.1.0 sözleşmesi

Görev: beş alanlı cron ifadesinin verilen andan sonraki çalışma zamanlarını verir. Kaynak: POSIX crontab (IEEE Std 1003.1, `crontab` yardımcı programı) ve Vixie cron’un gün kuralı; özgün uygulama. Saat dilimi ve yaz saati yoktur (duvar saati).

Girdi: `{"expression": metin, "start": "YYYY-MM-DDTHH:MM", "count": 1–100 tam sayı}`; hepsi zorunlu.

- Alanlar tek U+0020 ile ayrılmış beş alan: dakika 0–59, saat 0–23, ayın günü 1–31, ay 1–12, haftanın günü 0–7 (0 ve 7 pazar). Ad (`JAN`, `MON`), `@daily`, `L`, `W`, `#`, `?` desteklenmez.
- Alan sözdizimi: virgülle ayrılmış öğeler; öğe `*`, `n`, `a-b` (a ≤ b), `*/s`, `a-b/s` ya da `n/s` (n’den alan sonuna s adımla); s ≥ 1; sayılar alan aralığında, baştaki sıfır izinli (`05`).
- Gün kuralı: ayın günü ve haftanın günü alanlarının ikisi de `*` ile başlamıyorsa gün, ikisinden biri tutunca uyar; biri `*` ile başlıyorsa ikisi birden tutmalıdır.
- `start` geçerli bir proleptik Gregoryen tarih ve saattir (yıl 0001–9999). Sonuç: `start`’tan kesin sonraki, uyan ilk `count` dakika, artan sırayla. Arama `start` yılından itibaren 400 yıl ile ve 9999-12-31T23:59 ile sınırlıdır; daha az bulunursa bulunanlar verilir (hiç yoksa boş liste).
- Çıktı: `{"ok":true,"result":{"runs":["YYYY-MM-DDTHH:MM", ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"expression":"30 9 * * 1-5","start":"2026-12-18T09:30","count":3}`: 18 Aralık 2026 cuma, 09:30 dahil değil → pazartesi 21, salı 22, çarşamba 23 →
`{"runs":["2026-12-21T09:30","2026-12-22T09:30","2026-12-23T09:30"]}`.
`{"expression":"0 0 30 2 *","start":"2026-01-01T00:00","count":1}` → `{"runs":[]}`.

Geçersiz: `60 * * * *`; `* * * *` (dört alan); `*/0 * * * *`; `start` `2026-02-30T00:00` → INVALID_INPUT, çıkış 2.
