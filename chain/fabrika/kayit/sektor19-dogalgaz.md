# Sektör 19: Doğalgaz dağıtımı

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| gas-sm3-to-kwh | 40 | E = V·H; H sütundan ya da sabit; kWh/Sm3 ya da kcal/Sm3 (1 kcal = 0.001163 kWh, kesin) |
| degree-days | 39 | Günlük HDD/CDD; ortalama sütunu ya da (tmin+tmax)/2; varsayılan baz yok; toplama yok |
| gas-pipe-sizing | 40 | ΔP = k·L·Q^a·D^(−b), k/a/b istekte (gömülü katsayı yok); aday çaplardan ilk yeten; hiçbiri yetmezse boş hücre |
| gas-volume-correction | 39 | Vn = V·(P/Pn)·(Tn/T)·(Zn/Z); gösterge ya da mutlak basınç; Tn 0 ya da 15 °C |

Hakemde FAIL yok. gas-pipe-sizing kesirli üste "50+ basamak, 30 basamak half_even ara, sonra half_up" tanımını kullanır.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

019-01 Sm³→kWh, 019-02 derece-gün, 019-03 boru çapı, 019-04 fatura (tiered-rate-apply), 019-05 kaçak müdahale süresi,
019-06 abone anomalisi, 019-07 tüketim tahmini (hdd → linear-regression-baseline), 019-08 hacim düzeltme, 019-09 kaçak eşik, 019-10 sayaç okuma.

Taramadan sapma: 019-04'te 016-01'deki table-column-round adımı yok (çift yuvarlama olurdu). 019-10'da önceki endeks girdi CSV'sinde hazır sütun.

## Bozuk veri durdurma

- 019-02 tmin 5 > tmax 3.2 → `derece`.
- 019-03 izin verilen kayıp 0 → `cap`.
- 019-08 sıcaklık −300 °C → `duzelt`.

Kalite kapısı GECTI: 019-03, 019-07, 019-08.

## Açık noktalar

- Isıl değerler, boru katsayıları, tarife kademeleri ve eşikler uydurma örnektir; gerçek değerler dağıtım şirketinden gelmeli.
- 019-03'te hiçbir çapın yetmediği satır boş hücre yazar, bu yüzden çap ve kayıp sütunları xlsx'te metin.
- gas-pipe-sizing: yazılan kayıp yuvarlamayla izin değerinin üstüne çıkabilir (karar yuvarlanmamış değerle). 30 basamaklı ızgaranın tam yarı noktası testte yok.
- gas-sm3-to-kwh: hacimde "-0.0" gibi kesirli eksi sıfır yazımı sözleşmede açık değil; vektör yok.
- degree-days: cooling_base yokken "cdd" adlı sütunun sıcaklık sütunu olarak kullanımı sözleşmede açık değil; vektör yok.
- `decimals` için JSON 2.0 geçersiz sayılır ama JCS yazımı 2'ye çevirdiğinden vektörle sınanamıyor (önceki sektörlerdeki not).
- 019-05 süre yalnız takvim günü çözünürlüğünde; saat düzeyi müdahale süresi için ayrı beceri gerekir.
- NIST SP 811 ve NOAA CPC tanımları ağsız doğrulanamadı.
