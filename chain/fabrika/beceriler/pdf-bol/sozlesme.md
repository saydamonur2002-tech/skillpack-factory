# pdf-bol 0.1.0 sözleşmesi

Görev: bir PDF belgesini verilen sayfa aralıklarına göre birden çok PDF’e böler (her aralık bir çıktı). Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 2 (iLovePDF "Split PDF", pypdf 6.17.0; not: çok PDF döner, çıktı sınırı dar).

Girdi: `{"pdf_base64": Base64, "ranges": [[ilk, son], ...]}`; iki alan zorunlu. `ranges` 1–100 öğe; her öğe iki JSON tam sayısıdan oluşan dizi, 1 ≤ ilk ≤ son ≤ sayfa sayısı. Aralıklar örtüşebilir ve herhangi bir sırada olabilir.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- Her aralık için ayrı bir yeni `pypdf.PdfWriter()` kurulur, `reader.pages[ilk−1]` … `reader.pages[son−1]` sırayla `add_page` ile eklenir, başka hiçbir şey eklenmez; o aralığın çıktısı `writer.write(akış)` baytlarıdır.

Çıktı: `{"ok":true,"result":{"pdfs": [Base64, ...]}}`; sıra `ranges` sırası.

- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kurala uymayan girdi bütünüyle geçersizdir, kısmi sonuç yok, başka alan yok. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598) künyede sabittir. Doğrulama yöntemi (usta kararı, 2026-12-19): kaynak kıyası, doğruluk düzeyi `sozlesme`.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt.

Geçersiz: `ranges` boş; ilk > son; son sayfa sayısından büyük; `[1]` gibi tek öğeli aralık → INVALID_INPUT, çıkış 2.
