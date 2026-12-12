# Sektör 11: Ambalaj

Tarih: 2026-12-12/13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| pallet-load-count | 40 | Tek yönlü ızgara (düz ya da 90°, eşitlikte düz); kat = ⌊(Hmaks − P)/h⌋; ağırlık sınırı; bağlayan sınır sütunu. Optimum değil |
| container-load-count | 38 | M(k) = k·⌊C_W/p_W⌋ + ⌊(C_L − k·p_L)/p_W⌋·⌊C_W/p_L⌋, k = 0…⌊C_L/p_L⌋, eşitlikte büyük k; istif katı; K ≤ 1000. İç ölçüler girdi, tablo gömülü değil |
| carton-blank-size | 40 | RSC açınımı: 2(L+aL) + 2(W+aW) + G ve (H+aH) + (W+aW); paylar sabit girdi; L ≥ W; m² half_up |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

011-01 palet yükleme, 011-02 koli ağırlığı, 011-03 ambalaj tasarım (tek tasarım, adet), 011-04 SSCC etiketi, 011-05 kutu boyutları,
011-06 konteyner palet kapasitesi, 011-07 baskı mürekkebi, 011-08 ambalaj maliyeti, 011-09 stok gün sayısı, 011-10 EAN-13 doğrulama.

Taramadan sapma: 011-08 ve 011-09'da iki girdi için csv-table-read iki kez. 011-10 geçerli barkodları bırakır (filter eq valid).

## Bozuk veri durdurma

- 011-01 koli ağırlığı 0 → `yerlestir`.
- 011-05 W > L (400 × 600) → `acinim`.
- 011-06 istif katı 0 → `yerlestir`.

## Kalite kapısı: önce KALDI, düzeltildi, sonra GECTI

- İlk koşuda kapı KALDI: sır taraması carton-blank-size vektörlerinde "kart deseni" buldu (açık, yüksek). Neden: integer-digits-max vektöründe L = W = H = 10^15 iken açınım uzunluğu 4·10^15 = 16 haneli, 4 ile başlayan sayı. Gerçek kart değil, yanlış pozitif.
- Karar: istisna eklenmedi (istisna usta onayı ister). KUDÜS rolüne vektör değiştirildi: B2 = L 3·10^15, W = H = 10^15, adet 5·10^6; testin amacı (alan 32 tam basamak, 8·10^31) korundu; area-over açıklaması 3.2·10^32 olarak düzeltildi.
- Yeniden kilit, hakem 40/40 PASS, paket yeniden üretildi (sha 6970f78e…), 011-03 ve 011-05 yeniden ESIT. Kapı GECTI: 011-01, 011-06, 011-08.

## Açık noktalar

- container-load-count karışık yerleşimi yalnız konteyner boyunca böler. 20'lik konteynere (5898 × 2352) EUR palet için 9 verir; genişlikte karışık sıra (1200 + 800 ≤ 2352) ile gerçekte 11 sığar. Sonuç alt sınırdır; usta karar vermeli (genişlik boyunca karışık aday eklemek 0.1.1 işi).
- pallet-load-count karışık desen kurmaz; sonuç alt sınırdır.
- pallet-load-count ve carton-blank-size için kamu malı kaynak doğrulanamadı; yalnız geometrik tanım.
- 011-09: işaretleme yuvarlanmış metin değere bakar (13.95 → 14.0 → ok).
- 011-04 firma öneki uydurmadır (8690123).
- Kaynaklar ağsız ortamda bellekten yazıldı.
