# pdf-birlestir 0.1.0 sözleşmesi

Görev: iki ya da daha çok PDF belgesini verilen sırayla tek PDF’te birleştirir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 1 (iLovePDF "Merge PDF", pypdf 6.17.0, BSD-3-Clause; taslak paket adı pdf-birlestir).

Girdi: `{"pdfs": [Base64, ...]}`; 2–20 öğe, zorunlu.

- Her belge ayrı okunur; birinci belgenin bütün sayfaları sırasıyla, sonra ikincinin, ... yeni yazıcıya eklenir.
- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- PDF yazma: yeni bir `pypdf.PdfWriter()` kurulur, sayfalar aşağıdaki sırayla `writer.add_page(sayfa)` ile eklenir, başka hiçbir şey (üst veri, yer imi, sıkıştırma) eklenmez ya da değiştirilmez; çıktı `writer.write(akış)` baytlarıdır. pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598, `pypdf/_writer.py` `PdfWriter`) künyede sabittir.
- Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`.
- Kurala uymayan girdi bütünüyle INVALID_INPUT; kısmi sonuç yoktur. Başka alan yok. Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- Doğrulama yöntemi (usta kararı, 2026-12-19): beklenen çıktılar pypdf’in ayrı süreçte doğrudan çağrısıyla alınır (kaynak kıyası, doğruluk düzeyi `sozlesme`).
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt olduğu için PDF’ler toplam yaklaşık 48 KB olabilir.

Geçersiz: tek belge; 21 belge; şifreli belge; `%PDF-` ile başlamayan bayt dizisi → INVALID_INPUT, çıkış 2.
