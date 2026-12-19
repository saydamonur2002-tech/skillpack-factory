# xz-sikistir-ac 0.1.0 sözleşmesi

Görev: veriyi xz biçiminde sıkıştırır ya da xz verisini açar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 39 ("GZ / BZ2 / XZ sıkıştır ve aç"; usta kararı 2026-12-19: üç ayrı paket). Biçim: .xz dosya biçimi 1.1.0 (Tukaani), LZMA2. Python 3.12 standart kütüphanesi.

Girdi: `{"mode": "compress"|"decompress", "data_base64": Base64}`; iki alan zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. `""` 0 bayttır.
- Boyut: `compress` girdisi ve `decompress` çıktısı en çok 32.768 bayttır. Açılan veri bu sınırı geçtiği anda girdi geçersizdir (açma sürdürülmez).
- `compress`: tek .xz akışı, tek LZMA2 süzgeci, hazır ayar 6, sağlama CRC64, liblzma ile (Python `lzma.compress(veri, format=lzma.FORMAT_XZ, check=lzma.CHECK_CRC64, preset=6)`).
- `decompress`: girdi bir ya da daha çok tam xz akışının art arda dizilişidir; çıktı akışların açılmış içeriklerinin sırayla birleşimidir. Son akıştan sonra tek bayt bile (sıfır dolgu dahil) kalırsa, akış kesikse, sağlama (CRC) tutmazsa ya da girdi boşsa geçersizdir. Akışlar arasında ya da sonda akış dolgusu (sıfır bayt) kabul edilmez.
- Çıktı: `{"ok":true,"result":{"data_base64": Base64}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: zaman, saat dilimi, dosya adı ya da sistem bilgisi çıktıya girmez. `decompress` her ortamda aynı çıktıyı verir. `compress` baytları liblzma’ya bağlıdır (bu ortamda 5.4.5).

## Elle hesaplanmış örnek

`{"mode":"decompress","data_base64": `abc` için compress çıktısı}` → `{"data_base64":"YWJj"}`. Geçersiz: `mode` `"zip"`; `decompress` ile `""`; geçerli akıştan sonra `00 00 00 00` dolgusu → INVALID_INPUT, çıkış 2.
