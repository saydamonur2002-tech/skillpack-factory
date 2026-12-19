# Sektör 72: Medikal cihaz servisi

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: zincir yazarı (KUDÜS) → koşum ve beklenenle karşılaştırma. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler

Yok. Zincirler katalogdaki mevcut becerilerle kuruldu (mtbf-mttr, gs1-element-string-parse, uncertainty-budget, table-bucketize, date-diff-days dahil).

## Zincirler

072-01 kalibrasyon periyodu takibi, 072-02 servis talebi SLA, 072-03 yedek parça tüketimi, 072-04 cihaz MTBF, 072-05 tıbbi cihaz envanteri, 072-06 garanti bitişi, 072-07 teknisyen iş yükü, 072-08 servis sözleşmesi geliri, 072-09 UDI ayrıştırma, 072-10 kalibrasyon belirsizliği: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 072-04'te arızasız cihaz veride görünsün diye çalışma ve arıza iki ayrı girdi (iki csv-table-read, iki table-group-sum, iki table-join); arızasız cihaz (C-034) yine de iç birleştirmede düşer, mtbf-mttr'nin n = 0 kuralı bu zincirde hiç devreye girmez. 072-07'de iki girdi için ikinci csv-table-read; kapasite tablosunda olmayan teknisyen (T-04) join'de düşer. 072-02'de SLA eşiği sabit (satıra bağlı değil).

## Bozuk veri durdurma (ek deneme)

- 072-09 GTIN denetim hanesi bozuk (…296 → …297) → `ayristir` (gs1-element-string-parse).

Kalite kapısı GECTI (runs/072-kapi). 072-09'daki 14 haneli GTIN'ler 200 kısıtlı dolaşım önekiyle uydurma; kapı bulgu vermedi. Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- gs1-element-string-parse UDI'de sık geçen AI 11 (üretim tarihi) ve 240'ı desteklemiyor; tek satırda bile olsalar bütün girdi geçersiz oluyor. Aynı becerinin sözleşme örnekleri gerçek bir GS1 ülke önekini (869) kullanıyor (zincir ajanı notu).
- mtbf-mttr'de arızasız birim zincirde join yüzünden düşüyor; group-count sıfır üretmediği için n = 0 dalı ölü kalıyor. Sol birleştirme ya da sıfırlı sayım becerisi yok.
- İç birleştirmede sessiz düşme 072-04 ve 072-07'de de sürüyor.
- table-group-sum'da birden çok toplam sütununda kesir basamağı kuralı sözleşmede sessiz.
- Hiçbir çıktı cihaz güvenliği, uygunluk, kalibrasyon sertifikası ya da klinik karar değildir; periyot, SLA, ücret ve belirsizlik bileşenleri uydurma örnektir.
