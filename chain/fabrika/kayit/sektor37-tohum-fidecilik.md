# Sektör 37: Tohum ve fidecilik

Tarih: 2026-12-15. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, paket kurulumu başarılı, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| seeding-rate | 40 | PLS = G × P / 100; seed_kg_da = N × TKW × 1000 / (G × P × E), kesin Fraction; beş sütun adı parametre; pure_live_seed_pct, seed_kg_da |
| fertigation-mix | 40 | q = target_ppm / (nutrient_pct × 10) g/L; stock_kg = q × R × V / 1000, kesin Fraction; sabit sütunlar fertilizer, target_ppm, nutrient_pct, tank (A ya da B); stock_ratio tam sayı 1–1000000, tank_volume_l > 0 |

Bu sektörde kullanılmayan yeni beceri yok.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

037-01 ekim normu, 037-02 çimlenme testi, 037-03 fidanlık yönetimi, 037-04 tohum sertifika süresi, 037-05 sera iklim ortalamaları,
037-06 sera yönetimi, 037-07 bitki büyüme takibi, 037-08 tohum envanteri, 037-09 ekim takvimi, 037-10 fertigasyon A/B tankı.

Taramadan sapma: yok. 037-02'de çarpma becerisi listede olmadığı için çimlenme yüzde yerine oran olarak işaretlendi; 037-05'te ortalama için her satıra ölçüm sayısı 1 yazıldı.

## Bozuk veri durdurma

- 037-01 çimlenme 0 → `norm`.
- 037-10 tank "C" → `karisim`.
- 037-04 tarih 2026-02-30 → `fark`.

Kalite kapısı GECTI (runs/037-kapi).

## Açık noktalar (usta kararı)

- fertigation-mix tank ayrımını (kalsiyum ile fosfat/sülfat) denetlemez; kullanıcı belirler. Bir gübrenin ikinci besin katkısı kapsam dışı.
- seeding-rate ve fertigation-mix için kaynak yayın numarası ağsız ortamda doğrulanamadı (NRCS PLS tanımı, NIST SP 811 birim ilişkileri).
- table-sort-rows'ta tarih türü yok; YYYY-MM-DD metin sırası takvim sırasıyla aynı olduğu için text kullanıldı (037-09).
- table-threshold-flag yuvarlanmış ortalamaya bakar (037-06).
- Bütün parti, çeşit, sera, tank, gübre ve iklim verileri uydurma örnektir; tohum kataloğu ya da gübre etiketi kullanılmadı.
