# Sektör 71: Spor salonu

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| one-rep-max | 40 (pytest 40 passed) | Bir tekrar maksimumunun iki tahmini iki sütuna birlikte yazılır (formül seçen kip yok): Epley ağırlık × (1 + tekrar / 30), Brzycki ağırlık × 36 / (37 − tekrar); kesin kesir, `decimals` 0–8, half_up. Tekrar 1–10 tam sayı; tekrar 10'da iki formül eşit (× 4/3). Tekrar 1 özel durum: iki sütuna da ağırlığın kendisi yazılır (Epley formülü burada × 31/30 verirdi; aşağıya bakın). Birim denetlenmez. Kaynak: Epley 1985, Brzycki 1993 (atıf bellekten, doğrulanmadı) |
| heart-rate-zones | 40 (pytest 40 passed) | Karvonen yöntemiyle tek hedef bölge: en yüksek nabız 220 − yaş (Fox), yedek = en yüksek − dinlenik, hedef = dinlenik + yedek × yüzde / 100; alt ve üst hedef iki sütun, tam sayı bpm, half_up. Yüzdeler istekte JSON tam sayı, 0 < alt < üst ≤ 100 (kip değil, parametre). Yaş 10–100, dinlenik 30–120; dinlenik ≥ en yüksek geçersiz. Beş bölge için zincir beceriyi beş kez çağırır. Tanaka gibi başka tahminler kapsam dışı. Kaynak: Karvonen ve ark. 1957, Fox ve ark. 1971 (atıf bellekten, doğrulanmadı) |

## Zincirler

071-01 üyelik kayıp oranı, 071-02 ders geliri, 071-03 üyelik bitiş hatırlatma, 071-04 antrenman hacmi, 071-05 yoğun saat analizi, 071-06 bir tekrar maksimum, 071-07 BKİ, 071-08 bazal kalori, 071-09 nabız bölgesi, 071-10 ekipman bakım takvimi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 071-01'de toplam ve kayıp için filtre, ikinci table-group-count ve table-join eklendi; kaybı olmayan dönem (2026-02) join'de düşer, sonuçta 0 olarak da görünmez. 071-04'te tek haftalık üyede stdev boş olduğu için sayı sütunlarına alınmadı. 071-08'de aktivite katsayısı uygulanmadı (tarama table-column-multiply içermiyor). 071-03 ve 071-10'da table-sort-rows'ta tarih türü yok, YYYY-MM-DD metin sırası kullanıldı.

## Bozuk veri durdurma

- 071-06 tekrar "11" (1–10 dışı) → `tahmin` (one-rep-max).
- 071-09 yaş "9" (10–100 dışı) → `bolge` (heart-rate-zones).
- 071-09 dinlenik nabız "190" (aralık dışı, en yüksek nabızdan büyük) → `bolge` (heart-rate-zones).

Kalite kapısı GECTI (runs/071-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- one-rep-max tekrar 1 özel durumu: Tasarım notunda benim yazdığım "tekrar 1 iken ikisi de ağırlığa eşittir" cümlesi Epley için yanlıştı (Epley tekrar 1'de ağırlık × 31/30 verir). Tasarım bunu özel durum olarak bağladı ve Epley sütununa da ağırlığı yazdı. Bu, saf Epley formülünden sapma; kalsın mı, saf formüle mi dönülsün.
- Sözleşmelerde alan sayısı tutarsızlığı: bmi-class "beş alan" deyip altı, bmr-mifflin-st-jeor "sekiz alan" deyip dokuz listeliyor (table sayılmıyor); yeni sözleşmeler table'ı sayıyor (zincir ajanı notu).
- İç birleştirmede sessiz düşme 071-01'de de sürüyor.
- İki yeni becerinin kaynak atıfları bellekten; yayınla karşılaştırılmadı.
- Hiçbir çıktı tıbbi değerlendirme, egzersiz reçetesi, antrenman programı ya da sağlık tavsiyesi değildir; yüzde, aralık ve eşikler uydurma örnektir.
