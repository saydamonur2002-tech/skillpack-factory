# Sektör 25: Hazır beton

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| concrete-mix-quantities | 40 | Mutlak hacim yöntemi, 1 m³ için: W, w/c, hava %, üç özgül ağırlık, iri agrega kg; su yoğunluğu girdi; ince agrega hacmi ≤ 0 geçersiz; çıktı çimento, su, ince, iri kg |
| truck-cycle-count | 40 | Tç = yükleme + boşaltma + bekleme + 2D/V (saat); N = ⌈Q·Tç/K⌉; truck-shovel-match'ten ayrı |
| maturity-method | 40 | Nurse-Saul, numune başına kümülatif; aralık ortalaması (trapez), datumun altı 0; zaman numune içinde kesin artan; datum girdi |
| sieve-analysis-fm | 40 | Yeni tablo döner: elek, kütle, kalan %, kümülatif kalan %, geçen %, FM; tava açıklık 0; FM elekleri girdi listesi, gömülü seri yok; toplam kütle 0 geçersiz |

Taramadaki concrete-conformity-en206 ve aggregate-moisture-correction hiçbir uygulamada kullanılmadığı için üretilmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

025-01 karışım miktarları, 025-02 dayanım tahmini (regresyon), 025-03 pompa verimi, 025-04 su/çimento oranı, 025-05 döküm takvimi,
025-06 sevkiyat (araç sayısı), 025-07 agrega gradasyonu, 025-08 beton hacmi, 025-09 olgunluk takibi, 025-10 küp test sonuçları.

Taramadan sapma:
- 025-08: table-column-multiply iki kez (boy × en, sonra × kalınlık).
- 025-07: FM elek listesi plan girdisi değil, adımın sabit parametresi; çalıştırıcı CLI'si dizi tipinde girdi alamıyor.
- 025-06: süreler CSV'de doğrudan saat; dakika → saat bölmesi zincirde yok.

## Bozuk veri durdurma

- 025-01 hava %60 → ince agrega hacmi negatif → `hesapla`.
- 025-07 bir numunenin bütün kütleleri 0 → `gradasyon`.
- 025-09 aynı numunede iki okuma aynı saatte → `olgunluk`.

Kalite kapısı GECTI: 025-01, 025-07, 025-09.

## Açık noktalar (usta kararı)

- truck-cycle-count: sözleşme "sonuçlar > 0" diyor, ama küçük `decimals` ile çevrim süresi `0` yazılabilir; BABİL geçerli saydı, vektör yok.
- concrete-mix-quantities: çimento, su ya da iri agreganın yuvarlanınca 0 olması sözleşmede açık değil (yalnız ince agrega için açık).
- maturity-method ve sieve-analysis-fm: 32 basamak sınırı yalnız yazılan sonuca konmuş; ara değer (Δt, toplam kütle) için sınır yok.
- table-threshold-flag yuvarlanmış metni karşılaştırır: kesin değeri eşiğin hemen altında olup eşiğe yuvarlanan satır "ok" çıkar (025-04, 025-10'da böyle satır yok).
- `decimals` için 1.0 geçersizliği vektörle sınanamıyor (JCS 1 yazıyor).
- Bütün karışım, yoğunluk, dayanım, elek, sıcaklık, mesafe ve kapasite verileri uydurma örnektir; TS EN 206, ACI 211, ASTM tablolarından değer alınmadı.
