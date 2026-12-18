# Sektör 82: Catering

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım yok (yeni beceri yok), zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Sektörün on uygulaması mevcut katalogla kuruldu.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 082-01 Porsiyon ölçekleme | oku → recipe-scale (8→30, k 3.75) → round (0) → xlsx | ESIT |
| 082-02 Yemek planlama | oku → group-sum [gun, ogun] → xlsx | ESIT |
| 082-03 Teklif fiyatı | oku ×2 → join [kalem] → multiply → group-sum [etkinlik] → xlsx | ESIT |
| 082-04 Catering yönetimi | oku → group-sum [musteri] → filter (ge 25000) → xlsx | ESIT |
| 082-05 Etkinlik siparişi | oku → recipe-scale (k 1) → recipe-scale (k 4.5) → xlsx | ESIT |
| 082-06 Menü besin değeri | oku ×2 → join [malzeme] → nutrition-label-calc → xlsx | ESIT |
| 082-07 Alerjen tablosu | oku → allergen-matrix → xlsx | ESIT |
| 082-08 Sipariş takibi | oku → group-sum [teslim_gunu] → filter (ge 200) → xlsx | ESIT |
| 082-09 Ekipman kira takvimi | oku → schedule-conflict-check → xlsx | ESIT |
| 082-10 Artan yemek oranı | oku → subtract → divide → xlsx | ESIT |

Sapma ve veri notları:
- 082-03: fiyatı olmayan kalem join'de düşüyor; teklif o kalem olmadan eksik çıkıyor (0 TL olarak da görünmüyor).
- 082-05: recipe-scale tek ölçek alıyor; iki ölçek için beceri iki kez kullanıldı. k = 1'de yazım en kısa biçime iniyor (60.0 → 60).
- 082-06: iki okuma eklendi; besin tablosunda olmayan malzeme join'de düşüyor, besin değeri eksik hesaplanır. nutrition-label-calc porsiyon başına değil 100 g başına veriyor.
- 082-09: schedule-conflict-check saat istiyor; uydurma saatler eklendi.
- 082-10: eksi artan (veri hatası) olduğu gibi yazılıyor.
- Veriler uydurma; çıktılar resmî gıda etiketi, alerjen beyanı, fatura ya da ticari karar değildir; alerjen tablosu sağlık güvencesi değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 082-01 | sogan miktarı 150 → 150g | olcekle (recipe-scale) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- table-join iç birleştirme sessiz düşürme: 082-03 teklifi ve 082-06 besin değeri eksik çıkabiliyor; bu sektörde alerjen ve besin gibi güvenlik bilgisi için ayrıca risk.
- recipe-scale satıra bağlı ya da çoklu ölçek almıyor.
- nutrition-label-calc porsiyon kavramı yok.
- allergen-matrix fazladan sütunlar için davranış yazılı değil.
- table-group-sum kesir basamağı kuralının sütun başına uygulandığı açık yazılı değil.
- table-xlsx-write sayı hücresi normalizasyonu tanımsız.
