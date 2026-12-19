# Sektör 20: Su ve kanalizasyon

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| water-balance-nrw | 40 | IWA su dengesi: NRW, NRW %, su kaybı, fiziki kayıp; fiziki kayıp eksi ise girdi geçersiz; giren 0 iken yüzde boş hücre |
| water-quality-index | 40 | Ağırlıklı aritmetik WQI, q = 100·\|V−V0\|/\|S−V0\|; standart, ideal, ağırlık ve sınıf bantları istekte (gömülü değer yok); sınıf yazılan değerle seçilir |
| pump-power-calc | 40 | P_h = ρ·g·Q·H; g = 9.80665 sabit, ρ istekte zorunlu; mil, çekilen güç, isteğe bağlı kWh |
| chlorine-dose-calc | 40 | kg/gün = Q·doz/1000; ürün oranı ve yoğunluğu birlikte verilirse L/saat |

Hakemde FAIL yok. Taramadaki hazen-williams-headloss hiçbir uygulamada kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

020-01 su dengesi, 020-02 kalite indeksi, 020-03 su faturası (tiered-rate-apply), 020-04 pompa enerjisi, 020-05 klor dozu,
020-06 kalite limit denetimi, 020-07 tüketim analizi, 020-08 depo bekleme süresi, 020-09 arıtma verimi, 020-10 sayaç okuma listesi.

Taramadan sapma: 020-06'da limit satıra bağlı olduğu için table-column-subtract eklendi (aşım = değer − azami, 0 eşiği). 020-09'da verim 0–1 oranı olarak eşiklendi (100 ile çarpma becerisi yok).

## Bozuk veri durdurma

- 020-01 giren < faturalı (tutarsız denge) → `hesapla`.
- 020-04 pompa verimi 1.5 → `hesapla`.
- 020-05 eksi doz → `hesapla`.

Kalite kapısı GECTI: 020-01, 020-02, 020-06.

## Açık noktalar

- Kalite standartları, ağırlıklar, sınıf bantları, tarife, verimler, klor ürün değerleri ve eşikler uydurma örnektir; gerçek mevzuat limitleri kopyalanmadı.
- water-quality-index alt indekste mutlak değer kullanır (ideal altı pH da kirlilik sayılır); bu tasarım kararı usta onayı ister.
- water-balance-nrw giren 0 iken yüzdeyi boş yazar; zincirde o sütun xlsx'te sayı olamaz.
- KUDÜS harf duyarlılığı vektörlerini (NRW/nrw, Class/class) "birebir eşitlik" kuralından çıkardı; usta genişletme sayarsa iki vektör çıkarılır.
- Yine sabit çarpma becerisi yok (020-09 yüzde). Önceki sektörlerdeki öneri sürüyor.
- table-xlsx-write sondaki sıfırları (3300.00) nasıl yazdığı tanim'de açık değil; karşılaştırma sayısal değerle.
- Kaynak belgeler (IWA, EPA, DOE, NIST) ağsız doğrulanamadı.
