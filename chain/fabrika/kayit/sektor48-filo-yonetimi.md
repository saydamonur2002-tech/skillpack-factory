# Sektör 48: Filo yönetimi

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: KUDÜS zincir yazarları (iki ayrı ajan) → hat. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler

Yok. On uygulamanın hepsi mevcut becerilerle kuruldu (depreciation-schedule Sektör 45'te, npv-irr-calc ve emission-factor-apply daha önce üretildi).

## Zincirler

048-01 yakıt tüketimi, 048-02 km maliyeti, 048-03 filo takip, 048-04 bakım planı, 048-05 sürücü puanı, 048-06 araç kullanım oranı,
048-07 lastik yönetimi, 048-08 kiralama-satın alma, 048-09 filo CO2, 048-10 araç amortismanı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10; 048-03 ve 048-08 ikişer çalışma kitabı, toplam 12).

Taramadan sapma:
- 048-03: group-count, group-sum'ın çıktısına değil okunan tabloya bağlı; iki ayrı çalışma kitabı (km özeti ve durum sayımı). group-sum durum sütununu düşürüyor ve iki özetin ortak anahtarı yok.
- 048-08: npv-irr-calc ve table-xlsx-write ikişer kez (her seçenek bir nakit akışı sütunu). İki tek satırlık sonucu birleştiren beceri yok.
- 048-04 ve 048-06 iki girdi tablosu için iki csv-table-read adımı kullanıyor.

## Bozuk veri durdurma

- 048-01 litre "42.50 lt" → `topla` (table-group-sum).
- 048-07 diş derinliği "2.9mm" → `isaret` (table-threshold-flag).
- 048-10 hurda maliyetten büyük → `amortisman` (depreciation-schedule).

Kalite kapısı GECTI (runs/048-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- Seçenekleri tek tabloda karşılaştırmak için (048-08) satır ekleme/birleştirme becerisi yok; şimdilik iki çalışma kitabı.
- 048-09 grup toplamı satır başına yuvarlanmış emisyonların toplamı; kesin emisyondan toplam istenirse zincir değişmeli.
- 048-07'deki 3.0 mm alt eşik uydurmadır, yasal sınır değildir.
- Bütün araç, sürücü, katsayı, oran ve fiyat verileri uydurmadır.
