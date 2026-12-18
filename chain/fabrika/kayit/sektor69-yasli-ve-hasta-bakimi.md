# Sektör 69: Yaşlı ve hasta bakımı

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| braden-score | 40 (pytest 40 passed) | Altı alt puanın (beş madde 1–4, sürtünme 1–3) tam sayı toplamı 6–23 ve risk düzeyi: ≤ 9 very_high, 10–12 high, 13–14 moderate, 15–18 mild, 19–23 none. Madde sütunları `item_columns` nesnesiyle istekte; iki yeni sütun (toplam, düzey) en sona eklenir. Hücre izinli puanın birebir metni olmalı; tek geçersiz hücre bütün girdiyi durdurur. Kaynak: Bergstrom, Braden ve ark. 1987 genel yapısı, kesim noktaları yaygın kullanım (atıf bellekten, doğrulanmadı); form metni kopyalanmadı |
| morse-fall-score | 40 (pytest 40 passed) | Altı maddenin izinli puan kümeleri (düşme öyküsü {0,25}, ikincil tanı {0,15}, yürüme desteği {0,15,30}, damar yolu {0,20}, yürüyüş {0,10,20}, bilinç {0,15}); toplam 0–125. Kesim noktaları kurumdan kuruma değiştiği için istekte `moderate_from` ve `high_from` (JSON tam sayı, 0 < moderate < high ≤ 125); düzey low, moderate, high. Eşikler kip değil, aynı görevin parametresi. Kaynak: Morse, Morse ve Tylko 1989 genel yapısı (atıf bellekten, doğrulanmadı) |
| barthel-index | 39 (pytest 39 passed) | 0–100 sürümü, on madde 5'in katları, maddeye göre en yüksek puan 5, 10 ya da 15. Bağımlılık: 0–20 total, 21–60 severe, 61–90 moderate, 91–99 slight (ulaşılabilen tek toplam 95), 100 independent. 0–20 (Collin) sürümü kapsam dışı. Kaynak: Mahoney ve Barthel 1965 genel yapısı, düzeyler Shah ve ark. 1989 (atıf bellekten, doğrulanmadı); form metni kopyalanmadı |

## Zincirler

069-01 vardiya başı personel oranı, 069-02 basınç yarası riski, 069-03 beslenme takibi, 069-04 bakıcı bakım saatleri, 069-05 düşme riski, 069-06 ilaç uygulama kaydı, 069-07 evde bakım ziyaret çakışması, 069-08 personel fazla mesaisi, 069-09 hasta sıvı dengesi, 069-10 Barthel bağımlılık indeksi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 069-01'de tek CSV'den hasta ve personel ayrı sayılsın diye iki table-filter-rows ve ikinci bir table-group-count eklendi (8 adım); personeli olmayan vardiya (V-3) join'de düşer. 069-08'de overtime-hours bir satırı çalışanın bir haftası saydığı için önüne haftalık table-group-sum eklendi; "eşiğe eşit gün" yerine eşiğe eşit hafta (45 saat) kullanıldı. 069-03'te gruplama hasta ve tarihe göre.

## Bozuk veri durdurma

- 069-02 sürtünme "4" (en çok 3) → `puanla` (braden-score).
- 069-05 yürüme desteği "20" (izinli {0,15,30} dışı) → `puanla` (morse-fall-score).
- 069-10 banyo "10" (en çok 5) → `puanla` (barthel-index).

Kalite kapısı GECTI (runs/069-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- barthel-index 39 vektörle PASS aldı; öteki beceriler 40 vektörlü. Hakem en az vektör sayısını denetlemiyor.
- Braden ve Barthel metinlerinin telif sahipleri var; sözleşmeler yalnız puan aralığı ve kesim noktası olgularını kendi tablolarıyla veriyor, madde tanımı yok. Üç becerinin kaynak atıfları bellekten, yayınla karşılaştırılmadı.
- Tasarım Barthel sözleşmesine kendi bilgisiyle "Shah'ın değiştirilmiş ince puanlı sürümü kapsam dışı" satırını ekledi; doğrulanmadı.
- Tablo başlığında yalnız boşluktan oluşan ad üç beceride de kabul ediliyor (S67'deki nokta sürüyor).
- 069-01'de personeli olmayan vardiya join'de uyarısız düşüyor; iç birleştirmede sessiz düşme sürüyor.
- table-group-sum'da kesir basamağının sütun başına mı ortak mı belirlendiği sözleşmede sessiz (zincir ajanı notu).
- Hiçbir çıktı tıbbi tanı, bakım planı, ilaç dozu ya da klinik karar değildir; madde puanını beceri belirlemez, girdiden alır.
