# Sektör 43: Akaryakıt istasyonu

Tarih: 2026-12-17. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| petroleum-volume-correction | 40 | V_ref = V_obs / (1 + α·(T − T_ref)) (kesin); α satırda verilir (0–0.01, varsayılan yok), T ve T_ref −50…100; payda ≤ 0 geçersiz. Genel ısıl genleşme (OpenStax, kamuya açık); resmî ölçü/vergi hesabı yerine geçmez |
| tank-strapping-lookup | 40 | Cetvel istek düzeyinde [seviye, hacim] dizgi çiftleri (2–2000 nokta, seviye kesin artan, hacim azalmayan, ≥ 0); noktaya eşitse o hacim, arada doğrusal aradeğerleme (kesin); aralık dışı seviye geçersiz, dışdeğerleme yok |

Lisans kararı: katalog açıklaması "ASTM D1250 tablolarıyla" diyor; bu tablolar ve sabitleri telifli bir standart olduğu için kullanılmadı. Beceri genel doğrusal modeli uygular ve sonuçları resmî tablodan farklıdır; bu sözleşmenin başında yazılı. Katalog açıklaması değiştirilmedi.

## Zincirler

043-01 tank kalibrasyonu, 043-02 hacim düzeltme, 043-03 yakıt stoku, 043-04 istasyon satışı, 043-05 marj, 043-06 yakıt tüketimi,
043-07 yakıt satış analizi, 043-08 fiyat karşılaştırma, 043-09 kalibrasyon belgesi geçerliliği, 043-10 tank kalibrasyonu: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 043-04'te group-sum ve group-count ayrı ayrı fiş tablosuna bağlandı ve iki özet table-join ile birleştirildi (xlsx tek tablo alır); 043-06'da 100 km başına tüketim için table-column-divide iki kez kullanıldı (km/100, sonra litre/bu değer; becerinin çarpanı yok).

## Bozuk veri durdurma

- 043-01 seviye 260 cm (cetvel 0–250) → `cevir` (tank-strapping-lookup).
- 043-02 genleşme katsayısı 0.05 → `duzelt` (petroleum-volume-correction).
- 043-10 seviye 10 mm (cetvelin ilk seviyesi 20) → `hacim` (tank-strapping-lookup).

Kalite kapısı GECTI (runs/043-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- Katalogdaki petroleum-volume-correction açıklaması (ASTM D1250) beceriyle uyuşmuyor; açıklamanın değiştirilmesi usta kararı.
- 043-05 "Marj ve ÖTV": ÖTV toplamı hesaplanmıyor (taramada tek çarpma adımı var); ürün tablosundaki ÖTV birim değeri yalnız taşınıyor.
- tank-strapping-lookup: satırsız tabloda ya da hiçbir satırın düşmediği cetvel noktasında 32 basamak taşması denetlenmiyor (yalnız hesaplanan satırlarda).
- table-group-sum'da kesir basamağı kuralının sütun başına mı ortak mı olduğu belirsiz; veri bunu ayırmıyor.
- 043-09'da belge geçerliliği 1 yıl (365 gün) varsayıldı.
- Bütün tank, pompa, ürün, fiyat, katsayı ve cetvel verileri uydurma örnektir.
