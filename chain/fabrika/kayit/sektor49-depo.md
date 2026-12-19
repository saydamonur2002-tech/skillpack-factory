# Sektör 49: Depo

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: KUDÜS zincir yazarları (iki ayrı ajan) → hat. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler

Yok. On uygulamanın hepsi mevcut becerilerle kuruldu.

## Zincirler

049-01 lokasyon doluluk, 049-02 toplama verimi, 049-03 mal kabul süresi, 049-04 dalga toplama, 049-05 hız sınıfı slotlama, 049-06 yeniden sipariş,
049-07 sayım doğruluğu, 049-08 envanter sayım, 049-09 toplama rotası, 049-10 palet hesabı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: beceri eklenip çıkarılmadı. 049-03'te stdev sütunu xlsx'e sayı olarak değil metin olarak yazılıyor (tek kayıtlı grupta stdev boş, sayı sütunu olsa xlsx adımı geçersiz sayardı). 049-02, 049-04, 049-07 ve 049-08 iki girdi tablosu için iki csv-table-read adımı kullanıyor.

## Bozuk veri durdurma

- 049-01 hacim "8.0m3" → `topla` (table-group-sum).
- 049-05 yıllık adet "ikibin" → `sirala` (table-sort-rows, ondalık sıralama).
- 049-10 koli boyu 0 → `hesapla` (pallet-load-count).

Kalite kapısı GECTI (runs/049-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- 049-05 toplam adet her satırda sütun olarak veriliyor; zincir bunun gerçek toplama eşit olduğunu denetlemiyor (toplamı satırlara ekleyen beceri yok). table-bucketize alt sınırı dahil saydığı için payı tam 0.80 olan ürün B sınıfına düşüyor.
- 049-06 "eşiğin altı" lt ile süzüldü; eşiğe tam eşit SKU raporda yok. ≤ istenirse le gerekir.
- table-join yalnız iç birleşim yapıyor; sayım uygulamalarında (049-07, 049-08) sayılmamış ya da sistemde olmayan kalemler raporda görünmüyor.
- table-column-divide bir satırda sıfır payda olursa bütün raporu geçersiz yapıyor, satır atlamıyor.
- Bütün ürün, lokasyon, adet ve koordinat verileri uydurmadır.
