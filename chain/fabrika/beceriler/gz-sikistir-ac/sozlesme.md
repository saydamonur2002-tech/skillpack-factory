# gz-sikistir-ac 0.1.0 sözleşmesi

Görev: veriyi gzip biçiminde sıkıştırır ya da gzip verisini açar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 39 ("GZ / BZ2 / XZ sıkıştır ve aç"; usta kararı 2026-12-19: üç ayrı paket). Biçim: RFC 1952 (gzip), RFC 1951 (deflate). Python 3.12 standart kütüphanesi.

Girdi: `{"mode": "compress"|"decompress", "data_base64": Base64}`; iki alan zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. `""` 0 bayttır.
- Boyut: `compress` girdisi ve `decompress` çıktısı en çok 32.768 bayttır. Açılan veri bu sınırı geçtiği anda girdi geçersizdir (açma sürdürülmez).
- `compress`: başlık sabit 10 bayt `1f 8b 08 00 00 00 00 00 02 ff` (yöntem 8, bayrak yok, MTIME 0, XFL 2, OS 255 bilinmiyor); gövde ham deflate akışı (zlib, düzey 9, pencere 15, bellek düzeyi 8, varsayılan strateji, tek parça); sonra CRC-32 ve ISIZE, ikisi de küçük sonlu 4 bayt.
- `decompress`: girdi bir ya da daha çok tam gzip akışının art arda dizilişidir; çıktı akışların açılmış içeriklerinin sırayla birleşimidir. Son akıştan sonra tek bayt bile (sıfır dolgu dahil) kalırsa, akış kesikse, sağlama (CRC) tutmazsa ya da girdi boşsa geçersizdir. Başlıkta FEXTRA, FNAME, FCOMMENT, FHCRC alanları varsa kurala göre atlanır; ayrılmış bayrak bitleri (5–7) açıksa ya da yöntem 8 değilse geçersizdir. ISIZE açılan uzunluğun 2³² ile kalanına eşit olmalıdır.
- Çıktı: `{"ok":true,"result":{"data_base64": Base64}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: zaman, saat dilimi, dosya adı ya da sistem bilgisi çıktıya girmez. `decompress` her ortamda aynı çıktıyı verir. `compress` gövdesinin baytları zlib kitaplığının deflate uygulamasına bağlıdır (bu ortamda zlib 1.3); başlık her ortamda aynıdır.

## Elle hesaplanmış örnek

`{"mode":"compress","data_base64":""}` → `{"data_base64":"H4sIAAAAAAAC/wMAAAAAAAAAAAA="}` (başlık + boş deflate `03 00` + CRC 0 + ISIZE 0). Geçersiz: `mode` `"zip"`; `decompress` ile `""`; geçerli akıştan sonra `00` baytı → INVALID_INPUT, çıkış 2.
