# pdf-form-doldur 0.1.0 sözleşmesi

Görev: AcroForm metin alanları olan bir PDF’te verilen alanlara verilen değerleri yazar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 25 (iLovePDF "PDF Forms", pypdf form alanı doldurma).

Girdi: `{"pdf_base64": Base64, "fields": {alan adı: değer, ...}}`; iki alan zorunlu. `fields` 1–200 anahtarlı nesne; değerler metin, her biri 0–1000 karakter; anahtarlar belgedeki tam alan adlarıdır (`reader.get_fields()` anahtarları).

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- Belgede AcroForm olmalıdır (`reader.get_fields()` boş değil). `fields` içindeki her ad belgede bulunmalı ve alanın türü metin (`/FT` = `/Tx`) olmalıdır; bulunmayan ad ya da metin olmayan alan (onay kutusu, seçim, imza) geçersizdir.
- Yazma: `writer = pypdf.PdfWriter(clone_from=reader)`; `writer.update_page_form_field_values(None, fields, auto_regenerate=False)`; çıktı `writer.write(akış)` baytlarıdır. Başka hiçbir şey değiştirilmez (düzleştirme yok).
- Değerler aynen yazılır; biçim, uzunluk sınırı (/MaxLen) ya da doğrulama betiği uygulanmaz.

Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`.

- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kurala uymayan girdi bütünüyle geçersizdir, kısmi sonuç yok, başka alan yok. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. Doğrulama yöntemi (usta kararı, 2026-12-19): kaynak kıyası, doğruluk düzeyi `sozlesme`.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt.

Geçersiz: formu olmayan PDF; belgede olmayan alan adı; onay kutusu alanı; 1001 karakterlik değer; `fields` boş → INVALID_INPUT, çıkış 2.
