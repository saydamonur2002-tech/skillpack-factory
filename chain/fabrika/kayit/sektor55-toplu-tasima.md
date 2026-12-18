# Sektör 55: Toplu taşıma

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: zincir tasarımı iki ayrı KUDÜS ajanında (055-01…05, 055-06…10). Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler

Yok. Zincirler katalogdaki becerilerle kuruldu (headway-calc, schedule-conflict-check, route-nearest-neighbor, overtime-hours ve tablo becerileri). transfer-detect katalogda, bu sektörde kullanılmıyor; üretilmedi.

## Zincirler

055-01 hat doluluk oranı, 055-02 sefer sıklığı, 055-03 sefer dakikliği, 055-04 otobüs çizelgeleme, 055-05 durak bazında biniş,
055-06 durak olay analizi, 055-07 yolcu sayımı, 055-08 rota planlayıcı, 055-09 şoför fazla mesaisi, 055-10 erişilebilirlik: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 055-09'da overtime-hours'tan önce bir table-group-sum daha var (vardiya saatleri şoför ve hafta bazında toplanıyor; overtime-hours bir satırı bir çalışanın bir haftası sayıyor). 055-03'te toplam sefer sayısı plana sabit "8" (053-03 ile aynı yol).

## Bozuk veri durdurma

- 055-01 yolcu "95 kişi" → `topla` (table-group-sum).
- 055-04 bitiş saati "12:75" → `cakisma` (schedule-conflict-check).
- 055-09 saat "10s" → `haftalik` (table-group-sum).

Kalite kapısı GECTI (runs/055-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- 055-03: table-group-count ile table-column-divide toplam satır sayısını üretmiyor; payda plana sabit yazılıyor, girdi tam 8 sefer olmalı (053-03, 024-10 ile aynı konu).
- 055-04: schedule-conflict-check tek kaynak sütunu alıyor; araç ve şoför çakışması aynı adımda denetlenemiyor. Uç uca değen görevler çakışma sayılmıyor.
- 055-09: overtime-hours yalnız haftalık sınır ve ondalık saat alıyor; katsayı, günlük sınır ve gece yarısı geçişi kapsam dışı. 42 saatlik sınır uydurma, iş mevzuatından değil.
- 055-06: anahtar eşleşmesi harf duyarlı ("bekleme" ve "Bekleme" ayrı grup).
- table-group-sum'da birden çok toplam sütununun kesir basamağının sütun başına mı ortak mı olduğu sözleşmede açık değil; veri buna dayanmıyor.
- Bütün hat, sefer, durak, araç, şoför ve sayım verileri uydurmadır; hiçbir çıktı işletme, iş hukuku ya da ücret görüşü değildir.
