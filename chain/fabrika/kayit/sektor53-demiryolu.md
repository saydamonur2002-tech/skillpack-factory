# Sektör 53: Demiryolu

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| axle-load-check | 40 (pytest 40 passed) | Brüt = dara + yük, dingil yükü = brüt / dingil sayısı (eşit dağılım varsayımı); hat sınıfı sınırları istekte. Sınıf sınırları hiçbir standarttan (ör. EN 15528) alınmadı; örnek değerler. Kesin Fraction, half_up |
| gtfs-trip-duration | 40 (pytest 40 passed) | stop_sequence sırasıyla ilk kalkış–son varış süresi; 24 ve üstü saat (gece yarısı sonrası) geçerli; tek satırlı sefer geçersiz; çıktı zamanları HH:MM:SS'ye normalize. Kaynak: GTFS Schedule belirtimi, stop_times.txt alan adları (gtfs.org, Apache-2.0) |
| headway-calc | 40 (pytest 40 passed) | İki mod: headway (aralık = tur / araç, saatte sefer = 60 / aralık) ve fleet (gerekli araç = tavan(tur / hedef aralık), gerçek aralık). Kaynak: genel işletme planlama bağıntısı, sözleşmeden |
| uic-wagon-check-digit | 36 (pytest 36 passed) | 12 haneli UIC vagon numarasının kontrol hanesi; mod 10, 2-1 ağırlık (Luhn yöntemi); boşluk ve son grupta tire kabul; ülke ve araç kodu anlamlandırılmıyor. UIC broşürlerinden metin ya da tablo alınmadı |

headway-calc ilk kilitte hakem PASS verdi, ama 053-02 zinciri katalog yükleyicisinde `PACKAGE_REJECTED` aldı: girdi şemasının üst düzeyinde `additionalProperties: false` yoktu (yalnız `oneOf` dallarında), runner.py ise bunu üst düzeyde istiyor. Kusur KUDÜS'e geri gönderildi; KUDÜS şemayı demurrage-charge kalıbına getirdi (üst düzeyde alanların birleşimi ve `additionalProperties: false`, dallarda yalnız moda özgü kısıt). Vektörler değişmedi; yeniden kilitle, hakem 40/40 PASS, pytest 40 passed, denetle ayni. Paket özeti 774d494f… → 187ff149….

## Zincirler

053-01 dingil yükü denetimi, 053-02 sefer aralığı (sinyalizasyon simülasyonu), 053-03 sefer dakikliği, 053-04 tren gecikme analizi, 053-05 rezervasyon,
053-06 hat bakım takibi, 053-07 tren seyir süresi, 053-08 km bazlı bakım periyodu, 053-09 brüt ton-km enerji tüketimi, 053-10 UIC vagon numarası kontrolü: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 053-03'te table-column-subtract gerekmedi (eşik sabit), toplam sefer sayısı plana sabit "10" yazıldı (table-column-divide toplamı kendisi üretmiyor; 024-10 ile aynı); 053-08'de iki girdi için iki csv-table-read, toplama becerisi olmadığından table-column-subtract iki kez (kat edilen km, sonra kalan km).

## Bozuk veri durdurma

- 053-01 yük "66.2t" → `denetle` (axle-load-check).
- 053-07 varış zamanı "06:61:00" → `sure` (gtfs-trip-duration).
- 053-09 enerji "1850.5kWh" → `topla` (table-group-sum).

Kalite kapısı GECTI (runs/053-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- Kapı açığı: hakem ve kilitle, katalog yükleyicisinin girdi şeması kuralını (üst düzey `additionalProperties: false`) denetlemiyor; headway-calc ancak zincirde yakalandı. Önceki açıklarla aynı aile (hakem uret başarısızken PASS, sözleşme özeti denetlenmiyor).
- headway-calc `mode` alanıyla iki iş seçiyor; standart §3 bağımsız işleri seçen mod alanını yasaklıyor. İhlal sayılırsa iki beceriye bölünmeli (headway-from-fleet, fleet-from-headway).
- uic-wagon-check-digit kaynağındaki Luhn patent numarası (2,950,048) bellekten; doğrulanmadı.
- headway-calc fleet modunda yuvarlanmış gerçek aralık hedefi aşabilir (kesin değer aşmaz).
- axle-load-check eşit dağılım varsayar; gerçek dingil ağırlıkları kapsam dışı. 053-01'de V-6 yazıda sınıra eşit (22.50) görünüyor ama kesin 22.5025 olduğu için over.
- uic-wagon-check-digit "000000000000" için true verir; 053-10 çıktısında 12 haneli bitişik numaralar var (sır taraması yakalamadı).
- gtfs-trip-duration dakikanın altındaki süreleri decimals'a göre yuvarlar; tek satırlı sefer geçersiz (Tasarım kararı).
- 053-08'de plan tablosunda tipi olmayan araç (X-901) iç birleştirmede sessizce düşüyor (051-04, 052-06 ile aynı konu).
- 053-03 gün farkı yalnız tarihten; dakika gecikmesinin yerini tutmaz. Toplam sefer sabit 10, girdi tam 10 sefer taşımalı.
- brake-percentage katalogda var, bu sektörde kullanılmadı, üretilmedi.
- Bütün vagon, sefer, hat ve tutar verileri uydurmadır.
