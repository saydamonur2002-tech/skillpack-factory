# tar-arsivi-olustur 0.1.0 sözleşmesi

Görev: verilen dosyalardan sıkıştırmasız bir USTAR (POSIX.1-1988) TAR arşivi kurar ve Base64 olarak verir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 38 ("TAR oluştur / aç", iki ayrı paket). Özgün uygulama; biçim POSIX ustar başlığına göredir.

Girdi: `{"files": [{"name": üye adı, "content_base64": Base64}, ...]}`; 1–1000 öğe, iki alan zorunlu, başka alan yok.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- Üye adı (yol) kuralı: UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş değil, `.` ya da `..` değil; ad `/` ile başlamaz ve bitmez; ters eğik çizgi `\`, NUL ve denetim karakterleri (U+0000–U+001F, U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez. Bu kural yol dışına çıkmayı (zip-slip) engeller.
- USTAR ad sınırı: UTF-8 ad 100 bayta sığarsa `name` alanına yazılır, `prefix` boş. Sığmazsa ad, `prefix` en çok 155 bayt ve `name` 1–100 bayt olacak biçimde bölünebildiği ilk (en soldaki) `/` işaretinden bölünür; bu `/` hiçbir alana yazılmaz. Hiçbir bölme uymazsa girdi geçersizdir.
- İçerik boyutu en çok 8^11 − 1 bayttır (zaten girdi sınırı daha küçüktür).

Arşiv baytları: her üye için 512 baytlık başlık, ardından içerik, içerik 512’nin katına NUL ile tamamlanır. Başlık alanları (ofset:uzunluk): name 0:100 (NUL dolgu), mode 100:8 = `0000644\0`, uid 108:8 = `0000000\0`, gid 116:8 = `0000000\0`, size 124:12 = 11 haneli sekizlik + `\0`, mtime 136:12 = `00000000000\0`, chksum 148:8, typeflag 156:1 = `0`, linkname 157:100 NUL, magic 257:6 = `ustar\0`, version 263:2 = `00`, uname 265:32 NUL, gname 297:32 NUL, devmajor 329:8 = `0000000\0`, devminor 337:8 = `0000000\0`, prefix 345:155 (NUL dolgu), 500:12 NUL. Sağlama toplamı: chksum alanı sekiz boşluk sayılarak başlığın 512 baytının işaretsiz toplamı; 6 haneli sekizlik + `\0` + boşluk olarak yazılır. Üyelerden sonra iki adet 512 baytlık sıfır blok; bütün arşiv 10240 baytın katına sıfırla tamamlanır.

Çıktı: `{"ok":true,"result":{"archive_base64": Base64}}`.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

`{"files":[{"name":"a.txt","content_base64":"aGk="}]}` → başlık (512) + içerik bloğu (512) + iki sıfır blok (1024) = 2048 bayt, 10240’a tamamlanır: toplam 10240 bayt. size alanı `00000000002\0`.

Geçersiz: ad `../x`, `/x`, `a\b`; 101 baytlık bölünemeyen ad; yinelenen ad; boş `files` → INVALID_INPUT, çıkış 2.
