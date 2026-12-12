# Beceri kataloğu: 100 sektör

Sürüm 0.1.0. Üretim sırası tablo sırasıdır; bir beceri ilk geçtiği sektörde üretilir, sonra yeniden kullanılır.

## Özet

- 100 uygulamanın zincirlerinde toplam 410 beceri adımı var.
- Benzersiz beceri: 74. Bunların 20 tanesi ortak çekirdek, 51 tanesi alan becerisi, 3 tanesi katalogda zaten var.
- Her uygulama için ayrı paket üretilseydi 410 paket gerekirdi; ortak tablo sözleşmesiyle 71 yeni paket yetiyor.
- Alan becerisi gerektirmeyen sektör: 46.

## Ortak tablo sözleşmesi

Bütün çekirdek beceriler aynı biçimi alır ve verir: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`. Ondalıklar kayıpsız metin olarak taşınır. Beceriler bu yüzden lego gibi birbirine takılır; zincir planı yalnız sıra ve parametre verir.

## Ortak çekirdek beceriler

| Beceri | Tek görev | Kullanan sektör | İlk üretildiği sektör |
| --- | --- | --- | --- |
| `csv-table-read` | CSV metnini ortak tablo biçimine çevirir (başlık zorunlu, değerler metin). | 99 | 1 |
| `table-xlsx-write` | Ortak tabloyu tek sayfalık XLSX çalışma kitabına yazar (Base64). | 99 | 1 |
| `table-filter-rows` | Tek koşulla satır süzer (=, ≠, <, ≤, >, ≥; ondalık, tarih veya metin). | 3 | 3 |
| `table-sort-rows` | Satırları verilen sütunlara göre kararlı sıralar. | 7 | 2 |
| `table-join` | İki tabloyu anahtar sütunla iç birleşimle birleştirir. | 8 | 13 |
| `table-group-sum` | Anahtar sütunlara göre ondalık sütunları kayıpsız toplar. | 45 | 1 |
| `table-group-count` | Anahtar sütunlara göre satır sayar. | 10 | 13 |
| `table-column-subtract` | İki sütunun farkını yeni sütun olarak yazar. | 1 | 100 |
| `table-column-multiply` | İki sütunun (ya da sütun ile sabitin) çarpımını yeni sütun olarak yazar. | 12 | 1 |
| `table-column-divide` | Bölme sonucunu belirtilen basamağa yuvarlayarak yeni sütun yazar. | 24 | 15 |
| `table-column-round` | Sütunu belirtilen basamağa belirtilen kuralla yuvarlar. | 6 | 5 |
| `table-column-stats` | Bir sütunun adet, toplam, en küçük, en büyük ve ortalamasını verir. | 1 | 27 |
| `date-to-period` | Tarih sütununu ay, çeyrek, yıl ya da ISO hafta anahtarına çevirir. | 5 | 15 |
| `date-diff-days` | İki tarih sütunu arasındaki gün farkını yazar. | 10 | 44 |
| `date-add-days` | Tarih sütununa gün sayısı ekleyip yeni tarih sütunu yazar. | 4 | 3 |
| `table-threshold-flag` | Değer alt ya da üst eşiğin dışındaysa işaret sütunu yazar. | 7 | 10 |
| `table-running-total` | Sıralı satırlarda birikimli toplam yazar. | 1 | 42 |
| `table-bucketize` | Değeri verilen aralık tablosuna göre etikete çevirir (yaşlandırma, harf notu). | 7 | 42 |
| `table-allocate-by-weight` | Bir tutarı ağırlıklara göre en büyük kalan yöntemiyle kuruşu kuruşuna dağıtır. | 1 | 29 |
| `tiered-rate-apply` | Kademeli oran tablosunu bir değere uygular (tarife, telif, prim). | 3 | 16 |

## Sektörler

| No | Grup | Sektör | Uygulama | Beceri sayısı | Bu sektörde yeni | Beceriler |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | İmalat ve sanayi | Genel imalat (üretim hattı) | Hat bazında OEE raporu | 5 | 5 | **csv-table-read**, **table-column-multiply**, **table-group-sum**, **oee-calc**, **table-xlsx-write** |
| 2 | İmalat ve sanayi | Otomotiv yan sanayi | Tedarikçi PPM kalite raporu | 5 | 2 | csv-table-read, table-group-sum, **ppm-defect-rate**, **table-sort-rows**, table-xlsx-write |
| 3 | İmalat ve sanayi | Gıda üretimi | Parti raf ömrü ve FEFO sevk listesi | 5 | 2 | csv-table-read, **date-add-days**, **table-filter-rows**, table-sort-rows, table-xlsx-write |
| 4 | İmalat ve sanayi | Tekstil ve hazır giyim | Beden oranına göre kesim planı | 3 | 1 | csv-table-read, **size-ratio-cut-plan**, table-xlsx-write |
| 5 | İmalat ve sanayi | Kimya | Reçete ölçekleme (parti büyüklüğü) | 4 | 2 | csv-table-read, **recipe-scale**, **table-column-round**, table-xlsx-write |
| 6 | İmalat ve sanayi | Metal işleme (CNC) | Talaşlı imalat kesme süresi | 4 | 1 | csv-table-read, **cnc-cutting-time**, table-group-sum, table-xlsx-write |
| 7 | İmalat ve sanayi | Plastik enjeksiyon | Kalıp göz başına saatlik çıktı | 3 | 1 | csv-table-read, **injection-output-rate**, table-xlsx-write |
| 8 | İmalat ve sanayi | Mobilya | Levha (panel) ihtiyacı | 5 | 1 | csv-table-read, table-column-multiply, table-group-sum, **panel-sheet-requirement**, table-xlsx-write |
| 9 | İmalat ve sanayi | Elektronik montaj | Çok seviyeli BOM malzeme ihtiyacı | 4 | 1 | csv-table-read, **bom-explode**, table-group-sum, table-xlsx-write |
| 10 | İmalat ve sanayi | İlaç üretimi | Parti verim uzlaştırması | 4 | 2 | csv-table-read, **batch-yield-reconciliation**, **table-threshold-flag**, table-xlsx-write |
| 11 | İmalat ve sanayi | Ambalaj | Palet yükleme planı | 3 | 1 | csv-table-read, **pallet-load-count**, table-xlsx-write |
| 12 | İmalat ve sanayi | Döküm ve dövme | Döküm ağırlığı ve besleyici payı | 3 | 1 | csv-table-read, **casting-pour-weight**, table-xlsx-write |
| 13 | İmalat ve sanayi | Bakım planlama | MTBF / MTTR raporu | 6 | 3 | csv-table-read, table-group-sum, **table-group-count**, **table-join**, **mtbf-mttr**, table-xlsx-write |
| 14 | İmalat ve sanayi | Kalite kontrol (SPC) | X̄-R kontrol limitleri | 4 | 1 | csv-table-read, **spc-xbar-r-limits**, table-threshold-flag, table-xlsx-write |
| 15 | İmalat ve sanayi | Enerji yoğun sanayi (çimento, cam) | Özgül enerji tüketimi (kWh/ton) | 5 | 2 | csv-table-read, **date-to-period**, table-group-sum, **table-column-divide**, table-xlsx-write |
| 16 | Enerji, su ve çevre | Elektrik dağıtımı | Kademeli tarife fatura hesabı | 4 | 1 | csv-table-read, **tiered-rate-apply**, table-column-round, table-xlsx-write |
| 17 | Enerji, su ve çevre | Güneş enerjisi | PV yıllık üretim tahmini | 4 | 1 | csv-table-read, **pv-yield-estimate**, table-group-sum, table-xlsx-write |
| 18 | Enerji, su ve çevre | Rüzgâr enerjisi | Kapasite faktörü raporu | 5 | 0 | csv-table-read, date-to-period, table-group-sum, table-column-divide, table-xlsx-write |
| 19 | Enerji, su ve çevre | Doğalgaz dağıtımı | Sm³ → kWh enerji dönüşümü | 4 | 1 | csv-table-read, **gas-sm3-to-kwh**, table-group-sum, table-xlsx-write |
| 20 | Enerji, su ve çevre | Su ve kanalizasyon | Su kayıp-kaçak dengesi | 3 | 1 | csv-table-read, **water-balance-nrw**, table-xlsx-write |
| 21 | Enerji, su ve çevre | Atık yönetimi | Atık kodu bazında tonaj beyanı | 4 | 1 | csv-table-read, **ewc-code-validate**, table-group-sum, table-xlsx-write |
| 22 | Enerji, su ve çevre | Karbon ve emisyon muhasebesi | Kapsam 1-2 emisyon hesabı | 4 | 1 | csv-table-read, **emission-factor-apply**, table-group-sum, table-xlsx-write |
| 23 | Enerji, su ve çevre | Madencilik | Cevher tenörü ve metal içeriği | 5 | 0 | csv-table-read, table-column-multiply, table-group-sum, table-column-divide, table-xlsx-write |
| 24 | İnşaat ve gayrimenkul | İnşaat taahhüt | Metraj ve hakediş | 4 | 1 | csv-table-read, **progress-payment**, table-group-sum, table-xlsx-write |
| 25 | İnşaat ve gayrimenkul | Hazır beton | Beton karışım miktarları | 3 | 1 | csv-table-read, **concrete-mix-quantities**, table-xlsx-write |
| 26 | İnşaat ve gayrimenkul | Mimarlık | Emsal (KAKS) ve TAKS denetimi | 3 | 1 | csv-table-read, **floor-area-ratio-check**, table-xlsx-write |
| 27 | İnşaat ve gayrimenkul | Gayrimenkul satış | m² birim fiyat karşılaştırması | 4 | 1 | csv-table-read, table-column-divide, **table-column-stats**, table-xlsx-write |
| 28 | İnşaat ve gayrimenkul | Gayrimenkul kiralama | Kira artış hesabı | 3 | 1 | csv-table-read, **rent-indexation**, table-xlsx-write |
| 29 | İnşaat ve gayrimenkul | Tesis ve site yönetimi | Aidat paylaştırma (arsa payı) | 3 | 1 | csv-table-read, **table-allocate-by-weight**, table-xlsx-write |
| 30 | İnşaat ve gayrimenkul | Asansör ve teknik denetim | Periyodik kontrol takvimi | 5 | 0 | csv-table-read, date-add-days, table-filter-rows, table-sort-rows, table-xlsx-write |
| 31 | Tarım, hayvancılık, ormancılık ve balıkçılık | Bitkisel üretim | Gübre (N-P-K) ihtiyacı | 3 | 1 | csv-table-read, **fertilizer-npk-requirement**, table-xlsx-write |
| 32 | Tarım, hayvancılık, ormancılık ve balıkçılık | Sulama | Bitki su ihtiyacı (ET0 × Kc) | 4 | 1 | csv-table-read, **crop-water-requirement**, table-group-sum, table-xlsx-write |
| 33 | Tarım, hayvancılık, ormancılık ve balıkçılık | Süt hayvancılığı | Süt verimi ve yem dönüşüm oranı | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 34 | Tarım, hayvancılık, ormancılık ve balıkçılık | Kanatlı yetiştiriciliği | FCR ve Avrupa verim faktörü (EPEF) | 3 | 1 | csv-table-read, **epef-calc**, table-xlsx-write |
| 35 | Tarım, hayvancılık, ormancılık ve balıkçılık | Ormancılık | Tomruk hacmi (Huber) | 4 | 1 | csv-table-read, **tree-volume-huber**, table-group-sum, table-xlsx-write |
| 36 | Tarım, hayvancılık, ormancılık ve balıkçılık | Su ürünleri | Biyokütle ve günlük yem miktarı | 4 | 1 | csv-table-read, **fish-feeding-table**, table-group-sum, table-xlsx-write |
| 37 | Tarım, hayvancılık, ormancılık ve balıkçılık | Tohum ve fidecilik | Ekim normu | 3 | 1 | csv-table-read, **seeding-rate**, table-xlsx-write |
| 38 | Ticaret ve perakende | Perakende | Aylık satış raporu | 3 | 0 | sales-csv-read, sales-monthly-total, sales-xlsx-write |
| 39 | Ticaret ve perakende | Toptan ticaret | Yeniden sipariş noktası | 4 | 1 | csv-table-read, **reorder-point**, table-threshold-flag, table-xlsx-write |
| 40 | Ticaret ve perakende | Stok yönetimi | Ekonomik sipariş miktarı (EOQ) | 3 | 1 | csv-table-read, **eoq-calc**, table-xlsx-write |
| 41 | Ticaret ve perakende | E-ticaret | Pazar yeri net hakediş | 4 | 1 | csv-table-read, **marketplace-fee-net**, table-group-sum, table-xlsx-write |
| 42 | Ticaret ve perakende | Market zinciri | ABC stok sınıflandırması | 6 | 2 | csv-table-read, table-sort-rows, **table-running-total**, table-column-divide, **table-bucketize**, table-xlsx-write |
| 43 | Ticaret ve perakende | Akaryakıt istasyonu | Tank kalibrasyonu (cm → litre) | 3 | 1 | csv-table-read, **tank-strapping-lookup**, table-xlsx-write |
| 44 | Ticaret ve perakende | Eczane | Miad takibi | 5 | 1 | csv-table-read, **date-diff-days**, table-bucketize, table-sort-rows, table-xlsx-write |
| 45 | Ticaret ve perakende | Otomotiv galeri | Stok yaşlandırma | 5 | 0 | csv-table-read, date-diff-days, table-bucketize, table-group-count, table-xlsx-write |
| 46 | Ticaret ve perakende | Kuyumculuk | Milyem ve has altın değeri | 3 | 1 | csv-table-read, **gold-fineness-value**, table-xlsx-write |
| 47 | Lojistik ve ulaşım | Kara taşımacılığı | Desi (hacim ağırlığı) ücreti | 4 | 1 | csv-table-read, **volumetric-weight**, tiered-rate-apply, table-xlsx-write |
| 48 | Lojistik ve ulaşım | Filo yönetimi | Yakıt tüketimi (L/100 km) | 5 | 0 | csv-table-read, table-group-sum, table-column-divide, table-column-multiply, table-xlsx-write |
| 49 | Lojistik ve ulaşım | Depo | Lokasyon doluluk oranı | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 50 | Lojistik ve ulaşım | Denizcilik ve liman | Demuraj ücreti | 4 | 1 | csv-table-read, date-diff-days, **demurrage-charge**, table-xlsx-write |
| 51 | Lojistik ve ulaşım | Hava kargo | Ücretlendirilebilir ağırlık | 4 | 0 | csv-table-read, volumetric-weight, table-group-sum, table-xlsx-write |
| 52 | Lojistik ve ulaşım | Kurye ve son mil | Teslimat SLA başarı oranı | 5 | 0 | csv-table-read, date-diff-days, table-threshold-flag, table-group-count, table-xlsx-write |
| 53 | Lojistik ve ulaşım | Demiryolu | Dingil yükü denetimi | 3 | 1 | csv-table-read, **axle-load-check**, table-xlsx-write |
| 54 | Lojistik ve ulaşım | Gümrük müşavirliği | CIF kıymet hesabı | 4 | 1 | csv-table-read, **cif-value-calc**, table-group-sum, table-xlsx-write |
| 55 | Lojistik ve ulaşım | Toplu taşıma | Hat doluluk oranı | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 56 | Finans, sigorta ve muhasebe | Bankacılık (kredi) | Kredi ödeme planı | 3 | 1 | csv-table-read, **loan-amortization-schedule**, table-xlsx-write |
| 57 | Finans, sigorta ve muhasebe | Mevduat | Net faiz getirisi | 3 | 1 | csv-table-read, **deposit-interest-net**, table-xlsx-write |
| 58 | Finans, sigorta ve muhasebe | Muhasebe | Mizan denetimi | 4 | 1 | csv-table-read, table-group-sum, **trial-balance-check**, table-xlsx-write |
| 59 | Finans, sigorta ve muhasebe | Bordro | Brütten nete ücret | 4 | 1 | csv-table-read, **payroll-gross-to-net**, table-group-sum, table-xlsx-write |
| 60 | Finans, sigorta ve muhasebe | Sigorta | Hasar/prim oranı | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 61 | Finans, sigorta ve muhasebe | Finansal kiralama (leasing) | Kira ödeme planı | 3 | 0 | csv-table-read, loan-amortization-schedule, table-xlsx-write |
| 62 | Finans, sigorta ve muhasebe | Tahsilat | Alacak yaşlandırma | 5 | 0 | csv-table-read, date-diff-days, table-bucketize, table-group-sum, table-xlsx-write |
| 63 | Finans, sigorta ve muhasebe | Portföy yönetimi | Zaman ağırlıklı getiri (TWR) | 3 | 1 | csv-table-read, **portfolio-return-twr**, table-xlsx-write |
| 64 | Finans, sigorta ve muhasebe | Döviz büroları | Kur çevrimi | 5 | 0 | csv-table-read, table-join, table-column-multiply, table-column-round, table-xlsx-write |
| 65 | Sağlık ve sosyal hizmet | Hastane işletmesi | Yatak doluluk ve ortalama yatış süresi | 5 | 0 | csv-table-read, date-diff-days, table-group-sum, table-column-divide, table-xlsx-write |
| 66 | Sağlık ve sosyal hizmet | Tıbbi laboratuvar | Referans aralığı işaretleme | 4 | 0 | csv-table-read, table-join, table-threshold-flag, table-xlsx-write |
| 67 | Sağlık ve sosyal hizmet | Diyetisyenlik | Bazal enerji ihtiyacı (Mifflin-St Jeor) | 3 | 1 | csv-table-read, **bmr-mifflin-st-jeor**, table-xlsx-write |
| 68 | Sağlık ve sosyal hizmet | Diş klinikleri | Koltuk doluluk oranı | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 69 | Sağlık ve sosyal hizmet | Yaşlı ve hasta bakımı | Vardiya başı personel oranı | 5 | 0 | csv-table-read, table-group-count, table-join, table-column-divide, table-xlsx-write |
| 70 | Sağlık ve sosyal hizmet | Veteriner klinikleri | Aşı hatırlatma takvimi | 5 | 0 | csv-table-read, date-add-days, table-filter-rows, table-sort-rows, table-xlsx-write |
| 71 | Sağlık ve sosyal hizmet | Spor salonu | Üyelik yenileme ve kayıp oranı | 5 | 0 | csv-table-read, date-to-period, table-group-count, table-column-divide, table-xlsx-write |
| 72 | Sağlık ve sosyal hizmet | Medikal cihaz servisi | Kalibrasyon periyodu takibi | 5 | 0 | csv-table-read, date-add-days, date-diff-days, table-bucketize, table-xlsx-write |
| 73 | Eğitim, kamu ve sivil toplum | Okullar | Not ortalaması ve harf notu | 6 | 0 | csv-table-read, table-column-multiply, table-group-sum, table-column-divide, table-bucketize, table-xlsx-write |
| 74 | Eğitim, kamu ve sivil toplum | Üniversiteler | AKTS ağırlıklı ortalama (GANO) | 5 | 0 | csv-table-read, table-column-multiply, table-group-sum, table-column-divide, table-xlsx-write |
| 75 | Eğitim, kamu ve sivil toplum | Kurs ve eğitim merkezleri | Devam oranı | 5 | 0 | csv-table-read, table-group-count, table-column-divide, table-threshold-flag, table-xlsx-write |
| 76 | Eğitim, kamu ve sivil toplum | Belediyeler | Emlak vergisi tahakkuku | 5 | 0 | csv-table-read, table-join, table-column-multiply, table-column-round, table-xlsx-write |
| 77 | Eğitim, kamu ve sivil toplum | Kamu ihale | Aşırı düşük teklif sınır değeri | 3 | 1 | csv-table-read, **tender-threshold-value**, table-xlsx-write |
| 78 | Eğitim, kamu ve sivil toplum | Vakıf ve dernekler | Bağış özeti | 4 | 0 | csv-table-read, date-to-period, table-group-sum, table-xlsx-write |
| 79 | Eğitim, kamu ve sivil toplum | Anket ve araştırma | Oran ve hata payı | 4 | 1 | csv-table-read, table-group-count, **survey-margin-of-error**, table-xlsx-write |
| 80 | Turizm, yeme-içme ve kültür | Otelcilik | Doluluk, ADR ve RevPAR | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 81 | Turizm, yeme-içme ve kültür | Restoran | Reçete maliyeti ve yemek maliyeti yüzdesi | 6 | 0 | csv-table-read, table-join, table-column-multiply, table-group-sum, table-column-divide, table-xlsx-write |
| 82 | Turizm, yeme-içme ve kültür | Catering | Porsiyon ölçekleme | 4 | 0 | csv-table-read, recipe-scale, table-column-round, table-xlsx-write |
| 83 | Turizm, yeme-içme ve kültür | Seyahat acentesi | Kişi başı tur fiyatı | 5 | 0 | csv-table-read, table-group-sum, table-column-divide, table-column-multiply, table-xlsx-write |
| 84 | Turizm, yeme-içme ve kültür | Etkinlik ve organizasyon | Bilet satış raporu | 4 | 0 | csv-table-read, table-group-count, table-group-sum, table-xlsx-write |
| 85 | Turizm, yeme-içme ve kültür | Müze ve kültür | Ziyaretçi analizi | 4 | 0 | csv-table-read, date-to-period, table-group-count, table-xlsx-write |
| 86 | Turizm, yeme-içme ve kültür | Yayıncılık ve medya | Kademeli telif hesabı | 4 | 0 | csv-table-read, table-group-sum, tiered-rate-apply, table-xlsx-write |
| 87 | Bilişim, telekom ve profesyonel hizmetler | Yazılım | Hata kaydı SLA raporu | 5 | 0 | csv-table-read, date-diff-days, table-threshold-flag, table-group-count, table-xlsx-write |
| 88 | Bilişim, telekom ve profesyonel hizmetler | Telekom | Arama kaydı (CDR) faturalama | 4 | 1 | csv-table-read, **cdr-billing-rounding**, table-group-sum, table-xlsx-write |
| 89 | Bilişim, telekom ve profesyonel hizmetler | BT hizmetleri | Erişilebilirlik (uptime) yüzdesi | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 90 | Bilişim, telekom ve profesyonel hizmetler | Siber güvenlik | CVSS v3.1 taban skoru | 4 | 1 | csv-table-read, **cvss31-base-score**, table-sort-rows, table-xlsx-write |
| 91 | Bilişim, telekom ve profesyonel hizmetler | Hukuk büroları | Gecikme faizi | 4 | 1 | csv-table-read, date-diff-days, **late-interest-simple**, table-xlsx-write |
| 92 | Bilişim, telekom ve profesyonel hizmetler | Danışmanlık | Saat bazlı proje faturası | 5 | 0 | csv-table-read, table-join, table-column-multiply, table-group-sum, table-xlsx-write |
| 93 | Bilişim, telekom ve profesyonel hizmetler | Mali müşavirlik | KDV oran grubu özeti | 5 | 0 | csv-table-read, table-group-sum, table-column-multiply, table-column-round, table-xlsx-write |
| 94 | Bilişim, telekom ve profesyonel hizmetler | İnsan kaynakları | Yıllık izin hakkı | 4 | 0 | csv-table-read, date-diff-days, table-bucketize, table-xlsx-write |
| 95 | Bilişim, telekom ve profesyonel hizmetler | Reklam ve pazarlama | CTR, CPC ve ROAS | 4 | 0 | csv-table-read, table-group-sum, table-column-divide, table-xlsx-write |
| 96 | Bilişim, telekom ve profesyonel hizmetler | Çağrı merkezi | Erlang C personel ihtiyacı | 3 | 1 | csv-table-read, **erlang-c-staffing**, table-xlsx-write |
| 97 | Bilişim, telekom ve profesyonel hizmetler | Matbaa ve baskı | Kâğıt ihtiyacı (forma ve fire) | 3 | 1 | csv-table-read, **print-sheet-requirement**, table-xlsx-write |
| 98 | Bilişim, telekom ve profesyonel hizmetler | Özel güvenlik | Vardiya ve fazla mesai saatleri | 4 | 1 | csv-table-read, **overtime-hours**, table-group-sum, table-xlsx-write |
| 99 | Bilişim, telekom ve profesyonel hizmetler | Temizlik hizmetleri | m² bazlı adam-saat planı | 4 | 0 | csv-table-read, table-column-divide, table-group-sum, table-xlsx-write |
| 100 | Bilişim, telekom ve profesyonel hizmetler | Ar-Ge | Proje bütçe sapması | 5 | 1 | csv-table-read, table-join, **table-column-subtract**, table-column-divide, table-xlsx-write |

Kalın yazılan beceri o sektörde üretilir.

## Alan becerileri

| Beceri | Tek görev | Sektör |
| --- | --- | --- |
| `oee-calc` | Planlanan süre, çalışma süresi, ideal süre, toplam ve sağlam adetten kullanılabilirlik, performans, kalite ve OEE yüzdesini hesaplar. | 1 |
| `ppm-defect-rate` | Hatalı ve toplam adetten milyonda hata (PPM) değerini hesaplar. | 2 |
| `size-ratio-cut-plan` | Sipariş adetlerini beden oranı ve kat sayısına göre kesim planına çevirir. | 4 |
| `recipe-scale` | Reçete bileşen miktarlarını hedef parti büyüklüğüne oranlar. | 5 |
| `cnc-cutting-time` | Kesme boyu, ilerleme ve devirden işleme süresini hesaplar. | 6 |
| `injection-output-rate` | Göz sayısı, çevrim süresi ve verimden saatlik parça adedini hesaplar. | 7 |
| `panel-sheet-requirement` | Parça alanı, levha ölçüsü ve fire oranından tam levha sayısını hesaplar. | 8 |
| `bom-explode` | Çok seviyeli ürün ağacını üretim adediyle çarparak yaprak malzeme ihtiyacına açar. | 9 |
| `batch-yield-reconciliation` | Teorik ve gerçek miktardan verim yüzdesini ve kabul aralığını hesaplar. | 10 |
| `pallet-load-count` | Koli ve palet ölçülerinden kat başı koli, kat sayısı ve palet başı koliyi hesaplar. | 11 |
| `casting-pour-weight` | Parça hacmi, yoğunluk ve besleyici/yolluk oranından döküm ağırlığını hesaplar. | 12 |
| `mtbf-mttr` | Çalışma süresi, arıza sayısı ve onarım süresinden MTBF ve MTTR hesaplar. | 13 |
| `spc-xbar-r-limits` | Alt grup ölçümlerinden X̄, R ve sabit A2/D3/D4 tablosuyla kontrol limitlerini hesaplar. | 14 |
| `pv-yield-estimate` | Kurulu güç, aylık ışınım ve performans oranından aylık üretimi hesaplar. | 17 |
| `gas-sm3-to-kwh` | Hacmi verilen üst ısıl değerle kWh enerjiye çevirir. | 19 |
| `water-balance-nrw` | Sisteme giren, faturalanan ve faturalanmayan hacimden gelir getirmeyen su oranını hesaplar. | 20 |
| `ewc-code-validate` | Altı haneli atık kodunu biçim ve bölüm tablosuna göre denetler, bölümünü yazar. | 21 |
| `emission-factor-apply` | Faaliyet verisine verilen emisyon faktörü tablosunu uygulayıp ton CO2e hesaplar. | 22 |
| `progress-payment` | Sözleşme miktarı, birim fiyat, gerçekleşme ve önceki hakedişten bu dönem hakedişini hesaplar. | 24 |
| `concrete-mix-quantities` | Su/çimento oranı ve karışım oranlarından m³ başına malzeme miktarını hesaplar. | 25 |
| `floor-area-ratio-check` | Parsel alanı, taban ve toplam inşaat alanından TAKS/KAKS'ı hesaplayıp sınırla karşılaştırır. | 26 |
| `rent-indexation` | Kira bedeline verilen endeks oranını ve tavanı uygulayıp yeni kirayı hesaplar. | 28 |
| `fertilizer-npk-requirement` | Hedef besin miktarı ve gübre içerik yüzdelerinden gübre miktarını hesaplar. | 31 |
| `crop-water-requirement` | Referans evapotranspirasyon, bitki katsayısı ve etkili yağıştan sulama ihtiyacını hesaplar. | 32 |
| `epef-calc` | Yaşama gücü, canlı ağırlık, yaş ve FCR'den EPEF hesaplar. | 34 |
| `tree-volume-huber` | Orta çap ve boydan Huber formülüyle tomruk hacmini hesaplar. | 35 |
| `fish-feeding-table` | Ortalama ağırlık ve su sıcaklığına göre yemleme oranı tablosundan günlük yemi hesaplar. | 36 |
| `seeding-rate` | Hedef bitki sayısı, bin dane ağırlığı, çimlenme ve saflıktan dekara tohum miktarını hesaplar. | 37 |
| `reorder-point` | Günlük talep, tedarik süresi ve emniyet stokundan yeniden sipariş noktasını hesaplar. | 39 |
| `eoq-calc` | Yıllık talep, sipariş ve elde tutma maliyetinden EOQ hesaplar. | 40 |
| `marketplace-fee-net` | Satış tutarına komisyon oranı ve sabit hizmet bedelini uygulayıp net hakedişi hesaplar. | 41 |
| `tank-strapping-lookup` | Ölçülen seviyeyi kalibrasyon tablosunda doğrusal aradeğerlemeyle litreye çevirir. | 43 |
| `gold-fineness-value` | Brüt gram ve milyemden has gram ve verilen gram fiyatıyla değeri hesaplar. | 46 |
| `volumetric-weight` | Ölçüler ve bölenle hacim ağırlığını, gerçek ağırlıkla karşılaştırıp ücretlendirilecek ağırlığı hesaplar. | 47 |
| `demurrage-charge` | Serbest gün ve kademeli günlük ücretle demuraj bedelini hesaplar. | 50 |
| `axle-load-check` | Vagon darası, yük ve dingil sayısından dingil yükünü hesaplayıp hat sınıfı sınırıyla karşılaştırır. | 53 |
| `cif-value-calc` | FOB bedeli, navlun ve sigortadan CIF kıymetini hesaplar. | 54 |
| `loan-amortization-schedule` | Anapara, dönem faizi ve vadeden eşit taksitli ödeme planını kuruş yuvarlamasıyla üretir. | 56 |
| `deposit-interest-net` | Anapara, yıllık faiz, gün ve stopaj oranından brüt ve net faizi hesaplar. | 57 |
| `trial-balance-check` | Hesap bazında borç ve alacak toplamlarından mizanın dengede olup olmadığını denetler. | 58 |
| `payroll-gross-to-net` | Brüt ücrete girdiyle verilen kesinti oranları ve vergi dilimlerini uygulayıp net ücreti hesaplar. | 59 |
| `portfolio-return-twr` | Dönem başı/sonu değer ve nakit akışlarından zaman ağırlıklı getiriyi hesaplar. | 63 |
| `bmr-mifflin-st-jeor` | Kilo, boy, yaş ve cinsiyetten Mifflin-St Jeor bazal enerji ihtiyacını hesaplar. | 67 |
| `tender-threshold-value` | Geçerli teklifler ve yaklaşık maliyetten sınır değeri ihale formülüyle hesaplar. | 77 |
| `survey-margin-of-error` | Örneklem büyüklüğü, oran ve güven düzeyinden hata payını hesaplar. | 79 |
| `cdr-billing-rounding` | Görüşme süresini ilk dilim ve artım kuralıyla yuvarlayıp ücretlendirir. | 88 |
| `cvss31-base-score` | CVSS v3.1 vektör metninden taban skoru ve önem düzeyini hesaplar. | 90 |
| `late-interest-simple` | Anapara, gün ve yıllık orandan basit gecikme faizini hesaplar. | 91 |
| `erlang-c-staffing` | Çağrı sayısı, ortalama süre ve hizmet hedefinden Erlang C ile gereken temsilci sayısını hesaplar. | 96 |
| `print-sheet-requirement` | Tiraj, forma sayısı, tabaka başı forma ve fire oranından tabaka ihtiyacını hesaplar. | 97 |
| `overtime-hours` | Haftalık çalışma saatlerinden verilen haftalık sınırı aşan fazla mesaiyi hesaplar. | 98 |
