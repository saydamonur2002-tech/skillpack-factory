# tar-arsivi-ac 0.1.0 sözleşmesi

Görev: Base64 olarak verilen sıkıştırmasız bir USTAR ya da eski (v7) TAR arşivinin normal dosyalarını açar, adı ve Base64 içeriğiyle verir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 38 (not: açarken `filter="data"` güvenliği). Özgün uygulama.

Girdi: `{"archive_base64": Base64}`; tek alan, zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- Okuma: arşiv 512 baytlık bloklardır; toplam uzunluk 512’nin katı olmalıdır. Her başlıkta sağlama toplamı (chksum alanı sekiz boşluk sayılarak, işaretsiz bayt toplamı) alandaki sekizlik değere eşit olmalıdır. Sayısal alanlar (size, chksum) baştaki boşluklar atlanarak, NUL ya da boşlukla biten sekizlik rakamlar olarak okunur; ikili (base-256) kodlama geçersizdir.
- Arşiv, ilk tamamen sıfır blokta biter; sonrası okunmaz. Sıfır blok yoksa arşiv son blokta biter. İçeriği arşivin sonunu aşan üye geçersizdir.
- `magic` `ustar` ise ad = `prefix` boş değilse `prefix + "/" + name`, değilse `name` (her alan ilk NUL’da biter). Değilse (v7) ad = `name`.
- typeflag `0` ya da NUL: normal dosya, çıktıya yazılır. typeflag `5`: dizin, çıktıya yazılmaz (boyutu 0 olmalı). Öteki her tür (bağlantı `1` `2`, aygıt `3` `4` `6`, PAX `x` `g`, GNU `L` `K` ve diğerleri) geçersizdir; bu sürüm PAX ve GNU uzun ad desteklemez.
- Dizin adlarının sonundaki `/` atılır. Ad UTF-8 olarak çözülmelidir; normal dosya adı üye adı kuralına uymalıdır (baştaki `./` kabul edilmez).
- Üye adı (yol) kuralı: UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş değil, `.` ya da `..` değil; ad `/` ile başlamaz ve bitmez; ters eğik çizgi `\`, NUL ve denetim karakterleri (U+0000–U+001F, U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez. Bu kural yol dışına çıkmayı (zip-slip) engeller.
- Açılan içeriklerin toplamı 1.048.576 baytı aşarsa geçersizdir.

Çıktı: `{"ok":true,"result":{"files":[{"name": ad, "content_base64": Base64}, ...]}}`; sıra arşiv sırası.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

tar-arsivi-olustur örneğindeki 10240 baytlık arşiv → `{"files":[{"name":"a.txt","content_base64":"aGk="}]}`.

Geçersiz: sağlama toplamı tutmayan başlık; sembolik bağlantı; `../x` adlı üye; uzunluğu 512’nin katı olmayan arşiv → INVALID_INPUT, çıkış 2.
