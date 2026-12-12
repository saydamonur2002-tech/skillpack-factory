# Sektör 7: Plastik enjeksiyon

Tarih: 2026-12-12. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| injection-output-rate | 40 | çevrim = faz toplamı; adet/saat = 3600·göz/çevrim; iki sütun yazar |
| cooling-time-estimate | 34 | t = s²/(π²a)·ln((4/π)(Tm−Tw)/(Te−Tw)); Tw < Te < Tm zorunlu; Decimal prec 50 |

Kalan 8 uygulama mevcut becerilerle kuruldu.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

007-01 göz başına saatlik çıktı, 007-02 çevrim süresi, 007-03 süreç parametreleri, 007-04 soğuma süresi, 007-05 filament maliyeti,
007-06 ekstrüzyon hızı, 007-07 kalıp ömrü, 007-08 parça maliyeti, 007-09 hammadde stok, 007-10 kalıp bakım.

Taramadan sapma: 007-03 ve 007-07'de satıra bağlı eşik için table-column-subtract eklendi. 007-07'de ömür, join yerine group-sum anahtarıyla taşındı.

## Bozuk veri durdurma

- 007-04 çıkarma sıcaklığı eriyikten yüksek → `hesapla`.
- 007-02 eksi faz süresi → `hesapla`.
- 007-10 geçersiz tarih 2026-02-30 → `sonraki`.

Kalite kapısı GECTI: 007-04, 007-03, 007-08.

## Açık noktalar

- Soğuma formülü sonsuz levha, orta düzlem ölçütü; Fourier 1822 kaynak gösterildi, ağsız ortamda doğrulanmadı.
- injection-output-rate çevrim sütununu her zaman yazar; 007-01'de girdiyi tekrarlar.
- table-group-sum: anahtar ve toplam dışı sütunların denetimi ve kesir basamağı sayımı sözleşmede (boş) açık değil.
- 007-01..05 zincir dosyaları bir kez kayboldu; ajanın üretim betiği yeniden çalıştırılarak geri yazıldı.
