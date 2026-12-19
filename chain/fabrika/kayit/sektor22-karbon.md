# Sektör 22: Karbon ve emisyon muhasebesi

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| emission-factor-apply | 40 | Anahtar sütununa göre gaz başına faktör (kg gaz / faaliyet birimi); isteğe bağlı GWP ile co2e_kg (yuvarlanmamış gaz değerlerinden); faktörü olmayan anahtar bütün girdiyi geçersiz yapar; birim uyumu denetlenmez |
| unit-convert | 40 | Ortak tabana çarpanlı birim tablosu; kaynak birim sütundan ya da sabit; birim adları harf duyarlı; çarpan > 0 |
| great-circle-distance | 39 | Haversine, küresel model (elipsoid değil); yarıçap girdi (0 < R ≤ 1e6); irrasyonel değer kalıbı (≥50 anlamlı basamak, hata < 1e-40) |
| cbam-embedded-emissions | 40 | Ürün başına SEE = (doğrudan + Σ öncül kütle·SEE) / üretim; doğrudan, dolaylı ve toplam ayrı; 0–20 öncül; üretim > 0 |

Hakem: great-circle-distance ve cbam-embedded-emissions ilk koşuda PASS. emission-factor-apply (16 FAIL) ve unit-convert (14 FAIL) ilk koşuda başarı vektörlerinin hepsinde FAIL verdi. Sebep Tasarım hatası: iki sözleşmede başarı sonucu `{"table":...}` sarmalı olmadan yazılmıştı; fabrikanın tablo kuralı sarmallıdır ve BABİL kodu kurala uyuyordu. Karar: sözleşmeler düzeltildi (yalnız sarmal, sayılar aynı), KUDÜS tanim.py'yi sarmala göre güncelledi, yeniden kilit; hakem 40/40 PASS. Kod değişmedi.

Taramadaki target-pathway-linear hiçbir uygulamada kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

022-01 Kapsam 1-2, 022-02 iş seyahati (koordinat → km → emisyon), 022-03 emisyon yoğunluğu, 022-04 sera gazı envanteri (4 gaz), 022-05 karbon fiyatı maliyeti,
022-06 CBAM SEE (basit ve öncüllü mal), 022-07 elektrik emisyonu (join ile şebeke faktörü), 022-08 karbon ayak izi, 022-09 Kapsam 3 harcama bazlı, 022-10 yakıt birim dönüşümü.

Taramadan sapma yok.

## Bozuk veri durdurma

- 022-01 faktör tablosunda olmayan yakıt (kerosen) → `emisyon`.
- 022-02 enlem 95.5 → `uzaklik`.
- 022-06 üretim 0 → `see`.

Kalite kapısı GECTI: 022-01, 022-02, 022-06.

## Açık noktalar

- Bütün faktörler, GWP'ler, şebeke faktörleri, karbon fiyatları, SEE değerleri ve miktarlar uydurma örnektir; IPCC/DEFRA/EPA/AB tablolarından değer alınmadı. 022-10'da kWh = 3.6 MJ ve GJ = 1000 MJ tanım gereği kesin; therm için 105 uydurma (gerçeği yaklaşık 105.5056).
- CBAM: beceri resmi AB yöntem metninin tamamı değildir; varsayılan değerler, elektrik için ayrı kurallar ve raporlama dönemleri kapsam dışı. Kaynak ağsız doğrulanamadı.
- 022-02: emisyon, km'nin 3 basamağa yuvarlanmış metninden hesaplanıyor (zincir sütunu böyle aktarıyor); kesin uzaklıktan değil.
- 022-01/08: table-group-sum gaz sütunlarının yuvarlanmış metinlerini topluyor; co2e satırda yuvarlanmamış değerden, toplamda yuvarlanmışlardan geliyor.
- Sözleşmede sessiz noktalar (verilerde etkisi yok): `gwp: null` ve `precursors: null` BABİL'de geçersiz, KUDÜS vektörü yok; cbam'da 32 basamak sınırı see_total'a da uygulanıyor (iki taraf aynı okudu); table-xlsx-write sayı hücresinde sondaki sıfırlar.
