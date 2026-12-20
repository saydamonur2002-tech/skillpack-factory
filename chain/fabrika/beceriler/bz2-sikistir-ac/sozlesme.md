# bz2-sikistir-ac 0.1.0 sözleşmesi

Görev: veriyi bzip2 biçiminde sıkıştırır ya da bzip2 verisini açar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 39 ("GZ / BZ2 / XZ sıkıştır ve aç"; usta kararı 2026-12-19: üç ayrı paket). Biçim: bzip2 1.0 biçimi (Julian Seward). Python 3.12 standart kütüphanesi.

Girdi: `{"mode": "compress"|"decompress", "data_base64": Base64}`; iki alan zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. `""` 0 bayttır.
- Boyut: `compress` girdisi ve `decompress` çıktısı en çok 32.768 bayttır. Açılan veri bu sınırı geçtiği anda girdi geçersizdir (açma sürdürülmez).
- `compress`: tek bzip2 akışı, blok boyutu düzeyi 9 (`BZh9`), libbzip2 ile (Python `bz2.compress(veri, 9)`).
- `decompress`: girdi bir ya da daha çok tam bzip2 akışının art arda dizilişidir; çıktı akışların açılmış içeriklerinin sırayla birleşimidir. Son akıştan sonra tek bayt bile (sıfır dolgu dahil) kalırsa, akış kesikse, sağlama (CRC) tutmazsa ya da girdi boşsa geçersizdir.
- Çıktı: `{"ok":true,"result":{"data_base64": Base64}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: zaman, saat dilimi, dosya adı ya da sistem bilgisi çıktıya girmez. `decompress` her ortamda aynı çıktıyı verir. `compress` baytları libbzip2’ye bağlıdır (bu ortamda 1.0.8; biçim 1.0 sürümünden beri değişmedi).

## Elle hesaplanmış örnek

`{"mode":"compress","data_base64":""}` → `{"data_base64":"QlpoORdyRThQkAAAAAA="}` (`BZh9` + akış sonu imzası `17 72 45 38 50 90` + birleşik CRC 0). Geçersiz: `mode` `"zip"`; `decompress` ile `""`; geçerli akıştan sonra `00` baytı → INVALID_INPUT, çıkış 2.
