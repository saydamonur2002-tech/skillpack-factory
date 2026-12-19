# Sektör 73: Okullar

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| item-analysis | 40 (pytest 40 passed) | Klasik madde analizi: madde hücresi yalnız tam "0" ya da "1"; çıkış madde başına bir satırlık yeni tablo (sütun adları istekte). Güçlük p = doğru sayısı / N. Ayırt edicilik D = üst grup oranı − alt grup oranı; g = round_half_up(N × 27 / 100), g ≥ 1 ve 2g ≤ N kanıtlı. Toplam puan düzeltilmemiş (madde kendisi içinde), kararlı sıralama; grup sınırındaki eşitlikte sonuç girdi sırasına bağlı (sözleşmede not). N < 2 geçersiz. `decimals` 0–8, half_up. Kaynak: klasik test kuramı, Kelley 1939 %27 yöntemi (atıf bellekten, doğrulanmadı) |
| percentile-rank | 40 (pytest 40 passed) | Orta nokta yüzdelik sıra PR = 100 × (B + E/2) / N (B altında kalan, E eşit puanlı sayısı); isteğe bağlı `group_column` kapsam parametresi (kip değil); boş grup değeri kendi grubu; tek kişilik grup 50; puanlar sayısal değerle karşılaştırılır (72 = 72.0). `decimals` 0–8, half_up. Kaynak: eğitimde ölçmede yaygın tanım (atıf bellekten, doğrulanmadı) |
| relative-grading | 40 (pytest 40 passed) | T puanı T = 50 + 10(x − m)/s, popülasyon standart sapması (n paydalı, sözleşmenin seçimi); yazım kesin, kare karşılaştırmasıyla (isqrt), kayan nokta yok. `grade_bands` 1–12 öğe, `min_t` kesin azalan, ayrı `fallback_label`; harf yuvarlanmış değil kesin T'den. s = 0 geçersiz (tek satır dahil), satırsız tablo geçerli. Kaynak: McCall T puanı (atıf bellekten, doğrulanmadı) |

Katalogda bu sektöre ayrılmış kr20-reliability bu on zincirin hiçbirinde kullanılmadı, üretilmedi.

## Zincirler

073-01 not ortalaması ve harf notu, 073-02 devamsızlık uyarısı, 073-03 ders programı çakışması, 073-04 sınav madde analizi, 073-05 birim gideri, 073-06 servis doluluğu, 073-07 karne (bağıl not), 073-08 sınıf mevcudu, 073-09 materyal ihtiyacı, 073-10 yüzdelik sıra: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 073-06'da iki girdi için iki csv-table-read adımı var; kapasitesi olup öğrencisi olmayan servis ve kapasite satırı olmayan servis table-join'de sessizce düşer (beklenende yazılı). 073-09'da çarpan sabit (öğrenci başına uydurma miktar); derse göre farklı miktar için join gerekirdi. 073-01'de table-bucketize yuvarlanmış ortalama metnini karşılaştırır.

## Bozuk veri durdurma

- 073-04 madde hücresi "2" (0/1 dışı) → `analiz` (item-analysis).
- 073-07 puan "4x" (ondalık değil) → `notla` (relative-grading).
- 073-10 puan "+66" (işaretli, desen dışı) → `sirala` (percentile-rank).

Kalite kapısı GECTI (runs/073-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- relative-grading popülasyon standart sapması kullanıyor; örneklem standart sapması (n − 1) isteniyorsa ayrı beceri ya da parametre gerekir.
- item-analysis'te grup sınırındaki eşitlikte D girdi sırasına bağlı; eşitleri ortalama ya da sınırı genişletme kapsam dışı.
- Sözleşmeler yinelenen öğrenci kodunu denetlemiyor; büyük/küçük harf yazım hatası ayrı grup olur (073-10'da "10-a" bilerek kondu).
- Ad kuralında "yalnız boşluk" `isspace()` ölçütü; `"72\n"` gibi sonda satır sonu tam eşleşmeyle geçersiz (BABİL ve KUDÜS notu, vektör yok).
- İç birleştirmede sessiz düşme 073-06'da da sürüyor.
- Üç yeni becerinin kaynak atıfları bellekten; yayınla karşılaştırılmadı.
- Hiçbir çıktı resmî not, karne, sınıf geçme ya da ölçme değerlendirme kararı değildir; ağırlıklar, aralıklar, bantlar ve kapasiteler uydurma örnektir.
