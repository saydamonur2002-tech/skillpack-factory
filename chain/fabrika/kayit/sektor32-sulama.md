# Sektör 32: Sulama

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| crop-water-requirement | 40 | ETc = ET0 × Kc; net = max(0, ETc − Pe) kesin ETc'den; sabit adlı etc, net_irrigation; randıman ve Ks yok |
| effective-rainfall | 40 | Basitleştirilmiş aylık SCS: P ≤ 250 → P(125 − 0.2P)/125, P > 250 → 125 + 0.1P; 250 birinci dalda (150); kesin kesir |
| et0-penman-monteith | 40 | FAO-56 günlük denklem, G = 0, Rn girdi; decimal prec 50, HALF_EVEN, ln/exp ile sabit 21 adımlık işlem sırası (kayan nokta yok); RH yüzde birimi; negatif ET0 0'a kırpılır; rakım sütun ya da sabit |
| soil-water-balance | 40 | Tek parsel, satır sırası gün sırası; Dr = max(0, Dr−1 − yağış − sulama + ETc), TAW'da kesilir; derine sızma; Dr ≥ RAW → evet; önerilen sulama = Dr; kesin durum ertesi güne taşınır |

Katalogda bu sektöre yeni beceri olarak yazılan drip-irrigation-time, irrigation-water-sar ve christiansen-uniformity hiçbir app'te kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

032-01 bitki su ihtiyacı, 032-02 referans ET0, 032-03 sulama planlama, 032-04 akıllı sulama, 032-05 toprak nem izleme,
032-06 pompa güç ve enerji, 032-07 etkili yağış, 032-08 su bütçesi, 032-09 su ücreti, 032-10 sulama verimliliği.

Taramadan sapma: yok.

## Bozuk veri durdurma

- 032-02 Tmax < Tmin → `et0`.
- 032-03 boş yağış hücresi → `denge`.
- 032-07 yağış −5 → `etkili`.

Kalite kapısı GECTI: 032-02, 032-03, 032-07.

## Açık noktalar (usta kararı)

- et0-penman-monteith sözleşmesinde "çok büyük u2 ya da Rn 32 basamağı aşar" örneği gerçekleşemiyor (ET0 < 0.41·|Rn| + sınırlı rüzgâr terimi); denetim kodda duruyor ama örnek cümle yanlış. Sözleşme düzeltmesi 0.1.1 ister.
- 032-06 "pompa seçimi": zincir yalnız güç ve enerji tablosu üretir; seçim/sıralama adımı listede yok.
- 032-09: kademe parsel satırına uygulanıyor, üretici toplamına değil (sözleşmeye uygun; tarife üretici toplamına uygulanmalıysa zincir değişir).
- 032-10: uygulanan su 0 olan tek satır bütün girdiyi durduruyor; ayıklama adımı yok.
- 032-04: threshold-flag yuvarlanmış depletion'a, irrigate kesin değere bakıyor; decimals girdi basamağından azsa son basamakta ayrışabilir.
- table-column-stats tek satırlı grupta boş stdev verir; xlsx'te sayı sütunu yapılırsa zincir durur.
- Kullanılmayan üç katalog becerisi (drip-irrigation-time, irrigation-water-sar, christiansen-uniformity) gerekirse ileride.
- Bütün iklim, ET0, Kc, yağış, toprak, pompa, tarife ve tarih verileri uydurma örnektir; FAO-56 tablo değeri kullanılmadı; çiftçi adı yerine kod kullanıldı.
