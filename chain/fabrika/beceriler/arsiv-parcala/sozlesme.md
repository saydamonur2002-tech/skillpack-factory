# arsiv-parcala 0.1.0 sözleşmesi

Görev: bir dosyayı (çoğunlukla bir arşivi) verilen boyutta ardışık parçalara böler (çok parçalı arşivin bölme yarısı). Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 41 ("Çok parçalı arşiv (böl / birleştir)", özgün kod; not: 64 KB sınırında az anlamlı). Parçalar düz bayt bölümleridir; RAR ya da 7z cilt biçimi değildir.

Girdi: `{"content_base64": Base64, "part_size": tam sayı}`; iki alan zorunlu. `part_size` JSON tam sayısı, 1–65536 (`true`, `"10"` geçersiz).

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- İçerik en az 1 bayt olmalıdır. Parça sayısı ⌈boyut / part_size⌉; 1000’i aşarsa geçersizdir.

Çıktı: `{"ok":true,"result":{"parts": [Base64, ...]}}`: parçalar sırayla, her biri tam `part_size` bayt, sonuncusu kalan (1..part_size) bayt.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

`{"content_base64":"aGVsbG8=","part_size":2}` (`hello`) → `["aGU=","bGw=","bw=="]`.

Geçersiz: boş içerik; `part_size` 0 ya da 65537; 1001 parça gerektiren içerik → INVALID_INPUT, çıkış 2.
