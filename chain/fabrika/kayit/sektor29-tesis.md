# Sektör 29: Tesis ve site yönetimi

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| heat-cost-allocation | 40 | Ortak kısım = T × r (half_up); ortak kısım ağırlığa, tüketim kısmı okumaya göre ayrı ayrı en büyük kalanla dağıtılır; eşit kalanda tablo sırası; toplam okuma 0 ya da toplam ağırlık 0 geçersiz; satırsız tablo geçersiz; oran 0..1 |
| late-interest-simple | 40 | Faiz = anapara × yıllık oran × gün / gün tabanı, half_up; gün tam sayı ve ≥ 0; day_basis tam sayı ≥ 1; toplam = anapara + faiz |
| overtime-hours | 38 | Normal = min(saat, haftalık sınır), fazla = saat − normal; kesin sonuç, decimals yok; sınır > 0; negatif saat geçersiz |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

029-01 aidat paylaştırma, 029-02 enerji tüketimi, 029-03 ısınma gideri, 029-04 bütçe-gerçekleşen (join), 029-05 arıza kapanış süresi,
029-06 asansör bakım takvimi, 029-07 çalışma saatleri, 029-08 su sayacı paylaştırma, 029-09 aidat gecikme faizi, 029-10 apartman yönetimi.

Taramadan sapma:
- 029-04: iki csv girdisi, csv-table-read iki kez.
- 029-08: bölme litreyi m³'e çevirir (/1000), çarpma birim tarife (TL/m³); paylaştırma toplam tüketim oranıyla değil, tarifeyle.
- 029-10: toplam daire düzeyinde (blok, daire); sayım blok başına aynı aidat toplamındaki daire sayısını verir. Blok toplamı tabloda yok (join listede yok), beklenende yazılı.

## Bozuk veri durdurma

- 029-03 bütün okumalar 0 → `dagit`.
- 029-07 saat −4 → `ayir`.
- 029-09 vadeden önce ödeme (negatif gün) → `faiz`.

Kalite kapısı GECTI: 029-03, 029-07, 029-09.

## Açık noktalar (usta kararı)

- 029-09: erken ödeme zinciri durduruyor; ayıklayacak süzme adımı listede yok. Erken ödemeyi 0 güne çekmek ya da süzmek için adım eklensin mi?
- table-column-divide: sonuç tam sıfırsa "0" mı "0.0000" mı yazılacağı sözleşmede açık değil (029-04 verisi buna dayanmıyor).
- table-group-sum: birden çok toplam sütununda kesir basamağının sütun başına mı belirlendiği açık değil (029-07 verisi buna dayanmıyor).
- table-group-count anahtarları birebir dizge karşılaştırır ("1700" ile "1700.00" ayrı grup).
- heat-cost-allocation: oran "-0" açıkça anılmıyor; kod sıfır sayıp geçerli kabul ediyor.
- Bütün arsa payı, aidat, sayaç, bütçe, tarife, oran, saat ve tarih verileri uydurma örnektir; yönetmelik değeri kullanılmadı; kişi adı yerine kod kullanıldı.
