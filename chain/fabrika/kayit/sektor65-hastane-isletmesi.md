# Sektör 65: Hastane işletmesi

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| icd10-validate | 40 (pytest 40 passed) | Her satırda tanı kodunun ICD-10 biçimine (harf, iki rakam, isteğe bağlı nokta, 1–4 alt karakter) uyup uymadığını ve ilk üç karakterin 22 bölüm aralığından birine düşüp düşmediğini yazar ("true"/"false" ve "S00-T88" gibi aralık etiketi). U dahil (U00–U85). Geçersiz kod girdiyi durdurmaz, o satır "false" olur. Kodun gerçek listede var olup olmadığı denetlenmez. Kaynak: ICD-10 kodlarının genel yapısı ve NCHS/CDC ICD-10-CM bölüm aralıkları (ABD federal yayını, kamu malı); WHO sınıflandırma metni, başlıklar, kod listeleri ve tanı adları alınmadı |
| readmission-30d | 40 (pytest 40 passed) | Hasta başına bir önceki yatışın (yatış tarihine göre) taburcusundan bu yatışa takvim günü farkı; 0 ≤ fark ≤ window_days (1–365) ise yeniden yatış. İlk yatışta fark boş. Aynı hastada aynı yatış tarihi ya da çakışan yatış (fark < 0) geçersiz. Dışlama listesi, risk ayarı ve planlı yatış ayrımı yok. Kaynak: AHRQ HCUP ve CMS yeniden yatış açıklamalarındaki genel kavram (ABD hükümeti eseri, kamu malı); ölçü tabloları alınmadı |

## Zincirler

065-01 yatak doluluk ve ortalama yatış süresi, 065-02 acil bekleme süresi, 065-03 ameliyathane kullanımı, 065-04 hemşire başına hasta, 065-05 ICD-10 kod doğrulama,
065-06 30 günde yeniden yatış, 065-07 hasta randevu sistemi, 065-08 hemşire çizelgeleme, 065-09 hastane yönetim sistemi, 065-10 acil triyaj: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 065-01'de iki table-column-divide (doluluk = yatış günü / yatak-gün kapasitesi, ortalama yatış = yatış günü / yatış adedi); bölen sütunları table-group-sum'da kalsın diye kapasite ikinci anahtar, yatış adedi her satırda 1 olarak veride. 065-03'te kullanılabilir gün aynı yolla anahtar. 065-01, 065-02 ve 065-03 yalnız gün çözünürlüğünde (date-diff-days saat ve dakika vermez); acil bekleme ve ameliyathane süresi gerçekte saatle ölçülür. 065-01'de dönem kırpması yok: önceki ayda başlayan yatışın günleri de bu ayın kapasitesine bölünür. 065-04'te iki csv-table-read; table-join hemşire tablosunda olmayan servisi ve hastası olmayan servisi düşürür.

## Bozuk veri durdurma

- 065-05 başlıkta "tani_kodu" yerine "tani kodu" (kod sütunu yok) → `denetle` (icd10-validate). Bozuk kod hücresi durdurmaz, sözleşme gereği satır "false" olur (veride 6 false var).
- 065-06 giriş "2026-02-30" → `yeniden` (readmission-30d).
- 065-07 bitiş "09:60" → `cakisma` (schedule-conflict-check).

Kalite kapısı GECTI (runs/065-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- Saat ve dakika farkı veren bir beceri yok; acil bekleme ve ameliyathane kullanımı gün düzeyinde kaldı. Ayrıca dönem kırpması (ay sınırında yatış gününü bölme) yapan beceri yok.
- table-group-sum yalnız anahtar ve toplam sütununu tuttuğu için bölen sütunu anahtar yapıldı; "124" ve "124.0" yazımları ayrı grup olur (veride tek yazım).
- readmission-30d'nin gün farkı ilk yatışta boş; sonraki adımda sayı sütunu olarak kullanılamaz.
- Aynı gün yeniden yatışta saat sırası bilinmediği için fark 0 sayılır.
- table-group-count'ta "yeni sütun tabloda yoktur" cümlesi belirsiz (KUDÜS notu); xlsx sayı hücresine "125000.00" metninin nasıl yazıldığı sözleşmede açık değil.
- Hiçbir çıktı klinik karar, tanı, kodlama denetimi, geri ödeme ya da kalite raporu değildir; sözleşmelerde ve plan açıklamalarında yazılı. Eşikler, kapasiteler ve triyaj dilimleri uydurmadır. ICD-10 kodları yalnız biçim örneğidir.
