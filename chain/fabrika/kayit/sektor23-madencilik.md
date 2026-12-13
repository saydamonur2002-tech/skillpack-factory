# Sektör 23: Madencilik

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| blast-design-charge | 39 | Kolon şarjı = π·D²/4 × (L − T) × ρ, özgül şarj = şarj / (B·S·H); π sözleşmede 50 basamaklı sabit; T < L; özgül şarj yuvarlanmamış şarjdan |
| truck-shovel-match | 40 | Kova geçişi ⌊P/mb⌋ (aşağı, aşırı yük yok; 0 geçersiz), kamyon sayısı ⌈Ns·Tc/tL⌉ (yukarı); eşleşme faktörü (Douglas 1964 tanımı) |
| metallurgical-recovery | 40 | İki ürün formülü R = c(f−t)/(f(c−t)); 0 ≤ t < f < c; t = 0 iken kazanım tam 100 |
| mine-ventilation-requirement | 40 | Dizel kW × oran ve kişi × oran; oranlar girdi (gömülü mevzuat değeri yok); `combine` sum ya da max; sonuç kesin bileşenlerden |

Bütün sayısal girdiler `{"column"}` ya da `{"constant"}` biçiminde; kurum ve mevzuat değerleri gömülmedi.

Hakemden sonra sözleşme düzeltmesi: metallurgical-recovery'de "iki değer de 100'den küçüktür" cümlesi t = 0 için yanlıştı (KUDÜS ve BABİL ikisi de bildirdi, ikisi de kural ve formüle göre 100 verdi). Cümle "kazanım 100'ü geçmez, t = 0 iken tam 100" diye düzeltildi; yeniden kilit, hakem 40/40 PASS. Kod ve testler değişmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

023-01 cevher tenörü, 023-02 delik şarjı, 023-03 örtü kazı oranı, 023-04 kamyon-ekskavatör, 023-05 rezerv tahmini,
023-06 metalurjik kazanım, 023-07 sondaj istatistiği, 023-08 ekipman OEE, 023-09 olay sıklığı (milyon adam-saat başına, sabit bölen), 023-10 havalandırma (combine sum).

Taramadan sapma yok.

## Bozuk veri durdurma

- 023-02 sıkılama = delik boyu → `sarj`.
- 023-04 kova yükü kamyon kapasitesinden büyük (geçiş 0) → `eslesme`.
- 023-06 artık tenörü beslemeden büyük → `kazanim`.

Kalite kapısı GECTI: 023-02, 023-04, 023-06.

## Açık noktalar (usta kararı)

- mine-ventilation-requirement'e zorunlu `combine` alanı (sum/max) eklendi. Tasarım bunu "aynı dönüşümün belgelenmiş ayarı" saydı; standardın tek beceri tek işlev kuralına uygun mu, usta onaylamalı. 023-10 sum kullanıyor.
- Bütün tenör, tonaj, yoğunluk, patlayıcı, kamyon, hava oranı ve olay verileri uydurma örnektir. Kaynaklar (US Bureau of Mines, 30 CFR Part 7/75, Douglas 1964) ağsız doğrulanamadı.
- blast-design-charge delik boyu ile basamak yüksekliği ilişkisini denetlemez (023-02'de L < H satırı geçerli).
- 023-01: ortalama tenör yuvarlanmış metal toplamlarından hesaplanıyor.
- table-column-stats n = 1 grupta stdev boş yazar; xlsx sayı sütununda bu geçersiz olur (zincirde n = 1 grubu yok).
- Satırsız tabloda alanlar arası kurallar (T < L, t < f < c) denetlenmez; sabitler çelişse de başarı döner.
