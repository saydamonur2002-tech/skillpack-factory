# pdf-onar 0.1.0 sözleşmesi

Görev: bozuk ya da düzensiz bir PDF’i pypdf’in gevşek okumasıyla açar ve bütün sayfalarını temiz bir PDF olarak yeniden yazar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 8 (iLovePDF "Repair PDF", pypdf gevşek okuma + yeniden yazma; not: onarım garantisi yok).

Girdi: `{"pdf_base64": Base64}`; tek alan, zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- PDF yazma: yeni `pypdf.PdfWriter()`; sayfalar aşağıdaki sırayla `writer.add_page(sayfa)` ile eklenir; başka hiçbir şey eklenmez; çıktı `writer.write(akış)` baytlarıdır. Sayfalar belge sırasıyla.
- Onarım garantisi yoktur: pypdf’in `strict=False` ile açamadığı belge geçersizdir. Sayfa ağacı dışındaki içerik (yer imleri, üst veri, form) yazılmaz.

Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`.

- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kurala uymayan girdi bütünüyle geçersizdir, kısmi sonuç yok, başka alan yok. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. Doğrulama yöntemi (usta kararı, 2026-12-19): kaynak kıyası, doğruluk düzeyi `sozlesme`.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt.

Geçersiz: `%PDF-` ile başlamayan bayt dizisi; şifreli belge; pypdf’in açamadığı bayt dizisi → INVALID_INPUT, çıkış 2.
