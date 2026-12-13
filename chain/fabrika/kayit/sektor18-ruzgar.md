# Sektör 18: Rüzgâr enerjisi

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| power-curve-energy | 40 | Güç eğrisi istekte (gömülü türbin yok); doğrusal aradeğerleme; eğri dışı hız 0 kW; isteğe bağlı süreyle kWh |
| air-density-correction | 39 | ρ = p/(R·T), R = 287.05, nem yok; isteğe bağlı V_n = V·(ρ/ρ0)^(1/3) |
| wind-shear-extrapolate | 40 | v2 = v1·(h2/h1)^α, 0 ≤ α ≤ 1; yalnız taşıma (α kestirme kapsam dışı) |
| exponential-smoothing | 40 | S_t = α·x_t + (1 − α)·S_{t−1}, isteğe bağlı grup ve tahmin sütunu (ilk satır boş) |

Hakemde FAIL yok. İrrasyonel sonuçlarda "50+ basamak, 30 basamak half_even ara, sonra half_up" tanımı kullanıldı.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

018-01 kapasite faktörü, 018-02 güç eğrisi enerji, 018-03 Weibull, 018-04 SCADA (ISO hafta), 018-05 kullanılabilirlik,
018-06 kayma, 018-07 duruş Pareto, 018-08 yoğunluk düzeltmeli güç, 018-09 üstel düzeltme, 018-10 bakım takvimi.

Taramadan sapma: bölen ya da pay için çarpma/çıkarma adımı olmadığından 018-01 (potansiyel MWh), 018-05 (kullanılabilir ve dönem saati) ve 018-07 (genel toplam) değerleri girdi CSV'sinde hazır sütun olarak geliyor.

## Bozuk veri durdurma

- 018-06 α = 1.5 → `tasi`.
- 018-08 basınç 0 → `yogunluk`.
- 018-09 boş hız hücresi → `duzelt`.

Kalite kapısı GECTI: 018-06, 018-08, 018-09.

## Açık noktalar

- Güç eğrisi, kayma üssü ve ölçümler örnek değerdir; gerçek türbin eğrisi kullanıcıdan gelmeli.
- 018-03 weibull-fit arıza süresi için yazıldı, t > 0 ister; 0 m/s sakin saatler girdiye konamıyor ve dağılım kayar. Rüzgâra özgü Weibull (sakinler ayrı) ayrı beceri olabilir.
- Hazır taşınan bölen sütunları zincirin bir parçasını kullanıcıya bırakıyor; bir çarpma ya da sabit sütun becerisi bunu kapatır.
- table-column-stats tek grup sütunu alır (türbin × hafta için birleşik anahtar gerekir); table-sort-rows'ta tarih türü yok (ISO metin sırası kullanıldı).
- exponential-smoothing tahmin sütunu boş hücre taşıdığı için xlsx'te metin.
- EPA ISC3, DOE atlas, US Standard Atmosphere 1976 ve NIST kaynakları ağsız doğrulanamadı.
