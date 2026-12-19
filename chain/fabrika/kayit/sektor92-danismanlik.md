# Sektör 92: Danışmanlık

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı. Yeni beceri yok; Tasarım, KUDÜS, BABİL ve hakem bu sektörde çalışmadı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Bütün zincirler katalogdaki becerilerle kuruldu.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 092-01 Saat bazlı proje faturası | oku ×2 → join [danisman] → multiply (2 basamak) → group-sum [proje] → xlsx | ESIT |
| 092-02 Proje yönetimi | oku → critical-path-method → xlsx | ESIT |
| 092-03 Proje kâr marjı | oku ×2 → join [proje] → subtract → divide (4 basamak) → xlsx | ESIT |
| 092-04 Kazanılmış değer | oku → earned-value-metrics → xlsx | ESIT |
| 092-05 Kaynak çakışması | oku → schedule-conflict-check [danisman] → xlsx | ESIT |
| 092-06 Teklif kazanma oranı | oku → (group-count ∥ filter kazanildi → group-count) → join → divide (4 basamak) → xlsx | ESIT |
| 092-07 Harcama raporu | oku → date-to-period (ay) → group-sum [donem, kategori] → xlsx | ESIT |
| 092-08 Proje kritik yolu | oku → critical-path-method → xlsx | ESIT |
| 092-09 Kur farkı faturası | oku ×2 → join [para_birimi] → multiply (2 basamak) → xlsx | ESIT |
| 092-10 Görev tahmini (üç nokta) | oku → pert-estimate (2 basamak, varyans) → xlsx | ESIT |

Sapma ve veri notları:
- 092-01: ücret tablosunda olmayan danışman iç birleşimde düşüyor (o saat faturaya girmiyor).
- 092-02: eşit uzunlukta iki kritik yol var; beceri yolları ayrı listelemiyor, yalnız görev başına critical işareti veriyor.
- 092-03: maliyet tablosunda olmayan proje düşüyor. Sıfır gelirli proje konmadı: divide sıfır paydada bütün girdiyi geçersiz yapıyor, zincir tablo üretmezdi.
- 092-04: cpi, spi, eac ve vac xlsx'te metin sütunu; AC ya da PV sıfırken boş kalıyorlar ve boş hücre sayı sütununa yazılamıyor.
- 092-06: katalog zinciri tek group-count ile kurulamıyor; iki dal, table-filter-rows ve table-join eklendi. Hiç kazanamayan hat iç birleşimde düşüyor ve tabloda görünmüyor (0 oran kayboluyor).
- 092-09: kur sütunu birim kur farkı olarak tanımlandı; gerçek kur farkı için iki kur arasında çıkarma gerekirdi (katalog zincirinde yok). Kur tablosunda olmayan para birimi düşüyor.
- Veriler uydurma; kurlar gerçek piyasa kuru değil. Çıktılar fatura, muhasebe kaydı, proje onayı, sözleşme ya da resmî maliyet raporu değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 092-02 | B görevinin öncülü A → Z (bilinmeyen görev) | kritik_yol (critical-path-method) |
| 092-10 | GT-12 iyimser 2 → 6 (iyimser > olası) | tahmin (pert-estimate) |
| 092-04 | WP-1 pv 40000 → 4000O (harf O) | kazanilmis_deger (earned-value-metrics) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Join sessiz düşürme 092-01, 092-03, 092-06 ve 092-09'da veri kaybettiriyor; 092-06'da en kötü sonuç (0 oran) görünmüyor. Dış birleşim yok.
- table-column-divide sıfır paydada satırı değil bütün girdiyi düşürüyor.
- critical-path-method birden çok kritik yolu ayrı göstermiyor.
- earned-value-metrics boş hücreleri ile table-xlsx-write sayı sütunları uyuşmuyor.
- table-xlsx-write sayı hücresinde sondaki sıfırların (0.2500, 411.90) korunup korunmadığı tanımsız.
- schedule-conflict-check çıktı sütun adının resource_column değeri olduğu açıkça yazılmamış.
