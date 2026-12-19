# Sektör 28: Gayrimenkul kiralama

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| rent-indexation | 40 | Uygulanan oran = min(endeks, tavan); yeni kira = kira × (1 + oran), half_up; tavan satır başına zorunlu sütun; negatif endeks geçerli (kira düşer), endeks ≥ −1; oranlar yüzde değil oran |
| table-allocate-by-weight | 40 | En büyük kalan (Hamilton) yöntemi, 10^−decimals birimine kadar; paylar toplamı tam tutar; eşit kalanda tablo sırası; tutar tek parametre, ≥ 0; satırsız tablo geçersiz |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

028-01 kira artışı, 028-02 depozito takibi, 028-03 kiracı yönetimi (join), 028-04 yenileme takvimi, 028-05 doluluk oranı,
028-06 ortak gider paylaştırma, 028-07 depozito iadesi, 028-08 net kira getirisi, 028-09 mülk yönetimi, 028-10 ödeme geçmişi.

Taramadan sapma:
- 028-05: iki sayım (toplam ve süzülmüş dolu), table-join, sonra bölme (003-10'daki yol). Hiç dolu birimi olmayan mülk iç birleşimde düşer, %0 olarak görünmez.
- 028-09: group-sum birim başına, group-count onun üstünde mülk başına birim sayar; mülk başına kira toplamı xlsx'e konamadı (join listede yok), birim toplamları ek JSON çıktısında.
- 028-07 ve 028-08: depozito ve mülk değeri her satırda tekrarlanıp gruplama anahtarı yapıldı; 028-08'de giderler eksi işaretli tutar.

## Bozuk veri durdurma

- 028-01 kira 0 → `artis`.
- 028-06 bütün ağırlıklar 0 → `dagit`.
- 028-10 tarih 2026-13-05 → `donem`.

Kalite kapısı GECTI: 028-01, 028-06, 028-10.

## Açık noktalar (usta kararı)

- table-allocate-by-weight satırsız tabloyu reddediyor (örnek sözleşmelerdeki "satırsız sonuç" kuralından bilinçli sapma).
- Sol birleşim (left join) yok: 028-05'te boş mülkler kayboluyor.
- table-sort-rows'ta tarih türü yok; ISO tarih metin sırasıyla sıralanıyor (doğru, ama örtük).
- Bütün kira, endeks, tavan, depozito, gider, doluluk ve tarih verileri uydurma örnektir; kişi adı yerine kod kullanıldı.
