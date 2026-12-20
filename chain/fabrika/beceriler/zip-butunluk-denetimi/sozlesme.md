# zip-butunluk-denetimi 0.1.0 sözleşmesi

Görev: Base64 olarak verilen bir ZIP arşivini açmadan önce sınar (WinRAR "Test"): yapı okunabiliyor mu, her kayıt açılıp CRC-32’si tutuyor mu, sonucu kayıt tablosu olarak verir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 37. Özgün uygulama.

Girdi: `{"archive_base64": Base64}`; tek alan, zorunlu. Base64 geçersizse girdi geçersizdir; Base64 geçerli ama arşiv bozuksa bu bir sonuçtur, hata değildir.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- ZIP okuma kuralı: Merkez dizin sonu kaydı (EOCD, imza `50 4B 05 06`) dosyanın sonundan geriye aranır; geçerli kayıt, yorum uzunluğu alanı dosyanın sonuna tam oturan son kayıttır. Disk numaraları 0, kayıt sayıları eşit olmalı; ZIP64 (sayı ya da ofset alanı `FFFF`/`FFFFFFFF`) desteklenmez ve geçersizdir. Merkez dizin kayıtları (imza `50 4B 01 02`) sırayla okunur; her kaydın gösterdiği yerel başlık (imza `50 4B 03 04`) okunur ve yerel başlıktaki ad merkez dizindeki adla bayt bayt aynı olmalıdır. Boyutlar ve CRC merkez dizinden alınır. Ad, bayrak bit 11 (0x0800) açıksa UTF-8, kapalıysa CP437 olarak çözülür.

Çıktı: `{"ok":true,"result":{"structure_ok": bool, "valid": bool, "table": {"columns": ["name","size","crc32","status"], "rows": [...]}}}`.
- Yapı okunamıyorsa (EOCD bulunamıyor, ZIP64, merkez dizin ya da yerel başlık imzası yanlış, ofset dosya dışında, yerel ad merkez dizindekiyle farklı, sayılar tutmuyor): `structure_ok` false, `valid` false, `rows` boş.
- Yapı okunuyorsa `structure_ok` true ve her merkez dizin kaydı için bir satır, merkez dizin sırasıyla: `name` (çözülmüş ad), `size` (merkez dizindeki açık boyut, ondalık tam sayı metni), `crc32` (merkez dizindeki CRC, 8 haneli küçük harf onaltılık), `status`:
  - `encrypted`: bayrak bit 0 açık (açılmaz);
  - `unsupported_method`: yöntem 0 ya da 8 değil;
  - `data_error`: açma başarısız, açık boyut ya da CRC-32 tutmuyor;
  - `ok`: açıldı, boyut ve CRC tutuyor. Dizin kayıtları da (boyut 0) bu kurala göre sınanır.
- `valid`: `structure_ok` true ve bütün satırlar `ok`. Kaydı olmayan geçerli arşivde `valid` true, `rows` boş.
- Ad kuralı (zip-slip) burada denetlenmez; ad olduğu gibi yazılır.
- Toplam açık boyut sınırı yoktur ama her kaydın merkez dizindeki boyutu 1.048.576 baytı aşarsa o satır açılmadan `data_error` olur.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

zip-arsivi-olustur örneğindeki 110 baytlık arşiv → `structure_ok` true, `valid` true, satır `["a.txt","2","d8932aac","ok"]`. Aynı arşivde içeriğin bir baytı değişirse satır `data_error`, `valid` false. İlk 4 bayt değişirse (yerel imza bozuk) `structure_ok` false.
