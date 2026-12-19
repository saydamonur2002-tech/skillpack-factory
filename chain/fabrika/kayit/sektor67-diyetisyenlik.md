# Sektör 67: Diyetisyenlik

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| bmi-class | 40 (pytest 40 passed) | BKİ = kilo / (boy cm / 100)² kesin kesirle, half_up; yetişkin sınıfı kesin BKİ ile, alt sınır dahil: underweight < 18.5 ≤ normal < 25 ≤ overweight < 30 ≤ obese_class_1 < 35 ≤ obese_class_2 < 40 ≤ obese_class_3. Boy cm; metre dönüşümü ve akla yatkınlık denetimi yok. Çocuk, ergen, yaşlı, gebe ve etnik kesim noktaları kapsam dışı. Kaynak: WHO yetişkin BKİ sınıflaması (sınırlar olgu; atıf bellekten, doğrulanmadı) |
| bmr-mifflin-st-jeor | 40 (pytest 40 passed) | BMR = 10 × kilo + 6.25 × boy − 5 × yaş + (erkek +5, kadın −161) kcal/gün, kesin kesir, half_up. Yaş 18–120 tam sayı, cinsiyet etiketleri istekte; kesin BMR ≤ 0 geçersiz. Aktivite katsayısı zincirde. Kaynak: Mifflin, St Jeor ve ark., Am J Clin Nutr 1990 (katsayılar olgu; atıf bellekten, doğrulanmadı) |
| glycemic-load | 40 (pytest 40 passed) | GY = GI × kullanılabilir karbonhidrat / 100 kesin kesirle; GI 0–100, karbonhidrat ≥ 0. Sınıf kesin GY ile: low ≤ 10 < medium < 20 ≤ high. GI tablosu beceride yok, değerler girdiden gelir; öğün toplamı zincirde. Kaynak: Salmerón ve ark. 1997, Foster-Powell, Holt, Brand-Miller 2002 genel GY tanımı (atıf bellekten, doğrulanmadı) |

## Zincirler

067-01 bazal enerji, 067-02 BKİ ve sınıfı, 067-03 aktivite katsayılı toplam enerji, 067-04 menü besin değeri, 067-05 makro besin enerji dağılımı,
067-06 su ihtiyacı, 067-07 kilo değişim takibi, 067-08 bel-kalça oranı, 067-09 danışan randevu takvimi, 067-10 glisemik yük: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 067-05'te üç makro için üç table-column-multiply ve üç table-column-divide; toplam enerji zincirde hesaplanmaz, veride hazır sütundur (zincir 4K + 4P + 9Y tutarlılığını denetlemez; yuvarlanmış oranların toplamı 1.0001 çıkabilir). 067-04'te nutrition-label-calc menü toplamını değil gramla ağırlıklı 100 g başına değeri verir; besin tablosunda eşi olmayan kalem join'de düşer. 067-07'de yüzde değişim oran olarak kalır (× 100 adımı yok); ikinci ölçümü olmayan danışan join'de düşer. 067-08'de tek sabit eşik, cinsiyete göre ayrı eşik yok; işaret yuvarlanmış oranla karşılaştırılır. 067-09'da table-sort-rows'ta tarih türü yok, YYYY-MM-DD metin sıralaması kullanıldı.

## Bozuk veri durdurma

- 067-01 cinsiyet "X" (etiket dışı) → `bazal` (bmr-mifflin-st-jeor).
- 067-02 boy "0" → `bki` (bmi-class).
- 067-10 GI "101" → `yuk` (glycemic-load).

Kalite kapısı GECTI (runs/067-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- Satır içi sütun toplama becerisi yok (067-05 toplam enerji); tablo bazında birden çok sütun çarpma/bölme için adım sayısı artıyor.
- table-threshold-flag yuvarlanmış değeri karşılaştırıyor (067-08: kesin 0.9004 "0.900" yazılır, ok). Satıra ya da gruba (cinsiyet) bağlı eşik yok.
- nutrition-label-calc'ın çıktısı 100 g başına; porsiyon ya da menü toplamı için ayrı adım gerekir.
- Üç yeni becerinin kaynak atıfları bellekten; WHO sınırları ve Mifflin katsayıları yayınla karşılaştırılmadı.
- bmr-mifflin-st-jeor sözleşmesinde "sekiz alan zorunlu" yazıyor, liste table ile dokuz (BABİL notu; dokuzu da zorunlu uygulandı). Etiket farklılığının harf duyarlılığı açık değil (KUDÜS notu).
- Tablo başlığında yalnız boşluktan oluşan ad (" ") üç beceride de geçerli kabul edildi; sözleşmeler yalnız istekteki adları kısıtlıyor.
- Hiçbir çıktı tıbbi tanı, diyet reçetesi, kilo verme ya da kalori kısıtlama hedefi ya da tedavi önerisi değildir; hedef değer sütunu kurulmadı. Katsayılar (aktivite, su ml/kg, besin değerleri, GI) uydurma ya da yaygın örnek değerdir.
