# Sektör 74: Üniversiteler

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: zincir ajanları (KUDÜS, beceri kodunu görmeden) → çalıştırma ve karşılaştırma. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler

Yok. On zincir katalogdaki mevcut becerilerle kuruldu. Taramanın bu sektöre ayırdığı relative-grading (Sektör 73'te üretildi) bu on zincirde kullanılmadı.

## Zincirler

074-01 AKTS ağırlıklı ortalama, 074-02 ders kontenjan doluluğu, 074-03 mezuniyet denetimi, 074-04 bölüm ve sınıf AKTS yükü, 074-05 ders kayıt çakışması, 074-06 derslik kullanım oranı, 074-07 ön koşul kontrolü, 074-08 harç borcu, 074-09 sınav çizelgeleme, 074-10 burs sıralaması: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma yok; veri tasarımı notları:
- 074-02'de kontenjan satırı olmayan ders ve hiç kaydı olmayan ders table-join'de sessizce düşer.
- 074-03'te alınan ders tablosunun yalnız başarıyla tamamlanan dersleri tuttuğu varsayıldı (süzme adımı yok); katalogda olmayan ders join'de düşer.
- 074-06'da bölen sabit 40 saat; derslik başına ayrı açık saat için join gerekirdi.
- 074-07'de table-filter-rows sütunu yalnız sabitle karşılaştırdığı için öğrencinin ön koşul puanı istek tablosuna kondu (alınmadıysa 0); ön koşulu olmayan dersin istekleri join'de düşer.
- 074-08'de ödeme satırı olmayan öğrenci join'de düşer ve borcu hiçbir toplama girmez; fazla ödeme bölüm toplamında başka öğrencinin borcundan düşülür.

## Bozuk veri durdurma

- 074-05 ders bitişi başlangıçtan önce (10:40 → 10:20) → `cakisma` (schedule-conflict-check).

Kalite kapısı GECTI (runs/074-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- İç birleştirmede sessiz düşme 074-02, 074-03, 074-07 ve 074-08'de sürüyor; 074-08'de ödemesi olmayan öğrencinin borcu kayboluyor. Sol birleştirme ya da eşsiz satır uyarısı yok.
- table-join sağ tabloda yinelenen anahtarda çoğa çok eşleşir; harç gibi tutarlar iki kez sayılabilir, uyarı yok.
- table-filter-rows iki sütunu karşılaştıramıyor.
- table-xlsx-write "88.00" ile "88"in Excel'de nasıl yazıldığını sözleşmede söylemiyor.
- Hiçbir çıktı resmî transkript, mezuniyet, burs kararı ya da mali tahakkuk değildir; katsayılar, sınırlar, eşikler ve tutarlar uydurma örnektir.
