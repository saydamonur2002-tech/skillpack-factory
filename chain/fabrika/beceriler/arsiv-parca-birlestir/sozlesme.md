# arsiv-parca-birlestir 0.1.0 sözleşmesi

Görev: ardışık parçaları verilen sırayla birleştirip tek dosya verir (çok parçalı arşivin birleştirme yarısı). Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 41. Özgün kod.

Girdi: `{"parts": [Base64, ...]}`; 1–1000 öğe, zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- Her parça en az 1 bayt olmalıdır (boş parça geçersizdir). Parçaların boyutları eşit olmak zorunda değildir.

Çıktı: `{"ok":true,"result":{"content_base64": Base64}}`: parça baytlarının sırayla birleşimi.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

`{"parts":["aGU=","bGw=","bw=="]}` → `{"content_base64":"aGVsbG8="}`.

Geçersiz: `parts` boş; boş parça `""`; dolgusuz Base64 → INVALID_INPUT, çıkış 2.
