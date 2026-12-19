# pdf-metin-cikar 0.1.0 sözleşmesi

Görev: Base64 olarak verilen bir PDF belgesinin her sayfasındaki metni pypdf ile çıkarır ve sayfa numarası ile metni ortak tablo olarak verir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 34 ("PDF metni çıkar", pypdf 6.17.0, BSD-3-Clause; taslak paket adı pdf-metin-cikar). PDF/Markdown ve PDF/Word işlevlerinin ortak parçasıdır. Çalışma zamanı bağımlılığı: pypdf 6.17.0 (pypdf-6.17.0-py3-none-any.whl, SHA-256 5bd827266a21553b74d910e350131a6227b72f2ab4209bf372814b8195fa11c5); özgün sarmalama kodu.

Girdi: `{"pdf_base64": Base64}`; tek alan, zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı. Değilse girdi geçersizdir.
- Bayt dizisi `%PDF-` ile başlamalıdır. Belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da metin çıkarma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- Her sayfa için metin `PageObject.extract_text()` ile, varsayılan kipte (düzen kipi kapalı, bağımsız değişkensiz) çıkarılır ve hiçbir değişiklik yapılmadan yazılır (boşluklar, satır sonları aynen).

Çıktı: `{"ok":true,"result":{"table":{"columns":["page","text"],"rows":[["1", metin], ["2", metin], ...]}}}`; `page` 1’den başlayan ondalık tam sayı metni, sayfa sırası belge sırası. Metni olmayan sayfada `text` boş metindir.

- Kurala uymayan girdi bütünüyle INVALID_INPUT; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; pypdf sürümü künyede sabittir.
- Sınır: girdi sınırı 65.536 bayt olduğu için PDF en çok yaklaşık 48 KB olabilir. Taranmış (görüntü) sayfalarda metin yoktur; OCR yapılmaz.

## Elle hesaplanmış örnek

Tek sayfalı, Helvetica (Type1, standart 14 yazı tipi, WinAnsiEncoding) kaynaklı ve içerik akışı `BT /F1 12 Tf 72 720 Td (Merhaba) Tj ET` olan PDF → `{"table":{"columns":["page","text"],"rows":[["1","Merhaba"]]}}`.

Geçersiz: `%PDF-` ile başlamayan bayt dizisi; şifreli PDF; dolgusuz Base64 → INVALID_INPUT, çıkış 2.
