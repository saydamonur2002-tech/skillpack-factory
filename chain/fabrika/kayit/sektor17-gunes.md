# Sektör 17: Güneş enerjisi

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| pv-yield-estimate | 40 | E = kWp·H·PR (STC 1 kW/m² kabulü); ışınım kullanıcıdan |
| pv-string-sizing | 39 | Voc_max ve Vmp_min sıcaklık düzeltmesi, n_max = floor, n_min = ceil; uygulanamaz dizide n hücreleri boş |
| net-metering-settlement | 40 | Öz tüketim, verilen, alınan, net; isteğe bağlı fiyatlarla tutar; yalnız satır içi mahsup |
| battery-sizing | 40 | C = E·gün/(DoD·η·V) Ah, kullanılabilir Wh, isteğe bağlı akü sayısı (ceil) |
| solar-position | 40 | NOAA basit algoritması, Spencer serileri, UTC; kırılma düzeltmesi yok; Decimal trigonometri (Machin π, Taylor), 30 basamak ara + half_up |
| row-spacing-shading | 40 | Gölge = L·sin β/tan h, boşluk = gölge·cos γ, adım = L·cos β + boşluk; |γ| ≥ 90 geçersiz |
| npv-irr-calc | 40 | NBD kesin kesir; İVO tek işaret değişiminde kesin ikiye bölme, yoksa boş; geri ödeme doğrusal aradeğerleme |

Hakemde FAIL yok. Trigonometrik becerilerde iki taraf π ve serileri ayrı ayrı yazdı; sonuçlar bayt bayt aynı.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

017-01 PV yıllık üretim, 017-02 dizi boyutlandırma, 017-03 güneş konumu, 017-04 performans oranı, 017-05 mahsuplaşma,
017-06 gölgelenme, 017-07 PV kablo (DC için 1ph, cosφ = 1), 017-08 geri ödeme, 017-09 akü, 017-10 alarm özeti.

Taramadan sapma yok. 017-04'te referans enerji (kWp·H) girdi CSV'sinde hazır sütun olarak geliyor, çünkü zincirde çarpma adımı yok.

## Bozuk veri durdurma

- 017-03 enlem 95.5 → `konum`.
- 017-08 dönem sırası bozuk (0, 5, 2…) → `degerle`.
- 017-09 DoD 1.5 → `boyutla`.

Kalite kapısı GECTI: 017-03, 017-06, 017-08.

## Açık noktalar

- Işınım, PR, panel/inverter değerleri, fiyatlar ve nakit akışları örnek değerdir; PVGIS ya da ölçülmüş veri değildir.
- voltage-drop-calc sözleşmesi DC'yi kapsam dışı sayıyor; 017-07 sayısal olarak aynı formülü 1ph ve cosφ = 1 ile kullanıyor. Usta karar vermeli: sözleşmeye DC notu mu, ayrı beceri mi.
- 017-01 yıllık toplam yuvarlanmış aylık hücrelerden alınıyor (kesin 14027.06175, yazılan 14027.05).
- solar-position: boş azimut (başucu) kuralı ve tam yarı yuvarlama geçerli girdiyle sınanamıyor; NOAA basit algoritmasının doğruluğu yaklaşık 0.01°'dir, hesap kesinliği bunu aşmaz.
- npv-irr-calc 500 satır sınırı koyuyor; pv-yield-estimate sözleşmesi girdi sütunlarının tabloda bulunma kuralını açıkça yazmıyor.
- NREL, NOAA, NIST 135, OMB A-94 ve 16 U.S.C. 2621 kaynakları ağsız doğrulanamadı.
