# Excel kümesi, ikinci adım: komut sınıflaması ve gereken paketler

24 Aralık 2026. Sınıflamayı Claude yaptı; usta onaylamadı. Kaynak veri: `komut-sinif.json` (`sinifla.py` üretir).

Komut: 305. Gruplar: a 38 (depodaki paket yapıyor), b 128 (paketi yok), c 98 (pencere işi ya da XLSX'te saklanmıyor), d 41 (menü başlığı ya da aynısı).

**Gereken paket: 86** (bir paket, bir iş).

| # | Paket | İş | Karşıladığı komutlar |
|---|---|---|---|
| 1 | `xlsx-set-cell-alignment` | Bir aralığın yatay/dikey hizasını ve metin kaydırmasını ayarlar. | Metni Kaydır, Sola Hizala, Sağa Hizala, Ortala, İki Yana Hizalanmış, Üste Hizala, Alta Hizala, Dikey Ortala |
| 2 | `xlsx-set-number-format` | Bir aralığın sayı biçimini ayarlar (genel, sayı, para, yüzde, tarih, saat, bilimsel, binlik ayraç). | Para Birimi, Yüzde, Genel, Tarih, Sayı, Bilimsel, Saat, Binlik Ayracı |
| 3 | `xlsx-change-decimal-places` | Bir aralığın sayı biçimindeki ondalık basamak sayısını bir artırır ya da azaltır. | Ondalık Alan Ekle, Ondalık Alan Çıkar |
| 4 | `xlsx-set-cell-borders` | Bir aralığın hücre kenarlıklarını ayarlar. | Hücre Kenarlıklarını Biçimlendir |
| 5 | `xlsx-clear-cell-format` | Bir aralığın biçimini varsayılana döndürür; değerler kalır. | Standart Metin Nitelikleri |
| 6 | `xlsx-set-cell-protection` | Bir aralığın kilitli/gizli koruma özelliğini ayarlar. | Hücre Koruması |
| 7 | `xlsx-set-row-height` | Satır yüksekliğini ayarlar. | Satır Yüksekliği |
| 8 | `xlsx-set-column-width` | Sütun genişliğini ayarlar. | Sütun Genişliği |
| 9 | `xlsx-autofit-row-height` | Satır yüksekliğini içeriğe göre ayarlar. | En Uygun Satır Yüksekliği |
| 10 | `xlsx-autofit-column-width` | Sütun genişliğini içeriğe göre ayarlar. | En Uygun Sütun Genişliği |
| 11 | `xlsx-set-row-visibility` | Satırları gizler ya da gösterir. | Satırı Gizle, Satırı Göster |
| 12 | `xlsx-set-column-visibility` | Sütunları gizler ya da gösterir. | Sütunu Gizle, Sütunu Göster |
| 13 | `xlsx-insert-cells` | Bir aralığa hücre ekler; var olanları aşağı ya da sağa kaydırır. | Hücre Ekle |
| 14 | `xlsx-delete-cells` | Bir aralıktaki hücreleri siler; kalanları yukarı ya da sola kaydırır. | Hücreleri Sil |
| 15 | `xlsx-fill-direction` | Aralığın kenar hücresini aşağı, sağa, yukarı ya da sola doldurur. | Aşağı Doldur, Sağa Doldur, Yukarı Doldur, Sola Doldur |
| 16 | `xlsx-fill-series` | Bir aralığı doğrusal, büyüyen ya da tarih serisiyle doldurur. | Veri Serilerini Doldur: otomatik, Serileri Doldur |
| 17 | `xlsx-fill-across-sheets` | Bir aralığın içeriğini seçilen öteki sayfalara doldurur. | Sayfaları Doldur |
| 18 | `xlsx-fill-random` | Bir aralığı verilen tohumla rastgele sayılarla doldurur. | Rasgele Sayıyla Doldur |
| 19 | `xlsx-formula-to-value` | Bir aralıktaki formülleri saklı değerleriyle değiştirir. | Formülden Değere |
| 20 | `xlsx-copy-formulas` | Bir aralığın yalnız formüllerini başka yere kopyalar. | Sadece Formülü Yapıştır |
| 21 | `xlsx-copy-numbers` | Bir aralığın yalnız sayı değerlerini başka yere kopyalar. | Sadece Numaraları Yapıştır |
| 22 | `xlsx-copy-transposed` | Bir aralığı satır ve sütunları yer değiştirerek kopyalar. | Yer Değiştirilmiş Yapıştır |
| 23 | `xlsx-copy-as-link` | Bir aralığı kaynak hücrelere başvuran formüllerle kopyalar. | Bağlantı Olarak Yapıştır |
| 24 | `xlsx-cycle-reference-type` | Bir hücredeki formülün başvurularını göreli/mutlak türler arasında döndürür. | Hücre Başvuru Türlerini Döndür |
| 25 | `xlsx-insert-current-datetime` | Bir hücreye verilen tarihi ya da saati yazar. | Güncel Tarihi Ekle, Güncel Zamanı Ekle |
| 26 | `xlsx-set-tab-color` | Sayfa sekmesinin rengini ayarlar. | Sayfa Sekme Rengi |
| 27 | `xlsx-import-sheet-from-workbook` | Başka bir çalışma kitabındaki sayfayı ekler. | Dosyadan Sayfa Ekle |
| 28 | `xlsx-set-sheet-view-option` | Sayfanın saklı görünüm seçeneğini ayarlar (başlıklar, ızgara çizgileri, formül gösterimi, sağdan sola). | Başlıkları Göster, Sağdan Sola Sayfa, Izgara Çizgilerini Göster, Formülü Göster |
| 29 | `xlsx-split-panes` | Sayfa görünümünü verilen hücrede bölmelere ayırır. | Pencereyi Böl |
| 30 | `xlsx-protect-workbook-structure` | Çalışma kitabının yapısını (sayfa ekleme, silme, taşıma) korur. | Hesap Tablosu Yapısını Koru |
| 31 | `xlsx-set-calculation-mode` | Çalışma kitabının otomatik/elle hesaplama kipini ayarlar. | Otomatik Hesapla |
| 32 | `xlsx-set-theme` | Çalışma kitabının temasını değiştirir. | Hesap Tablosu Teması |
| 33 | `xlsx-list-named-ranges` | Tanımlı adları listeler. | Adları Yönet |
| 34 | `xlsx-delete-named-range` | Bir tanımlı adı siler. | (iletişim kutusunun parçası) |
| 35 | `xlsx-create-names-from-labels` | Bir aralığın kenar etiketlerinden adlar tanımlar. | İsim Oluştur |
| 36 | `xlsx-list-external-links` | Dış dosyalara bağlantıları listeler. | Dış Bağlantılar |
| 37 | `xlsx-set-page-margins` | Sayfanın yazdırma kenar boşluklarını ayarlar. | Kenar Boşlukları |
| 38 | `xlsx-set-print-scale` | Sayfanın yazdırma ölçeğini ayarlar. | Ölçekleme Katsayısı |
| 39 | `xlsx-set-header-footer` | Sayfanın üst ve alt bilgisini ayarlar (sayfa adı, belge başlığı alanları dahil). | Üst Bilgi ve Alt Bilgi, Sayfa Adı, Belge Başlığı |
| 40 | `xlsx-insert-page-break` | Verilen satırdan ya da sütundan önce elle sayfa sonu ekler. | Satır Sonlandırıcı Ekle, Sütun Sonu Ekle |
| 41 | `xlsx-remove-page-break` | Bir elle sayfa sonunu ya da hepsini kaldırır. | Sayfa Sonlarını Sil, Satır Sonlandırıcıyı Kaldır, Sütun Sonunu Sil |
| 42 | `xlsx-delete-cell-note` | Bir hücrenin ya da sayfanın bütün açıklamalarını siler. | Tüm Açıklamaları Sil, Açıklamayı Sil |
| 43 | `xlsx-set-note-visibility` | Açıklamaların her zaman görünür olup olmadığını ayarlar. | Açıklamayı Göster, Açıklamayı Gizle, Tüm Açıklamaları Gizle |
| 44 | `xlsx-clear-filter` | Bir aralıktaki süzgeç ölçütlerini temizler; süzgeç düğmeleri kalır. | Otomatik Süzgeci Temizle, Süzgeci Sıfırla |
| 45 | `xlsx-remove-filter` | Bir aralıktan otomatik süzgeci kaldırır. | Otomatik Süzgeci Gizle |
| 46 | `xlsx-auto-outline` | Formüllere göre satır/sütun anahattı (gruplama) kurar. | Otomatik Anahat |
| 47 | `xlsx-find-invalid-data` | Veri doğrulama kuralına uymayan hücreleri listeler. | Geçersiz Verileri İşaretle |
| 48 | `xlsx-consolidate-ranges` | Birkaç aralığı tek aralıkta toplam, ortalama vb. ile birleştirir. | Birleştir |
| 49 | `xlsx-add-conditional-format-rule` | Bir aralığa hücre değeri kuralı ekler (küçüktür, eşittir, arasında, metin içerir). | Koşullu Biçimlendirme: Küçüktür, Koşullu Biçimlendirme: Eşittir, Koşullu Biçimlendirme: Arasında, Koşullu Biçimlendirme: Metin İçerir |
| 50 | `xlsx-add-color-scale` | Bir aralığa renk ölçeği koşullu biçimi ekler. | Koşullu Biçimlendirme: Renk Paleti |
| 51 | `xlsx-add-data-bar` | Bir aralığa veri çubuğu koşullu biçimi ekler. | Koşullu Biçimlendirme: Veri Çubuğu |
| 52 | `xlsx-add-icon-set` | Bir aralığa simge kümesi koşullu biçimi ekler. | Koşullu Biçimlendirme: Simge Kümesi |
| 53 | `xlsx-add-date-conditional-format` | Bir aralığa tarih koşullu biçimi ekler. | Koşullu Biçimlendirme: Tarih |
| 54 | `xlsx-list-conditional-formats` | Bir sayfanın koşullu biçim kurallarını listeler. | Koşullu Biçimlendirmeyi Yönet |
| 55 | `xlsx-remove-conditional-format` | Bir koşullu biçim kuralını kaldırır. | (iletişim kutusunun parçası) |
| 56 | `xlsx-remove-table` | Bir Excel tablosunu düz aralığa çevirir. | Tablo Kaldır |
| 57 | `xlsx-set-table-style-options` | Bir tablonun biçem seçeneklerini ayarlar (şeritli satırlar, başlık, toplam satırı). | Tablo Biçem Seçenekleri |
| 58 | `xlsx-pivot-set-filter` | Bir özet tabloya süzgeç uygular. | Özet Tablo Süzgeci |
| 59 | `xlsx-pivot-add-calculated-field` | Bir özet tabloya hesaplanan alan ekler. | Hesaplanan Alan |
| 60 | `xlsx-refresh-pivot-table` | Bir özet tabloyu kaynak veriden yeniden hesaplar. | Özet Tabloyu Yenile |
| 61 | `xlsx-delete-pivot-table` | Bir özet tabloyu siler. | Özet Tabloyu Sil |
| 62 | `xlsx-add-sparkline` | Bir hücreye mini grafik ekler. | Mini Grafik |
| 63 | `xlsx-delete-sparkline` | Bir mini grafiği ya da grubunu siler. | Mini Grafik Sil, Mini Grafik Grubunu Sil |
| 64 | `xlsx-group-sparklines` | Mini grafikleri bir grupta toplar ya da grubu çözer. | Mini Grafikleri Grupla, Mini Grafiklerin Grubunu Çöz |
| 65 | `xlsx-edit-sparkline` | Bir mini grafiğin ya da grubunun veri aralığını ve türünü değiştirir. | Mini Grafiği Düzenle, Mini Grafik Grubunu Düzenle |
| 66 | `xlsx-flip-drawing` | Bir çizim nesnesini yatay ya da dikey çevirir. | Dikey Çevir, Yatay Çevir |
| 67 | `xlsx-set-drawing-anchor` | Bir çizim nesnesinin sabitleyicisini değiştirir (sayfaya, hücreye, hücreyle boyutlanan). | Sabitleyiciyi Değiştir, Sabitle: Sayfaya, Sabitle: Hücreye, Sabitleyici: Hücreye (hücre ile yeniden boyutlandır) |
| 68 | `xlsx-insert-formula-object` | Sayfaya matematik formülü nesnesi ekler. | Formül Nesnesi |
| 69 | `xlsx-export-image` | Bir aralığı ya da grafiği görüntü olarak verir. | Görüntü Olarak Dışa Aktar |
| 70 | `xlsx-goal-seek` | Bir formül hücresini hedef değere getiren girdi değerini bulur. | Hedef Ara |
| 71 | `xlsx-solver` | Kısıtlar altında bir hedef hücreyi en iyileyen değerleri bulur. | Çözücü |
| 72 | `xlsx-multiple-operations` | Bir formülü bir ya da iki değişkenin değer listesiyle tablolaştırır. | Çoklu İşlemler |
| 73 | `xlsx-add-scenario` | Bir aralık için adlı senaryo kaydeder. | Senaryolar |
| 74 | `xlsx-apply-scenario` | Kayıtlı bir senaryonun değerlerini aralığa yazar. | Senaryoyu Seç |
| 75 | `xlsx-import-xml` | Bir XML kaynağını sayfaya eşler. | XML Kaynağı |
| 76 | `table-sample-rows` | Tablodan verilen tohumla örnek satırlar seçer. | Örnekleme |
| 77 | `table-anova` | Gruplar arası varyans analizi (ANOVA) yapar. | Varyans Analizi (ANOVA) |
| 78 | `table-correlation` | Sütunlar arası korelasyon matrisini hesaplar. | Karşılıklı İlişki |
| 79 | `table-covariance` | Sütunlar arası kovaryans matrisini hesaplar. | Kovaryans |
| 80 | `table-exponential-smoothing` | Bir sütuna üstel düzleştirme uygular. | Üstel Yuvarlama |
| 81 | `table-moving-average` | Bir sütunun hareketli ortalamasını hesaplar. | Hareketli Ortalama |
| 82 | `table-paired-t-test` | Eşleştirilmiş t-testi yapar. | Eşleştirilmiş t-testi |
| 83 | `table-f-test` | F-testi yapar. | F-testi |
| 84 | `table-z-test` | Z-testi yapar. | Z-testi |
| 85 | `table-chi-square-test` | Ki-kare testi yapar. | Ki-kare Testi |
| 86 | `table-fourier-analysis` | Bir sütunun ayrık Fourier dönüşümünü hesaplar. | Fourier Analizi |
