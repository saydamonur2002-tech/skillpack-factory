"""Excel kümesi, ikinci adım: paketi olmayan 305 komutun sınıflaması (24 Aralık 2026).
Kullanım: python3 sinifla.py  -> komut-sinif.json ve OZET.md yazar.
Komut adları: LibreOffice CalcCommands.xcu (commit 01777a94...), Türkçe adlar translations (commit da48e72c...); MPL-2.0,
yalnız ad alındı. Sınıflamayı Claude yaptı; usta onaylamadı.
Gruplar: a = depodaki paket yapıyor; b = dosyayı değiştiriyor/üretiyor, paketi yok; c = yalnız açık pencerede iş ya da
XLSX dosyasında saklanmayan iş; d = menü başlığı ya da başka komutun aynısı."""
import json
from collections import Counter, OrderedDict

KOMUTLAR = """Formül Nesnesi | Dikey Çevir | Sayı Biçimi Türü | Yatay Çevir | Temizle | Emsalleri Sil | Bağımlıları İzle | Pencereyi Böl | Bağımlıları Sil | Hücreleri Dondur | Emsali İzle | Emsali Sil | Formüle Dahil Hücleri Göster | Formüle dahil hücreleri gösterme | Doldurma Kipinden Çık | Tüm İzleri Sil | Doldurma Kipi | Geçersiz Verileri İşaretle | İzleri Yenile | İzleri Otomatik Yenile | Hesap Tablosu Teması | Dış Bağlantılar | Hecele | Ad | Giriş Satırı | Sayfa Seç | Sayfa Olayları | Özet Tablo Süzgeci | Sonraki Sayfa | Önceki Sayfa | İlk Sayfa | Son Sayfa | Yakınlaştır | Uzaklaştırma | Kenar Boşlukları | Ölçekleme Katsayısı | Ön İzlemeyi Kapat | Belge İçindeki Konum | Sayfa Biçimi | Seçim Kipi | Referansları Gir | Genişletilmiş Seçim Durumu | Sayfa Sola | Sayfanın Sağına | Sayfanın Sağına Kadar Seç | Üst Blok Kenarına | Alt Blok Kenarına | Sol Blok Kenarına | Sağ Blok Kenarına | Üst Blok Kenarına Kadar Seç | Birleştir | Alt Blok Kenarına Kadar Seç | Ekle veya Düzenle | Özet Tablo Ekle veya Düzenle | Hesaplanan Alan | Sol Blok Kenarına Kadar Seç | İşlev | Sağ Blok Kenarına Kadar Seç | Hedef Ara | Çözücü | Çoklu İşlemler | Sayfaya git | Grafik | Sonraki Korumasız Hücreye | Önceki Korumasız Hücreye | Sütunu Seç | Satırı Seç | Kilidi Kaldırılmış Hücreleri Seç | Sadece Görünür Satırları Seç | Sadece Görünür Sütunları Seç | Koşullu | Koşullu Biçimlendirme: Koşul | Koşullu Biçimlendirme: Küçüktür | Koşullu Biçimlendirme: Eşittir | Koşullu Biçimlendirme: Arasında | Koşullu Biçimlendirme: Metin İçerir | Koşullu Biçimlendirme: Daha Fazla Kural | Koşullu Biçimlendirme | Koşullu Biçimlendirme: Renk Paleti | Koşullu Biçimlendirme: Veri Çubuğu | Koşullu Biçimlendirme: Simge Kümesi | Koşullu Biçimlendirme: Tarih | Yönet | Koşullu Biçimlendirmeyi Yönet | Seçimi Geri Al | Geçerli Hücreye | Veri Alanını Seç | Hücre Düzenleme Kipi | Veri Serilerini Doldur: otomatik | İptal | Dizi Formülü Seç | Sonraki Sayfaya Kadar Seç | Önceki Sayfaya Kadar Seç | Metni Kaydır | Hücre Koruması | Düzenle | Ekle | Hücre Başvuru Türlerini Döndür | Özel Yapıştır | Seçim Listesi | Otomatik Süzgeci Temizle | Hücreleri Sil | Aramayı Tekrarla | Aşağı Doldur | Sağa Doldur | Yukarı Doldur | Sola Doldur | Tek Doldur Düzenle | Sayfaları Doldur | Serileri Doldur | Rasgele Sayıyla Doldur | İstatistik | Örnekleme | Varyans Analizi (ANOVA) | Karşılıklı İlişki | Kovaryans | Üstel Yuvarlama | Hareketli Ortalama | Regresyon | Eşleştirilmiş t-testi | F-testi | Z-testi | Ki-kare Testi | Fourier Analizi | Mini Grafikler | Tablo Biçem Seçenekleri | Tablo | Tablo Kaldır | Mini Grafik | Mini Grafik Sil | Mini Grafik Grubunu Sil | Mini Grafikleri Grupla | Mini Grafiklerin Grubunu Çöz | Mini Grafiği Düzenle | Mini Grafik Grubunu Düzenle | Üst Bilgi ve Alt Bilgi | Veri Doğrulama | Hücre Ekle | Kayıt | Göster | Etiket Tanımla | Açıklamayı Göster | Açıklamayı Gizle | Tüm Açıklamaları Gizle | Tüm Açıklamaları Sil | Açıklamayı Sil | Formül Çubuğu | Başlıkları Göster | Ekran Görüntüsü Ölçeği | Değerleri Vurgula | Sütun/Satır Vurgulama | Gizli Satır/Sütun Göstergesini Göster | Normal Görünüm | Sayfa Sonu | İşlev Listesi | Aralığı Yenile | Sayfa Giriş Alanı | Işbirliği | Açıklama | Hücreleri Temizle | Sayfa Sonlarını Sil | Satır Sonlandırıcı Ekle | Sütun Sonu Ekle | Ölçeği Ayarla | Satır Sonlandırıcıyı Kaldır | Ölçeklendirmeyi Sıfırla | Sütun Sonunu Sil | Satır Ekle | Sütun Ekle | Aşağıya Satırlar Ekle | Sonrasına Sütunlar Ekle | Dosyadan Sayfa Ekle | Adları Yönet | Adlandırılmış Aralık veya İfade Ekle | İsim Oluştur | İsim Ata | Aşağı Hücre Ekle | Sağa Hücre Ekle | Hücreleri Biçimlendir | Satır Yüksekliği | En Uygun Satır Yüksekliği | Satırı Gizle | Satırı Göster | Sütun Genişliği | En Uygun Sütun Genişliği | Sütunu Gizle | Sütunu Göster | Standart Metin Nitelikleri | Metin | En Uygun Sütun Genişliği, doğrudan | Otomatik Hesapla | Hesap Tablosu Yapısını Koru | Senaryolar | Özet Tabloyu Yenile | Özet Tabloyu Sil | Koşulsuz Yeniden Hesapla | Otomatik Giriş | Aralık Tanımla | Aralığı Seç | Akışlar | Akışa devam et | Akışı durdur | Veri Sağlayıcı | Veri Sağlayıcıyı Tazele | XML Kaynağı | Gelişmiş Süzgeç | Süzgeci Sıfırla | Form | Otomatik Anahat | İçe Veri Aktarımını Yenile | Otomatik Süzgeci Gizle | Karıştır | Sayfa Sekme Rengi | Sekme Rengi | İşlev Ekle | Tüm Sayfaları Seç | Tüm Sayfaları Bırak | Sona Sayfa Ekle | Sola Hizala | Sağa Hizala | Ortala | İki Yana Hizalanmış | Üste Hizala | Alta Hizala | Dikey Ortala | Senaryoyu Seç | Grafiği Yeniden Çiz | Sabitleyiciyi Değiştir | Sayı Biçimi | Para Birimi | Yüzde | Genel | Tarih | Sayı | Bilimsel | Saat | Ondalık Alan Ekle | Ondalık Alan Çıkar | Binlik Ayracı | Dış Dosyalara Bağlantılar | Sağdan Sola Sayfa | Sabitle: Sayfaya | Sabitle: Hücreye | Sabitleyici: Hücreye (hücre ile yeniden boyutlandır) | Microsoft Excel Olarak Gönder | OpenDocument Hesap Tablosu Olarak Gönder | Hesap Tablosunu Paylaş | Izgara Çizgilerini Göster | Sayfa Adı | Belge Başlığı | Aç | Formülden Değere | Kes ama Biçimi Koru | Alan Ekle | Algıla | Sayfa Sonu Ekle | Sayfa Sonunu Sil | Hücreleri Doldur | Hesapla | Adlandırılmış Aralıklar ve İfadeler | Sayfa | Daha Fazla Süzgeç | Gönder | Belgeyi Koru | Hücre Kenarlıklarını Biçimlendir | Grup ve Anahat | Satırlar | Sütunlar | Hücre Açıklamaları | Hücreleri Birleştir ve Ayır | Yazdırma Aralıkları | Formülü Göster | Yeni Sayfa Görünümü | Sayfa Görünümünü Kaldır | Sayfa Görünümü Seç | Sayfa Görünümünden Çık | Makro Ata | Emsalleri İşaretle | Bağımlıları İşaretle | Güncel Tarihi Ekle | Güncel Zamanı Ekle | Görüntü Olarak Dışa Aktar | Sadece Yapıştır | Sadece Formülü Yapıştır | Sadece Metni Yapıştır | Sadece Numaraları Yapıştır | Yer Değiştirilmiş Yapıştır | Bağlantı Olarak Yapıştır | Metni İçe Aktar İletişim Penceresini Kullan | Sütun | Satır | Varsayılan | Vurgu 1 | Vurgu 2 | Vurgu 3 | Başlık 1 | Başlık 2 | Kötü | Hata | İyi | Tarafsız | Uyarı | Dipnot | Not | İşlevler Penceresini Aç"""
K = [k.strip() for k in KOMUTLAR.split("|")]

S = {}   # komut -> (grup, hedef, not)
def koy(grup, hedef, notu, *adlar):
    for a in adlar:
        assert a in K, a
        assert a not in S, a
        S[a] = (grup, hedef, notu)

# ---- a: depodaki paket yapıyor (K = kısmi)
koy("a", "xlsx-freeze-panes 0.1.0", "", "Hücreleri Dondur")
koy("a", "xlsx-list-formula-dependencies 0.1.0", "kısmi: yalnız aynı sayfadaki doğrudan emsaller", "Emsali İzle")
koy("a", "xlsx-list-formula-dependencies 0.1.0", "kısmi: bağımlı (ters yön) aramıyor", "Bağımlıları İzle")
koy("a", "xlsx-set-page-layout 0.1.0", "kısmi: yalnız kâğıt boyutu ve yön", "Sayfa Biçimi")
koy("a", "xlsx-create-pivot-table 0.1.0; table-pivot 0.1.0", "kısmi: sabit satış özeti; düzenleme yok", "Özet Tablo Ekle veya Düzenle")
koy("a", "xlsx-write-formula 0.1.1", "kısmi: yalnız basit aritmetik formül", "İşlev", "İşlev Ekle")
koy("a", "xlsx-create-line-chart 0.1.0", "kısmi: yalnız çizgi grafik", "Grafik")
koy("a", "xlsx-add-conditional-format 0.1.0", "kısmi: yalnız büyüktür", "Koşullu Biçimlendirme: Koşul")
koy("a", "xlsx-create-table 0.1.0", "", "Tablo")
koy("a", "xlsx-add-data-validation 0.1.0", "kısmi: yalnız tam sayı aralığı", "Veri Doğrulama")
koy("a", "xlsx-add-cell-note 0.1.0", "", "Açıklama")
koy("a", "xlsx-clear-cell-range 0.1.0", "kısmi: yalnız saklı değerler", "Hücreleri Temizle", "Kes ama Biçimi Koru")
koy("a", "xlsx-insert-rows 0.1.0", "", "Satır Ekle")
koy("a", "xlsx-insert-rows 0.1.0", "kısmi: satırın önüne ekler, sonrasına değil", "Aşağıya Satırlar Ekle")
koy("a", "xlsx-insert-columns 0.1.0", "", "Sütun Ekle")
koy("a", "xlsx-insert-columns 0.1.0", "kısmi: sütunun önüne ekler, sonrasına değil", "Sonrasına Sütunlar Ekle")
koy("a", "xlsx-define-named-range 0.1.0", "", "Adlandırılmış Aralık veya İfade Ekle")
koy("a", "xlsx-define-named-range 0.1.0", "kısmi: veritabanı aralığı değil, ad tanımlar", "Aralık Tanımla")
koy("a", "xlsx-recalculate-workbook 0.1.0", "kısmi: tek sayfa, aritmetik formüller", "Koşulsuz Yeniden Hesapla")
koy("a", "xlsx-filter-range 0.1.0", "kısmi: tek değer süzgeci", "Gelişmiş Süzgeç")
koy("a", "xlsx-add-sheet 0.1.0", "", "Sona Sayfa Ekle")
koy("a", "xlsx-copy-cell-range 0.1.0", "kısmi: yalnız düz metin hücreleri", "Sadece Metni Yapıştır")
koy("a", "linear-regression-baseline 0.1.0", "kısmi: tablo üzerinde, XLSX'e yazmaz", "Regresyon")
koy("a", "xlsx-apply-cell-style 0.1.0", "kısmi: yalnız çalışma kitabında zaten bulunan biçem", "Varsayılan", "Vurgu 1", "Vurgu 2",
    "Vurgu 3", "Başlık 1", "Başlık 2", "Kötü", "Hata", "İyi", "Tarafsız", "Uyarı", "Dipnot", "Not")

# ---- b: dosyayı değiştiriyor ya da üretiyor, paketi yok (hedef = gereken paketin adı)
B = OrderedDict()   # paket -> iş tanımı
def b(paket, is_, *adlar, notu=""):
    B.setdefault(paket, is_)
    koy("b", paket, notu, *adlar)
# temel düzenleme
b("xlsx-set-cell-alignment", "Bir aralığın yatay/dikey hizasını ve metin kaydırmasını ayarlar.", "Sola Hizala", "Sağa Hizala", "Ortala",
  "İki Yana Hizalanmış", "Üste Hizala", "Alta Hizala", "Dikey Ortala", "Metni Kaydır")
b("xlsx-set-number-format", "Bir aralığın sayı biçimini ayarlar (genel, sayı, para, yüzde, tarih, saat, bilimsel, binlik ayraç).",
  "Para Birimi", "Yüzde", "Genel", "Tarih", "Sayı", "Bilimsel", "Saat", "Binlik Ayracı")
b("xlsx-change-decimal-places", "Bir aralığın sayı biçimindeki ondalık basamak sayısını bir artırır ya da azaltır.", "Ondalık Alan Ekle", "Ondalık Alan Çıkar")
b("xlsx-set-cell-borders", "Bir aralığın hücre kenarlıklarını ayarlar.", "Hücre Kenarlıklarını Biçimlendir")
b("xlsx-clear-cell-format", "Bir aralığın biçimini varsayılana döndürür; değerler kalır.", "Standart Metin Nitelikleri")
b("xlsx-set-cell-protection", "Bir aralığın kilitli/gizli koruma özelliğini ayarlar.", "Hücre Koruması")
b("xlsx-set-row-height", "Satır yüksekliğini ayarlar.", "Satır Yüksekliği")
b("xlsx-set-column-width", "Sütun genişliğini ayarlar.", "Sütun Genişliği")
b("xlsx-autofit-row-height", "Satır yüksekliğini içeriğe göre ayarlar.", "En Uygun Satır Yüksekliği", notu="yazı tipi ölçüsü gerekir")
b("xlsx-autofit-column-width", "Sütun genişliğini içeriğe göre ayarlar.", "En Uygun Sütun Genişliği", notu="yazı tipi ölçüsü gerekir")
b("xlsx-set-row-visibility", "Satırları gizler ya da gösterir.", "Satırı Gizle", "Satırı Göster")
b("xlsx-set-column-visibility", "Sütunları gizler ya da gösterir.", "Sütunu Gizle", "Sütunu Göster")
b("xlsx-insert-cells", "Bir aralığa hücre ekler; var olanları aşağı ya da sağa kaydırır.", "Hücre Ekle")
b("xlsx-delete-cells", "Bir aralıktaki hücreleri siler; kalanları yukarı ya da sola kaydırır.", "Hücreleri Sil")
b("xlsx-fill-direction", "Aralığın kenar hücresini aşağı, sağa, yukarı ya da sola doldurur.", "Aşağı Doldur", "Sağa Doldur", "Yukarı Doldur", "Sola Doldur")
b("xlsx-fill-series", "Bir aralığı doğrusal, büyüyen ya da tarih serisiyle doldurur.", "Serileri Doldur", "Veri Serilerini Doldur: otomatik")
b("xlsx-fill-across-sheets", "Bir aralığın içeriğini seçilen öteki sayfalara doldurur.", "Sayfaları Doldur")
b("xlsx-fill-random", "Bir aralığı verilen tohumla rastgele sayılarla doldurur.", "Rasgele Sayıyla Doldur", notu="belirlenimlilik için tohum girdisi zorunlu")
b("xlsx-formula-to-value", "Bir aralıktaki formülleri saklı değerleriyle değiştirir.", "Formülden Değere")
b("xlsx-copy-formulas", "Bir aralığın yalnız formüllerini başka yere kopyalar.", "Sadece Formülü Yapıştır")
b("xlsx-copy-numbers", "Bir aralığın yalnız sayı değerlerini başka yere kopyalar.", "Sadece Numaraları Yapıştır")
b("xlsx-copy-transposed", "Bir aralığı satır ve sütunları yer değiştirerek kopyalar.", "Yer Değiştirilmiş Yapıştır")
b("xlsx-copy-as-link", "Bir aralığı kaynak hücrelere başvuran formüllerle kopyalar.", "Bağlantı Olarak Yapıştır")
b("xlsx-cycle-reference-type", "Bir hücredeki formülün başvurularını göreli/mutlak türler arasında döndürür.", "Hücre Başvuru Türlerini Döndür")
b("xlsx-insert-current-datetime", "Bir hücreye verilen tarihi ya da saati yazar.", "Güncel Tarihi Ekle", "Güncel Zamanı Ekle", notu="belirlenimlilik için tarih girdi olarak verilir")
# sayfa ve çalışma kitabı
b("xlsx-set-tab-color", "Sayfa sekmesinin rengini ayarlar.", "Sayfa Sekme Rengi")
b("xlsx-import-sheet-from-workbook", "Başka bir çalışma kitabındaki sayfayı ekler.", "Dosyadan Sayfa Ekle")
b("xlsx-set-sheet-view-option", "Sayfanın saklı görünüm seçeneğini ayarlar (başlıklar, ızgara çizgileri, formül gösterimi, sağdan sola).",
  "Başlıkları Göster", "Izgara Çizgilerini Göster", "Formülü Göster", "Sağdan Sola Sayfa")
b("xlsx-split-panes", "Sayfa görünümünü verilen hücrede bölmelere ayırır.", "Pencereyi Böl")
b("xlsx-protect-workbook-structure", "Çalışma kitabının yapısını (sayfa ekleme, silme, taşıma) korur.", "Hesap Tablosu Yapısını Koru")
b("xlsx-set-calculation-mode", "Çalışma kitabının otomatik/elle hesaplama kipini ayarlar.", "Otomatik Hesapla")
b("xlsx-set-theme", "Çalışma kitabının temasını değiştirir.", "Hesap Tablosu Teması")
b("xlsx-list-named-ranges", "Tanımlı adları listeler.", "Adları Yönet")
b("xlsx-delete-named-range", "Bir tanımlı adı siler.", notu="Adları Yönet iletişim kutusunun silme işi")
b("xlsx-create-names-from-labels", "Bir aralığın kenar etiketlerinden adlar tanımlar.", "İsim Oluştur")
b("xlsx-list-external-links", "Dış dosyalara bağlantıları listeler.", "Dış Bağlantılar")
# yazdırma
b("xlsx-set-page-margins", "Sayfanın yazdırma kenar boşluklarını ayarlar.", "Kenar Boşlukları")
b("xlsx-set-print-scale", "Sayfanın yazdırma ölçeğini ayarlar.", "Ölçekleme Katsayısı")
b("xlsx-set-header-footer", "Sayfanın üst ve alt bilgisini ayarlar (sayfa adı, belge başlığı alanları dahil).", "Üst Bilgi ve Alt Bilgi", "Sayfa Adı", "Belge Başlığı")
b("xlsx-insert-page-break", "Verilen satırdan ya da sütundan önce elle sayfa sonu ekler.", "Satır Sonlandırıcı Ekle", "Sütun Sonu Ekle")
b("xlsx-remove-page-break", "Bir elle sayfa sonunu ya da hepsini kaldırır.", "Satır Sonlandırıcıyı Kaldır", "Sütun Sonunu Sil", "Sayfa Sonlarını Sil")
# açıklamalar
b("xlsx-delete-cell-note", "Bir hücrenin ya da sayfanın bütün açıklamalarını siler.", "Açıklamayı Sil", "Tüm Açıklamaları Sil")
b("xlsx-set-note-visibility", "Açıklamaların her zaman görünür olup olmadığını ayarlar.", "Açıklamayı Göster", "Açıklamayı Gizle", "Tüm Açıklamaları Gizle")
# süzgeç, anahat, doğrulama
b("xlsx-clear-filter", "Bir aralıktaki süzgeç ölçütlerini temizler; süzgeç düğmeleri kalır.", "Otomatik Süzgeci Temizle", "Süzgeci Sıfırla")
b("xlsx-remove-filter", "Bir aralıktan otomatik süzgeci kaldırır.", "Otomatik Süzgeci Gizle")
b("xlsx-auto-outline", "Formüllere göre satır/sütun anahattı (gruplama) kurar.", "Otomatik Anahat")
b("xlsx-find-invalid-data", "Veri doğrulama kuralına uymayan hücreleri listeler.", "Geçersiz Verileri İşaretle")
b("xlsx-consolidate-ranges", "Birkaç aralığı tek aralıkta toplam, ortalama vb. ile birleştirir.", "Birleştir")
# koşullu biçimlendirme
b("xlsx-add-conditional-format-rule", "Bir aralığa hücre değeri kuralı ekler (küçüktür, eşittir, arasında, metin içerir).",
  "Koşullu Biçimlendirme: Küçüktür", "Koşullu Biçimlendirme: Eşittir", "Koşullu Biçimlendirme: Arasında", "Koşullu Biçimlendirme: Metin İçerir")
b("xlsx-add-color-scale", "Bir aralığa renk ölçeği koşullu biçimi ekler.", "Koşullu Biçimlendirme: Renk Paleti")
b("xlsx-add-data-bar", "Bir aralığa veri çubuğu koşullu biçimi ekler.", "Koşullu Biçimlendirme: Veri Çubuğu")
b("xlsx-add-icon-set", "Bir aralığa simge kümesi koşullu biçimi ekler.", "Koşullu Biçimlendirme: Simge Kümesi")
b("xlsx-add-date-conditional-format", "Bir aralığa tarih koşullu biçimi ekler.", "Koşullu Biçimlendirme: Tarih")
b("xlsx-list-conditional-formats", "Bir sayfanın koşullu biçim kurallarını listeler.", "Koşullu Biçimlendirmeyi Yönet")
b("xlsx-remove-conditional-format", "Bir koşullu biçim kuralını kaldırır.", notu="Yönet iletişim kutusunun silme işi")
# tablo, özet tablo, grafik, mini grafik
b("xlsx-remove-table", "Bir Excel tablosunu düz aralığa çevirir.", "Tablo Kaldır")
b("xlsx-set-table-style-options", "Bir tablonun biçem seçeneklerini ayarlar (şeritli satırlar, başlık, toplam satırı).", "Tablo Biçem Seçenekleri")
b("xlsx-pivot-set-filter", "Bir özet tabloya süzgeç uygular.", "Özet Tablo Süzgeci")
b("xlsx-pivot-add-calculated-field", "Bir özet tabloya hesaplanan alan ekler.", "Hesaplanan Alan")
b("xlsx-refresh-pivot-table", "Bir özet tabloyu kaynak veriden yeniden hesaplar.", "Özet Tabloyu Yenile")
b("xlsx-delete-pivot-table", "Bir özet tabloyu siler.", "Özet Tabloyu Sil")
b("xlsx-add-sparkline", "Bir hücreye mini grafik ekler.", "Mini Grafik")
b("xlsx-delete-sparkline", "Bir mini grafiği ya da grubunu siler.", "Mini Grafik Sil", "Mini Grafik Grubunu Sil")
b("xlsx-group-sparklines", "Mini grafikleri bir grupta toplar ya da grubu çözer.", "Mini Grafikleri Grupla", "Mini Grafiklerin Grubunu Çöz")
b("xlsx-edit-sparkline", "Bir mini grafiğin ya da grubunun veri aralığını ve türünü değiştirir.", "Mini Grafiği Düzenle", "Mini Grafik Grubunu Düzenle")
b("xlsx-flip-drawing", "Bir çizim nesnesini yatay ya da dikey çevirir.", "Dikey Çevir", "Yatay Çevir")
b("xlsx-set-drawing-anchor", "Bir çizim nesnesinin sabitleyicisini değiştirir (sayfaya, hücreye, hücreyle boyutlanan).",
  "Sabitleyiciyi Değiştir", "Sabitle: Sayfaya", "Sabitle: Hücreye", "Sabitleyici: Hücreye (hücre ile yeniden boyutlandır)")
b("xlsx-insert-formula-object", "Sayfaya matematik formülü nesnesi ekler.", "Formül Nesnesi", notu="gömülü nesne; XLSX'te karşılığı dar")
b("xlsx-export-image", "Bir aralığı ya da grafiği görüntü olarak verir.", "Görüntü Olarak Dışa Aktar", notu="çizim (render) gerekir")
# hesap ve çözümleme
b("xlsx-goal-seek", "Bir formül hücresini hedef değere getiren girdi değerini bulur.", "Hedef Ara")
b("xlsx-solver", "Kısıtlar altında bir hedef hücreyi en iyileyen değerleri bulur.", "Çözücü")
b("xlsx-multiple-operations", "Bir formülü bir ya da iki değişkenin değer listesiyle tablolaştırır.", "Çoklu İşlemler")
b("xlsx-add-scenario", "Bir aralık için adlı senaryo kaydeder.", "Senaryolar")
b("xlsx-apply-scenario", "Kayıtlı bir senaryonun değerlerini aralığa yazar.", "Senaryoyu Seç")
b("xlsx-import-xml", "Bir XML kaynağını sayfaya eşler.", "XML Kaynağı", notu="yalnız girdi olarak verilen XML; ağdan çekmez")
for paket, is_, ad in (("table-sample-rows", "Tablodan verilen tohumla örnek satırlar seçer.", "Örnekleme"),
                       ("table-anova", "Gruplar arası varyans analizi (ANOVA) yapar.", "Varyans Analizi (ANOVA)"),
                       ("table-correlation", "Sütunlar arası korelasyon matrisini hesaplar.", "Karşılıklı İlişki"),
                       ("table-covariance", "Sütunlar arası kovaryans matrisini hesaplar.", "Kovaryans"),
                       ("table-exponential-smoothing", "Bir sütuna üstel düzleştirme uygular.", "Üstel Yuvarlama"),
                       ("table-moving-average", "Bir sütunun hareketli ortalamasını hesaplar.", "Hareketli Ortalama"),
                       ("table-paired-t-test", "Eşleştirilmiş t-testi yapar.", "Eşleştirilmiş t-testi"),
                       ("table-f-test", "F-testi yapar.", "F-testi"), ("table-z-test", "Z-testi yapar.", "Z-testi"),
                       ("table-chi-square-test", "Ki-kare testi yapar.", "Ki-kare Testi"),
                       ("table-fourier-analysis", "Bir sütunun ayrık Fourier dönüşümünü hesaplar.", "Fourier Analizi")):
    b(paket, is_, ad)

# ---- d: menü başlığı ya da başka komutun aynısı
for ad, ayni in (("Sayı Biçimi Türü", "Sayı Biçimi"), ("Sayı Biçimi", "menü: Para Birimi, Yüzde, Genel, Tarih, Sayı, Bilimsel, Saat"),
                 ("Ad", "menü: Adlandırılmış Aralıklar ve İfadeler"), ("Adlandırılmış Aralıklar ve İfadeler", "menü: Adları Yönet, Adlandırılmış Aralık veya İfade Ekle"),
                 ("Ekle veya Düzenle", "Özet Tablo Ekle veya Düzenle"), ("Koşullu", "menü: Koşullu Biçimlendirme"),
                 ("Koşullu Biçimlendirme", "menü: koşullu biçimlendirme komutları"), ("Koşullu Biçimlendirme: Daha Fazla Kural", "iletişim kutusu: koşullu biçim kuralı paketleri"),
                 ("Yönet", "Koşullu Biçimlendirmeyi Yönet"), ("Düzenle", "menü başlığı (hangi alt menü olduğu addan belli değil)"),
                 ("Ekle", "menü başlığı (hangi alt menü olduğu addan belli değil)"), ("Özel Yapıştır", "iletişim kutusu: Sadece ... Yapıştır komutları"),
                 ("Sadece Yapıştır", "menü: Sadece Formülü/Metni/Numaraları Yapıştır"), ("İstatistik", "menü: istatistik komutları"),
                 ("Mini Grafikler", "menü: mini grafik komutları"), ("Aşağı Hücre Ekle", "Hücre Ekle"), ("Sağa Hücre Ekle", "Hücre Ekle"),
                 ("Hücreleri Biçimlendir", "iletişim kutusu: hizalama, sayı biçimi, kenarlık, koruma paketleri"),
                 ("En Uygun Sütun Genişliği, doğrudan", "En Uygun Sütun Genişliği"), ("Metin", "menü başlığı"), ("Sekme Rengi", "Sayfa Sekme Rengi"),
                 ("Dış Dosyalara Bağlantılar", "Dış Bağlantılar"), ("Alan Ekle", "menü: Sayfa Adı, Belge Başlığı, Güncel Tarihi Ekle"),
                 ("Algıla", "menü: Emsali İzle, Bağımlıları İzle"), ("Sayfa Sonu Ekle", "menü: Satır Sonlandırıcı Ekle, Sütun Sonu Ekle"),
                 ("Sayfa Sonunu Sil", "menü: Satır Sonlandırıcıyı Kaldır, Sütun Sonunu Sil"), ("Hücreleri Doldur", "menü: doldurma komutları"),
                 ("Hesapla", "menü: Koşulsuz Yeniden Hesapla, Otomatik Hesapla"), ("Sayfa", "menü başlığı"), ("Daha Fazla Süzgeç", "menü: Gelişmiş Süzgeç, Süzgeci Sıfırla"),
                 ("Gönder", "menü başlığı"), ("Belgeyi Koru", "menü: Hesap Tablosu Yapısını Koru"), ("Grup ve Anahat", "menü: Otomatik Anahat"),
                 ("Satırlar", "menü başlığı"), ("Sütunlar", "menü başlığı"), ("Hücre Açıklamaları", "menü: açıklama komutları"),
                 ("Hücreleri Birleştir ve Ayır", "menü: var olan xlsx-merge-cells, xlsx-unmerge-cells"), ("Yazdırma Aralıkları", "menü: var olan xlsx-set-print-area"),
                 ("Sütun", "menü başlığı"), ("Satır", "menü başlığı"), ("Temizle", "adından hangi temizleme olduğu belli değil; Hücreleri Temizle sayıldı")):
    koy("d", ayni, "", ad)

# ---- c: geri kalan her şey (yalnız açık pencerede iş, ya da XLSX dosyasında saklanmayan iş)
C_NOT = {"Hecele": "XLSX'te heceleme özelliği saklanmaz", "Sayfa Olayları": "makro gerekir; XLSX makro taşımaz", "Makro Ata": "makro gerekir; XLSX makro taşımaz",
         "Etiket Tanımla": "etiket aralıkları XLSX'te saklanmaz", "Akışlar": "canlı veri akışı; ağ", "Akışa devam et": "canlı veri akışı; ağ",
         "Akışı durdur": "canlı veri akışı; ağ", "Veri Sağlayıcı": "dış veri; ağ", "Veri Sağlayıcıyı Tazele": "dış veri; ağ",
         "İçe Veri Aktarımını Yenile": "dış veri", "Aralığı Yenile": "dış veri", "Microsoft Excel Olarak Gönder": "e-posta; ağ",
         "OpenDocument Hesap Tablosu Olarak Gönder": "e-posta; ağ", "Hesap Tablosunu Paylaş": "ortak çalışma oturumu", "Işbirliği": "ortak çalışma oturumu",
         "Kayıt": "adından ne olduğu belli değil; değişiklik kaydı sayıldı", "Göster": "adından ne olduğu belli değil", "Karıştır": "adından ne olduğu belli değil",
         "Emsalleri Sil": "izleme okları ekranda çizilir", "Bağımlıları Sil": "izleme okları ekranda çizilir", "Emsali Sil": "izleme okları ekranda çizilir",
         "Tüm İzleri Sil": "izleme okları ekranda çizilir", "İzleri Yenile": "izleme okları ekranda çizilir", "İzleri Otomatik Yenile": "izleme okları ekranda çizilir",
         "Emsalleri İşaretle": "seçim", "Bağımlıları İşaretle": "seçim"}
for a in K:
    if a not in S:
        S[a] = ("c", "", C_NOT.get(a, "açık pencerede iş: seçme, gezinme, görünüm ya da iletişim kutusu"))

assert len(K) == len(set(K)), [k for k, n in Counter(K).items() if n > 1]
say = Counter(g for g, _, _ in S.values())
json.dump({"komut_sayisi": len(K), "gruplar": dict(say), "gereken_paket_sayisi": len(B), "gereken_paketler": B,
           "komutlar": [{"komut": k, "grup": S[k][0], "hedef": S[k][1], "not": S[k][2]} for k in K]},
          open("komut-sinif.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("komut:", len(K), "| gruplar:", dict(sorted(say.items())), "| gereken paket:", len(B))
print("a kısmi:", sum(1 for g, _, n in S.values() if g == "a" and n.startswith("kısmi")), "| a paketleri:", len({p for g, h, _ in S.values() if g == "a" for p in h.split("; ")}))
