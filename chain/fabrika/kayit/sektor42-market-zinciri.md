# Sektör 42: Market zinciri

Tarih: 2026-12-17. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceri (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| erlang-c-staffing | 40 | A = calls·aht/aralık (kesin); N, A'dan büyük ilk tam sayıdan başlayıp SL(N) = 1 − Pw·e^(−(N−A)T/aht) ≥ hedef olan ilk değer; Pw Erlang C (kesin kesir), exp Decimal prec 50, karşılaştırma 50 basamaklı SL ile (yuvarlanmış değerle değil); calls = 0 → N = 0, SL = 1; N > max_agents (≤ 1000) geçersiz. Kaynak: A. K. Erlang 1917 (kamu malı) |

BABİL Pw'nin 50 basamaklı bölümünü sözleşmedeki `K.divide(Decimal(a), Decimal(b))` yerine aynı doğru yuvarlamayı yapan tam sayı bölmesiyle hesapladı (hız için; büyük A'da satır başına 1,2 s → 0,01 s). 23 binden fazla durumda K.divide ile fark 0; hakem 40/40 PASS.

## Zincirler

042-01 ABC sınıflandırma, 042-02 market satış, 042-03 planogram uyumu, 042-04 şube karşılaştırma, 042-05 etiket-kasa fiyatı, 042-06 kasa personel ihtiyacı,
042-07 ürün marjı, 042-08 kampanya stok yeterliliği, 042-09 taze ürün tahmini, 042-10 kasa farkı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: yok. 042-01'de toplam satış her satırda sabit bir sütun olarak verildi (bölme sütunlar arası).

## Bozuk veri durdurma

- 042-01 satış tutarı "2.525.00" → `sirala` (table-sort-rows).
- 042-06 işlem süresi 0 → `kasiyer` (erlang-c-staffing).
- 042-07 fiyat "16,00" (virgüllü) → `marj` (table-column-subtract).

Kalite kapısı GECTI (runs/042-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- Erlang kaynağı ağ olmadığı için kaynak belgeyle karşılaştırılamadı; sözleşmedeki formül ve işlem sırası bağlayıcı. A 1000'e yakınken süre sınırı (10 s) sözleşmede yalnız öneri olarak yazılı.
- table-bucketize alt sınırı kovaya dahil sayıyor: kümülatif payı tam 0.80 olan ürün B oluyor (klasik "ilk %80 A" yorumunda A olurdu).
- table-threshold-flag ve table-bucketize yuvarlanmış metne bakıyor: 042-08'de 0.99995 ≤ oran < 1 olan ürün 1.0000 yazılıp ok işaretlenebilir.
- table-join yalnız iç birleşim: stoğu olmayan kampanya ürünü (042-08) ve sayılmamış kasa (042-10) raporda görünmüyor.
- exponential-smoothing sözleşmesi "diğer dört alan zorunlu" diyor, kalan alan sayısı beş.
- 042-09 "sipariş önerisi" yalnız düzeltilmiş tahmin; eldeki stok ve güvenlik payı düşülmüyor.
- Bütün şube, ürün, kasa ve müşteri verileri uydurma örnektir.
