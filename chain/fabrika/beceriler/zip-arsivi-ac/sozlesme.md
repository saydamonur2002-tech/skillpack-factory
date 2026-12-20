# zip-arsivi-ac 0.1.0 sözleşmesi

Görev: Base64 olarak verilen bir ZIP arşivinin dosyalarını açar ve her dosyayı adı ve Base64 içeriğiyle verir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 36 ("ZIP aç"; not: zip-slip, şifreli kayıt ve 1 MiB üstü reddedilir). Özgün uygulama; ZIP biçimi PKWARE APPNOTE’a göredir.

Girdi: `{"archive_base64": Base64}`; tek alan, zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- ZIP okuma kuralı: Merkez dizin sonu kaydı (EOCD, imza `50 4B 05 06`) dosyanın sonundan geriye aranır; geçerli kayıt, yorum uzunluğu alanı dosyanın sonuna tam oturan son kayıttır. Disk numaraları 0, kayıt sayıları eşit olmalı; ZIP64 (sayı ya da ofset alanı `FFFF`/`FFFFFFFF`) desteklenmez ve geçersizdir. Merkez dizin kayıtları (imza `50 4B 01 02`) sırayla okunur; her kaydın gösterdiği yerel başlık (imza `50 4B 03 04`) okunur ve yerel başlıktaki ad merkez dizindeki adla bayt bayt aynı olmalıdır. Boyutlar ve CRC merkez dizinden alınır. Ad, bayrak bit 11 (0x0800) açıksa UTF-8, kapalıysa CP437 olarak çözülür.
- Desteklenen yöntemler: 0 (stored) ve 8 (deflate). Başka yöntem geçersizdir. Bayrak bit 0 (şifreli) açık kayıt geçersizdir.
- Adı `/` ile biten ve boyutu 0 olan kayıt dizin kaydıdır, çıktıya yazılmaz. Adı `/` ile biten ama boyutu 0 olmayan kayıt geçersizdir.
- Dizin kaydı dışındaki her ad, sonundaki `/` olmadan, üye adı kuralına uymalıdır; uymayan (`../x`, `/x`, `a\b`) ya da yinelenen ad geçersizdir.
- Üye adı (yol) kuralı: UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş değil, `.` ya da `..` değil; ad `/` ile başlamaz ve bitmez; ters eğik çizgi `\`, NUL ve denetim karakterleri (U+0000–U+001F, U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez. Bu kural yol dışına çıkmayı (zip-slip) engeller.
- Açılan içeriğin boyutu ve CRC-32’si merkez dizindekiyle aynı olmalıdır; değilse geçersizdir.
- Açılan bütün içeriklerin toplamı 1.048.576 baytı (1 MiB) aşarsa geçersizdir.

Çıktı: `{"ok":true,"result":{"files":[{"name": ad, "content_base64": Base64}, ...]}}`; sıra merkez dizin sırası. Dosyası olmayan (yalnız dizin kayıtlı ya da boş) arşivde `files` boş dizidir.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

zip-arsivi-olustur örneğindeki 110 baytlık arşiv (`a.txt`, içerik `hi`) → `{"files":[{"name":"a.txt","content_base64":"aGk="}]}`.

Geçersiz: ZIP olmayan bayt dizisi; şifreli kayıt; yöntem 12 (bzip2); `../evil` adlı kayıt; CRC uyuşmazlığı; 1 MiB üstü toplam → INVALID_INPUT, çıkış 2.
