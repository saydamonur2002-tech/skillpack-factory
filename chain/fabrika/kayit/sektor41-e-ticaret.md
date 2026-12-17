# Sektör 41: E-ticaret

Tarih: 2026-12-17. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| marketplace-fee-net | 40 | Komisyon = A·r/100, decimals'a half_up (fatura gibi); Net = A − yazılmış komisyon − F, half_up; A ≥ 0, 0 ≤ r ≤ 100, F ≥ 0; net eksi olabilir; iki yeni sütun sona; KDV, stopaj, kargo, iade ve kademeli komisyon kapsam dışı |
| cohort-retention | 40 | Kohort = müşterinin ilk "YYYY-MM" dönemi; her kohort için k = 0'dan verideki son aya kadar satır (boş ay 0); oran = aktif / kohort boyutu, half_up; yeni tablo (cohort, period_index, cohort_size, active_customers, retention); en çok 10.000 çıkış satırı |
| rfm-score | 40 | Müşteri başına recency (as_of − son tarih, gün), frequency (satır), monetary (toplam, half_up); puan = 1 + geçilen eşik sayısı (r'de ≤, f ve m'de ≥, m kesin toplamla); eşik listeleri 1–8 öğe, kesin artan; yeni tablo, customer kod noktası sırasıyla |

Tasarım kararı: rfm eşik listeleri 1–8 öğe (notta 1–9 yazıyordu; 9 eşik 10 puan verir ve rfm kodunu bozar).

## Zincirler

041-01 pazar yeri hakedişi, 041-02 desi kargo, 041-03 huni dönüşümü, 041-04 karşılama süresi, 041-05 iade nedeni, 041-06 ürün kârlılığı,
041-07 kohort elde tutma, 041-08 RFM, 041-09 indirim hesaplayıcı, 041-10 stok senkron farkı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 041-06'da ikinci table-column-subtract eklendi (önce kargo, sonra maliyet düşülür; marketplace-fee-net kargoyu kapsamaz).

## Bozuk veri durdurma

- 041-01 komisyon oranı 120 → `hakedis` (marketplace-fee-net).
- 041-07 takvimde olmayan tarih 2025-11-31 → `donem` (date-to-period).
- 041-08 as_of'tan sonraki sipariş tarihi → `rfm` (rfm-score).

Kalite kapısı GECTI (runs/041-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- marketplace-fee-net: A, decimals'tan fazla basamak taşırsa yuvarlanmış komisyon A'yı aşabilir (A=0.5, r=100, decimals 0 → komisyon 1); sözleşmedeki "C ≤ A" cümlesi bu durumda doğru değil, kural olduğu gibi uygulandı.
- Dönem ve tarih desenlerinde sonda satır sonu ("2026-01\n") geçersiz sayıldı (tam eşleşme okuması); KUDÜS ve BABİL aynı okudu.
- Boşluk tanımı `str.isspace()`; U+200B gibi sıfır genişlikli karakterler geçerli müşteri sayılıyor.
- tiered-rate-apply artan blok tarifedir; kargoda yaygın "paketin tamamı girdiği kademeden" modeli katalogda yok (041-02 blok modeliyle).
- volumetric-weight çıkış adı sabit volumetric_kg; table-threshold-flag işaretleri sabit low/high/ok.
- table-column-divide'da sıfır bölümün yazımı (0 mı 0.0000 mı) belirsiz; veri buna dayanmıyor.
- Bütün sipariş, müşteri, ürün, kargo ve stok verileri uydurma örnektir.
