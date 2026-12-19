# Sektör 62: Tahsilat

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: zincir tasarımı (iki KUDÜS ajanı) → koşu ve karşılaştırma. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler

Yok. On uygulamanın hepsi katalogdaki becerilerle kuruldu (date-diff-days, table-bucketize, table-group-sum, table-column-divide, table-column-multiply, late-interest-simple, bank-reconciliation-match, loan-amortization-schedule, table-filter-rows, date-add-days, table-sort-rows, date-to-period, table-running-total, table-xlsx-write).

## Zincirler

062-01 alacak yaşlandırma, 062-02 DSO, 062-03 gecikme faizi, 062-04 fatura-tahsilat eşleştirme, 062-05 borç taksitlendirme,
062-06 fatura hatırlatma, 062-07 tahsilat yönetimi, 062-08 vadesi yaklaşan alacak, 062-09 nakit akışı tahmini, 062-10 alacak hesapları: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 062-02'ye table-column-multiply eklendi (alacak × gün, sonra / satış; önce bölmek ara yuvarlama getirirdi; gün sayısı grup anahtarı olarak taşınıyor). 062-06 ve 062-08'de table-filter-rows iki kez (alt ve üst sınır). 062-09'a table-sort-rows eklendi (group-sum ilk görülme sırasını koruduğu için kümülatif toplam ay sırasında birikmezdi). 062-04'te iki girdi için iki csv-table-read.

## Bozuk veri durdurma

- 062-01 vade "2026-08-32" → `gun` (date-diff-days).
- 062-05 aylık oran "%2" → `plan` (loan-amortization-schedule).
- 062-09 tutar "2500.00TL" → `topla` (table-group-sum). date-to-period tutar sütununa bakmadığı için ilk durma toplamada.

Kalite kapısı GECTI (runs/062-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- table-running-total boş ayları doldurmuyor (062-09'da 2027-03 satırı yok); açıklamada yazılı.
- table-group-sum sonuç sütununu yeniden adlandıramıyor (062-10'da bakiye "tutar" adıyla kalıyor); boş anahtar ve `+` işareti davranışı sözleşmede yok.
- table-sort-rows'ta tarih türü yok; ISO metin sırasına dayanıldı (önceki sektörle aynı konu).
- bank-reconciliation-match açgözlü ve açıklamayı kullanmıyor; 062-04'te açıklama ters faturayı gösterdiği halde sıra kuralı kazandı (Sektör 58'deki konu).
- 062-02 DSO tanımı (alacak / satış × gün) genel tanımdır; dönem sonu ya da ortalama bakiye seçimi kullanıcıya kalır.
- Bütün müşteri, fatura, tutar, tarih ve oran verileri uydurmadır; gecikme faizi oranı mevzuattan alınmadı; hiçbir çıktı hukuki, icra ya da muhasebe görüşü değildir.
