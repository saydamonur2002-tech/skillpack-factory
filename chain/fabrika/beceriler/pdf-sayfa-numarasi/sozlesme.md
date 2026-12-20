# pdf-sayfa-numarasi 0.1.0 sözleşmesi

Görev: bir PDF belgesinin her sayfasına Helvetica yazı tipiyle sayfa numarası basar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 21 (iLovePDF "Add page numbers", pypdf + özgün içerik akışı, Helvetica; reportlab gerekmez).

Girdi: `{"pdf_base64": Base64, "position": "bottom-left"|"bottom-center"|"bottom-right", "start": tam sayı, "font_size": tam sayı, "margin": tam sayı}`; beşi de zorunlu; `start` 0–999999, `font_size` 6–72, `margin` 0–200 (JSON tam sayıları, bool değil).

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- Her sayfa i (0’dan) için numara metni `str(start + i)` (ASCII rakamlar). Helvetica’da her rakamın genişliği 556/1000 em olduğundan metin genişliği `w = uzunluk × 556 × font_size / 1000` (kesin ondalık).
- Konum, sayfanın MediaBox’ına göre (döndürme yok sayılır): MediaBox değerleri pypdf’in okuduğu sayılardan `Decimal(str(değer))` ile alınır; `sol, alt, sağ` = mediabox.left, mediabox.bottom, mediabox.right. `y = alt + margin`. `x`: bottom-left `sol + margin`; bottom-center `(sol + sağ)/2 − w/2`; bottom-right `sağ − margin − w`.
- Sayı yazımı: x ve y 3 kesir basamağına `ROUND_HALF_EVEN` ile yuvarlanır, sondaki sıfırlar ve gereksiz nokta atılır, üs gösterimi yok, `-0` yazılmaz (`72.000` → `72`, `297.665` → `297.665`, `0.500` → `0.5`).
- Katman: `pypdf.PageObject.create_blank_page(width=sayfa.mediabox.width, height=sayfa.mediabox.height)` ile boş sayfa kurulur; kaynaklarına `/Font << /SPNum << /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >> >>` ve içerik akışı olarak tam şu baytlar (ASCII) konur: `q BT /SPNum <font_size> Tf <x> <y> Td (<numara>) Tj ET Q` (tek boşluklarla, sonda satır sonu yok). Sonra `sayfa.merge_page(katman, expand=False, over=True)`.
- PDF yazma: yeni `pypdf.PdfWriter()`; sayfalar aşağıdaki sırayla `writer.add_page(sayfa)` ile eklenir; başka hiçbir şey eklenmez; çıktı `writer.write(akış)` baytlarıdır. Sayfalar belge sırasıyla, her biri numara basıldıktan sonra.

Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`.

- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kurala uymayan girdi bütünüyle geçersizdir, kısmi sonuç yok, başka alan yok. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. Doğrulama yöntemi (usta kararı, 2026-12-19): kaynak kıyası, doğruluk düzeyi `sozlesme`.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt.

Geçersiz: `position` `top-center`; `font_size` 5 ya da 73; `start` -1; `margin` 201 → INVALID_INPUT, çıkış 2.
