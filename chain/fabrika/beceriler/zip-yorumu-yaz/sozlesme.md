# zip-yorumu-yaz 0.1.0 sözleşmesi

Görev: Base64 olarak verilen ZIP arşivinin arşiv yorumunu (EOCD yorumu) verilen metinle değiştirir; arşivin geri kalanı bayt bayt aynı kalır. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 50. Özgün uygulama.

Girdi: `{"archive_base64": Base64, "comment": metin}`; iki alan zorunlu. `comment` UTF-8 ile 0–65535 bayt; boş metin yorumu siler.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- EOCD zip-yorumu-oku ile aynı kuralla bulunur; bulunamazsa ya da ZIP64 varsa geçersizdir.

Çıktı: `{"ok":true,"result":{"archive_base64": Base64}}`: eski arşivin EOCD’nin yorum uzunluğu alanına kadar olan baytları, yeni yorum uzunluğu (2 bayt küçük endian) ve yeni yorumun UTF-8 baytları.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

zip-arsivi-olustur örneğindeki 110 baytlık arşiv, `comment` `not` → ilk 108 bayt aynı, sonra `03 00` ve `6E 6F 74`: 113 bayt.

Geçersiz: ZIP olmayan bayt dizisi; 65536 baytlık yorum → INVALID_INPUT, çıkış 2.
