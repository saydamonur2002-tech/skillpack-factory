# Sektör 33: Süt hayvancılığı

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| lactation-305d | 39 | Test Interval Method: ilk kontrole kadar ilk verimle sabit, kontroller arası yamuk, son kontrolden L'ye kadar son verimle sabit, L'yi aşan kontrolde L'de doğrusal aradeğerle kesilir; L parametre (gömülü 305 yok); group_columns ile grup başına bir özet satırı (total_yield, test_count, first_dim, last_dim); grup içinde DIM kesin artan; kesin kesir, half_up |

Katalogda bu sektöre yeni beceri olarak yazılan ecm-calc hiçbir app'te kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

033-01 yem dönüşüm oranı, 033-02 rasyon besin değeri, 033-03 sürüde inek sayısı, 033-04 sürü grupları, 033-05 somatik hücre sınıfı,
033-06 süt kalitesi, 033-07 laktasyon 305 gün, 033-08 kondisyon skoru, 033-09 yem stok günü, 033-10 sağım analizi.

Taramadan sapma:
- 033-02: table-column-multiply iki kez (NEL ve ham protein); beceri adımda tek çarpım yapıyor.
- 033-03: group-sum [sürü, inek, durum] kayıtları inek düzeyine indiriyor, ardından group-count her ineği bir kez sayıyor; süt toplamları son tabloda yok.
- 033-06: eşik ortalamaya değil stdev'e konuldu (yağ ve protein aynı mean sütununda).
- 033-08: eşik duruma (kuru/sağmal) göre değişmiyor; sabit 2.75–3.50.

## Bozuk veri durdurma

- 033-07 aynı inek ve laktasyonda tekrar eden DIM → `laktasyon`.
- 033-09 günlük tüketim 0 → `stok_gunu`.
- 033-05 somatik hücre "abc" → `sinifla`.

Kalite kapısı GECTI: 033-05, 033-07, 033-09.

## Açık noktalar (usta kararı)

- 033-09: işaret yuvarlanmış hücreye bakıyor; arpa kesin 6.95 gün, 7.0'a yuvarlanıp "ok" çıkıyor (S32'deki threshold-flag/yuvarlama notuyla aynı konu).
- 033-08: kuru ve sağmal inek için ayrı eşik gerekiyorsa threshold-flag sütundan eşik okumalı ya da zincir ikiye bölünmeli.
- 033-02: çok besinli rasyon için her besin ayrı adım; sabitle çarpma/çok sütunlu çarpma önerisi (S28'deki öneriyle aynı).
- Ajanların bildirdiği sözleşme boşlukları: table-join ve group-count'ta ondalık desenin anahtar dışı sütunlara uygulanıp uygulanmadığı; group-sum'ın diğer sütunları düşürmesi açıkça yazılmamış; table-xlsx-write sayı hücresine metni aynen mi normalleştirip mi yazıyor ("7.0", "4.00"); csv-table-read hücre kenarı boşlukları. Hiçbir veri bunlara dayanmıyor.
- Kullanılmayan katalog becerisi (ecm-calc) gerekirse ileride.
- Bütün inek, verim, rasyon, besin, somatik hücre ve stok verileri uydurma örnektir; ICAR, ırk standardı ya da yönetmelik değeri kullanılmadı; somatik hücre sınırları bilerek yasal değerlerden farklıdır.
