# SkillPack — Dinamik Arayüz & Görünüm Mimarisi / v1.2

**Kapsam:** P-PAT-6 eşleme kataloğu · 17 kategori · 241 görev · 9 koordinatör alanı.

**Mimari karar (kullanıcı onayı, 27.12.2026): Tauri, tek ana kullanıcı arayüzü kabuğu olarak seçildi.**

Bu belge, [özgün eşleme kataloğunu](00-ana-katalog.md) değiştirmeden tamamlayan arayüz tasarım ekidir. Görev adları ve yerel bağlantıları Linear'dan aktarılmış olan katalogla aynı; arayüz türleri 27 Aralık 2026 tarihli `SkillPack_Temporal_Arayuz_Katalogu.pdf` tasarımına birebir göre korunmuştur. Aşağıdaki renderer profili ve şablon anahtarları yeni tasarım eşlemesidir: henüz uygulanmış veya test edilmiş yazılım değildir.

## 1. Hafızadan geri kazanılan mimari karar

- Her görevin ayrı bir uygulama kurulumu yok: **tek ana uygulama**, ortak sohbet/ses/komut girişi ve görev bazında dinamik çalışma alanı.
- Kullanıcıya Siri tipi doğal komut katmanı ve gerektiğinde doğrudan ekran açma yolu; dil katmanı ve beceri yürütümü birbirinden ayrılır.
- Temporal, koordinatörlerin ve SkillPack işlerinin yürütme merkezidir; ekran çizmez. Ayrı görevler ayrı Workflow yürütümleri olarak eşzamanlı çalışabilir; kaynak ve yetki sınırları korunur.
- Mevcut fabrika becerileri, üretilecek beceriler ve Drive'daki izinli beceri araçları yeniden kullanılabilir; UI bunları kayıtlı sözleşme üzerinden çağırır.
- Kullanıcının deterministik tasarım yönelimi gereği ekran türü ve şablon seçimi çalışma anında tahmine bırakılmaz: `task_id` üzerinden statik kayıt ve sabit sürümlü şema seçilir. LLM varsa sohbet yardımcı katmanında kalır, UI/Activity seçimine tek başına yetki vermez.
- Daha önce konuşulan RAR görev parçalama/sıralama yaklaşımı ayrı planlama katmanıdır; ekran motoru veya Temporal yerine geçmez. DivKit kart modeli daha önce konuşulmuştur ancak tek kesin seçilmiş UI motoru olduğu doğrulanmadı.

```mermaid
flowchart TD
    U["Kullanıcı: sohbet / ses / doğrudan giriş"]
    L["Dil arayüzü: komut → task_id + girdi"]
    R["Statik görev kaydı: şema, ui_kind, template, renderer"]
    T["Temporal: Workflow / kuyruk"]
    K["Koordinatör → Worker → SkillPack Activity"]
    V["Tauri: WebView + kayıtlı renderer"]
    O["Çıktı, durum ve izinli etkileşim"]
    U --> L --> R
    R --> T --> K --> O --> V
    R --> V
    V --> U
    V -. "onay / iptal / durum sorgusu" .-> T
```

## 2. Görünümün çalıştırılacağı mimari

Linear [PAT-251](https://linear.app/patagonya/issue/PAT-251/mimari-ve-sp03-lisans-filtresi-4-katmanli-skillpack-cekirdek-eslemesi) mevcut dört katman için açık lisanslı çekirdek adayları tanımlar. Adaylar ile kesin tasarım kararları ayrıdır:

| Katman | Kullanım | PAT-251 adayları / not |
|---|---|---|
| Ortak sohbet kabuğu | Tek giriş, komut geçmişi, dinamik görev oturumları | **Tauri seçildi.** Textual/Ratatui yalnız isteğe bağlı terminal alternatifi. |
| Dil arayüzü | Komutu ayrıştırır, `task_id` ve izinli girdiler üretir | jsonschema; byacc/flex kurallı ayrıştırma adayları. llama.cpp/Outlines ancak yardımcı model opsiyonu; UI yönlendirmesi statik. |
| Koordinatör | Tek iş sözleşmesi, kuyruk, DAG, izolasyon | Skillchain/kafes ve Temporal; PAT-251 NetworkX ve nsjail adaylarına yer verir. Temporal ile iş akışı bütünleşmesi tasarımdır. |
| Dinamik UI | Kayıtlı widget/form/editör/tarayıcı; sonuç gösterimi | Tauri WebView içinde ortak HTML/CSS/JavaScript arayüz. JSON Forms şema tabanlı web form adaptörü adayı; Apache ECharts ve Vega-Lite grafik adayları. |

**Seçilen sunum modeli:** Tauri tek ana uygulama kabuğudur. Tauri 2 ana sürüm ailesi masaüstü (Linux/Windows/macOS) ve mobil (Android/iOS) hedefleri için başlangıç çizgisidir; kesin sürüm ve bütün platform uyumlulukları prototipte sabitlenip test edilecektir. Flutter artık aktif kabuk değildir; yalnız önceki aday olarak kalır. Terminal arayüzü gerekirse Textual/Ratatui ayrı alternatif olabilir. Tcl/Tk/X11 Athena klasik karşılıklardır.

- **Ön yüz:** WebView içinde ortak HTML/CSS/JS veya seçilecek uyumlu ön yüz kütüphanesi. `task_id` → izinli `ui_template` → kayıtlı renderer; altı ekran türü aynı kabuk içinde açılır.
- **Rust köprüsü:** Tauri IPC komutları ile sınırlı, doğrulanan ve açıkça izinli iş isteği/durum/onay/iptal uçları. Worker ve Temporal üzerinde ayrı yetki denetimi; ham shell komutu, geniş dosya yetkisi veya sınırsız sistem API aktarımı yok.
- **Tarayıcı sınırı:** Güvenilmeyen internet içeriği ayrı, ayrıcalıksız oturumda gösterilir; Tauri komutlarına erişimi olmaz. Ana uygulamanın ayrıcalıklı WebView'ına dış içerik enjekte edilmez. CSP, platforma özel capability ve scope politikaları uygulanmalıdır.
- **Çalıştırma:** Ortak `input_schema`, `output_schema`, `ui_schema` ve `ui_template` sözleşmesi; Temporal ve SkillPack Worker'ları mevcut yürütme katmanı olarak ayrı kalır. Tauri bir yürütme merkezi değil, kullanıcı kabuğu ve izinli köprüdür.
- **Platform farkı:** Mobilde her Linux sistem/cihaz becerisinin yerel olarak çalışacağı varsayılmaz; uygun işletim sistemi izinleri, uzak Worker veya açıkça desteklenmeyen durum ile çözülür. Uzman editör motorları, ön yüz framework'ü ve tam sürüm pinleri henüz seçilmemiştir.

## 3. Altı temel ekran mimarisi

| Önceki UI türü | `ui_architecture` | Görünüm ve yerleşim | Adet |
|---|---|---|---:|
| WIDGET | `schema-card` | Sohbet içinde veya dinamik panelde küçük, yeniden kullanılabilir kart; gerektiğinde genişlet. | 62 |
| UYGULAMA | `workspace` | Aynı uygulama kabuğunda tam çalışma alanı; görev sekmesi, araç alanı ve uzman görüntüleyici/editör. | 120 |
| FORM | `schema-form` | Zorunlu alanlar, adım/sihirbaz, doğrulama, önizleme, onay. | 35 |
| ARKA PLAN | `job-status` | Ayrı ekran açmaz; ortak iş kartı ve bildirim. | 13 |
| TARAYICI | `web-session` | İzinli tarayıcı oturumu, gezinme, arama ve kaynak sonuçları. | 6 |
| SOHBET | `conversation` | Komut/ses ve doğrudan yanıt; gerekirse sistem köprüsü. | 5 |

Mobilde görev alanı tek sütun veya tam ekran; masaüstünde sekme/yan panel. Birden fazla görev oturumu bir arada tutulur, her biri kendi `job_id`/`workflow_id` ve görüntü durumuna sahip olur. Widget ana uygulama içi bileşendir, OS ana ekran widget'ı olduğu anlamına gelmez.

## 4. Yeniden kullanılabilir renderer profilleri

Her görevin türünün yanında ayrı bir renderer profili bulunur. Aynı profilin birçok işte kullanılması, yeni aplikasyon veya yeni motor üretilmesini gerektirmez. Aşağıdaki aday teknoloji eşlemesi bir tasarım önerisidir; lisans/sürüm ve gereksinim testleri yapılmadan pakete dahil edilmez.

| `renderer_profile` | Mimari | Adaptör / uygulama sınırı | Görev |
|---|---|---|---:|
| `form-schema` | Şema ve alan doğrulama | Tauri WebView: PAT-251 JSON Forms adayı; statik bileşen kaydı ve doğrulanmış şema. | 35 |
| `card-schema` | Dinamik kart | Tauri WebView içindeki kayıtlı web bileşenleri; içerik, izinli şema üzerinden. | 23 |
| `job-status` | İş durumu | Aynı kabukta ortak durum kartı; Temporal'dan durum ve sonuç referansları. | 13 |
| `browser-session` | Web araştırma/gösterim | İzinli ve ayrıcalıksız tarayıcı oturumu; Tauri ana WebView'dan ayrılmış, IPC yetkisi yok. Kullanıcı sitesi güvenilir kod gibi çalıştırılmaz. | 6 |
| `chat-text` | Sohbet/komut | Siri tipi metin/ses görünümü; metin çıktı ve terminal gösterimi. Textual/Ratatui TUI alternatifidir. | 4 |
| `document-pages` | Belge/sayfa editörü | Kabuğa kayıtlı özel sayfa editörü/önizleyici; PAT-251 bunun için kesin bir editör motoru seçmiyor. | 12 |
| `structured-data` | Veri ızgarası / master-detail | Sanal tablo, liste/ayrıntı, filtre ve kayıt editörü. Tauri/WebView uyumlu uzman adaptör seçimi açık. | 24 |
| `chart-view` | Grafik ve gösterge | Tauri WebView içinde Apache ECharts veya Vega-Lite adayı; grafik verisi şemadan gelir. | 13 |
| `design-canvas` | Tuval / vektör / tasarım | Yerel etkileşimli özel editör; koordinatlar/varlıklar şema üzerinden. Motor seçimi açık. | 10 |
| `technical-scene` | CAD / 3B / bilimsel sahne | Uzman 2B/3B render adaptörü; sahne etkileşimi yerel, ağır hesap işi Worker'da. Motor seçimi açık. | 15 |
| `media-timeline` | Medya, nota ve zaman çizgisi | Özel medya editörü, yerel preview/seek/iz kontrolü; dönüştürme ve uzun render Activity; motor seçimi açık. | 17 |
| `realtime-session` | Canlı oturum | Gerçek zamanlı izinli medya veya bağlantı kanalı, UI oturum göstergesi; Temporal kurulum/izin/sonlandırma ve dayanıklı üst akış için. | 5 |
| `developer-workspace` | Kod ve teknik araç çalışma alanı | Kod/metin editörü, fark görünümü ve işlem konsolu; derleme/test Worker'larda. Editör motoru açık. | 7 |
| `graph-workspace` | Düğüm ve bağlantı / DAG | Özel düğüm-kenar tuvali; onaylanan, doğrulanan grafiği SkillPack planına bağlar. Motor seçimi açık. | 3 |
| `compute-workspace` | Hesap/analiz çalışma defteri | İfade/parametre, sonuç/tablolar ve gerektiğinde grafikler; hesap Worker tarafında. | 5 |
| `map-view` | Harita / GIS | İzinli konum ve katmanları kullanan uzman harita adaptörü; 16.1 gibi kart görünümü ve 16.2 gibi tam editör. Motor seçimi açık. | 10 |
| `native-bridge` | Yerel cihaz / OS erişim köprüsü | Kullanıcı izni ve sistem adaptörü üzerinden erişim; UI yalnız durum/komut gösterir, gerçek cihaz/erişilebilirlik servisini taklit etmez. | 16 |
| `calendar-planner` | Takvim/planlama | Takvim, zaman çizelgesi, kanban ve kısa kartlar; şema verisi + kayıtlı şablon. | 16 |
| `secure-workspace` | Güvenli kayıt / yetki çalışma alanı | Yetkili, maskeli ve rol kontrollü görünüm; kritik işlemler için ayrı onay. | 2 |
| `learning-workspace` | Eğitim çalışma alanı | Ders, soru, çözüm, kart ve ilerleme bileşenleri; şema üzerinden. | 3 |
| `compare-view` | Karşılaştırmalı editör | İki panel, fark/işaretleme ve seçim; ortak uzman editör adaptörü. | 2 |

## 5. Ortak ekran kayıt sözleşmesi (öneri)

Beceri kataloğuna UI alanları eklenir; bunlar işlevi değiştirmez. Uygulama şeması, girdileri ve sonucu güvenli/izinli bileşenlere bağlar.

```json
{
  "task_id": "1.8",
  "ui_host": "tauri",
  "ui_kind": "workspace",
  "ui_architecture": "workspace",
  "ui_template": "workspace.grid",
  "renderer_profile": "structured-data",
  "template_version": "1.0.0",
  "coordinator": "ofis",
  "input_schema_ref": "input.schema.json",
  "output_schema_ref": "output.schema.json",
  "ui_schema_ref": "ui.schema.json"
}
```

Bu örnek bir sözleşme taslağıdır; repo içinde bulunduğu iddia edilen gerçek şema dosyaları veya kayıtlı Workflow adı değildir. Her görev için `workflow_type`, `activity_type`, paket sürümü ve izin politikası gerçek üretim kayıtlarına bağlandığında doğrulanır. Kayıt olmayan veya izin dışı renderer/komut açılmaz.

- UI hareketleri (yazma, sürükleme, hızlı tuval, ses oynatma) yerel kontrolcüde kalır. Kalıcı işlemler koordinatöre iletilir. Workflow iş durumunu ve onay/iptal akışını yönetir; harici I/O Activity içindedir.
- Gizli değer, anahtar, sağlık bilgisi ve kişisel belge içerikleri Workflow geçmişine veya genel iş kartına açık şekilde taşınmaz. Güvenlik, yetki ve onay Worker tarafında uygulanır.
- SP03 paket-içi izinli lisans filtresi ve paket dışı sistem/ortam ayrımı korunur. Bu belge aday kütüphanelerin belirli sürümünü ya da lisans doğrulamasını yeniden test etmez.

## 6. Şablon ailesi sözlüğü

`ui_template` değerinin son kısmı yeniden kullanılacak görünüm ailesidir. Örnek: `widget.chart` kompakt gösterge, `workspace.chart` tam grafik çalışma alanı; ikisi aynı veri ve çizim yaklaşımını paylaşabilir. Toplam 66 semantik şablon ailesi tanımlıdır; bunlar 21 renderer profilinin altında gruplanır, 66 ayrı motor değildir.

| Şablon ailesi | Görünüm | Yerleşim | 
|---|---|---|
| `access` | Erişilebilirlik kontrolü | Ekran okuyucu/büyütme/klavye/kontrast/komut ayarları; OS izinli servis köprüsü. |
| `api` | API çalışma alanı | Şema/istek editörü + yanıt + test geçmişi. |
| `archive` | Arşiv / bilgi rafı | Dosya/kayıt listesi + arama ve etiketler; arka planda arşiv durum kartı. |
| `backup` | Yedekleme durumu | Son başarılı yedek, zamanlama, izinli geri yükleme yolu ve iş takibi. |
| `build` | Derleme iş durumu | Adım, log, hata ve artefakt durumu. |
| `business` | İşletme / mali kayıt yüzeyi | Dönem, tablo/kalemler, kural/girdi ve sonuç; finansal işlem için açık onay. |
| `cad` | Ölçülü teknik çizim / CAD | Ölçü, nesne ağacı, ızgara ve 2B/3B düzenleme; uzman renderer. |
| `calendar` | Takvim / zamanlama | Gün/hafta/ay, tarih-saat, tekrar, hatırlatıcı, çakışma ve onay. |
| `canvas` | 2B görsel tuval | Tuval + araç paleti + seçim/katmanlar + önizleme/çıktı. |
| `chart` | Grafik ve gösterge paneli | Veri, eksen, filtre ve grafik; widget'ta kompakt, uygulamada çoklu panel. |
| `chemistry` | Kimyasal yapı çalışma alanı | Yapı çizimi, bağ/özellik bilgisi ve uzman renderer. |
| `classification` | Sınıflandırma formu | Sınıf listeleri + kural alanları + önizleme ve doğrulama. |
| `code` | Kod çalışma alanı | Dosya ağacı + kod veya sorgu editörü + fark/çıktı. |
| `console` | Komut / konsol | Komut ve yetki doğrulama + metin giriş/çıkışı; ayrı editör gerektirmez. |
| `dag` | İş akışı tuvali | DAG / tetikleyici-koşul-eylem düğümleri + kenarlar + parametreler. |
| `data` | Veri işlem yüzeyi | Kaynak, örnek veri, filtre, alan eşlemesi ve sonuç grid'i; forma veya çalışma alanına uyarlanır. |
| `debugger` | Hata ayıklama çalışma alanı | Kaynak kod + durak noktası + değişken + konsol. |
| `deployment` | Dağıtım formu | Hedef/ortam, plan, doğrulama ve onay + iş durum kartı. |
| `device` | Cihaz / kaynak kontrolü | Durum, ölçümler, kontrol ve izin; dinamik kart veya izleme paneli; yüksek riskli komutta onay. |
| `diagram` | Diyagram tuvali | Düğüm/bağlantı düzeni + özellik paneli + çıktı. |
| `dictionary` | Sözlük kartı | Kavram, anlam, örnek, eş anlam ve dil. |
| `diff` | Karşılaştırmalı çalışma alanı | Yan yana kaynak/hedef + fark vurgusu + değişiklik seçimi. |
| `document` | Belge çalışma alanı | Sayfa/sürüm listesi + belge yüzeyi + biçim araçları; önizleme ve kaydet. |
| `feed` | İçerik akış kartı | Abonelik/konu filtreleri + zaman ve kaynak bağlantıları. |
| `file` | Dosya seçimi ve işlem formu | Dosya seçici + işlem parametreleri + doğrulama + çıktı/önizleme. |
| `file_manager` | Dosya yöneticisi | Dosya ağacı/listesi + dosya işlemleri + etkilenen öğeler ve hedef. |
| `form_builder` | Şema / form tasarım editörü | Alan ağacı + form tuvali/önizleme + giriş/doğrulama kuralları. |
| `geometry` | Geometri kartı | Şekil + ölçüler + hesap sonucu ve geometrik önizleme. |
| `git` | Sürüm kontrolü çalışma alanı | Dal/commit görünümü + diff + açık değişiklik seçimi. |
| `grid` | Tablo / hesap tablosu | Sanal hücre/veri ızgarası + kolon/filtre/formül araçları; güvenli veri editörü. |
| `inbox` | İletişim çalışma alanı | Sohbet/posta dizisi + düzenleme + ekler + açık gönderim kontrolü. |
| `language` | Dil çalışma yüzeyi | Metin/ifade girişi + dil seçimi + düzeltme veya çözümleme sonucu. |
| `learning` | Öğrenme / alıştırma yüzeyi | İçerik, soru, yanıt, geri bildirim ve ilerleme. |
| `live` | Gerçek zamanlı oturum | Kamera/mikrofon/uzak oturum + bağlantı durumu + durdur; canlı medya doğrudan oturum kanalından. |
| `logs` | Kayıt gezgini | Zaman aralığı, filtre, olay ayrıntısı ve sonuç tablosu. |
| `map` | Harita / GIS | Harita, konum, geometri, katman ve rota; kompakt kart veya tam GIS editörü. |
| `math` | Hesap ve sembolik ifade | Doğrulanmış ifade/parametre + sonuç + işlem geçmişi veya açıklama. |
| `media` | Kompakt medya kontrolü | Mikrofon/kamera/dosya + oynat/kaydet/dur + süre/seviye ve izin göstergesi. |
| `mixer` | Ses mikseri / sentez çalışma alanı | Kanal/seviye + parametreler ve oynatma önizlemesi. |
| `network` | Ağ ve güvenlik yönetim yüzeyi | Bağlantı profili, durum, kurallar, tanılama, yetki ve değişiklik planı. |
| `notation` | Nota editörü | Porte/ölçü/nota araçları + önizleme; kullanıcı tarafından sağlanan veya özgün materyal. |
| `notebook` | Hesaplama / veri çalışma defteri | Parametre veya ifade hücreleri + sonuç, tablo/grafik + geçmiş. |
| `package` | Paket / bağımlılık yönetimi | Paket listesi + sabit sürüm + değişiklik/bağımlılık önizleme ve onay. |
| `pdf` | Sayfalı PDF çalışma alanı | Sayfa gezgini + belge görüntüleyici + düzenleme/çıktı araçları. |
| `planner` | Planlama / görev panosu | Görev listesi, kanban, zaman çizgisi, öncelik ve bağımlılık. |
| `records` | Kayıt çalışma alanı | Liste, arama, alanlar ve ayrıntı; hassas kayıtlarda rol, izin, maskeleme. |
| `references` | Kaynakça formu | Kaynak alanları + biçem + bibliyografya önizleme. |
| `scene3d` | 3B sahne | 3B viewport + nesne ağacı + seçim/dönüşüm denetimleri; uzman renderer. |
| `schema` | JSON şema yüzeyi | Kaynak/hedef şema, zorunlu alan doğrulama ve örnek çıktı. |
| `search` | Arama kartı | Sorgu + eşleşmeler + hızlı seçim ve kaynak gösterimi. |
| `secure` | Güvenli işlem yüzeyi | Maskeli alan + izin/kimlik kontrolü + değişiklik özeti + açık onay; gizli değerleri history'ye yazma. |
| `simulation` | Simülasyon çalışma alanı | Model/parametre + sahne veya sonuç alanı + zaman/çözüm kontrolü. |
| `slides` | Sunum çalışma alanı | Slayt ağacı + sayfa tuvali + sunum/önizleme. |
| `source_check` | Kaynak değerlendirme kartı | Kaynak URL + kanıt + doğrulama gerekçesi ve güncelleme zamanı. |
| `status` | Ortak iş durumu | İlerleme, sonuç, hata, onay, iptal ve tekrar durumu; ayrı tam ekran yok. |
| `sync` | Eşitleme durumu | Son eşitleme + çakışma + ilerleme + yeniden deneme durumu. |
| `test` | Test durumu | Koşum durumu + test özeti ve başarısız örnekler. |
| `text` | Hızlı metin / not kartı | Kısa metin, etiket ve kaydet; tam editör gerekirse açılır. |
| `timeline` | Zaman çizgisi editörü | Kanal/iz/klip veya anahtar kare + zaman ekseni + önizleme; hızlı düzenleme yerel. |
| `timer` | Sayaç kartı | Başlat/durdur/sıfırla + süre. |
| `tracker` | Takip kartı | Günlük kayıt, tarih, trend ve ilerleme. |
| `transfer` | Aktarım kontrol yüzeyi | Kaynak/hedef, yetki, ilerleme ve bütünlük denetimi. |
| `ui_builder` | Dinamik ekran tasarım tuvali | Bileşen ağacı + ekran/akış tuvali + şema ve önizleme. |
| `vector` | Vektör editörü | Vektör tuvali + düğüm/yol ve katman yönetimi. |
| `web_extract` | Web veri çıkarma formu | URL + izin verilen alan seçimi + örnek çıktı + kapsam. |
| `web_search` | Yetkili tarayıcı/araştırma oturumu | Adres/arama + sonuçlar + kaynak bağlantıları; izinli gezinme. |

## 7. 241 görev için görünüm mimarisi

Her satırdaki numara özgün Markdown görev sayfasına gider. `ui_kind` + `ui_architecture` + `ui_template` + `renderer_profile`, görevin hangi ekran yapısında görüntüleneceğini ve hangi yeniden kullanılabilir çizim katmanına yönleneceğini belirtir. Bileşen sütunu önceki PDF'deki öneriyi korur.

### 01 — Ofis ve Belge İşleri (18 görev)

[Kategori kaynağı](kategori-01-ofis-ve-belge-isleri/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [1.1 Metin yazma ve düzenleme](kategori-01-ofis-ve-belge-isleri/01-01-metin-yazma-ve-duzenleme.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Belge editörü: sayfa, metin, sürüm |
| [1.2 Belge biçimlendirme](kategori-01-ofis-ve-belge-isleri/01-02-belge-bicimlendirme.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Belge yerleşimi: stil, kenar boşluğu, önizleme |
| [1.3 Belge karşılaştırma](kategori-01-ofis-ve-belge-isleri/01-03-belge-karsilastirma.md) | UYGULAMA | `workspace` | `workspace.diff` | `compare-view` | Yan yana fark görünümü ve değişiklik seçimi |
| [1.4 Belge birleştirme](kategori-01-ofis-ve-belge-isleri/01-04-belge-birlestirme.md) | FORM | `schema-form` | `form.file` | `form-schema` | Dosya seçici, sıra, birleştirme onayı |
| [1.5 Belge dönüştürme](kategori-01-ofis-ve-belge-isleri/01-05-belge-donusturme.md) | FORM | `schema-form` | `form.file` | `form-schema` | Kaynak ve hedef format, çıktı konumu |
| [1.6 PDF oluşturma ve düzenleme](kategori-01-ofis-ve-belge-isleri/01-06-pdf-olusturma-ve-duzenleme.md) | UYGULAMA | `workspace` | `workspace.pdf` | `document-pages` | PDF sayfa gezgini, düzenleme ve önizleme |
| [1.7 PDF imzalama](kategori-01-ofis-ve-belge-isleri/01-07-pdf-imzalama.md) | FORM | `schema-form` | `form.secure` | `form-schema` | Belge, imza alanı, kimlik ve son onay |
| [1.8 Elektronik tablo oluşturma](kategori-01-ofis-ve-belge-isleri/01-08-elektronik-tablo-olusturma.md) | UYGULAMA | `workspace` | `workspace.grid` | `structured-data` | Hücre ızgarası, formül çubuğu, sekmeler |
| [1.9 Formül hesaplama](kategori-01-ofis-ve-belge-isleri/01-09-formul-hesaplama.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | Formül girişi, sonuç ve hata kartı |
| [1.10 Veri tablosu düzenleme](kategori-01-ofis-ve-belge-isleri/01-10-veri-tablosu-duzenleme.md) | UYGULAMA | `workspace` | `workspace.grid` | `structured-data` | Veri ızgarası, filtre ve sıralama |
| [1.11 Pivot tablo oluşturma](kategori-01-ofis-ve-belge-isleri/01-11-pivot-tablo-olusturma.md) | UYGULAMA | `workspace` | `workspace.grid` | `structured-data` | Alan sürükleme, özet tablo |
| [1.12 Sunum hazırlama](kategori-01-ofis-ve-belge-isleri/01-12-sunum-hazirlama.md) | UYGULAMA | `workspace` | `workspace.slides` | `document-pages` | Slayt gezgini, tuval, sunum modu |
| [1.13 Grafik oluşturma](kategori-01-ofis-ve-belge-isleri/01-13-grafik-olusturma.md) | WIDGET | `schema-card` | `widget.chart` | `chart-view` | Grafik seçici, veri, küçük önizleme |
| [1.14 Form ve anket hazırlama](kategori-01-ofis-ve-belge-isleri/01-14-form-ve-anket-hazirlama.md) | UYGULAMA | `workspace` | `workspace.form_builder` | `document-pages` | Form oluşturucu, alanlar, canlı önizleme |
| [1.15 Optik karakter tanıma (OCR)](kategori-01-ofis-ve-belge-isleri/01-15-optik-karakter-tanima-ocr.md) | FORM | `schema-form` | `form.file` | `form-schema` | Dosya/kamera, dil, OCR sonuç önizlemesi |
| [1.16 Belge şablonu oluşturma](kategori-01-ofis-ve-belge-isleri/01-16-belge-sablonu-olusturma.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Şablon tasarım editörü, değişken alanlar |
| [1.17 Rapor hazırlama](kategori-01-ofis-ve-belge-isleri/01-17-rapor-hazirlama.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Rapor editörü, bölüm ve çıktı önizlemesi |
| [1.18 Kaynakça düzenleme](kategori-01-ofis-ve-belge-isleri/01-18-kaynakca-duzenleme.md) | FORM | `schema-form` | `form.references` | `form-schema` | Kaynak alanları, biçem, kaynakça önizleme |

### 02 — Dosya ve Cihaz Yönetimi (16 görev)

[Kategori kaynağı](kategori-02-dosya-ve-cihaz-yonetimi/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [2.1 Dosya arama](kategori-02-dosya-ve-cihaz-yonetimi/02-01-dosya-arama.md) | WIDGET | `schema-card` | `widget.search` | `card-schema` | Arama kutusu, eşleşme listesi |
| [2.2 Dosya düzenleme](kategori-02-dosya-ve-cihaz-yonetimi/02-02-dosya-duzenleme.md) | UYGULAMA | `workspace` | `workspace.file_manager` | `structured-data` | Dosya yöneticisi; taşıma, yeniden adlandırma |
| [2.3 Dosya sınıflandırma](kategori-02-dosya-ve-cihaz-yonetimi/02-03-dosya-siniflandirma.md) | FORM | `schema-form` | `form.file_manager` | `form-schema` | Sınıflandırma kuralları, etkilenen dosyalar |
| [2.4 Dosya sıkıştırma ve açma](kategori-02-dosya-ve-cihaz-yonetimi/02-04-dosya-sikistirma-ve-acma.md) | FORM | `schema-form` | `form.file` | `form-schema` | Dosya, arşiv biçimi ve hedef |
| [2.5 Dosya dönüştürme](kategori-02-dosya-ve-cihaz-yonetimi/02-05-dosya-donusturme.md) | FORM | `schema-form` | `form.file` | `form-schema` | Kaynak dosya, çıkış tipi |
| [2.6 Dosya şifreleme](kategori-02-dosya-ve-cihaz-yonetimi/02-06-dosya-sifreleme.md) | FORM | `schema-form` | `form.secure` | `form-schema` | Dosya, anahtar seçimi, güvenli onay |
| [2.7 Dosya eşitleme](kategori-02-dosya-ve-cihaz-yonetimi/02-07-dosya-esitleme.md) | ARKA PLAN | `job-status` | `job.sync` | `job-status` | Zamanlama ve eşitleme durum kartı |
| [2.8 Yedekleme](kategori-02-dosya-ve-cihaz-yonetimi/02-08-yedekleme.md) | ARKA PLAN | `job-status` | `job.backup` | `job-status` | Yedekleme görevi, son başarı/geri yükleme kartı |
| [2.9 Veri kurtarma](kategori-02-dosya-ve-cihaz-yonetimi/02-09-veri-kurtarma.md) | UYGULAMA | `workspace` | `workspace.file_manager` | `structured-data` | Kurtarma taraması, dosya listesi, hedef onayı |
| [2.10 Depolama analizi](kategori-02-dosya-ve-cihaz-yonetimi/02-10-depolama-analizi.md) | WIDGET | `schema-card` | `widget.chart` | `chart-view` | Disk kullanım grafiği, en büyük klasörler |
| [2.11 Disk yönetimi](kategori-02-dosya-ve-cihaz-yonetimi/02-11-disk-yonetimi.md) | UYGULAMA | `workspace` | `workspace.device` | `native-bridge` | Birim/ bölüm görünümü, işlem planı ve onay |
| [2.12 Sistem kaynaklarını izleme](kategori-02-dosya-ve-cihaz-yonetimi/02-12-sistem-kaynaklarini-izleme.md) | WIDGET | `schema-card` | `widget.device` | `native-bridge` | CPU, RAM, disk, anlık göstergeler |
| [2.13 Uygulama kurma ve kaldırma](kategori-02-dosya-ve-cihaz-yonetimi/02-13-uygulama-kurma-ve-kaldirma.md) | FORM | `schema-form` | `form.package` | `form-schema` | Paket arama, bağımlılıklar, kur/kaldır onayı |
| [2.14 Güncelleme yönetimi](kategori-02-dosya-ve-cihaz-yonetimi/02-14-guncelleme-yonetimi.md) | WIDGET | `schema-card` | `widget.package` | `card-schema` | Güncelleme listesi, kurulum durumu ve onay |
| [2.15 Donanım tanılama](kategori-02-dosya-ve-cihaz-yonetimi/02-15-donanim-tanilama.md) | WIDGET | `schema-card` | `widget.device` | `native-bridge` | Test seçenekleri, sağlık durumu ve rapor |
| [2.16 Çevre birimlerini yönetme](kategori-02-dosya-ve-cihaz-yonetimi/02-16-cevre-birimlerini-yonetme.md) | FORM | `schema-form` | `form.device` | `form-schema` | Aygıt listesi, eşleştirme ve izinler |

### 03 — İnternet ve Bilgi (14 görev)

[Kategori kaynağı](kategori-03-internet-ve-bilgi/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [3.1 İnternet tarama](kategori-03-internet-ve-bilgi/03-01-internet-tarama.md) | TARAYICI | `web-session` | `browser.web_search` | `browser-session` | Adres çubuğu, sekmeler, gezinme |
| [3.2 Bilgi arama](kategori-03-internet-ve-bilgi/03-02-bilgi-arama.md) | TARAYICI | `web-session` | `browser.web_search` | `browser-session` | Arama sonuçları ve kaynak bağlantıları |
| [3.3 Kaynak doğrulama](kategori-03-internet-ve-bilgi/03-03-kaynak-dogrulama.md) | WIDGET | `schema-card` | `widget.source_check` | `card-schema` | Kaynak URL, doğrulama ayrıntısı, gerekçe |
| [3.4 Akademik araştırma](kategori-03-internet-ve-bilgi/03-04-akademik-arastirma.md) | TARAYICI | `web-session` | `browser.web_search` | `browser-session` | Makale arama, filtre, kaynakça bağlantıları |
| [3.5 İnternet sayfasından veri çıkarma](kategori-03-internet-ve-bilgi/03-05-internet-sayfasindan-veri-cikarma.md) | FORM | `schema-form` | `form.web_extract` | `form-schema` | URL, alan seçimi, örnek çıktı ve kapsam |
| [3.6 Haber takibi](kategori-03-internet-ve-bilgi/03-06-haber-takibi.md) | WIDGET | `schema-card` | `widget.feed` | `card-schema` | Haber akışı, kategori, kaynak ve tarih |
| [3.7 RSS takibi](kategori-03-internet-ve-bilgi/03-07-rss-takibi.md) | WIDGET | `schema-card` | `widget.feed` | `card-schema` | RSS abonelikleri ve başlık akışı |
| [3.8 İçerik arşivleme](kategori-03-internet-ve-bilgi/03-08-icerik-arsivleme.md) | ARKA PLAN | `job-status` | `job.archive` | `job-status` | Arşivleme işi; durum ve saklanan kopya |
| [3.9 İnternet sayfası karşılaştırma](kategori-03-internet-ve-bilgi/03-09-internet-sayfasi-karsilastirma.md) | UYGULAMA | `workspace` | `workspace.diff` | `compare-view` | Yan yana web içerik farkı, filtre |
| [3.10 Açık veri kümelerine erişme](kategori-03-internet-ve-bilgi/03-10-acik-veri-kumelerine-erisme.md) | TARAYICI | `web-session` | `browser.web_search` | `browser-session` | Açık veri katalogları, filtre ve indirme |
| [3.11 Kamusal kayıtlarda arama](kategori-03-internet-ve-bilgi/03-11-kamusal-kayitlarda-arama.md) | TARAYICI | `web-session` | `browser.web_search` | `browser-session` | Resmî sicil arama; yetki ve kaynak |
| [3.12 Kütüphane kataloglarında arama](kategori-03-internet-ve-bilgi/03-12-kutuphane-kataloglarinda-arama.md) | TARAYICI | `web-session` | `browser.web_search` | `browser-session` | Katalog sorgusu, sonuç rafı |
| [3.13 Bilgi sınıflandırma](kategori-03-internet-ve-bilgi/03-13-bilgi-siniflandirma.md) | FORM | `schema-form` | `form.classification` | `form-schema` | Sınıflar, kural ve örnek sonuç |
| [3.14 Kaynak güvenilirliği değerlendirme](kategori-03-internet-ve-bilgi/03-14-kaynak-guvenilirligi-degerlendirme.md) | WIDGET | `schema-card` | `widget.source_check` | `card-schema` | Güvenilirlik değerlendirmesi, kanıt ve tarih |

### 04 — Dil ve İletişim (15 görev)

[Kategori kaynağı](kategori-04-dil-ve-iletisim/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [4.1 Çeviri](kategori-04-dil-ve-iletisim/04-01-ceviri.md) | WIDGET | `schema-card` | `widget.language` | `card-schema` | Çift metin alanı ve dil seçimi |
| [4.2 Yazım denetimi](kategori-04-dil-ve-iletisim/04-02-yazim-denetimi.md) | WIDGET | `schema-card` | `widget.language` | `card-schema` | Öneri listesi, tek tek kabul |
| [4.3 Dilbilgisi denetimi](kategori-04-dil-ve-iletisim/04-03-dilbilgisi-denetimi.md) | WIDGET | `schema-card` | `widget.language` | `card-schema` | Dilbilgisi hataları ve açıklamalar |
| [4.4 Sözcük çözümleme](kategori-04-dil-ve-iletisim/04-04-sozcuk-cozumleme.md) | SOHBET | `conversation` | `chat.language` | `chat-text` | Kök/ek çözümleme ve metin çıktısı |
| [4.5 Cümle çözümleme](kategori-04-dil-ve-iletisim/04-05-cumle-cozumleme.md) | SOHBET | `conversation` | `chat.language` | `chat-text` | Cümle öğeleri ve çözümleme çıktısı |
| [4.6 Sözlük arama](kategori-04-dil-ve-iletisim/04-06-sozluk-arama.md) | WIDGET | `schema-card` | `widget.dictionary` | `card-schema` | Sözlük tanımı, dil, örnek |
| [4.7 Eş anlamlı sözcük bulma](kategori-04-dil-ve-iletisim/04-07-es-anlamli-sozcuk-bulma.md) | WIDGET | `schema-card` | `widget.dictionary` | `card-schema` | Eş anlam listesi ve bağlam |
| [4.8 Metni seslendirme (TTS)](kategori-04-dil-ve-iletisim/04-08-metni-seslendirme-tts.md) | WIDGET | `schema-card` | `widget.media` | `media-timeline` | Oynat/durdur, ses ve hız |
| [4.9 Sesi metne dönüştürme (STT)](kategori-04-dil-ve-iletisim/04-09-sesi-metne-donusturme-stt.md) | WIDGET | `schema-card` | `widget.media` | `media-timeline` | Mikrofon/dosya, kayıt ve transkript |
| [4.10 Altyazı oluşturma](kategori-04-dil-ve-iletisim/04-10-altyazi-olusturma.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Metin-zaman çizgisi, altyazı düzenleyici |
| [4.11 E-posta yönetimi](kategori-04-dil-ve-iletisim/04-11-e-posta-yonetimi.md) | UYGULAMA | `workspace` | `workspace.inbox` | `structured-data` | Gelen kutusu, mesaj editörü; gönderim onayı |
| [4.12 Mesajlaşma](kategori-04-dil-ve-iletisim/04-12-mesajlasma.md) | UYGULAMA | `workspace` | `workspace.inbox` | `structured-data` | Sohbet dizisi, ekler; gönderim |
| [4.13 Sesli görüşme](kategori-04-dil-ve-iletisim/04-13-sesli-gorusme.md) | WIDGET | `schema-card` | `widget.live` | `realtime-session` | Çağrı kartı, mikrofon, kapat |
| [4.14 Görüntülü görüşme](kategori-04-dil-ve-iletisim/04-14-goruntulu-gorusme.md) | UYGULAMA | `workspace` | `workspace.live` | `realtime-session` | Görüşme ekranı, kamera/mikrofon |
| [4.15 Ekran paylaşımı](kategori-04-dil-ve-iletisim/04-15-ekran-paylasimi.md) | UYGULAMA | `workspace` | `workspace.live` | `realtime-session` | Ekran seçimi, paylaşım göstergesi, durdur |

### 05 — Matematik ve Hesaplama (15 görev)

[Kategori kaynağı](kategori-05-matematik-ve-hesaplama/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [5.1 Temel aritmetik](kategori-05-matematik-ve-hesaplama/05-01-temel-aritmetik.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | Hesap makinesi, işlem geçmişi |
| [5.2 Cebirsel işlemler](kategori-05-matematik-ve-hesaplama/05-02-cebirsel-islemler.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | İfade girişi, adım ve sonuç |
| [5.3 Denklem çözme](kategori-05-matematik-ve-hesaplama/05-03-denklem-cozme.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | Denklem girişi, çözüm ve kökler |
| [5.4 Geometrik hesaplama](kategori-05-matematik-ve-hesaplama/05-04-geometrik-hesaplama.md) | WIDGET | `schema-card` | `widget.geometry` | `card-schema` | Şekil seçimi, ölçü alanları |
| [5.5 Matris işlemleri](kategori-05-matematik-ve-hesaplama/05-05-matris-islemleri.md) | UYGULAMA | `workspace` | `workspace.grid` | `structured-data` | Matris ızgarası, operatör ve çıktı |
| [5.6 İstatistiksel hesaplama](kategori-05-matematik-ve-hesaplama/05-06-istatistiksel-hesaplama.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | Veri girişi, özet istatistikler |
| [5.7 Olasılık hesaplama](kategori-05-matematik-ve-hesaplama/05-07-olasilik-hesaplama.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | Olay/dağılım seçimi, olasılık |
| [5.8 Kombinasyon ve permütasyon](kategori-05-matematik-ve-hesaplama/05-08-kombinasyon-ve-permutasyon.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | n/r girişi, kombinasyon/permütasyon |
| [5.9 Sayısal analiz](kategori-05-matematik-ve-hesaplama/05-09-sayisal-analiz.md) | UYGULAMA | `workspace` | `workspace.notebook` | `compute-workspace` | Fonksiyon, algoritma, hata ve tablo |
| [5.10 Sembolik matematik](kategori-05-matematik-ve-hesaplama/05-10-sembolik-matematik.md) | UYGULAMA | `workspace` | `workspace.notebook` | `compute-workspace` | Sembolik ifade çalışma defteri |
| [5.11 Optimizasyon](kategori-05-matematik-ve-hesaplama/05-11-optimizasyon.md) | UYGULAMA | `workspace` | `workspace.notebook` | `compute-workspace` | Amaç, kısıt, çözüm ve duyarlılık |
| [5.12 Birim dönüştürme](kategori-05-matematik-ve-hesaplama/05-12-birim-donusturme.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | Değer, birim çifti, sonuç |
| [5.13 Grafik çizme](kategori-05-matematik-ve-hesaplama/05-13-grafik-cizme.md) | WIDGET | `schema-card` | `widget.chart` | `chart-view` | Fonksiyon girişi, etkileşimli grafik |
| [5.14 Simülasyon](kategori-05-matematik-ve-hesaplama/05-14-simulasyon.md) | UYGULAMA | `workspace` | `workspace.simulation` | `technical-scene` | Parametreler, zaman adımları, görselleştirme |
| [5.15 Mantıksal çıkarım](kategori-05-matematik-ve-hesaplama/05-15-mantiksal-cikarim.md) | SOHBET | `conversation` | `chat.math` | `chat-text` | Önermeler, kanıt/karşı örnek çıktısı |

### 06 — Görsel Tasarım (16 görev)

[Kategori kaynağı](kategori-06-gorsel-tasarim/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [6.1 Görüntü oluşturma](kategori-06-gorsel-tasarim/06-01-goruntu-olusturma.md) | UYGULAMA | `workspace` | `workspace.canvas` | `design-canvas` | Görsel tuval, boyut ve katmanlar |
| [6.2 Görüntü düzenleme](kategori-06-gorsel-tasarim/06-02-goruntu-duzenleme.md) | UYGULAMA | `workspace` | `workspace.canvas` | `design-canvas` | Raster tuval, seçim, katmanlar |
| [6.3 Fotoğraf iyileştirme](kategori-06-gorsel-tasarim/06-03-fotograf-iyilestirme.md) | WIDGET | `schema-card` | `widget.canvas` | `design-canvas` | Önce/sonra, iyileştirme kaydırıcıları |
| [6.4 Görüntü kırpma](kategori-06-gorsel-tasarim/06-04-goruntu-kirpma.md) | WIDGET | `schema-card` | `widget.canvas` | `design-canvas` | Kırpma çerçevesi, oran ve döndürme |
| [6.5 Renk düzenleme](kategori-06-gorsel-tasarim/06-05-renk-duzenleme.md) | WIDGET | `schema-card` | `widget.canvas` | `design-canvas` | Renk paleti, eğri/ton önizlemesi |
| [6.6 Vektörel çizim](kategori-06-gorsel-tasarim/06-06-vektorel-cizim.md) | UYGULAMA | `workspace` | `workspace.vector` | `design-canvas` | Vektör tuvali, düğüm ve yol araçları |
| [6.7 Teknik çizim](kategori-06-gorsel-tasarim/06-07-teknik-cizim.md) | UYGULAMA | `workspace` | `workspace.cad` | `technical-scene` | Ölçülü çizim, ızgara, katmanlar |
| [6.8 Logo tasarlama](kategori-06-gorsel-tasarim/06-08-logo-tasarlama.md) | UYGULAMA | `workspace` | `workspace.vector` | `design-canvas` | Logo tuvali, varyant ve dışa aktarma |
| [6.9 Tipografi düzenleme](kategori-06-gorsel-tasarim/06-09-tipografi-duzenleme.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Tipografi örneği, font ve dizgi |
| [6.10 Sayfa tasarlama](kategori-06-gorsel-tasarim/06-10-sayfa-tasarlama.md) | UYGULAMA | `workspace` | `workspace.canvas` | `design-canvas` | Sayfa tuvali, kılavuzlar |
| [6.11 Diyagram oluşturma](kategori-06-gorsel-tasarim/06-11-diyagram-olusturma.md) | UYGULAMA | `workspace` | `workspace.diagram` | `graph-workspace` | Düğüm/bağlantı tuvali |
| [6.12 İnfografik hazırlama](kategori-06-gorsel-tasarim/06-12-infografik-hazirlama.md) | UYGULAMA | `workspace` | `workspace.canvas` | `design-canvas` | İnfografik tuvali, grafik ve şablon |
| [6.13 Arayüz tasarlama](kategori-06-gorsel-tasarim/06-13-arayuz-tasarlama.md) | UYGULAMA | `workspace` | `workspace.ui_builder` | `design-canvas` | Bileşen tuvali, ekran akışı ve önizleme |
| [6.14 Üç boyutlu modelleme](kategori-06-gorsel-tasarim/06-14-uc-boyutlu-modelleme.md) | UYGULAMA | `workspace` | `workspace.scene3d` | `technical-scene` | 3B görünüm, nesne ağacı ve araçlar |
| [6.15 Animasyon oluşturma](kategori-06-gorsel-tasarim/06-15-animasyon-olusturma.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Anahtar kareler, zaman çizgisi |
| [6.16 Görüntü formatı dönüştürme](kategori-06-gorsel-tasarim/06-16-goruntu-formati-donusturme.md) | FORM | `schema-form` | `form.file` | `form-schema` | Dosya, biçim, boyut, kalite ve çıktı |

### 07 — Ses ve Video (15 görev)

[Kategori kaynağı](kategori-07-ses-ve-video/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [7.1 Ses kaydetme](kategori-07-ses-ve-video/07-01-ses-kaydetme.md) | WIDGET | `schema-card` | `widget.media` | `media-timeline` | Kayıt kontrolü, süre, seviye |
| [7.2 Ses düzenleme](kategori-07-ses-ve-video/07-02-ses-duzenleme.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Dalga formu, kesme, parça düzeni |
| [7.3 Gürültü temizleme](kategori-07-ses-ve-video/07-03-gurultu-temizleme.md) | WIDGET | `schema-card` | `widget.media` | `media-timeline` | Gürültü seviyesi, önce/sonra oynatma |
| [7.4 Ses karıştırma](kategori-07-ses-ve-video/07-04-ses-karistirma.md) | UYGULAMA | `workspace` | `workspace.mixer` | `media-timeline` | Çok kanallı mikser ve seviye |
| [7.5 Ses sentezleme](kategori-07-ses-ve-video/07-05-ses-sentezleme.md) | UYGULAMA | `workspace` | `workspace.mixer` | `media-timeline` | Sentez parametreleri, klavye, önizleme |
| [7.6 Müzik besteleme](kategori-07-ses-ve-video/07-06-muzik-besteleme.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Özgün beste için nota/piyano rulosu ve çalma |
| [7.7 Nota düzenleme](kategori-07-ses-ve-video/07-07-nota-duzenleme.md) | UYGULAMA | `workspace` | `workspace.notation` | `media-timeline` | Nota portesi, ölçü ve nota editörü |
| [7.8 Video kaydetme](kategori-07-ses-ve-video/07-08-video-kaydetme.md) | WIDGET | `schema-card` | `widget.media` | `media-timeline` | Kamera, kayıt, ses ve süre |
| [7.9 Video kesme ve birleştirme](kategori-07-ses-ve-video/07-09-video-kesme-ve-birlestirme.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Klip zaman çizgisi ve kaynak önizleme |
| [7.10 Video montajlama](kategori-07-ses-ve-video/07-10-video-montajlama.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Çok kanallı kurgu, efekt ve geçişler |
| [7.11 Video dönüştürme](kategori-07-ses-ve-video/07-11-video-donusturme.md) | FORM | `schema-form` | `form.file` | `form-schema` | Kaynak, hedef kodek/format, kalite |
| [7.12 Ekran kaydetme](kategori-07-ses-ve-video/07-12-ekran-kaydetme.md) | WIDGET | `schema-card` | `widget.media` | `media-timeline` | Pencere/ekran seçimi, kayıt göstergesi |
| [7.13 Canlı yayın](kategori-07-ses-ve-video/07-13-canli-yayin.md) | UYGULAMA | `workspace` | `workspace.live` | `realtime-session` | Yayın önizleme, kaynaklar ve canlı durum |
| [7.14 Altyazı eşitleme](kategori-07-ses-ve-video/07-14-altyazi-esitleme.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Altyazı zaman çizgisi, video önizleme |
| [7.15 Görsel ve ses eşitleme](kategori-07-ses-ve-video/07-15-gorsel-ve-ses-esitleme.md) | UYGULAMA | `workspace` | `workspace.timeline` | `media-timeline` | Ses/video izleri ve senkron önizleme |

### 08 — Yazılım Geliştirme (18 görev)

[Kategori kaynağı](kategori-08-yazilim-gelistirme/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [8.1 Kaynak kod düzenleme](kategori-08-yazilim-gelistirme/08-01-kaynak-kod-duzenleme.md) | UYGULAMA | `workspace` | `workspace.code` | `developer-workspace` | Kod editörü, dosya ağacı, fark görünümü |
| [8.2 Kod derleme](kategori-08-yazilim-gelistirme/08-02-kod-derleme.md) | ARKA PLAN | `job-status` | `job.build` | `job-status` | Derleme işi ve hata/artefakt kartı |
| [8.3 Kod yorumlama](kategori-08-yazilim-gelistirme/08-03-kod-yorumlama.md) | SOHBET | `conversation` | `chat.console` | `chat-text` | Komut girişi, konsol çıktısı |
| [8.4 Hata ayıklama](kategori-08-yazilim-gelistirme/08-04-hata-ayiklama.md) | UYGULAMA | `workspace` | `workspace.debugger` | `developer-workspace` | Hata ayıklayıcı, durak noktası, değişkenler |
| [8.5 Otomatik test](kategori-08-yazilim-gelistirme/08-05-otomatik-test.md) | ARKA PLAN | `job-status` | `job.test` | `job-status` | Test işi, özet ve başarısız test kartı |
| [8.6 Statik kod analizi](kategori-08-yazilim-gelistirme/08-06-statik-kod-analizi.md) | ARKA PLAN | `job-status` | `job.status` | `job-status` | Analiz işi, bulgu listesi |
| [8.7 Bağımlılık yönetimi](kategori-08-yazilim-gelistirme/08-07-bagimlilik-yonetimi.md) | FORM | `schema-form` | `form.package` | `form-schema` | Paket ve sürüm seçimi, değişiklik planı |
| [8.8 Sürüm kontrolü](kategori-08-yazilim-gelistirme/08-08-surum-kontrolu.md) | UYGULAMA | `workspace` | `workspace.git` | `developer-workspace` | Commit grafiği, diff, dal yönetimi |
| [8.9 Paket oluşturma](kategori-08-yazilim-gelistirme/08-09-paket-olusturma.md) | FORM | `schema-form` | `form.package` | `form-schema` | Paket manifesti, sürüm ve çıktı |
| [8.10 API oluşturma](kategori-08-yazilim-gelistirme/08-10-api-olusturma.md) | UYGULAMA | `workspace` | `workspace.api` | `developer-workspace` | API tasarım editörü ve şema |
| [8.11 API test etme](kategori-08-yazilim-gelistirme/08-11-api-test-etme.md) | UYGULAMA | `workspace` | `workspace.api` | `developer-workspace` | İstek oluşturucu, yanıt, test geçmişi |
| [8.12 Yazılım dokümantasyonu](kategori-08-yazilim-gelistirme/08-12-yazilim-dokumantasyonu.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Doküman editörü, önizleme |
| [8.13 Uygulama dağıtımı](kategori-08-yazilim-gelistirme/08-13-uygulama-dagitimi.md) | FORM | `schema-form` | `form.deployment` | `form-schema` | Hedef, ortam, dağıtım planı, onay |
| [8.14 Konteyner yönetimi](kategori-08-yazilim-gelistirme/08-14-konteyner-yonetimi.md) | UYGULAMA | `workspace` | `workspace.device` | `native-bridge` | Konteyner listesi, log ve kontrol |
| [8.15 Sanal makine yönetimi](kategori-08-yazilim-gelistirme/08-15-sanal-makine-yonetimi.md) | UYGULAMA | `workspace` | `workspace.device` | `native-bridge` | VM listesi, kaynaklar ve konsol |
| [8.16 Otomasyon betiği oluşturma](kategori-08-yazilim-gelistirme/08-16-otomasyon-betigi-olusturma.md) | UYGULAMA | `workspace` | `workspace.code` | `developer-workspace` | Betiğe yönelik kod editörü ve test |
| [8.17 İş akışı tasarlama](kategori-08-yazilim-gelistirme/08-17-is-akisi-tasarlama.md) | UYGULAMA | `workspace` | `workspace.dag` | `graph-workspace` | DAG tuvali, adım ve bağımlılık düzeni |
| [8.18 Kod şablonlama](kategori-08-yazilim-gelistirme/08-18-kod-sablonlama.md) | FORM | `schema-form` | `form.code` | `form-schema` | Şablon, parametreler, çıktı önizleme |

### 09 — Veri Yönetimi (15 görev)

[Kategori kaynağı](kategori-09-veri-yonetimi/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [9.1 Veri toplama](kategori-09-veri-yonetimi/09-01-veri-toplama.md) | FORM | `schema-form` | `form.data` | `form-schema` | Kaynak, filtre, zamanlama ve örnek veri |
| [9.2 Veri temizleme](kategori-09-veri-yonetimi/09-02-veri-temizleme.md) | UYGULAMA | `workspace` | `workspace.grid` | `structured-data` | Tablo, temizlik kuralları, öncesi/sonrası |
| [9.3 Veri ayrıştırma](kategori-09-veri-yonetimi/09-03-veri-ayristirma.md) | FORM | `schema-form` | `form.data` | `form-schema` | Kaynak biçimi, ayrıştırma alanları, örnek |
| [9.4 Veri doğrulama](kategori-09-veri-yonetimi/09-04-veri-dogrulama.md) | ARKA PLAN | `job-status` | `job.schema` | `job-status` | Şema denetimi, hata kartı |
| [9.5 Veri dönüştürme](kategori-09-veri-yonetimi/09-05-veri-donusturme.md) | FORM | `schema-form` | `form.schema` | `form-schema` | Kaynak-hedef şema ve örnek dönüşüm |
| [9.6 Veri eşleştirme](kategori-09-veri-yonetimi/09-06-veri-eslestirme.md) | UYGULAMA | `workspace` | `workspace.data` | `structured-data` | Eşleşme çiftleri, güven puanı ve onay |
| [9.7 Veri tabanı oluşturma](kategori-09-veri-yonetimi/09-07-veri-tabani-olusturma.md) | FORM | `schema-form` | `form.grid` | `form-schema` | Şema, tablo ve alan oluşturucu |
| [9.8 Veri tabanı sorgulama](kategori-09-veri-yonetimi/09-08-veri-tabani-sorgulama.md) | UYGULAMA | `workspace` | `workspace.code` | `developer-workspace` | SQL editörü, sonuç ızgarası |
| [9.9 Veri tabanı yönetimi](kategori-09-veri-yonetimi/09-09-veri-tabani-yonetimi.md) | UYGULAMA | `workspace` | `workspace.data` | `structured-data` | Tablo/indeks/yetki yönetim paneli |
| [9.10 Veri kümeleme](kategori-09-veri-yonetimi/09-10-veri-kumeleme.md) | UYGULAMA | `workspace` | `workspace.chart` | `chart-view` | Küme parametreleri ve dağılım görünümü |
| [9.11 Veri görselleştirme](kategori-09-veri-yonetimi/09-11-veri-gorsellestirme.md) | UYGULAMA | `workspace` | `workspace.chart` | `chart-view` | Veri grafiği panosu ve filtreler |
| [9.12 Veri madenciliği](kategori-09-veri-yonetimi/09-12-veri-madenciligi.md) | UYGULAMA | `workspace` | `workspace.notebook` | `compute-workspace` | Analiz çalışma alanı, örüntü ve sonuçlar |
| [9.13 Veri anonimleştirme](kategori-09-veri-yonetimi/09-13-veri-anonimlestirme.md) | FORM | `schema-form` | `form.secure` | `form-schema` | Hassas alanlar, maskeleme, önizleme |
| [9.14 Veri aktarımı](kategori-09-veri-yonetimi/09-14-veri-aktarimi.md) | ARKA PLAN | `job-status` | `job.transfer` | `job-status` | Transfer ilerlemesi ve bütünlük kontrolü |
| [9.15 Veri bütünlüğü denetimi](kategori-09-veri-yonetimi/09-15-veri-butunlugu-denetimi.md) | ARKA PLAN | `job-status` | `job.status` | `job-status` | Hash/denetim işi; sonuç kartı |

### 10 — Kişisel Organizasyon (12 görev)

[Kategori kaynağı](kategori-10-kisisel-organizasyon/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [10.1 Takvim yönetimi](kategori-10-kisisel-organizasyon/10-01-takvim-yonetimi.md) | WIDGET | `schema-card` | `widget.calendar` | `calendar-planner` | Gün/hafta takvimi, yaklaşan etkinlik |
| [10.2 Hatırlatıcı oluşturma](kategori-10-kisisel-organizasyon/10-02-hatirlatici-olusturma.md) | WIDGET | `schema-card` | `widget.calendar` | `calendar-planner` | Tarih/saat, tekrar ve bildirim |
| [10.3 Görev planlama](kategori-10-kisisel-organizasyon/10-03-gorev-planlama.md) | UYGULAMA | `workspace` | `workspace.planner` | `calendar-planner` | Görev listesi, öncelikler, plan |
| [10.4 Not tutma](kategori-10-kisisel-organizasyon/10-04-not-tutma.md) | WIDGET | `schema-card` | `widget.text` | `card-schema` | Hızlı not, etiketler, kaydet |
| [10.5 Günlük tutma](kategori-10-kisisel-organizasyon/10-05-gunluk-tutma.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Günlük editörü ve tarih listesi |
| [10.6 Alışkanlık takibi](kategori-10-kisisel-organizasyon/10-06-aliskanlik-takibi.md) | WIDGET | `schema-card` | `widget.tracker` | `calendar-planner` | Alışkanlık serisi, günlük işaretleme |
| [10.7 Zaman ölçme](kategori-10-kisisel-organizasyon/10-07-zaman-olcme.md) | WIDGET | `schema-card` | `widget.timer` | `calendar-planner` | Kronometre, sayaç ve durdur |
| [10.8 Kişi rehberi yönetimi](kategori-10-kisisel-organizasyon/10-08-kisi-rehberi-yonetimi.md) | UYGULAMA | `workspace` | `workspace.records` | `structured-data` | Kişiler listesi, ayrıntılar ve arama |
| [10.9 Bilgi arşivi oluşturma](kategori-10-kisisel-organizasyon/10-09-bilgi-arsivi-olusturma.md) | UYGULAMA | `workspace` | `workspace.archive` | `structured-data` | Bilgi rafı, arama, etiketler |
| [10.10 Proje yönetimi](kategori-10-kisisel-organizasyon/10-10-proje-yonetimi.md) | UYGULAMA | `workspace` | `workspace.planner` | `calendar-planner` | Kanban/takvim ve proje ayrıntıları |
| [10.11 İş takibi](kategori-10-kisisel-organizasyon/10-11-is-takibi.md) | WIDGET | `schema-card` | `widget.planner` | `calendar-planner` | İş durum listesi, hızlı güncelleme |
| [10.12 Randevu planlama](kategori-10-kisisel-organizasyon/10-12-randevu-planlama.md) | FORM | `schema-form` | `form.calendar` | `form-schema` | Kişi, tarih/saat, çakışma ve onay |

### 11 — Ekonomi ve İşletme (15 görev)

[Kategori kaynağı](kategori-11-ekonomi-ve-isletme/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [11.1 Gelir-gider takibi](kategori-11-ekonomi-ve-isletme/11-01-gelir-gider-takibi.md) | WIDGET | `schema-card` | `widget.chart` | `chart-view` | Gelir/gider özeti, hızlı kayıt |
| [11.2 Bütçe oluşturma](kategori-11-ekonomi-ve-isletme/11-02-butce-olusturma.md) | UYGULAMA | `workspace` | `workspace.business` | `structured-data` | Bütçe kategorileri, hedef-gerçekleşen |
| [11.3 Muhasebe işlemleri](kategori-11-ekonomi-ve-isletme/11-03-muhasebe-islemleri.md) | UYGULAMA | `workspace` | `workspace.business` | `structured-data` | Muhasebe defteri, fiş ve rapor |
| [11.4 Fatura oluşturma](kategori-11-ekonomi-ve-isletme/11-04-fatura-olusturma.md) | FORM | `schema-form` | `form.business` | `form-schema` | Müşteri, kalemler, tutar, önizleme |
| [11.5 Stok yönetimi](kategori-11-ekonomi-ve-isletme/11-05-stok-yonetimi.md) | UYGULAMA | `workspace` | `workspace.grid` | `structured-data` | Stok ızgarası, hareketler ve uyarılar |
| [11.6 Sipariş yönetimi](kategori-11-ekonomi-ve-isletme/11-06-siparis-yonetimi.md) | UYGULAMA | `workspace` | `workspace.records` | `structured-data` | Sipariş listesi, durum, ayrıntı |
| [11.7 Maliyet hesaplama](kategori-11-ekonomi-ve-isletme/11-07-maliyet-hesaplama.md) | WIDGET | `schema-card` | `widget.math` | `card-schema` | Maliyet girdileri ve toplam |
| [11.8 Nakit akışı hesaplama](kategori-11-ekonomi-ve-isletme/11-08-nakit-akisi-hesaplama.md) | WIDGET | `schema-card` | `widget.chart` | `chart-view` | Dönemsel nakit akışı grafiği |
| [11.9 Finansal veri analizi](kategori-11-ekonomi-ve-isletme/11-09-finansal-veri-analizi.md) | UYGULAMA | `workspace` | `workspace.chart` | `chart-view` | Finans tablosu, grafik ve filtreler |
| [11.10 Vergi hesaplama](kategori-11-ekonomi-ve-isletme/11-10-vergi-hesaplama.md) | FORM | `schema-form` | `form.business` | `form-schema` | Dönem, veri, oran/kural ve sonuç |
| [11.11 Müşteri yönetimi](kategori-11-ekonomi-ve-isletme/11-11-musteri-yonetimi.md) | UYGULAMA | `workspace` | `workspace.records` | `structured-data` | Müşteri listesi, kayıt ve etkinlik |
| [11.12 Satış analizi](kategori-11-ekonomi-ve-isletme/11-12-satis-analizi.md) | UYGULAMA | `workspace` | `workspace.chart` | `chart-view` | Satış panosu ve karşılaştırmalar |
| [11.13 Tedarik yönetimi](kategori-11-ekonomi-ve-isletme/11-13-tedarik-yonetimi.md) | UYGULAMA | `workspace` | `workspace.records` | `structured-data` | Tedarikçi, sipariş ve teslimat tablosu |
| [11.14 Üretim planlama](kategori-11-ekonomi-ve-isletme/11-14-uretim-planlama.md) | UYGULAMA | `workspace` | `workspace.planner` | `calendar-planner` | Üretim takvimi, kapasite ve çizelge |
| [11.15 Kaynak planlama](kategori-11-ekonomi-ve-isletme/11-15-kaynak-planlama.md) | UYGULAMA | `workspace` | `workspace.planner` | `calendar-planner` | Kaynak kapasitesi, tahsis, zaman çizgisi |

### 12 — Eğitim (12 görev)

[Kategori kaynağı](kategori-12-egitim/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [12.1 Ders içeriği hazırlama](kategori-12-egitim/12-01-ders-icerigi-hazirlama.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Ders editörü, bölüm ve materyaller |
| [12.2 Soru oluşturma](kategori-12-egitim/12-02-soru-olusturma.md) | FORM | `schema-form` | `form.learning` | `form-schema` | Konu, zorluk, soru tipi, önizleme |
| [12.3 Sınav oluşturma](kategori-12-egitim/12-03-sinav-olusturma.md) | UYGULAMA | `workspace` | `workspace.learning` | `learning-workspace` | Sınav oluşturucu, soru ve puan |
| [12.4 Alıştırma hazırlama](kategori-12-egitim/12-04-alistirma-hazirlama.md) | FORM | `schema-form` | `form.learning` | `form-schema` | Konu, seviye, alıştırma ve önizleme |
| [12.5 Öğrenme kartı oluşturma](kategori-12-egitim/12-05-ogrenme-karti-olusturma.md) | WIDGET | `schema-card` | `widget.learning` | `card-schema` | Ön/arka kart, tekrar ve ilerleme |
| [12.6 Öğrenme ilerlemesini takip etme](kategori-12-egitim/12-06-ogrenme-ilerlemesini-takip-etme.md) | WIDGET | `schema-card` | `widget.tracker` | `calendar-planner` | İlerleme çubuğu, konu ve sonuç |
| [12.7 Dil öğrenme](kategori-12-egitim/12-07-dil-ogrenme.md) | UYGULAMA | `workspace` | `workspace.learning` | `learning-workspace` | Ders, dinleme, alıştırma |
| [12.8 Matematik öğretimi](kategori-12-egitim/12-08-matematik-ogretimi.md) | UYGULAMA | `workspace` | `workspace.learning` | `learning-workspace` | Problem, adım, grafik/çözüm |
| [12.9 Bilimsel deney simülasyonu](kategori-12-egitim/12-09-bilimsel-deney-simulasyonu.md) | UYGULAMA | `workspace` | `workspace.simulation` | `technical-scene` | Deney simülasyonu, parametre ve sonuç |
| [12.10 Eğitim materyali arşivleme](kategori-12-egitim/12-10-egitim-materyali-arsivleme.md) | UYGULAMA | `workspace` | `workspace.archive` | `structured-data` | Materyal rafı ve arama |
| [12.11 Ödev yönetimi](kategori-12-egitim/12-11-odev-yonetimi.md) | UYGULAMA | `workspace` | `workspace.planner` | `calendar-planner` | Ödev listesi, teslim ve geri bildirim |
| [12.12 Eğitim programı planlama](kategori-12-egitim/12-12-egitim-programi-planlama.md) | UYGULAMA | `workspace` | `workspace.planner` | `calendar-planner` | Müfredat takvimi ve ders planı |

### 13 — Mühendislik ve Bilim (16 görev)

[Kategori kaynağı](kategori-13-muhendislik-ve-bilim/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [13.1 Bilimsel hesaplama](kategori-13-muhendislik-ve-bilim/13-01-bilimsel-hesaplama.md) | UYGULAMA | `workspace` | `workspace.notebook` | `compute-workspace` | Bilimsel çalışma defteri, ifade ve sonuç |
| [13.2 Fizik simülasyonu](kategori-13-muhendislik-ve-bilim/13-02-fizik-simulasyonu.md) | UYGULAMA | `workspace` | `workspace.simulation` | `technical-scene` | Fizik sahnesi, parametreler, zaman |
| [13.3 Kimyasal modelleme](kategori-13-muhendislik-ve-bilim/13-03-kimyasal-modelleme.md) | UYGULAMA | `workspace` | `workspace.chemistry` | `technical-scene` | Kimyasal yapı editörü ve özellikler |
| [13.4 Moleküler modelleme](kategori-13-muhendislik-ve-bilim/13-04-molekuler-modelleme.md) | UYGULAMA | `workspace` | `workspace.scene3d` | `technical-scene` | 3B molekül görünümü, bağ ve seçim |
| [13.5 Elektronik devre tasarlama](kategori-13-muhendislik-ve-bilim/13-05-elektronik-devre-tasarlama.md) | UYGULAMA | `workspace` | `workspace.cad` | `technical-scene` | Devre şeması tuvali, eleman kütüphanesi |
| [13.6 Devre simülasyonu](kategori-13-muhendislik-ve-bilim/13-06-devre-simulasyonu.md) | UYGULAMA | `workspace` | `workspace.simulation` | `technical-scene` | Devre şeması ve dalga grafiği |
| [13.7 Mekanik tasarım](kategori-13-muhendislik-ve-bilim/13-07-mekanik-tasarim.md) | UYGULAMA | `workspace` | `workspace.cad` | `technical-scene` | CAD görünümü, ölçü ve nesne ağacı |
| [13.8 Yapısal analiz](kategori-13-muhendislik-ve-bilim/13-08-yapisal-analiz.md) | UYGULAMA | `workspace` | `workspace.simulation` | `technical-scene` | Yapı modeli, yükler, sonuç alanı |
| [13.9 Akışkan simülasyonu](kategori-13-muhendislik-ve-bilim/13-09-akiskan-simulasyonu.md) | UYGULAMA | `workspace` | `workspace.simulation` | `technical-scene` | Akış alanı, çözüm ağı, animasyon |
| [13.10 Isı transferi hesaplama](kategori-13-muhendislik-ve-bilim/13-10-isi-transferi-hesaplama.md) | UYGULAMA | `workspace` | `workspace.simulation` | `technical-scene` | Isı sınırları, parametreler, alan grafiği |
| [13.11 Mimari modelleme](kategori-13-muhendislik-ve-bilim/13-11-mimari-modelleme.md) | UYGULAMA | `workspace` | `workspace.cad` | `technical-scene` | Mimari 2B/3B plan ve katman |
| [13.12 Üç boyutlu baskı hazırlama](kategori-13-muhendislik-ve-bilim/13-12-uc-boyutlu-baski-hazirlama.md) | UYGULAMA | `workspace` | `workspace.scene3d` | `technical-scene` | Baskı katman önizleme, dilimleme ayarları |
| [13.13 Ölçüm verisi analizi](kategori-13-muhendislik-ve-bilim/13-13-olcum-verisi-analizi.md) | UYGULAMA | `workspace` | `workspace.chart` | `chart-view` | Ölçüm grafikleri, veri tablosu |
| [13.14 Laboratuvar verisi yönetimi](kategori-13-muhendislik-ve-bilim/13-14-laboratuvar-verisi-yonetimi.md) | UYGULAMA | `workspace` | `workspace.records` | `structured-data` | Numune/deney kayıt tablosu |
| [13.15 Robotik sistem kontrolü](kategori-13-muhendislik-ve-bilim/13-15-robotik-sistem-kontrolu.md) | UYGULAMA | `workspace` | `workspace.device` | `native-bridge` | Robot durumu, güvenli kontrol ve durdurma |
| [13.16 Coğrafi veri analizi](kategori-13-muhendislik-ve-bilim/13-16-cografi-veri-analizi.md) | UYGULAMA | `workspace` | `workspace.map` | `map-view` | GIS haritası, katmanlar ve analiz |

### 14 — Sağlık ve Erişilebilirlik (12 görev)

[Kategori kaynağı](kategori-14-saglik-ve-erisilebilirlik/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [14.1 Sağlık kayıtlarını düzenleme](kategori-14-saglik-ve-erisilebilirlik/14-01-saglik-kayitlarini-duzenleme.md) | UYGULAMA | `workspace` | `workspace.records` | `structured-data` | Yetkili sağlık kayıtları ve düzenleme |
| [14.2 Randevu takibi](kategori-14-saglik-ve-erisilebilirlik/14-02-randevu-takibi.md) | WIDGET | `schema-card` | `widget.calendar` | `calendar-planner` | Randevu kartı, tarih ve hatırlatma |
| [14.3 İlaç hatırlatma](kategori-14-saglik-ve-erisilebilirlik/14-03-ilac-hatirlatma.md) | WIDGET | `schema-card` | `widget.calendar` | `calendar-planner` | Kullanıcı tanımlı ilaç saati, teyit |
| [14.4 Uyku takibi](kategori-14-saglik-ve-erisilebilirlik/14-04-uyku-takibi.md) | WIDGET | `schema-card` | `widget.tracker` | `calendar-planner` | Uyku zaman çizgisi, trend |
| [14.5 Fiziksel aktivite takibi](kategori-14-saglik-ve-erisilebilirlik/14-05-fiziksel-aktivite-takibi.md) | WIDGET | `schema-card` | `widget.tracker` | `calendar-planner` | Aktivite süresi/adım özeti |
| [14.6 Sağlık ölçümlerini kaydetme](kategori-14-saglik-ve-erisilebilirlik/14-06-saglik-olcumlerini-kaydetme.md) | FORM | `schema-form` | `form.records` | `form-schema` | Ölçüm türü, değer, birim, tarih |
| [14.7 Ekran okuma](kategori-14-saglik-ve-erisilebilirlik/14-07-ekran-okuma.md) | ARKA PLAN | `job-status` | `job.access` | `job-status` | Ekran okuyucu hizmeti ve erişilebilir kontrol |
| [14.8 Ekran büyütme](kategori-14-saglik-ve-erisilebilirlik/14-08-ekran-buyutme.md) | WIDGET | `schema-card` | `widget.access` | `native-bridge` | Büyütme seviyesi, geçiş kısayolu |
| [14.9 Sesli cihaz kontrolü](kategori-14-saglik-ve-erisilebilirlik/14-09-sesli-cihaz-kontrolu.md) | SOHBET | `conversation` | `chat.access` | `native-bridge` | Sesli komut, geri bildirim, onay |
| [14.10 Alternatif klavye kullanımı](kategori-14-saglik-ve-erisilebilirlik/14-10-alternatif-klavye-kullanimi.md) | WIDGET | `schema-card` | `widget.access` | `native-bridge` | Alternatif klavye seçimi ve ayarlar |
| [14.11 Renk ve kontrast uyarlama](kategori-14-saglik-ve-erisilebilirlik/14-11-renk-ve-kontrast-uyarlama.md) | WIDGET | `schema-card` | `widget.access` | `native-bridge` | Renk/kontrast seçimi, önizleme |
| [14.12 Erişilebilir belge oluşturma](kategori-14-saglik-ve-erisilebilirlik/14-12-erisilebilir-belge-olusturma.md) | UYGULAMA | `workspace` | `workspace.document` | `document-pages` | Belge editörü, erişilebilirlik denetimi |

### 15 — Ağ ve Güvenlik (14 görev)

[Kategori kaynağı](kategori-15-ag-ve-guvenlik/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [15.1 Ağ bağlantısı yönetimi](kategori-15-ag-ve-guvenlik/15-01-ag-baglantisi-yonetimi.md) | FORM | `schema-form` | `form.network` | `form-schema` | Bağlantı profili, ağ seçimi ve onay |
| [15.2 Ağ tanılama](kategori-15-ag-ve-guvenlik/15-02-ag-tanilama.md) | WIDGET | `schema-card` | `widget.network` | `native-bridge` | Bağlantı tanılama, sonuç ve uyarı |
| [15.3 Ağ trafiği izleme](kategori-15-ag-ve-guvenlik/15-03-ag-trafigi-izleme.md) | UYGULAMA | `workspace` | `workspace.chart` | `chart-view` | Trafik grafiği, zaman filtresi |
| [15.4 Uzak masaüstü yönetimi](kategori-15-ag-ve-guvenlik/15-04-uzak-masaustu-yonetimi.md) | UYGULAMA | `workspace` | `workspace.live` | `realtime-session` | Yetkili uzak oturum ve bağlantı kontrolü |
| [15.5 Uzak dosya aktarımı](kategori-15-ag-ve-guvenlik/15-05-uzak-dosya-aktarimi.md) | FORM | `schema-form` | `form.transfer` | `form-schema` | Yetkili kaynak/hedef, dosya ve ilerleme |
| [15.6 Parola yönetimi](kategori-15-ag-ve-guvenlik/15-06-parola-yonetimi.md) | UYGULAMA | `workspace` | `workspace.secure` | `secure-workspace` | Kilitli parola kasası, maskeli ayrıntı |
| [15.7 Kimlik doğrulama](kategori-15-ag-ve-guvenlik/15-07-kimlik-dogrulama.md) | FORM | `schema-form` | `form.secure` | `form-schema` | Kimlik doğrulama, ikinci faktör |
| [15.8 Sertifika yönetimi](kategori-15-ag-ve-guvenlik/15-08-sertifika-yonetimi.md) | FORM | `schema-form` | `form.secure` | `form-schema` | Sertifika ayrıntısı, süre, yenileme onayı |
| [15.9 Güvenlik duvarı yönetimi](kategori-15-ag-ve-guvenlik/15-09-guvenlik-duvari-yonetimi.md) | UYGULAMA | `workspace` | `workspace.network` | `native-bridge` | Kural tablosu, önizleme, açık onay |
| [15.10 Yetkilendirme](kategori-15-ag-ve-guvenlik/15-10-yetkilendirme.md) | UYGULAMA | `workspace` | `workspace.secure` | `secure-workspace` | Rol/izin matrisi ve değişiklik onayı |
| [15.11 Sistem güvenliği denetimi](kategori-15-ag-ve-guvenlik/15-11-sistem-guvenligi-denetimi.md) | ARKA PLAN | `job-status` | `job.status` | `job-status` | Denetim işi, bulgular ve rapor |
| [15.12 Zararlı yazılım tespiti](kategori-15-ag-ve-guvenlik/15-12-zararli-yazilim-tespiti.md) | ARKA PLAN | `job-status` | `job.status` | `job-status` | Tarama işi, bulgu ve karantina onayı |
| [15.13 Kayıt analizi](kategori-15-ag-ve-guvenlik/15-13-kayit-analizi.md) | UYGULAMA | `workspace` | `workspace.logs` | `structured-data` | Kayıt gezgini, filtre ve zaman |
| [15.14 Güvenli iletişim](kategori-15-ag-ve-guvenlik/15-14-guvenli-iletisim.md) | UYGULAMA | `workspace` | `workspace.inbox` | `structured-data` | Güvenli iletişim oturumu ve kimlik |

### 16 — Coğrafya ve Ulaşım (10 görev)

[Kategori kaynağı](kategori-16-cografya-ve-ulasim/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [16.1 Harita görüntüleme](kategori-16-cografya-ve-ulasim/16-01-harita-goruntuleme.md) | WIDGET | `schema-card` | `widget.map` | `map-view` | Harita kartı, yakınlaştırma ve katman |
| [16.2 Harita düzenleme](kategori-16-cografya-ve-ulasim/16-02-harita-duzenleme.md) | UYGULAMA | `workspace` | `workspace.map` | `map-view` | Harita editörü, geometri, katmanlar |
| [16.3 Konum belirleme](kategori-16-cografya-ve-ulasim/16-03-konum-belirleme.md) | WIDGET | `schema-card` | `widget.map` | `map-view` | İzinli konum, koordinat ve doğruluk |
| [16.4 Rota planlama](kategori-16-cografya-ve-ulasim/16-04-rota-planlama.md) | WIDGET | `schema-card` | `widget.map` | `map-view` | Başlangıç/hedef, rota, süre |
| [16.5 Mesafe hesaplama](kategori-16-cografya-ve-ulasim/16-05-mesafe-hesaplama.md) | WIDGET | `schema-card` | `widget.map` | `map-view` | İki nokta, mesafe ve birim |
| [16.6 Coğrafi veri işleme](kategori-16-cografya-ve-ulasim/16-06-cografi-veri-isleme.md) | UYGULAMA | `workspace` | `workspace.map` | `map-view` | GIS çalışma alanı, işlem parametreleri |
| [16.7 Uydu görüntüsü işleme](kategori-16-cografya-ve-ulasim/16-07-uydu-goruntusu-isleme.md) | UYGULAMA | `workspace` | `workspace.map` | `map-view` | Uydu görüntüsü, bantlar ve katmanlar |
| [16.8 Arazi analizi](kategori-16-cografya-ve-ulasim/16-08-arazi-analizi.md) | UYGULAMA | `workspace` | `workspace.map` | `map-view` | Topoğrafya, yükselti ve alan grafikleri |
| [16.9 Ulaşım planlama](kategori-16-cografya-ve-ulasim/16-09-ulasim-planlama.md) | UYGULAMA | `workspace` | `workspace.map` | `map-view` | Ulaşım ağı, zaman ve alternatifler |
| [16.10 Hava durumu takibi](kategori-16-cografya-ve-ulasim/16-10-hava-durumu-takibi.md) | WIDGET | `schema-card` | `widget.chart` | `chart-view` | Hava tahmini, konum ve güncelleme |

### 17 — Akıllı Cihazlar (8 görev)

[Kategori kaynağı](kategori-17-akilli-cihazlar/README.md)

| Görev | UI türü | Görünüm mimarisi | Şablon | Renderer profili | Ekran / bileşen |
|---|---|---|---|---|---|
| [17.1 Sensör verisi okuma](kategori-17-akilli-cihazlar/17-01-sensor-verisi-okuma.md) | WIDGET | `schema-card` | `widget.device` | `native-bridge` | Sensör değerleri, birimler ve zaman |
| [17.2 Cihaz kontrolü](kategori-17-akilli-cihazlar/17-02-cihaz-kontrolu.md) | WIDGET | `schema-card` | `widget.device` | `native-bridge` | Cihaz anahtarı, durum; riskli işte onay |
| [17.3 Ev otomasyonu](kategori-17-akilli-cihazlar/17-03-ev-otomasyonu.md) | UYGULAMA | `workspace` | `workspace.device` | `native-bridge` | Oda/cihaz panosu ve otomasyon kuralları |
| [17.4 Enerji tüketimi izleme](kategori-17-akilli-cihazlar/17-04-enerji-tuketimi-izleme.md) | WIDGET | `schema-card` | `widget.chart` | `chart-view` | Anlık tüketim, günlük trend |
| [17.5 Zamanlanmış cihaz kontrolü](kategori-17-akilli-cihazlar/17-05-zamanlanmis-cihaz-kontrolu.md) | FORM | `schema-form` | `form.calendar` | `form-schema` | Cihaz, zaman çizelgesi ve onay |
| [17.6 Nesnelerin interneti yönetimi](kategori-17-akilli-cihazlar/17-06-nesnelerin-interneti-yonetimi.md) | UYGULAMA | `workspace` | `workspace.device` | `native-bridge` | IoT cihaz envanteri, bağlantı durumu |
| [17.7 Olay tabanlı otomasyon](kategori-17-akilli-cihazlar/17-07-olay-tabanli-otomasyon.md) | UYGULAMA | `workspace` | `workspace.dag` | `graph-workspace` | Tetikleyici-koşul-eylem akış editörü |
| [17.8 Cihazlar arası iletişim](kategori-17-akilli-cihazlar/17-08-cihazlar-arasi-iletisim.md) | ARKA PLAN | `job-status` | `job.status` | `job-status` | İletişim oturumu, bağlantı/teslim durumu |

## 8. Kaynak ve karar durumu

- Linear P-PAT-6: kategori ve tekil görev adları; [özgün ana katalog](00-ana-katalog.md).
- Linear PAT-251: dört katman ve SP03 kapsamındaki açık kaynak çekirdek adayları.
- Kullanıcı kararı (27.12.2026): Tauri ana uygulama kabuğu olarak seçilmiştir.
- [Tauri 2 resmî mimari](https://v2.tauri.app/concept/architecture/), [platformlar ve başlangıç](https://v2.tauri.app/start/), [güvenlik yaklaşımı](https://v2.tauri.app/security/) ve [capability sınırları](https://v2.tauri.app/security/capabilities/).
- SkillPack_Temporal_Arayuz_Katalogu.pdf (27.12.2026, v1.0): 241 görev türü ve birincil bileşen önerileri.
- Daha önceki SkillPack tasarım görüşmeleri: tek dinamik uygulama, Siri tipi komut, Temporal koordinasyonu; kullanıcı tarafından doğrulanmış izinli becerileri yeniden kullanma yaklaşımı. Bu ek, kişisel sohbetleri yayımlamaz; yalnızca teknik tasarım kararlarını yansıtır.

Doğrulama: 17 kategori ve 241 farklı görev kimliği; 120/62/35/13/6/5 UI adedi korunmuştur. Kaynak belgeler değiştirilmez. Tauri ana kabuk kararı onaylanmıştır. UI şablonları, renderer profilleri, uzman motorları ve kesin sürümler üretim testine tabi tasarım sözleşmesidir. Tauri kodu veya paketleri bu belge değişikliğiyle üretilmemiştir.
