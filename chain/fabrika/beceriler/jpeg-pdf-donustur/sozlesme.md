# jpeg-pdf-donustur 0.1.0 sözleşmesi

Görev: bir ya da daha çok JPEG görüntüsünü, her biri ayrı sayfada ve yeniden kodlanmadan (DCTDecode olarak gömülü) duran tek bir PDF belgesine çevirir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 10 (iLovePDF "JPG to PDF"; özgün kod, img2pdf LGPL olduğu için kullanılmaz). PDF biçimi ISO 32000-1’e göredir.

Girdi: `{"images": [Base64, ...]}`; 1–100 öğe, her öğe bir JPEG dosyasının Base64’ü.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- JPEG okuma: ilk iki bayt `FF D8` (SOI), son iki bayt `FF D9` (EOI) olmalıdır. Ofset 2’den başlayarak işaretçiler sırayla okunur: her işaretçi `FF` ve ardından `00` ya da `FF` olmayan bir bayttır. `01` ve `D0`–`D7` uzunluksuzdur; öteki her işaretçiden sonra 2 baytlık büyük endian uzunluk (≥ 2, kendisi dahil) gelir ve o kadar atlanır. İlk SOF işaretçisi `C0`, `C1` ya da `C2` olmalı ve SOS (`DA`) ile EOI’dan önce gelmelidir; başka SOF (`C3`, `C5`–`C7`, `C9`–`CB`, `CD`–`CF`) ya da SOF’tan önce SOS, EOI veya dosya sonu geçersizdir.
- SOF’tan: hassasiyet (1 bayt) 8 olmalı; yükseklik (2 bayt) ve genişlik (2 bayt) 1–65535; bileşen sayısı 1 (DeviceGray) ya da 3 (DeviceRGB); başka değer geçersizdir.

Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`. N görüntü için nesne sayısı M = 3 + 3N. PDF baytları tam olarak (`\n` LF, sayılar ondalık, boşluklar tekil):
- `%PDF-1.4\n%` + baytlar `E2 E3 CF D3` + `\n`
- `1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n`
- `2 0 obj\n<< /Type /Pages /Kids [K1 0 R K2 0 R ...] /Count N >>\nendobj\n` (Ki = 3 + 3(i−1), aralarında tek boşluk)
- i. görüntü için, k = 3 + 3(i−1):
  - `k 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 W H] /Resources << /XObject << /Im0 k+1 0 R >> >> /Contents k+2 0 R >>\nendobj\n` (W genişlik, H yükseklik; 1 piksel = 1 pt)
  - `k+1 0 obj\n<< /Type /XObject /Subtype /Image /Width W /Height H /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length L >>\nstream\n` + JPEG baytları (aynen) + `\nendstream\nendobj\n` (tek bileşende `/DeviceGray`; L JPEG bayt sayısı)
  - `k+2 0 obj\n<< /Length C >>\nstream\n` + `q W 0 0 H 0 0 cm /Im0 Do Q` + `\nendstream\nendobj\n` (C içerik akışının bayt sayısı)
- `xref\n0 M\n0000000000 65535 f \n` ve 1..M−1 nesnelerinin her biri için ofset 10 haneli sıfır dolgulu + ` 00000 n \n` (her satır tam 20 bayt; ofset nesnenin `k 0 obj` başlangıcı)
- `trailer\n<< /Size M /Root 1 0 R >>\nstartxref\nX\n%%EOF\n` (X, `xref` sözcüğünün ofseti)

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

Tek görüntü, 2×1 piksel, 3 bileşen: Kids `[3 0 R]`, Count 1, MediaBox `[0 0 2 1]`, içerik akışı `q 2 0 0 1 0 0 cm /Im0 Do Q` (C = 26), M = 6.

Geçersiz: `images` boş; SOI yok; SOF2 yerine SOF3 (kayıpsız); hassasiyet 12; 4 bileşen (CMYK); yükseklik 0 → INVALID_INPUT, çıkış 2.
