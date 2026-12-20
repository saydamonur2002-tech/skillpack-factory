# pdf-sikistir 0.1.0 sözleşmesi

Görev: bir PDF’in yinelenen nesnelerini birleştirip başvurulmayan nesneleri atarak yeniden yazar (kayıpsız küçültme). Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 7 (iLovePDF "Compress PDF", pypdf "akış sıkıştırma, yinelenen nesne silme"; belgede "kısmen").

Kapsam: yalnız yinelenen nesne silme yapılır. Akış sıkıştırma (`compress_content_streams`) yapılmaz, çünkü zlib çıktısı zlib sürümüne göre değişebilir ve aynı girdi her sistemde aynı baytı vermezdi. Görsel küçültme yapılmaz (Pillow lisans listesi dışında).

Girdi: `{"pdf_base64": Base64}`; tek alan, zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- PDF yazma: yeni `pypdf.PdfWriter()`; sayfalar aşağıdaki sırayla `writer.add_page(sayfa)` ile eklenir; başka hiçbir şey eklenmez; çıktı `writer.write(akış)` baytlarıdır. Sayfalar belge sırasıyla; ardından `writer.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)` çağrılır, sonra yazılır.

Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`. Çıktı girdiden büyük olabilir (pypdf yeniden yazımı); bu bir hata değildir.

- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kurala uymayan girdi bütünüyle geçersizdir, kısmi sonuç yok, başka alan yok. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. Doğrulama yöntemi (usta kararı, 2026-12-19): kaynak kıyası, doğruluk düzeyi `sozlesme`.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt.

Geçersiz: `%PDF-` ile başlamayan bayt dizisi; şifreli belge → INVALID_INPUT, çıkış 2.
