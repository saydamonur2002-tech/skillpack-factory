# zip-yorumu-oku 0.1.0 sözleşmesi

Görev: Base64 olarak verilen ZIP arşivinin arşiv yorumunu (EOCD yorumu) okur. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 50 ("Arşiv yorumu oku / yaz", CPython zipfile). Özgün uygulama.

Girdi: `{"archive_base64": Base64}`; tek alan, zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- EOCD (imza `50 4B 05 06`, 22 bayt + yorum) dosyanın sonundan geriye aranır; geçerli kayıt, yorum uzunluğu alanı dosyanın sonuna tam oturan son kayıttır. Bulunamazsa ya da ZIP64 alanları (`FFFF`/`FFFFFFFF`) varsa geçersizdir. Merkez dizin okunmaz.

Çıktı: `{"ok":true,"result":{"comment_base64": Base64, "comment_text": metin ya da null}}`. `comment_text`, yorum baytları geçerli UTF-8 ise çözülmüş metin, değilse `null`. Yorumsuz arşivde `""` ve `""`.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

zip-arsivi-olustur örneğindeki 110 baytlık arşiv → `{"comment_base64":"","comment_text":""}`. Aynı arşivin EOCD yorumu `not` ise `{"comment_base64":"bm90","comment_text":"not"}`.
