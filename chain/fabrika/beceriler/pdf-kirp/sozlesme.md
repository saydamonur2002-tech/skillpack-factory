# pdf-kirp 0.1.0 sözleşmesi

Görev: bir PDF belgesinin seçilen sayfalarının (ya da bütün sayfalarının) görünür alanını (CropBox) verilen dikdörtgene ayarlar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 23 (iLovePDF "Crop PDF", pypdf CropBox; taslak paket adı pdf-kirp).

Girdi: `{"pdf_base64": Base64, "box": {"left": d, "bottom": d, "right": d, "top": d}, "pages": [n, ...] | null}`; üç alan zorunlu, `box` içinde dört alan zorunlu ve başka alan yok.

- `box` değerleri PDF birimi (1/72 inç) ondalık metinlerdir, desen `^-?[0-9]{1,6}(\.[0-9]{1,4})?$`. `left < right` ve `bottom < top` olmalıdır.
- Seçilen her sayfada dikdörtgen sayfanın MediaBox’ı içinde kalmalıdır (`left ≥ mediabox.left`, `bottom ≥ mediabox.bottom`, `right ≤ mediabox.right`, `top ≤ mediabox.top`, kesin ondalık karşılaştırma); değilse girdi geçersizdir.
- `pages`: 1’den başlayan sayfa numaraları dizisi, 1–1000 öğe, her biri JSON tam sayısı ve 1 ≤ n ≤ sayfa sayısı (`true`, `1.0`, `"1"` geçersiz). Sayfa numaraları birbirinden farklı olmalıdır.
- Belgenin bütün sayfaları kendi sırasıyla eklenir; seçilen her sayfada eklemeden önce `sayfa.cropbox = pypdf.generic.RectangleObject([FloatObject(left), FloatObject(bottom), FloatObject(right), FloatObject(top)])` atanır (FloatObject ondalık metinden kurulur).
- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı.
- PDF okuma: bayt dizisi `%PDF-` ile başlamalı; belge `pypdf.PdfReader(akış, strict=False)` ile açılır. Açılamayan, şifreli (`is_encrypted` doğru) ya da sayfası olmayan belge geçersizdir. Okuma ya da yazma sırasında pypdf’in fırlattığı her hata girdiyi geçersiz yapar.
- PDF yazma: yeni bir `pypdf.PdfWriter()` kurulur, sayfalar aşağıdaki sırayla `writer.add_page(sayfa)` ile eklenir, başka hiçbir şey (üst veri, yer imi, sıkıştırma) eklenmez ya da değiştirilmez; çıktı `writer.write(akış)` baytlarıdır. pypdf 6.17.0 (commit c76eed7bdd6c6a6f05dbcfea147bd41d6d21e598, `pypdf/_writer.py` `PdfWriter`) künyede sabittir.
- Çıktı: `{"ok":true,"result":{"pdf_base64": Base64}}`.
- Kurala uymayan girdi bütünüyle INVALID_INPUT; kısmi sonuç yoktur. Başka alan yok. Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar standart §5.2’ye göredir.
- Doğrulama yöntemi (usta kararı, 2026-12-19): beklenen çıktılar pypdf’in ayrı süreçte doğrudan çağrısıyla alınır (kaynak kıyası, doğruluk düzeyi `sozlesme`).
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir. Girdi sınırı 65.536 bayt olduğu için PDF’ler toplam yaklaşık 48 KB olabilir.

Geçersiz: `left` ≥ `right`; MediaBox dışına taşan dikdörtgen; `box` içinde eksik alan; `"1e2"` → INVALID_INPUT, çıkış 2.
