"""100 sektörlük beceri kataloğu: kaynak veri ve üretici.

Her sektör için tek uygulama (app) ve o uygulamanın zincirindeki beceriler yazılır. Beceriler üç
sınıftadır: ortak çekirdek (tablo sözleşmesiyle her sektörde yeniden kullanılır), mevcut (katalogda
paketi olan) ve alan becerisi (o sektörün adlandırılmış kuralı). Üretim sırası katalog sırasıdır; bir
beceri ilk geçtiği sektörde üretilir, sonraki sektörler onu yeniden kullanır.

Kullanım (depo kökünden):  python3 chain/katalog/katalog.py   -> katalog-100.json ve KATALOG.md yazar
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Ortak tablo sözleşmesi: {"columns": [ad, ...], "rows": [[metin, ...], ...]}. Değerler metindir; ondalıklar
# kayıpsız metin olarak taşınır. Bütün çekirdek beceriler bu biçimi alır ve verir (lego bağlantısı).
CEKIRDEK = {
    "csv-table-read": "CSV metnini ortak tablo biçimine çevirir (başlık zorunlu, değerler metin).",
    "table-xlsx-write": "Ortak tabloyu tek sayfalık XLSX çalışma kitabına yazar (Base64).",
    "table-filter-rows": "Tek koşulla satır süzer (=, ≠, <, ≤, >, ≥; ondalık, tarih veya metin).",
    "table-sort-rows": "Satırları verilen sütunlara göre kararlı sıralar.",
    "table-join": "İki tabloyu anahtar sütunla iç birleşimle birleştirir.",
    "table-group-sum": "Anahtar sütunlara göre ondalık sütunları kayıpsız toplar.",
    "table-group-count": "Anahtar sütunlara göre satır sayar.",
    "table-column-subtract": "İki sütunun farkını yeni sütun olarak yazar.",
    "table-column-multiply": "İki sütunun (ya da sütun ile sabitin) çarpımını yeni sütun olarak yazar.",
    "table-column-divide": "Bölme sonucunu belirtilen basamağa yuvarlayarak yeni sütun yazar.",
    "table-column-round": "Sütunu belirtilen basamağa belirtilen kuralla yuvarlar.",
    "table-column-stats": "Bir sütunun adet, toplam, en küçük, en büyük ve ortalamasını verir.",
    "date-to-period": "Tarih sütununu ay, çeyrek, yıl ya da ISO hafta anahtarına çevirir.",
    "date-diff-days": "İki tarih sütunu arasındaki gün farkını yazar.",
    "date-add-days": "Tarih sütununa gün sayısı ekleyip yeni tarih sütunu yazar.",
    "table-threshold-flag": "Değer alt ya da üst eşiğin dışındaysa işaret sütunu yazar.",
    "table-running-total": "Sıralı satırlarda birikimli toplam yazar.",
    "table-bucketize": "Değeri verilen aralık tablosuna göre etikete çevirir (yaşlandırma, harf notu).",
    "table-allocate-by-weight": "Bir tutarı ağırlıklara göre en büyük kalan yöntemiyle kuruşu kuruşuna dağıtır.",
    "tiered-rate-apply": "Kademeli oran tablosunu bir değere uygular (tarife, telif, prim).",
}

MEVCUT = {
    "sales-csv-read": "0.1.1", "sales-monthly-total": "0.1.1", "sales-xlsx-write": "0.1.2",
    "csv-select-columns": "0.1.1", "github-blob-read": "0.2.0 (deneysel, ağlı)",
}

R, W = "csv-table-read", "table-xlsx-write"

# (sektör, uygulama, [beceriler], {yeni alan becerisi: tek görev})
SEKTORLER = [
    ("İmalat ve sanayi", [
        ("Genel imalat (üretim hattı)", "Hat bazında OEE raporu",
         [R, "table-column-multiply", "table-group-sum", "oee-calc", W],
         {"oee-calc": "Planlanan süre, çalışma süresi, ideal süre, toplam ve sağlam adetten kullanılabilirlik, performans, kalite ve OEE yüzdesini hesaplar."}),
        ("Otomotiv yan sanayi", "Tedarikçi PPM kalite raporu",
         [R, "table-group-sum", "ppm-defect-rate", "table-sort-rows", W],
         {"ppm-defect-rate": "Hatalı ve toplam adetten milyonda hata (PPM) değerini hesaplar."}),
        ("Gıda üretimi", "Parti raf ömrü ve FEFO sevk listesi",
         [R, "date-add-days", "table-filter-rows", "table-sort-rows", W], {}),
        ("Tekstil ve hazır giyim", "Beden oranına göre kesim planı",
         [R, "size-ratio-cut-plan", W],
         {"size-ratio-cut-plan": "Sipariş adetlerini beden oranı ve kat sayısına göre kesim planına çevirir."}),
        ("Kimya", "Reçete ölçekleme (parti büyüklüğü)",
         [R, "recipe-scale", "table-column-round", W],
         {"recipe-scale": "Reçete bileşen miktarlarını hedef parti büyüklüğüne oranlar."}),
        ("Metal işleme (CNC)", "Talaşlı imalat kesme süresi",
         [R, "cnc-cutting-time", "table-group-sum", W],
         {"cnc-cutting-time": "Kesme boyu, ilerleme ve devirden işleme süresini hesaplar."}),
        ("Plastik enjeksiyon", "Kalıp göz başına saatlik çıktı",
         [R, "injection-output-rate", W],
         {"injection-output-rate": "Göz sayısı, çevrim süresi ve verimden saatlik parça adedini hesaplar."}),
        ("Mobilya", "Levha (panel) ihtiyacı",
         [R, "table-column-multiply", "table-group-sum", "panel-sheet-requirement", W],
         {"panel-sheet-requirement": "Parça alanı, levha ölçüsü ve fire oranından tam levha sayısını hesaplar."}),
        ("Elektronik montaj", "Çok seviyeli BOM malzeme ihtiyacı",
         [R, "bom-explode", "table-group-sum", W],
         {"bom-explode": "Çok seviyeli ürün ağacını üretim adediyle çarparak yaprak malzeme ihtiyacına açar."}),
        ("İlaç üretimi", "Parti verim uzlaştırması",
         [R, "batch-yield-reconciliation", "table-threshold-flag", W],
         {"batch-yield-reconciliation": "Teorik ve gerçek miktardan verim yüzdesini ve kabul aralığını hesaplar."}),
        ("Ambalaj", "Palet yükleme planı",
         [R, "pallet-load-count", W],
         {"pallet-load-count": "Koli ve palet ölçülerinden kat başı koli, kat sayısı ve palet başı koliyi hesaplar."}),
        ("Döküm ve dövme", "Döküm ağırlığı ve besleyici payı",
         [R, "casting-pour-weight", W],
         {"casting-pour-weight": "Parça hacmi, yoğunluk ve besleyici/yolluk oranından döküm ağırlığını hesaplar."}),
        ("Bakım planlama", "MTBF / MTTR raporu",
         [R, "table-group-sum", "table-group-count", "table-join", "mtbf-mttr", W],
         {"mtbf-mttr": "Çalışma süresi, arıza sayısı ve onarım süresinden MTBF ve MTTR hesaplar."}),
        ("Kalite kontrol (SPC)", "X̄-R kontrol limitleri",
         [R, "spc-xbar-r-limits", "table-threshold-flag", W],
         {"spc-xbar-r-limits": "Alt grup ölçümlerinden X̄, R ve sabit A2/D3/D4 tablosuyla kontrol limitlerini hesaplar."}),
        ("Enerji yoğun sanayi (çimento, cam)", "Özgül enerji tüketimi (kWh/ton)",
         [R, "date-to-period", "table-group-sum", "table-column-divide", W], {}),
    ]),
    ("Enerji, su ve çevre", [
        ("Elektrik dağıtımı", "Kademeli tarife fatura hesabı",
         [R, "tiered-rate-apply", "table-column-round", W], {}),
        ("Güneş enerjisi", "PV yıllık üretim tahmini",
         [R, "pv-yield-estimate", "table-group-sum", W],
         {"pv-yield-estimate": "Kurulu güç, aylık ışınım ve performans oranından aylık üretimi hesaplar."}),
        ("Rüzgâr enerjisi", "Kapasite faktörü raporu",
         [R, "date-to-period", "table-group-sum", "table-column-divide", W], {}),
        ("Doğalgaz dağıtımı", "Sm³ → kWh enerji dönüşümü",
         [R, "gas-sm3-to-kwh", "table-group-sum", W],
         {"gas-sm3-to-kwh": "Hacmi verilen üst ısıl değerle kWh enerjiye çevirir."}),
        ("Su ve kanalizasyon", "Su kayıp-kaçak dengesi",
         [R, "water-balance-nrw", W],
         {"water-balance-nrw": "Sisteme giren, faturalanan ve faturalanmayan hacimden gelir getirmeyen su oranını hesaplar."}),
        ("Atık yönetimi", "Atık kodu bazında tonaj beyanı",
         [R, "ewc-code-validate", "table-group-sum", W],
         {"ewc-code-validate": "Altı haneli atık kodunu biçim ve bölüm tablosuna göre denetler, bölümünü yazar."}),
        ("Karbon ve emisyon muhasebesi", "Kapsam 1-2 emisyon hesabı",
         [R, "emission-factor-apply", "table-group-sum", W],
         {"emission-factor-apply": "Faaliyet verisine verilen emisyon faktörü tablosunu uygulayıp ton CO2e hesaplar."}),
        ("Madencilik", "Cevher tenörü ve metal içeriği",
         [R, "table-column-multiply", "table-group-sum", "table-column-divide", W], {}),
    ]),
    ("İnşaat ve gayrimenkul", [
        ("İnşaat taahhüt", "Metraj ve hakediş",
         [R, "progress-payment", "table-group-sum", W],
         {"progress-payment": "Sözleşme miktarı, birim fiyat, gerçekleşme ve önceki hakedişten bu dönem hakedişini hesaplar."}),
        ("Hazır beton", "Beton karışım miktarları",
         [R, "concrete-mix-quantities", W],
         {"concrete-mix-quantities": "Su/çimento oranı ve karışım oranlarından m³ başına malzeme miktarını hesaplar."}),
        ("Mimarlık", "Emsal (KAKS) ve TAKS denetimi",
         [R, "floor-area-ratio-check", W],
         {"floor-area-ratio-check": "Parsel alanı, taban ve toplam inşaat alanından TAKS/KAKS'ı hesaplayıp sınırla karşılaştırır."}),
        ("Gayrimenkul satış", "m² birim fiyat karşılaştırması",
         [R, "table-column-divide", "table-column-stats", W], {}),
        ("Gayrimenkul kiralama", "Kira artış hesabı",
         [R, "rent-indexation", W],
         {"rent-indexation": "Kira bedeline verilen endeks oranını ve tavanı uygulayıp yeni kirayı hesaplar."}),
        ("Tesis ve site yönetimi", "Aidat paylaştırma (arsa payı)",
         [R, "table-allocate-by-weight", W], {}),
        ("Asansör ve teknik denetim", "Periyodik kontrol takvimi",
         [R, "date-add-days", "table-filter-rows", "table-sort-rows", W], {}),
    ]),
    ("Tarım, hayvancılık, ormancılık ve balıkçılık", [
        ("Bitkisel üretim", "Gübre (N-P-K) ihtiyacı",
         [R, "fertilizer-npk-requirement", W],
         {"fertilizer-npk-requirement": "Hedef besin miktarı ve gübre içerik yüzdelerinden gübre miktarını hesaplar."}),
        ("Sulama", "Bitki su ihtiyacı (ET0 × Kc)",
         [R, "crop-water-requirement", "table-group-sum", W],
         {"crop-water-requirement": "Referans evapotranspirasyon, bitki katsayısı ve etkili yağıştan sulama ihtiyacını hesaplar."}),
        ("Süt hayvancılığı", "Süt verimi ve yem dönüşüm oranı",
         [R, "table-group-sum", "table-column-divide", W], {}),
        ("Kanatlı yetiştiriciliği", "FCR ve Avrupa verim faktörü (EPEF)",
         [R, "epef-calc", W],
         {"epef-calc": "Yaşama gücü, canlı ağırlık, yaş ve FCR'den EPEF hesaplar."}),
        ("Ormancılık", "Tomruk hacmi (Huber)",
         [R, "tree-volume-huber", "table-group-sum", W],
         {"tree-volume-huber": "Orta çap ve boydan Huber formülüyle tomruk hacmini hesaplar."}),
        ("Su ürünleri", "Biyokütle ve günlük yem miktarı",
         [R, "fish-feeding-table", "table-group-sum", W],
         {"fish-feeding-table": "Ortalama ağırlık ve su sıcaklığına göre yemleme oranı tablosundan günlük yemi hesaplar."}),
        ("Tohum ve fidecilik", "Ekim normu",
         [R, "seeding-rate", W],
         {"seeding-rate": "Hedef bitki sayısı, bin dane ağırlığı, çimlenme ve saflıktan dekara tohum miktarını hesaplar."}),
    ]),
    ("Ticaret ve perakende", [
        ("Perakende", "Aylık satış raporu",
         ["sales-csv-read", "sales-monthly-total", "sales-xlsx-write"], {}),
        ("Toptan ticaret", "Yeniden sipariş noktası",
         [R, "reorder-point", "table-threshold-flag", W],
         {"reorder-point": "Günlük talep, tedarik süresi ve emniyet stokundan yeniden sipariş noktasını hesaplar."}),
        ("Stok yönetimi", "Ekonomik sipariş miktarı (EOQ)",
         [R, "eoq-calc", W],
         {"eoq-calc": "Yıllık talep, sipariş ve elde tutma maliyetinden EOQ hesaplar."}),
        ("E-ticaret", "Pazar yeri net hakediş",
         [R, "marketplace-fee-net", "table-group-sum", W],
         {"marketplace-fee-net": "Satış tutarına komisyon oranı ve sabit hizmet bedelini uygulayıp net hakedişi hesaplar."}),
        ("Market zinciri", "ABC stok sınıflandırması",
         [R, "table-sort-rows", "table-running-total", "table-column-divide", "table-bucketize", W], {}),
        ("Akaryakıt istasyonu", "Tank kalibrasyonu (cm → litre)",
         [R, "tank-strapping-lookup", W],
         {"tank-strapping-lookup": "Ölçülen seviyeyi kalibrasyon tablosunda doğrusal aradeğerlemeyle litreye çevirir."}),
        ("Eczane", "Miad takibi",
         [R, "date-diff-days", "table-bucketize", "table-sort-rows", W], {}),
        ("Otomotiv galeri", "Stok yaşlandırma",
         [R, "date-diff-days", "table-bucketize", "table-group-count", W], {}),
        ("Kuyumculuk", "Milyem ve has altın değeri",
         [R, "gold-fineness-value", W],
         {"gold-fineness-value": "Brüt gram ve milyemden has gram ve verilen gram fiyatıyla değeri hesaplar."}),
    ]),
    ("Lojistik ve ulaşım", [
        ("Kara taşımacılığı", "Desi (hacim ağırlığı) ücreti",
         [R, "volumetric-weight", "tiered-rate-apply", W],
         {"volumetric-weight": "Ölçüler ve bölenle hacim ağırlığını, gerçek ağırlıkla karşılaştırıp ücretlendirilecek ağırlığı hesaplar."}),
        ("Filo yönetimi", "Yakıt tüketimi (L/100 km)",
         [R, "table-group-sum", "table-column-divide", "table-column-multiply", W], {}),
        ("Depo", "Lokasyon doluluk oranı",
         [R, "table-group-sum", "table-column-divide", W], {}),
        ("Denizcilik ve liman", "Demuraj ücreti",
         [R, "date-diff-days", "demurrage-charge", W],
         {"demurrage-charge": "Serbest gün ve kademeli günlük ücretle demuraj bedelini hesaplar."}),
        ("Hava kargo", "Ücretlendirilebilir ağırlık",
         [R, "volumetric-weight", "table-group-sum", W], {}),
        ("Kurye ve son mil", "Teslimat SLA başarı oranı",
         [R, "date-diff-days", "table-threshold-flag", "table-group-count", W], {}),
        ("Demiryolu", "Dingil yükü denetimi",
         [R, "axle-load-check", W],
         {"axle-load-check": "Vagon darası, yük ve dingil sayısından dingil yükünü hesaplayıp hat sınıfı sınırıyla karşılaştırır."}),
        ("Gümrük müşavirliği", "CIF kıymet hesabı",
         [R, "cif-value-calc", "table-group-sum", W],
         {"cif-value-calc": "FOB bedeli, navlun ve sigortadan CIF kıymetini hesaplar."}),
        ("Toplu taşıma", "Hat doluluk oranı",
         [R, "table-group-sum", "table-column-divide", W], {}),
    ]),
    ("Finans, sigorta ve muhasebe", [
        ("Bankacılık (kredi)", "Kredi ödeme planı",
         [R, "loan-amortization-schedule", W],
         {"loan-amortization-schedule": "Anapara, dönem faizi ve vadeden eşit taksitli ödeme planını kuruş yuvarlamasıyla üretir."}),
        ("Mevduat", "Net faiz getirisi",
         [R, "deposit-interest-net", W],
         {"deposit-interest-net": "Anapara, yıllık faiz, gün ve stopaj oranından brüt ve net faizi hesaplar."}),
        ("Muhasebe", "Mizan denetimi",
         [R, "table-group-sum", "trial-balance-check", W],
         {"trial-balance-check": "Hesap bazında borç ve alacak toplamlarından mizanın dengede olup olmadığını denetler."}),
        ("Bordro", "Brütten nete ücret",
         [R, "payroll-gross-to-net", "table-group-sum", W],
         {"payroll-gross-to-net": "Brüt ücrete girdiyle verilen kesinti oranları ve vergi dilimlerini uygulayıp net ücreti hesaplar."}),
        ("Sigorta", "Hasar/prim oranı",
         [R, "table-group-sum", "table-column-divide", W], {}),
        ("Finansal kiralama (leasing)", "Kira ödeme planı",
         [R, "loan-amortization-schedule", W], {}),
        ("Tahsilat", "Alacak yaşlandırma",
         [R, "date-diff-days", "table-bucketize", "table-group-sum", W], {}),
        ("Portföy yönetimi", "Zaman ağırlıklı getiri (TWR)",
         [R, "portfolio-return-twr", W],
         {"portfolio-return-twr": "Dönem başı/sonu değer ve nakit akışlarından zaman ağırlıklı getiriyi hesaplar."}),
        ("Döviz büroları", "Kur çevrimi",
         [R, "table-join", "table-column-multiply", "table-column-round", W], {}),
    ]),
    ("Sağlık ve sosyal hizmet", [
        ("Hastane işletmesi", "Yatak doluluk ve ortalama yatış süresi",
         [R, "date-diff-days", "table-group-sum", "table-column-divide", W], {}),
        ("Tıbbi laboratuvar", "Referans aralığı işaretleme",
         [R, "table-join", "table-threshold-flag", W], {}),
        ("Diyetisyenlik", "Bazal enerji ihtiyacı (Mifflin-St Jeor)",
         [R, "bmr-mifflin-st-jeor", W],
         {"bmr-mifflin-st-jeor": "Kilo, boy, yaş ve cinsiyetten Mifflin-St Jeor bazal enerji ihtiyacını hesaplar."}),
        ("Diş klinikleri", "Koltuk doluluk oranı",
         [R, "table-group-sum", "table-column-divide", W], {}),
        ("Yaşlı ve hasta bakımı", "Vardiya başı personel oranı",
         [R, "table-group-count", "table-join", "table-column-divide", W], {}),
        ("Veteriner klinikleri", "Aşı hatırlatma takvimi",
         [R, "date-add-days", "table-filter-rows", "table-sort-rows", W], {}),
        ("Spor salonu", "Üyelik yenileme ve kayıp oranı",
         [R, "date-to-period", "table-group-count", "table-column-divide", W], {}),
        ("Medikal cihaz servisi", "Kalibrasyon periyodu takibi",
         [R, "date-add-days", "date-diff-days", "table-bucketize", W], {}),
    ]),
    ("Eğitim, kamu ve sivil toplum", [
        ("Okullar", "Not ortalaması ve harf notu",
         [R, "table-column-multiply", "table-group-sum", "table-column-divide", "table-bucketize", W], {}),
        ("Üniversiteler", "AKTS ağırlıklı ortalama (GANO)",
         [R, "table-column-multiply", "table-group-sum", "table-column-divide", W], {}),
        ("Kurs ve eğitim merkezleri", "Devam oranı",
         [R, "table-group-count", "table-column-divide", "table-threshold-flag", W], {}),
        ("Belediyeler", "Emlak vergisi tahakkuku",
         [R, "table-join", "table-column-multiply", "table-column-round", W], {}),
        ("Kamu ihale", "Aşırı düşük teklif sınır değeri",
         [R, "tender-threshold-value", W],
         {"tender-threshold-value": "Geçerli teklifler ve yaklaşık maliyetten sınır değeri ihale formülüyle hesaplar."}),
        ("Vakıf ve dernekler", "Bağış özeti",
         [R, "date-to-period", "table-group-sum", W], {}),
        ("Anket ve araştırma", "Oran ve hata payı",
         [R, "table-group-count", "survey-margin-of-error", W],
         {"survey-margin-of-error": "Örneklem büyüklüğü, oran ve güven düzeyinden hata payını hesaplar."}),
    ]),
    ("Turizm, yeme-içme ve kültür", [
        ("Otelcilik", "Doluluk, ADR ve RevPAR",
         [R, "table-group-sum", "table-column-divide", W], {}),
        ("Restoran", "Reçete maliyeti ve yemek maliyeti yüzdesi",
         [R, "table-join", "table-column-multiply", "table-group-sum", "table-column-divide", W], {}),
        ("Catering", "Porsiyon ölçekleme",
         [R, "recipe-scale", "table-column-round", W], {}),
        ("Seyahat acentesi", "Kişi başı tur fiyatı",
         [R, "table-group-sum", "table-column-divide", "table-column-multiply", W], {}),
        ("Etkinlik ve organizasyon", "Bilet satış raporu",
         [R, "table-group-count", "table-group-sum", W], {}),
        ("Müze ve kültür", "Ziyaretçi analizi",
         [R, "date-to-period", "table-group-count", W], {}),
        ("Yayıncılık ve medya", "Kademeli telif hesabı",
         [R, "table-group-sum", "tiered-rate-apply", W], {}),
    ]),
    ("Bilişim, telekom ve profesyonel hizmetler", [
        ("Yazılım", "Hata kaydı SLA raporu",
         [R, "date-diff-days", "table-threshold-flag", "table-group-count", W], {}),
        ("Telekom", "Arama kaydı (CDR) faturalama",
         [R, "cdr-billing-rounding", "table-group-sum", W],
         {"cdr-billing-rounding": "Görüşme süresini ilk dilim ve artım kuralıyla yuvarlayıp ücretlendirir."}),
        ("BT hizmetleri", "Erişilebilirlik (uptime) yüzdesi",
         [R, "table-group-sum", "table-column-divide", W], {}),
        ("Siber güvenlik", "CVSS v3.1 taban skoru",
         [R, "cvss31-base-score", "table-sort-rows", W],
         {"cvss31-base-score": "CVSS v3.1 vektör metninden taban skoru ve önem düzeyini hesaplar."}),
        ("Hukuk büroları", "Gecikme faizi",
         [R, "date-diff-days", "late-interest-simple", W],
         {"late-interest-simple": "Anapara, gün ve yıllık orandan basit gecikme faizini hesaplar."}),
        ("Danışmanlık", "Saat bazlı proje faturası",
         [R, "table-join", "table-column-multiply", "table-group-sum", W], {}),
        ("Mali müşavirlik", "KDV oran grubu özeti",
         [R, "table-group-sum", "table-column-multiply", "table-column-round", W], {}),
        ("İnsan kaynakları", "Yıllık izin hakkı",
         [R, "date-diff-days", "table-bucketize", W], {}),
        ("Reklam ve pazarlama", "CTR, CPC ve ROAS",
         [R, "table-group-sum", "table-column-divide", W], {}),
        ("Çağrı merkezi", "Erlang C personel ihtiyacı",
         [R, "erlang-c-staffing", W],
         {"erlang-c-staffing": "Çağrı sayısı, ortalama süre ve hizmet hedefinden Erlang C ile gereken temsilci sayısını hesaplar."}),
        ("Matbaa ve baskı", "Kâğıt ihtiyacı (forma ve fire)",
         [R, "print-sheet-requirement", W],
         {"print-sheet-requirement": "Tiraj, forma sayısı, tabaka başı forma ve fire oranından tabaka ihtiyacını hesaplar."}),
        ("Özel güvenlik", "Vardiya ve fazla mesai saatleri",
         [R, "overtime-hours", "table-group-sum", W],
         {"overtime-hours": "Haftalık çalışma saatlerinden verilen haftalık sınırı aşan fazla mesaiyi hesaplar."}),
        ("Temizlik hizmetleri", "m² bazlı adam-saat planı",
         [R, "table-column-divide", "table-group-sum", W], {}),
        ("Ar-Ge", "Proje bütçe sapması",
         [R, "table-join", "table-column-subtract", "table-column-divide", W], {}),
    ]),
]


def kur():
    sektorler, sahip, alan = [], {}, {}
    no = 0
    for grup, liste in SEKTORLER:
        for ad, app, beceriler, yeni in liste:
            no += 1
            for b, gorev in yeni.items():
                assert b not in alan and b not in CEKIRDEK, b
                alan[b] = gorev
            satir = []
            for b in beceriler:
                if b in MEVCUT:
                    sinif = "mevcut"
                elif b in CEKIRDEK:
                    sinif = "cekirdek"
                else:
                    assert b in alan, (ad, b)
                    sinif = "alan"
                ilk = b not in sahip and sinif != "mevcut"
                if ilk:
                    sahip[b] = no
                satir.append({"beceri": b, "sinif": sinif, "bu_sektorde_uretilir": ilk})
            sektorler.append({
                "no": no, "grup": grup, "sektor": ad, "uygulama": app,
                "beceri_sayisi": len(beceriler),
                "yeni_uretilecek": sum(1 for s in satir if s["bu_sektorde_uretilir"]),
                "beceriler": satir,
            })
    assert no == 100, no
    kullanim = {}
    for s in sektorler:
        for b in s["beceriler"]:
            kullanim[b["beceri"]] = kullanim.get(b["beceri"], 0) + 1
    return {
        "katalog": "beceri-katalogu-100", "surum": "0.1.0", "tablo_sozlesmesi": "{columns:[...], rows:[[...]]}",
        "cekirdek": CEKIRDEK, "alan": alan, "mevcut": MEVCUT, "ilk_uretim_sektoru": sahip,
        "kullanim_sayisi": dict(sorted(kullanim.items(), key=lambda kv: (-kv[1], kv[0]))),
        "sektorler": sektorler,
    }


def ozet(k):
    toplam_adim = sum(s["beceri_sayisi"] for s in k["sektorler"])
    benzersiz = len(k["kullanim_sayisi"])
    return toplam_adim, benzersiz


def markdown(k):
    toplam_adim, benzersiz = ozet(k)
    cek_kul = [b for b in k["cekirdek"] if b in k["kullanim_sayisi"]]
    satir = [
        "# Beceri kataloğu: 100 sektör", "",
        f"Sürüm {k['surum']}. Üretim sırası tablo sırasıdır; bir beceri ilk geçtiği sektörde üretilir, sonra yeniden kullanılır.", "",
        "## Özet", "",
        f"- 100 uygulamanın zincirlerinde toplam {toplam_adim} beceri adımı var.",
        f"- Benzersiz beceri: {benzersiz}. Bunların {len(cek_kul)} tanesi ortak çekirdek, {len(k['alan'])} tanesi alan becerisi, "
        f"{sum(1 for b in k['mevcut'] if b in k['kullanim_sayisi'])} tanesi katalogda zaten var.",
        f"- Her uygulama için ayrı paket üretilseydi {toplam_adim} paket gerekirdi; ortak tablo sözleşmesiyle "
        f"{benzersiz - sum(1 for b in k['mevcut'] if b in k['kullanim_sayisi'])} yeni paket yetiyor.",
        f"- Alan becerisi gerektirmeyen sektör: {sum(1 for s in k['sektorler'] if not any(b['sinif']=='alan' for b in s['beceriler']))}.",
        "", "## Ortak tablo sözleşmesi", "",
        "Bütün çekirdek beceriler aynı biçimi alır ve verir: `{\"columns\": [ad, ...], \"rows\": [[metin, ...], ...]}`. "
        "Ondalıklar kayıpsız metin olarak taşınır. Beceriler bu yüzden lego gibi birbirine takılır; zincir planı yalnız sıra ve parametre verir.",
        "", "## Ortak çekirdek beceriler", "", "| Beceri | Tek görev | Kullanan sektör | İlk üretildiği sektör |", "| --- | --- | --- | --- |",
    ]
    for b, g in k["cekirdek"].items():
        satir.append(f"| `{b}` | {g} | {k['kullanim_sayisi'].get(b, 0)} | {k['ilk_uretim_sektoru'].get(b, '—')} |")
    satir += ["", "## Sektörler", "", "| No | Grup | Sektör | Uygulama | Beceri sayısı | Bu sektörde yeni | Beceriler |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    for s in k["sektorler"]:
        bl = ", ".join(("**" if b["bu_sektorde_uretilir"] else "") + b["beceri"] + ("**" if b["bu_sektorde_uretilir"] else "")
                       for b in s["beceriler"])
        satir.append(f"| {s['no']} | {s['grup']} | {s['sektor']} | {s['uygulama']} | {s['beceri_sayisi']} | {s['yeni_uretilecek']} | {bl} |")
    satir += ["", "Kalın yazılan beceri o sektörde üretilir.", "", "## Alan becerileri", "", "| Beceri | Tek görev | Sektör |", "| --- | --- | --- |"]
    for b, g in k["alan"].items():
        satir.append(f"| `{b}` | {g} | {k['ilk_uretim_sektoru'][b]} |")
    return "\n".join(satir) + "\n"


if __name__ == "__main__":
    k = kur()
    (HERE / "katalog-100.json").write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / "KATALOG.md").write_text(markdown(k), encoding="utf-8")
    t, b = ozet(k)
    yeni = [s["yeni_uretilecek"] for s in k["sektorler"]]
    print("adim", t, "benzersiz", b, "alan", len(k["alan"]), "cekirdek_kullanilan",
          sum(1 for x in k["cekirdek"] if x in k["kullanim_sayisi"]), "ilk10_yeni", sum(yeni[:10]), "son50_yeni", sum(yeni[50:]))
    print([ (s['no'], s['yeni_uretilecek']) for s in k['sektorler'][:12]])
