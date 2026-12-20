# zip-arsivi-olustur 0.1.0 sözleşmesi

Görev: verilen dosyalardan sıkıştırmasız (stored) bir ZIP arşivi kurar ve arşivi Base64 olarak verir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 35 (WinRAR / 7-Zip "ZIP oluştur", açık karşılık CPython zipfile, PSF-2.0). Bu paket özgün uygulamadır; ZIP biçimi PKWARE APPNOTE’a göredir.

Girdi: `{"files": [{"name": üye adı, "content_base64": Base64}, ...]}`; `files` 1–1000 öğe, her öğede iki alan da zorunlu, başka alan yok.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- Üye adı (yol) kuralı: UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş değil, `.` ya da `..` değil; ad `/` ile başlamaz ve bitmez; ters eğik çizgi `\`, NUL ve denetim karakterleri (U+0000–U+001F, U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez. Bu kural yol dışına çıkmayı (zip-slip) engeller.

Çıktı: `{"ok":true,"result":{"archive_base64": Base64}}`. Arşiv baytları tam olarak şöyledir (bütün sayılar küçük endian):
- Üyeler `files` sırasıyla yazılır. Her üye için yerel başlık: imza `50 4B 03 04`; sürüm 20 (2 bayt); bayrak 0x0800 (2 bayt, UTF-8 ad); yöntem 0 (stored); saat 0x0000; tarih 0x0021 (1980-01-01); CRC-32 (IEEE 802.3, zlib.crc32 ile aynı); sıkıştırılmış boyut = boyut (4 bayt); boyut (4 bayt); ad uzunluğu (bayt); ek alan uzunluğu 0; ad (UTF-8); içerik.
- Ardından merkez dizin, aynı sırayla: imza `50 4B 01 02`; yapan sürüm 0x0314 (Unix, 2.0); gereken sürüm 20; bayrak 0x0800; yöntem 0; saat 0; tarih 0x0021; CRC-32; iki boyut; ad uzunluğu; ek alan 0; yorum uzunluğu 0; disk 0; iç öznitelik 0; dış öznitelik 0x81A40000 (normal dosya, 0644); yerel başlığın ofseti; ad.
- Son: EOCD imza `50 4B 05 06`; disk 0; merkez dizin diski 0; bu diskteki kayıt sayısı; toplam kayıt sayısı; merkez dizin boyutu; merkez dizin ofseti; yorum uzunluğu 0.
- Dizin kaydı, ek alan, veri tanımlayıcısı, şifreleme ve sıkıştırma yazılmaz. Sıkıştırma yoktur, çünkü deflate çıktısı zlib sürümüne göre değişebilir.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

`{"files":[{"name":"a.txt","content_base64":"aGk="}]}` (içerik `hi`, CRC-32 0xD8932AAC) → arşiv: yerel başlık 30 + 5 + 2 = 37 bayt, merkez dizin 46 + 5 = 51 bayt (ofset 37), EOCD 22 bayt (kayıt 1, boyut 51, ofset 88); toplam 110 bayt.

Geçersiz: `files` boş; ad `../x`, `/x`, `a//b`, `a\b`, `dir/`; iki kez `a.txt`; içerik `aGk` (dolgusuz) → INVALID_INPUT, çıkış 2.
