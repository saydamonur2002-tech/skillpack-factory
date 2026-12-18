# Sektör 76: Belediyeler

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: zincir ajanları (KUDÜS, beceri kodunu görmeden) → çalıştırma ve karşılaştırma. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler

Yok. On zincir katalogdaki mevcut becerilerle kuruldu.

## Zincirler

076-01 emlak vergisi tahakkuku, 076-02 su faturası kademeli tarife, 076-03 ruhsat başvuru süresi, 076-04 belediye vergi tahsilatı, 076-05 akıllı şehir paneli, 076-06 mahalle şikâyet özeti, 076-07 müdürlük bütçe payı, 076-08 şikâyet konusu, 076-09 bütçe gerçekleşme oranı, 076-10 otopark doluluğu: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma ve veri tasarımı notları:
- 076-01 ve 076-09'da iki girdi için iki csv-table-read adımı var. 076-01'de oran tablosunda olmayan taşınmaz türü, 076-09'da yalnız bir tabloda olan kalemler table-join'de sessizce düşer (beklenende yazılı).
- 076-01'de çarpım 8 basamakta kesin; tek gerçek yuvarlama table-column-round adımında, çift yuvarlama farkı yok.
- 076-04'te tiered-rate-apply'ın birim fiyatı TL başına oran olarak kullanıldı (aritmetik eşdeğer; sözleşme bunu ayrıca anmıyor).
- 076-07'de payda sabit toplam ödenek.
- 076-08'de 9 ile 10'u yan yana koymak 12 satır sınırına sığmadı; 10 ile 2 kondu, decimal tür seçildi (text türü "2"yi "10"un önüne koyardı).

## Bozuk veri durdurma

- 076-02 tüketim "-25" (eksi tüketim) → `tarife` (tiered-rate-apply).

Kalite kapısı GECTI (runs/076-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- İç birleştirmede sessiz düşme 076-01 ve 076-09'da sürüyor; vergi oranı girilmemiş taşınmaz tahakkuktan kayboluyor.
- table-threshold-flag yuvarlanmış hücreyi karşılaştırıyor; kesin oranla mı karşılaştırılacağı zincir düzeyinde tanımlı değil.
- table-xlsx-write'ın sayı hücresine metni aynen mi ("50001.00") yoksa normalleştirilmiş mi yazdığı sözleşmede yok.
- csv-table-read'in sozlesme.md dosyası boş; davranış yalnız tanim.py'den okunuyor.
- Hiçbir çıktı resmî tahakkuk, fatura, ruhsat kararı ya da bütçe raporu değildir; oranlar, kademeler, ödenekler ve eşikler uydurma örnektir.
