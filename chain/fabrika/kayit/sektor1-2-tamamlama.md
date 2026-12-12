# Sektör 1 ve 2: taramadaki kalan 18 uygulama (2026-12-12)

15 yeni beceri (0.1.0), hepsi hakemde PASS, `uret.py --denetle` ayni:
table-column-subtract 37, table-running-total 35, date-diff-days 40, table-bucketize 39,
takt-time-calc 40, mrp-net-requirement 40, timestamp-to-shift 40, single-machine-schedule 33,
line-balancing 40, bom-explode 40, schedule-conflict-check 39,
edifact-delfor-parse 40, process-capability-cpk 37, gs1-check-digit 38, fmea-rpn 30.

18 zincir (001-02..10, 002-02..10): hepsi GEÇERLİ, completed, xlsx beklenenle ESIT.
Bozuk veri durdurma: 001-05 (negatif miktar → patlat), 001-07 (25:00 → cakisma),
002-07 (harfli SSCC → dogrula), 002-03 (UNH yok → coz). Kalite kapısı GECTI: 001-05, 001-06, 002-03.

## Tasarım kararı
line-balancing, bom-explode, schedule-conflict-check, process-capability-cpk yeni tablo üretir;
girdide sabit çıktı adlarının bulunmasına izin verilir, yalnız taşınan anahtar sütun bu adlarla aynı olamaz.
net-quantity-check'ten farklı (o, girdi tablosuna sütun ekler).

## Zincirlerde taramadan sapmalar ve sınırlar
- 001-03 Pareto: oran paydası (dönem toplamı) plan sabiti "400"; plan bu veriye bağlı.
- 001-04 Takt: birleştirme takt'tan önce; darboğaz çevrim süresi plan eşiği (52/60).
- 001-05 MRP: sabit talep (SANDALYE 50/dönem); kademeli netleme yok (brüt patlatma).
- 001-09 Maliyet: maliyet tablosunun anahtarı `component`, gruplama `maliyet_turu` sütunuyla.
- 002-03 DELFOR, 002-09, 003-10: table-join yalnız iç birleştirme; eşleşmeyen satır düşer (karşılanmayan çağrı raporlanmaz). Sol birleştirme seçeneği gerekli.
- 002-08 OTD: iki group-count + table-join eklendi (liste içi).
- 002-10: sonuç satırları ilk görülme sırasında.

## Açık noktalar
- csv-table-read, table-xlsx-write, table-group-sum, table-column-multiply sozlesme.md boş (0 bayt);
  sözleşme tanim.py GOVDE alanında (ROLLER.md). Dosyalar doldurulmalı.
- table-join sözleşmesindeki "yeni yazılacak sütun tabloda yoktur" cümlesi anlamsız (join sütun yazmaz).
- Ajanların sessiz bulduğu noktalar (adı geçmeyen sütun hücreleri, yalnız boşluklu ad/etiket, harf duyarlılığı,
  takt sonuç 32 basamak sınırı, decimals 2.0 vektörle sınanamaz, EDIFACT eşleme penceresini kapatan QTY/NAD)
  vektörsüz bırakıldı; kod yorumları ajan raporlarında.
