# pdf-filigran 0.1.0 sözleşmesi

Görev: tek sayfalık bir damga PDF’ini, bir PDF belgesinin seçilen sayfalarının (ya da bütün sayfalarının) üstüne ya da altına basar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 22 (iLovePDF "Add watermark", pypdf `merge_page` + özgün katman).

Girdi: `{"pdf_base64": Base64, "stamp_pdf_base64": Base64, "layer": "over"|"under", "pages": [n, ...] | null}`; dört alan zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar. Damga belgesi de aynı kurallarla okunur ve tam 1 sayfa taşımalıdır.
- `pages`: null (bütün sayfalar) ya da 1’den başlayan, birbirinden farklı sayfa numaraları dizisi, 1–1000 öğe, her biri JSON tam sayısı, 1 ≤ n ≤ sayfa sayısı.
- Belgenin bütün sayfaları kendi sırasıyla yeni yazıcıya eklenir; seçilen her sayfada eklemeden önce `sayfa.merge_page(damga_okuyucusu.pages[0], expand=False, over=(layer == "over"))` çağrılır. Damga ölçeklenmez ve kaydırılmaz (iki sayfanın sol alt köşesi çakışır).
- PDF yazma: yeni `pypdf.PdfWriter()`; sayfalar aşağıdaki sırayla `writer.add_page(sayfa)` ile eklenir; başka hiçbir şey eklenmez; çıktı `writer.write(akış)` baytlarıdır.

Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`.

- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kurala uymayan girdi bütünüyle geçersizdir, kısmi sonuç yok, başka alan yok. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. Doğrulama yöntemi (usta kararı, 2026-12-19): kaynak kıyası, doğruluk düzeyi `sozlesme`.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt.

Geçersiz: iki sayfalı damga; `layer` `middle`; yinelenen sayfa numarası; şifreli damga → INVALID_INPUT, çıkış 2.
