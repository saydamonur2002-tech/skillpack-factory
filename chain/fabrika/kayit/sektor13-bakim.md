# Sektör 13: Bakım planlama

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| mtbf-mttr | 39 | MTBF = U/n, MTTR = R/n, Ai = U/(U+R); n = 0 satırında çıkışlar boş (R 0 olmalı); kesin kesirden half_up |
| reorder-point | 39 | ROP = d·L + SS; isteğe bağlı stok sütunuyla stock_gap = stok − yuvarlanmış rop ve reorder yes/no |
| vibration-severity-class | 39 | Hızı satır başına verilen ab/bc/cd sınırlarına göre A–D bölgesine koyar; sınır değeri alttaki bölgeye düşer; ISO tablosu gömülü değil |
| weibull-fit | 40 | Benard medyan sırası, y'nin x'e regresyonu, Decimal prec 50 adımlarıyla β, η ve isteğe bağlı R²; grup başına n ≥ 2 ve en az iki farklı süre |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

013-01 MTBF/MTTR, 013-02 periyodik bakım takvimi, 013-03 yedek parça kritik stok, 013-04 geciken iş emirleri, 013-05 makine bazında maliyet,
013-06 ekipman kullanılabilirliği, 013-07 titreşim sınıfı, 013-08 iş emri yönetimi, 013-09 Weibull, 013-10 ekip iş yükü.

Taramadan sapma yok. 013-03'te reorder-point stok sütunuyla çalışır, stock_gap 0 alt eşikle işaretlenir. 013-10'da kapasite_saat bölme için ikinci grup anahtarı yapıldı. 013-02 ve 013-04'te ufuk ve rapor tarihi planda sabit.

## Bozuk veri durdurma

- 013-01 tek kayıtlı makinenin onarım süresi −1 → `hesapla`. Not: çok kayıtlı bir makinede tek satırı −1 yapmak zinciri durdurmadı, çünkü toplam pozitif kaldı (group-sum eksiye izin verir).
- 013-07 ab = bc (1.5, 1.5) → `siniflandir`.
- 013-09 tek kayıtlı grup (n = 1) → `weibull`.

Kalite kapısı GECTI: 013-01, 013-03, 013-09.

## Açık noktalar

- vibration-severity-class bölge sınırlarını kullanıcıdan alır; 013-07'deki sınırlar uydurma örnek değer, ISO 10816 tablosu değil. Gerçek tablo lisanslı kaynaktan gelmeli.
- weibull-fit n = 2'de R² için sözleşmedeki "son basamakta sapabilir" notu eksik: çok yakın iki sürede 50 basamaklı adımlar 1'den daha çok sapar ve β 32 haneyi aşıp girdi geçersiz olabilir.
- decimals için `2.0`: sözleşme geçersiz diyor, JSON şeması tam sayı kabul ediyor; vektörle ifade edilemiyor (mtbf-mttr, reorder-point, weibull-fit).
- Satır bazında girdi denetimi zincirde yok: bozuk tek satır toplama adımında kaybolabilir (013-01 notu).
- table-sort-rows'ta tarih türü yok; YYYY-MM-DD metin sırasına dayanılıyor.
- MIL-HDBK-338B ve Benard yaklaşımı ağsız ortamda bellekten anıldı, doğrulanmadı.
